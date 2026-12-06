"""Convert the CFU draft .md files to .docx (headings, tables, code block, numbered lists, inline code/bold)."""
import re, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement('w:shd')
    s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol); tcPr.append(s)

def runs(par, text, size=10, bold=False):
    for part in re.split(r'(`[^`]+`|\*\*[^*]+\*\*)', text):
        if not part: continue
        if part.startswith('`'):
            r = par.add_run(part[1:-1]); r.font.name = 'Consolas'; r.font.size = Pt(size - 1)
        elif part.startswith('**'):
            r = par.add_run(part[2:-2]); r.bold = True; r.font.size = Pt(size)
        else:
            r = par.add_run(part); r.font.size = Pt(size); r.bold = bold

def convert(src, dst):
    d = Document(); sec = d.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = sec.page_height, sec.page_width
    for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(sec, m, Cm(1.8))
    st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
    for n, sz in (('Heading 1', 18), ('Heading 2', 14), ('Heading 3', 12)):
        h = d.styles[n]; h.font.name = 'Arial'; h.font.size = Pt(sz); h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    lines = open(src, encoding='utf8').read().split('\n'); i = 0
    content_w = sec.page_width - sec.left_margin - sec.right_margin
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            i += 1; buf = []
            while not lines[i].startswith('```'): buf.append(lines[i]); i += 1
            p = d.add_paragraph(); r = p.add_run('\n'.join(buf)); r.font.name = 'Consolas'; r.font.size = Pt(8.5)
            i += 1; continue
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'-+', c) for c in cells): rows.append(cells)
                i += 1
            n = len(rows[0]); t = d.add_table(rows=len(rows), cols=n); t.style = 'Table Grid'; t.autofit = False
            if n == 2: widths = [0.2, 0.8]
            elif n == 4: widths = [0.2, 0.1, 0.1, 0.6]
            else: widths = [1 / n] * n
            for ri, row in enumerate(rows):
                for ci, txt in enumerate(row):
                    c = t.cell(ri, ci); c.width = int(content_w * widths[ci]); c.text = ''
                    runs(c.paragraphs[0], txt, 9.5, bold=(ri == 0 or (n == 2 and ci == 0)))
                    if ri == 0: shade(c, 'D9E2F3')
                    elif n == 2 and ci == 0: shade(c, 'F2F2F2')
            for ci in range(n): t.columns[ci].width = int(content_w * widths[ci])
            d.add_paragraph(); continue
        m = re.match(r'(#+) (.*)', ln)
        if m: d.add_heading(m.group(2), level=len(m.group(1)))
        elif re.match(r'\d+\. ', ln):
            p = d.add_paragraph(style='List Number'); runs(p, re.sub(r'^\d+\. ', '', ln))
        elif ln.startswith('- '):
            p = d.add_paragraph(style='List Bullet'); runs(p, ln[2:])
        elif ln.strip():
            p = d.add_paragraph(); runs(p, ln)
        i += 1
    d.save(dst)

if __name__ == '__main__':
    convert(sys.argv[1], sys.argv[2])
