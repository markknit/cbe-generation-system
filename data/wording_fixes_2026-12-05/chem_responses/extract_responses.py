import sys, docx
from docx.table import Table
from docx.text.paragraph import Paragraph
def red(r):
    c = r.font.color
    try: return c is not None and c.rgb is not None and str(c.rgb).upper() in ('FF0000','C00000','E00000','CC0000','FF0000')
    except Exception: return False
def ptext(p):
    out=[]; cur=None; buf=''
    for r in p.runs:
        isr = red(r)
        if isr!=cur:
            if buf: out.append(('[[RED: '+buf+']]') if cur else buf)
            buf=''; cur=isr
        buf+=r.text
    if buf: out.append(('[[RED: '+buf+']]') if cur else buf)
    return ''.join(out)
d=docx.Document(sys.argv[1])
for el in d.element.body.iterchildren():
    if el.tag.endswith('}p'):
        t=ptext(Paragraph(el,d))
        if t.strip(): print(t)
    elif el.tag.endswith('}tbl'):
        for r in Table(el,d).rows:
            seen=[];row=[]
            for c in r.cells:
                if c._tc in seen: continue
                seen.append(c._tc); row.append(' / '.join(ptext(p) for p in c.paragraphs if p.text.strip()))
            print(' | '.join(row))
