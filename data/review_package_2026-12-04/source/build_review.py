import json, docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
S='/tmp/claude-1001/s/686006783267/scratchpad/'
OUT='/home/markk/ares/cbe-generation-system/data/review_package_2026-12-04/Grade10_Teacher_Review_Recommended_Fixes.docx'
d=docx.Document()
sec=d.sections[0]; sec.orientation=WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = Inches(11), Inches(8.5)
for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(sec,m,Inches(0.6))
st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(9)
def shade(cell,color):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),color); tcPr.append(sh)
def para(text,bold=False,size=None,color=None,style=None):
    p=d.add_paragraph(style=style); r=p.add_run(text); r.bold=bold
    if size: r.font.size=Pt(size)
    if color: r.font.color.rgb=RGBColor.from_string(color)
    return p
import re
BAD=re.compile(r'HANDOFF|ROUND2|r2-|r3t|r2_|flag-0|change record|records? [a-z]+_\d|\.md\b|\.json\b|\.js\b|journal item|id_ledger|lessonId|STATUS',re.I)
def clean(s):
    parts=re.split(r'(?<=[.;:!?])\s+',(s or '').strip())
    return ' '.join(x for x in parts if not BAD.search(x))
def clip(s,n):
    s=clean(s); return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+' …'
SUBJ=[('Mathematics','math',[ 'M' ]),('Biology','bio',[]),('Chemistry','chem',[]),('Physics','phys',[])]
data={k:json.load(open(S+f'review_{k}.json')) for _,k,_ in SUBJ}

SERIOUS={'CHEM-REAGENT-01','CHEM-REAGENT-02','CHEM-REAGENT-03','CHEM-REAGENT-04','CHEM-REAGENT-09','BIO-07','BIO-08','BIO-12','PHYS-11','PHYS-12','PHYS-13','PHYS-19','PHYS-20','PHYS-18','PHYS-16'}
MINOR={'M2','M3','M4','M5-2','M5-6','M5-8','M6-2','M6-3','M6-4','BIO-05','BIO-09','BIO-11','BIO-14','BIO-15','CHEM-TIMING-05','CHEM-TIMING-06','CHEM-REAGENT-05','CHEM-REAGENT-06','CHEM-REAGENT-10','CHEM-REAGENT-12','CHEM-REAGENT-13','PHYS-08','PHYS-09','PHYS-21'}
def sev(i): return 'Serious' if i in SERIOUS else 'Minor' if i in MINOR else 'Moderate'
allids=[x['id'] for k in data for x in data[k]]
assert len(allids)==len(set(allids))==83, len(allids)
safety_words=('chlorine','bromine','cyclohexane','barium','lead','lithium','sodium','hazard','safety')
para('Grade 10: Open Items and Recommended Fixes for Teacher Review',True,16)
para('Mathematics, Biology, Chemistry and Physics. Prepared by Claude (AI), proposed for teacher review. 4 December 2026.',False,9,'555555')
para('How to use this document',True,11)
for t in ['Each row is one open item in the lesson plans. We read the lesson text, found the problem and wrote a recommended fix.',
          'In the last column mark Agree (use our fix), Change (type what you want) or Comment. If you have no change, "Agree" is enough.',
          'Nothing here has been changed in the lesson plans yet. We change them only after your answer.',
          'Items marked CONFIRM depend on your knowledge of your school, lab or learners; we could not settle them from the documents. Items marked CHECKED were verified against the lesson text, for example by recomputing the numbers.',
          'Lesson numbers are the numbers in each sub-strand\'s lesson sequence. Timings are in minutes. Where a lesson is an 80-minute double, we say so.']:
    d.add_paragraph(t,style='List Bullet')
tb=d.add_table(rows=1,cols=5); tb.style='Table Grid'
for i,h in enumerate(['Subject','Serious','Moderate','Minor','Total']):
    c=tb.rows[0].cells[i]; c.text=h; c.paragraphs[0].runs[0].bold=True; shade(c,'D9E2F3')
for name,k,_ in SUBJ:
    r=tb.add_row().cells; a=data[k]; r[0].text=name; r[1].text=str(sum(sev(x['id'])=='Serious' for x in a)); r[2].text=str(sum(sev(x['id'])=='Moderate' for x in a)); r[3].text=str(sum(sev(x['id'])=='Minor' for x in a)); r[4].text=str(len(a))
para('')
para('How items are grouped',True,10)
for t in ['SERIOUS: a safety risk, an invented or unverified fact stated as true, or a science error. Please answer these first.','MODERATE: the lesson is hard to teach as written (timing, repeated activities, scope) or uses invented teaching data.','MINOR: wording, labels, equipment availability with a fallback already given, and items where we only ask you to confirm. Items with no problem found are listed as minor so you can see they were checked.']:
    d.add_paragraph(t,style='List Bullet')
