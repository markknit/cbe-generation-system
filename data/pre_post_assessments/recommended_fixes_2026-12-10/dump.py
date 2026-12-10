import sys, docx
from docx.document import Document
from docx.oxml.ns import qn
d = docx.Document(sys.argv[1])
body = d.element.body
for ch in body.iterchildren():
    if ch.tag == qn('w:p'):
        t = ''.join(x.text or '' for x in ch.iter(qn('w:t')))
        if t.strip(): print('P:', t)
    elif ch.tag == qn('w:tbl'):
        tbl = docx.table.Table(ch, d)
        for r in tbl.rows:
            cells=[]
            for c in r.cells:
                if not cells or c.text!=cells[-1]: cells.append(c.text.replace('\n',' / '))
            print('T:', ' | '.join(cells))
        print('--endtable--')
