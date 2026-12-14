#!/usr/bin/env python3
"""Plan new answer orders for the re-lettering pass (P0 brief 20261214T035603Z-P1; Mark's decision 2026-12-14, steps 3 and 4).

Reads the CURRENT files under --root at run time (no option text is hard-coded), so run it after the teacher changes:
  - CFUs: data/cfu_pilot_2026-12-06/substrands/<module>.json
  - pre/post, builder sets (Maths, Essential Maths, General Science): the builder source (option lists) + the booklets (printed order)
  - pre/post, science sets: the v2 Question Booklet (options) + Teacher Guide key table
and writes a plan JSON: for every changed item, the old and new key letter and the option permutation, plus a fingerprint of the
options so the apply scripts refuse to run on files that changed after planning.

Which units:
  CFU   : every unit whose letters still come from the shared balance_answers.py CYCLE, i.e. in LEGACY and not in CYCLES
          (--cfu-units to override).
  PREPOST: the 43 Maths / Essential Maths / General Science units (every MANIFEST module starting math_, essmath_, gensci_) and the
          13 science sets named by Mark (SCIENCE_SETS) (--prepost-units to override). PRE = POST (one paper), so one key per paper.

Rules for a new order (CFU order or one paper's key):
  - balanced: each letter used floor or ceil of n/k times where the items allow it (k = 4, or 3 for 3-option items), never > 35%;
  - no letter twice in a row; no XYXYX run; no ABCD or DCBA;
  - against every other sequence in the project (all CFU orders and all paper keys, old units included; a unit's own Core and
    Essential papers are not compared, they share questions): not identical, no shared leading run of 5 or more;
  - a CFU order is not equal to (or a prefix of / prefixed by) its own unit's pre/post keys;
  - CFU orders keep `balance_answers.py --check` passing: not too_close (>40% equal, CLOSE_LIMIT per unit; fallback 0.5 then 0.6,
    recorded in the plan) to any unit that has its own order: SEEDED / CYCLES units and every re-lettered unit planned before it
    (shortest units are planned first);
  - science sets: the BEST questions listed in the Build Log ('different position across the BEST questions (1b B, 2b C, ...)')
    keep the same pattern of repeated letters, so that sentence stays true as written;
  - among the candidates that pass, the one with the lowest highest-agreement with any other sequence is taken (deterministic:
    candidates come from sha256(unit:paper:try)).
Anchored options ('Both of them', 'Neither of them', 'Both claims equally') never move; the key moves, the other distractors keep
their relative order in the free places (letterrefs.lettered_map).
"""
import argparse, ast, glob, hashlib, json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from letterrefs import lettered_map, anchored_positions, letter_map
from srcopts import find_option_lists

SCIENCE_SETS = 'phys_1_2 phys_1_4 phys_1_5 phys_2_1 phys_3_1 phys_3_2 phys_3_3 phys_4_1 phys_4_2 chem_1_2 chem_2_1 bio_2_1 bio_specimen'.split()
LET = 'ABCD'
LABEL = re.compile(r'^(\d+[a-z]|[A-Z]{1,3}\d{1,2})\s\s')
OPT = re.compile(r'^([A-D])\.\s\s(.*)$', re.S)


def H(root): return os.path.join(root, 'data/cfu_pilot_2026-12-06/')


def balance_config(root):
    """LEGACY, CYCLES, SEEDED, CLOSE_LIMIT from balance_answers.py, read with ast (never imported: it acts on sys.argv)."""
    tree = ast.parse(open(H(root) + 'source/balance_answers.py').read())
    out = {}
    for n in tree.body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in ('LEGACY', 'CYCLES', 'SEEDED', 'CLOSE_LIMIT', 'CYCLE'):
            v = n.value
            if isinstance(v, ast.Call):  # set('...'.split())
                v = v.args[0].func.value
                out[n.targets[0].id] = set(ast.literal_eval(v).split())
            else:
                out[n.targets[0].id] = ast.literal_eval(v)
    return out


