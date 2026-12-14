#!/usr/bin/env python3
"""Step 4b: re-letter the science pre/post sets whose keys live only in the Word files (13 sets named by Mark, 2026-12-14).

For each planned set (plan.py, kind 'science'), in data/pre_post_assessments/<set>/:
  Question Booklet  the option paragraphs of each lettered part are re-ordered (the runs of each option move, paragraph formatting
                    stays with the position; the 'X.  ' prefix is re-lettered). Option text is never edited.
  Teacher Guide     key table: 'Correct answer' letter rewritten (any '(value)' kept); 'If wrong, it suggests…' rebuilt from the
                    same entries with new letters, in letter order.
  Build Log         'Sequence for the N lettered lines (...): XXXX. Shares: ...' recomputed; a dated re-lettering note appended.
  all three         every other letter that names an option ('1b C', 'Q5b D', '3b B, D', 'Option C in 1c') is remapped with that
                    part's map; a letter that is neither a reference nor a known safe use must be classified in letter_rules.json.
Fails loudly: every match must be exact and unique (option prefix in one run, key cell = plan's old letter, 'If wrong' entries
round-trip exactly, option fingerprints = the plan's). All sets are processed in memory first; on any error nothing is written.
PRE = POST: there is one paper per set, so one booklet. The Answer Sheet has no key and is not changed.

  python3 -I scripts/reletter/prepost_science.py --plan PLAN.json --dry-run|--apply [--units a,b] [--root ROOT] [--date YYYY-MM-DD]
"""
import argparse, copy, datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from letterrefs import Classifier, load_rules
from sciencedocx import files, booklet_parts, key_table, KEY, OPT
from docxedit import body_paragraphs, ptext, edit_same_length, set_single_run_text, content_children, char_map
import plan as PL
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import normalise_office; normalise_office.install()  # fixed build date (#30)
import docx

SEQ = re.compile(r'Sequence for the (\d+) lettered lines \(([^)]*)\): ([A-D]+)\. Shares: ((?:[A-D] \d+/\d+ = \d+%(?:, )?)+)\.')
WRONG_SPLIT = re.compile(r'\s{3}(?=[A-D]: )')
CLAIM = re.compile(r'different (?:position|positions|place)', re.I)


def claim(new, old, items, mod, doc, warns, log):
    """'different position across the BEST questions (1b B, ...)': the planner keeps the pattern of repeated letters, so the claim
    holds as written; confirm that from the text itself. Any other 'different position' sentence is a WARN for a person to read."""
    a, b = PL.BEST.search(old), PL.BEST.search(new)
    if a and b:
        lo = [x.split() for x in a.group(1).split(', ')]; ln = [x.split() for x in b.group(1).split(', ')]
        if [l for l, _ in lo] == [l for l, _ in ln] and all(items[l]['new'] == x for l, x in ln if l in items) \
                and PL.pattern([x for _, x in lo]) == PL.pattern([x for _, x in ln]):
            log.append(f'{mod} {doc}: BEST-question claim holds (same pattern of repeated letters): {b.group(0)[-60:]!r}'); return
    warns.append(f'{mod} {doc}: check the claim still holds: {new[:400]!r}')


def shares(seq):
    n = len(seq)
    return ', '.join(f'{l} {seq.count(l)}/{n} = {round(100 * seq.count(l) / n)}%' for l in LET)


def reorder_options(part, item, tag, errs):
    opts = part['opts']  # [(letter, Paragraph)]
    texts = [OPT.match(p.text).group(2) for _, p in opts]
    if PL.fp(texts) != item['fp']: errs.append(f'{tag}: option text differs from the plan (re-plan)'); return
    perm = item['perm']
    for k, (l, p) in enumerate(opts):
        cm = char_map(p._p)
        pre = ''.join(c for c, _, _ in cm[:4])
        if pre != f'{l}.  ' or len({id(n) for _, n, _ in cm[:4]}) != 1:
            errs.append(f'{tag}: option {l} prefix {pre!r} is not one run'); return
    src = [[copy.deepcopy(el) for el in content_children(p._p)] for _, p in opts]
    for k, (l, p) in enumerate(opts):
        for el in content_children(p._p): p._p.remove(el)
        for el in src[perm[k]]: p._p.append(el)
        cm = char_map(p._p); node = cm[0][1]
        node.text = LET[k] + node.text[1:]
    got = [p.text for _, p in opts]
    want = [f'{LET[k]}.  {texts[perm[k]]}' for k in range(len(opts))]
    if got != want: errs.append(f'{tag}: options after the move are not as planned')
    if texts[LET.index(item['old'])] != item['correct_text'] or texts[perm[LET.index(item['new'])]] != item['correct_text']:
        errs.append(f'{tag}: key text check failed')


