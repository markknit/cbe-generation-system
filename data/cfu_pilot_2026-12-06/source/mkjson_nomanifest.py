"""Variant of mkjson.py that writes substrands/<module>.json only and NEVER touches MANIFEST.json (used for the Maths units). Original doc: Helper: make(module, subject, unit, prepost, none={n:reason}, cfus=[...], findings=[]) -> substrands/<module>.json and marks MANIFEST 'drafted'.
cfu dict keys: n, tag, when, next, big, code, codeText, q, opts[4], ans, correct, wrong[(opt,code,text)], reasons[], ifs[], pre, teacher(optional)"""
import json, subprocess
H = '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/'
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