def manifest(root):
    return json.load(open(H(root) + 'MANIFEST.json'))['rows']


def fp(texts):
    return hashlib.sha256('\x1f'.join(texts).encode()).hexdigest()[:16]


# ---------------------------------------------------------------- reading current state
def read_booklet_items(path):
    import docx
    d = docx.Document(path); items, cur = [], None
    for p in d.paragraphs:
        t = p.text; m = LABEL.match(t)
        if m: cur = dict(label=m.group(1), opts=[]); items.append(cur); continue
        m = OPT.match(t)
        if m and cur is not None: cur['opts'].append((m.group(1), m.group(2)))
        elif t.strip() and cur is not None and cur['opts']: cur = None
    out = []
    for it in items:
        if not it['opts']: continue
        letters = ''.join(l for l, _ in it['opts'])
        if letters not in ('ABC', 'ABCD'): raise SystemExit(f'{path}: {it["label"]} option letters {letters}')
        out.append((it['label'], [t for _, t in it['opts']]))
    return out


def paper_name(path):
    b = os.path.basename(path)
    return 'core' if '_Core_' in b else ('ess' if '_Essential_' in b else 'main')


def builder_source(root, mod, setname=''):
    v = re.search(r'_v(\d)$', setname)
    f = glob.glob(H(root) + f'source/prepost_v{v.group(1) if v else "[23]"}_{mod}.py')
    if len(f) != 1: raise SystemExit(f'{mod}: {len(f)} builder sources')
    return f[0]


def read_prepost(root, row):
    """-> dict(kind='builder'|'science', papers={paper: [labels in printed order]}, items={label: dict(n, key, texts, anchored)})"""
    mod = row['module']; folder = os.path.join(root, 'data/pre_post_assessments', row['prepost'])
    books = sorted(glob.glob(folder + '/*QuestionBooklet*.docx'))
    if not books: raise SystemExit(f'{mod}: no booklet in {folder}')
    papers, printed = {}, {}
    for b in books:
        its = read_booklet_items(b)
        papers[paper_name(b)] = [l for l, _ in its]
        for l, texts in its:
            if l in printed and printed[l] != texts: raise SystemExit(f'{mod}: {l} printed differently in two booklets')
            printed[l] = texts
    items = {}
    if mod.startswith(('math_', 'essmath_', 'gensci_')):
        kind = 'builder'; src = open(builder_source(root, mod, row['prepost'])).read()
        labs, unl = find_option_lists(src)
        if unl: raise SystemExit(f'{mod}: {len(unl)} option-like lists without a label in the builder')
        for x in labs:
            texts = [e.elts[0].value if isinstance(e.elts[0], ast.Constant) else None for e in x['node'].elts]
            items[x['label']] = dict(n=x['n'], key=x['key'], texts=texts)
        for l, t in printed.items():
            if l not in items: raise SystemExit(f'{mod}: booklet item {l} not found in the builder')
            st = items[l]['texts']
            if [a for a in st if a is not None] and any(a is not None and a != b for a, b in zip(st, t)):
                raise SystemExit(f'{mod}: {l}: builder options differ from the booklet (rebuild the set first)')
            items[l]['texts'] = t
        items = {l: v for l, v in items.items() if l in printed}
    else:
        kind = 'science'
        import docx
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from sciencedocx import files, key_table, KEY
        g = docx.Document(files(folder)['TeacherGuide']); _, R = key_table(g)
        for l, t in printed.items():
            if l not in R: raise SystemExit(f'{mod}: {l} not in the Teacher Guide key table')
            m = KEY.match(R[l].cells[1].text.strip())
            if not m: raise SystemExit(f'{mod}: {l} key cell {R[l].cells[1].text!r}')
            items[l] = dict(n=len(t), key=LET.index(m.group(1)), texts=t)
        best = read_best(files(folder)['BuildLog'])
        if best:
            for l, let in best:
                if l not in items or LET[items[l]['key']] != let: raise SystemExit(f'{mod}: Build Log BEST list {best} does not match the key ({l})')
            for l, v in items.items(): v['anchored'] = list(anchored_positions(v['texts']))
            return dict(kind=kind, papers=papers, items=items, best=[l for l, _ in best])
    for l, v in items.items(): v['anchored'] = list(anchored_positions(v['texts']))
    return dict(kind=kind, papers=papers, items=items)


