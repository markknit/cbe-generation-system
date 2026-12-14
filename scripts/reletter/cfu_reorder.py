#!/usr/bin/env python3
"""Step 3: re-order CFU options so each unit's key letters follow its new order from the plan (scripts/reletter/plan.py).

For every CFU of a planned unit (matched by lessonId and position; the plan's old letter and option fingerprint must still match, so
a file changed after planning is refused): the options are permuted (the key moves to its new letter, anchored options such as
'Both of them' stay, the other distractors keep their relative order); the misconception code and explanation of each wrong option
move with it (wrong[].opt); every text that names one of the CFU's own letters is updated (correctNote 'B. ...', reasonLooks
'B reasoning', ifs 'show B with' / 'Many choose A, C or D', teacherCheck 'Option C ...', 'choose D'); references to pre/post items
('Pre/post item 3 (3b C)') are left for step 4. A letter that is neither a recognised reference nor a known safe use (a label in the
question context, a unit, the article 'A') must be classified in scripts/reletter/letter_rules.json, or the script stops.
All units are checked before anything is written; on any error nothing is written.

--apply also writes data/cfu_pilot_2026-12-06/source/cfu_orders_reletter.json (unit -> new order, and the per-unit closeness limit
where the 40% rule cannot be met), which balance_answers.py reads as CYCLES / CLOSE_LIMIT overrides, so re-running
balance_answers.py on a unit is a no-op and `balance_answers.py --check` knows the new orders.
reserveCfus are not changed (they are not built).

  python3 -I scripts/reletter/cfu_reorder.py --plan PLAN.json --dry-run|--apply [--units a,b] [--root ROOT]
"""
import argparse, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from letterrefs import Classifier, load_rules
import plan as PL

OWN_FIELDS = ('correctNote', 'teacherCheck')            # strings that may name the CFU's own letters
OTHER_FIELDS = ('question', 'bigIdea', 'codeText', 'when', 'nextActivity', 'prepostCheck')


def prepost_identity_maps(root, row):
    try:
        info = PL.read_prepost(root, row)
    except SystemExit:
        return {}
    return {l: {x: x for x in LET} for l in info['items']}


def sort_many(s):
    """'Many choose D, A or C' -> 'Many choose A, C or D' (balance_answers.py wrote them in letter order)."""
    def f(m):
        ls = sorted(re.findall(r'[A-D]', m.group(1)))
        return m.group(0).replace(m.group(1), ', '.join(ls[:-1]) + ' or ' + ls[-1] if len(ls) > 1 else ls[0])
    return re.sub(r'Many choose ([A-D](?:, [A-D])*(?: or [A-D])?)(?=[: ])', f, s)


