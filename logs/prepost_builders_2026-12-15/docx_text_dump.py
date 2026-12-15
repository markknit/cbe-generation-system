"""Text dump of a docx: body paragraphs and tables in order, plus every header/footer part. Usage: dump.py file.docx"""
import sys, docx
from docx.table import Table
from docx.text.paragraph import Paragraph
def body(el, parent, out):
    for e in el:
        if e.tag.endswith('}p'): out.append('P: ' + Paragraph(e, parent).text)
        elif e.tag.endswith('}tbl'):
            for r in Table(e, parent).rows:
                out.append('R: ' + ' | '.join(' / '.join(p.text for p in c.paragraphs) for c in r.cells))
d = docx.Document(sys.argv[1]); out = []
body(d.element.body, d._body, out)
for i, s in enumerate(d.sections):
    for name in ('header','first_page_header','even_page_header','footer','first_page_footer','even_page_footer'):
        part = getattr(s, name)
        if part.is_linked_to_previous: continue
        for p in part.paragraphs: out.append(f'{name}[{i}]: ' + p.text)
print('\n'.join(out))
