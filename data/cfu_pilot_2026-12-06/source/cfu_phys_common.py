"""Shared helper for the three Physics v2 CFU drafts. mk(): correct option is passed first (answer A); run balance_answers.py afterwards."""
import sys, json
sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson import make, H

def mk(n, tag, when, nxt, big, code, ct, q, opts, correct, wrongs, ra, reteach, pre, teacher=''):
    """opts: [correct, wrongB, wrongC, wrongD]; wrongs: [(code, what the option thinks, reasoning quote)] x3"""
    assert len(opts) == 4 and len(wrongs) == 3
    L = 'BCD'
    wrong = [(L[i], w[0], w[1]) for i, w in enumerate(wrongs)]
    reasons = ['A reasoning: ' + ra] + [f'{L[i]} reasoning: {w[2]} ({w[0]}).' if w[0] != 'SF' else f'{L[i]} reasoning: {w[2]} (SF).' for i, w in enumerate(wrongs)]
    ifs = ['About 8 in 10 show A with a sound reason: say the answer and reason in one sentence and move on.', 'Many choose B, C or D: 3-minute reteach. ' + reteach]
    return dict(n=n, tag=tag, when=when, next=nxt, big=big, code=code, codeText=ct, q=q, opts=opts, ans='A', correct='A. ' + correct, wrong=wrong, reasons=reasons, ifs=ifs, pre=pre, teacher=teacher)

def finish(module, subject, unit, prepost, none, cfus, findings):
    make(module, subject, unit, prepost, none, cfus, findings)
    f = H + f'substrands/{module}.json'; j = json.load(open(f)); j['status'] = 'DRAFT_V2'
    json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False)
    # checks
    import subprocess, glob, re, docx
    codes = set()
    d = docx.Document(glob.glob(H + '../pre_post_assessments/' + prepost + '/*TeacherGuide*.docx')[0])
    for t in d.tables:
        if t.rows[0].cells[0].text.strip() == 'Code':
            codes = {r.cells[0].text.strip() for r in t.rows[1:]}; break
    bk = docx.Document(glob.glob(H + '../pre_post_assessments/' + prepost + '/*QuestionBooklet*.docx')[0])
    btxt = ' '.join(p.text for p in bk.paragraphs)
    for c in j['cfus']:
        assert c['code'] in codes, (c['lesson'], c['code'])
        assert len(c['options']) == 4 and len(c['wrong']) == 3
        for w in c['wrong']: assert w['code'] in codes, (c['lesson'], w['code'])
        assert c['question'] not in btxt
        if len(c['question']) > 115: print('LONG Q', c['lesson'], len(c['question']), c['question'])
        for o in c['options']:
            if len(o) > 85: print('LONG OPT', c['lesson'], len(o), o)
    assert all('cfu' in l for l in j['lessons'])
    print(module, 'ok', len(j['cfus']), 'codes', sorted(codes))
