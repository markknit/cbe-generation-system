"""Teacher review list, round 2 (6 Dec 2026). Run from repo root: python3 -I data/review_package_2026-12-04/source/build_review2.py
Inputs (all in this folder): review_{bio,chem,math,phys}.json (carried-over items), ledger_parsed.json (status per item),
review2_new_{bio,chem,phys}.json (new questions from the pre/post and CFU work), review2_math_lessons.json (all 14 Maths modules).
Changes from round 1 (Mark, 6 Dec): structural items removed (handled in separate documents), Serious/Moderate/Minor renamed Priority A/B/C,
recommended answers already in the text, new questions added, every Mathematics module included."""
import json, re, docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
H = 'data/review_package_2026-12-04/'
S = H + 'source/'
OUT = H + 'Grade10_Teacher_Questions_Round2_Priority_A-B-C.docx'
d = docx.Document()
sec = d.sections[0]; sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = Inches(11), Inches(8.5)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, m, Inches(0.6))
st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(9)

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), color); tcPr.append(sh)
def para(text, bold=False, size=None, color=None, style=None):
    p = d.add_paragraph(style=style); r = p.add_run(text); r.bold = bold
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return p
BAD = re.compile(r'HANDOFF|ROUND2|r2-|r3t|r2_|flag-0|change record|records? [a-z]+_\d|\.md\b|\.json\b|\.js\b|journal item|id_ledger|lessonId|STATUS|retime3|jsonl|scripts/|Mark:|Mark\b', re.I)
def clean(s):
    parts = re.split(r'(?<=[.;:!?])\s+', (s or '').strip())
    return ' '.join(x for x in parts if not BAD.search(x))
def clip(s, n):
    s = clean(s); return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'

LEDGER = json.load(open(S + 'ledger_parsed.json'))
# Items taken out because they are handled in separate structural documents, or already answered by the teachers.
REMOVED_PHYS = {'PHYS-02': 'metre-bridge practical slot (Unit 3.2): now Question 1 of the separate Physics structural document',
                'PHYS-03': 'Lesson 9 Combined Circuits, keep or split (Unit 3.2): now Question 2 of the separate Physics structural document'}
CHEM_KEEP = {'CHEM-REAGENT-11', 'CHEM-TIMING-05', 'CHEM-TIMING-06'}   # still open after the Chemistry teachers' answers
SERIOUS = {'BIO-07', 'BIO-08', 'BIO-12', 'PHYS-11', 'PHYS-12', 'PHYS-13', 'PHYS-19', 'PHYS-20', 'PHYS-18', 'PHYS-16', 'CHEM-REAGENT-11'}
MINOR = {'M2', 'M3', 'M4', 'M5-2', 'M5-6', 'M5-8', 'M6-2', 'M6-3', 'M6-4', 'BIO-05', 'BIO-09', 'BIO-11', 'BIO-14', 'BIO-15', 'CHEM-TIMING-06'}
def prio(i): return 'A' if i in SERIOUS else 'C' if i in MINOR else 'B'

def status_line(i):
    r = LEDGER.get(i) or LEDGER.get(i + 'a') or {}
    s = (r.get('status') or '').upper()
    left = clean(r.get('left', ''))
    if s.startswith('APPLIED'): t = 'Already in the lesson text. '
    elif s.startswith('PARTLY'): t = 'Partly in the lesson text. ' + (('Still open: ' + clip(left, 260) + ' ') if left else '')
    elif s.startswith('NO_CHANGE'): t = 'Checked: no change needed. '
    else: t = 'Not yet in the lesson text; waiting for your answer. '
    return t

items = []   # dicts: id, prio, subject, where, found, answer, question, tag
subjects = [('Mathematics', 'math'), ('Biology', 'bio'), ('Chemistry', 'chem'), ('Physics', 'phys')]
for name, k in subjects:
    for x in json.load(open(S + f'review_{k}.json')):
        i = x['id']
        if k == 'phys' and i in REMOVED_PHYS: continue
        if k == 'chem' and i not in CHEM_KEEP: continue
        less = x.get('lessons'); less = ', '.join(map(str, less)) if isinstance(less, list) else str(less or '')
        items.append(dict(id=i, prio=prio(i), subject=name, where=f"{x['module']}, L{less}\n{clip(x['title'], 80)}",
            found=clip(x['issue'], 800), lesson_text=(lambda t: t if len(t) > 15 else '')(clip(x.get('evidence', ''), 380)),
            answer=status_line(i) + 'Recommended answer: ' + re.sub(r'^\s*RECOMMENDED ANSWER:?\s*', '', clip(x['recommendedFix'], 1500), flags=re.I), question=clip(x.get('questionForTeacher', ''), 400),
            tag='CHECKED' if x['confidence'] == 'high' else 'CONFIRM', new=False))
