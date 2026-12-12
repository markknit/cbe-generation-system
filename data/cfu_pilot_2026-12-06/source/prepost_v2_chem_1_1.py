#!/usr/bin/env python3
"""Build Chemistry_Introduction_to_Chemistry_v2 (chem_1_1) from the finished Chemistry_The_Atom_v2 set by in-place text swaps.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_1.py   (needs python-docx from the venv; node for the lesson list)
Template: The Atom v2 (7 questions, 31 circled lines, 34 points, one calculation Q5, one argument Q7). ALL question, key, code and log text is new.
No earlier set exists for this unit. The template set is never touched. Also writes prepost_v2_chem_1_1_codes.json next to this script."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, subprocess, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC = R + "Chemistry_The_Atom_v2/"
OUTNAME = "Chemistry_Introduction_to_Chemistry_v2"
DST = R + OUTNAME + "/"
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
MOD = "chem_1_1"
UNIT_ID = "ARES-U-37TGK7PA"
OLD_UNIT_ID = "ARES-U-7YK2GDEW"

# ---------------------------------------------------------------- helpers
def set_text(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)
def elems(d):
    out = []
    for el in d.element.body:
        if el.tag.endswith("}p"): out.append(Paragraph(el, d))
        elif el.tag.endswith("}tbl"): out.append(Table(el, d))
    return out
def setp(E, i, new, old_prefix=None):
    p = E[i]
    if not isinstance(p, Paragraph): sys.exit(f"element {i} is not a paragraph")
    if old_prefix is not None and not p.text.startswith(old_prefix): sys.exit(f"element {i}: expected {old_prefix!r}, found {p.text[:60]!r}")
    set_text(p, new)
def cell_set(c, text):
    set_text(c.paragraphs[0], text)
    for p in c.paragraphs[1:]: set_text(p, "")
def row_cells(r):
    seen, out = set(), []
    for c in r.cells:
        if id(c._tc) not in seen: seen.add(id(c._tc)); out.append(c)
    return out
def resize(t, n):
    while len(t.rows) < n: t.rows[-1]._tr.addnext(copy.deepcopy(t.rows[-1]._tr))
    while len(t.rows) > n: t._tbl.remove(t.rows[-1]._tr)
def fill(t, data, first=1):
    """data: list of row lists; rows resized to fit"""
    resize(t, first + len(data))
    for k, row in enumerate(data):
        cs = row_cells(t.rows[first + k])
        if len(cs) != len(row): sys.exit(f"row width {len(cs)} != {len(row)}: {row[:1]}")
        for c, txt in zip(cs, row): cell_set(c, txt)
def block(E, i0, i1, texts):
    """replace the consecutive paragraphs E[i0..i1] by texts (clones the last one, or removes extras)"""
    ps = E[i0:i1 + 1]
    assert all(isinstance(p, Paragraph) for p in ps)
    last = ps[-1]
    for k, t in enumerate(texts):
        if k < len(ps): set_text(ps[k], t); tail = ps[k]
        else:
            new = copy.deepcopy(last._p); tail._p.addnext(new)
            tail = Paragraph(new, last._parent); set_text(tail, t)
    for p in ps[len(texts):]: p._p.getparent().remove(p._p)
def drop(E, i0, i1):
    for p in E[i0:i1 + 1]: p._p.getparent().remove(p._tbl if isinstance(p, Table) else p._p)
def lessons():
    js = f"const m=require('{ROOT}generators/data/{MOD}_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
    return json.loads(subprocess.check_output(["node", "-e", js]))
def hf_swap(d):
    for s in d.sections:
        for p in s.header.paragraphs + s.footer.paragraphs:
            for r in p.runs:
                if "The Atom" in r.text: r.text = r.text.replace("The Atom", "Introduction to Chemistry")
LES = lessons()
assert len(LES) == 8

# ---------------------------------------------------------------- content: the questions
K = None  # keep template text
BOOKLET = [
 "Introduction to Chemistry: Unit Test", K, K,
 # Q1
 "Question 1.  Sorting the Kisumu Tray",
 "At a school in Kisumu, learners get a tray with table salt, sand, iron filings and sugar. Salt and sugar vanish in water. Sand sinks and stays. A magnet pulls out the iron filings. Their teacher says that Chemistry is the science that studies matter: what it is made of, its properties, how it changes and how we use it.",
 K,
 "i.  Chemistry is only about dangerous chemicals in a laboratory, not about things from the kitchen.",
 "ii.  Salt, sand, iron filings and sugar are all matter, because each has mass and takes up space.",
 "iii.  Chemistry also studies how substances change, for example sugar turning brown and then black when heated.",
 "1b  Which ONE is the BEST meaning of Chemistry, using what the learners saw on the tray?",
 "A.  The science of making explosions and dangerous mixtures in a laboratory.",
 "B.  The science that studies matter: its composition, properties, changes and uses.",
 "C.  The science that groups substances by how they look, such as colour and grain size.",
 "D.  The science of chemicals that are found only in a laboratory, never at home.",
 K,
 "A.  Looking at the grains tells us all we need to know about a substance.",
 "B.  Salt, sand and sugar are everyday things, so they belong to cooking, not Chemistry.",
 "C.  Salt dissolves, iron is magnetic and sugar browns: properties and changes.",
 "D.  Learners worked in groups at one tray, so Chemistry is a science done in groups.",
 # Q2
 "Question 2.  Which Branch Answers the Question?",
 "Chemistry has five branches: organic, inorganic, physical, analytical and biochemistry. At a pharmaceutical company in Nairobi, chemists check that every paracetamol tablet holds 500 mg of paracetamol, the amount on the label. Amina, a learner in Kisumu, would like to work as a chemist one day.",
 "2a  Decide whether each statement is True or False.",
 "i.  Sugar and paracetamol are studied in organic chemistry, because they are made of carbon-containing substances.",
 "ii.  A substance can belong to only one branch, so paracetamol cannot also be studied in biochemistry.",
 "iii.  Chemistry jobs suit boys better than girls, so Amina should choose another career.",
 "2b  Which ONE branch BEST fits the chemists’ check of the amount in each tablet?",
 "A.  Organic chemistry, which studies substances that contain carbon.",
 "B.  Physical chemistry, which studies melting points and similar properties.",
 "C.  Analytical chemistry, which finds how much of a substance is present.",
 "D.  Inorganic chemistry, which studies salts and metals such as iron.",
 K,
 "A.  The check measures an amount, and that branch measures how much is present.",
 "B.  Paracetamol contains carbon, so a check on it must belong to organic chemistry.",
 "C.  A tablet is a solid, so checking it belongs to physical chemistry.",
 "D.  Nairobi has many factories, so any branch could do the check equally well.",
 # Q3
 "Question 3.  Safe in the Laboratory",
 "In the Kisumu laboratory, Mrs Achieng gives each group a tray with salt, sulphur, iron filings, sugar and two tablets. Learners wear goggles, do not taste or smell any substance, and only the teacher heats anything. Otieno says, “The sugar on the tray looks like the sugar at home, so one small taste is fine.”",
 K,
 "i.  Heating in the laboratory is done only by the teacher or under the teacher’s direct watch.",
 "ii.  Learners have a right to a safe and healthy school, and a responsibility to follow its safety rules.",
 "iii.  Sugar from the tray is safe to taste, because it looks like the sugar used at home.",
 "3b  Which ONE is the BEST reply to Otieno?",
 "A.  A small taste is fine, because the sugar looks the same as sugar at home.",
 "B.  Taste it, but only after washing your hands and putting on goggles first.",
 "C.  Ask a friend to taste it first, to check that it is safe for the group.",
 "D.  Do not taste it. Laboratory substances are never food or medicine.",
 K,
 "A.  Goggles protect the eyes, so no other safety rule is needed in the laboratory.",
 "B.  A laboratory substance may be unclean or unsafe, even when it looks like food.",
 "C.  Safety rules matter only while the teacher is watching the group closely.",
 "D.  Sugar dissolves in water, so it must be harmless to the body when eaten.",
 # Q4
 "Question 4.  Antacid and Paracetamol",
 "Wanjiru has heartburn after eating. Her sister has a headache. In the Kisumu laboratory, Mrs Achieng drops an antacid tablet into dilute vinegar, an acid, and it fizzes. She drops a paracetamol tablet into dilute vinegar and it does not fizz. Both tablets are white.",
 K,
 "i.  The antacid relieves heartburn because it reacts with and neutralises extra stomach acid.",
 "ii.  Paracetamol relieves pain and fever by neutralising stomach acid, as the antacid does.",
 "iii.  Too much antacid or too much paracetamol can harm the body.",
 "4b  Which ONE explains BEST why the antacid relieves heartburn but paracetamol relieves pain?",
 "A.  The antacid neutralises stomach acid, but paracetamol acts in a different way.",
 "B.  Both tablets are white, so they work on the body in the same way.",
 "C.  Paracetamol neutralises stomach acid even more strongly than the antacid does.",
 "D.  The fizzing is what takes the pain away, so the antacid works on pain.",
 K,
 "A.  Both tablets crumble in water, so they must do the same job in the body.",
 "B.  Heartburn and pain are the same problem, so one tablet suits both.",
 "C.  Tablets of the same size always have the same effect on the body.",
 "D.  Only the antacid fizzes in vinegar, so only it reacts with acid.",
 # Q5
 "Question 5.  The Paracetamol Label",
 "Otieno’s family runs a kiosk in Kisumu that sells paracetamol 500 mg tablets. The label says: adults 1 to 2 tablets every 4 to 6 hours; maximum 8 tablets in 24 hours. Children must not be given adult doses. Use: greatest mass in 24 hours = number of tablets × mass of one tablet. 1 g = 1 000 mg. You do not need a calculator.",
 "5a  What is the greatest mass of paracetamol an adult may take in 24 hours?",
 "A.  0.5 g", "B.  1 g", "C.  4 g", "D.  4 000 g",
 K,
 "A.  8 × 500 mg = 4 000 mg = 4 g",
 "B.  8 × 500 = 4 000, so 4 000 g",
 "C.  2 tablets × 500 mg = 1 000 mg = 1 g",
 "D.  One tablet only: 500 mg = 0.5 g",
 # Q6
 "Question 6.  Labels, Dosage and Substance Use",
 "At the kiosk, a customer asks Otieno for paracetamol to give a small child 2 tablets of the adult dose. The customer also asks about a medicine from a stall that shows no label and no expiry date.",
 K,
 "i.  A medicine with no label and no expiry date is safe to use if it looks clean.",
 "ii.  A person who takes more of a prescribed medicine than the health worker wrote is misusing it.",
 "iii.  A learner can safely take a little alcohol or miraa, because a small amount does no harm.",
 "6b  Which ONE explains BEST why giving a small child the adult dose is unsafe?",
 "A.  Tablets are the same for everyone, so any amount within the label is safe.",
 "B.  The label is only for the shop owner, not for the person who takes the tablets.",
 "C.  Paracetamol is safe for a child if the tablet has not passed its expiry date.",
 "D.  A child’s dose is much smaller than an adult’s, so an adult dose can harm.",
 K,
 "A.  A child’s dose is worked out from body weight, so it is much smaller.",
 "B.  The label gives the adult dose, so that is the right dose for everyone.",
 "C.  Paracetamol can harm the liver only after many days, never after one dose.",
 "D.  A product with the KEBS Diamond Mark is safe to take at any dose.",
 # Q7
 "Question 7.  A Second Tray, Five Powders",
 "A school in Eldoret gets a second tray with five powders. Learners test each one in water and with a magnet. Three learners give their ideas about what the results show.",
 "Njeri: “Powders that look alike behave alike, so looking at a powder is enough.”",
 "Kiplagat: “Each substance has its own properties. Two powders can look alike and still behave differently, so we must test them.”",
 "Halima: “The colour of a powder is enough to tell what it is made of.”",
 K, K, K, K,
 "7b  The table shows sample data from the five powders. Which claim do the data support BEST?",
 K, K, K, K, K,
]
Q7_TABLE = [
 ["P", "white", "fine powder", "dissolves", "not pulled"],
 ["Q", "white", "fine powder", "does not dissolve", "not pulled"],
 ["R", "grey", "fine powder", "does not dissolve", "pulled"],
 ["S", "white", "small crystals", "dissolves", "not pulled"],
 ["T", "yellow", "fine powder", "does not dissolve", "not pulled"],
]
Q7_HEAD = ["Powder", "Colour", "Grains", "In water", "With a magnet"]
Q2A_HEAD_OLD = None

# answer key (part, correct, "if wrong" text). Codes: see CODES.
KEY = [
 ("1a", "i F   ii T   iii T", "i: M2   ii: M2   iii: M2"),
 ("1b", "B", "A: M2   C: M1   D: M2"),
 ("1c", "C", "A: M1   B: M2   D: SF"),
 ("2a", "i T   ii F   iii F", "i: M3   ii: M3   iii: M9"),
 ("2b", "C", "A: M3   B: M3   D: M3"),
 ("2c", "A", "B: M3   C: M3   D: SF"),
 ("3a", "i T   ii T   iii F", "i: M8   ii: M8   iii: M1"),
 ("3b", "D", "A: M1   B: M8   C: M8"),
 ("3c", "B", "A: M8   C: M8   D: SF"),
 ("4a", "i T   ii F   iii T", "i: M4   ii: M4   iii: M5"),
 ("4b", "A", "B: M1   C: M4   D: M4"),
 ("4c", "D", "A: M4   B: M4   C: M1"),
 ("5a", "C  (4 g)", "A: calc   B: M5   D: calc"),
 ("5b", "A  8 × 500 mg = 4 000 mg = 4 g", "B: calc   C: M5   D: calc"),
 ("6a", "i F   ii T   iii F", "i: M6   ii: M7   iii: M7"),
 ("6b", "D", "A: M5   B: M6   C: M6"),
 ("6c", "A", "B: M5   C: M5   D: M6"),
 ("7a", "i Disagree   ii Agree   iii Disagree", "i: M1   ii: M1   iii: M1"),
 ("7b", "B", "A: M1   C: M1"),
 ("7c", "Written: see Section 7", "—"),
]
CODES = {
 "M1": ("Thinks how a substance looks (colour, grains, being a tablet) tells how it behaves or whether it is safe, so things that look alike must act alike.",
        "Looks decide behaviour (colour, grains, white tablets)",
        "Lesson 1 (sorting by looks, then predictions: appearance cannot tell how a substance will behave); Lesson 2 (Tray Fact Card: look-alike powders and tablets behave differently); Lesson 8 (each substance has its own properties). The unit names the puzzle ‘why do substances that look alike behave so differently?’.",
        ["L1", "L2", "L8"]),
 "M2": ("Has a wrong or narrow idea of what Chemistry is: only dangerous or laboratory chemicals, not food, medicine or things at home; or leaves out how substances change.",
        "Wrong or narrow idea of what Chemistry is",
        "Lesson 2 (Chemistry studies matter: composition, properties, changes and uses; the tray evidence); Lesson 4 (Chemistry in Kenyan industries and daily life).",
        ["L2", "L4"]),
 "M3": ("Mixes up the branches of Chemistry (picks a branch from a familiar word), or thinks a substance belongs to only one branch.",
        "Mixes up the branches; one branch only",
        "Lesson 3 (five branches matched to the tray; one substance can belong to more than one branch, for example paracetamol).",
        ["L3"]),
 "M4": ("Thinks all medicines work in the same way: the antacid and paracetamol do the same job, or the fizzing is what takes the pain away.",
        "All medicines work in the same way",
        "Lesson 4 and Lesson 7 (the antacid reacts with and neutralises acid; paracetamol acts in a different way and does not react with acid; the vinegar demonstration and the Tray Fact Card).",
        ["L4", "L7"]),
 "M5": ("Gets the dose wrong: more medicine is harmless or works better, an adult dose is fine for a child, or one dose is the daily maximum.",
        "Wrong idea of dose (more is harmless; adult dose for a child; one dose is the maximum)",
        "Lesson 6 (the label dose and Otieno’s kiosk question); Lesson 7 (8 × 500 mg = 4 g maximum; more can damage the liver; scenario cards); Lesson 4 (the maximum dose).",
        ["L4", "L6", "L7"]),
 "M6": ("Misreads what a label is for: an expiry date or a quality mark is not needed, a clean-looking medicine without a label is safe, or a quality mark makes any dose safe.",
        "Misreads labels (expiry, quality mark, no label)",
        "Lesson 6 (KEBS Diamond Mark, expiry date, ingredients and cautions; ‘missing information’ on a product with no mark or date).",
        ["L6"]),
 "M7": ("Thinks only illegal drugs are misused, or that a small amount of alcohol or miraa is safe for a learner.",
        "Misuse: only illegal drugs; a little alcohol or miraa is safe",
        "Lesson 7 (drug, prescription, dosage and substance abuse; the six scenario cards sorted into correct use and misuse; effects of substance abuse; no safe dose for a learner).",
        ["L7"]),
 "M8": ("Treats laboratory safety rules as optional or as the teacher’s job only: a food-like substance may be tasted, goggles are the only rule that matters, or rules apply only when someone is watching.",
        "Safety rules are optional or only the teacher’s job",
        "Lesson 1 (no tasting or smelling, goggles, wash hands); Lesson 8 (rights and responsibilities for a safe and healthy learning environment; the laboratory rules practised through the unit).",
        ["L1", "L8"]),
 "M9": ("Thinks gender decides who can be a chemist (a gender stereotype about careers).",
        "Gender stereotype about Chemistry careers",
        "Lesson 5 (a gender stereotype is a fixed idea about what girls or boys can do; it can limit career choice but does not change who can do Chemistry).",
        ["L5"]),
 "SF": ("Does not link the idea to the situation (an idea unrelated to the tray, the laboratory or the kiosk).",
        "Does not link the idea to the situation",
        "The driving question and the Final Explanation (L1, L8).",
        ["L1", "L8"]),
 "calc": ("Calculation or unit error (uses one tablet only, or does not change milligrams to grams).",
        "Calculation error",
        "The maximum daily dose, 8 × 500 mg = 4 000 mg = 4 g (L4, L6, L7).",
        ["L4", "L6", "L7"]),
}
CODE_ORDER = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "SF", "calc"]
LINE_DESC = {  # what each line says, for the codes json
 "1a i": "Chemistry is only about dangerous chemicals in a laboratory", "1a ii": "salt, sand, iron filings and sugar are matter", "1a iii": "Chemistry studies how substances change (sugar browns)",
 "1b": "meaning of Chemistry", "1c": "reason for the meaning of Chemistry",
 "2a i": "sugar and paracetamol are organic", "2a ii": "a substance belongs to one branch only", "2a iii": "chemistry jobs suit boys better", "2b": "branch for checking the amount in a tablet", "2c": "reason for the branch",
 "3a i": "heating only by or under the teacher", "3a ii": "rights and responsibilities for a safe school", "3a iii": "sugar from the tray is safe to taste", "3b": "reply to Otieno (do not taste)", "3c": "reason for not tasting",
 "4a i": "antacid neutralises stomach acid", "4a ii": "paracetamol neutralises acid too", "4a iii": "too much of either harms", "4b": "why antacid and paracetamol differ", "4c": "reason from the vinegar test",
 "5a": "greatest daily mass of paracetamol", "5b": "working for the daily maximum",
 "6a i": "medicine with no label or expiry date", "6a ii": "taking more than prescribed is misuse", "6a iii": "a little alcohol or miraa is safe", "6b": "why the adult dose is unsafe for a child", "6c": "reason for the child dose",
 "7a i": "Njeri: look alike, behave alike", "7a ii": "Kiplagat: each substance has its own properties", "7a iii": "Halima: colour tells what it is made of", "7b": "claim the data support",
}
def code_lines():
    out = {c: [] for c in CODE_ORDER}
    for part, cor, wrong in KEY:
        for lab, code in re.findall(r"\b([ivx]+|[A-D]):\s*(\S+)", wrong):
            name = part + (" " + lab if lab in ("i", "ii", "iii") else " " + lab)
            out[code].append(name)
    return out

# ---------------------------------------------------------------- QUESTION BOOKLET and ANSWER SHEET
def do_booklet(d):
    E = elems(d)
    paras = [e for e in E if isinstance(e, Paragraph) and e.text.strip()]
    # the 2a heading carries a trailing phrase in the template ("A potassium atom…"); the list above sets it explicitly
    if len(paras) != len(BOOKLET): sys.exit(f"booklet paragraphs {len(paras)} != {len(BOOKLET)}")
    for p, t in zip(paras, BOOKLET):
        if t is not None: set_text(p, t)
    t = [e for e in E if isinstance(e, Table)][0]
    fill(t, Q7_TABLE); fill_head(t, Q7_HEAD)
    hf_swap(d)
def fill_head(t, heads):
    for c, txt in zip(row_cells(t.rows[0]), heads): cell_set(c, txt)
def do_answer(d):
    E = elems(d)
    setp(E, 0, "ANSWER SHEET  ·  Introduction to Chemistry (Chemistry Grade 10)", "ANSWER SHEET")
    hf_swap(d)

# ---------------------------------------------------------------- TEACHER GUIDE
def do_guide(d):
    E = elems(d)
    setp(E, 1, "Teacher Guide: Introduction to Chemistry Pre/Post Assessment", "Teacher Guide")
    setp(E, 2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.1 Introduction to Chemistry  ·  Use with the Question Booklet and Answer Sheet", "Chemistry Grade 10")
    setp(E, 3, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)", "Unit ID")
    setp(E, 6, "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 8. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.", "The pretest")
    setp(E, 11, "Posttest: one session AFTER Lesson 8. It does not replace the Final Explanation, which is the unit’s summative task.", "Posttest")
    setp(E, 14, "Not tested on paper: the hands-on and group work (observing and sorting the tray, the teacher’s demonstrations, reading real product labels, the Driving Question Board, building the class model, the careers search, the gallery walk and the poster on drug and substance use). Assess these by observation during the lessons. The paper items test the reasoning behind them. Learners are never asked to taste, smell or heat anything.", "Not tested")
    setp(E, 15, "Learners do not need a calculator. In Question 5 the formula is given, 1 g = 1 000 mg is stated, and the numbers are chosen to work by hand.", "Learners do not")
    setp(E, 16, "Items test ideas that were taught in a named lesson; the lesson plans are the reference. Most are in the KICD design. Two things go a little beyond it because the unit teaches them: that the antacid works by reacting with and neutralising stomach acid (Question 4, Lessons 4 and 7; acids and bases come later in the KICD design), and the arithmetic of the daily maximum dose, 8 × 500 mg = 4 g (Question 5, Lessons 4, 6 and 7; KICD names dosage but no calculation). Lists of careers and industries, and the names of the branches as recall, are not tested. Careers appear only in line 2a iii (gender stereotypes, which KICD names).", "Items test")
    t = E[24]
    cell_set(t.rows[0].cells[1], "KICD Sub-Strand 1.1 learning outcome")
    fill(t, [
     ["1  Sorting the Kisumu Tray", "a) explain the meaning of Chemistry as a field of science; b) explore the role of Chemistry in day-to-day life (matter, properties, changes and uses)", "L1, L2"],
     ["2  Which Branch Answers the Question?", "a) the branches of Chemistry (content list); careers: how gender stereotyping influences career choices (line 2a iii)", "L3 (L5)"],
     ["3  Safe in the Laboratory", "d) advocate for a safe and healthy learning environment (safety rules, rights and responsibilities)", "L1, L8"],
     ["4  Antacid and Paracetamol", "b) explore the role of Chemistry in day-to-day life (medicines); c) effects of drug use (line 4a iii: too much of either harms); beyond KICD: why the antacid works (reacts with acid)", "L4, L7"],
     ["5  The Paracetamol Label", "c) drug, prescription and dosage (the daily maximum dose); beyond KICD: the arithmetic and the change from mg to g", "L6, L7 (L4)"],
     ["6  Labels, Dosage and Substance Use", "c) examine the effects of drug and substance use (dosage, prescription, misuse); PCI consumer protection (labels: expiry date, quality mark)", "L6, L7"],
     ["7  A Second Tray, Five Powders", "b) explore the role of Chemistry in day-to-day life (properties of substances decide how they are used); a) the meaning of Chemistry (matter and its properties)", "L1, L2 (L8)"],
    ])
    setp(E, 26, "Outcome d (advocate for a safe and healthy learning environment) is tested only through reasoning about safety rules, rights and responsibilities (Question 3); advocating itself (the gallery walk, the poster) is assessed by observation. Lesson 5 (careers) has one line only (2a iii); its search and presentation work is practical. Lesson 8 (the final model) has Question 3 and the whole test behind it, but no line of its own for the Final Explanation.", "Outcome d")
    # question notes: headings at 28,30,32,... tables at 29,31,...
    notes = [
     ("Question 1.  Sorting the Kisumu Tray",
      "Whether learners can say what Chemistry studies (matter: its composition, properties, changes and uses), using the Kisumu tray (Lessons 1 and 2): salt and sugar dissolve, sand sinks, a magnet takes out the iron, and sugar browns when heated.",
      "Learners may think Chemistry is only about dangerous or laboratory chemicals and not the kitchen, food or medicine (M2), or that it only sorts substances by how they look (M1).",
      "Lesson 2 (the Tray Fact Card and the class definition): ask ‘Which of the four columns (composition, properties, changes, uses) does each tray fact fit?’"),
     ("Question 2.  Which Branch Answers the Question?",
      "Whether learners can match a case to a branch of Chemistry (checking the amount in each paracetamol tablet is analytical) and know that one substance can be studied in more than one branch (Lesson 3). Line 2a iii checks the Lesson 5 idea that a gender stereotype does not decide who can do Chemistry.",
      "Learners may choose a branch from a familiar word or from what a substance is made of (M3), or think a substance belongs to one branch only (M3). Some think Chemistry jobs suit boys better than girls (M9).",
      "Lesson 3 (the five evidence cards and the branch matching table): ask ‘What is the chemist asking about the tablet: what it is made of, how it behaves, how much is in it, or what it does in the body?’ For line 2a iii, Lesson 5: ‘What is a gender stereotype? Does it change who can do Chemistry?’"),
     ("Question 3.  Safe in the Laboratory",
      "Whether learners can reason about safety in the laboratory (Lessons 1 and 8): no tasting or smelling because laboratory substances are never food or medicine, heating only by or under the teacher, and the learner’s rights and responsibilities for a safe and healthy school.",
      "Learners may think a food-like substance is safe to taste (M1), that goggles are the only rule that matters, that rules apply only while someone is watching, or that safety is the teacher’s job alone (M8).",
      "Lesson 1 (the safety notes: no tasting, goggles, wash hands) and Lesson 8 (rights and responsibilities, the gallery walk): ask ‘What do I have a right to here, and what must I do so that everyone stays safe?’"),
     ("Question 4.  Antacid and Paracetamol",
      "Whether learners can explain why the antacid fizzes in vinegar and relieves heartburn while paracetamol does not fizz and relieves pain (the Tray Fact Card and the teacher’s demonstration, Lessons 4 and 7), and know that too much of either can harm.",
      "Learners may think two white tablets act alike (M1), that all medicines work in the same way or that fizzing takes pain away (M4), or that more tablets are harmless (M5, line 4a iii).",
      "Lesson 7 (Wanjiru’s puzzle and the vinegar demonstration): ask ‘Which tablet reacted with the acid? What does that tell us about what it does for heartburn?’"),
     ("Question 5.  The Paracetamol Label",
      "Whether learners can work out the greatest mass of paracetamol an adult may take in 24 hours from the label (8 tablets × 500 mg), changing milligrams to grams (Lessons 4, 6 and 7). The formula is given.",
      "Learners may forget to change milligrams to grams (4 000 g), use one tablet only (0.5 g), both calc, or use one dose in place of the daily maximum (1 g, M5).",
      "Lesson 7 (the data card: 8 × 500 mg = 4000 mg = 4 g; the 12-tablet check) and Lesson 6 (the label): ask ‘How many tablets are allowed in 24 hours? How many milligrams make one gram?’"),
     ("Question 6.  Labels, Dosage and Substance Use",
      "Whether learners can use the ideas of the label (expiry date, dose, cautions; Lesson 6) and the terms prescription, dosage and substance abuse (Lesson 7) in two situations at a kiosk.",
      "Learners may think a clean-looking medicine without a label is safe, or that an in-date tablet or a quality mark makes any dose safe (M6); that the adult dose suits a child (M5); that only illegal drugs are misused, or that a little alcohol or miraa is safe for a learner (M7).",
      "Lesson 6 (Otieno’s kiosk question and the label table) and Lesson 7 (the six scenario cards sorted into correct use and misuse): ask ‘Who works out a child’s dose, and how?’ Handle the topic of substance use sensitively; do not ask learners about their own or their families’ experience."),
     ("Question 7.  A Second Tray, Five Powders",
      "Whether learners can use data to decide whether the look of a substance tells how it behaves, in a new situation (a second tray of five powders), and plan further evidence.",
      "Many learners think powders that look alike behave alike, or that colour tells what a substance is made of (M1). Some ignore the table and answer from the idea ‘looks tell everything’.",
      "Lessons 1, 2 and 8 (look-alike tray substances, the Tray Fact Card, each substance has its own properties): ask ‘Which powders are white? Did they behave alike in water?’"),
    ]
    for k, (h, a, b, c) in enumerate(notes):
        setp(E, 28 + 2 * k, h, "Question")
        t = E[29 + 2 * k]
        cell_set(t.rows[0].cells[1], a); cell_set(t.rows[1].cells[1], b); cell_set(t.rows[2].cells[1], c)
    # key
    fill(E[44], [[p, c, w] for p, c, w in KEY])
    setp(E, 46, "Question 5 working: 8 tablets × 500 mg = 4 000 mg. 4 000 mg ÷ 1 000 = 4 g. The answer is 4 g, the unit’s ‘8 × 500 mg = 4000 mg = 4 g’ (Lessons 4, 6 and 7). Wrong answers: 0.5 g is one tablet only (500 mg ÷ 1 000); 1 g is 2 tablets, one dose and not the daily maximum (M5); 4 000 g forgets to change milligrams to grams.", "Question 5 working")
    # codes
    fill(E[50], [[c, CODES[c][0], CODES[c][2]] for c in CODE_ORDER])
    fill(E[53], [[c, CODES[c][1], ""] for c in CODE_ORDER])
    E[53].rows[0].cells[0]  # header unchanged
    # levels
    t = E[56]; cell_set(t.rows[4].cells[1], "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: things that look alike act alike; more medicine is always better).")
    # points
    fill(E[61], [
     ["1  Sorting the Kisumu Tray", "1a: 1 per line (3);  1b: 1;  1c: 1", "5"],
     ["2  Which Branch Answers the Question?", "2a: 1 per line (3);  2b: 1;  2c: 1", "5"],
     ["3  Safe in the Laboratory", "3a: 1 per line (3);  3b: 1;  3c: 1", "5"],
     ["4  Antacid and Paracetamol", "4a: 1 per line (3);  4b: 1;  4c: 1", "5"],
     ["5  The Paracetamol Label", "5a: 1;  5b: 1", "2"],
     ["6  Labels, Dosage and Substance Use", "6a: 1 per line (3);  6b: 1;  6c: 1", "5"],
     ["7  A Second Tray, Five Powders", "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7"],
     ["Total", "", "34"],
    ])
    t = E[63]
    cell_set(t.rows[1].cells[1], "Says that powders P, Q and S are all white, but P and S dissolve in water and Q does not. Or says that only powder R is pulled by the magnet. Or says that P and Q are both fine white powders but behave differently.")
    cell_set(t.rows[2].cells[1], "The look of a substance (such as its colour) does not tell how it behaves; each substance has its own properties, so we must test it. Kiplagat’s claim is the one the data support.")
    cell_set(t.rows[3].cells[1], "For example: heat a little of each white powder (teacher only) and see which melt, brown or burn; test each white powder with vinegar and see which fizz; test more white powders in water; compare the powders with the Tray Fact Card. A learner who chose Njeri or Halima can still earn this point if the evidence would genuinely test a claim.")
    hf_swap(d)

# ---------------------------------------------------------------- BUILD LOG
def do_log(d):
    E = elems(d)
    setp(E, 1, "Build Log: Introduction to Chemistry Pre/Post Assessment (v2)", "Build Log")
    setp(E, 2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.1 Introduction to Chemistry  ·  Built by Claude (P1), 6 December 2026 (a new set: no earlier version exists)", "Chemistry Grade 10")
    setp(E, 3, f"Unit ID (META.unitId in {MOD}_data.js): {UNIT_ID}", "Unit ID")
    fill(E[5], [
     ["Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (version 2.0, approved 3 December 2026). Followed as written, with one exception that Mark approved: the Guide says ‘Introduction sub-strands (1.1 Introduction to Biology, Chemistry and Physics) are mostly careers and branches of the subject. Do not build them unless SeaVuria asks.’ Mark asked for this module on 6 December 2026 (see Section 5, scope decision). KICD numbering is authoritative; the answer sheet keeps the template format; inputs and outputs stay in the repository."],
     ["Unit (lesson sequence)", f"generators/data/{MOD}_data.js (the source of truth), modified 6 December 2026 10:22, read in full: eight lessons with their lessonIds and titles, the unit text, the phenomenon, the supporting phenomena and the safety notes. The matching data/outputs/v2/Chemistry/SS1.1_Introduction_to_Chemistry/Chemistry_Introduction_to_Chemistry_CBE_LessonSequence.docx (also 6 December 2026 10:22) was not opened separately. No file starting ‘Codex_’ and no Archive folder was used. The unit’s own title line reads ‘Sub-Strand 1.1 (8 Lessons)’. The quiz.json and the Final Explanation were not used."],
     ["KICD", "data/raw/curriculum_pdfs/Grade10_Chemistry_CBE_Curriculum.pdf, Strand 1.0 Inorganic Chemistry, Sub-Strand 1.1 Introduction to Chemistry (10 lessons), read as text with pdftotext. KICD gives no ‘include’, ‘exclude’ or ‘omit’ limits for this sub-strand. Content: definition of chemistry; branches; careers; Chemistry in our daily lives (‘mention agriculture, pharmaceutical industry, medicine, manufacturing industry, food industry, entertainment industry, nuclear chemistry, sports industry, energy among others’); drug, prescription, dosage and substance use; the learner’s rights and responsibilities to a safe and healthy learning environment. KICD lists no calculation and no apparatus."],
     ["Template and exemplars", "data/pre_post_assessments/Chemistry_The_Atom_v2/ (7 questions, 31 circled lines, 34 points, one calculation, one argument) was used as the template and all text was swapped in place (script prepost_v2_chem_1_1.py). Its structure fits best: Chemistry_Introduction_to_Salts_v2 has no calculation and 6 questions; Chemistry_Acids_and_Bases_v2 has no calculation. No question was copied from any set."],
     ["Style models", "Carbon TIME PDFs were not read for this unit; the bundle pattern (True/False, choose, give the reason, written reasoning) was taken from the template."],
     ["Calculation check", "Q5 was worked by hand (Section 7): 8 x 500 mg = 4000 mg = 4 g. The Q7 table has no calculation."],
    ])
    setp(E, 6, "2  KICD coverage (Step 1)", "2  KICD")
    fill(E[7], [
     ["a) explain the meaning of Chemistry as a field of science", "L1, L2 (L3)", "Chemistry as the science of matter: composition, properties, changes and uses; built from the Kisumu tray and the Tray Fact Card (L2); sorting by looks (L1).", "Yes: Q1, Q7"],
     ["b) explore the role of Chemistry in day-to-day life", "L4 (L1, L2, L6, L8)", "Industries and products in Kenya (L4); properties decide how substances and medicines are used (L2, L8).", "Yes: Q1 (kitchen things), Q4 (medicines), Q7 (properties decide). The lists of industries are not tested as recall."],
     ["c) examine the effects of drug and substance use in day-to-day life", "L7 (L4, L6)", "Drug, prescription, dosage, substance abuse; paracetamol maximum and liver damage; antacid overuse; alcohol, miraa and bhang (L7).", "Yes, in part: Q4 (4a iii), Q5, Q6. The listed effects on body, mind and learning are not tested one by one."],
     ["d) advocate for a safe and healthy learning environment", "L8 (L1)", "Rights and responsibilities; the laboratory rules practised all unit (L1, L8).", "Yes, the reasoning: Q3. Advocating (poster, gallery walk) is practical: not tested."],
     ["Content: definition of chemistry", "L2", "As (a).", "Yes: Q1"],
     ["Content: branches of chemistry", "L3", "Organic, inorganic, physical, analytical, biochemistry matched to the tray; one substance can have more than one branch.", "Yes: Q2 (matching a case; not recall of a list)."],
     ["Content: careers in chemistry", "L5", "Careers matched to tray properties; gender stereotypes and career choice.", "Only the stereotype idea: Q2 line 2a iii (M9). No career is asked for as an answer (Mark’s instruction: do not test recall of lists of careers)."],
     ["Content: Chemistry in our daily lives (agriculture, pharmaceutical industry, medicine, manufacturing, food, entertainment, nuclear, sports, energy)", "L4", "Industry cards (Kericho tea, Magadi soda ash, Mumias and Nzoia sugar, Olkaria, Nairobi pharmaceutical firms).", "Partly: Q1 (food and kitchen), Q4 and Q2 (pharmaceutical and medicine), Q7. Agriculture, entertainment, nuclear, sports and energy are not tested."],
     ["Content: drug, prescription, dosage and substance use", "L6, L7", "Four key terms; label dose; scenario cards.", "Yes: Q4, Q5, Q6 (prescription in line 6a ii)."],
     ["Content: learner’s rights and responsibilities to a safe and healthy learning environment", "L8 (L1)", "As (d).", "Yes: Q3"],
     ["Experience: discuss with peers the meaning of Chemistry and its branches", "L2, L3", "Definition drafts; branch matching.", "Yes: Q1, Q2 (the discussion is practical)."],
     ["Experience: brainstorm the importance of Chemistry in our daily lives", "L4", "Brainstorm, industry stations, model v2.", "Yes: Q1, Q4, Q7 (the brainstorm itself is practical)."],
     ["Experience: search for information on careers and how gender stereotyping influences career choices", "L5", "Career Research Card; stereotype discussion; plenary.", "Line 2a iii only. The search and presentation are practical."],
     ["Experience: discuss the meaning of drug, prescription, dosage and substance use", "L7", "Four definitions; six scenario cards.", "Yes: Q6 (6a ii, 6a iii), Q4, Q5."],
     ["Experience: brainstorm rights and responsibilities for a safe and healthy learning environment", "L8", "Sugar-paper brainstorm and gallery walk.", "Yes: Q3 (reasoning only)."],
     ["Project: posters on the risks of drug and substance use", "L7", "Poster plan and homework.", "Not tested (a product, not paper reasoning)."],
     ["PCI consumer protection: labels (mark of quality, expiry dates, preservatives, cautions)", "L6", "Label kit; KEBS Diamond Mark; expiry date; cautions.", "Yes: Q6 (M6)."],
     ["Beyond KICD 1.1: the antacid reacts with and neutralises stomach acid (acid ideas belong to Sub-Strand 2.1)", "L4, L7, L8", "Vinegar demonstration and Tray Fact Card; the unit’s answer to Wanjiru’s puzzle.", "Tested in plain words only (Q4: fizzes in vinegar, neutralises acid). No pH, equation or ‘base’ is asked. See Section 4."],
     ["Beyond KICD 1.1: the arithmetic of the maximum dose, 8 × 500 mg = 4000 mg = 4 g", "L4, L6, L7, L8", "Taught and used in four lessons.", "Tested in Q5 (Pattern C), because dosage is KICD content and the lessons teach the sum. See Section 4."],
     ["Beyond KICD 1.1: element and compound ideas (‘D sulphur and E iron are each a single element’); melting points; the 20-tablet quality check (497 mg to 503 mg)", "L2, L3", "Evidence cards, ‘illustrative (approximate) values for this lesson, not measured results’.", "Beyond KICD: not tested. The quality check appears only as the situation in Q2 (a check of 500 mg per tablet)."],
    ])
    setp(E, 8, "3  Misconceptions and question plan (Steps 2 and 3)", "3  Misconceptions")
    setp(E, 9, "Nine misconception codes (M1 to M9) plus SF and calc. They are listed with the unit lessons in the Teacher Guide, Section 5, and in prepost_v2_chem_1_1_codes.json. The unit names several of them itself: ‘why do substances that all look like powders behave so differently?’ (M1, L1, L2), ‘the antacid relieves heartburn while paracetamol relieves pain’ (M4, L4, L7), ‘a child must not be given an adult dose’ and ‘more than the label can damage the liver’ (M5, L6, L7), and ‘there is no safe dose for a learner’ (M7, L7).", "Nine")
    setp(E, 10, "Seven questions: 1 Sorting the Kisumu Tray (a, b), 2 Which Branch Answers the Question? (a, careers), 3 Safe in the Laboratory (d), 4 Antacid and Paracetamol (b, c), 5 The Paracetamol Label (c, the calculation), 6 Labels, Dosage and Substance Use (c, PCI), 7 A Second Tray, Five Powders (a, b; the argument item). Pattern A for Q1, Q2, Q3, Q4 and Q6; Pattern C once (Q5); Pattern B once (Q7).", "Seven")
    setp(E, 11, "Anchoring phenomenon (the Kisumu tray of eight substances) is used in Q1, Q3 and Q4 and, with the sugar, salt, iron and sulphur, in Q7’s second tray. Supporting phenomena used: medicines (Q4, Q5, Q6), product labels (Q6), drugs and substance use (Q6). Transfer situation never taught: Q7 (a second tray of five powders from a school in Eldoret; the powders are named only by letters). Q2 uses the unit’s tablet quality check as a situation, but asks only which branch fits.", "Anchoring")
    setp(E, 12, "4  Unit problems found (not corrected in the test)", "4  Unit")
    block(E, 13, 22, [
     "•  Lesson count conflict. KICD: ‘Introduction to Chemistry (10 lessons)’. Unit: ‘8 lessons: Lessons 1, 2, 3, 6, 7 are 40 minutes each (5 × 40 = 200); Lessons 4, 5, 8 are 80 minutes each (3 × 80 = 240); total 200 + 240 = 440 minutes (11 periods of 40 minutes)’. The test refers to the unit’s Lessons 1 to 8 and was built from the sequence as it stands.",
     "•  The Guide says introduction sub-strands are mostly careers and branches. This unit is so in part (Lessons 3 and 5) but also teaches labels, drugs, dose and safety. The test covers the reasoning that the lesson plans teach and KICD lists, and does not test recall of careers or industries (Section 5).",
     "•  Beyond KICD, taught in the unit. (1) The antacid ‘reacts with and neutralises excess stomach acid’ (Lessons 4, 7, 8) uses acid ideas from Sub-Strand 2.1, not 1.1. (2) Lesson 2: ‘D sulphur and E iron are each a single element; A salt, B water and H sugar are each made of more than one element joined together; the tablets are mixtures of ingredients’ (element and compound ideas are not in KICD 1.1). (3) The dose arithmetic ‘8 × 500 mg = 4000 mg = 4 g’ (Lessons 4, 6, 7, 8): KICD names dosage, not calculation. Only (1) in plain words and (3) are tested; (2) is not.",
     "•  Lesson 2 says ‘Matter, mixtures and separation were met in Grade 7 Integrated Science and are not re-taught’, yet Lessons 4 and 8 use separation (a magnet for iron, filtering, evaporation for salt) as evidence. Classification of matter and separation are therefore not tested, and Q7 uses only the water and magnet results as data.",
     "•  Label dose and the 4-hour interval. Lessons 6 and 7 give the adult label as ‘1 to 2 tablets of 500 mg every 4 to 6 hours, maximum 8 tablets in 24 hours’, and Lesson 7 shows that 2 tablets every 4 hours would be 12 tablets, 6000 mg, which is over the maximum. This is used on purpose in the lesson, but a learner can read the label two ways. Q5 uses only the stated maximum. The wrong option ‘1 g’ (2 tablets, one dose) is not advice.",
     "•  Safety. Lesson 4 has a teacher-only sulphur-burning demonstration (sulphur dioxide, ‘sharp choking’ fumes) and Lessons 4 and 7 have a teacher-only antacid-in-vinegar demonstration. No item asks learners to do or imagine any practical as a good idea. Q3 says that learners do not taste, smell or heat anything. Line 6a iii (alcohol and miraa) names them only as things a learner should not take; the unit’s own scenario cards and fact cards do the same. Lesson 7 asks that no learner be asked about personal or family experience, and the Teacher Guide repeats this.",
     "•  Facts to check, not errors found: paracetamol maximum 4 g in 24 hours for an adult (real label figure); alcohol and tobacco are ‘illegal for under-18s’ and bhang ‘illegal for everyone’ (Lesson 7, stated as in the unit); antacid ‘F, calcium carbonate; check the label of the tablet you use’ (Lesson 8). Melting points (sulphur about 115 °C, paracetamol about 169 °C, sugar about 186 °C) are the unit’s approximate values and are not used in the test.",
     "•  Lessons 1 and 6 have no separate item for the puzzle itself (Lesson 1) or for reading a real label (Lesson 6, practical); see Section 13. KICD outcome d is only partly paper-testable.",
    ])
    setp(E, 23, "5  Assumptions and cautious choices", "5  Assumptions")
    block(E, 24, 39, [
     "•  Pretest and posttest are identical, and the test refers to Lesson 8 as the end of the unit (the unit’s count), not KICD’s 10.",
     "•  Scope decision (Mark, 6 December 2026). The Guide says not to build introduction sub-strands unless SeaVuria asks; Mark asked to move ahead on this module. Because much of the unit is careers, branches and laboratory safety, the test covers the reasoning parts that the lesson plans actually teach: what Chemistry studies (Q1), matching a case to a branch (Q2), reasoning about laboratory safety and learner rights (Q3), how two medicines differ (Q4), the daily maximum dose (Q5), labels, dosage and misuse (Q6), and using data about properties (Q7). It does not test recall of lists of careers, industries or branch names. It does not test apparatus use or a ‘scientific method’, because the lesson plans teach no apparatus or method as separate content (only rules such as goggles, spatula, no tasting), and it does not test the classification of matter or separation, because Lesson 2 says these were met in Grade 7 and are not re-taught. Practical skills (observing, sorting, the demonstrations, reading real labels, the posters) are not tested on paper.",
     "•  Template: The Atom v2 (7 questions, 31 lines, 34 points). All text was replaced. Layout, the answer-sheet grid (one calculation Q5 with two lines, one argument Q7) and the table structure are unchanged; the Teacher Guide and Build Log tables were resized to this unit’s eight lessons.",
     "•  KICD numbering is used in all labels: ‘KICD Sub-Strand 1.1 Introduction to Chemistry’. The repository folder is SS1.1_Introduction_to_Chemistry.",
     f"•  Permanent ID rule (coordination issue 23): the unit’s unitId {UNIT_ID} is printed in the Teacher Guide header and in this log. It was read from META.unitId in generators/data/{MOD}_data.js.",
     "•  The answer sheet follows the Pressure sheet (name, admission number, class, PRE/POST, circling grid, one written box). The keys are by line, so they will carry over to a redesigned sheet.",
     "•  Pattern C is included although KICD 1.1 lists no calculation, because ‘dosage’ is KICD content and Lessons 4, 6, 7 and 8 each teach and assess 8 × 500 mg = 4 g. The formula is GIVEN and 1 g = 1 000 mg is stated, because the unit teaches the sum from the label and KICD does not require recall. A teacher may judge that Q5 is not needed for this unit; the other six questions stand without it (it is 2 of 34 points).",
     "•  Careers: one line only (2a iii, M9) on gender stereotypes, which KICD names in its learning experiences. No career title is an answer to any item.",
     "•  Q4 says the vinegar is ‘an acid’ and that the antacid ‘neutralises’ stomach acid, as the unit does. No pH, equation, ‘base’ or ‘salt’ is used.",
     "•  Q5 and Q6 never ask what a learner should take. Q5 asks for the greatest daily mass on the label; the instruction ‘Children must not be given adult doses’ is in the stem; no option is advice to take more than the label says.",
     "•  Q3 mentions ‘sulphur’ and ‘two tablets’ only as items on the unit’s tray; learners do not handle, heat or taste anything in the test.",
     "•  Words outside KICD and the unit, used only in the situations: kiosk (the unit’s Lesson 6), stall, powders, grains, crystals, sample, pulled. All other terms (matter, composition, properties, changes, branches, antacid, paracetamol, dose, prescription, label, expiry date, KEBS Diamond Mark, miraa, goggles) come from KICD or the unit.",
     "•  Kenyan places: Kisumu, Nairobi, Eldoret. Names: Otieno, Wanjiru, Amina and Mrs Achieng (the unit’s own characters), Njeri, Kiplagat, Halima.",
     "•  KICD levels are given for the five bundle questions (1, 2, 3, 4, 6). Q5 and Q7 are points only. Overall cut-offs are the exemplar’s (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
     "•  Several bundles share codes across all their wrong options (for example Q2b: M3 on A, B and D). That keeps the nine-code cap, as in the template, but a wrong answer then shows the code, not which branch was confused.",
    ])
    setp(E, 40, "6  Invented numbers and data", "6  Invented")
    fill(E[41], [
     ["Q2 stem", "500 mg of paracetamol in each tablet", "From the unit (the label and the 20-tablet quality check, Lessons 3, 6, 7). Not a new number."],
     ["Q5", "Label: 1 to 2 tablets every 4 to 6 hours; maximum 8 tablets in 24 hours; 500 mg tablets; 1 g = 1 000 mg. Answer 4 g. Wrong: 0.5 g, 1 g, 4 000 g", "The label figures are the unit’s own (Lessons 6, 7) and match real adult labels. 8 × 500 = 4 000 mg; 4 000 ÷ 1 000 = 4 g. 0.5 g = one tablet; 1 g = 2 × 500 mg; 4 000 g = no change of unit."],
     ["Q7 table (sample data)", "P white, fine powder, dissolves, not pulled. Q white, fine powder, does not dissolve, not pulled. R grey, fine powder, does not dissolve, pulled. S white, small crystals, dissolves, not pulled. T yellow, fine powder, does not dissolve, not pulled.", "Invented to look like ordinary classroom substances (for example baking soda, chalk, iron filings, table salt and sulphur powder behave like P, Q, R, S and T), but no substance is named. Three white powders (P, Q, S): two dissolve, one does not. Only R is magnetic. The table is labelled ‘sample data’."],
    ])
    setp(E, 42, "No other number or data set was invented. The only constant is 1 g = 1 000 mg (stated in Q5).", "No other")
    setp(E, 43, "7  Step 7 self-check", "7  Step")
    fill(E[44], [
     ["Every question tests a KICD outcome; nothing beyond KICD is tested.", "Done, with two scoped exceptions that the lesson plans justify: the antacid reacts with and neutralises acid (Q4, Lessons 4 and 7) and the dose arithmetic (Q5, Lessons 4, 6, 7). Map in Section 2 and the Teacher Guide. Careers and industries are not tested as recall."],
     ["Every term used appears in the KICD design or the unit.", "Done, with the everyday words listed in Section 5."],
     ["28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.", "Done. 31 circled lines; one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34)."],
     ["Answer sheet fits on ONE A4 page.", "Checked by the checker script (converted to PDF)."],
     ["Correct answers spread across A–D (no letter above 40%).", "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5a, 5b, 6b, 6c, 7b): BCCADBADCADAB. Shares: A 4/13 = 31%, B 3/13 = 23%, C 3/13 = 23%, D 3/13 = 23%. The ‘BEST’ answers are in different positions (1b B, 2b C, 3b D, 4b A, 6b D). The correct option is not the longest in any lettered item (checker)."],
     ["True/False order varies between bundles.", "Done. Q1 F T T; Q2 T F F; Q3 T T F; Q4 T F T; Q6 F T F. Q7a: Disagree, Agree, Disagree."],
     ["Every wrong option has a misconception code.", "Done. Each wrong option and each line has exactly one code in the key; none was left uncoded."],
     ["All contexts Kenyan; British spelling; SI units; constants stated.", "Done. Mass in mg and g; the constant 1 g = 1 000 mg is stated in Q5."],
     ["Every calculation re-worked by hand; every answer key entry double-checked.", "Done. Q5a: 8 × 500 = 4 000 mg; 4 000 mg ÷ 1 000 = 4 g. Wrong: 500 mg = 0.5 g (one tablet); 2 × 500 = 1 000 mg = 1 g (one dose); 4 000 g (no conversion). Q7 table rows checked against the three claims by hand."],
     ["Data tables realistic and labelled ‘sample data’.", "Done (Q7b); see Section 6."],
     ["No item depends on a practice KICD advises against.", "Done. No unsafe experiment is described as a good idea; no item asks learners to taste, smell or heat anything. KICD gives no safety limit for this sub-strand. The question on alcohol and miraa asks learners to reject use."],
     ["Build log lists all unit problems, assumptions and invented numbers.", "Done (Sections 4, 5, 6)."],
    ])
    setp(E, 45, "8  For the teacher to judge", "8  For")
    block(E, 46, 52, [
     "•  Scope: is a test on a mostly ‘careers and branches’ unit worth giving at all? The Guide says not to build it unless SeaVuria asks. This set tests only reasoning the lessons teach; the teacher may prefer a shorter test.",
     "•  Q5 gives the formula and tests a sum from the label. KICD 1.1 lists no calculation. Keep it, or replace it with a seventh bundle?",
     "•  Q4 uses ‘neutralises’ and ‘acid’ although acids and bases are taught later (Sub-Strand 2.1). Is it fair in plain words, as the unit teaches it?",
     "•  Line 6a iii (a little alcohol or miraa is safe) is a False line about substance use. Is it appropriate for the class, or should it be reworded? No learner is asked about personal experience.",
     "•  Q7 is a transfer from the unit’s own tray to a second tray. Is ‘the look does not tell how a substance behaves’ the right central idea for the argument item?",
     "•  The effects of substance abuse on body, mind and learning (Lesson 7) are tested only through lines 6a ii and 6a iii. Is that enough for KICD outcome c?",
     "•  Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes).",
    ])
    setp(E, 53, "9  Hand-over note", "9  Hand-over")
    setp(E, 54, "Built: Chemistry KICD Sub-Strand 1.1 Introduction to Chemistry (this set), at Mark’s request on 6 December 2026. The set is a draft for teacher review and sign-off; it has not been uploaded to Drive. Skipped: all other units. Mathematics is not covered by this guide.", "Built")
    setp(E, 55, "10  Lesson IDs (permanent IDs; the test is linked to these lessons)", "10  Lesson")
    fill(E[57], [[str(k), lid, title] for k, (lid, title) in enumerate(LES, 1)])
    # sections 11 and 12 of the template (v2 changes, code changes) become scope and code notes
    setp(E, 58, "11  Template and scope", "11  v2")
    block(E, 59, 62, [
     "This is a new set; there is no v1. It was built on the CURRENT eight lessons, cited by permanent lessonId, from the structure of Chemistry_The_Atom_v2. Every line, option, key entry, code, table and log entry was written for this unit; nothing from The Atom remains except the layout.",
     "Scope: see Section 5 (scope decision) and Section 2. Careers appear only as the gender-stereotype line 2a iii; branches appear as matching a case (Q2); apparatus use, a ‘scientific method’ and the classification of matter are not tested because the lesson plans do not teach them as content.",
     "Answer-key letters are spread A to D as shown in Section 7. The True/False pattern is Q1 F T T, Q2 T F F, Q3 T T F, Q4 T F T, Q6 F T F.",
    ])
    setp(E, 63, "12  Code list (nine codes plus SF and calc)", "12  Code")
    block(E, 64, 65, [
     "M1 looks decide behaviour or safety; M2 wrong or narrow idea of what Chemistry is; M3 mixes up the branches; M4 all medicines work in the same way; M5 wrong idea of dose; M6 misreads labels; M7 misuse (only illegal drugs; a little alcohol or miraa is safe); M8 safety rules optional or only the teacher’s job; M9 gender stereotype about careers; SF does not link the idea to the situation; calc calculation or unit error. The nine-code cap is reached.",
     "Each wrong option carries exactly one code. M9 has a single line (2a iii) because careers are not otherwise tested. M7 and M6 are carried mainly by Q6. M5 is carried by Q4, Q5 and Q6. The codes and the lines that carry them are in prepost_v2_chem_1_1_codes.json.",
    ])
    setp(E, 66, "13  Lesson coverage (by permanent lessonId)", "13  Lesson")
    cov = [
     "Q1 (all lines; M2, M1) and Q7 (M1; the look-alike puzzle is the unit’s opening question, not asked directly). Partly: sorting and predicting are practical.",
     "Q1 1a, 1b, 1c (the definition; M2, M1), Q7 7a, 7b (M1). The Tray Fact Card evidence is used in Q1 and Q7.",
     "Q2 2a i, 2a ii, 2b, 2c (matching a case to a branch; M3). Recall of the five names is not tested.",
     "Q1 1a iii (changes), Q4 4a i, 4b, 4c (antacid and paracetamol; M4), Q5 (the maximum dose in the unit’s model; M5, calc). Industries and the model v2 are not tested.",
     "Q2 2a iii (gender stereotype; M9). Careers themselves are not tested; the search and the plenary are practical.",
     "Q5 5a, 5b (the label dose; M5, calc), Q6 6a i, 6b, 6c (labels, the child’s dose; M6, M5).",
     "Q4 4a iii (too much of either harms; M5), Q6 6a ii, 6a iii, 6b, 6c (prescription, misuse, child dose; M7, M5), Q5 (the sum). The effects of alcohol, miraa and bhang are tested only by 6a iii.",
     "Q3 (all lines; rights, responsibilities, no tasting, heating only by the teacher; M8, M1) and Q7 (each substance has its own properties; M1). The Final Explanation and the final model are not tested.",
    ]
    fill(E[67], [[str(k), lid, cov[k - 1]] for k, (lid, title) in enumerate(LES, 1)])
    setp(E, 68, "Weakest links: Lesson 1 has no line that tests its puzzle directly; Lesson 5 has one line; Lesson 6 is tested only as reasoning about labels (the reading of real labels is practical). If lessons are added or renumbered, re-check the lesson numbers in the Teacher Guide and Section 10.", "Weakest")
    drop(E, 69, 73)  # template's v2 'for the teacher to judge' section: merged into Section 8
    hf_swap(d)

# ---------------------------------------------------------------- build
def build():
    os.makedirs(DST, exist_ok=True)
    fns = {"QuestionBooklet": do_booklet, "AnswerSheet": do_answer, "TeacherGuide": do_guide, "BuildLog": do_log}
    for kind, fn in fns.items():
        src = glob.glob(SRC + f"*{kind}_v2.docx")[0]
        d = docx.Document(src)
        fn(d)
        out = DST + os.path.basename(src).replace("Chemistry_The_Atom", "Chemistry_Introduction_to_Chemistry")
        d.save(out); print("wrote", out)
    lines = code_lines()
    js = {"unit": "chem_1_1 Introduction to Chemistry", "unitId": UNIT_ID, "template": "Chemistry_The_Atom_v2",
          "lessons": {f"L{k}": lid for k, (lid, t) in enumerate(LES, 1)},
          "codes": [{"id": c, "wording": CODES[c][0], "short": CODES[c][1], "lessons": CODES[c][3],
                     "lessonIds": [LES[int(x[1:]) - 1][0] for x in CODES[c][3]],
                     "addressed_in_unit": CODES[c][2],
                     "question_lines": [{"line": ln, "about": LINE_DESC.get(ln if ln.split()[-1] in ("i", "ii", "iii") else ln.split()[0], "")} for ln in lines[c]]} for c in CODE_ORDER]}
    with open(HERE + "prepost_v2_chem_1_1_codes.json", "w", encoding="utf-8") as f: json.dump(js, f, ensure_ascii=False, indent=1)
    print("wrote codes json")
if __name__ == "__main__": build()
