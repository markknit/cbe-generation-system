import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
OUT='/home/markk/ares/cbe-generation-system/data/review_package_2026-12-04/Covering_Email_and_Note_FOR_REVIEW_2026-12-06.docx'
d=docx.Document()
s=d.sections[0]
for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(s,m,Inches(0.8))
d.styles['Normal'].font.name='Arial'; d.styles['Normal'].font.size=Pt(10)
def shade(c,col):
    p=c._tc.get_or_add_tcPr(); h=OxmlElement('w:shd'); h.set(qn('w:val'),'clear'); h.set(qn('w:color'),'auto'); h.set(qn('w:fill'),col); p.append(h)
def P(t,b=False,sz=None,col=None):
    p=d.add_paragraph(); r=p.add_run(t); r.bold=b
    if sz: r.font.size=Pt(sz)
    if col: r.font.color.rgb=RGBColor.from_string(col)
    return p
def B(t): d.add_paragraph(t,style='List Bullet')
def table(head,rows,w):
    t=d.add_table(rows=1,cols=len(head)); t.style='Table Grid'; t.autofit=False
    for i,h in enumerate(head):
        c=t.rows[0].cells[i]; c.text=h; c.paragraphs[0].runs[0].bold=True; shade(c,'D9E2F3')
    for r in rows:
        cs=t.add_row().cells
        for i,x in enumerate(r): cs[i].text=x
    for i,x in enumerate(w): t.columns[i].width=Inches(x)
    for row in t.rows:
        for i,x in enumerate(w):
            row.cells[i].width=Inches(x)
            for p in row.cells[i].paragraphs:
                for run in p.runs: run.font.size=Pt(9)
    d.add_paragraph()

P('FOR REVIEW: covering email and its attachment (not sent)',True,14,'C00000')
P('Part 1 is the email text. Part 2 (from the next page) is the attachment: the Covering Note to Teachers. Nothing has been sent; no recipients are set.',False,9,'555555')
P('Part 1: Email',True,12)
P('Subject: Grade 10 lesson plans: what has changed, and 9 questions for you',True)
P('Dear colleagues,')
P('Thank you for your review of the Grade 10 lesson plans. The attached covering note goes with the 46-page list of open items you received earlier. It says what we have already changed and asks 9 short questions that only you can answer.')
P('In short:')
B('We applied the fixes in the list that were wording, safety, availability and re-timing changes (Biology, Physics, Mathematics). No lesson was added, removed or renumbered.')
B('For Chemistry we applied only the safe wording and timing fixes. Anything that depends on how Chemistry 1.4 and 1.5 are structured is not changed yet; it waits for your answers to the Chemistry questions sent separately.')
B('Every earlier version of every lesson is kept, so any change can be undone. If you prefer the old text for a lesson, tell us the lesson number.')
B('Please answer against the revised lesson plans, not the text in the 46-page list.')
P('How to reply: return the note with the boxes ticked, or reply with the question numbers and say who answered. We apply nothing further until we have your answer.')
P('Kind regards,')
P('Mark')
P('Attachment: Covering Note to Teachers (Part 2 below).',False,9,'555555')
d.add_page_break()
P('Part 2: Attachment',True,12,'C00000')
RESP='☐ Agree  ☐ Change  ☐ Comment'

P('Grade 10 lesson plans: what has changed, and what we need from you',True,16)
P('Covering note to the 46-page list of open items. Mathematics, Biology, Chemistry and Physics. Prepared by Claude (AI) for teacher review. 5 December 2026.',False,9,'555555')

P('1. In short',True,12)
B('We have applied the fixes you agreed to in the list: wording, safety and availability notes, and re-timing of overfull lessons. Nothing was added, removed or renumbered, and no lesson identifier changed.')
B('Chemistry: we applied only the safe wording and timing fixes (section 3). Anything that depends on how Chemistry 1.4 and 1.5 are structured is NOT changed, and waits for your answers to the separate Chemistry questions.')
B('Every earlier version of every lesson is kept, so any change can be undone. If you prefer the old text for a lesson, tell us the lesson number.')
B('Please read the lesson plans in the folder now; answer the questions below against the revised text, not the text in the 46-page list.')

