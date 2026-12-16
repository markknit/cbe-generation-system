"""Build the Word document and sample two-part slides for one or more sub-strand CFU JSON files.
usage: python3 -I build_cfu_outputs.py bio_3_1 [bio_2_1 ...]   (reads substrands/<module>.json, writes outputs/)
Slides use the approved template SeaVuria_CFU_TwoPart_Mockup_v3.pptx; only text changes. DRAFT, not for teachers' decks."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import attribution_ooxml as ATTR   # Level 3 footer from config/attribution.yaml (2026-12-16; was hard-coded)
import sys, os, json, copy, re
sys.path.insert(0, '/tmp/claude-1001/s/533675135542/scratchpad/pylib')
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from pptx import Presentation

BASE = '/home/markk/ares/cbe-generation-system/'
HERE = BASE + 'data/cfu_pilot_2026-12-06/'
TEMPLATE = BASE + 'SeaVuria_CFU_TwoPart_Mockup_v3.pptx'

def shade(cell, col):
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), col); cell._tc.get_or_add_tcPr().append(s)

def put(cell, text, bold=False, size=9.5):
    cell.text = ''; r = cell.paragraphs[0].add_run(text); r.bold = bold; r.font.size = Pt(size)

def table(d, rows, widths, header=False, content_w=None):
    t = d.add_table(rows=len(rows), cols=len(widths)); t.style = 'Table Grid'; t.autofit = False
    for ri, row in enumerate(rows):
        for ci, txt in enumerate(row):
            c = t.cell(ri, ci); c.width = int(content_w * widths[ci]); put(c, txt, bold=(header and ri == 0) or (not header and ci == 0))
            if header and ri == 0: shade(c, 'D9E2F3')
            elif not header and ci == 0: shade(c, 'F2F2F2')
    for ci in range(len(widths)): t.columns[ci].width = int(content_w * widths[ci])
    d.add_paragraph()

def build_docx(j, out):
    d = Document(); sec = d.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = sec.page_height, sec.page_width
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, m, Cm(1.8))
    st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(10)
    for n, sz in (('Heading 1', 18), ('Heading 2', 14)):
        h = d.styles[n]; h.font.name = 'Arial'; h.font.size = Pt(sz); h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    cw = sec.page_width - sec.left_margin - sec.right_margin
    d.add_heading(f"CFU drafts: {j['subject']} {j['module'].split('_',1)[1].replace('_','.')} {j['unit']} (draft)", 1)
    d.add_paragraph('Status: DRAFT for Mark and teacher check. Not in the lesson data (no CFU field yet; coordination issue 25). Format from Lesson_Sequence_Package_Guide_for_Mark.docx. '
                    f"Codes from the pre/post set {j.get('prepost') or '(none: see findings)'}.")
    d.add_heading('Decision per lesson', 2)
    rows = [['Lesson', 'Length', 'CFU?', 'Reason']]
    cf = {c['lesson']: c for c in j['cfus']}
    for l in j['lessons']:
        rows.append([f"L{l['lesson']} {l.get('title','')}", l.get('duration', ''), '1' if l['cfu'] else 'None', l.get('reason') or ('Big idea completed: ' + cf[l['lesson']]['bigIdea'].split('. ')[0].rstrip('.') + '.')])
    table(d, rows, [0.22, 0.1, 0.07, 0.61], header=True, content_w=cw)
    d.add_paragraph(f"Total: {len(j['cfus'])} CFUs for {len(j['lessons'])} lessons. None sits right after collected written work.")
    # r3 #2 (Priority 2 teacher questions, accepted 2026-12-14): one check per 40-minute lesson, first question only when short.
    d.add_paragraph('Timing: each 40-minute lesson keeps one check for understanding (about 4 minutes). When time is short, or when about 8 in 10 learners got the first question right, give only the first question (about 1.5 minutes) and skip the second.')
    for c in j['cfus']:
        d.add_heading(f"L{c['lesson']} ({c['when'][0].lower() + c['when'][1:].rstrip('.')})", 2)
        rows = [['Label', 'CHECK FOR UNDERSTANDING'], ['Big idea checked', c['bigIdea']], ['Misconception targeted', f"{c['code']}: {c['codeText']}"], ['Question', c['question']]]
        rows += [[k, o] for k, o in zip('ABCD', c['options'])]
        rows += [['Answer', c['answer']], ['Wrong answers', ' '.join(f"{w['opt']}: {w['code']} ({w['text'].rstrip('.')})." for w in c['wrong'])],
                 ['Reasoning prompt', 'I chose ___ because ___.'], ['If many miss it', c['ifs'][1] if len(c['ifs']) > 1 else c['ifs'][0]]]
        table(d, rows, [0.2, 0.8], content_w=cw)
        d.add_paragraph('Pre/post check: ' + c['prepostCheck'] + (' Teacher check: ' + c['teacherCheck'] if c.get('teacherCheck') else ''))
    if j.get('reserveCfus'):
        d.add_heading('Reserve CFUs (not built into decks)', 2)
        d.add_paragraph('A 40-minute lesson allows one CFU. These were drafted as a second CFU and are kept here so nothing is lost; the cfus list above is what the decks build.')
        for c in j['reserveCfus']:
            d.add_heading(f"L{c['lesson']} reserve ({c['when'][0].lower() + c['when'][1:].rstrip('.')})", 2)
            rows = [['Why held back', c['reserveReason']], ['Big idea checked', c['bigIdea']], ['Misconception targeted', f"{c['code']}: {c['codeText']}"], ['Question', c['question']]]
            rows += [[k, o] for k, o in zip('ABCD', c['options'])]
            rows += [['Answer', c['answer']]]
            table(d, rows, [0.2, 0.8], content_w=cw)
    d.add_heading('Findings for Mark', 2)
    for f in j.get('findings', []): d.add_paragraph(f, style='List Number')
    d.add_paragraph('Each CFU follows the guide: Kenyan context, plain English, only taught vocabulary, four options, each wrong option tied to one code. Teachers should check the level.')
    ATTR.set_python_docx_footer(d, font='Arial', size_pt=8)   # Level 3 footer on every page
    d.save(out)


def clip(t, n):
    """Keep whole sentences up to about n words (never cut mid-sentence; if the first sentence is longer, cut at n words)."""
    t = ' '.join(t.split()); out = []; cnt = 0
    for sent in re.split(r'(?<=[.?!])\s+', t):
        w = len(sent.split())
        if cnt + w > n and out: break
        out.append(sent); cnt += w
    r = ' '.join(out); ws = r.split()
    if len(ws) <= n: return r
    r = ' '.join(ws[:n]).rstrip(',;:.')
    return r + ('"' if r.count('"') % 2 else '') + ' …'

def code_label(j, code):
    # Mark, 2026-12-06 (teacher review): keep the unit codes M1-M8/SF; add the unit name when a deck covers more than one unit.
    return f"{j['unit']} {code}" if j.get('multi_unit') and code != 'SF' else code

def notes(j, c):
    """Speaker notes of about 100 words per slide (teachers read them mid-lesson). The full detail stays in the Word document."""
    wrong = ' '.join(f"{w['opt']} = {code_label(j, w['code'])}, {clip(w['text'].rstrip('.'), 14)}." for w in c['wrong'])
    na = (f"1.5 min. Checking: {clip(c['bigIdea'], 22)}\n"
          "Show the slide. 30 seconds of silent thinking, then everyone holds up A to D together. Note the pattern. Do not give the answer.\n"
          f"Correct: {clip(c['correctNote'], 22)}\nWrong answers: {wrong}")
    ifs = c['ifs']
    nb = ("2.5 min. Pairs say: \"I chose __ because __.\" Hear one learner from each answer group, wrong groups first.\n"
          f"Listen for: {clip(c['reasonLooks'][0], 20)} A right letter with a guess for a reason is NOT YET.\n"
          f"If: {clip(ifs[0], 20)} {clip(ifs[1], 32) if len(ifs) > 1 else ''}\nThen: {c['nextActivity']}.")
    return na, nb

def footer_suffix(j, c): return f" · {j['subject']} G10 · {j['unit']} · L{c['lesson']}"

def footer(j, c): return ATTR.load()['footer'] + footer_suffix(j, c)   # plain text form (for logs/tests)

def build_pptx(j, out):
    prs = Presentation(TEMPLATE); s1, s2 = prs.slides[0], prs.slides[1]
    def clone(src):
        s = prs.slides.add_slide(prs.slide_layouts[0])
        for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
        for el in src.shapes._spTree:
            if el.tag.endswith('}nvGrpSpPr') or el.tag.endswith('}grpSpPr'): continue
            s.shapes._spTree.append(copy.deepcopy(el))
        R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed'
        for rel in src.part.rels.values():
            if 'image' in rel.reltype:
                n = s.part.relate_to(rel.target_part, rel.reltype)
                for b in s.shapes._spTree.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'):
                    if b.get(R) == rel.rId: b.set(R, n)
        bg = src._element.cSld.find('{http://schemas.openxmlformats.org/presentationml/2006/main}bg')
        if bg is not None: s._element.cSld.insert(0, copy.deepcopy(bg))
        return s
    def settext(slide, name, text):
        for sh in slide.shapes:
            if sh.name == name:
                ps = sh.text_frame.paragraphs[0]; ps.runs[0].text = text
                for r in ps.runs[1:]: r.text = ''
                return
        raise KeyError(name)
    for c in j['cfus']:
        if len(c['question']) > 115 or max(map(len, c['options'])) > 85: print('  WARN length L%d: q=%d maxopt=%d' % (c['lesson'], len(c['question']), max(map(len, c['options']))))
        a, b = clone(s1), clone(s2)
        settext(a, 'Text 2', c['phaseTag']); settext(a, 'Text 5', c['question'])
        settext(a, 'Text 8', f"PART 1 OF 2: ANSWER  ·  Draft question – Grade 10 {j['subject']}, {j['unit']}, L{c['lesson']}")
        for n, o in zip(('Text 12', 'Text 16', 'Text 20', 'Text 24'), c['options']): settext(a, n, o)
        settext(b, 'Text 2', c['phaseTag']); settext(b, 'Text 7', c['question'])
        for sl, nm in ((a, 'Text 26'), (b, 'Text 29')):   # Level 3 footer, names hyperlinked
            ATTR.pptx_set_text_frame(next(sh for sh in sl.shapes if sh.name == nm), ATTR.footer_segments(), suffix=footer_suffix(j, c))
        na, nb = notes(j, c)
        a.notes_slide.notes_text_frame.text = na; b.notes_slide.notes_text_frame.text = nb
    lst = prs.slides._sldIdLst
    for sid in list(lst)[:2]: prs.part.drop_rel(sid.rId); lst.remove(sid)
    prs.save(out)

if __name__ == '__main__':
    os.makedirs(HERE + 'outputs', exist_ok=True)
    for mod in sys.argv[1:]:
        j = json.load(open(HERE + f'substrands/{mod}.json'))
        stem = f"{j['subject']}_{j['unit'].replace(' ', '_')}_CFUs"
        build_docx(j, HERE + f'outputs/{stem}.docx'); build_pptx(j, HERE + f'outputs/{stem}.pptx'); print('built', stem)
