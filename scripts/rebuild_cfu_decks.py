#!/usr/bin/env python3
"""rebuild_cfu_decks.py - rebuild finished decks from their saved specs with P1's current CFU plan, NO model call (presentations branch).

Use it when the build code, the CFU template or P1's CFU placement plan changed but a lesson's content did not:
each spec's CFU slides are collapsed back to one placement slide per CFU, re-expanded from the P1 CFU files
(BUILD rows of the placement plan only), then the deck is built and validated again.

  python3 scripts/rebuild_cfu_decks.py --data DATA.json --out-tag TAG [--lessons 1-10]

A lesson whose set of BUILD CFUs differs from the set its spec was authored with is NOT rebuilt here (its slide
timing and placement need the model): it is listed, and `deck_batch.py plan` picks it up.
"""
import argparse
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import generate_deck as gd  # noqa: E402
import cfu_data  # noqa: E402


def lessons(spec, n):
    out = set()
    for part in spec.split(","):
        if "-" in part:
            x, y = part.split("-"); out |= set(range(int(x), int(y) + 1))
        elif part:
            out.add(int(part))
    return sorted(v for v in out if 1 <= v <= n) or list(range(1, n + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out-tag", required=True)
    ap.add_argument("--lessons", default="")
    a = ap.parse_args()
    data_path = os.path.abspath(a.data)
    data = json.load(open(data_path, encoding="utf8"))
    meta = data["META"]
    gd.args_data = data_path
    sub = os.path.basename(os.path.dirname(data_path))
    spec_dir = os.path.join(ROOT, gd.CFG["spec_root"] + "_" + a.out_tag, meta["subject"], sub)
    deck_dir = os.path.join(ROOT, gd.CFG["output_root"] + "_" + a.out_tag, f"Grade{meta['grade']}", meta["subject"], sub)
    skipped, bad = [], []
    for n in lessons(a.lessons, len(data["LESSONS"])):
        sp = os.path.join(spec_dir, f"L{n}.spec.json")
        if not os.path.exists(sp):
            skipped.append((n, "no spec")); continue
        spec = json.load(open(sp, encoding="utf8"))
        cfus = cfu_data.cfus_for(gd.lesson_id(data_path, n))
        want = sorted(c["id"] for c in cfus if not cfu_data.holds(c))
        if sorted(spec.get("cfu_expected") or []) != want:
            skipped.append((n, f"CFU set changed: spec has {spec.get('cfu_expected')}, plan keeps {want}: needs a new authoring round")); continue
        spec["slides"] = cfu_data.collapse(spec["slides"])
        cfu_data.expand(spec, cfus)
        json.dump(spec, open(sp, "w"), indent=1, ensure_ascii=False)
        old = sorted(glob.glob(os.path.join(deck_dir, f"*_L{n}_*.pptx")))
        if not old:
            skipped.append((n, "no deck to replace")); continue
        problems, _ = gd.build_and_validate(data_path, n, sp, old[0])
        print(f"L{n}: rebuilt, {len(problems)} problem(s)", flush=True)
        for p in problems:
            print("   -", p[:200])
        if problems:
            bad.append(n)
    for n, why in skipped:
        print(f"L{n}: NOT rebuilt: {why}")
    print("problems in:", bad or "none")


if __name__ == "__main__":
    main()
