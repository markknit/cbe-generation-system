#!/usr/bin/env python3
"""rebuild_decks.py - rebuild decks from existing specs (no authoring calls): restyles, re-checks.

  python3 scripts/rebuild_decks.py SPEC_ROOT OUT_ROOT [--only L7,...]
SPEC_ROOT holds <Subject>/<SubStrand>/L<n>.spec.json (as written by deck_batch / generate_deck). Decks go to
OUT_ROOT/<Subject>/<SubStrand>/<name>.pptx, built and checked exactly as generate_deck does (validator, text fit, overlap).
"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src")); sys.path.insert(0, os.path.join(ROOT, "scripts"))
import generate_deck as gd

def main():
    spec_root, out_root = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    only = (sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None)
    bad = 0
    for sp in sorted(glob.glob(os.path.join(spec_root, "*", "*", "L*.spec.json"))):
        subj, sub, fn = sp.split(os.sep)[-3:]
        lesson = int(re.match(r"L(\d+)", fn).group(1))
        if only and f"L{lesson}" not in only: continue
        dps = glob.glob(os.path.join(ROOT, "data/outputs/v2", subj, sub, "*_data.json"))
        spec = json.load(open(sp))
        name = re.sub(r"[^A-Za-z0-9]+", "_", spec.get("lesson_title_short") or fn).strip("_")
        abbr = gd.ABBR.get(subj, subj[:4]); sow = re.sub(r"[^A-Za-z0-9]", "", sub.split("_", 1)[1])
        deck = os.path.join(out_root, subj, sub, f"{abbr}_G10_{sow}_L{lesson}_{name}.pptx")
        os.makedirs(os.path.dirname(deck), exist_ok=True)
        problems, out = gd.build_and_validate(dps[0], lesson, sp, deck)
        print(f"{subj}/{sub} L{lesson}: {'OK' if not problems else str(len(problems)) + ' problem(s)'}")
        for p in problems: print("   ", p[:240]); bad += 1
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
