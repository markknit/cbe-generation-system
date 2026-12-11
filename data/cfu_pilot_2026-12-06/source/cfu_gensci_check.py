"""Shared checks for General Science CFU drafts (copied from the pilot cfu_gensci_1_2.py, which keeps its own copy).
check(MOD) reads substrands/<MOD>.json and source/prepost_v2_<MOD>_codes.json and prints one line; returns the number of FAILs.
Rules: codes in the pre/post set; shape (4 options, 3 wrong, 4 reasonLooks); question <= 115 and options <= 85 characters; no banned
wording; the correct option is never the strictly longest; rule 7: difflib ratio < 0.80 against every pre/post stem, line and option;
at most one CFU per lesson (every General Science lesson is 40 minutes)."""
import json, re, difflib
H = '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/'


def check(MOD):
    j = json.load(open(H + f'substrands/{MOD}.json')); pp = json.load(open(H + f'source/prepost_v2_{MOD}_codes.json'))
    codes = {c['id'] for c in pp['codes']}
    norm = lambda s: re.sub(r'\s+', ' ', s.lower()).strip()
    texts = []
    for k, it in pp['items'].items():
        texts.append((k + ' stem', norm(it['stem'])))
        for i, t in enumerate(it.get('lines', []) + it.get('options', [])): texts.append((f'{k} {i}', norm(t)))
    fails, worst = [], (0, '')
    for c in j['cfus']:
        n = c['lesson']
        if c['code'] not in codes or any(w['code'] not in codes for w in c['wrong']): fails.append(f'L{n}: code not in pre/post set')
        if len(c['options']) != 4 or len({norm(o) for o in c['options']}) != 4 or len(c['wrong']) != 3 or len(c['reasonLooks']) != 4: fails.append(f'L{n}: shape')
        if len(c['question']) > 115 or max(map(len, c['options'])) > 85: fails.append(f'L{n}: too long')
        if re.search(r'all of the above|none of the above|\bNOT\b', c['question'] + ' '.join(c['options'])): fails.append(f'L{n}: banned wording')
        L = [len(o) for o in c['options']]; a = 'ABCD'.index(c['answer'])
        if L[a] == max(L) and sorted(L)[-1] > sorted(L)[-2]: fails.append(f'L{n}: correct option is the longest {L}')
        for x in [c['question']] + c['options']:
            for k, t in texts:
                r = difflib.SequenceMatcher(None, norm(x), t).ratio()
                if r > worst[0]: worst = (r, f'L{n} vs {k}')
                if r >= 0.80: fails.append(f'L{n} vs {k}: ratio {r:.2f}')
    lids = [c['lessonId'] for c in j['cfus']]
    if len(lids) != len(set(lids)): fails.append('more than one CFU in a 40-minute lesson')
    print(f"{MOD}: {len(j['cfus'])} CFUs, answers {''.join(c['answer'] for c in j['cfus'])}, worst ratio {worst[0]:.2f} ({worst[1]}), FAIL {len(fails)}")
    for x in fails: print('  FAIL', x)
    return len(fails)


def finish(MOD, UID):
    """Stamp the unitId after 'module', rebalance answer letters, run check(); exit 1 on any FAIL."""
    import sys, subprocess
    f = H + f'substrands/{MOD}.json'; j = json.load(open(f))
    j = {k: v for kv in [[(k, v)] + ([('unitId', UID)] if k == 'module' else []) for k, v in j.items() if k != 'unitId'] for k, v in kv}
    json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False); open(f, 'a').write('\n')
    subprocess.run([sys.executable, '-I', H + 'source/balance_answers.py', MOD], check=True)
    sys.exit(1 if check(MOD) else 0)