P('2. Lessons already revised (re-timing and trimming)',True,12)
table(['Subject','Lessons revised','What changed'],[
 ['Biology','1.3 L3, L7','Practical parts re-timed so each phase fits its minutes.'],
 ['Physics','3.2 L5, L8, L9; 1.4 L8; 4.2 L3, L4, L6','Over-full lessons trimmed or re-timed; optional items moved to homework (for example the Mars and Jupiter T²/r³ calculation in 4.2 L4).'],
 ['Mathematics','3.1 L16; 2.3 L5 (partly), L8','Content trimmed to fit. In 2.3 L5, the Wanjiku question and the Consolidation Check are now a printed take-home sheet marked before Lesson 6.'],
 ['Mathematics (your list of 2 December)','2.2 L3; 2.5 L5; 2.6 L10; 2.8 L7','Your answers are applied. 2.2 L3 and 2.8 L7: an optional line (shared device, projector or geometry app; a video or vector game). 2.5 L5: nonagon and decagon examples added (a real content change; its Quick Check was updated). 2.6 L10: the project is out-of-class work. No unit was removed.'],
 ['Biology, Physics, Mathematics','also 1.2, 2.3 (Bio); 3.2 (Phys); 3.2, 2.6 (Maths)','Smaller fixes: iodine fallback; KSh 25 labelled as an assumed teaching figure; estimate labels; several lessons re-timed.'],
],[1.3,2.3,3.3])
P('Quick Check quizzes were rewritten for the 11 lessons whose content changed. A reader checked each against the revised lesson; a few questions were then corrected by hand.')

P('3. Chemistry: safe fixes applied today',True,12)
table(['Item','Where','What we did'],[
 ['Unit total time','Chem 1.4','The unit said 920 minutes (23 periods). Its 13 lessons add up to 960 minutes (24 periods). Corrected.'],
 ['Diamond demonstration','Chem 1.4 L1, L3, L4, L7 and the unit introduction','"Replica or genuine diamond chip" could not support a scratch test. Now: the teacher holds a diamond-tipped glass-cutter wheel or tile blade and scratches glass; learners watch. A photograph or video is the fallback.'],
 ['Chemicals not available or hazardous','Chem 1.5 L5, L11, L12, L18, L19, L21; Chem 1.3 L10','Fallback sentences if silver nitrate, nitric acid or calcium are not available; hydrogen peroxide demonstration marked optional; iron(III) chloride photo card; tap-water silver nitrate test marked as a teacher demonstration; chlorine water, bromine water and acidified Jik are dispensed by the teacher in small portions.'],
 ['Cyclohexane / hexane','Chem 1.5 L19 and the answer text','Removed (flammable). Starch alone shows free iodine. The model answer no longer mentions a cyclohexane layer.'],
 ['Observe-phase arithmetic','Chem 1.3 L10','Part B now runs during the 10-minute browning wait, so Observe = 20 + 5 = 25 minutes. The "5" is our reading (completing the Colour Table and wiping down); please confirm.'],
 ['Time plans','Chem 1.2, 1.4, 2.1, 3.1 (30 lessons)','A one-line "Provisional time plan (to be confirmed by teachers)" was added to the lessons that had none, adding up to 40 or 80 minutes. Chem 1.3 and 1.5 are left until their lesson sets are settled.'],
],[1.4,1.8,3.7])
P('Not changed: adding a structures lesson to Chem 1.4; repeated practicals in Chem 1.5 (magnesium in water, sodium and lithium in water, bleaching, silver nitrate test and others); whether learners or the teacher prepare chlorine and handle sodium and lithium; sulphur and phosphorus burning; the silicon data card; the source for the data tables. These wait for the Chemistry questions document.',False,9)