para('')
para('Every item carries our proposed fix. If you agree, tick Agree and we apply it exactly as written; if not, tick Change and tell us what you want instead.',False,9)
para('Safety first (Chemistry). Please read these before anything else: learners prepare chlorine gas in Chem 1.5 L17 and L18; groups handle chlorine water, bromine water and cyclohexane in L19; learners handle lithium and sodium in L3 and L4. See the Chemistry items marked REAGENT.',True,9,'C00000')
para('Also: Chem 1.4 says 920 minutes (23 periods) in its heading, but its 13 lessons add up to 960 minutes (24 periods); the teacher list repeated the 920. Math 2.9: "about 1.8 km" should probably read 1.9 km (L5 and L10).',False,9)
widths=[0.5,1.1,2.6,3.1,1.5,1.0]
def table(items,subject):
    t=d.add_table(rows=1,cols=6); t.style='Table Grid'; t.autofit=False
    for i,h in enumerate(['#','Where','What we found','Recommended fix','Question for you','Your response (Agree / Change / Comment)']):
        c=t.rows[0].cells[i]; c.text=h; c.paragraphs[0].runs[0].bold=True; shade(c,'D9E2F3')
    tr=t.rows[0]._tr; trPr=tr.get_or_add_trPr(); th=OxmlElement('w:tblHeader'); th.set(qn('w:val'),'true'); trPr.append(th)
    for it in items:
        r=t.add_row().cells
        r[0].text=it['id']
        lessons=it.get('lessons'); lessons=', '.join(map(str,lessons)) if isinstance(lessons,list) else str(lessons or '')
        r[1].text=f"{it['module']}, L{lessons}\n{clip(it['title'],80)}"
        tag='CHECKED' if it['confidence']=='high' else 'CONFIRM'
        r[2].text=f"[{tag}] {clip(it['issue'],900)}"
        if it.get('evidence'): 
            p=r[2].add_paragraph(); x=p.add_run('Lesson text: '+clip(it['evidence'],420)); x.italic=True; x.font.size=Pt(8)
        r[3].text=clip(it['recommendedFix'],1800)
        r[4].text=clip(it.get('questionForTeacher',''),400)
        r[5].text='☐ Agree   ☐ Change   ☐ Comment'
        if any(w in (it['issue']+it['title']).lower() for w in ('chlorine','bromine','cyclohexane')) and subject=='Chemistry': shade(r[0],'F8CBAD')
        elif tag=='CONFIRM': shade(r[0],'FFF2CC')
        else: shade(r[0],'E2EFDA')
        for c in r:
            for p in c.paragraphs:
                for run in p.runs:
                    if run.font.size is None: run.font.size=Pt(8.5)
    for i,w in enumerate(widths): t.columns[i].width=Inches(w)
    for row in t.rows:
        for i,w in enumerate(widths): row.cells[i].width=Inches(w)
for name,k,_ in SUBJ:
    d.add_page_break(); para(name,True,13)
    for level,col in (('Serious','C00000'),('Moderate','BF8F00'),('Minor','548235')):
        items=[x for x in data[k] if sev(x['id'])==level]
        if not items: continue
        para(f'{name}: {level} ({len(items)})',True,11,col)
        table(items,name)
        para('')
# M4 appendix
d.add_page_break(); para('Appendix: Mathematics lessons added or split in Round 2 (read as a set)',True,13)
para('These four sub-strands were drafted by the model and have not been read as a set. Please read them and list any lesson number that needs a change. One line per lesson; a note appears where we saw a possible problem.')
m4=json.load(open(S+'review_math_m4.json'))
for mod,lst in m4.items():
    para(mod,True,10)
    t=d.add_table(rows=1,cols=5); t.style='Table Grid'; t.autofit=False
    for i,h in enumerate(['Lesson','Title','What it covers','Possible problem','Your response (OK / Change)']):
        c=t.rows[0].cells[i]; c.text=h; c.paragraphs[0].runs[0].bold=True; shade(c,'D9E2F3')
    for l in lst:
        r=t.add_row().cells; r[0].text=str(l['lesson']); r[1].text=l['title']; r[2].text=l['summary']; r[3].text=l.get('flag') or ''; r[4].text='☐ OK   ☐ Change'
        for c in r:
            for p in c.paragraphs:
                for run in p.runs: run.font.size=Pt(8.5)
    for i,w in enumerate([0.6,2.2,3.6,2.3,1.1]): t.columns[i].width=Inches(w)
    for row in t.rows:
        for i,w in enumerate([0.6,2.2,3.6,2.3,1.1]): row.cells[i].width=Inches(w)
para('')
para('Still open from the earlier list (all subjects): the fourth rubric level, "Below Expectations", was written by the model. Please read the Below row in your subject and list any row whose wording needs a change.',False,9)
d.save(OUT); print('saved',OUT)
