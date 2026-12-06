"""Build the Word document and sample two-part slides for one or more sub-strand CFU JSON files.
usage: python3 -I build_cfu_outputs.py bio_3_1 [bio_2_1 ...]   (reads substrands/<module>.json, writes outputs/)
Slides use the approved template SeaVuria_CFU_TwoPart_Mockup_v3.pptx; only text changes. DRAFT, not for teachers' decks."""
import sys, os, json, copy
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
    for c in j['cfus']:
        d.add_heading(f"L{c['lesson']} ({c['when'][0].lower() + c['when'][1:].rstrip('.')})", 2)
        rows = [['Label', 'CHECK FOR UNDERSTANDING'], ['Big idea checked', c['bigIdea']], ['Misconception targeted', f"{c['code']}: {c['codeText']}"], ['Question', c['question']]]
        rows += [[k, o] for k, o in zip('ABCD', c['options'])]
        rows += [['Answer', c['answer']], ['Wrong answers', ' '.join(f"{w['opt']}: {w['code']} ({w['text'].rstrip('.')})." for w in c['wrong'])],
                 ['Reasoning prompt', 'I chose ___ because ___.'], ['If many miss it', c['ifs'][1] if len(c['ifs']) > 1 else c['ifs'][0]]]
        table(d, rows, [0.2, 0.8], content_w=cw)
        d.add_paragraph('Pre/post check: ' + c['prepostCheck'] + (' Teacher check: ' + c['teacherCheck'] if c.get('teacherCheck') else ''))
    d.add_heading('Findings for Mark', 2)
    for f in j.get('findings', []): d.add_paragraph(f, style='List Number')
    d.add_paragraph('Each CFU follows the guide: Kenyan context, plain English, only taught vocabulary, four options, each wrong option tied to one code. Teachers should check the level.')
    d.save(out)

def footer(j, c): return f"© 2026 SeaVuria and ARES Education · CC BY-NC 4.0 · {j['subject']} G10 · {j['unit']} · DRAFT SAMPLE L{c['lesson']}"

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
        settext(a, 'Text 26', footer(j, c)); settext(b, 'Text 2', c['phaseTag']); settext(b, 'Text 7', c['question']); settext(b, 'Text 29', footer(j, c))
        na = ('TIME: 2 minutes\n\nBIG IDEA BEING CHECKED: ' + c['bigIdea'] + '\n\nDO\n• Show the slide. Give 30 seconds of silent thinking.\n• Say "show me." Every student holds up a letter card (A–D) or 1–4 fingers at the same time.\n• Scan the room and roughly count each answer.\n\n'
              'LOOK FOR\n• Correct answer: ' + c['correctNote'] + '\n\nWHAT EACH WRONG ANSWER MEANS\n' + '\n'.join(f"• {w['opt']}: Targets {w['code']}: {w['text']}" for w in c['wrong']) +
              '\n\nNEXT\n• Do NOT say the answer yet. Go straight to the next slide (Part 2: Why did you choose that?).')
        nb = ('TIME: 3 minutes (follows straight on from Part 1)\n\nPURPOSE\n• Part 1 showed WHAT students think. Part 2 shows WHY. A right letter can be a lucky guess; the reasons tell you what to reteach.\n\n'
              'DO\n• Keep the answer secret.\n• 1 minute: partners use the sentence frame "I chose __ because __."\n• 1 minute: ask ONE student from each answer group to read their sentence. Start with the wrong-answer groups.\n• 30 seconds: "If you changed your mind, show me your new answer." Everyone shows again at once.\n\n'
              'LOOK FOR\n' + '\n'.join('• ' + r for r in c['reasonLooks']) + '\n• A student who chose the right letter but gives a size, taste or guess reason counts as NOT YET.\n\n'
              'IF… (after the second show)\n' + '\n'.join('• ' + i for i in c['ifs']) + '\n• Then continue with ' + c['nextActivity'] + '.')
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
