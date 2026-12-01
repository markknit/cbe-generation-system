#!/usr/bin/env python3
"""
make_art.py — produce the illustrations a deck spec asks for (presentations branch).

  python3 scripts/make_art.py SPEC [SPEC ...] [--n 2] [--redo ID] [--rank]

For every art id used by the spec (title-slide hero + `illustration` blocks) that has no final picture yet:
  1. scripts/gen_art.py   -> N candidates (default 2) on the Spark GPU, model loaded once for every picture of every spec given
  2. optional --rank: scripts/pick_art.py, the local vision model ranks the candidates (advisory; needs the vision server, ~50 GB)
  3. post-process the chosen one (candidate 1 unless ranked): square crop, 1024 px, rounded corners -> data/presentations_art/final/<id>.png
  4. record prompt / alt / seeds / model and review status ('pending') in data/presentations_art/catalogue.json;
     a person then reviews with scripts/review_art.py (contact sheets: accept, use the other candidate, or redo)
Existing ids are REUSED as they are (consistency across the 12 lessons). `--redo ID` regenerates one id.
Candidates stay in data/presentations_art/candidates/ (not committed); final pictures and the catalogue are.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.environ.get("DECK_ART_DIR") or os.path.join(ROOT, "data", "presentations_art_v5")
FINAL = os.path.join(ART, "final")
CAND = os.path.join(ART, "candidates")
CAT = os.path.join(ART, "catalogue.json")


def requests(spec):
    out = {}
    h = spec.get("hero") or {}
    if h.get("art_id"):
        out[h["art_id"]] = {"prompt": h.get("prompt", ""), "alt": h.get("alt", "")}
    for sl in spec["slides"]:
        for b in sl["blocks"]:
            if b["type"] == "illustration" and b.get("items"):
                out.setdefault(b["items"][0], {"prompt": (b["items"][1] if len(b["items"]) > 1 else ""), "alt": b.get("text", "")})
    return out


def finish(src, dest, px=1024, radius=64):
    from PIL import Image, ImageDraw
    im = Image.open(src).convert("RGB")
    w, h = im.size
    d = min(w, h)
    im = im.crop(((w - d) // 2, (h - d) // 2, (w - d) // 2 + d, (h - d) // 2 + d)).resize((px, px), Image.LANCZOS)
    mask = Image.new("L", (px, px), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, px - 1, px - 1), radius=radius, fill=255)
    out = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    out.paste(im, (0, 0), mask)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    out.save(dest, optimize=True)


def main():
    import fcntl
    os.makedirs(ART, exist_ok=True)
    lock = open(os.path.join(ART, ".lock"), "w")
    fcntl.flock(lock, fcntl.LOCK_EX)           # one GPU: parallel deck runs queue here; also keeps catalogue.json consistent
    return _main()


def _main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", nargs="+", help="one or more spec files; the model is loaded ONCE for all of them")
    ap.add_argument("--n", type=int, default=2, help="candidates per picture (default 2)")
    ap.add_argument("--redo", action="append", default=[])
    ap.add_argument("--lesson", default="")
    ap.add_argument("--rank", action="store_true", help="rank the candidates with the local vision server (port 8090); off by default, a person reviews with scripts/review_art.py")
    a = ap.parse_args()
    cat = json.load(open(CAT)) if os.path.exists(CAT) else {}
    todo = {}                                   # id -> (request, spec path); the first spec to ask for an id owns it
    for sp in a.spec:
        spec = json.load(open(sp))
        for k, v in requests(spec).items():
            if k not in todo and not k.startswith("micro_") and (k in a.redo or not os.path.exists(os.path.join(FINAL, k + ".png"))):
                todo[k] = (v, sp)
    if not todo:
        print("art: nothing to generate (all ids exist)")
        return 0
    failed = [k for k, (rq, _) in todo.items() if not rq["prompt"].strip()]
    for k in failed:
        print(f"art: '{k}' has no prompt and no existing picture")
    jobs = [{"id": k, "prompt": rq["prompt"]} for k, (rq, _) in todo.items() if k not in failed]
    if jobs:
        jf = os.path.join(ART, f".jobs_{os.getpid()}.json")
        json.dump(jobs, open(jf, "w"))
        print(f"art: generating {len(jobs)} picture(s), {a.n} candidate(s) each, one model load")
        rc = subprocess.run([sys.executable, os.environ.get("MAKE_ART_GEN") or os.path.join(ROOT, "scripts", "gen_art.py"), "--jobs", jf, "--n", str(a.n), "--size", "1024x1024", "--out", CAND], cwd=ROOT).returncode
        os.remove(jf)
        if rc:
            print(f"art: gen_art.py reported a failure (exit {rc}); finishing the pictures that were made")
    for j in jobs:
        aid = j["id"]; rq, sp = todo[aid]
        mp = os.path.join(CAND, aid, "meta.json")
        if not os.path.exists(mp) or not json.load(open(mp)).get("candidates"):
            failed.append(aid); continue
        if a.rank:
            subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "pick_art.py"), os.path.join(CAND, aid)], cwd=ROOT)  # advisory
        meta = json.load(open(mp))
        cands = [c["file"] for c in meta["candidates"]]
        chosen = meta.get("chosen") if a.rank else None
        chosen = os.path.basename(chosen) if chosen else cands[0]
        meta["chosen"] = chosen
        json.dump(meta, open(mp, "w"), indent=2)
        finish(os.path.join(CAND, aid, chosen), os.path.join(FINAL, aid + ".png"))
        cat[aid] = {"prompt": rq["prompt"], "alt": rq["alt"], "chosen": chosen, "candidates": cands, "model": meta.get("model"), "seeds": [c["seed"] for c in meta["candidates"]],
                    "first_used": a.lesson or os.path.basename(sp), "created": datetime.datetime.now().isoformat(timespec="seconds"),
                    "review": "pending"}   # a person looks at it: scripts/review_art.py
        json.dump(cat, open(CAT, "w"), indent=1, ensure_ascii=False)
        print(f"art: '{aid}' -> final/{aid}.png (review pending)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