for name, k in subjects:
    try: new = json.load(open(S + f'review2_new_{k}.json'))
    except FileNotFoundError: continue
    for x in new:
        items.append(dict(id=x['id'], prio=x['priority'], subject=name, where=f"{x['module']}, {x.get('lessons', '')}\n{clip(x['title'], 80)}",
            found=clip(x['issue'], 800), lesson_text='', answer='Recommended answer (already in the current test or CFU draft): ' + clip(x['recommendedAnswer'], 900),
            question=clip(x['question'], 400), tag='NEW', new=True))
ids = [x['id'] for x in items]; assert len(ids) == len(set(ids))
cnt = lambda s, p: sum(1 for x in items if x['subject'] == s and x['prio'] == p)

para('Grade 10: Questions for Teachers, Round 2', True, 16)
para('Mathematics, Biology, Chemistry and Physics. Prepared by SeaVuria with Claude (AI), for teacher review. 6 December 2026. This replaces the 4 December list.', False, 9, '555555')
para('Colour key', True, 11)
kt = d.add_table(rows=1, cols=2); kt.style = 'Table Grid'; kt.autofit = False
for i, h in enumerate(['Colour', 'What it means']):
    c = kt.rows[0].cells[i]; c.text = h; c.paragraphs[0].runs[0].bold = True; shade(c, 'D9E2F3')
for fill, label, txt in [('C00000', 'Red heading', 'Priority A: a safety risk, an invented or unverified fact stated as true, or a science error. Answer these first.'),
                         ('BF8F00', 'Amber heading', 'Priority B: the lesson or test is hard to use as written (timing, scope, materials, repeated activities).'),
                         ('548235', 'Green heading', 'Priority C: wording, labels, level, or a point where we only ask you to confirm. Items where we found no problem are here too.'),
                         ('FFE699', 'Yellow number cell', 'CONFIRM or NEW: we need your answer. It depends on your school, lab or learners, or it came up while we revised the tests and CFUs.'),
                         ('C6E0B4', 'Green number cell', 'CHECKED: we already verified it against the lesson text. Object only if you disagree.'),
                         ('D9E2F3', 'Light blue', 'Table header row only. No meaning.'),
                         ('FFFFFF', 'No colour', 'Mathematics lesson-check tables at the end: tick OK or Change for each lesson.')]:
    r = kt.add_row().cells; r[0].text = label; r[1].text = txt; shade(r[0], fill)
    if fill in ('C00000', '548235', 'BF8F00'):
        for run in r[0].paragraphs[0].runs: run.font.color.rgb = RGBColor(255, 255, 255); run.bold = True
kt.columns[0].width = Inches(1.6); kt.columns[1].width = Inches(8.0)
for row in kt.rows:
    row.cells[0].width = Inches(1.6); row.cells[1].width = Inches(8.0)
    for c in row.cells:
        for pp in c.paragraphs:
            for run in pp.runs: run.font.size = Pt(9)
para('')
para('How to use this document', True, 11)
for t in ['Every item already carries a recommended answer, and that answer is already in the current lesson plans, tests and Checks for Understanding (CFUs). You do not have to type anything to agree. You only need to act where you disagree.',
          'In the last column tick Accept (the recommended answer stays as it is), Change (write what you want in the space) or Comment. If you have no objection, "Accept" is enough.',
          'Each row says whether the recommended answer is already in the lesson text, is only partly there, or still waits for your answer. Nothing is final until you have answered.',
          'Items marked CONFIRM depend on your knowledge of your school, lab or learners. Items marked CHECKED were verified against the lesson text. Items marked NEW came up while we revised the pre/post tests and wrote the CFUs.',
          'Lesson numbers are the numbers in each sub-strand\'s lesson sequence. Timings are in minutes. Where a lesson is an 80-minute double, we say so.']:
    d.add_paragraph(t, style='List Bullet')
tb = d.add_table(rows=1, cols=5); tb.style = 'Table Grid'
for i, h in enumerate(['Subject', 'Priority A', 'Priority B', 'Priority C', 'Total']):
    c = tb.rows[0].cells[i]; c.text = h; c.paragraphs[0].runs[0].bold = True; shade(c, 'D9E2F3')
for name, k in subjects:
    r = tb.add_row().cells; r[0].text = name; a, b, c = (cnt(name, p) for p in 'ABC'); r[1].text, r[2].text, r[3].text, r[4].text = str(a), str(b), str(c), str(a + b + c)
r = tb.add_row().cells; r[0].text = 'All'; r[1].text, r[2].text, r[3].text = (str(sum(x['prio'] == p for x in items)) for p in 'ABC'); r[4].text = str(len(items))
for c in r:
    for p in c.paragraphs:
        for run in p.runs: run.bold = True
para('')
para('What the priorities mean', True, 10)
for t in ['PRIORITY A: a safety risk, an invented or unverified fact stated as true, or a science error. Please answer these first.',
          'PRIORITY B: the lesson or test is hard to use as written (timing, scope beyond the KICD list, materials or scenarios not in the lesson plan, repeated activities).',
          'PRIORITY C: wording, labels, level, equipment availability with a fallback already given, and points where we only ask you to confirm. Items where we found no problem are listed here so you can see they were checked.']:
    d.add_paragraph(t, style='List Bullet')
