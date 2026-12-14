"""Rebalance correct-answer letters so a unit does not favour one letter. Idempotent: python3 -I balance_answers.py bio_3_2 ...
Swaps the correct option with the option at the target letter, then remaps every letter mentioned in the notes."""
import sys, json, re
H = '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/'
CYCLE = 'BDACBDCA'
# Per-unit overrides (P0 brief 20261213T074945Z-P1, 2026-12-13): the single CYCLE gave most units the same
# answer order, a pattern a class could learn. A unit listed here uses its own order; every other unit keeps
# CYCLE, so re-running this script does not move any released unit's letters.
CYCLES = {
    'gensci_1_6': 'CADBDABCAC',
}
# From EM/GS batch 3 on (P0 brief 20261213T075353Z-P1, re-sent as 20261213T092644Z-P1, 2026-12-13): every unit NOT in LEGACY
# gets its own order (seeded_order), seeded from its unit ID and checked only against LEGACY and the SEEDED units before it,
# so a re-run gives the same letters. LEGACY = the 56 units built before batch 3;
# they keep CYCLE / CYCLES exactly as before, so no released letter moves. Rules for a seeded order: each letter A-D used
# floor or ceil of n/4 times; no letter twice in a row; no XYXYX run, no ABCD or DCBA; not too_close (identical, or >40% equal over >=6 shared positions)
# to any LEGACY unit's actual order, any earlier SEEDED unit's order, the old CYCLE or any CYCLES entry.
# 'python3 -I balance_answers.py --check' compares every unit's order with every other unit's (exit 1 on a problem).
LEGACY = set('bio_1_1 bio_1_2 bio_1_3 bio_2_1 bio_2_2 bio_2_3 bio_3_1 bio_3_2 bio_3_3 bio_specimen chem_1_1 chem_1_2 chem_1_3 '
             'chem_1_4 chem_1_5 chem_2_1 chem_3_1 essmath_1_1 essmath_1_2 essmath_1_3 essmath_2_2 essmath_2_5 essmath_2_8 essmath_3_2 '
             'gensci_1_2 gensci_1_3 gensci_1_4 gensci_1_5 gensci_1_6 math_1_1 math_1_2 math_1_3 math_2_1 math_2_2 math_2_3 math_2_4 '
             'math_2_5 math_2_6 math_2_7 math_2_8 math_2_9 math_3_1 math_3_2 phys_1_1 phys_1_2 phys_1_3 phys_1_4 phys_1_5 phys_2_1 '
             'phys_3_1 phys_3_2 phys_3_3 phys_3_4 phys_4_1 phys_4_2 phys_intro'.split())

# Units with a seeded order, in build order (append only; never reorder or remove, or later units' letters may change).
SEEDED = ['essmath_2_4', 'essmath_3_1', 'gensci_1_7', 'gensci_2_4', 'gensci_2_2', 'essmath_2_1', 'essmath_2_3', 'gensci_2_1', 'gensci_2_3', 'gensci_2_5', 'essmath_2_6', 'essmath_2_7', 'gensci_3_1', 'gensci_3_2', 'gensci_3_3', 'gensci_3_4', 'gensci_1_1']


def _same(a, b):
    m = min(len(a), len(b))
    return sum(a[i] == b[i] for i in range(m)), m


# Per-unit closeness limit (P1, brief 20261213T220051Z-P1, 2026-12-13; NEEDS DECISION by P0). gensci_1_1 has only 6 CFUs: every one of
# the 454 balanced 6-letter orders without repeats or XYXYX runs matches some earlier unit in 3 of 6 places (50%), so the 40% rule
# cannot be met. For pairs involving a unit listed here the limit is its value instead of 0.4. Every other pair keeps 0.4, so no
# released letter moves (seeded_order for any other unit is unchanged).
CLOSE_LIMIT = {'gensci_1_1': 0.5}

# Re-lettering pass (P0 brief 20261214T035603Z-P1; Mark's decision 2026-12-14): the units whose letters still came from the shared
# CYCLE get their own order. scripts/reletter/cfu_reorder.py writes them to source/cfu_orders_reletter.json:
#   cycles       unit -> new order; used for a LEGACY unit instead of CYCLE / CYCLES, so re-running this script on it changes nothing;
#   close_limit  per-unit closeness limit where the 40% rule cannot be met (short units); merged into CLOSE_LIMIT for --check;
#   legacy_orders_before  the LEGACY units' orders before the pass. seeded_order compares with these (not the new files), so
#                re-running a SEEDED unit still gives the letters it was released with.
RELETTER, LEGACY_FROZEN = {}, None
_ov = H + 'source/cfu_orders_reletter.json'
try:
    _o = json.load(open(_ov))
    RELETTER = _o.get('cycles', {}); CLOSE_LIMIT.update(_o.get('close_limit', {})); LEGACY_FROZEN = _o.get('legacy_orders_before')
except FileNotFoundError:
    pass


def too_close(a, b, limit=0.4):
    """The one closeness rule, used by both seeded_order and check_all: identical, or (over at least 6 shared positions) more than
    limit (0.4, or CLOSE_LIMIT for a listed unit) equal."""
    same, common = _same(a, b)
    return a == b or (common >= 6 and same > limit * common)


def _orders(skip=()):
    import glob, os
    out = []
    for f in sorted(glob.glob(H + 'substrands/*.json')):
        m = os.path.basename(f)[:-5]
        if m in skip: continue
        out.append((m, ''.join(c['answer'] for c in json.load(open(f))['cfus'])))
    return out


def alternates(s):
    """True if two letters alternate over five places (e.g. BABAB), or ABCD / DCBA appears: patterns a class could spot."""
    return any(s[i] == s[i + 2] == s[i + 4] and s[i + 1] == s[i + 3] for i in range(len(s) - 4)) or 'ABCD' in s or 'DCBA' in s


