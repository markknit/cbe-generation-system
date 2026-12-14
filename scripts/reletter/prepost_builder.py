#!/usr/bin/env python3
"""Step 4a: re-letter the builder-held pre/post sets (Maths Core+Essential, Essential Maths, General Science).

The key of each multiple-choice item is set by the ORDER of its option list in the builder source
(data/cfu_pilot_2026-12-06/source/prepost_v3_<module>.py / prepost_v2_<module>.py): the tuple with code None is the key.
This script rewrites that order in the source (only the element slices of each option list move, located with ast; see
srcopts.py) to the plan's permutation, and remaps every string in the source that names an option letter ('3b C', 'Option C in 1c',
'P1 C'). It does not build: run the builder afterwards (it regenerates booklet(s), answer sheet(s), Teacher Guide(s), Build Log and
codes JSON, all from the source). PRE = POST: one paper per stream, as before.
Refuses to run if the printed booklets no longer match the plan (fingerprints) or a letter is unclassified (letter_rules.json,
doc 'source'). All units are checked before anything is written.

  python3 -I scripts/reletter/prepost_builder.py --plan PLAN.json --dry-run|--apply [--units a,b] [--root ROOT]
"""
import argparse, ast, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from letterrefs import Classifier, load_rules
from srcopts import find_option_lists, reorder_source, _offsets
import plan as PL


def process(root, mod, pu, rules_path, row):
    errs, log = [], []
    path = PL.builder_source(root, mod, row['prepost'])
    src = open(path, encoding='utf-8').read()
    info = PL.read_prepost(root, row)   # current booklets + source
    for l, it in pu['items'].items():
        cur = info['items'].get(l)
        if cur is None or PL.fp(cur['texts']) != it['fp'] or 'ABCD'[cur['key']] != it['old']:
            errs.append(f'{mod} {l}: differs from the plan (re-plan)')
    if errs: return None, path, errs, log
    maps = {l: v['map'] for l, v in pu['items'].items()}
    cl = Classifier(maps, load_rules(rules_path, mod, 'source'))
    tree = ast.parse(src)
    labs, _ = find_option_lists(src)
    opt_nodes = {id(c) for x in labs for e in x['node'].elts for c in ast.walk(e)}
    fstr = {id(c) for n in ast.walk(tree) if isinstance(n, ast.JoinedStr) for c in ast.walk(n)}
    b = src.encode('utf-8'); st = _offsets(b); edits = []; nref = 0
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Constant) and isinstance(n.value, str)): continue
        new, k, unk = cl.run(n.value)
        for u in unk: errs.append(f'{mod} source line {n.lineno}: unclassified letter in {str(u)!r}  rule: {u.rule()}')
        if new == n.value: continue
        if id(n) in opt_nodes or id(n) in fstr:
            errs.append(f'{mod} source line {n.lineno}: a letter reference inside an option text or f-string: {n.value[:80]!r}'); continue
        s0 = st[n.lineno - 1] + n.col_offset; e0 = st[n.end_lineno - 1] + n.end_col_offset
        raw = b[s0:e0].decode('utf-8')
        rnew, _, _ = cl.run(raw)
        try:
            ok = ast.literal_eval(rnew) == new
        except Exception:
            ok = False
        if not ok or len(rnew) != len(raw):
            errs.append(f'{mod} source line {n.lineno}: cannot rewrite the literal safely'); continue
        edits.append((s0, e0, rnew.encode('utf-8'))); nref += k
    if errs: return None, path, errs, log
    for s0, e0, t in sorted(edits, reverse=True): b = b[:s0] + t + b[e0:]
    src2 = b.decode('utf-8')
    perms = {l: v['perm'] for l, v in pu['items'].items() if v['perm'] != list(range(len(v['perm'])))}
    src3 = reorder_source(src2, perms)
    # verify: keys and option texts in the new source
    labs3, _ = find_option_lists(src3)
    by3 = {x['label']: x for x in labs3}
    for l, v in pu['items'].items():
        x = by3[l]
        if 'ABCD'[x['key']] != v['new']: errs.append(f'{mod} {l}: key is {"ABCD"[x["key"]]} after the rewrite, plan {v["new"]}')
        t = x['node'].elts[x['key']].elts[0]
        if isinstance(t, ast.Constant) and t.value != v['correct_text']: errs.append(f'{mod} {l}: key text changed')
    log.append(f'{mod}: {len(perms)} option lists re-ordered; letter references remapped {nref}; keys ' +
               ', '.join(f'{p} {pu["old"][p]} -> {pu["new"][p]}' for p in pu['new']))
    return src3, path, errs, log


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_args(ap); a = ap.parse_args()
    root = os.path.abspath(a.root); P = json.load(open(a.plan))
    rows = {r['module']: r for r in PL.manifest(root)}
    units = a.units.split(',') if a.units else [m for m, v in P['prepost'].items() if v['kind'] == 'builder']
    out, errs = [], []
    for m in units:
        pu = P['prepost'].get(m)
        if not pu or pu['kind'] != 'builder': errs.append(f'{m}: not a planned builder set'); continue
        src, path, e, log = process(root, m, pu, a.rules, rows[m])
        errs += e; out.append((m, src, path, log))
    if errs: fail(errs)
    for m, src, path, log in out:
        for l in log: print(l)
    print(f'{len(out)} builder sources re-lettered' + (' (dry run, nothing written)' if a.dry_run else ' (now run each builder)'))
    if a.apply:
        for m, src, path, log in out: open(path, 'w', encoding='utf-8').write(src)
        print('written', len(out), 'sources')


if __name__ == '__main__':
    main()
