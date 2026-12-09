"""Rule-7 and shape validation for Maths CFUs: python3 -I cfu_math_validate.py math_1_3 ..."""
import sys, json, difflib
H = '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/'
bad = 0
for m in sys.argv[1:]:
    cf = json.load(open(H + 'substrands/%s.json' % m)); pp = json.load(open(H + 'source/prepost_v3_%s_codes.json' % m))
    texts = []
    for k, it in pp['items'].items():
        texts.append((k + ' stem', it.get('stem', '').lower()))
        for o in it.get('options', []): texts.append((k + ' opt', o.lower()))
    ids = {l['lessonId'] for l in cf['lessons']}; seen = set(); worst = 0
    for i, c in enumerate(cf['cfus']):
        q = c['question']
        errs = []
        if len(q) > 115: errs.append('Q long')
        if any(len(o) > 85 for o in c['options']): errs.append('opt long')
        if len(set(c['options'])) != 4: errs.append('dup options')
        if c['lessonId'] not in ids: errs.append('bad lessonId')
        if c['code'] not in pp['codes']: errs.append('bad code')
        for w in c['wrong']:
            if w['code'] not in pp['codes']: errs.append('bad wrong code ' + w['code'])
        if q in seen: errs.append('dup q')
        seen.add(q)
        r = 0; at = ''
        for lab, t in texts:
            if lab.endswith('stem'): s = difflib.SequenceMatcher(None, q.lower(), t).ratio()
            else: s = max(difflib.SequenceMatcher(None, o.lower(), t).ratio() for o in c['options'])
            if s > r: r, at = s, lab
        worst = max(worst, r)
        if r >= 0.80: errs.append('RULE7 %.2f vs %s' % (r, at))
        if errs: bad += 1; print(m, 'CFU', i + 1, 'L%d' % c['lesson'], errs, q)
    print(m, len(cf['cfus']), 'cfus; max ratio %.2f; answers %s' % (worst, ''.join(c['answer'] for c in cf['cfus'])))
print('validate:', 'OK' if not bad else '%d problems' % bad)
