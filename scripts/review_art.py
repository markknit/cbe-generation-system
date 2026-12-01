#!/usr/bin/env python3
"""
review_art.py - a person reviews the generated pictures on contact sheets (presentations branch).

  python3 scripts/review_art.py status                       # counts by review state
  python3 scripts/review_art.py sheet [--per 24] [--all]     # write HTML contact sheets to data/presentations_art/review/
  python3 scripts/review_art.py apply decisions.json [--regen]   # record the decisions from a sheet

A sheet is one self-contained HTML file (open it in a browser). For every picture it shows the chosen image and the other
candidate(s), the prompt and the alt text. Per picture choose: OK, Use other (swap), Redo (new seed) or Reject (the prompt
is wrong). "Download decisions" saves decisions.json; `apply` records it. Undecided pictures stay pending.

What to look for (the vision ranker used to score these; a person now does):
  - no text: letters, numbers or scribbles anywhere, including on books, boards, signs, labels
  - no body or object errors: faces, five fingers, limbs; objects not duplicated, fused or floating
  - matches the description and alt text; right apparatus for the lesson; does not show the answer to a Predict question
  - Kenyan setting and dress; recurring characters look alike from lesson to lesson
  - house style (clean flat vector); child-friendly
Zoom in on any picture with hands, people or writing surfaces: small defects are invisible at thumbnail size.

review states in catalogue.json: pending (new), ok, redo (regenerate), rejected (rewrite the prompt). Pictures made before this tool
existed have no state: `sheet` shows them as "unreviewed" and `status` counts them separately.
"""
import argparse
import base64
import html
import io
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, "data", "presentations_art_v5")
CAT = os.path.join(ART, "catalogue.json")
CAND = os.path.join(ART, "candidates")
FINAL = os.path.join(ART, "final")
OUT = os.path.join(ART, "review")


def load():
    return json.load(open(CAT))


def save(cat):
    json.dump(cat, open(CAT, "w"), indent=1, ensure_ascii=False)


def cand_files(aid, e):
    names = e.get("candidates")
    if not names:
        try:
            names = [c["file"] for c in json.load(open(os.path.join(CAND, aid, "meta.json")))["candidates"]]
        except Exception:
            names = []
    return [n for n in names if os.path.exists(os.path.join(CAND, aid, n))]


def state(e):
    return e.get("review", "unreviewed")


def status(a):
    cat = load(); n = {}
    for e in cat.values():
        n[state(e)] = n.get(state(e), 0) + 1
    print(f"{len(cat)} pictures: " + ", ".join(f"{k} {v}" for k, v in sorted(n.items())))