def fix_key_row(row, item, tag, errs):
    c1, c2 = row.cells[1], row.cells[2]
    if len(c1.paragraphs) != 1 or len(c2.paragraphs) != 1: errs.append(f'{tag}: key cells must have one paragraph'); return
    t1 = ptext(c1.paragraphs[0]._p); m = KEY.match(t1.strip())
    if not m or m.group(1) != item['old'] or t1[0] != item['old']: errs.append(f'{tag}: key cell {t1!r}, plan says {item["old"]}'); return
    edit_same_length(c1.paragraphs[0]._p, item['new'] + t1[1:])
    t2 = ptext(c2.paragraphs[0]._p)
    parts = WRONG_SPLIT.split(t2)
    ent = [re.match(r'^([A-D]): (.*)$', x, re.S) for x in parts]
    if not all(ent) or '   '.join(f'{e.group(1)}: {e.group(2)}' for e in ent) != t2:
        errs.append(f'{tag}: "If wrong" cell does not parse exactly: {t2!r}'); return
    letters = [e.group(1) for e in ent]
    n = len(item['perm'])
    if letters != [l for l in LET[:n] if l != item['old']]: errs.append(f'{tag}: "If wrong" letters {letters}'); return
    new = sorted(((item['map'][e.group(1)], e.group(2)) for e in ent))
    if [l for l, _ in new] != [l for l in LET[:n] if l != item['new']]: errs.append(f'{tag}: new "If wrong" letters wrong'); return
    try:
        set_single_run_text(c2.paragraphs[0]._p, '   '.join(f'{l}: {d}' for l, d in new))
    except ValueError as e:
        errs.append(f'{tag}: "If wrong" cell: {e}')


