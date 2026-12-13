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
    for k, c in enumerate(j['cfus']):
        cyc = CYCLES.get(mod, CYCLE); tgt = cyc[k % len(cyc)]; cur = c['answer']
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