def thumb(path, px=640):
    from PIL import Image
    im = Image.open(path).convert("RGB"); im.thumbnail((px, px))
    b = io.BytesIO(); im.save(b, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


PAGE = """<!doctype html><meta charset="utf-8"><title>Picture review %(n)s of %(tot)s</title>
<style>
body{font-family:system-ui,Arial,sans-serif;margin:16px;background:#f4f4f4;color:#1a1a1a}
h1{font-size:20px}.bar{position:sticky;top:0;background:#fff;padding:8px 12px;border-bottom:1px solid #ccc;z-index:5}
.card{background:#fff;border:1px solid #ccc;border-radius:8px;margin:14px 0;padding:10px}
.imgs{display:flex;gap:10px;flex-wrap:wrap}.imgs figure{margin:0}.imgs img{width:320px;height:320px;object-fit:cover;border-radius:8px;cursor:zoom-in;border:3px solid transparent}
.imgs figure.chosen img{border-color:#2ca02c}figcaption{font-size:12px;color:#555}
.meta{font-size:13px;margin:6px 0}.id{font-weight:700}.opts label{margin-right:14px;font-size:15px}
.opts{margin-top:6px}.zoom{position:fixed;inset:0;background:#000d;display:none;align-items:center;justify-content:center;z-index:9}
.zoom img{max-width:95vw;max-height:95vh}small{color:#666}
</style>
<div class="bar"><b>Picture review, sheet %(n)s of %(tot)s</b> &nbsp; <button onclick="save()">Download decisions.json</button>
 &nbsp; <span id="count"></span> &nbsp; <small>Check: no text or scribbles; correct hands, faces, objects; matches the description; right science; Kenyan setting; consistent style; child-friendly. Zoom (click) on hands and writing.</small></div>
%(cards)s
<div class="zoom" onclick="this.style.display='none'"><img id="z"></div>
<script>
const ids=%(ids)s;
function z(src){document.getElementById('z').src=src;document.querySelector('.zoom').style.display='flex'}
function upd(){let d=0;ids.forEach(i=>{if(document.querySelector('input[name="'+i+'"]:checked'))d++});document.getElementById('count').textContent=d+' of '+ids.length+' decided'}
document.addEventListener('change',upd);upd();
function save(){const o={};ids.forEach(i=>{const c=document.querySelector('input[name="'+i+'"]:checked');if(c)o[i]=c.value});
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o,null,1)],{type:'application/json'}));a.download='decisions_%(n)s.json';a.click()}
</script>"""


def sheet(a):
    cat = load()
    ids = [k for k, e in cat.items() if state(e) == "pending" or (a.all and state(e) in ("unreviewed", "pending"))]
    if not ids:
        print("nothing to review"); return
    os.makedirs(OUT, exist_ok=True)
    pages = [ids[i:i + a.per] for i in range(0, len(ids), a.per)]
    for pi, chunk in enumerate(pages, 1):
        cards = []
        for aid in chunk:
            e = cat[aid]; cf = cand_files(aid, e); ch = e.get("chosen", cf[0] if cf else "")
            figs = []
            for c in cf:
                figs.append((c + (" (chosen: the one in the deck)" if c == ch else " (other)"), os.path.join(CAND, aid, c), c == ch))
            if not figs and os.path.exists(os.path.join(FINAL, aid + ".png")):
                figs.append(("final (candidates not on disk)", os.path.join(FINAL, aid + ".png"), True))
            fh = "".join(f'<figure class="{"chosen" if first else ""}"><img src="{thumb(p)}" onclick="z(this.src)"><figcaption>{html.escape(cap)}</figcaption></figure>' for cap, p, first in figs)
            other = [c for c in cf if c != ch]
            sw = f'<label><input type="radio" name="{aid}" value="swap"> Use other</label>' if other else ""
            cards.append(f'<div class="card"><div class="meta"><span class="id">{html.escape(aid)}</span> &nbsp; <small>{html.escape(state(e))}; first used {html.escape(str(e.get("first_used","")))}</small></div>'
                         f'<div class="imgs">{fh}</div><div class="meta"><b>Prompt:</b> {html.escape(e.get("prompt",""))}<br><b>Alt text:</b> {html.escape(e.get("alt",""))}</div>'
                         f'<div class="opts"><label><input type="radio" name="{aid}" value="ok"> OK</label>{sw}'
                         f'<label><input type="radio" name="{aid}" value="redo"> Redo (new seed)</label><label><input type="radio" name="{aid}" value="reject"> Reject (prompt is wrong)</label></div></div>')
        fn = os.path.join(OUT, f"sheet_{pi:02d}.html")
        open(fn, "w").write(PAGE % {"n": f"{pi:02d}", "tot": len(pages), "cards": "\n".join(cards), "ids": json.dumps(chunk)})
        print("wrote", os.path.relpath(fn, ROOT), f"({len(chunk)} pictures)")
    print(f"{len(ids)} pictures on {len(pages)} sheet(s). Open a sheet in a browser, decide, 'Download decisions.json', then: python3 scripts/review_art.py apply <file>")


def apply(a):
    from importlib import import_module
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    ma = import_module("make_art")
    cat = load(); dec = json.load(open(a.decisions)); redo, rej, n = [], [], {"ok": 0, "swap": 0}
    for aid, d in dec.items():
        if aid not in cat:
            print("unknown id", aid); continue
        e = cat[aid]
        if d == "ok":
            e["review"] = "ok"; n["ok"] += 1
        elif d == "swap":
            cf = cand_files(aid, e); other = [c for c in cf if c != e.get("chosen")]
            if not other:
                print(f"{aid}: no other candidate to swap to"); continue
            e["chosen"] = other[0]; ma.finish(os.path.join(CAND, aid, other[0]), os.path.join(FINAL, aid + ".png"))
            mp = os.path.join(CAND, aid, "meta.json")
            if os.path.exists(mp):
                m = json.load(open(mp)); m["chosen"] = other[0]; json.dump(m, open(mp, "w"), indent=2)
            e["review"] = "ok"; n["swap"] += 1
        elif d == "redo":
            e["review"] = "redo"; redo.append(aid)
        elif d == "reject":
            e["review"] = "rejected"; rej.append(aid)
        else:
            print("unknown decision", aid, d)
    save(cat)
    print(f"recorded: ok {n['ok']}, swapped {n['swap']}, redo {len(redo)}, rejected {len(rej)}")
    if rej:
        print("REJECTED (the prompt needs rewriting in the deck spec, then use make_art --redo):", ", ".join(rej))
    if redo and a.regen:
        specs = a.specs or []
        if not specs:
            print("redo needs the spec files that use these pictures: pass --specs SPEC [SPEC ...]; ids:", ", ".join(redo)); return
        cmd = [sys.executable, os.path.join(ROOT, "scripts", "make_art.py")] + specs + [x for i in redo for x in ("--redo", i)]
        print("regenerating", len(redo), "picture(s)"); sys.exit(subprocess.run(cmd, cwd=ROOT).returncode)
    elif redo:
        print("REDO list (regenerate with make_art.py <specs> --redo ID ... or re-run apply with --regen --specs):", ", ".join(redo))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status").set_defaults(f=status)
    s = sub.add_parser("sheet"); s.add_argument("--per", type=int, default=24); s.add_argument("--all", action="store_true", help="include pictures made before the review tool existed"); s.set_defaults(f=sheet)
    p = sub.add_parser("apply"); p.add_argument("decisions"); p.add_argument("--regen", action="store_true"); p.add_argument("--specs", nargs="*"); p.set_defaults(f=apply)
    a = ap.parse_args(); a.f(a)