BEST = re.compile(r'BEST[^()]*\(((?:\d+[a-z] [A-D])(?:, \d+[a-z] [A-D])+)')


def read_best(buildlog):
    """Science Build Logs claim the BEST questions' correct answers are in different positions, listing them as '(1b B, 2b C, ...)'.
    -> [(label, letter)] or None. The planner keeps the same pattern of repeated letters, so the claim stays true as written."""
    import docx
    d = docx.Document(buildlog)
    texts = [p.text for p in d.paragraphs] + [c.text for t in d.tables for r in t.rows for c in r.cells]
    found = {m.group(1) for t in texts for m in BEST.finditer(t)}
    if len(found) > 1: raise SystemExit(f'{buildlog}: {len(found)} different BEST lists')
    return [tuple(x.split()) for x in found.pop().split(', ')] if found else None


def pattern(letters):
    first = {}
    return tuple(first.setdefault(x, len(first)) for x in letters)


def read_cfus(root, mod):
    f = H(root) + f'substrands/{mod}.json'
    if not os.path.exists(f): return None
    j = json.load(open(f))
    return [dict(lesson=c['lesson'], lessonId=c['lessonId'], n=len(c['options']), key=LET.index(c['answer']), texts=c['options'],
                 anchored=list(anchored_positions(c['options']))) for c in j['cfus']]


# ---------------------------------------------------------------- rules
def alternates(s):
    return any(s[i] == s[i + 2] == s[i + 4] and s[i + 1] == s[i + 3] for i in range(len(s) - 4)) or 'ABCD' in s or 'DCBA' in s


def lead(a, b):
    k = 0
    while k < min(len(a), len(b)) and a[k] == b[k]: k += 1
    return k


def agree(a, b):
    m = min(len(a), len(b))
    return sum(a[i] == b[i] for i in range(m)) / m if m else 0


def too_close(a, b, limit=0.4):
    m = min(len(a), len(b)); same = sum(a[i] == b[i] for i in range(m))
    return a == b or (m >= 6 and same > limit * m)


def shape_ok(s, k=4, strict_balance=True):
    n = len(s)
    if any(s[i] == s[i + 1] for i in range(n - 1)) or alternates(s): return False
    cnt = [s.count(l) for l in LET[:k]]
    if max(cnt) > 0.35 * n + 1e-9 and n >= 6: return False
    if strict_balance and max(cnt) - min(cnt) > 1: return False
    return True


# ---------------------------------------------------------------- search
def rng(*parts):
    return random.Random(int(hashlib.sha256(':'.join(map(str, parts)).encode()).hexdigest(), 16))


def allowed(item):
    """positions the key may take"""
    if item['key'] in item['anchored']: return [item['key']]
    return [i for i in range(item['n']) if i not in item['anchored']]