P('4. Questions for you',True,12)
P('Tick one box in each row, or write what you want. "Agree" means: use our proposal.',False,9)
Q=[
 ('Q1','Physics 3.2 metre bridge','The metre-bridge practical needs its own slot. L8 now has a 2-minute teacher demonstration of one reading (R = 10 ohm, l = 40 cm gives X = 6.7 ohm). Proposal: run the practical as a teacher-led 40-minute lesson in a spare period, with the L8 demonstration as the fallback. If there is no spare period, we would add a new lesson after L8 (this renumbers L9 to L12 and needs more work). Do you have a spare period, and metre bridges and galvanometers for every pair?'),
 ('Q2','Biology and Chemistry time plans','Biology lessons without minutes (73) and Chemistry lessons (30) now carry a provisional plan built from the minutes already in the lesson; the rest is estimate. Please confirm or correct them with a stopwatch where you can.'),
 ('Q3','Over-full lessons','Biology 2.1 L8 (about 85 minutes in 80); Biology 2.2 L7 (82) and L8 (74, no room for moves not written down); Chemistry 1.4 L7 (about 83, trimmed 1 to 3 minutes per phase to fit 80). What should go?'),
 ('Q4','Conflicting times in the text','Biology 2.2 L3 (Observe 25 minutes in the learner text, 15 in the teacher moves); Biology 2.2 L5 (Predict 3 or 5 minutes); Biology 1.3 L11 (the same 12 construction minutes counted in Observe and Explain; the plan puts them in Explain). Which is right?'),
 ('Q5','Biology 2.2 L10','Should Model Building keep 26 of the 80 minutes?'),
 ('Q6','Physics 3.2 L6 and Mathematics 2.3 L5','L6 now plans 13/28/22/6/11 = 80 minutes with 5 minutes per station; the 8-minute extension is the first thing to drop. Does it fit? In Maths 2.3 L5, do you prefer the take-home sheet or the questions in class?'),
 ('Q7','Items we did not change because they are your choice','(a) Physics: per-phase minutes for about 59 lessons that have none (teacher stopwatch needed). (b) Mathematics 2.4, 2.5, 2.6: pacing sentence only after you check the numbers. (c) Physics 3.2 L5, L9: the "typical" lamp and internal-resistance readings are invented teaching data; supply your own trial-run readings or keep them labelled as examples. (d) Biology 3.3 L2: limewater alternative, if slaked lime is not available or not safe.'),
 ('Q8','Chemistry 1.4 L1','Can your school supply a diamond-tipped cutter or tile blade for the teacher demonstration, or should the photograph or video be the main route?'),
 ('Q9','Two figures to check','(a) Physics 4.2 L6 Q4 uses two Kenya Space Agency facts (founding year 2017; a satellite launched from the International Space Station in 2018). Are they right? (b) Physics 3.2: the list says the KICD sub-strand has 22 lessons and we have 12; our unit text also says 22 periods. Which is correct?'),
]
t=d.add_table(rows=1,cols=4); t.style='Table Grid'; t.autofit=False
for i,h in enumerate(['#','Topic','Question','Your answer']):
    c=t.rows[0].cells[i]; c.text=h; c.paragraphs[0].runs[0].bold=True; shade(c,'D9E2F3')
for a,b,c_ in Q:
    r=t.add_row().cells; r[0].text=a; r[1].text=b; r[2].text=c_; r[3].text=RESP+'\n\n'
for i,w in enumerate([0.45,1.3,3.9,1.25]): t.columns[i].width=Inches(w)
for row in t.rows:
    for i,w in enumerate([0.45,1.3,3.9,1.25]):
        row.cells[i].width=Inches(w)
        for p in row.cells[i].paragraphs:
            for run in p.runs: run.font.size=Pt(9)
d.add_paragraph()

P('5. Paper pre/post assessments',True,12)
B('22 sub-strand sets are built (Biology, Chemistry and Physics). All pass our format checks.')
B('The five newest sets (Physics 1.2, 1.3, 1.4 and 3.1; Biology 3.3) were read independently for keys, science and match with the lessons: every key was worked by hand, none was wrong.')
B('Design decision (Mark, 6 December): the three-part question form is kept as in the approved Physics Pressure set.')
B('No set has yet been reviewed by a teacher. We need that before any school uses one. Mathematics paper tests are not built yet; General Science, Essential Mathematics and Core Mathematics are not started.')

P('6. How to reply',True,12)
P('Return this document with the boxes ticked, or reply with the question numbers. Please say who answered. We apply nothing further until we have your answer; items you tick "Agree" are applied exactly as written.')
d.save(OUT); print('saved',OUT)
