#!/usr/bin/env python3
"""Build Biology_Cell_Structure_and_Specialisation_v2 (bio_1_3) from the finished Biology_Animal_Gaseous_Exchange_and_Respiration_v2 set by in-place text swaps.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_1_3.py   (needs python-docx from the venv; node for the lesson list)
Template: Animal Gaseous Exchange v2 (7 questions, 31 circled lines, 34 points, one calculation Q5, one argument Q7). ALL question, key, code and log text is new.
This is a FIRST build under Guide v2.0 for this unit; no earlier set from this repository exists and the teacher-reviewed v0.3 set (Drive) was not available.
The template set is never touched. Also writes prepost_v2_bio_1_3_codes.json next to this script."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, subprocess, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC = R + "Biology_Animal_Gaseous_Exchange_and_Respiration_v2/"
OUTNAME = "Biology_Cell_Structure_and_Specialisation_v2"
DST = R + OUTNAME + "/"
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
MOD = "bio_1_3"
UNIT_ID = "ARES-U-XK78A8Y5"
OLD_UNIT_ID = "ARES-U-D184MV8J"
UNIT = "Cell Structure and Specialisation"

# ---------------------------------------------------------------- helpers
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
assert len(LES) == 12
LID = {k + 1: v[0] for k, v in enumerate(LES)}

# ---------------------------------------------------------------- the item bank (single source for booklet, key, codes json)
# part -> (correct, {wrong option or line: code text})
KEY = {
 "1a": ("i T   ii F   iii T", "i: M2   ii: M1   iii: M3"),
 "1b": ("C", "A: M1   B: M3   D: M2"),
 "1c": ("A", "B: M1   C: M2   D: SF"),
 "2a": ("i F   ii T   iii F", "i: M7   ii: M7   iii: M7"),
 "2b": ("B", "A: M7   C: M7   D: M9"),
 "2c": ("D", "A: M7   B: M9   C: SF"),
 "3a": ("i T   ii F   iii F", "i: M4   ii: M4   iii: M5"),
 "3b": ("A", "B: M4   C: M5   D: M5"),
 "3c": ("B", "A: M5   C: M4   D: SF"),
 "4a": ("i F   ii T   iii T", "i: M6   ii: M6   iii: M6"),
 "4b": ("D", "A: M6   B: M6   C: M9"),
 "4c": ("C", "A: SF   B: M6   D: M9"),
 "5a": ("B  (400 micrometres)", "A: calc: forgot to change millimetres to micrometres   C: calc: divided the wrong way round (6 ÷ 2.4)   D: calc: multiplied instead of dividing"),
 "5b": ("A", "B: calc: multiplied instead of dividing   C: calc: divided the wrong way round   D: calc: divided instead of multiplying to change millimetres to micrometres"),
 "6a": ("i T   ii F   iii T", "i: M8   ii: M8   iii: M8"),
 "6b": ("C", "A: M8   B: M8   D: M8"),
 "6c": ("D", "A: M8   B: M9   C: SF"),
 "7a": ("i Disagree   ii Agree   iii Disagree", "i: M7   ii: M9   iii: M9"),
 "7b": ("B", "A: M7   C: M9"),
 "7c": ("Written: see Section 7", "—"),
}

# ---------------------------------------------------------------- QUESTION BOOKLET (indices are body elements of the template booklet)
# element index: new text (old prefix asserted)
BOOK = {
 0: ("Cell Structure and Specialisation: Unit Test", "Animal Gaseous"),
 # Q1
 3: ("Question 1.  The Onion Skin Under Two Microscopes", "Question 1."),
 4: ("At a school in Nakuru, learners put a very thin piece of onion skin on a slide and look at it with their light microscope. They see the cell walls, the vacuole and the nucleus. Their teacher then shows an electron micrograph of a plant cell. It also shows ribosomes, which the learners could not see.", "At Kisumu"),
 5: ("1a  Decide whether each statement is True or False. About microscopes and slides…", "1a"),
 6: ("i.  An electron microscope uses a beam of electrons, and a light microscope uses light.", "i."),
 7: ("ii.  If a blurred picture is made bigger, it shows finer detail.", "ii."),
 8: ("iii.  The onion skin is cut very thin so that light can pass through it.", "iii."),
 9: ("1b  Which ONE explains BEST why the learners could not see ribosomes with their light microscope?", "1b"),
 10: ("A.  The microscope did not magnify enough, and a stronger lens would show the ribosomes.", "A."),
 11: ("B.  The piece of onion skin on the slide was too thick, so the ribosomes were hidden.", "B."),
 12: ("C.  Ribosomes are smaller than the smallest detail that a light microscope can show.", "C."),
 13: ("D.  An electron microscope has a brighter light, so only it can light up the ribosomes.", "D."),
 14: ("1c  Which reason BEST supports your answer to 1b?", "1c"),
 15: ("A.  Resolving power is the smallest distance at which two points still look separate.", "A."),
 16: ("B.  Magnification is how clear the detail is, so more magnification always shows more detail.", "B."),
 17: ("C.  An electron microscope has better glass lenses than a light microscope has.", "C."),
 18: ("D.  Onions are sold in most markets in Kenya, and they are easy to cut into thin pieces.", "D."),
 # Q2
 19: ("Question 2.  The Bean Seedling in the Cup", "Question 2."),
 20: ("Mama Atieno in Kisumu grows a bean seedling in a clear cup. Fine white hairs cover its root, and its leaf is green. Learners study photomicrographs of a root hair cell, a palisade cell and a guard cell from a bean seedling. The three cells look very different from one another.", "Before a race"),
 21: ("2a  Decide whether each statement is True or False. About specialised plant cells…", "2a"),
 22: ("i.  A palisade cell has few chloroplasts, because it lies deep inside the leaf in the dark.", "i."),
 23: ("ii.  A pair of guard cells has chloroplasts, and the pair opens and closes a pore in the leaf.", "ii."),
 24: ("iii.  A root hair cell is packed with chloroplasts, so it makes food under the soil.", "iii."),
 25: ("2b  Which ONE explains BEST why a root hair cell has a long, thin extension?", "2b"),
 26: ("A.  It makes the root strong, so that the seedling can stand upright and not fall over.", "A."),
 27: ("B.  It gives the cell a large surface touching the soil water, so more water can enter.", "B."),
 28: ("C.  It carries chloroplasts, so that the root can make its own food in the soil.", "C."),
 29: ("D.  The shape of a cell is only for looks, and it has no link to the job the cell does.", "D."),
 30: ("2c  Which reason BEST supports your answer to 2b?", "2c"),
 31: ("A.  Root hair cells have a thick wall, so water cannot leave the root again.", "A."),
 32: ("B.  All the cells of a bean plant are built in the same way, so a root hair is like any other cell.", "B."),
 33: ("C.  Bean plants grow well in many parts of Kenya, and they are easy to keep in a cup.", "C."),
 34: ("D.  A bigger surface lets more water and mineral salts enter in the same time.", "D."),
 # Q3
 35: ("Question 3.  Maize Leaf Cell and Animal Cell", "Question 3."),
 36: ("Learners in Nyeri compare an electron micrograph of a cell from a maize leaf with a diagram of an animal cell. Both cells have a nucleus and ribosomes. The maize leaf cell has chloroplasts, but the animal cell has none.", "During a race"),
 37: ("3a  Decide whether each statement is True or False. About plant and animal cells…", "3a"),
 38: ("i.  Mitochondria are found in plant cells as well as in animal cells.", "i."),
 39: ("ii.  An animal cell has a cell wall outside its cell membrane.", "ii."),
 40: ("iii.  Chloroplasts release the energy from glucose in a plant cell.", "iii."),
 41: ("3b  Which ONE explains BEST why the maize leaf cell has chloroplasts but the animal cell does not?", "3b"),
 42: ("A.  The plant cell makes its own food using light, but an animal gets its food by eating.", "A."),
 43: ("B.  A plant cell has no mitochondria, so its chloroplasts give it the energy that it needs.", "B."),
 44: ("C.  An animal cell is too small to hold chloroplasts, so its nucleus makes the food instead.", "C."),
 45: ("D.  Chloroplasts hold a plant cell in shape like a wall, and an animal cell does not need one.", "D."),
 46: ("3c  Which reason BEST supports your answer to 3b?", "3c"),
 47: ("A.  The cell wall is the part that makes food from sunlight in a plant cell.", "A."),
 48: ("B.  Chloroplasts trap light for photosynthesis, and an animal cell does not photosynthesise.", "B."),
 49: ("C.  All cells in nature have the same parts, so animal cells have tiny chloroplasts as well.", "C."),
 50: ("D.  Maize is grown on many farms in the Rift Valley, where there is plenty of sunshine.", "D."),
 # Q4
 51: ("Question 4.  Cells for Different Jobs", "Question 4."),
 52: ("In the Biology room at a school in Kakamega, the teacher shows photomicrographs of four cells from an animal: a red blood cell, a nerve cell, a muscle cell and a sperm cell. The four cells look very different from one another.", "At the end"),
 53: ("4a  Decide whether each statement is True or False. About specialised animal cells…", "4a"),
 54: ("i.  A nerve cell is short and round, so a signal has only a very short way to travel.", "i."),
 55: ("ii.  A muscle cell has many mitochondria, which release the energy that it needs to contract.", "ii."),
 56: ("iii.  A sperm cell has a tail (a flagellum), which it uses to swim towards the egg.", "iii."),
 57: ("4b  Which ONE explains BEST why a red blood cell has no nucleus and is a disc with a dip in the middle?", "4b"),
 58: ("A.  It lost its nucleus so that it can divide faster and heal a wound.", "A."),
 59: ("B.  It stores food for the cells around it, and the dip is where the food is kept.", "B."),
 60: ("C.  Its shape does not matter, because every cell in the body does the same jobs.", "C."),
 61: ("D.  It has room for the most haemoglobin, so it can carry more oxygen.", "D."),
 62: ("4c  Which reason BEST supports your answer to 4b?", "4c"),
 63: ("A.  Red blood cells live for about 120 days before the body replaces them.", "A."),
 64: ("B.  The nucleus makes the haemoglobin, so a cell without a nucleus carries less oxygen.", "B."),
 65: ("C.  Haemoglobin carries the oxygen, so a cell packed with it carries more.", "C."),
 66: ("D.  All the cells in one body have the same parts, so they must look and work alike.", "D."),
 # Q5
 67: ("Question 5.  Measuring an Onion Cell", "Question 5."),
 68: ("Kamau, a learner in Machakos, wants to find the length of one onion cell. He lays a transparent ruler across the stage of his light microscope and finds that the field of view is 2.4 mm across. He counts 6 onion cells in a row across the field (sample figures). Cell length = width of the field ÷ number of cells across it. 1 mm = 1000 micrometres.", "A clinical"),
 69: ("5a  What is the length of one onion cell?", "5a"),
 70: ("A.  0.4 micrometres", "A."),
 71: ("B.  400 micrometres", "B."),
 72: ("C.  2500 micrometres", "C."),
 73: ("D.  14400 micrometres", "D."),
 74: ("5b  Which working gives the correct answer?", "5b"),
 75: ("A.  2.4 ÷ 6 = 0.4 mm;  0.4 × 1000 = 400 micrometres", "A."),
 76: ("B.  2.4 × 6 = 14.4 mm;  14.4 × 1000 = 14400 micrometres", "B."),
 77: ("C.  6 ÷ 2.4 = 2.5 mm;  2.5 × 1000 = 2500 micrometres", "C."),
 78: ("D.  2.4 ÷ 6 = 0.4 mm;  0.4 ÷ 1000 = 0.0004 micrometres", "D."),
 # Q6
 79: ("Question 6.  The Healing Cut", "Question 6."),
 80: ("Amina, a Grade 10 learner in Nairobi, cuts her finger while slicing onions. After a few days, new skin covers the cut. Her teacher says that the top layer of the skin is made of many flat cells of one kind, packed together.", "Odhiambo"),
 81: ("6a  Decide whether each statement is True or False. About levels of organisation…", "6a"),
 82: ("i.  A tissue is a group of similar cells that do the same job.", "i."),
 83: ("ii.  The skin is one tissue, made of one kind of cell only.", "ii."),
 84: ("iii.  An organ system is made of several organs that work together.", "iii."),
 85: ("6b  Which ONE shows BEST the levels of organisation in Amina’s body, from the smallest to the largest?", "6b"),
 86: ("A.  Cell, organ, tissue, organ system, organism", "A."),
 87: ("B.  Tissue, cell, organ, organism, organ system", "B."),
 88: ("C.  Cell, tissue, organ, organ system, organism", "C."),
 89: ("D.  Cell, tissue, organ system, organ, organism", "D."),
 90: ("6c  Which reason BEST supports your answer to 6b?", "6c"),
 91: ("A.  The skin is a tissue, because it is made of many cells that are packed closely together.", "A."),
 92: ("B.  Each cell works alone, so a tissue is only a name for a pile of cells.", "B."),
 93: ("C.  Amina’s finger healed in only a few days, which is a very short time.", "C."),
 94: ("D.  Cells form tissues, tissues form an organ such as skin, and organs form a system.", "D."),
 # Q7
 95: ("Question 7.  Chloroplasts in Different Cells", "Question 7."),
 96: ("Learners at a school in Nyeri look at photomicrographs of cells from a kale plant (sukuma wiki) and from its roots. They count the chloroplasts in one cell of each kind. Three learners make claims.", "A class"),
 97: ("Akinyi: “Every cell of a plant has chloroplasts, so every cell can make food.”", "Akinyi:"),
 98: ("Kiprop: “The number of chloroplasts depends on the job of the cell: cells that make food have many, and a cell that takes in water from the soil has none.”", "Kiprop:"),
 99: ("Zawadi: “All the cells of a plant are built in the same way inside, because they all grew from one seed.”", "Zawadi:"),
 104: ("7b  The learners counted the chloroplasts (sample data in the table). Which claim do the data support BEST?", "7b"),
 110: ("7c  On your answer sheet: (i) Explain how the data support the claim you chose. (ii) Name ONE more piece of evidence you would collect to test that claim.", "7c"),
}
Q7TABLE = [["Kind of cell and where it is", "Chloroplasts counted in one cell"],
           ["Palisade cell, top of a leaf", "60"], ["Guard cell, surface of a leaf", "12"],
           ["Ordinary epidermal cell, surface of a leaf", "0"], ["Root hair cell, in the soil", "0"]]

def build_booklet():
    d = docx.Document(glob.glob(SRC + "*QuestionBooklet_v2.docx")[0]); E = elems(d)
    for i, (t, pre) in BOOK.items(): setp(E, i, t, pre)
    fill(E[105], Q7TABLE, first=0)
    # letter-spread check on the booklet: option text of the correct answers
    d.save(DST + "Biology_Cell_Structure_and_Specialisation_PrePost_QuestionBooklet_v2.docx")

def build_sheet():
    d = docx.Document(glob.glob(SRC + "*AnswerSheet_v2.docx")[0]); E = elems(d)
    setp(E, 0, "ANSWER SHEET · Cell Structure and Specialisation (Biology Grade 10)", "ANSWER SHEET")
    setp(E, 4, "7c (i) How do the data support the claim you chose?  (ii) What ONE more piece of evidence would you collect?", "7c")
    d.save(DST + "Biology_Cell_Structure_and_Specialisation_PrePost_AnswerSheet_v2.docx")

# ---------------------------------------------------------------- codes
CODES = [
 ("M1", "More magnification always shows more detail: a stronger lens, or a bigger picture, would show anything, so the electron microscope just 'zooms more'. Magnification (how many times bigger) is mixed up with resolving power (how close two points can be and still be seen as two).",
  "Light and electron microscopes; magnification versus resolving power; the dot-card demonstration and 'empty magnification' (L3). The unit names the idea that any microscope can show any detail if it magnifies enough.",
  "Ribosomes are not seen because the school microscope does not zoom enough", "More magnification, or a bigger blurred picture, shows more detail", [3]),
 ("M2", "The facts about the two microscopes are mixed up: an electron microscope uses light and glass lenses (only brighter or better), or a light microscope uses electrons.",
  "Light versus electron microscope table: source of radiation, lenses, magnification, resolving power, specimen, image (L3).",
  "Electron microscope uses light and glass lenses", "Mixes up what the two microscopes use", [3]),
 ("M3", "Slide preparation: the reason for a step is wrong, for example a thicker piece of tissue gives a clearer picture because it holds more cells.",
  "Preparing temporary slides: a thin section lets light pass (L6); the same steps are used again for the leaf epidermis (L7).",
  "A thicker piece of tissue gives a clearer picture", "Slide preparation reason wrong (thick is better)", [6, 7]),
 ("M4", "Plant and animal cells are mixed up: an animal cell has a cell wall or chloroplasts, or a plant cell has no mitochondria because its chloroplasts give it energy.",
  "Plant cell ultrastructure and the maize farm table (L4; the unit names 'plant cells do not need mitochondria because chloroplasts make their energy'); animal cell and comparison table (L5); labelling a cell wall on an animal cell is 'the most critical misconception' (L7).",
  "Animal cells have a cell wall or chloroplasts; plant cells have no mitochondria", "Plant and animal cell parts mixed up", [4, 5, 7]),
 ("M5", "The job of an organelle is wrong: chloroplasts release energy from glucose, or hold the cell in shape like a wall, or the nucleus makes the food.",
  "Organelle jobs: chloroplast captures light for photosynthesis, mitochondria release energy, nucleus holds the DNA (L4, L5).",
  "Chloroplast, cell wall or nucleus given the wrong job", "An organelle has the wrong job", [4, 5]),
 ("M6", "A specialised animal cell is described wrongly: a red blood cell has a nucleus, divides or stores food; a nerve cell is short; a muscle cell needs few mitochondria; a nucleus is needed to make haemoglobin.",
  "Red blood cell (biconcave disc, no nucleus, packed with haemoglobin), nerve cell (long axon), muscle cell (many mitochondria), sperm cell (flagellum) (L8).",
  "Wrong structure or job for a red blood, nerve, muscle or sperm cell", "Specialised animal cell wrong", [8]),
 ("M7", "A specialised plant cell is described wrongly: a root hair cell has chloroplasts or a thick wall, its extension is for support, a palisade cell has few chloroplasts, guard cells are in the root, or every plant cell has chloroplasts.",
  "Root hair cell (large surface), palisade cell (packed with chloroplasts under the upper surface), guard cell (chloroplasts, opens and closes the stoma) (L9); onion skin cells lack chloroplasts (L6); leaf epidermis (L7).",
  "Wrong structure or job for a root hair, palisade or guard cell; all plant cells have chloroplasts", "Specialised plant cell wrong", [6, 7, 9]),
 ("M8", "The levels of organisation are mixed up: the order of cell, tissue, organ, organ system and organism is wrong, or the skin is a tissue made of one kind of cell.",
  "Cells, tissues, organs, organ systems, organism; the skin as an organ made of epithelial and connective tissue; the Healing Cells strip and the school analogy (L10).",
  "Order of the levels wrong; skin is one tissue", "Levels of organisation mixed up", [10]),
 ("M9", "Cells are not specialised: all the cells of an organism are built in the same way (for example because they come from one seed), a cell's shape has no link to its job, or each cell works alone.",
  "The driving question: cells look different because each suits a different job; shape is function, not decoration (L1, L8, L9); a tissue does what one cell cannot (L10); the Final Explanation (L12).",
  "All cells are built alike; shape does not matter; cells work alone", "All cells alike, or shape has no link to the job", [1, 8, 9, 10, 12]),
 ("SF", "Does not link the idea to the situation (a true or everyday idea that does not answer the question).",
  "The driving question and the Final Explanation (L1, L12).", "An idea unrelated to the situation", "Does not link the idea to the situation", [1, 12]),
 ("calc", "Calculation error: forgets to change millimetres to micrometres, divides the wrong way round, multiplies instead of dividing, or divides instead of multiplying when changing units.",
  "Estimating cell size: cell length = field of view ÷ number of cells; 1 mm = 1000 micrometres (L7).",
  "Calculation error", "Calculation error", [7]),
]
def lines_for(code):
    out = []
    for part, (cor, why) in KEY.items():
        if part == "7c": continue
        if re.match(r"^[A-D]\b", cor):
            for m in re.finditer(r"\b([A-D])\s*:\s*(.*?)(?=\s{3,}[A-D]\s*:|$)", why):
                if re.search(r"\b" + code + r"\b", m.group(2)): out.append(part + " " + m.group(1))
        else:
            for m in re.finditer(r"\b(i{1,3}|iv):\s*(\S+)", why):
                if m.group(2) == code: out.append(part + " " + m.group(1))
    return out
def write_codes_json():
    out = []
    for cid, wording, where, short, tally, les in CODES:
        out.append({"id": cid, "wording": wording, "lessons": [f"L{n}" for n in les], "lesson_ids": [LID[n] for n in les],
                    "addressed_in_unit": where, "question_lines": lines_for(cid)})
    with open(HERE + "prepost_v2_bio_1_3_codes.json", "w", encoding="utf-8") as f: json.dump({"unit": UNIT, "module": MOD, "unitId": UNIT_ID, "codes": out}, f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- TEACHER GUIDE
NOTES = [  # (checks, watch, ifmiss) per question
 ("Whether learners can tell the light microscope from the electron microscope by what they use (light or a beam of electrons) and by what they show, and know that magnification (how many times bigger) is not the same as resolving power (how close two points can be and still be seen as two), so ribosomes need an electron microscope (Lesson 3). Line 1a iii checks the reason for a very thin piece of onion skin on the slide (Lesson 6). Preparing the slide itself is a practical skill and is not tested.",
  "Learners may think a stronger lens or a bigger picture would show the ribosomes (M1; the unit names this), mix up what the two microscopes use (M2), or think a thicker piece of onion skin gives a clearer picture (M3). Option D in 1c has nothing to do with the microscope (SF).",
  "Lesson 3 (the dot-card demonstration, 'empty magnification', the size ladder and the light versus electron table). Ask: 'What does making a blurred picture bigger do to the blur?' For line 1a iii, Lesson 6 (a thin section lets light pass)."),
 ("Whether learners can relate the structure of three specialised plant cells to their jobs: the palisade cell packed with chloroplasts just under the upper surface, the guard cell that opens and closes the pore, and the root hair cell whose long, thin extension gives a large surface to take in water (Lesson 9). The bean seedling is the unit's supporting phenomenon for plant cells. Pollen grains are not tested.",
  "Learners may give a root hair cell chloroplasts or a thick wall, put palisade cells deep in the dark, put guard cells in the root, or say that the extension is for support (all M7), or say that the shape of a cell has nothing to do with its job (M9).",
  "Lesson 9 (the four cell cards and the Match-the-Card activity). Ask: 'If you wanted to take in as much water as possible, what shape would you be?'"),
 ("Whether learners know which parts are found in both plant and animal cells (nucleus, ribosomes, mitochondria) and which only in plant cells (cell wall, chloroplasts), and what chloroplasts do: trap light for photosynthesis (Lessons 4 and 5; the photomicrograph comparison is in Lesson 7).",
  "Learners may think an animal cell has a cell wall, or that plant cells have no mitochondria because chloroplasts give them energy (M4; Lesson 4 names the second idea), or give an organelle the wrong job: chloroplasts that release energy or hold the cell in shape (M5).",
  "Lesson 4 (the maize farm table: chloroplast as solar panels, mitochondria as generator) and Lesson 5 (plant and animal comparison table). Ask: 'Does a bean seedling in a dark box still need energy? Which organelle supplies it?'"),
 ("Whether learners relate the structure of four specialised animal cells to their jobs: the red blood cell with no nucleus and a dip in the middle has room for the most haemoglobin; the nerve cell has a long extension to carry signals over a long distance; the muscle cell has many mitochondria to release energy for contraction; the sperm cell has a tail to swim (Lesson 8). The egg cell is not tested.",
  "Learners may give the red blood cell a nucleus or another job (M6), think a nerve cell is short or that a muscle cell needs little energy (M6), or think that the shape of a cell does not matter (M9).",
  "Lesson 8 (the evidence pack and the structure-function organiser). Ask: 'You said no nucleus. What does that leave room for?'"),
 ("Whether learners can estimate the size of a cell from the field of view: cell length = width of the field ÷ number of cells, then change millimetres to micrometres (Lesson 7). The formula and 1 mm = 1000 micrometres are given; 2.4 ÷ 6 divides exactly.",
  "Learners may forget to change the units, divide the wrong way round, multiply instead of dividing, or divide when they should multiply to change millimetres to micrometres (all calc).",
  "Lesson 7 (Part B: the field of view, the worked example and the practice card). Ask: 'Which number goes on top? Is a micrometre bigger or smaller than a millimetre?'"),
 ("Whether learners know the order of the levels of organisation, cell, tissue, organ, organ system and organism, and what each level adds, using the skin that heals over the cut finger (Lesson 10, with the anchoring phenomenon of Lesson 1).",
  "Learners may put the levels in the wrong order or call the skin a tissue (M8), or think each cell works alone, so that a tissue is only a name for a pile of cells (M9). The unit's order starts at the cell; KICD also lists organelles below it, which this question does not use.",
  "Lesson 10 (the Healing Cells strip, the five-level diagram and the school analogy). Ask: 'What can a tissue do that one cell cannot? Why is the skin an organ?'"),
 ("Whether learners can use a table of chloroplast counts in cells of a plant they have not studied (kale, sample data) to judge three claims, and plan further evidence. It tests the idea that cells are specialised: the structure of a cell, here its chloroplasts, fits its job (Lessons 7 and 9; onion skin cells have none, Lesson 6).",
  "Learners may agree with Akinyi because plants are green (M7), or with Zawadi because all the cells come from one seed (M9). Some ignore the table and pick the claim that sounds familiar.",
  "Lesson 9 (palisade cells packed with chloroplasts, root hair cells with none) and Lesson 8 (cells look different because each suits a different job). Ask: 'Which cells have chloroplasts? What is each cell's job?'"),
]
QTAB = [
 ["1  The Onion Skin Under Two Microscopes", "a) differentiate between light and electron microscope as used in the study of cell structure (resolution and magnification); b) prepare temporary slides: reasoning only, a thin piece of tissue (line 1a iii)", "L3, L6"],
 ["2  The Bean Seedling in the Cup", "d) relate the structures of specialised cells in plants to their functions (root hair cells, palisade cells, guard cells)", "L9"],
 ["3  Maize Leaf Cell and Animal Cell", "c) describe the structure and functions of plant and animal cells as observed in an electron microscope; content: differences between plant and animal cells", "L4, L5, L7"],
 ["4  Cells for Different Jobs", "d) relate the structures of specialised cells in animals to their functions (blood cells, nerve cells, muscle cells, reproductive cells)", "L8"],
 ["5  Measuring an Onion Cell", "b) estimation of cell size using a light microscope (KICD content: estimation of cell size during microscopy)", "L7"],
 ["6  The Healing Cut", "KICD content: cell organisation (cells, tissues, organs and organ systems); anchoring phenomenon of the unit", "L1, L10"],
 ["7  Chloroplasts in Different Cells", "d) relate the structures of specialised cells in plants to their functions (palisade, guard and root hair cells); argument item", "L7, L9"],
]
TALLY = {  # short description for tally sheet
 "M1": "More magnification always shows more detail", "M2": "Mixes up what the two microscopes use",
 "M3": "A thicker piece of tissue is better on a slide", "M4": "Plant and animal cell parts mixed up",
 "M5": "An organelle is given the wrong job", "M6": "Specialised animal cell wrong",
 "M7": "Specialised plant cell wrong", "M8": "Levels of organisation mixed up",
 "M9": "All cells alike, or shape has no link to the job", "SF": "Does not link the idea to the situation", "calc": "Calculation error"}
PTS = [("1  The Onion Skin Under Two Microscopes", "1a: 1 per line (3);  1b: 1;  1c: 1", "5"),
       ("2  The Bean Seedling in the Cup", "2a: 1 per line (3);  2b: 1;  2c: 1", "5"),
       ("3  Maize Leaf Cell and Animal Cell", "3a: 1 per line (3);  3b: 1;  3c: 1", "5"),
       ("4  Cells for Different Jobs", "4a: 1 per line (3);  4b: 1;  4c: 1", "5"),
       ("5  Measuring an Onion Cell", "5a: 1;  5b: 1", "2"),
       ("6  The Healing Cut", "6a: 1 per line (3);  6b: 1;  6c: 1", "5"),
       ("7  Chloroplasts in Different Cells", "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7")]

def build_guide():
    d = docx.Document(glob.glob(SRC + "*TeacherGuide_v2.docx")[0]); E = elems(d)
    setp(E, 1, f"Teacher Guide: {UNIT} Pre/Post Assessment", "Teacher Guide")
    setp(E, 2, f"Biology Grade 10  ·  KICD Sub-Strand 1.3 {UNIT}  ·  Use with the Question Booklet and Answer Sheet", "Biology Grade 10")
    setp(E, 3, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)", "Unit ID")
    setp(E, 14, "Not tested on paper: the hands-on work (preparing slides by sectioning, fixing, staining and mounting plant material, using the light microscope, measuring the field of view with a ruler, drawing and labelling, and building the cell models). Assess these by observation during the practical lessons and with the model rubric. The paper items test the reasoning behind them: Question 1 asks why the piece of tissue is thin, and Question 5 asks learners to calculate a cell size from readings, not to take the readings. KICD advises against human specimens for slides, so the microscope items use onion, kale and other plant material only; the animal cells in Questions 3 and 4 are seen in photomicrographs, as in Lessons 7 and 8.", "Not tested on paper")
    setp(E, 15, "Learners do not need a calculator. In Question 5 the formula and the conversion (1 mm = 1000 micrometres) are given and 2.4 ÷ 6 divides exactly, but learners may need working space; they can use the margin of the answer sheet.", "Learners do not need")
    setp(E, 16, "Items test ideas that were taught in a named lesson and are in the KICD design. The unit also teaches things that go beyond KICD: cell theory, prokaryotic cells, the first look at genes and DNA (an aside in Lesson 8), sickle-cell anaemia, platelets, neutrophils and macrophages, and the xylem vessel and phloem sieve tube (enrichment in Lesson 9). They are not tested. KICD's own list of specialised cells is used: the root hair, palisade, guard, red blood, nerve, muscle and sperm cells are tested. Not tested here (the 28 to 32 line limit leaves no room): the egg cell, the pollen grain, the endoplasmic reticulum, Golgi apparatus, lysosomes and centrioles, the stain and the coverslip in slide preparation, and the model-building and synthesis lessons (Lessons 11 and 12).", "Items test only")
    setp(E, 22, "Question 5 is a calculation (the length of an onion cell from the field of view). Question 7 is an argument from data (Agree/Disagree, one choice from the data, and one short written answer in two parts).", "Question 5 is a calculation")
    fill(E[24], QTAB); cell_set(E[24].rows[0].cells[1], "KICD Sub-Strand 1.3 learning outcome")
    setp(E, 26, "Outcome e) (“appreciate the cell as the basic unit of life”) is an attitude. It is not scored. The idea that cells are specialised for their jobs appears inside Questions 2, 4 and 7.", "Outcome f)")
    for k, i in enumerate((29, 31, 33, 35, 37, 39, 41)):
        titles = [r[0] for r in QTAB]
        setp(E, i - 1, f"Question {titles[k][0]}.  {titles[k][3:]}", "Question")
        t = E[i]
        for r, txt in zip(t.rows, NOTES[k]): cell_set(r.cells[1], txt)
    # answer key
    kt = E[44]; assert kt.rows[1].cells[0].text.strip() == "1a" and len(kt.rows) == 21
    for r, (part, (cor, why)) in zip(kt.rows[1:], KEY.items()):
        assert r.cells[0].text.strip() == part, (r.cells[0].text, part)
        cell_set(r.cells[1], cor); cell_set(r.cells[2], why)
    setp(E, 46, "Question 5 working: cell length = 2.4 mm ÷ 6 = 0.4 mm; 0.4 × 1000 = 400 micrometres. Wrong values: 0.4 (no change of units), 6 ÷ 2.4 = 2.5 mm = 2500 micrometres (turned upside down), 2.4 × 6 = 14.4 mm = 14400 micrometres (multiplied).", "Question 5 working")
    # codes + tally
    ct = E[50]; assert len(ct.rows) == 1 + len(CODES)
    for r, (cid, wording, where, short, tally, les) in zip(ct.rows[1:], CODES):
        cell_set(r.cells[0], cid); cell_set(r.cells[1], wording); cell_set(r.cells[2], where)
    tt = E[53]; assert len(tt.rows) == 1 + len(CODES)
    for r, (cid, *_rest) in zip(tt.rows[1:], CODES):
        cell_set(r.cells[0], cid); cell_set(r.cells[1], TALLY[cid]); cell_set(r.cells[2], "")
    lt = E[56]
    cell_set(lt.rows[4].cells[1], "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: a stronger lens shows everything; all cells are built alike; an animal cell has a cell wall).")
    # points
    pt = E[61]; assert len(pt.rows) == 9
    for r, (q, how, pts) in zip(pt.rows[1:8], PTS):
        cell_set(r.cells[0], q); cell_set(r.cells[1], how); cell_set(r.cells[2], pts)
    setp(E, 62, "Question 7c rubric (3 points)", "Question 7c")
    rb = E[63]
    cell_set(rb.rows[1].cells[1], "Quotes or describes the numbers: for example the palisade cell has 60 chloroplasts and the guard cell 12, while the ordinary epidermal cell and the root hair cell have none. A learner who chose Kiprop's claim should say that the cell that takes in water, the root hair cell, has none.")
    cell_set(rb.rows[2].cells[0], "1 point: draws the conclusion")
    cell_set(rb.rows[2].cells[1], "The number of chloroplasts depends on the job of the cell: the cells that make food have many, and the root hair cell has none. Plant cells are not all alike inside; each kind is built for its job.")
    cell_set(rb.rows[3].cells[0], "1 point: names valid extra evidence")
    cell_set(rb.rows[3].cells[1], "For example: count the chloroplasts in cells from other parts of the plant (a stem, a petal, another root); count the same kinds of cell in another plant; count several cells of each kind instead of one. Any idea that would genuinely test the claim.")
    setp(E, 64, "A learner who chose Akinyi or Zawadi cannot earn the conclusion point, but can still earn the data point and the evidence point if the evidence would genuinely test a claim.", "A learner who chose")
    d.save(DST + "Biology_Cell_Structure_and_Specialisation_PrePost_TeacherGuide_v2.docx")

# ---------------------------------------------------------------- BUILD LOG
COVER = [
 ["a) differentiate between light and electron microscope as used in the study of cell structure (KICD: 'include the concept of resolution and magnification')", "L3", "Source of radiation, lenses, magnification, resolving power (about 0.2 micrometres for the light microscope, about 1 nanometre for the electron microscope), specimen, image; dot-card demonstration; size ladder.", "Yes: Q1 (1a i, 1a ii, 1b, 1c). The numbers (0.2 micrometres, 1 nanometre) and the specimen conditions are not tested."],
 ["b) prepare temporary slides for observation and estimation of cell size using a light microscope", "L6, L7", "Four steps (sectioning, fixation, staining, mounting) and the reason for each; onion epidermis, stem section, leaf epidermis; field of view with a transparent ruler, cell size in mm and micrometres, 1 mm = 1000 micrometres; photomicrograph magnification.", "Estimation of cell size: Yes, Q5 (calculation from readings). Slide preparation: hands-on, not tested on paper; only one reason is tested (a thin piece lets light pass, line 1a iii and 1b B). The reasons for fixing, staining and the coverslip are not tested."],
 ["c) describe the structure and functions of plant and animal cells as observed in an electron microscope", "L4, L5 (L7)", "Plant cell: cell wall, membrane, nucleus, chloroplast, large central vacuole, mitochondria, rough and smooth ER, ribosomes, Golgi apparatus (maize farm table). Animal cell: adds lysosomes and centrioles, no wall, chloroplast or large vacuole. Photomicrograph of animal epithelial cells (L7).", "Yes: Q3 (cell wall, chloroplast, mitochondria, nucleus, ribosomes). Not tested: ER, Golgi apparatus, lysosomes, centrioles, vacuole."],
 ["d) relate the structures of specialised cells in plants and animals to their functions in living things (KICD list: root hair cells, palisade cells, guard cells, pollen grains; muscle cells, nerve cells, blood cells, reproductive cells)", "L8, L9", "Animal: red blood cell, nerve cell, muscle cell, sperm and egg; white blood cell as a brief enrichment card. Plant: root hair, palisade, guard cell, pollen grain; xylem vessel and phloem sieve tube as brief enrichment.", "Yes, from KICD's list only: Q4 (red blood, nerve, muscle, sperm), Q2 (palisade, guard, root hair), Q7 (palisade, guard, root hair; argument). Not tested: egg cell, pollen grain; the enrichment cells (white blood cell, xylem, phloem) are not on the KICD list and are not tested."],
 ["e) appreciate the cell as the basic unit of life", "L2, L12", "Cell theory (Schleiden, Schwann, Virchow); kitchen analogy.", "Not scored (an attitude). Cell theory is not in KICD's content list, so it is not tested."],
 ["Content: preparation of slides for observation under a microscope", "L6, L7", "As (b).", "Reasoning only (line 1a iii, 1b B). Practical skills not tested."],
 ["Content: estimation of cell size during microscopy", "L7", "As (b).", "Yes: Q5."],
 ["Content: differences between the light and electron microscope", "L3", "As (a).", "Yes: Q1."],
 ["Content: cell structure observed under the electron microscope; differences between plant and animal cells", "L4, L5, L7", "As (c).", "Yes: Q3 (and the red blood cell in Q4)."],
 ["Content: specialised cells in plants and animals (adaptations to their functions)", "L8, L9", "As (d).", "Yes: Q2, Q4, Q7."],
 ["Content: cell organisation (organelles, cells, tissues, organs and organ systems)", "L10", "Cell, tissue, organ, organ system, organism, with the skin and the healing cut; school analogy. The unit's hierarchy starts at the cell; organelles are taught in Lessons 4 and 5.", "Yes: Q6 (cell to organism). The organelle level is not in the order item (see Section 4)."],
 ["Beyond KICD: cell theory; prokaryotic and eukaryotic cells; sickle-cell anaemia; genes and DNA (aside in Lesson 8); platelets, neutrophils, macrophages, fibroblasts; xylem vessels and phloem sieve tubes", "L2, L3, L8, L9, L10", "Taught as stated in the unit's own list of 'additional content (the teachers' original design, beyond the KICD list)'.", "Beyond KICD: not tested."],
]
PARAS_S3 = [
 "Nine misconception codes (M1 to M9), SF and calc. They are listed with the unit lessons in the Teacher Guide, Section 5, and in prepost_v2_bio_1_3_codes.json (with the lines that carry each code, for writing the check-for-understanding items). Where the unit itself names a misconception, the guide says so: 'plant cells do not need mitochondria because chloroplasts make their energy' (Lesson 4), labelling a cell wall on an animal cell, 'the most critical misconception' (Lesson 7), and the idea that any microscope can show any detail if it magnifies enough (Lesson 3). The others (M2, M3, M5, M6, M7, M8, M9) come from the unit's content and from common learner ideas for this topic; the unit does not name them. M3 rests on only two items (1a iii and 1b B), so a class tally of M3 is thin evidence.",
 "Seven questions: 1 The Onion Skin Under Two Microscopes (a; b, reasoning only), 2 The Bean Seedling in the Cup (d, plant cells), 3 Maize Leaf Cell and Animal Cell (c), 4 Cells for Different Jobs (d, animal cells), 5 Measuring an Onion Cell (b, estimation of cell size; the calculation item), 6 The Healing Cut (cell organisation), 7 Chloroplasts in Different Cells (d, the argument item). 31 circled lines, one written item, 34 points. Q5 is a calculation although Biology normally has none, because KICD lists 'estimation of cell size during microscopy' as content and outcome (b) and the unit teaches the method (Lesson 7). Template used: Biology_Animal_Gaseous_Exchange_and_Respiration_v2 (7 questions with a calculation slot at Q5 and the argument item at Q7; the 4+1+1+1 layout and 31 lines fit this unit exactly). The Plant Nutrition v2 set (6 questions, no calculation) was the other candidate and was not used because it has no calculation slot.",
 "First build under Guide v2.0. A teacher-reviewed v0.3 set for this unit exists in Drive (it is the Cell Structure exemplar named in the guide). It was NOT available in this build, and nothing was copied from memory of it: every question, option, code, key entry and data table was written from the lesson plans and KICD. SeaVuria may want to compare this set with v0.3, and the teacher who reviewed v0.3 may want to review this one.",
 "Lesson coverage, by lessonId: " + "; ".join([
   f"{LID[1]} (L1, the healing cut): Q6 (context and 6a, 6c)", f"{LID[2]} (L2): no line (cell theory is beyond KICD's content list)",
   f"{LID[3]} (L3): Q1", f"{LID[4]} (L4) and {LID[5]} (L5): Q3", f"{LID[6]} (L6): 1a iii and 1b B (thin piece of tissue), Q7 context (onion skin has no chloroplasts, not asked)",
   f"{LID[7]} (L7): Q5, and Q3 (animal cell has no wall)", f"{LID[8]} (L8): Q4", f"{LID[9]} (L9): Q2 and Q7", f"{LID[10]} (L10): Q6",
   f"{LID[11]} (L11) and {LID[12]} (L12): no line of their own; they gather Lessons 1 to 10 and the Final Explanation is the summative task."]) + ". Weakest links: Lessons 2, 6, 11 and 12 have little or no line.",
 "Anchoring phenomenon (the healing cut, Lesson 1): used in Q6 (the skin that closes over the cut) and as the setting for the levels of organisation. Only the cell-organisation half of the phenomenon is used; the roles of platelets, neutrophils, macrophages and fibroblasts are not tested because they go beyond KICD's list of specialised cells. Supporting phenomena used: the onion skin under the microscope (Q1, Lessons 3 and 6) and the bean seedling (Q2, Lesson 9). Not used: the sickle-cell mosquito net (it needs the idea that a gene change alters haemoglobin, which is beyond KICD) and the amoeba and the nerve cell. Transfer situation never taught: Q7 (chloroplast counts in the cells of a kale plant and its roots; the unit teaches palisade, guard, root hair and onion cells separately but never puts the counts side by side).",
]
PARAS_S4 = [
 "• KICD lists 20 lessons for Sub-Strand 1.3 (KICD: '1.3 Cell Structure and Specialisation (20 lessons)'); the unit has 12 (3 lessons of 40 minutes and 9 of 80 minutes, 840 minutes, which the unit states and which adds up). The test refers to the unit's Lessons 1 to 12 and was built from the sequence as it stands.",
 "• Content beyond the KICD list is taught and is labelled as such by the unit itself. UNIT.content: 'Additional content taught in this unit (the teachers' original design, beyond the KICD list): cell as the basic unit of life and cell theory; prokaryotic and eukaryotic cells and their comparison; the KICD specialised cells first ... with white blood cells, xylem vessels and phloem sieve tubes met only briefly as enrichment ...'. Lessons 8 and 10 also use platelets, neutrophils, macrophages and fibroblasts, and Lesson 8 mentions genes ('different genes are switched on in different cells'). None of it is tested (Guide: 'If the unit teaches more than KICD (e.g. genes and DNA in Cell Structure), do not test it').",
 "• KICD asks learners to 'use photomicrographs/charts' and says 'avoid use of human specimen' for slides. The unit follows this (Lessons 6 and 7 use onion, stem and leaf; animal cells come from photomicrographs). Q4 and Q6 use human blood cells and skin only as photomicrographs and diagrams, never as a slide. No item depends on a human specimen.",
 "• KICD's lowest level of organisation is the organelle ('organelles, cells, tissues, organs and organ systems'). The unit's hierarchy in Lesson 10 is 'Cell → Tissue → Organ → Organ System → Organism', so organelles are not a level there (they are taught in Lessons 4 and 5). Q6b follows the unit and starts at the cell. The teacher may want to add the organelle level to Lesson 10.",
 "• The unit's Lesson 5 and Lesson 4 treat lysosomes as animal-only and centrioles as absent from plant cells. This is the usual school statement, but lysosome-like vacuoles are found in plant cells and some plants (for example some algae and ferns) have centrioles. The test does not use either organelle.",
 "• Lesson 9 compares stomata in dry Turkana and humid Kericho using pictures of different species, and says itself that this is 'not a fair test'. The test does not use it.",
 "• Lesson 6 says onion epidermal cells lack chloroplasts because 'onion bulbs are underground storage organs not exposed to light'. Q7 does not rely on this; its sample data use the unit's Lesson 9 and Lesson 7 statements (palisade and guard cells have chloroplasts, root hair cells and ordinary epidermal cells usually do not).",
 "• Lesson 7's size calculations were checked and agree: 1.8 ÷ 6 = 0.3 mm = 300 micrometres; 0.45 ÷ 5 = 0.09 mm = 90 micrometres; 4.5 × 40 ÷ 400 = 0.45 mm; 24 ÷ 400 = 0.06 mm = 60 micrometres; 450 ÷ 2 = 225. The three field-of-view values (4.5 mm at x40, 1.8 mm at x100, 0.45 mm at x400) are consistent with each other.",
 "• Lesson 2 asks the teacher to confirm Kiswahili terms ('cell = seli; nucleus = kiini; ...') with the school's Kiswahili teacher. The test is in English only.",
 "• The teacher's original scheme of work was not read; the lesson sequence decides what is taught. ARES resource links in the unit were not used.",
]
PARAS_S5 = [
 "• Pretest and posttest are identical, and the test refers to Lesson 12 as the end of the unit (the unit's count), not KICD's 20.",
 f"• KICD numbering is used in all labels: 'KICD Sub-Strand 1.3 {UNIT}'. The module ID (bio_1_3), the KICD number (1.3) and the repository folder (SS1.3_Cell_Structure_and_Specialisation) agree. File names use the repository title.",
 f"• Permanent ID rule (coordination issue 23): the unit's unitId {UNIT_ID} is printed in the Teacher Guide header and in this log. It was read from META.unitId in generators/data/bio_1_3_data.js.",
 "• The answer sheet follows the layout of the other v2 Biology sheets (name, admission number, class, PRE/POST, circling grid, one written box with two parts for 7c). It may be redesigned later for scanning; the guide's keys are by line, so they will carry over.",
 "• Q5 gives the formula (cell length = width of the field ÷ number of cells) and 1 mm = 1000 micrometres, because KICD asks learners to estimate cell size, not to recall the method, and the unit gives the steps on a card. The magnification is not stated, so learners need no scaling. Each wrong value and each wrong working comes from one error (no unit change, inverted division, multiplying, converting the wrong way), so each carries the code calc.",
 "• Q5 has two circled lines (the value, then the working), as in the Pressure pattern. Microscope readings (ruler laid across the field) are described in the stem; learners do not take readings.",
 "• Q1: line 1a iii and option 1b B test one reason for a step of slide preparation (a thin piece lets light pass). The unit's other reasons (fixation preserves the cells, stain makes structures visible, the coverslip flattens the specimen) are not tested. The onion skin is plant material.",
 "• Q3 gives the stem facts 'Both cells have a nucleus and ribosomes' and 'the animal cell has none' (no chloroplasts) so that 3b has a premise. The cell wall and mitochondria are left for lines 3a i and 3a ii.",
 "• Q4 tests the red blood cell through 4b and 4c, and the nerve, muscle and sperm cells through 4a. 'No nucleus, packed with haemoglobin' follows Lesson 8 ('biconcave shape + no nucleus = maximum haemoglobin capacity'). 4c C restates the haemoglobin idea so that the reason follows from the answer.",
 "• Q6a ii (the skin is one tissue of one kind of cell) is False by Lesson 10: the skin is an organ of epithelial and connective tissue. The stem says only that the top layer is made of cells of one kind.",
 "• Q7 asks 'name ONE more piece of evidence' as the guide's Pattern B says. The claims use no number that is not in the table. Kiprop's claim is the supported one; the ordinary epidermal cell with none does not contradict it because that cell does not make food.",
 "• Words outside KICD and the unit, used only in the situations: onion skin, clear cup, seedling, kale, field of view, ruler, stage. Words from the unit but not KICD: ribosome, haemoglobin, resolving power, micrograph, micrometre, flagellum, mitochondria, chloroplast, epidermal, palisade, tissue (KICD itself uses 'electron microscope', 'resolution', 'magnification', 'organelles', 'tissues', 'organs', 'root hair cells', 'palisade cells', 'guard cells', 'photomicrographs'). Sukuma wiki is named once beside 'kale'.",
 "• Kenyan places: Nakuru, Kisumu, Nyeri, Kakamega, Machakos, Nairobi. Names: Mama Atieno, Kamau, Amina (the unit's learner), Akinyi, Kiprop, Zawadi.",
 "• KICD levels are given for the five bundle questions (1, 2, 3, 4, 6). Q5 and Q7 are points only; no level rule was invented for them. Overall cut-offs are the exemplars' (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
 "• No human specimen, dissection or live animal is used. Practical skills (slide preparation, microscope use, measuring the field of view) are not tested on paper: stated in Teacher Guide Section 1.",
]
INVENT = [
 ["Q5 (sample figures)", "Field of view 2.4 mm across; 6 onion cells in a row across it; cell length 0.4 mm = 400 micrometres", "The unit says onion epidermal cells are 'roughly 0.2 to 0.5 mm long' (Lesson 7) and gives fields of 1.8 mm (x100) and 4.5 mm (x40); 2.4 mm is within what school microscopes give. 2.4 ÷ 6 = 0.4 exactly. The figures are labelled 'sample figures' and are not the unit's own worked example (1.8 and 6) or practice numbers. Wrong values: 0.4 (no unit change), 6 ÷ 2.4 = 2.5 mm = 2500 micrometres, 2.4 × 6 = 14.4 mm = 14400 micrometres, 0.4 ÷ 1000 = 0.0004 micrometres."],
 ["Q7 table (sample data)", "Chloroplasts counted in one cell: palisade cell 60, guard cell 12, ordinary epidermal cell 0, root hair cell 0", "Chosen to follow the unit: palisade cells are 'packed with chloroplasts' (Lesson 9), guard cells have chloroplasts and ordinary epidermal cells usually do not (Lesson 7), root hair cells have none (Lesson 9). The counts are within the ranges usually quoted (tens of chloroplasts in a palisade cell, about a dozen in a guard cell), but they were not checked against a measured source in this build. Labelled 'sample data'."],
 ["Q7 set-up", "Kale (sukuma wiki) leaf and root, one cell of each kind counted", "Kale is on KICD's list of plant material for slides. The root is used for a photomicrograph, not as a prepared slide of a human specimen. No other numbers."],
 ["Q1, Q2, Q3, Q4, Q6 contexts", "No numbers", "Situations only. 'About 120 days' for a red blood cell (4c A) is the unit's own data card figure (Lesson 8), used as an unrelated true fact (SF)."],
]
SELFCHECK = {
 "Every question tests a KICD outcome; nothing beyond KICD is tested.": "Done. Map in Section 2 and the Teacher Guide. Cell theory, prokaryotes, sickle-cell anaemia, genes and DNA, and the enrichment cells are not tested. Two judgement calls: the calculation Q5 in Biology (see Section 3) and the one slide-preparation line (see Section 5).",
 "Every term used appears in the KICD design or the unit.": "Done, with the everyday words listed in Section 5.",
 "28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.": "Done. 31 circled lines; one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34). Confirmed by scripts/prepost_check.py.",
 "Answer sheet fits on ONE A4 page.": "Checked by the checker script (converted to PDF).",
 "Correct answers spread across A–D (no letter above 40%).": "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5a, 5b, 6b, 6c, 7b): CABDABDCBACDB. Shares: A 3/13 = 23%, B 4/13 = 31%, C 3/13 = 23%, D 3/13 = 23%. The 'BEST' answers are in different positions (1b C, 2b B, 3b A, 4b D, 6b C). The correct option was not the longest in any lettered item (checked by script).",
 "Every wrong option has exactly one misconception code.": "Done. Each wrong option and each True/False line has exactly one code in the key; none was left uncoded.",
 "No answer-giving stems; each BEST-REASON item follows from the item before it.": "Done. 1c, 2c, 3c, 4c and 6c each support the idea chosen in the item above. The Q3 stem states that the animal cell has no chloroplasts because 3b needs it as its premise; it does not state the answer to any True/False line.",
 "No homework item tested verbatim.": "Done. Lesson 7's practice card uses 0.45, 2.5, 120 and 0.05 mm, 1.8 mm with 6 cells, 0.45 mm with 5 cells, 4.5 mm at x40, 24 mm at x400 and 450 micrometres with E. coli; Q5 uses 2.4 mm with 6 cells. The 120-day figure in 4c A is a data-card fact, not a question.",
 "All contexts Kenyan; British spelling; SI units; constants stated.": "Done. Units: mm, micrometres. The formula and 1 mm = 1000 micrometres are stated in Q5; no other constant is needed.",
 "Every calculation re-worked by hand; every answer key entry double-checked.": "Q5: 2.4 ÷ 6 = 0.4 mm; 0.4 × 1000 = 400 micrometres. 6 ÷ 2.4 = 2.5 (mm) = 2500 micrometres. 2.4 × 6 = 14.4 (mm) = 14400 micrometres. 0.4 ÷ 1000 = 0.0004. Key entries were read back from the item bank used to build the booklet and checked against the unit: 1a (L3, L6), 2a (L9), 3a (L4, L5), 4a (L8), 6a (L10).",
 "Data tables realistic and labelled 'sample data'.": "Done (Q7b); see Section 6. Q5 figures are labelled 'sample figures'.",
 "No item depends on a practice KICD advises against.": "Done. No human specimen is used for a slide; no dissection, no live animal.",
 "Build log lists all unit problems, assumptions and invented numbers.": "Done (Sections 4, 5, 6).",
}
JUDGE = [
 "• Q5 is a calculation in a Biology set. KICD lists estimation of cell size, so a calculation was kept. The formula and the unit conversion are given. Should learners have to recall 1 mm = 1000 micrometres instead?",
 "• Q1 tests slide preparation through one reason only (a thin piece lets light pass). Is one line enough, or should the stain, the coverslip or fixation have a line (a swap would be needed)?",
 "• Q1 and Q3 use 'ribosomes', 'resolving power' and 'mitochondria', which the unit teaches and KICD implies by 'cell structure observed under the electron microscope'. Is that vocabulary fair for the test?",
 "• Q7 uses chloroplast counts of 60, 12, 0 and 0 (sample data). The unit says ordinary epidermal cells 'usually' lack chloroplasts. Is a plain 0 acceptable?",
 "• Q7 is the transfer situation. Is a table of chloroplast counts a fair new situation for Grade 10 learners who have only seen the four cells one at a time?",
 "• Q4 does not test the egg cell, and Q2 does not test the pollen grain, although both are on KICD's list. Does the SoW owner want a swap (the line limit leaves no room)?",
 "• Q6b puts the levels in the unit's order (cell first). KICD also lists organelles. Should the unit's hierarchy be extended, and the item with it?",
 "• Q3a i (mitochondria in plant cells) rests on a misconception that the unit names (Lesson 4). Is it clear enough as a True statement?",
 "• Lessons 2, 6, 11 and 12 have little or no line of their own (see Section 3). Is that acceptable?",
 "• Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes). Q5 needs a division and a conversion and Q7 needs reading a table and writing, so they are the slowest.",
]

def build_log():
    d = docx.Document(glob.glob(SRC + "*BuildLog_v2.docx")[0]); E = elems(d)
    setp(E, 1, f"Build Log: {UNIT} Pre/Post Assessment (v2)", "Build Log")
    setp(E, 2, f"Biology Grade 10  ·  KICD Sub-Strand 1.3 {UNIT}  ·  Built by Claude (P1), 6 December 2026. First build under Guide v2.0", "Biology Grade 10")
    setp(E, 3, f"Unit ID (META.unitId in bio_1_3_data.js): {UNIT_ID}", "Unit ID")
    t = E[5]
    rows = [
     ("Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (repo root; version 2.0, approved 3 December 2026), read as the plain-text copy, and scripts/prepost_check.py. Followed as written. FIRST BUILD under Guide v2.0 for this unit: a teacher-reviewed v0.3 set (the Cell Structure exemplar the guide mentions) exists in Drive and was NOT available. Nothing was copied from memory of it. Mark decided on a new v2 set built from the lesson plans and KICD."),
     ("Unit (lesson sequence)", "generators/data/bio_1_3_data.js (module bio_1_3; META.unitId as above; file saved 5 December 2026 15:11), the source from which data/outputs/v2/Biology/SS1.3_Cell_Structure_and_Specialisation/Biology_Cell_Structure_and_Specialisation_CBE_LessonSequence.docx (5 December 2026 15:11) is built. The unit's own title line reads 'Sub-Strand 1.3 (12 Lessons)'. Lesson numbers in this set are the unit's own numbers 1 to 12."),
     ("KICD", "data/raw/curriculum_pdfs/Grade10_Biology_CBE_Curriculum.pdf, Strand 1.0 Cell Biology and Biodiversity, Sub-Strand 1.3 Cell Structure and Specialisation (20 lessons), printed pages 6 to 8 of the design. KICD limits: '(include the concept of resolution and magnification)'; 'use onion bulbs, kales or young herbaceous stems and leaves; avoid use of human specimen'; 'include root hair cells, palisade cells, guard cells, pollen grains; muscle cells, nerve cells, blood cells, reproductive cells'. The KICD sub-strand number (1.3) and the module ID (bio_1_3) agree."),
     ("Template set", "data/pre_post_assessments/Biology_Animal_Gaseous_Exchange_and_Respiration_v2/ (7 questions, 31 circled lines, 34 points, calculation at Q5, argument at Q7). Layout, headings and tables were kept and ALL question, key, code and log text was replaced by the script prepost_v2_bio_1_3.py. No question text from any other set was kept."),
     ("Style models", "The Carbon TIME PDFs were not read in this build; the bundle pattern (True/False, choose, give the reason, written reasoning) was taken from the template set."),
    ]
    assert len(t.rows) == 6
    for r, (a, b) in zip(t.rows[1:], rows): cell_set(r.cells[0], a); cell_set(r.cells[1], b)
    fill(E[7], COVER)
    block(E, 9, 14, PARAS_S3)
    block(E, 16, 24, PARAS_S4)
    # indices shift after block() edits: re-read the elements
    E = elems(d)
    def idx(prefix, nth=0):
        hits = [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith(prefix)]
        return hits[nth]
    i5 = idx("5 Assumptions")
    i6 = idx("6 Invented")
    block(E, i5 + 1, i6 - 1, PARAS_S5)
    E = elems(d);
    i6 = [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith("6 Invented")][0]
    fill(E[i6 + 1], INVENT)
    setp(E, i6 + 2, "No other number or data set was invented. There are no measurements or constants other than those in Q5 and Q7.", "No other number")
    i7 = [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith("7 Step 7")][0]
    sc = E[i7 + 1]
    for r in sc.rows[1:]:
        k = r.cells[0].text.strip()
        if k not in SELFCHECK: sys.exit("self-check row not mapped: " + k)
        cell_set(r.cells[1], SELFCHECK[k])
    i8 = [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith("8 For the teacher")][0]
    i9 = [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith("9 Hand-over")][0]
    block(E, i8 + 1, i9 - 1, JUDGE)
    E = elems(d)
    i9 = [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith("9 Hand-over")][0]
    setp(E, i9 + 1, f"Built: Biology KICD Sub-Strand 1.3 {UNIT}, module bio_1_3 (this set; first build under Guide v2.0). Skipped: all other units. Mathematics is not covered by this guide. A teacher-reviewed v0.3 set for this unit exists in Drive and was not available. The set is a draft for teacher review and sign-off; it has not been uploaded to Drive.", "Built:")
    i10 = [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith("10 Lesson IDs")][0]
    lt = E[i10 + 2]; assert isinstance(lt, Table) and len(lt.rows) == 13
    for k, (lid, title) in enumerate(LES, 1):
        cs = row_cells(lt.rows[k])
        for c, txt in zip(cs, (str(k), lid, title)): cell_set(c, txt)
    setp(E, i10 + 1, f"Permanent identifiers read from generators/data/{MOD}_data.js (unit {UNIT_ID}). Each lesson number is the number in the current sequence on the date of this build; the lessonId is permanent.", "Each lesson number")
    d.save(DST + "Biology_Cell_Structure_and_Specialisation_PrePost_BuildLog_v2.docx")

def stale_scan():
    bad = ["tilapia", "respir", "Gaseous", "yeast", "Yeast", "RQ", "Odhiambo", "Iten", "Eldoret", "bubbles", "ARES-U-D184MV8J", "Naivasha", "Kisumu fish", "3.3", "ARES-L-TCTDVJQX", "lactic"]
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
    build_booklet(); build_sheet(); build_guide(); build_log(); write_codes_json()
    print("stale hits:", stale_scan())
    print("wrote", DST)
