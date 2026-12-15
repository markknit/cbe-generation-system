#!/usr/bin/env python3
"""Step 4c: update CFU text that cites a pre/post option letter ('Pre/post item 3 (3b C, 3c C)', 'Pre/post D1 C and D2 A').

Found 2026-12-14: CFU prepostCheck / teacherCheck fields cite pre/post option letters, so re-lettering a pre/post set must update
its unit's CFU file (cfus and reserveCfus, and the unit-level 'findings' list: added 2026-12-15 after the real pass's review
found three findings lines still on old letters). Run after cfu_reorder.py (step 3). Only references to the unit's own pre/post items are
remapped (with the plan's pre/post maps); a CFU's own letters are recognised and left alone. Unclassified letters stop the run.

  python3 -I scripts/reletter/cfu_prepost_refs.py --plan PLAN.json --dry-run|--apply [--units a,b] [--root ROOT]
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from letterrefs import Classifier, load_rules

FIELDS = ('question', 'bigIdea', 'codeText', 'when', 'nextActivity', 'prepostCheck', 'teacherCheck', 'correctNote')
LISTS = ('reasonLooks', 'ifs')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_args(ap); a = ap.parse_args()
    root = os.path.abspath(a.root); P = json.load(open(a.plan))
    units = a.units.split(',') if a.units else list(P['prepost'])
    notpp = [u for u in units if u not in P['prepost']]
    if notpp: fail([f'{u}: its pre/post set is not re-lettered in this plan (--units names pre/post units)' for u in notpp])
    errs, out = [], []
    for m in units:
        path = cfu_dir(root) + f'substrands/{m}.json'
        if not os.path.exists(path): continue
        j, nl = load_json_keep(path)
        maps = {l: v['map'] for l, v in P['prepost'][m]['items'].items()}
        rules = load_rules(a.rules, m, 'cfu'); n_all = 0; hits = []
        for group in ('cfus', 'reserveCfus'):
            for c in j.get(group, []):
                cl = Classifier(maps, rules, own={x: x for x in LET})
                def fix(t, where):
                    nonlocal n_all
                    new, n, unk = cl.run(t)
                    for u in unk: errs.append(f'{m} {group} L{c.get("lesson")} {where}: unclassified letter in {str(u)!r}  rule: {u.rule()}')
                    if new != t: hits.append(f'{m} L{c.get("lesson")} {where}: {t[:90]!r} -> {new[:90]!r}')
                    n_all += n; return new
                for f in FIELDS:
                    if isinstance(c.get(f), str): c[f] = fix(c[f], f)
                for f in LISTS:
                    if isinstance(c.get(f), list): c[f] = [fix(x, f) if isinstance(x, str) else x for x in c[f]]
        if isinstance(j.get('findings'), list):
            cl = Classifier(maps, rules, own={x: x for x in LET}); c = {'lesson': '-'}
            def ffix(t):
                nonlocal n_all
                new, n, unk = cl.run(t)
                for u in unk: errs.append(f'{m} findings: unclassified letter in {str(u)!r}  rule: {u.rule()}')
                if new != t: hits.append(f'{m} findings: {t[:90]!r} -> {new[:90]!r}')
                n_all += n; return new
            j['findings'] = [ffix(x) if isinstance(x, str) else x for x in j['findings']]
        out.append((m, j, nl, path, n_all, hits))
    if errs: fail(errs)
    for m, j, nl, path, n, hits in out:
        for h in hits: print(h)
    print(f'{sum(o[4] for o in out)} pre/post letter references remapped in {sum(1 for o in out if o[4])} CFU files'
          + (' (dry run, nothing written)' if a.dry_run else ''))
    if a.apply:
        for m, j, nl, path, n, hits in out:
            if n: dump_json_keep(j, path, nl)


if __name__ == '__main__':
    main()