def plan_prepost_unit(mod, info, pool, own_cfu, tries=60000, keep=400):
    """pool: list of (owner_unit, seq). Returns {label: new_key_index}, {paper: new_seq}, score."""
    items, papers = info['items'], info['papers']
    order = []  # walk order: first paper, then labels only in later papers
    for p in papers.values():
        for l in p:
            if l not in order: order.append(l)
    prev = {}
    for p in papers.values():
        for i, l in enumerate(p):
            if i: prev.setdefault(l, set()).add(p[i - 1])
    others = [(o, s) for o, s in pool if o != mod] + ([(mod, own_cfu)] if own_cfu else [])
    R = rng(mod, 'prepost'); best = None; found = 0
    for t in range(tries):
        a = {}
        ok = True
        for l in order:
            al = allowed(items[l])
            bad = {a[q] for q in prev.get(l, ()) if q in a}
            ch = [x for x in al if x not in bad] or al
            a[l] = R.choice(ch)
        seqs = {p: ''.join(LET[a[l]] for l in ls) for p, ls in papers.items()}
        k4 = all(items[l]['n'] == 4 for l in order)
        if not all(shape_ok(s, 4, strict_balance=True) for s in seqs.values()):
            if not all(shape_ok(s, 4, strict_balance=False) for s in seqs.values()): continue
            if t < tries // 2: continue  # prefer exact balance; accept looser only in the second half
        if info.get('best') and pattern([LET[a[l]] for l in info['best']]) != pattern([LET[items[l]['key']] for l in info['best']]): continue
        if any(s == o or lead(s, o) >= 5 for s in seqs.values() for _, o in others): continue
        if own_cfu and any(s.startswith(own_cfu) or own_cfu.startswith(s) for s in seqs.values()): continue
        score = max((agree(s, o) for s in seqs.values() for _, o in others), default=0)
        cand = (round(score, 4), t, a, seqs)
        if best is None or cand[0] < best[0]: best = cand
        found += 1
        if found >= keep: break
    if best is None: raise SystemExit(f'{mod}: no pre/post order meets the rules')
    return best[2], best[3], best[0]


