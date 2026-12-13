#!/usr/bin/env python3
"""Build Biology_Introduction_to_Biology_v2 (bio_1_1) from the finished Biology_Animal_Gaseous_Exchange_and_Respiration_v2 set by in-place text swaps.
Run: venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_1_1.py   (needs python-docx from the venv; node for the lesson list)
Template: Animal Gaseous Exchange v2 (7 questions, 31 circled lines, 34 points, one calculation Q5, one argument Q7). ALL question, key, code and log text is new.
No earlier set exists for this unit (the unit was built on 12 December 2026). The template set is never touched.
Method and helpers copied from prepost_v2_bio_1_3.py (same template); codes json in the format of prepost_v2_chem_1_1_codes.json (the model for this unit).
Also writes prepost_v2_bio_1_1_codes.json next to this script."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, subprocess, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC = R + "Biology_Animal_Gaseous_Exchange_and_Respiration_v2/"
OUTNAME = "Biology_Introduction_to_Biology_v2"
DST = R + OUTNAME + "/"
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
MOD = "bio_1_1"
UNIT_ID = "ARES-U-2JW95QHF"
OLD_UNIT_ID = "ARES-U-D184MV8J"
UNIT = "Introduction to Biology"
STEM = "Biology_Introduction_to_Biology_PrePost_"

# ---------------------------------------------------------------- helpers (as prepost_v2_bio_1_3.py)
def set_text(p, new):
    rs = p.runs
    if not rs: p.add_run(new); return
    if len(rs) >= 2 and rs[0].bold and rs[0].text.strip() and not rs[1].bold:   # bold label + normal text
        if not new.startswith(rs[0].text): sys.exit(f"bold prefix {rs[0].text!r} missing in {new[:50]!r}")
        rs[1].text = new[len(rs[0].text):]
        for r in rs[2:]: r.text = ""
        return
    rs[0].text = new
    for r in rs[1:]: r.text = ""
def set_claim(p, name, quote):
    """Q7 claim paragraphs: bold 'Name: ' run, then the quote."""
    rs = p.runs
    assert len(rs) >= 2 and rs[0].bold, [r.text for r in rs]
    rs[0].text = name + ": "; rs[1].text = quote
    for r in rs[2:]: r.text = ""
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
    resize(t, first + len(data))
    for k, row in enumerate(data):
        cs = row_cells(t.rows[first + k])
        if len(cs) != len(row): sys.exit(f"row width {len(cs)} != {len(row)}: {row[:1]}")
        for c, txt in zip(cs, row): cell_set(c, txt)
def block(E, i0, i1, texts):
    ps = E[i0:i1 + 1]
    assert all(isinstance(p, Paragraph) for p in ps)
    last = ps[-1]
    for k, t in enumerate(texts):
        if k < len(ps): set_text(ps[k], t); tail = ps[k]
        else:
            new = copy.deepcopy(last._p); tail._p.addnext(new)
            tail = Paragraph(new, last._parent); set_text(tail, t)
    for p in ps[len(texts):]: p._p.getparent().remove(p._p)
def lessons():
    js = f"const m=require('{ROOT}generators/data/{MOD}_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
    return json.loads(subprocess.check_output(["node", "-e", js]))
LES = lessons()
assert len(LES) == 6
LID = {k + 1: v[0] for k, v in enumerate(LES)}

# ---------------------------------------------------------------- the item bank (single source for booklet, key, codes json)
KEY = {
 "1a": ("i F   ii T   iii F", "i: M1   ii: M6   iii: M9"),
 "1b": ("B", "A: M1   C: M2   D: M1"),
 "1c": ("A", "B: M1   C: M6   D: SF"),
 "2a": ("i T   ii F   iii T", "i: M2   ii: M2   iii: M2"),
 "2b": ("C", "A: M2   B: M2   D: M2"),
 "2c": ("D", "A: M2   B: M5   C: SF"),
 "3a": ("i T   ii F   iii F", "i: M3   ii: M3   iii: M3"),
 "3b": ("D", "A: M3   B: M3   C: M3"),
 "3c": ("B", "A: M5   C: M6   D: SF"),
 "4a": ("i T   ii T   iii F", "i: M4   ii: M4   iii: M4"),
 "4b": ("A", "B: M4   C: M4   D: M5"),
 "4c": ("C", "A: M4   B: M4   D: SF"),
 "5a": ("B  (40%)", "A: calc: forgot to multiply by 100   C: calc: subtracted 32 from 80   D: calc: divided the wrong way round (80 ÷ 32 × 100)"),
 "5b": ("C", "A: calc: divided the wrong way round   B: calc: subtracted instead of dividing   D: calc: forgot to multiply by 100"),
 "6a": ("i F   ii F   iii T", "i: M8   ii: M7   iii: M8"),
 "6b": ("A", "B: M8   C: M7   D: M7"),
 "6c": ("D", "A: M8   B: M7   C: SF"),
 "7a": ("i Disagree   ii Agree   iii Disagree", "i: M9   ii: M9   iii: M5"),
 "7b": ("B", "A: M9   C: M5"),
 "7c": ("Written: see Section 7", "—"),
}

# ---------------------------------------------------------------- QUESTION BOOKLET (indices are body elements of the template booklet)
BOOK = {
 0: ("Introduction to Biology: Unit Test", "Animal Gaseous"),
 # Q1
 3: ("Question 1.  Living Things Around a Bungoma School", "Question 1."),
 4: ("Learners at a school in Bungoma go on a short walk. They see a maize farm, cows grazing, mosquitoes over a pool, a river with fish and people fishing, and a mandazi seller who mixes yeast into her dough. Their teacher asks which of these Biology studies, and why.", "At Kisumu"),
 5: ("1a  Decide whether each statement is True or False. About what Biology studies…", "1a"),
 6: ("i.  Biology studies only plants and animals, so the yeast used for mandazi is not part of Biology.", "i."),
 7: ("ii.  How the river, its fish and the people who fish there affect one another is part of Biology.", "ii."),
 8: ("iii.  Only learners who plan to become doctors need to study Biology.", "iii."),
 9: ("1b  Which ONE is the BEST meaning of Biology, using what the learners saw on their walk?", "1b"),
 10: ("A.  The study of plants only, such as the maize and the trees that grow on farms and in forests.", "A."),
 11: ("B.  The study of living organisms and how they interact with each other and their surroundings.", "B."),
 12: ("C.  The study of the human body, which is the work that doctors and nurses do in hospitals.", "C."),
 13: ("D.  The study of animals, which means learning the names of every animal that lives in Kenya.", "D."),
 14: ("1c  Which reason BEST supports your answer to 1b?", "1c"),
 15: ("A.  Maize, yeast, fish and people are all alive, and each depends on its surroundings.", "A."),
 16: ("B.  Biology is done only in a laboratory, so the things seen on a walk outside are not part of it.", "B."),
 17: ("C.  Each living thing on the walk lives on its own and has no effect on the others.", "C."),
 18: ("D.  Bungoma is in western Kenya, where many families grow maize and keep cows.", "D."),
 # Q2
 19: ("Question 2.  Biology at Work in Everyday Life", "Question 2."),
 20: ("In Nairobi, Mama Wairimu adds yeast to her dough so that her mandazi rise. In Machakos, her brother plants beans between his rows of maize and adds manure, and he gets more bags per acre. In Nyeri, a youth group plants trees on bare, eroded land.", "Before a race"),
 21: ("2a  Decide whether each statement is True or False. About how Biology is applied…", "2a"),
 22: ("i.  Using yeast, a living thing, to make mandazi rise is an application of Biology to food.", "i."),
 23: ("ii.  Biology is applied only in hospitals, so the farmer who adds manure is not using Biology.", "ii."),
 24: ("iii.  Planting trees on bare, eroded land is an application of Biology to conservation.", "iii."),
 25: ("2b  Which ONE area of everyday life BEST fits the work of the farmer in Machakos?", "2b"),
 26: ("A.  Health, because hard work on the farm keeps the farmer fit and strong all year.", "A."),
 27: ("B.  Industry, because the beans and the maize are later sold at the market for money.", "B."),
 28: ("C.  Agriculture, because knowing how crops grow is used to get a bigger harvest.", "C."),
 29: ("D.  None, because farming is learned at home from parents, so it is not a science.", "D."),
 30: ("2c  Which reason BEST supports your answer to 2b?", "2c"),
 31: ("A.  Biology is the study of diseases, so it belongs only in clinics and hospitals.", "A."),
 32: ("B.  A farm problem belongs to one area only, so it cannot also be about food.", "B."),
 33: ("C.  Beans and maize are grown together on many small farms in Kenya.", "C."),
 34: ("D.  Knowing what crop plants need from the soil helps a farmer to grow more food.", "D."),
 # Q3
 35: ("Question 3.  The Shrinking Catch at Lake Naivasha", "Question 3."),
 36: ("At Lake Naivasha, a fisheries officer finds that water hyacinth now covers much more of the lake. The water under the mats has less oxygen, and the fishers catch fewer fish. A crop scientist on the same team studies the yellow leaves of the maize on farms beside the lake.", "During a race"),
 37: ("3a  Decide whether each statement is True or False. About the fields of study in Biology…", "3a"),
 38: ("i.  Botany is the study of plants, so it helps to explain the yellow maize leaves.", "i."),
 39: ("ii.  Anatomy studies how body parts work, and Physiology studies how they are built.", "ii."),
 40: ("iii.  Taxonomy is the study of how living things affect their environment.", "iii."),
 41: ("3b  Which ONE field BEST explains the link between the hyacinth, the oxygen and the fish?", "3b"),
 42: ("A.  Taxonomy, because the officer must first give the hyacinth and the fish their names.", "A."),
 43: ("B.  Anatomy, because fish have gills, and gills are the body parts that take in oxygen.", "B."),
 44: ("C.  Botany, because water hyacinth is a plant, and Botany is the study of plants.", "C."),
 45: ("D.  Ecology, because it studies how organisms affect each other and their environment.", "D."),
 46: ("3c  Which reason BEST supports your answer to 3b?", "3c"),
 47: ("A.  Botany alone can explain the problem, because the whole problem began with a plant.", "A."),
 48: ("B.  The problem links a plant, the water and the fish, not one kind of organism alone.", "B."),
 49: ("C.  The fish and the hyacinth are separate problems, so they must be studied apart.", "C."),
 50: ("D.  Many families around Lake Naivasha earn money from fishing and farming.", "D."),
 # Q4
 51: ("Question 4.  Fevers and Stomach Illness in Busia", "Question 4."),
 52: ("At a health centre in Busia, a laboratory technologist finds the malaria parasite, Plasmodium, in the blood slides of many sick children. An entomologist finds Anopheles mosquitoes breeding in stagnant pools near their homes. Other children have stomach illness after drinking unboiled water.", "At the end"),
 53: ("4a  Decide whether each statement is True or False. About more fields of study in Biology…", "4a"),
 54: ("i.  Bacteria in unboiled water are studied in Microbiology.", "i."),
 55: ("ii.  Genetics studies how features, such as resisting a maize disease, pass from parents to offspring.", "ii."),
 56: ("iii.  Biotechnology is the study of insects, such as the Anopheles mosquito.", "iii."),
 57: ("4b  Which ONE explains BEST why both Parasitology and Entomology are needed to understand malaria in Busia?", "4b"),
 58: ("A.  Parasitology studies the Plasmodium parasite; Entomology studies the mosquito that carries it.", "A."),
 59: ("B.  Both fields study mosquitoes in the same way, so either field alone would be enough to explain it.", "B."),
 60: ("C.  Malaria is caused by bacteria in dirty water, so only Microbiology is really needed for it.", "C."),
 61: ("D.  Each disease belongs to one field only, so only one of the two fields is really needed here.", "D."),
 62: ("4c  Which reason BEST supports your answer to 4b?", "4c"),
 63: ("A.  A mosquito is itself a parasite, so studying the insect is the same as studying the germ.", "A."),
 64: ("B.  Unboiled water causes both the malaria and the stomach illness in the children.", "B."),
 65: ("C.  The parasite and the mosquito are two different organisms, and each has its own field.", "C."),
 66: ("D.  Busia is a busy town on the border between Kenya and Uganda.", "D."),
 # Q5
 67: ("Question 5.  The Clinic Record in Siaya", "Question 5."),
 68: ("A health centre in Siaya treated 80 children in 4 weeks. Of these, 32 had malaria (sample figures). Percentage = (number of children with malaria ÷ total number of children) × 100. You do not need a calculator.", "A clinical"),
 69: ("5a  What percentage of the children had malaria?", "5a"),
 70: ("A.  0.4%", "A."),
 71: ("B.  40%", "B."),
 72: ("C.  48%", "C."),
 73: ("D.  250%", "D."),
 74: ("5b  Which working gives the correct answer?", "5b"),
 75: ("A.  80 ÷ 32 × 100 = 250%", "A."),
 76: ("B.  80 − 32 = 48, so 48%", "B."),
 77: ("C.  32 ÷ 80 × 100 = 40%", "C."),
 78: ("D.  32 ÷ 80 = 0.4, so 0.4%", "D."),
 # Q6
 79: ("Question 6.  Choosing a Career in Garissa", "Question 6."),
 80: ("Abdi, a Grade 10 learner in Garissa, uses a wheelchair. He enjoys finding out about germs and scores well in Biology. His uncle says that laboratory work is not for people like him. Abdi’s sister Fatuma wants to study insects, but a neighbour says that this is a job for men.", "Odhiambo"),
 81: ("6a  Decide whether each statement is True or False. About careers and career choice…", "6a"),
 82: ("i.  Fatuma should not become an entomologist, because studying insects is a job for men.", "i."),
 83: ("ii.  A nutritionist mainly uses Entomology to plan healthy meals for families.", "ii."),
 84: ("iii.  A learner’s interest and ability should help to decide their career.", "iii."),
 85: ("6b  Which ONE career BEST fits Abdi’s interest and his strength in Biology?", "6b"),
 86: ("A.  Laboratory technologist, using Microbiology to find germs in blood and water.", "A."),
 87: ("B.  A job away from science, because a wheelchair user cannot work in a laboratory.", "B."),
 88: ("C.  Entomologist, because germs are very small insects that live in dirty water.", "C."),
 89: ("D.  Fisheries officer, because Microbiology is mainly the study of fish in lakes.", "D."),
 90: ("6c  Which reason BEST supports your answer to 6b?", "6c"),
 91: ("A.  A career should match the place where a person grew up and what the neighbours expect.", "A."),
 92: ("B.  Germs are studied in Entomology, which is the study of very small living things.", "B."),
 93: ("C.  Garissa is a hot, dry county in the north-east of Kenya.", "C."),
 94: ("D.  Interest and ability should decide a career; disability and stereotypes should not.", "D."),
 # Q7
 95: ("Question 7.  Why Study Biology? A Year Near Mbita", "Question 7."),
 96: ("A team of four professionals worked for one year in a village near Mbita, on the shore of Lake Victoria. Learners in Kakamega read what changed (sample data in the table). Three learners make claims about why it is important to study Biology.", "A class"),
 100: ("7a  Do you Agree or Disagree with each learner?", "7a"),
 101: ("i.  Wekesa", "i."),
 102: ("ii.  Nafula", "ii."),
 103: ("iii.  Chebet", "iii."),
 104: ("7b  The learners read the table (sample data). Which claim do the data support BEST?", "7b"),
 107: ("A.  Wekesa’s claim", "A."),
 108: ("B.  Nafula’s claim", "B."),
 109: ("C.  Chebet’s claim", "C."),
 110: ("7c  On your answer sheet: (i) Explain how the data support the claim you chose. (ii) Name ONE more piece of evidence you would collect to test that claim.", "7c"),
}
CLAIMS = {
 97: ("Wekesa", "“Biology matters only to people who will become doctors. The changes on the farms and at the lake had nothing to do with it.”"),
 98: ("Nafula", "“Biology helped in many parts of everyday life at once. Farming, health, food and the lake each improved through a different professional.”"),
 99: ("Chebet", "“One professional could have made all of these changes alone, because all the problems are really one problem.”"),
}
Q7TABLE = [["What was measured, and who worked on it (sample data)", "Before → after one year"],
           ["Farms with yellow maize, out of 20 (agriculture: crop scientist)", "12 → 4"],
           ["Children treated for malaria in 4 weeks (health: entomologist)", "40 → 15"],
           ["Families eating mostly ugali, out of 30 (food: nutritionist)", "24 → 10"],
           ["Fish caught per boat each day, in kg (conservation: fisheries officer)", "12 → 20"]]

def option_checks():
    """Correct option never the strictly longest; letter spread; every lettered part has four options (7b three)."""
    opts = {}
    cur = None
    for i in sorted(BOOK):
        t = BOOK[i][0]
        m = re.match(r"^(\d[a-c])\s", t)
        if m: cur = m.group(1); opts[cur] = {}; continue
        m = re.match(r"^([A-D])\.\s+(.*)", t)
        if m and cur: opts[cur][m.group(1)] = m.group(2)
    seq = ""
    for part, (cor, why) in KEY.items():
        if not re.match(r"^[A-D]\b", cor): continue
        L = {k: len(v) for k, v in opts[part].items()}
        a = cor[0]; seq += a
        s = sorted(L.values())
        if L[a] == s[-1] and s[-1] > s[-2]: sys.exit(f"{part}: correct option {a} is the longest {L}")
    from collections import Counter
    c = Counter(seq)
    assert max(c.values()) / len(seq) <= 0.40, c
    return seq, c

def build_booklet():
    d = docx.Document(glob.glob(SRC + "*QuestionBooklet_v2.docx")[0]); E = elems(d)
    for i, (t, pre) in BOOK.items(): setp(E, i, t, pre)
    for i, (name, q) in CLAIMS.items(): set_claim(E[i], name, q)
    fill(E[105], Q7TABLE, first=0)
    d.save(DST + STEM + "QuestionBooklet_v2.docx")

def build_sheet():
    d = docx.Document(glob.glob(SRC + "*AnswerSheet_v2.docx")[0]); E = elems(d)
    setp(E, 0, f"ANSWER SHEET · {UNIT} (Biology Grade 10)", "ANSWER SHEET")
    setp(E, 4, "7c (i) How do the data support the claim you chose?  (ii) What ONE more piece of evidence would you collect?", "7c")
    d.save(DST + STEM + "AnswerSheet_v2.docx")

# ---------------------------------------------------------------- codes: (id, wording, where addressed, short, tally text, lessons)
CODES = [
 ("M1", "Has a narrow idea of what Biology is: only plants and animals (not microorganisms such as yeast, or people), only naming things, or only laboratory work.",
  "Lesson 1 (class definition from print and safe online sources: 'the scientific study of living organisms and their interactions with each other and the environment'; the living things in Nyamware include maize, mosquitoes, fish, children and hyacinth); Lesson 3 (the teacher addresses 'Biology is only about animals').",
  "Narrow idea of what Biology is", "Biology is only plants and animals, only names, or only the laboratory", [1, 3]),
 ("M2", "Thinks Biology is applied in one area only (health, hospitals and doctors), so farming, food, industry and conservation, or everyday uses such as yeast, are not Biology.",
  "Lesson 2 (five evidence stations: agriculture, health, food, industry, conservation; the Application Table; the teacher corrects 'Only doctors use Biology'); supporting phenomena (yeast in mandazi, mala, the Green Belt Movement).",
  "Biology is applied only in health", "Biology is used only in hospitals and health", [2]),
 ("M3", "Mixes up the fields of Lesson 3: Botany, Zoology, Taxonomy, Anatomy, Physiology and Ecology (for example Anatomy and Physiology swapped, or Taxonomy taken as the study of the environment), or picks a field from one familiar word.",
  "Lesson 3 (six evidence stations with a one-line definition each; Anatomy is structure and Physiology is function, 'structure versus function'; the CER chart matches each field to part of Nyamware).",
  "Mixes up Botany, Zoology, Taxonomy, Anatomy, Physiology, Ecology", "Lesson 3 fields mixed up", [3]),
 ("M4", "Mixes up the fields of Lesson 4: Microbiology, Parasitology, Entomology, Genetics, Biotechnology and Biochemistry (for example the mosquito is taken to be the malaria parasite, malaria is blamed on bacteria, or Biotechnology is taken as the study of insects).",
  "Lesson 4 (fishing game with 18 cards: field, definition, Nyamware evidence; 'How is Parasitology different from Entomology if both are involved in malaria?'; Plasmodium is the parasite, Anopheles the insect that carries it).",
  "Mixes up Microbiology, Parasitology, Entomology, Genetics, Biotechnology, Biochemistry", "Lesson 4 fields mixed up", [4]),
 ("M5", "Thinks one problem belongs to one field or one area only, or that one professional (one field) could solve a community's problems alone.",
  "Lesson 2 ('Why could one person not solve the whole problem?'); Lessons 3 and 4 (fields work together, for example Parasitology and Entomology on malaria; 'Why could no single professional solve all of Nyamware's problems?'); Lesson 6 (the CER on why Nyamware needed five professionals).",
  "One field or one professional is enough", "One field or one professional is enough", [2, 3, 4, 6]),
 ("M6", "Thinks living things and their surroundings do not affect each other, so the problems of a place are separate (for example the hyacinth has nothing to do with the fish or the mosquitoes).",
  "Lesson 1 (Four Corners; the teacher tallies predictions that link problems and those that treat them as separate); Lesson 2 (how the five areas link); Lesson 3 (hyacinth, oxygen, fish and mosquito pools: Ecology); Lesson 6 (one sentence on how the problems were linked).",
  "Living things and their surroundings are not linked", "Problems and living things are not linked", [1, 2, 3, 6]),
 ("M7", "Matches a career to the wrong field of Biology (for example an entomologist studies germs, a nutritionist uses Entomology, a fisheries officer uses Microbiology).",
  "Lesson 5 (Professional Profile Cards: crop scientist = Botany; laboratory technologist = Microbiology and Parasitology; entomologist = Entomology; fisheries officer = Zoology and Ecology; nutritionist = Physiology and Biochemistry; the career wheel).",
  "Career matched to the wrong field", "Career matched to the wrong field", [5]),
 ("M8", "Thinks gender, culture, disability, environment (where a person lives or studies) or stereotypes should decide a career, rather than interest and ability.",
  "Lesson 5 (Case Cards sorted into 'should influence' (interest, ability) and 'should not influence' (gender, culture, disability, environment, stereotypes); resource person where possible); Lesson 6 (reflection: 'What should never decide my career choice?').",
  "Gender, culture, disability, environment or stereotypes decide a career", "Career decided by gender, culture, disability, place or stereotypes", [5, 6]),
 ("M9", "Thinks studying Biology matters only for people who will become doctors or scientists, not for everyone's everyday life (food, health and the environment).",
  "Lesson 2 (exit statement 'Biology is important in Nyamware because...'; 'Only doctors use Biology' corrected); Lesson 6 (before and after data; the Key Inquiry Question 'Why is it important to study Biology?' answered with evidence).",
  "Biology matters only to future doctors or scientists", "Biology is important only for future doctors", [2, 6]),
 ("SF", "Does not link the idea to the situation (a true or everyday fact that does not answer the question).",
  "The driving question and the Final Explanation (L1, L6).", "Does not link the idea to the situation", "Does not link the idea to the situation", [1, 6]),
 ("calc", "Calculation error in a percentage: forgets to multiply by 100, divides the wrong way round, or subtracts instead of dividing.",
  "Percentages from the Nyamware data: 36 of 60 = 60% (Lessons 1 and 2), 18 of 25 = 72% (Lesson 4), 60 to 28 is a drop of about 53% (Lesson 6).",
  "Calculation error", "Calculation error", [2, 4, 6]),
]
CODE_ORDER = [c[0] for c in CODES]
LINE_DESC = {
 "1a i": "yeast is not part of Biology", "1a ii": "river, fish and people affect one another", "1a iii": "only future doctors need Biology",
 "1b": "meaning of Biology", "1c": "reason for the meaning of Biology",
 "2a i": "yeast for mandazi is Biology applied to food", "2a ii": "Biology is applied only in hospitals", "2a iii": "tree planting is Biology applied to conservation",
 "2b": "area of everyday life for the farmer", "2c": "reason for the area",
 "3a i": "Botany and the yellow maize", "3a ii": "Anatomy and Physiology swapped", "3a iii": "Taxonomy as the study of the environment",
 "3b": "field for the hyacinth, oxygen and fish link", "3c": "reason for the field",
 "4a i": "Microbiology and bacteria in water", "4a ii": "Genetics and inherited features", "4a iii": "Biotechnology as the study of insects",
 "4b": "why Parasitology and Entomology are both needed", "4c": "reason for both fields",
 "5a": "percentage of children with malaria", "5b": "working for the percentage",
 "6a i": "a girl should not be an entomologist", "6a ii": "a nutritionist uses Entomology", "6a iii": "interest and ability should decide a career",
 "6b": "career for Abdi", "6c": "reason for Abdi's career",
 "7a i": "Wekesa: Biology only for future doctors", "7a ii": "Nafula: Biology helped many areas, each through a different professional", "7a iii": "Chebet: one professional could do it all",
 "7b": "claim the data support",
}
def code_lines():
    out = {c: [] for c in CODE_ORDER}
    for part, (cor, why) in KEY.items():
        if part == "7c": continue
        if re.match(r"^[A-D]\b", cor):
            for m in re.finditer(r"\b([A-D])\s*:\s*(.*?)(?=\s{3,}[A-D]\s*:|$)", why):
                code = re.search(r"\b(M\d|SF|calc)\b", m.group(2)).group(1)
                out[code].append(part + " " + m.group(1))
        else:
            for m in re.finditer(r"\b(i{1,3}|iv):\s*(\S+)", why): out[m.group(2)].append(part + " " + m.group(1))
    return out
def write_codes_json():
    lines = code_lines()
    js = {"unit": f"{MOD} {UNIT}", "unitId": UNIT_ID, "template": "Biology_Animal_Gaseous_Exchange_and_Respiration_v2",
          "lessons": {f"L{k}": lid for k, lid in LID.items()},
          "codes": [{"id": cid, "wording": wording, "short": short, "lessons": [f"L{n}" for n in les], "lessonIds": [LID[n] for n in les],
                     "addressed_in_unit": where,
                     "question_lines": [{"line": ln, "about": LINE_DESC.get(ln if ln.split()[-1] in ("i", "ii", "iii") else ln.split()[0], "")} for ln in lines[cid]]}
                    for cid, wording, where, short, tally, les in CODES]}
    with open(HERE + "prepost_v2_bio_1_1_codes.json", "w", encoding="utf-8") as f: json.dump(js, f, ensure_ascii=False, indent=1)
    return lines

# ---------------------------------------------------------------- TEACHER GUIDE
NOTES = [  # (checks, watch, ifmiss) per question
 ("Whether learners can say what Biology studies (living organisms and how they interact with each other and their surroundings), using a walk past familiar things: crops, cows, mosquitoes, a river with fish, and yeast (Lesson 1, the class definition). Line 1a iii checks the idea behind the Key Inquiry Question: Biology is for everyone, not only future doctors (Lessons 2 and 6).",
  "Learners may leave out microorganisms such as yeast, or think Biology is only names or only the laboratory (M1); think it is only about the human body in hospitals (M2); think living things have no effect on each other (M6); or think only future doctors need Biology (M9). Option D in 1c is true but does not answer the question (SF).",
  "Lesson 1 (the class definition and the list of living things and parts of the environment in Nyamware). Ask: 'Is yeast alive? Does the river affect the fish, and the fish the people?'"),
 ("Whether learners can recognise how Biology is applied in everyday life, in the five areas the unit uses (agriculture, health, food, industry, conservation), and place a farmer's work in agriculture (Lesson 2). The yeast and the tree planting follow the unit's supporting phenomena (mandazi, the Green Belt Movement).",
  "Learners may think Biology is used only in hospitals, or that farming is not a science (M2), or that a farm problem belongs to one area only (M5). Option C in 2c is true but does not explain the choice (SF).",
  "Lesson 2 (the five evidence stations and the Application Table). Ask: 'Which living things are involved here? How does knowing about them help the people?'"),
 ("Whether learners can match a situation to a field of Lesson 3 (Botany, Taxonomy, Anatomy, Physiology, Ecology) and see that the hyacinth, the oxygen and the fish are a link between organisms and their environment, which is Ecology. Lake Naivasha is a new place; the unit's own lake is Lake Victoria.",
  "Learners may swap Anatomy and Physiology, take Taxonomy as the study of the environment, or pick a field from one word such as 'plant' or 'gills' (M3); think one field can explain everything (M5); or think the fish and the hyacinth are separate problems (M6).",
  "Lesson 3 (the six stations, the CER chart and 'structure versus function'). Ask: 'Is this about one organism, or about how organisms and their surroundings affect each other?'"),
 ("Whether learners can tell apart the fields of Lesson 4 in a health situation: Microbiology (bacteria in water), Parasitology (the Plasmodium parasite), Entomology (the Anopheles mosquito), Genetics (inherited features) and Biotechnology, and see why malaria needs both Parasitology and Entomology.",
  "Learners may think the mosquito is the parasite, blame malaria on dirty water or bacteria, or take Biotechnology as the study of insects (M4); or think a disease belongs to one field only (M5).",
  "Lesson 4 (the fishing game and the pairs' question 'How is Parasitology different from Entomology if both are involved in malaria?'). Ask: 'Which is the germ, and which is the insect that carries it?'"),
 ("Whether learners can work out a percentage from a clinic record, as the unit does with its own data (36 of 60 = 60%, Lessons 1 and 2; 18 of 25 = 72%, Lesson 4; a drop of about 53%, Lesson 6). The formula is given and 32 ÷ 80 works by hand.",
  "Learners may forget to multiply by 100 (0.4%), subtract (48%) or divide the wrong way round (250%) (all calc).",
  "Lesson 2 (the teacher's worked percentage at the stations) and Lesson 4 (36/60 = 60%). Ask: 'Which number is the part and which is the whole? Can a part be more than 100% of the whole?'"),
 ("Whether learners can link a career to the field it uses (a laboratory technologist uses Microbiology, Lesson 5) and decide which factors should guide a career choice: interest and ability, and not gender, disability, culture, environment or stereotypes (Lesson 5 Case Cards; Lesson 6 reflection).",
  "Learners may think a girl should not study insects, or that a wheelchair user cannot work in a laboratory, or that a career should follow where a person grew up (M8); or match a career to the wrong field (M7). Option C in 6c is true but does not answer the question (SF).",
  "Lesson 5 (the Professional Profile Cards and the Case Cards). Ask: 'Which factors on the card should decide a career? Which should never decide it?' Handle disability with care; do not ask learners about their own circumstances."),
 ("Whether learners can use before-and-after data from a village they have not studied to judge three claims about why Biology is important, and plan further evidence. It tests outcome d and the Key Inquiry Question through reasoning, and the unit's idea that different professionals using different fields each solved a different part (Lesson 6).",
  "Learners may agree with Wekesa because Biology seems to be about doctors (M9), or with Chebet because the problems are linked (M5). Some ignore the table and choose the claim that sounds familiar.",
  "Lesson 6 (the before and after table and the CER organiser 'How did Biology help Nyamware, and why did it need five different professionals?'). Ask: 'Which rows changed? Who worked on each one?'"),
]
QTAB = [
 ["1  Living Things Around a Bungoma School", "a) explain the application of Biology in everyday life (the meaning of Biology); KIQ: why it is important to study Biology (line 1a iii)", "L1 (L2, L6)"],
 ["2  Biology at Work in Everyday Life", "a) explain the application of Biology in everyday life (agriculture, food, conservation)", "L2"],
 ["3  The Shrinking Catch at Lake Naivasha", "b) relate fields of study in Biology to career opportunities (fields: Botany, Taxonomy, Anatomy, Physiology, Ecology; a fisheries officer and a crop scientist)", "L3"],
 ["4  Fevers and Stomach Illness in Busia", "b) relate fields of study in Biology to career opportunities (fields: Microbiology, Genetics, Biotechnology, Parasitology, Entomology; a laboratory technologist and an entomologist)", "L4"],
 ["5  The Clinic Record in Siaya", "a) application of Biology in health, read from data; beyond KICD: the percentage (KICD lists no calculation; the unit uses percentages)", "L2, L4 (L1, L6)"],
 ["6  Choosing a Career in Garissa", "b) relate fields of study to career opportunities; c) careers related to fields of study; KICD experience: factors that should and should not influence career choice", "L5 (L6)"],
 ["7  Why Study Biology? A Year Near Mbita", "d) appreciate the importance of Biology in everyday life (reasoning only); KIQ: why is it important to study Biology?", "L6 (L2)"],
]
PTS = [(r[0], f"{r[0][0]}a: 1 per line (3);  {r[0][0]}b: 1;  {r[0][0]}c: 1", "5") for r in QTAB]
PTS[4] = (QTAB[4][0], "5a: 1;  5b: 1", "2")
PTS[6] = (QTAB[6][0], "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7")

def build_guide():
    d = docx.Document(glob.glob(SRC + "*TeacherGuide_v2.docx")[0]); E = elems(d)
    setp(E, 1, f"Teacher Guide: {UNIT} Pre/Post Assessment", "Teacher Guide")
    setp(E, 2, f"Biology Grade 10  ·  KICD Sub-Strand 1.1 {UNIT}  ·  Use with the Question Booklet and Answer Sheet", "Biology Grade 10")
    setp(E, 3, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)", "Unit ID")
    setp(E, 6, "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 6. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.", "The pretest")
    setp(E, 11, "Posttest: one session AFTER Lesson 6. It does not replace the Final Explanation, which is the unit's summative task.", "Posttest")
    setp(E, 14, "Not tested on paper: the hands-on and group work (searching print and safe internet sources, the evidence stations, the fishing game and flashcards, building and presenting the career wheel, the Driving Question Board, the resource person's visit, the peer feedback and the reflections). Assess these by observation during the lessons. The paper items test the reasoning behind them. Fields and careers are never asked as a list to recall: every item gives a situation.", "Not tested on paper")
    setp(E, 15, "Learners do not need a calculator. In Question 5 the formula is given and 32 ÷ 80 = 0.4 works by hand, but learners may need working space; they can use the margin of the answer sheet.", "Learners do not need")
    setp(E, 16, "Items test only ideas that are in the KICD design and were taught in a named lesson. KICD lists twelve fields; ten are used: Botany, Taxonomy, Anatomy, Physiology and Ecology (Question 3), Microbiology, Genetics, Biotechnology, Parasitology and Entomology (Questions 4 and 6). Zoology and Biochemistry have no line of their own (the 28 to 32 line limit leaves no room). One thing goes a little beyond KICD, which lists no calculation: the percentage in Question 5, which the unit itself works out from its data in Lessons 1, 2, 4 and 6.", "Items test only")
    setp(E, 22, "Question 5 is a calculation (a percentage from a clinic record, then the working). Question 7 is an argument from data (Agree/Disagree, one choice from the data, and one short written answer in two parts).", "Question 5 is a calculation")
    fill(E[24], QTAB); cell_set(E[24].rows[0].cells[1], "KICD Sub-Strand 1.1 learning outcome")
    setp(E, 26, "Outcome d) (“appreciate the importance of Biology in everyday life”) is an attitude. It is not scored as an attitude; the reasoning behind it (the Key Inquiry Question, why it is important to study Biology) is tested in Question 7 and line 1a iii. Outcome c) (illustrate the careers) is shown through the career wheel, a product that is assessed by observation; the field-career links behind it are tested in Question 6.", "Outcome f)")
    for k, i in enumerate((29, 31, 33, 35, 37, 39, 41)):
        titles = [r[0] for r in QTAB]
        setp(E, i - 1, f"Question {titles[k][0]}.  {titles[k][3:]}", "Question")
        t = E[i]
        for r, txt in zip(t.rows, NOTES[k]): cell_set(r.cells[1], txt)
    kt = E[44]; assert kt.rows[1].cells[0].text.strip() == "1a" and len(kt.rows) == 21
    for r, (part, (cor, why)) in zip(kt.rows[1:], KEY.items()):
        assert r.cells[0].text.strip() == part, (r.cells[0].text, part)
        cell_set(r.cells[1], cor); cell_set(r.cells[2], why)
    setp(E, 46, "Question 5 working: percentage = 32 ÷ 80 × 100 = 0.4 × 100 = 40%. Wrong values: 0.4% (forgot to multiply by 100), 48% (80 − 32, a subtraction), 250% (80 ÷ 32 × 100, divided the wrong way round; a part cannot be more than 100% of the whole).", "Question 5 working")
    ct = E[50]; assert len(ct.rows) == 1 + len(CODES)
    for r, (cid, wording, where, short, tally, les) in zip(ct.rows[1:], CODES):
        cell_set(r.cells[0], cid); cell_set(r.cells[1], wording); cell_set(r.cells[2], where)
    tt = E[53]; assert len(tt.rows) == 1 + len(CODES)
    for r, (cid, wording, where, short, tally, les) in zip(tt.rows[1:], CODES):
        cell_set(r.cells[0], cid); cell_set(r.cells[1], tally); cell_set(r.cells[2], "")
    lt = E[56]
    cell_set(lt.rows[4].cells[1], "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: Biology is only about doctors and hospitals; one field explains everything; a career depends on whether you are a boy or a girl).")
    pt = E[61]; assert len(pt.rows) == 9
    for r, (q, how, pts) in zip(pt.rows[1:8], PTS):
        cell_set(r.cells[0], q); cell_set(r.cells[1], how); cell_set(r.cells[2], pts)
    setp(E, 62, "Question 7c rubric (3 points)", "Question 7c")
    rb = E[63]
    cell_set(rb.rows[1].cells[1], "Quotes or describes the numbers: for example farms with yellow maize fell from 12 to 4, malaria cases from 40 to 15 and families eating mostly ugali from 24 to 10, while the fish catch rose from 12 kg to 20 kg per boat; each change is linked to a different professional and a different area of everyday life.")
    cell_set(rb.rows[2].cells[0], "1 point: draws the conclusion")
    cell_set(rb.rows[2].cells[1], "Biology is important in many parts of everyday life (farming, health, food and the lake), and the work needed several professionals using different fields, so Nafula's claim is the one the data support.")
    cell_set(rb.rows[3].cells[0], "1 point: names valid extra evidence")
    cell_set(rb.rows[3].cells[1], "For example: the same measures in a nearby village where no team worked, to compare; the same measures one more year later; which field each professional used and what they advised; data for another area such as industry. Any idea that would genuinely test the claim.")
    setp(E, 64, "A learner who chose Wekesa or Chebet cannot earn the conclusion point, but can still earn the data point and the evidence point if the evidence would genuinely test a claim.", "A learner who chose")
    d.save(DST + STEM + "TeacherGuide_v2.docx")

# ---------------------------------------------------------------- BUILD LOG
COVER = [
 ["a) explain the application of Biology in everyday life", "L1, L2 (L6)", "Meaning of Biology from print and safe online sources, class definition (L1); five application areas with Nyamware evidence stations: agriculture, health, food, industry, conservation; Application Table; CER paragraph (L2).", "Yes: Q1 (meaning of Biology), Q2 (application areas), Q5 (health data)."],
 ["b) relate fields of study in Biology to career opportunities", "L3, L4, L5", "Twelve fields at six stations (L3) and in the fishing game (L4), each with a one-line definition and Nyamware evidence; fields matched to the five professionals (L3, L5).", "Yes: Q3 and Q4 (fields in a situation, each linked to a professional), Q6 (6a ii, 6b, 6c B: career to field)."],
 ["c) illustrate the careers related to fields of study in Biology", "L5, L6 (L1 to L4 build it)", "Career wheel from cardboard, bottle tops and sisal string: hub, 12 fields, careers on the rim; presentations and peer feedback.", "The wheel is a product: not tested on paper. The field-career links behind it: Q6."],
 ["d) appreciate the importance of Biology in everyday life", "L6 (L2)", "Before and after table; CER organiser; 'Studying Biology is important because...'; sticky-note answer to the KIQ.", "An attitude: not scored as such. Its reasoning: Q7 (argument item) and line 1a iii (M9)."],
 ["Key Inquiry Question: Why is it important to study Biology?", "L1 (DQB), L6", "Added to the DQB in L1; answered with the before and after evidence in L6.", "Yes: Q7; line 1a iii."],
 ["Content: Application of Biology", "L2 (L1)", "As (a).", "Yes: Q1, Q2."],
 ["Content: Fields of study and careers related to Biology (KICD list: Botany, Zoology, Taxonomy, Anatomy, Physiology, Ecology, Biochemistry, Biotechnology, Genetics, Parasitology, Microbiology, Entomology)", "L3, L4, L5", "As (b) and (c).", "Ten of the twelve fields: Q3 (Botany, Taxonomy, Anatomy, Physiology, Ecology), Q4 (Microbiology, Genetics, Biotechnology, Parasitology, Entomology), Q6 (Microbiology, Entomology in careers). Zoology and Biochemistry: no line (line limit)."],
 ["Experience: factors that influence career choice (interest, ability) and those that should not (gender, culture, disability, environment, stereotypes)", "L5, L6", "Case Cards sorted into 'should' and 'should not'; resource person where possible; reflection.", "Yes: Q6 (6a i, 6a iii, 6b B, 6c A, 6c D)."],
 ["Experience: search print and non-print media and safe internet sites; fishing games and flashcards; career wheel from local materials; presentations; resource persons", "L1 to L6", "Practical and group activities.", "Not tested (practical); see the Teacher Guide, Section 1."],
 ["Values, PCIs and core competencies (Respect, Responsibility; Environmental Conservation, Safety and Security; Imagination and Creativity, Self-efficacy)", "L1, L3, L5, L6", "Safe sites only, recycled materials, respectful discussion, self-efficacy statement.", "Not tested on paper."],
 ["Suggested Assessment Rubric: ability to relate fields of study in Biology to career opportunities", "L5", "L5 formative assessment; Final Explanation section 2.", "Yes, in part: Q6 (career to field); Q3 and Q4 link each field to a professional's work."],
 ["Beyond KICD: percentages from the Nyamware data (36 of 60 = 60%; 18 of 25 = 72%; a drop of about 53%)", "L1, L2, L4, L6", "Worked by learners at the stations and in the before and after table.", "Q5 only, with the formula given (see Section 5)."],
]
PARAS_S3 = [
 "Nine misconception codes (M1 to M9), SF and calc. They are listed with the unit lessons in the Teacher Guide, Section 5, and in prepost_v2_bio_1_1_codes.json (with the lines that carry each code, for writing the check-for-understanding items). The unit itself names some of them: 'Only doctors use Biology' (Lesson 2, M2 and M9), 'Biology is only about animals' (Lesson 3, M1), 'How is Parasitology different from Entomology if both are involved in malaria?' (Lesson 4, M4), predictions that treat the problems as separate (Lesson 1, M6), 'Why could no single professional solve all of Nyamware's problems?' (Lessons 2, 4 and 6, M5) and the factors that should not decide a career (Lesson 5, M8). M3 and M7 come from the unit's content (field definitions; profile cards) and common learner ideas; the unit does not name them as misconceptions.",
 "Seven questions: 1 Living Things Around a Bungoma School (a; KIQ line), 2 Biology at Work in Everyday Life (a), 3 The Shrinking Catch at Lake Naivasha (b, Lesson 3 fields), 4 Fevers and Stomach Illness in Busia (b, Lesson 4 fields), 5 The Clinic Record in Siaya (a, health data; the calculation item), 6 Choosing a Career in Garissa (b, c, career-choice factors), 7 Why Study Biology? A Year Near Mbita (d and the KIQ; the argument item). 31 circled lines, one written item, 34 points. Template used: Biology_Animal_Gaseous_Exchange_and_Respiration_v2 (7 questions with a calculation slot at Q5 and the argument item at Q7; the 4+1+1+1 layout and 31 lines; the same template as the Cell Structure set, whose builder supplied the method). A same-subject set was required; Plant Nutrition v2 (6 questions, no calculation slot) was the other candidate and was not used, so that the structure matches the Chemistry 1.1 model (The Atom v2: 7 questions, 31 lines, 34 points, calculation Q5, argument Q7).",
 "A new set: no earlier version exists. The unit itself was built on 12 December 2026 (P0 brief 20261213T015810Z-P1; KICD Sub-Strand 1.1, 6 lessons). Guide v2.0 says that introduction sub-strands (1.1 Introduction to Biology, Chemistry and Physics) are mostly careers and branches and are not built unless SeaVuria asks. This set was built at P0's request in the same dispatch, following Mark's 12 December 2026 decision that Chemistry 1.1 Introduction to Chemistry 'should be included' (STATUS.md). The test covers the reasoning the lessons teach and does not test recall of lists of fields or careers.",
 "Lesson coverage, by lessonId: " + "; ".join([
   f"{LID[1]} (L1, the Nyamware puzzle and the meaning of Biology): Q1 (all lines; M1, M6, M9)",
   f"{LID[2]} (L2, application in five areas): Q2 (all lines; M2, M5), Q5 (percentages from the data), 1a iii (M9)",
   f"{LID[3]} (L3, fields I): Q3 (all lines; M3, M5, M6)",
   f"{LID[4]} (L4, fields II): Q4 (all lines; M4, M5), Q5 (percentage)",
   f"{LID[5]} (L5, careers and fair career choice): Q6 (all lines; M7, M8)",
   f"{LID[6]} (L6, synthesis and the KIQ): Q7 (M9, M5), 6a iii and 6c D (reflection on career choice), Q5 (before and after data)"]) + ". Every lesson has at least four lines. Weakest links: the career wheel itself (Lessons 5 and 6) and the presentations are practical; Zoology and Biochemistry have no line.",
 "Anchoring phenomenon (Nyamware village near Kisumu: yellowing maize, malaria and stomach illness, falling fish catches and spreading water hyacinth, and five professionals who each solved one part): its ideas are used in new places so that learners transfer them: Q1 (living things on a walk in Bungoma), Q3 (hyacinth, oxygen and fish at Lake Naivasha), Q4 (malaria and stomach illness in Busia), Q5 (a clinic record in Siaya), Q7 (a team of professionals near Mbita). Supporting phenomena used: yeast in mandazi (Q1, Q2) and tree planting on degraded land (Q2, after the Green Belt Movement). Not used: mala, the marathon runners, mosquito campaigns in Mombasa. Transfer situation never taught: Q7 (a one-year before and after table from a village the unit does not mention; four rows, each linked to a professional). No item uses the unit's own Nyamware numbers.",
]
PARAS_S4 = [
 "• Lesson count: KICD gives 6 lessons for Sub-Strand 1.1; the unit has 6 lessons of 40 minutes (240 minutes), stated in UNIT.totalDuration and the lesson durations. They agree. The test refers to the unit's Lessons 1 to 6.",
 "• Lesson 4 gives 'Weevils released to eat water hyacinth' as Biotechnology evidence. Releasing weevils is usually called biological control, which is closer to Ecology and Entomology than to Biotechnology; only the 'improved bean seed' on the same card is clearly Biotechnology. The test does not use the weevils (line 4a iii only says Biotechnology is not the study of insects).",
 "• Lesson 4's Biochemistry evidence card ('Soil test shows nitrogen shortage; children eat mostly ugali with little protein') repeats Lesson 3's Botany station (nitrogen shortage) and Physiology station (the ugali diet). A learner may find the three fields hard to tell apart from it. The test does not use Biochemistry.",
 "• Lesson 5 links the nutritionist to Physiology and Biochemistry, and Lesson 3 links her to Physiology only. The test uses neither link as a key; line 6a ii only says a nutritionist does not mainly use Entomology.",
 "• The unit's numbers were re-checked and agree: 14 of 20 = 70%; 1,260 kg − 720 kg = 540 kg (about 43%); 36 of 60 = 60%, 18 of 60 = 30%, 6 of 60 = 10%; 18 of 25 = 72%; 40 kg to 15 kg is a drop of 25 kg (62.5%); 10 to 30 hectares is 3 times as much; 60 to 28 is a drop of 32 (about 53%); 8 to 12 bags is 720 kg to 1,080 kg (360 kg more).",
 "• No teacher scheme-of-work template exists for this sub-strand (the unit was built from KICD only). The lesson sequence decides what is taught. ARES resource links in the unit were not used.",
]
PARAS_S5 = [
 "• Pretest and posttest are identical, and the test refers to Lesson 6 as the end of the unit (the unit's count, which equals KICD's 6).",
 f"• KICD numbering is used in all labels: 'KICD Sub-Strand 1.1 {UNIT}'. The module ID (bio_1_1), the KICD number (1.1) and the repository folder (SS1.1_Introduction_to_Biology) agree. File names use the repository title.",
 f"• Permanent ID rule (coordination issue 23): the unit's unitId {UNIT_ID} is printed in the Teacher Guide header and in this log. It was read from META.unitId in generators/data/bio_1_1_data.js.",
 "• The answer sheet follows the layout of the other v2 Biology sheets (name, admission number, class, PRE/POST, circling grid, one written box with two parts for 7c). The keys are by line, so they will carry over to a redesigned sheet.",
 "• Q5 is a calculation although KICD 1.1 lists none, because the template has a calculation slot (as the Chemistry 1.1 model kept one) and the unit works out percentages from its own data in four lessons. The formula is GIVEN. Each wrong value comes from one error (no × 100, subtraction, inverted division), so each carries calc. A teacher may judge that Q5 is not needed for this unit; it is 2 of 34 points.",
 "• Fields and careers are never tested as a recall list (as for Chemistry 1.1, Mark's instruction for introduction units): each line puts a field or career in a situation. The career titles used (crop scientist, fisheries officer, laboratory technologist, entomologist, nutritionist) are the unit's own five professionals.",
 "• Q4b keys Parasitology for the parasite and Entomology for the mosquito, as Lesson 4 does. 4c A ('a mosquito is itself a parasite') is coded M4: Lesson 4 treats the mosquito as the insect that carries the parasite. A teacher may note that a blood-feeding mosquito is sometimes called a parasite in other books; the item does not depend on that wider use.",
 "• Q6 names a learner who uses a wheelchair, because the unit's Case Card (c) uses 'a learner with a physical disability who is strong in Microbiology'. The item asks only which factors should decide a career. The Teacher Guide asks teachers not to ask learners about their own circumstances.",
 "• Q7 asks 'name ONE more piece of evidence' as the guide's Pattern B says. The claims use no number that is not in the table. Nafula's claim is the supported one; Chebet's claim is contradicted because each row is linked to a different professional.",
 "• Words outside KICD and the unit, used only in the situations: walk, grazing, mats, eroded, youth group, wheelchair, border. Words from the unit but not KICD: Plasmodium, Anopheles, water hyacinth, laboratory technologist, entomologist, fisheries officer, nutritionist, crop scientist (KICD itself names the twelve fields).",
 "• Kenyan places: Bungoma, Nairobi, Machakos, Nyeri, Lake Naivasha, Busia, Siaya, Garissa, Mbita, Kakamega. Names: Mama Wairimu, Abdi, Fatuma, Wekesa, Nafula, Chebet. None of the unit's own characters is used.",
 "• KICD levels are given for the five bundle questions (1, 2, 3, 4, 6). Q5 and Q7 are points only; no level rule was invented for them. Overall cut-offs are the exemplars' (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
 "• Several bundles share one code across all their wrong options (for example Q2b: M2 on A, B and D; Q3b: M3 on A, B and C). That keeps the nine-code cap, as in the template, but a wrong answer then shows the code, not which field or area was confused.",
 "• No practical, specimen, dissection or internet task is used. Practical skills are not tested on paper: stated in Teacher Guide Section 1.",
]
INVENT = [
 ["Q5 (sample figures)", "80 children treated in 4 weeks; 32 with malaria; 40%", "Close to the unit's own clinic record (60 children, 36 malaria = 60%) but different, so the unit's homework and Quick Check answer (60%) is not repeated. 32 ÷ 80 = 0.4 exactly; 0.4 × 100 = 40%. Wrong values: 0.4% (no × 100), 80 − 32 = 48 (subtraction), 80 ÷ 32 × 100 = 250% (inverted)."],
 ["Q7 table (sample data)", "Farms with yellow maize 12 → 4 of 20; children treated for malaria in 4 weeks 40 → 15; families eating mostly ugali 24 → 10 of 30; fish per boat each day 12 → 20 kg", "Invented to look like the unit's before and after table (Lesson 6: 14 → 5 farms, 60 → 28 cases, 15 → 24 kg) but for a different village, and with a food row the unit gives only in words. Each row improves, none returns to a perfect value, and each is linked to a different professional. Labelled 'sample data'."],
 ["Q1, Q2, Q3, Q4, Q6 contexts", "No numbers", "Situations only. 'More bags per acre' (Q2) and 'much more of the lake' (Q3) are given without figures."],
]
SELFCHECK = {
 "Every question tests a KICD outcome; nothing beyond KICD is tested.": "Done, with one scoped exception the lesson plans justify: the percentage in Q5 (the unit works percentages in Lessons 1, 2, 4 and 6; formula given). Map in Section 2 and the Teacher Guide. Fields and careers are not tested as recall.",
 "Every term used appears in the KICD design or the unit.": "Done, with the everyday words listed in Section 5.",
 "28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.": "Done. 31 circled lines; one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34). Confirmed by scripts/prepost_check.py.",
 "Answer sheet fits on ONE A4 page.": "Checked by the checker script (converted to PDF).",
 "Correct answers spread across A–D (no letter above 40%).": "SEQ",
 "Every wrong option has exactly one misconception code.": "Done. Each wrong option and each True/False or Agree/Disagree line has exactly one code in the key; none was left uncoded.",
 "No answer-giving stems; each BEST-REASON item follows from the item before it.": "Done. The Q1 stem does not define Biology (1b asks for the meaning). 1c, 2c, 3c, 4c and 6c each support the idea chosen in the item above. The Q4 stem names Plasmodium as the parasite and the entomologist's mosquitoes, as the situation needs; 4b asks why both fields are needed, which the stem does not say.",
 "No homework item tested verbatim.": "Done. The unit's Quick Checks ask the percentage of 36 of 60 children with malaria, field-definition matches set in Nyamware, and 'Parasitology and Entomology are the same field'. Q5 uses 32 of 80 (Siaya); Q3, Q4 and Q6 use new places and people; Q4b asks why both fields are needed, not whether they are the same.",
 "All contexts Kenyan; British spelling; SI units; constants stated.": "Done. Units: kg, per cent. The formula for a percentage is stated in Q5; no constant is needed.",
 "Every calculation re-worked by hand; every answer key entry double-checked.": "Q5: 32 ÷ 80 = 0.4; 0.4 × 100 = 40%. 80 − 32 = 48. 80 ÷ 32 = 2.5; 2.5 × 100 = 250. Key entries were read back from the item bank used to build the booklet and checked against the unit: 1a (L1, L2), 2a (L2), 3a (L3 field definitions), 4a (L4 fishing-game definitions), 6a (L5 profile and Case Cards).",
 "Data tables realistic and labelled 'sample data'.": "Done (Q7b); see Section 6. Q5 figures are labelled 'sample figures'.",
 "No item depends on a practice KICD advises against.": "Done. KICD gives no safety limit for this sub-strand. No item asks learners to handle specimens or use the internet; no learner is asked about personal circumstances.",
 "Build log lists all unit problems, assumptions and invented numbers.": "Done (Sections 4, 5, 6).",
}
JUDGE = [
 "• Scope: is a test on a mostly 'fields and careers' unit worth giving at all? Guide v2.0 says not to build introduction sub-strands unless SeaVuria asks. This set tests only reasoning the lessons teach; the teacher may prefer a shorter test.",
 "• Q5 gives the formula and tests a percentage. KICD 1.1 lists no calculation. Keep it, or replace it with a bundle on Zoology or Biochemistry (the two fields with no line)?",
 "• Q4 calls Plasmodium the parasite and the mosquito the insect that carries it, as Lesson 4 does. Is 4c A ('a mosquito is itself a parasite') fair as a wrong option for this class?",
 "• Q6 uses a learner who uses a wheelchair (after the unit's Case Card c). Is the wording right for the class? No learner is asked about personal circumstances.",
 "• Q7 tests outcome d (an attitude) through an argument from data. Is 'Biology helped in many parts of everyday life, each through a different professional' the right central idea for the Key Inquiry Question?",
 "• Line 2a i keys 'yeast for mandazi is Biology applied to food'. The unit places microorganisms used to make products under industry as well (fish and tea processing). Is 'food' acceptable for a home-made mandazi, as the line says?",
 "• Lesson 4 labels the hyacinth weevils as Biotechnology (see Section 4). The test does not use them; the SoW owner may want to relabel them in the lesson.",
 "• Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes). Q5 needs a division and Q7 needs reading a table and writing, so they are the slowest.",
]

def build_log(seq, cnt):
    d = docx.Document(glob.glob(SRC + "*BuildLog_v2.docx")[0]); E = elems(d)
    setp(E, 1, f"Build Log: {UNIT} Pre/Post Assessment (v2)", "Build Log")
    setp(E, 2, f"Biology Grade 10  ·  KICD Sub-Strand 1.1 {UNIT}  ·  Built by Claude (P1), 12 December 2026 (a new set: no earlier version exists)", "Biology Grade 10")
    setp(E, 3, f"Unit ID (META.unitId in bio_1_1_data.js): {UNIT_ID}", "Unit ID")
    t = E[5]
    rows = [
     ("Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (repo root; version 2.0, approved 3 December 2026) and scripts/prepost_check.py. Followed as written, with one exception: the Guide says 'Introduction sub-strands (1.1 Introduction to Biology, Chemistry and Physics) are mostly careers and branches of the subject. Do not build them unless SeaVuria asks.' This set was built at P0's request (see Section 3), as Chemistry 1.1 was after Mark's 12 December 2026 decision. The Chemistry 1.1 set (Chemistry_Introduction_to_Chemistry_v2, builder prepost_v2_chem_1_1.py) is the model followed."),
     ("Unit (lesson sequence)", "generators/data/bio_1_1_data.js (module bio_1_1; META.unitId as above; file saved 12 December 2026 17:59), the source from which data/outputs/v2/Biology/SS1.1_Introduction_to_Biology/Biology_Introduction_to_Biology_CBE_LessonSequence.docx (12 December 2026 18:01) is built; read in full (unit text, phenomenon, supporting phenomena, the six lessons with their lessonIds and titles). The unit's own title line reads 'Sub-Strand 1.1 (6 Lessons)'. The Quick Check quiz.json was read only to avoid repeating its items; the Final Explanation was not used."),
     ("KICD", "data/new_units_2026-12-13/kicd/bio_1_1_kicd.txt, the extract of data/raw/curriculum_text/g10_biology_kicd_layout.txt lines 371-436 (PDF pp. 18-20) and the strand 1.0 Suggested Assessment Rubric (PDF p. 32): Strand 1.0 Cell Biology and Biodiversity, Sub-Strand 1.1 Introduction to Biology (6 lessons), outcomes a) to d) and the Key Inquiry Question 'Why is it important to study Biology?'. The coverage table data/new_units_2026-12-13/kicd_coverage_bio_1_1.md was also read. KICD gives the list of twelve fields ('include Botany, Zoology, Taxonomy, Anatomy, Physiology, Ecology, Biochemistry, Biotechnology, Genetics, Parasitology, Microbiology, Entomology') and the career factors ('include interest, ability' and 'should not (gender, culture, disability, environment and stereotypes)'). KICD lists no calculation and no apparatus."),
     ("Template set", "data/pre_post_assessments/Biology_Animal_Gaseous_Exchange_and_Respiration_v2/ (7 questions, 31 circled lines, 34 points, calculation at Q5, argument at Q7). Layout, headings and tables were kept and ALL question, key, code and log text was replaced by the script prepost_v2_bio_1_1.py. No question text from any other set was kept. The template folder was not modified."),
     ("Style models", "The Carbon TIME PDFs were not read in this build; the bundle pattern (True/False, choose, give the reason, written reasoning) was taken from the template set."),
    ]
    assert len(t.rows) == 6
    for r, (a, b) in zip(t.rows[1:], rows): cell_set(r.cells[0], a); cell_set(r.cells[1], b)
    fill(E[7], COVER)
    block(E, 9, 14, PARAS_S3)
    block(E, 16, 24, PARAS_S4)
    E = elems(d)
    def idx(prefix):
        return [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith(prefix)][0]
    i5 = idx("5 Assumptions"); i6 = idx("6 Invented")
    block(E, i5 + 1, i6 - 1, PARAS_S5)
    E = elems(d); i6 = idx("6 Invented")
    fill(E[i6 + 1], INVENT)
    setp(E, i6 + 2, "No other number or data set was invented. There are no measurements or constants other than those in Q5 and Q7.", "No other number")
    i7 = idx("7 Step 7"); sc = E[i7 + 1]
    from collections import Counter
    shares = ", ".join(f"{L} {cnt.get(L, 0)}/{len(seq)} = {round(100 * cnt.get(L, 0) / len(seq))}%" for L in "ABCD")
    seltxt = (f"Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5a, 5b, 6b, 6c, 7b): {seq}. Shares: {shares}. "
              "The 'BEST' answers are in different positions (1b B, 2b C, 3b D, 4b A, 6b A). The correct option is not the longest in any lettered item (checked by script).")
    for r in sc.rows[1:]:
        k = r.cells[0].text.strip()
        if k not in SELFCHECK: sys.exit("self-check row not mapped: " + k)
        cell_set(r.cells[1], seltxt if SELFCHECK[k] == "SEQ" else SELFCHECK[k])
    i8 = idx("8 For the teacher"); i9 = idx("9 Hand-over")
    block(E, i8 + 1, i9 - 1, JUDGE)
    E = elems(d); i9 = idx("9 Hand-over")
    setp(E, i9 + 1, f"Built: Biology KICD Sub-Strand 1.1 {UNIT}, module bio_1_1 (this set; a new set, no earlier version). Skipped: all other units. Mathematics is not covered by this guide. The set is a draft for teacher review and sign-off; it has not been uploaded to Drive.", "Built:")
    i10 = idx("10 Lesson IDs")
    lt = E[i10 + 2]; assert isinstance(lt, Table)
    fill(lt, [[str(k), lid, title] for k, (lid, title) in enumerate(LES, 1)])
    setp(E, i10 + 1, f"Permanent identifiers read from generators/data/{MOD}_data.js (unit {UNIT_ID}). Each lesson number is the number in the current sequence on the date of this build; the lessonId is permanent.", "Each lesson number")
    d.save(DST + STEM + "BuildLog_v2.docx")

def stale_scan():
    bad = ["tilapia", "respir", "Gaseous", "RQ", "Odhiambo", "Iten", "Eldoret", "bubbles", "ARES-U-D184MV8J", "3.3", "ARES-L-TCTDVJQX", "lactic",
           "alveol", "diaphragm", "Akinyi", "Kiprop", "Zawadi", "Brian", "Nyando", "oxygen debt", "Lesson 12", "Lesson 7", "Lesson 8", "Lesson 9", "Lesson 10", "bio_3_3", "12 lessons", "breath"]
    n = 0
    for f in glob.glob(DST + "*.docx"):
        d = docx.Document(f)
        txt = "\n".join(p.text for p in (list(d.paragraphs) + [p for t in d.tables for r in t.rows for c in r.cells for p in c.paragraphs]))
        for b in bad:
            if b in txt:
                n += 1; print("STALE", os.path.basename(f), b, [l[:90] for l in txt.split("\n") if b in l][:2])
    return n

if __name__ == "__main__":
    os.makedirs(DST, exist_ok=True)
    seq, cnt = option_checks()
    build_booklet(); build_sheet(); build_guide(); build_log(seq, cnt)
    lines = write_codes_json()
    print("answer letters", seq, dict(cnt))
    print("code lines", {k: len(v) for k, v in lines.items()})
    print("stale hits:", stale_scan())
    print("wrote", DST)
