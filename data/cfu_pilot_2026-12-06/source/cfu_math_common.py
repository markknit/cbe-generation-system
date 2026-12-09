"""Maths CFU helper: make() writes substrands/<module>.json WITHOUT touching MANIFEST.json; check() validates against the pre/post v3 codes json (rule 7: difflib ratio < 0.80 etc.)."""
import json, subprocess, difflib, re, sys
H = '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/'
sys.path.insert(0, H + 'source')

def make(module, subject, unit, prepost, none, cfus, findings=(), reserve=()):
    raw = subprocess.run(['node', H + 'source/lessons_dump.js', module, '60'], capture_output=True, text=True, check=True).stdout
    L = {l['n']: l for l in json.loads(raw)['lessons']}
    def short(t): return t.split(' — ')[0].split(': ')[0]
    lessons = []
    for n in sorted(L):
        e = dict(lesson=n, lessonId=L[n]['lessonId'], title=short(L[n]['title']), duration=L[n]['duration'].split(' (')[0], cfu=n not in none)
        if n in none: e['reason'] = none[n]
        lessons.append(e)
    assert set(none) | {c['n'] for c in cfus} == set(L), 'every lesson needs a decision'
    out = []; rout = []
    for c in list(cfus) + list(reserve):
        assert len(c['opts']) == 4 and c['ans'] in 'ABCD' and len(c['wrong']) == 3
        d = (dict(lesson=c['n'], lessonId=L[c['n']]['lessonId'], phaseTag=c['tag'], when=c['when'], nextActivity=c['next'], bigIdea=c['big'], code=c['code'], codeText=c['codeText'],
          question=c['q'], options=c['opts'], answer=c['ans'], correctNote=c['correct'], wrong=[dict(opt=o, code=k, text=t) for o, k, t in c['wrong']],
          reasonLooks=c['reasons'], ifs=c['ifs'], prepostCheck=c['pre'], teacherCheck=c.get('teacher', '')))
        if 'reserveReason' in c: d['reserveReason'] = c['reserveReason']; rout.append(d)
        else: out.append(d)
    json.dump(dict(module=module, subject=subject, unit=unit, prepost=prepost, status='DRAFT', lessons=lessons, cfus=out, **({'reserveCfus': rout} if rout else {}), findings=list(findings)), open(H + f'substrands/{module}.json', 'w'), indent=1, ensure_ascii=False)
    print(module, 'cfus', len(out), 'reserve', len(rout), '(MANIFEST.json not touched)')

def norm(s): return re.sub(r'\s+', ' ', s.lower()).strip()
def check(module):
    j = json.load(open(H + f'substrands/{module}.json'))
    pp = json.load(open(H + f'source/prepost_v3_{module}_codes.json'))
    codes = set(pp['codes']); fails = []; worst = 0
    items = []
    for k, it in pp['items'].items():
        if it.get('stem') and it.get('opts'): items.append((k, norm(it['stem']), norm(' '.join(it['opts'])), norm(it['stem'] + ' ' + ' '.join(it['opts']))))
        elif it.get('stem'): items.append((k, norm(it['stem']), '', norm(it['stem'])))
    # per-lesson text of the prepost TF lines are in the builder; compare against stems/options only
    for c in j['cfus']:
        n = c['lesson']; q = norm(c['question']); o = norm(' '.join(c['options'])); full = q + ' ' + o
        if c['code'] not in codes: fails.append(f"L{n}: code {c['code']} not in pre/post set")
        if len(c['wrong']) != 3 or any(w['code'] not in codes for w in c['wrong']): fails.append(f"L{n}: wrong-option codes")
        if len(set(norm(x) for x in c['options'])) != 4: fails.append(f"L{n}: duplicate options")
        if len(c['question']) > 115 or max(map(len, c['options'])) > 85: fails.append(f"L{n}: too long")
        if re.search(r'all of the above|none of the above|\bNOT\b', c['question'] + ' '.join(c['options'])): fails.append(f"L{n}: banned wording")
        if c['answer'] not in 'ABCD' or len(c['reasonLooks']) != 4: fails.append(f"L{n}: shape")
        for k, s, so, sf in items:
            r1 = difflib.SequenceMatcher(None, q, s).ratio(); r2 = difflib.SequenceMatcher(None, full, sf).ratio()
            r3 = difflib.SequenceMatcher(None, o, so).ratio() if so else 0
            m = max(r1, r2, r3); worst = max(worst, m)
            if m >= 0.80: fails.append(f"L{n} vs {k}: ratio {m:.2f}")
    print(f"{module}: {len(j['cfus'])} CFUs, answers {''.join(c['answer'] for c in j['cfus'])}, worst difflib ratio {worst:.2f}, FAIL {len(fails)}")
    for f in fails: print('  FAIL', f)
    return fails

def coverage(cfus):
    """'Code coverage as wrong options: M1 L2, L4; ...' computed from the cfu list (C() output dicts)."""
    d = {}
    for c in cfus:
        for w in c['wrong']:
            d.setdefault(w[1], []).append(c['n'])
        d.setdefault(c['code'], d.get(c['code'], []))
    def key(k): return (0, int(k[1:])) if re.fullmatch(r'M\d', k) else (1, 0)
    parts = []
    for k in sorted(d, key=key):
        ls = d[k]
        parts.append(f"{k} " + (', '.join(f"L{n}" + (f" (x{ls.count(n)})" if ls.count(n) > 1 else '') for n in sorted(set(ls))) if ls else 'main code only'))
    used = [k for k in d if re.fullmatch(r'M\d', k)]
    return "Code coverage as wrong options: " + '; '.join(parts) + f". Codes M used: {len(used)} of the unit's M codes."