def plan_cfu_unit(mod, cfus, pool, hard, own_keys, limit, tries=200000, keep=400):
    n = len(cfus)
    others = [(o, s) for o, s in pool if o != mod] + [(mod, k) for k in own_keys]
    R = rng(mod, 'cfu'); best = None; found = 0
    for t in range(tries):
        s = ''
        for c in cfus:
            al = allowed(c)
            ch = [x for x in al if not s or LET[x] != s[-1]] or al
            s += LET[R.choice(ch)]
        if not shape_ok(s, 4, strict_balance=True): continue
        if any(s == o or lead(s, o) >= 5 for _, o in others): continue
        if any(s.startswith(k) or k.startswith(s) for k in own_keys): continue
        if any(too_close(s, o, max(limit.get(mod, 0.4), limit.get(u, 0.4))) for u, o in hard): continue
        score = max((agree(s, o) for _, o in others), default=0)
        cand = (round(score, 4), t, s)
        if best is None or cand[0] < best[0]: best = cand
        found += 1
        if found >= keep: break
    if best is None: raise SystemExit(f'{mod}: no CFU order meets the rules')
    return best[2], best[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default=os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
    ap.add_argument('--out', required=True)
    ap.add_argument('--cfu-units', help='comma list (default: LEGACY minus CYCLES in balance_answers.py)')
    ap.add_argument('--prepost-units', help='comma list (default: all math_/essmath_/gensci_ + SCIENCE_SETS)')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    rows = manifest(root); mods = [r['module'] for r in rows]
    bc = balance_config(root)
    cfu_units = a.cfu_units.split(',') if a.cfu_units else [m for m in mods if m in bc['LEGACY'] and m not in bc['CYCLES']]
    pp_units = a.prepost_units.split(',') if a.prepost_units else [m for m in mods if m.startswith(('math_', 'essmath_', 'gensci_'))] + SCIENCE_SETS
    for u in cfu_units + pp_units:
        if u not in mods: raise SystemExit(f'{u}: not in MANIFEST')
    PP = {r['module']: read_prepost(root, r) for r in rows}
    CF = {m: read_cfus(root, m) for m in mods}
    old_keys = {m: {p: ''.join(LET[PP[m]['items'][l]['key']] for l in ls) for p, ls in PP[m]['papers'].items()} for m in mods}
    old_cfu = {m: ''.join(LET[c['key']] for c in CF[m]) for m in mods if CF[m]}
    # pool of fixed sequences
    pool = []
    for m in mods:
        if m not in pp_units:
            pool += [(m, s) for s in old_keys[m].values()]
        if CF[m] and m not in cfu_units: pool.append((m, old_cfu[m]))
    plan = dict(brief='20261214T035603Z-P1', root_at_planning=root, cfu_units=cfu_units, prepost_units=pp_units, prepost={}, cfu={})
    new_keys = {}
    for m in pp_units:
        info = PP[m]
        own = old_cfu.get(m) if (m not in cfu_units and m in old_cfu) else None
        a_, seqs, score = plan_prepost_unit(m, info, pool, own)
        pool += [(m, s) for s in seqs.values()]
        new_keys[m] = seqs
        items = {}
        for l, it in info['items'].items():
            perm = lettered_map(it['key'], a_[l], it['n'], it['anchored'])
            items[l] = dict(old=LET[it['key']], new=LET[a_[l]], perm=perm, map=letter_map(perm), anchored=it['anchored'], fp=fp(it['texts']),
                            correct_text=it['texts'][it['key']])
        plan['prepost'][m] = dict(kind=info['kind'], set=next(r['prepost'] for r in rows if r['module'] == m), papers=info['papers'],
                                  old=old_keys[m], new=seqs, max_agreement=score, items=items)
    hard = [(m, old_cfu[m]) for m in mods if CF[m] and m not in cfu_units and (m not in bc['LEGACY'] or m in bc['CYCLES'])]
    # Each planned unit joins `hard`, so the 40% closeness rule (balance_answers --check) holds between the new orders too.
    # Shortest units first: they have the fewest orders to choose from. lim carries the fallback limits already granted.
    lim = dict(bc.get('CLOSE_LIMIT', {}))
    for m in sorted(cfu_units, key=lambda u: (len(CF[u] or []), cfu_units.index(u))):
        cf = CF[m]
        if not cf: raise SystemExit(f'{m}: no CFU file')
        own_keys = list(new_keys.get(m, old_keys[m]).values())
        used = None
        for step in (None, 0.5, 0.6):
            if step is not None: lim[m] = step
            try:
                s, score = plan_cfu_unit(m, cf, pool, hard, own_keys, lim); used = step; break
            except SystemExit:
                if step == 0.6: raise
        pool.append((m, s)); hard.append((m, s))
        rows_ = []
        for c, l in zip(cf, s):
            perm = lettered_map(c['key'], LET.index(l), c['n'], c['anchored'])
            rows_.append(dict(lesson=c['lesson'], lessonId=c['lessonId'], old=LET[c['key']], new=l, perm=perm, map=letter_map(perm),
                              fp=fp(c['texts']), correct_text=c['texts'][c['key']]))
        plan['cfu'][m] = dict(old=old_cfu[m], new=s, max_agreement=score, close_limit=used, cfus=rows_)
    # whole-project report
    allseq = [(m, 'cfu', s) for m, s in old_cfu.items() if m not in cfu_units] + [(m, 'cfu', plan['cfu'][m]['new']) for m in cfu_units]
    for m in mods:
        for p, s in (new_keys.get(m) or old_keys[m]).items(): allseq.append((m, p, s))
    worst = []
    for i, (m1, p1, s1) in enumerate(allseq):
        for m2, p2, s2 in allseq[i + 1:]:
            if m1 == m2 and p1 != 'cfu' and p2 != 'cfu': continue
            worst.append((lead(s1, s2), round(agree(s1, s2), 3), f'{m1}/{p1}', f'{m2}/{p2}', s1, s2))
    worst.sort(reverse=True)
    plan['report'] = dict(top_leading_runs=worst[:15], pairs_agree_ge_70=sum(1 for w in worst if w[1] >= 0.7))
    json.dump(plan, open(a.out, 'w'), indent=1, ensure_ascii=False)
    print(f'plan written: {a.out}  CFU units {len(cfu_units)}, pre/post units {len(pp_units)}')
    print('longest shared leading runs:', [(w[0], w[2], w[3]) for w in worst[:5]])
    print('pairs agreeing in >= 70% of places:', plan['report']['pairs_agree_ge_70'])


if __name__ == '__main__':
    main()
