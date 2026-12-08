"""python3 -I prepost_dump.py <prepost_folder> -> misconception codes + question booklet text (for CFU authoring)"""
import sys, glob, docx
b = '/home/markk/ares/cbe-generation-system/data/pre_post_assessments/' + sys.argv[1] + '/'
d = docx.Document(glob.glob(b + '*TeacherGuide*.docx')[0])
for t in d.tables:
    if t.rows[0].cells[0].text.strip() == 'Code':
        for r in t.rows[1:]: print(r.cells[0].text, '|', r.cells[1].text)
        break
print('=== BOOKLET')
q = docx.Document(glob.glob(b + '*QuestionBooklet*.docx')[0])
for p in q.paragraphs:
    if p.text.strip(): print(p.text[:170])