def process(root, mod, pu, rules_path, date):
    errs, warns, log = [], [], []
    folder = os.path.join(root, 'data/pre_post_assessments', pu['set'])
    F = files(folder)
    D = {k: docx.Document(F[k]) for k in ('QuestionBooklet', 'TeacherGuide', 'BuildLog')}
    items = pu['items']; maps = {l: v['map'] for l, v in items.items()}
    # booklet options
    P = booklet_parts(D['QuestionBooklet'])
    if set(P) != set(items): errs.append(f'{mod}: lettered parts {sorted(P)} != plan {sorted(items)}'); return D, F, errs, warns, log
    opt_paras = {p._p for v in P.values() for _, p in v['opts']}  # elements kept alive, so set membership is identity
    _, R = key_table(D['TeacherGuide'])
    key_cells = set()
    for l, it in items.items():
        tag = f'{mod} {l}'
        if l not in R: errs.append(f'{tag}: not in the key table'); continue
        if R[l].cells[1].text.strip()[:1] != it['old']: errs.append(f'{tag}: guide key {R[l].cells[1].text!r} != plan {it["old"]}'); continue
        key_cells |= {p._p for c in R[l].cells[1:3] for p in c.paragraphs}
    if errs: return D, F, errs, warns, log
    # free-text letters first (on the original text), then the moves
    nref = 0
    for doc in D:
        cl = Classifier(maps, load_rules(rules_path, mod, doc), perms={l: v['perm'] for l, v in items.items()})
        for p in body_paragraphs(D[doc]):
            if p in key_cells: continue
            t = ptext(p)
            if not t.strip(): continue
            if p in opt_paras:
                body = OPT.match(t).group(2)
                _, _, unk = cl.run(body)  # moved, never edited: only checked
                for u in unk: errs.append(f'{mod} {doc} option text: unclassified letter in {str(u)!r}  rule: {u.rule()}')
                continue
            m = SEQ.search(t) if doc == 'BuildLog' else None
            span = (m.start(), m.end()) if m else None
            new, n, unk = cl.run(t)
            unk = [u for u in unk if not (span and span[0] <= u.i < span[1])]
            for u in unk: errs.append(f'{mod} {doc}: unclassified letter in {str(u)!r}  rule: {u.rule()}')
            if span:  # undo any remap inside the sequence span, then rebuild it
                new = new[:span[0]] + t[span[0]:span[1]] + new[span[1]:]
                labels = [x.strip() for x in m.group(2).split(',')]
                if int(m.group(1)) != len(labels) or set(labels) != set(items) or m.group(3) != ''.join(items[x]['old'] for x in labels):
                    errs.append(f'{mod} BuildLog: sequence line does not match the plan: {m.group(0)[:120]!r}'); continue
                seq = ''.join(items[x]['new'] for x in labels)
                got = re.findall(r'([A-D]) (\d+)/(\d+) = \d+%', m.group(4))  # counts must match (old logs rounded 4/13 down to 30%)
                if got != [(l, str(m.group(3).count(l)), str(len(m.group(3)))) for l in LET]:
                    errs.append(f'{mod} BuildLog: shares do not match the old sequence: {m.group(4)!r}'); continue
                new = new[:span[0]] + f'Sequence for the {m.group(1)} lettered lines ({m.group(2)}): {seq}. Shares: {shares(seq)}.' + new[span[1]:]
                try: set_single_run_text(p, new)
                except ValueError as e: errs.append(f'{mod} BuildLog: sequence paragraph: {e}')
                nref += n; log.append(f'{mod} BuildLog sequence {m.group(3)} -> {seq}')
                if CLAIM.search(t): claim(new[span[0]:], t, items, mod, doc, warns, log)
                continue
            if new != t:
                nref += n
                try:
                    edit_same_length(p, new) if len(new) == len(t) else set_single_run_text(p, new)
                except ValueError as e:
                    errs.append(f'{mod} {doc}: cannot rewrite {t[:80]!r}: {e}'); continue
                if CLAIM.search(t): claim(new, t, items, mod, doc, warns, log)
    if errs: return D, F, errs, warns, log
    for l, it in items.items():
        tag = f'{mod} {l}'
        reorder_options(P[l], it, tag, errs)
        fix_key_row(R[l], it, tag, errs)
    log.append(f'{mod}: key {pu["old"]} -> {pu["new"]}; other letter references remapped {nref}')
    # re-lettering note at the end of the Build Log
    changed = [f'{l} {it["old"]}→{it["new"]}' for l, it in items.items() if it['old'] != it['new']]
    note = (f'Re-lettered {date} (P0 brief 20261214T035603Z-P1; Mark\'s decision 2026-12-14): answer options were moved so the key letters '
            f'are {"".join(pu["new"].values())} (was {"".join(pu["old"].values())}). Option text, misconception codes and explanations moved with '
            f'their option; option letters cited in this log are the new letters. Parts moved: {", ".join(changed)}.')
    D['BuildLog'].add_paragraph(note)
    return D, F, errs, warns, log


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_args(ap); ap.add_argument('--date', default=datetime.date.today().isoformat()); a = ap.parse_args()
    root = os.path.abspath(a.root); P = json.load(open(a.plan))
    units = a.units.split(',') if a.units else [m for m, v in P['prepost'].items() if v['kind'] == 'science']
    out, errs, warns = [], [], []
    for m in units:
        pu = P['prepost'].get(m)
        if not pu or pu['kind'] != 'science': errs.append(f'{m}: not a planned science set'); continue
        D, F, e, w, log = process(root, m, pu, a.rules, a.date)
        errs += e; warns += w; out.append((m, D, F, log))
    if errs: fail(errs)
    for m, D, F, log in out:
        for l in log: print(l)
    for w in warns: print('WARN', w)
    print(f'{len(out)} science sets re-lettered' + (' (dry run, nothing written)' if a.dry_run else ''))
    if a.apply:
        for m, D, F, log in out:
            for k, d in D.items(): d.save(F[k])
        print('written', 3 * len(out), 'docx')


if __name__ == '__main__':
    main()
