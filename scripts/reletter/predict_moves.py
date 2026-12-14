#!/usr/bin/env python3
"""Step 2: move the 6 remaining Predict-phase CFUs (batch 1 + pilot gensci_1_2 L8) out of the Predict phase.
Reads scripts/reletter/predict_moves_2026-12-14.json: for each CFU (module + lessonId) the expected current phaseTag and question
start, and the new phaseTag / when / nextActivity / placement wording. Only those fields change; question, options and letters do not.
If a CFU no longer matches 'expect' (e.g. a teacher change), nothing is written. Run before the re-ordering steps.

  python3 -I scripts/reletter/predict_moves.py --dry-run|--apply [--root ROOT] [--spec FILE]
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import cfu_dir, load_json_keep, dump_json_keep, fail, DEFAULT_ROOT, HERE

ALLOWED = {'phaseTag', 'when', 'nextActivity', 'prepostCheck', 'teacherCheck'}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default=DEFAULT_ROOT); ap.add_argument('--spec', default=os.path.join(HERE, 'predict_moves_2026-12-14.json'))
    g = ap.add_mutually_exclusive_group(required=True); g.add_argument('--dry-run', action='store_true'); g.add_argument('--apply', action='store_true')
    a = ap.parse_args()
    spec = json.load(open(a.spec)); errs = []; files = {}
    for mv in spec['moves']:
        path = cfu_dir(a.root) + f'substrands/{mv["module"]}.json'
        if path not in files: files[path] = load_json_keep(path)
        j, _ = files[path]
        hit = [c for c in j['cfus'] if c['lessonId'] == mv['lessonId']]
        if len(hit) != 1: errs.append(f'{mv["module"]} {mv["lessonId"]}: {len(hit)} CFUs'); continue
        c = hit[0]
        if c['phaseTag'] != mv['expect']['phaseTag'] or not c['question'].startswith(mv['expect']['question_starts']):
            errs.append(f'{mv["module"]} {mv["lessonId"]}: not as expected (phaseTag {c["phaseTag"]}, question {c["question"][:50]!r})'); continue
        if set(mv['set']) - ALLOWED: errs.append(f'{mv["module"]}: field outside the allowed set'); continue
        for k, v in mv['set'].items():
            print(f'{mv["module"]} L{c["lesson"]} {k}: {c.get(k)!r} -> {v!r}')
            c[k] = v
    if errs: fail(errs)
    print(f'{len(spec["moves"])} CFUs moved out of Predict' + (' (dry run, nothing written)' if a.dry_run else ''))
    if a.apply:
        for path, (j, nl) in files.items(): dump_json_keep(j, path, nl)


if __name__ == '__main__':
    main()
