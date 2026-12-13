"""Rebuild the decks whose spec unit_map_titles changed (unitmap_titles.py --apply). No model call: build_deck.js + validator + text-fit/render checks."""
import glob, json, os, sys
sys.path.insert(0, 'src'); sys.path.insert(0, 'scripts')
import generate_deck as gd, stamp_ids
plan = json.load(open('logs/production_20261212/unitmap_titles2_plan.json'))
bad = 0; n = 0
for unit, v in plan.items():
    if not v['decks_changing']: continue
    subj, sub = unit.split('/')
    dp = os.path.abspath(stamp_ids.data_for(subj, sub))
    for f in v['decks_changing']:
        ln = int(f[1:].split('.')[0])
        sp = os.path.join('data/presentations_specs_grade10', subj, sub, f)
        decks = glob.glob(os.path.join('data/outputs/presentations_grade10/Grade10', subj, sub, f'*_L{ln}_*.pptx'))
        assert len(decks) == 1, (unit, ln, decks)
        p, _ = gd.build_and_validate(dp, ln, sp, decks[0]); n += 1
        bad += bool(p)
        print(('OK  ' if not p else 'FAIL'), unit, f'L{ln}', os.path.basename(decks[0]), '; '.join(p)[:300], flush=True)
print(f'rebuilt {n}, with problems {bad}')
