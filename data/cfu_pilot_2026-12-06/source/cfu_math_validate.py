"""Rule-7 and shape validation for Maths CFUs.

Run (from anywhere; python-docx from the venv is needed only for units whose
codes file has no stems):
    venv/bin/python3 -I data/cfu_pilot_2026-12-06/source/cfu_math_validate.py math_1_3 ...

Rule 7 (CFU must not copy a pre/post item): each CFU question is compared with
every pre/post stem-like text and each CFU option with every pre/post option;
a ratio >= 0.80 is a failure.
Options under MIN_OPT (12) characters are not compared (short numeric answers). Paper text source per unit:
  - codes   : prepost_v3_<m>_codes.json stems/options (keys 'options' or 'opts';
              items with no stem/options, e.g. W2 explain items, are skipped)
  - booklets: when the codes file carries no stems at all, the built Core and
              Essential QuestionBooklet_v3.docx in data/pre_post_assessments/<prepost>/
              are parsed instead (item lines 'I1  ...', options 'A.  ...',
              statements 'i.  ...', other lines kept as context text).
"""
import sys, json, difflib, re, glob, os

ROOT = '/home/markk/ares/cbe-generation-system/'
H = ROOT + 'data/cfu_pilot_2026-12-06/'
PP = ROOT + 'data/pre_post_assessments/'

ITEM = re.compile(r'^([A-Z]{1,2}\d+)\s+(.*)$')
OPT = re.compile(r'^([A-D])\.\s+(.*)$')
STMT = re.compile(r'^([ivx]+)\.\s+(.*)$')
# Options shorter than this (e.g. '40 m²', '(4, −1)') are answers, not copied wording:
# character ratios on them are noise (they gave 0.86-1.00 on unrelated items), so they are not compared.
MIN_OPT = 12


def codes_texts(pp):
    texts = []
    for k, it in pp['items'].items():
        stem = it.get('stem')
        if stem: texts.append((k + ' stem', stem.lower()))
        for o in (it.get('options') or it.get('opts') or []):
            if o: texts.append((k + ' opt', str(o).lower()))
    return texts


def booklet_texts(folder):
    from docx import Document
    from docx.oxml.ns import qn
    files = sorted(glob.glob(PP + folder + '/*_QuestionBooklet_v3.docx'))
    if not files: raise SystemExit('no QuestionBooklet_v3.docx in ' + PP + folder)
    texts, seen = [], set()
    for f in files:
        cur, n = 'paper', 0
        for el in Document(f).element.body.iter(qn('w:p')):
            t = ''.join(x.text or '' for x in el.iter(qn('w:t'))).strip()
            if not t: continue
            n += 1
            m = ITEM.match(t)
            if m: cur = m.group(1); lab, txt = cur + ' stem', m.group(2)
            elif OPT.match(t): lab, txt = cur + ' opt', OPT.match(t).group(2)
            elif STMT.match(t): lab, txt = cur + ' stem(%s)' % STMT.match(t).group(1), STMT.match(t).group(2)
            else: lab, txt = '%s context' % cur, t
            key = (lab.split(' ')[1].startswith('opt'), txt.lower())
            if key in seen: continue
            seen.add(key); texts.append((lab, txt.lower()))
    return texts, [os.path.basename(f) for f in files]


bad = 0
for m in sys.argv[1:]:
    cf = json.load(open(H + 'substrands/%s.json' % m)); pp = json.load(open(H + 'source/prepost_v3_%s_codes.json' % m))
    texts = codes_texts(pp)
    if any(lab.endswith('stem') for lab, _ in texts):
        src = 'codes'
    else:
        texts, books = booklet_texts(cf['prepost'])
        src = 'booklets (%s)' % ', '.join(b.split('_PrePost_')[1] for b in books)
    if not texts: raise SystemExit(m + ': no pre/post text to compare against')
    stems = [(lab, t) for lab, t in texts if ' opt' not in lab]
    opts = [(lab, t) for lab, t in texts if ' opt' in lab]
    ids = {l['lessonId'] for l in cf['lessons']}; seen = set(); worst, worst_at, worst_cfu = 0, '', ''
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
        for lab, t in stems:
            s = difflib.SequenceMatcher(None, q.lower(), t).ratio()
            if s > r: r, at = s, lab
        for lab, t in opts:
            if len(t) < MIN_OPT: continue
            s = max([difflib.SequenceMatcher(None, o.lower(), t).ratio() for o in c['options'] if len(o) >= MIN_OPT] or [0])
            if s > r: r, at = s, lab
        if r > worst: worst, worst_at, worst_cfu = r, at, 'CFU %d L%d' % (i + 1, c['lesson'])
        if r >= 0.80: errs.append('RULE7 %.2f vs %s' % (r, at))
        if errs: bad += 1; print(m, 'CFU', i + 1, 'L%d' % c['lesson'], errs, q)
    print(m, len(cf['cfus']), 'cfus; %d stem + %d option texts from %s; max ratio %.2f (%s vs %s); answers %s'
          % (len(stems), len(opts), src, worst, worst_cfu, worst_at, ''.join(c['answer'] for c in cf['cfus'])))
print('validate:', 'OK' if not bad else '%d problems' % bad)