para('')
para('What is not in this list', True, 10)
for t in ['Structural questions (adding, splitting or renumbering lessons) are in separate documents: Chemistry (the Unit 1.4 structure question, which the teachers will be asked again) and Physics (Unit 3.2: the metre-bridge practical and Lesson 9). The Physics items that are really those questions, PHYS-02 and PHYS-03, are left out here.',
          'Chemistry items your teachers already answered and we applied (including all the Unit 1.5 and Unit 1.3 items) are not repeated. Only the Chemistry points still open are listed, plus the new questions from the Atom, Salts and Acids and Bases tests.',
          'The Mathematics list your colleagues answered on 2 December is not repeated; edits A to D from it are already in the lesson plans. The Mathematics items below are the separate open items, plus a lesson check for every Mathematics sub-strand.']:
    d.add_paragraph(t, style='List Bullet')

widths = [0.5, 1.2, 2.5, 3.0, 1.5, 1.1]
HDR = ['#', 'Where', 'What we found', 'Recommended answer (already in the text)', 'Question for you', 'Your response']
def table(rows):
    t = d.add_table(rows=1, cols=6); t.style = 'Table Grid'; t.autofit = False
    for i, h in enumerate(HDR):
        c = t.rows[0].cells[i]; c.text = h; c.paragraphs[0].runs[0].bold = True; shade(c, 'D9E2F3')
    tr = t.rows[0]._tr; trPr = tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
    for it in rows:
        r = t.add_row().cells
        r[0].text = it['id']; r[1].text = it['where']
        r[2].text = f"[{it['tag']}] {it['found']}"
        if it.get('lesson_text'):
            p = r[2].add_paragraph(); x = p.add_run('Lesson text: ' + it['lesson_text']); x.italic = True; x.font.size = Pt(8)
        r[3].text = it['answer']; r[4].text = it['question']
        r[5].text = '☐ Accept\n☐ Change\n☐ Comment\n\n____________\n____________'
        shade(r[0], 'FFE699' if it['tag'] in ('CONFIRM', 'NEW') else 'C6E0B4')
        for c in r:
            for p in c.paragraphs:
                for run in p.runs:
                    if run.font.size is None: run.font.size = Pt(8.5)
    for i, w in enumerate(widths): t.columns[i].width = Inches(w)
    for row in t.rows:
        for i, w in enumerate(widths): row.cells[i].width = Inches(w)

COL = {'A': 'C00000', 'B': 'BF8F00', 'C': '548235'}
for name, k in subjects:
    d.add_page_break(); para(name, True, 13)
    for p in 'ABC':
        rows = [x for x in items if x['subject'] == name and x['prio'] == p]
        if not rows: continue
        para(f'{name}: Priority {p} ({len(rows)})', True, 11, COL[p]); table(rows); para('')
    if k == 'math':
        d.add_page_break(); para('Mathematics: lesson check for every sub-strand (14 sub-strands, %d lessons)' % sum(len(m['lessons']) for m in json.load(open(S + 'review2_math_lessons.json'))), True, 12)
        para('Please read the lesson list of each sub-strand and tick OK, or tick Change and write the lesson number and what should change. Where we saw a possible problem it is written in the fourth column. The four sub-strands that were added or split in the earlier round are marked.')
        for m in json.load(open(S + 'review2_math_lessons.json')):
            title = re.sub(r'^MATHEMATICS GRADE 10:\s*', '', m['title']).title()
            para(f"{m['module']}: {title}" + ('  (added or split earlier)' if any(l['flag'] is not None or False for l in m['lessons']) or m['module'] in ('math_2_6', 'math_2_9', 'math_3_1', 'math_3_2') else ''), True, 10)
            t = d.add_table(rows=1, cols=6); t.style = 'Table Grid'; t.autofit = False
            for i, h in enumerate(['Lesson', 'Title', 'Minutes', 'What it covers', 'Possible problem', 'Your response']):
                c = t.rows[0].cells[i]; c.text = h; c.paragraphs[0].runs[0].bold = True; shade(c, 'D9E2F3')
            trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); th.set(qn('w:val'), 'true'); trPr.append(th)
            for l in m['lessons']:
                r = t.add_row().cells; r[0].text = str(l['n']); r[1].text = clean(l['title']); r[2].text = l['duration'].replace(' minutes', ''); r[3].text = clip(l['summary'], 220); r[4].text = l['flag'] or ''
                r[5].text = '☐ OK   ☐ Change'
                for c in r:
                    for p in c.paragraphs:
                        for run in p.runs: run.font.size = Pt(8.5)
            ws = [0.55, 2.5, 0.6, 3.6, 1.6, 0.95]
            for i, w in enumerate(ws): t.columns[i].width = Inches(w)
            for row in t.rows:
                for i, w in enumerate(ws): row.cells[i].width = Inches(w)
            para('')
para('Still open (all subjects): the fourth rubric level, "Below Expectations", was written by the model. Please read the Below row in your subject and list any row whose wording needs a change.', False, 9)
d.save(OUT); print('saved', OUT, len(items), 'items')