def process_unit(root, mod, P, rules_path, row):
    """-> (new_json, newline, path, log_lines, errors)"""
    path = cfu_dir(root) + f'substrands/{mod}.json'
    j, nl = load_json_keep(path)
    pu = P['cfu'][mod]; errs = []; log = []
    if len(j['cfus']) != len(pu['cfus']): return None, nl, path, log, [f'{mod}: {len(j["cfus"])} CFUs now, {len(pu["cfus"])} in the plan (re-plan)']
    ppmaps = prepost_identity_maps(root, row)
    rules = load_rules(rules_path, mod, 'cfu')
    for c, pc in zip(j['cfus'], pu['cfus']):
        tag = f'{mod} L{c["lesson"]}'
        if c['lessonId'] != pc['lessonId'] or c['answer'] != pc['old'] or PL.fp(c['options']) != pc['fp']:
            errs.append(f'{tag}: CFU differs from the plan (lessonId/answer/options); re-plan'); continue
        perm, mp = pc['perm'], pc['map']
        before_correct = c['options'][LET.index(c['answer'])]
        own = Classifier(ppmaps, rules, own=mp)
        other = Classifier(ppmaps, rules, own=None)
        c['options'] = apply_perm(c['options'], perm)
        c['answer'] = pc['new']
        if c['options'][LET.index(c['answer'])] != before_correct: errs.append(f'{tag}: key text moved wrongly'); continue
        for w in c['wrong']: w['opt'] = mp[w['opt']]
        c['wrong'].sort(key=lambda w: w['opt'])
        if sorted(w['opt'] for w in c['wrong']) != sorted(x for x in LET[:len(c['options'])] if x != c['answer']):
            errs.append(f'{tag}: wrong[] letters do not cover the distractors')
        n_ref = 0

        def fix(text, cl, where):
            nonlocal n_ref
            new, n, unk = cl.run(text)
            n_ref += n
            for u in unk: errs.append(f'{tag} {where}: unclassified letter in {str(u)!r}  rule: {u.rule()}')
            return new
        for f in OWN_FIELDS:
            if isinstance(c.get(f), str): c[f] = fix(c[f], own, f)
        for f in OTHER_FIELDS:
            if isinstance(c.get(f), str): c[f] = fix(c[f], other, f)
        c['reasonLooks'] = [fix(r, own, 'reasonLooks') for r in c['reasonLooks']]
        c['reasonLooks'].sort(key=lambda r: (0 if r[:1] == c['answer'] else 1, r[:1]))
        c['ifs'] = [sort_many(fix(x, own, 'ifs')) for x in c['ifs']]
        for w in c['wrong']: w['text'] = fix(w['text'], own, 'wrong.text')
        for k, o in enumerate(c['options']): fix(o, other, f'option {LET[k]}')  # options are moved, never edited: only checked
        if not c['correctNote'].startswith(c['answer'] + '. '): errs.append(f'{tag}: correctNote does not start with "{c["answer"]}. "')
        rl = [r[:1] for r in c['reasonLooks']]
        if rl and sorted(rl) != sorted(LET[:len(c['options'])]): errs.append(f'{tag}: reasonLooks letters {rl}')
        log.append(f'{tag}: {pc["old"]} -> {pc["new"]}  perm {perm}  letter refs changed {n_ref}')
    for f in ('findings',):
        cl = Classifier(ppmaps, rules, own=None)
        for k, t in enumerate(j.get(f, [])):
            _, n, unk = cl.run(t)
            for u in unk: errs.append(f'{mod} findings[{k}]: unclassified letter in {str(u)!r}  rule: {u.rule()}')
    got = ''.join(c['answer'] for c in j['cfus'])
    if got != pu['new']: errs.append(f'{mod}: order {got} != planned {pu["new"]}')
    return j, nl, path, log, errs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_args(ap); a = ap.parse_args()
    root = os.path.abspath(a.root); P = json.load(open(a.plan))
    units = a.units.split(',') if a.units else list(P['cfu'])
    rows = {r['module']: r for r in PL.manifest(root)}
    out, errs = [], []
    for m in units:
        if m not in P['cfu']: errs.append(f'{m}: not in the plan'); continue
        j, nl, path, log, e = process_unit(root, m, P, a.rules, rows[m])
        errs += e; out.append((m, j, nl, path, log))
    if errs: fail(errs)
    for m, j, nl, path, log in out:
        for l in log: print(l)
    print(f'{len(out)} units, {sum(len(j["cfus"]) for _, j, *_ in out)} CFUs re-ordered' + (' (dry run, nothing written)' if a.dry_run else ''))
    if a.apply:
        of = cfu_dir(root) + 'source/cfu_orders_reletter.json'
        frozen = {}
        if not (os.path.exists(of) and json.load(open(of)).get('legacy_orders_before')):
            for m in sorted(PL.balance_config(root)['LEGACY']):  # before any file is written
                f = cfu_dir(root) + f'substrands/{m}.json'
                if os.path.exists(f): frozen[m] = ''.join(c['answer'] for c in json.load(open(f))['cfus'])
        for m, j, nl, path, log in out: dump_json_keep(j, path, nl)
        cur = json.load(open(of)) if os.path.exists(of) else dict(note='Written by scripts/reletter/cfu_reorder.py (P0 brief 20261214T035603Z-P1). '
                                                                    'balance_answers.py reads cycles as per-unit CYCLES and close_limit as CLOSE_LIMIT.', cycles={}, close_limit={})
        if frozen: cur['legacy_orders_before'] = frozen
        for m in units:
            cur['cycles'][m] = P['cfu'][m]['new']
            if P['cfu'][m].get('close_limit'): cur['close_limit'][m] = P['cfu'][m]['close_limit']
        dump_json_keep(cur, of, True)
        print('written', len(out), 'CFU files and', of)


if __name__ == '__main__':
    main()