def seeded_order(mod, unit_id, n):
    """Deterministic order of n letters from the unit ID (sha256 of 'unit_id:try'); first candidate meeting the rules wins.
    It is compared with the old cycles, the LEGACY units' actual orders (frozen) and the orders of the units listed BEFORE mod
    in SEEDED. A unit never looks at units after it, so re-running an earlier unit gives the same letters."""
    import hashlib
    if mod not in SEEDED: raise SystemExit(f'{mod}: add it to the end of SEEDED in balance_answers.py (build order) first')
    before = set(SEEDED[:SEEDED.index(mod)])
    legacy = list(LEGACY_FROZEN.values()) if LEGACY_FROZEN else [s for m, s in _orders() if m in LEGACY]
    old = [(CYCLE * 4)[:n]] + [(c * 4)[:n] for c in CYCLES.values()] + legacy + [s for m, s in _orders() if m in before]
    base = [l for i in range(n) for l in 'ABCD'[i % 4:i % 4 + 1]]  # n//4 or n//4+1 of each letter
    for t in range(200000):
        h = hashlib.sha256(f'{unit_id}:{t}'.encode()).digest()
        o = base[:]
        for i in range(n - 1, 0, -1):  # Fisher-Yates driven by the hash bytes
            k = h[i % len(h)] % (i + 1); o[i], o[k] = o[k], o[i]
        s = ''.join(o)
        if any(s[i] == s[i + 1] for i in range(n - 1)) or alternates(s): continue
        if any(too_close(s, x, CLOSE_LIMIT.get(mod, 0.4)) for x in old): continue
        return s
    raise SystemExit(f'no order found for {unit_id}')


def check_all():
    rows = _orders()
    bad = 0
    for i, (m, s) in enumerate(rows):
        if m in LEGACY and m not in RELETTER: continue
        if m in RELETTER and s != (RELETTER[m] * 4)[:len(s)]: print('NOT ITS RELETTER ORDER', m, s, RELETTER[m]); bad += 1
        n = len(s); cnt = [s.count(l) for l in 'ABCD']
        if max(cnt) - min(cnt) > 1: print('UNBALANCED', m, s); bad += 1
        if any(s[k] == s[k + 1] for k in range(n - 1)): print('REPEAT', m, s); bad += 1
        if alternates(s): print('ALTERNATES', m, s); bad += 1
        for m2, s2 in rows:
            if m2 == m: continue
            if too_close(s, s2, max(CLOSE_LIMIT.get(m, 0.4), CLOSE_LIMIT.get(m2, 0.4))):
                print('TOO CLOSE', m, s, m2, s2, '%d/%d' % _same(s, s2)); bad += 1
    new = [(m, s) for m, s in rows if m not in LEGACY or m in RELETTER]
    print(f'{len(rows)} units; {len(new)} with their own order:', ', '.join(f'{m} {s}' for m, s in new) or '-')
    print('CHECK', 'FAIL' if bad else 'PASS', bad)
    return bad


if sys.argv[1:] == ['--check']:
    sys.exit(1 if check_all() else 0)
def remap_text(s, mp):
    s = re.sub(r'^([A-D])\. ', lambda m: mp[m.group(1)] + '. ', s)
    s = re.sub(r'\b([A-D]) reasoning', lambda m: mp[m.group(1)] + ' reasoning', s)
    s = re.sub(r'show ([A-D]) with', lambda m: 'show ' + mp[m.group(1)] + ' with', s)
    def many(m):
        letters = re.findall(r'[A-D]', m.group(1)); new = sorted(mp[l] for l in letters)
        return 'Many choose ' + (', '.join(new[:-1]) + ' or ' + new[-1] if len(new) > 1 else new[0]) + m.group(2)
    s = re.sub(r'Many choose ([A-D](?:, [A-D])*(?: or [A-D])?)(:| and)', many, s)
    s = re.sub(r'(Many choose [A-D](?:, [A-D])*(?: or [A-D])?:.*?)(Many choose) ([A-D](?:, [A-D])*(?: or [A-D])?)(:)', lambda m: m.group(0), s)
    s = re.sub(r'(?<=\. )Many choose ([A-D](?:, [A-D])*(?: or [A-D])?):', lambda m: m.group(0), s)
    return s
for mod in sys.argv[1:]:
    f = H + f'substrands/{mod}.json'; j = json.load(open(f))
    if mod in LEGACY: cyc = RELETTER.get(mod) or CYCLES.get(mod, CYCLE)
    else: cyc = seeded_order(mod, j['unitId'], len(j['cfus']))
    for k, c in enumerate(j['cfus']):
        tgt = cyc[k % len(cyc)]; cur = c['answer']
        if cur == tgt: continue
        o = c['options']; ci, ti = 'ABCD'.index(cur), 'ABCD'.index(tgt)
        o[ci], o[ti] = o[ti], o[ci]
        mp = {l: l for l in 'ABCD'}; mp[cur], mp[tgt] = tgt, cur
        c['answer'] = tgt
        for w in c['wrong']: w['opt'] = mp[w['opt']]
        c['wrong'].sort(key=lambda w: w['opt'])
        c['correctNote'] = remap_text(c['correctNote'], mp)
        c['reasonLooks'] = [remap_text(r, mp) for r in c['reasonLooks']]
        c['reasonLooks'].sort(key=lambda r: (0 if r[0] == tgt else 1, r[:1]))
        c['ifs'] = [remap_text(x, mp) for x in c['ifs']]
    json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False)
    print(mod, ''.join(c['answer'] for c in j['cfus']))
