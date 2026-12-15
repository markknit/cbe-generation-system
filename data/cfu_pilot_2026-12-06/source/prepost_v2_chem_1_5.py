#!/usr/bin/env python3
"""Build Chemistry_Periodicity_v2 (chem_1_5, 34 lessons) from the finished Chemistry_The_Atom_v2 set by swapping ALL text in place.
Template: Chemistry_The_Atom_v2 (7 questions: five bundles, one two-line item, one argument; 31 lines, 34 points; M1-M9 + SF).
The Atom's 'calc' code and row are dropped (KICD 1.5 has no calculation); its two-line calculation slot (Q5) becomes an answer-and-reason item on the noble gases.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_5.py   (from anywhere; needs python-docx from venv)
Also writes prepost_v2_chem_1_5_codes.json next to this script. The template set is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC = R + "Chemistry_The_Atom_v2/"
# PREPOST_OUT=<dir>: write the set to <dir>/Chemistry_Periodicity_v2/ (scratch rebuild for comparison); templates are always read from R.
DST = os.path.join(os.environ.get("PREPOST_OUT") or R, "Chemistry_Periodicity_v2") + "/"
HERE = os.path.dirname(os.path.abspath(__file__))
UNIT_ID = "ARES-U-FXSZEXTM"

# ---------------------------------------------------------------- the questions
Q = {}
Q[1] = dict(
 head="Question 1.  Sodium and Its Neighbours in Group I",
 stem="At a water treatment plant in Kisumu, the officer drops a small piece of sodium into a beaker of Lake Victoria water. The sodium skims across the surface and fizzes. The class also watches a video of lithium and potassium in water: lithium fizzes steadily and potassium burns with a lilac flame. The water that is left turns red litmus paper blue.",
 a_head="1a  Decide whether each statement is True or False.",
 a=["Lithium reacts with water more violently than potassium does.",
    "The water left after the reaction turns red litmus paper blue.",
    "Lithium is used in rechargeable batteries."],
 b_head="1b  Which ONE explains BEST why potassium reacts more violently with water than sodium does?",
 b=["It has more protons in its nucleus, so the nucleus pulls the outer electron out of the atom more easily.",
    "Its outer electron is further from the nucleus and more shielded, so it is lost more easily.",
    "It has more electrons in its outer shell than sodium has, so it has more electrons to give away.",
    "Sodium and potassium each have one outer electron, so they must react with water in the same way."],
 c_head="1c  Which reason BEST supports your answer to 1b?",
 c=["First ionisation energy falls from Li (520) to Na (496) to K (419 kJ/mol), so less energy is needed.",
    "First ionisation energy rises from lithium to sodium to potassium, so potassium holds its electron more tightly.",
    "Potassium is stored under oil, and only the most reactive metals need to be kept under oil in a laboratory.",
    "Lithium, sodium and potassium all have one outer electron, so their ionisation energies must be the same."])
Q[2] = dict(
 head="Question 2.  Magnesium and Calcium in Water",
 stem="At a school in Nakuru, the class drops a piece of calcium and a strip of magnesium into separate beakers of cold water. The calcium fizzes steadily and the water turns milky. The magnesium shows only a few tiny bubbles after a long time, but it burns when it is held in steam. Earlier, the class saw sodium, which is in the same period as magnesium, fizz and skim across cold water.",
 a_head="2a  Decide whether each statement is True or False.",
 a=["Calcium reacts with cold water faster than magnesium does.",
    "Magnesium reacts with cold water as quickly as sodium does.",
    "Magnesium burns in steam and makes magnesium oxide and hydrogen."],
 b_head="2b  Which ONE explains BEST why magnesium reacts with cold water much more slowly than sodium does?",
 b=["Magnesium has more protons than sodium, so it gives up its outer electrons more easily than sodium does.",
    "Magnesium is a metal like sodium, so it reacts in the same way and only the bubbles are fewer in number.",
    "A magnesium atom is bigger than a sodium atom, so it holds its outer electrons more tightly than sodium.",
    "Magnesium has two outer electrons to lose and a stronger pull from its nucleus than sodium has."],
 c_head="2c  Which reason BEST supports your answer to 2b?",
 c=["Magnesium and sodium are in the same period, so they must have exactly the same ionisation energy as each other.",
    "Calcium reacts steadily with cold water, so every Group II metal must react as fast as sodium does in water.",
    "Removing the two outer electrons of magnesium takes 2189 kJ/mol, but one electron of sodium takes 496 kJ/mol.",
    "Magnesium ribbon is shiny and sodium is stored under oil, so the oil is what makes the sodium react faster."])
Q[3] = dict(
 head="Question 3.  Bleaching a Kanga",
 stem="At a school in Kisumu, the teacher makes a small amount of chlorine gas in the open air by adding dilute hydrochloric acid to bleaching powder. The gas is yellow-green with a sharp, choking smell. The teacher dips half of a piece of coloured kanga cloth into chlorine water while the class watches. The wet part loses its colour. The part above the water keeps its colour. The water treatment plant in Kisumu also uses chlorine.",
 a_head="3a  Decide whether each statement is True or False.",
 a=["Dry chlorine gas bleaches dry cloth.",
    "Chlorine, bromine and iodine are all gases at room temperature.",
    "Chlorine is used to kill germs in drinking water."],
 b_head="3b  Which ONE explains BEST why only the wet part of the kanga loses its colour?",
 b=["Chlorine reacts with water to make an acid that bleaches, so the cloth must be wet.",
    "The water washes the dye out of the cloth, and chlorine only makes the water yellow-green.",
    "Chlorine gas bleaches on its own, and the dry part was not in the gas for long enough.",
    "The yellow-green colour of chlorine water takes the colour out of the cloth, like a dye."],
 c_head="3c  Which reason BEST supports your answer to 3b?",
 c=["Chlorine water turns red litmus paper blue, so the liquid is an alkali that takes out colour.",
    "Chlorine is a poisonous gas, so it can take the colour out of any cloth, whether wet or dry.",
    "Chlorine dissolves only slightly in water, so very little of it reaches the cloth in the water.",
    "The part above the water keeps its colour, so bleaching needs water as well as chlorine."])
Q[4] = dict(
 head="Question 4.  Chlorine, Bromine and Iodine Compete",
 stem="At a school in Nakuru, learners test halogens with dilute solutions made by the teacher. Chlorine water added to potassium bromide solution turns the mixture orange-brown. Chlorine water added to potassium iodide solution turns it brown, and starch then turns it blue-black. Iodine solution added to potassium bromide solution shows no change.",
 a_head="4a  Decide whether each statement is True or False.",
 a=["Chlorine displaces iodine from potassium iodide solution.",
    "Iodine displaces bromine from potassium bromide solution.",
    "Down Group VII the halogens become more reactive, as the metals do down Group I."],
 b_head="4b  Which ONE explains BEST why chlorine is more reactive than bromine?",
 b=["A chlorine atom is smaller, so it loses its outer electron more easily than a bromine atom does when they react.",
    "A bromine atom is bigger, and in every group the bigger atoms are always the more reactive ones.",
    "The outer shell of chlorine is nearer the nucleus and less shielded, so it pulls in an electron harder.",
    "A chlorine atom has fewer protons than a bromine atom, so its nucleus pulls an extra electron in harder."],
 c_head="4c  Which reason BEST supports your answer to 4b?",
 c=["Bromine water turns starch blue-black, so bromine must be the most reactive of the three halogens tested.",
    "Chlorine displaces bromine from potassium bromide, but iodine does not, so chlorine is more reactive.",
    "Chlorine, bromine and iodine are all coloured, so they must all be equally reactive as each other.",
    "Iodine is a solid and chlorine is a gas, so the solid must be the more reactive of the two halogens."])
Q[5] = dict(
 head="Question 5.  Argon in the Sealed Tube",
 stem="At the water treatment plant in Kisumu, the officer keeps sodium in a tube filled with argon gas, not with air. An argon atom has 2, 8, 8 electrons in its shells. Argon is a noble gas in Group VIII, like helium and neon. It does not react with sodium or with any other element.",
 a_head="5a  Which ONE explains BEST why argon reacts with nothing, not even sodium?",
 a=["Argon has no electrons in its outer shell, so it has none to lose, gain or share with sodium.",
    "Its outer shell is full, so it has almost no tendency to lose or to gain electrons.",
    "Argon is a gas, and a gas can never react with a metal such as sodium, however hot it is.",
    "Argon is next to chlorine in the periodic table, so it must react in the way that chlorine does."],
 b_head="5b  Which reason BEST supports your answer to 5a?",
 b=["The first ionisation energy of argon is about three times that of sodium.",
    "Argon is used in filament bulbs because it burns with a bright light when the wire is hot.",
    "Sodium reacts with chlorine, which has the same three shells as argon, so argon should react too.",
    "Argon is found in the air, and the air takes part in every reaction of sodium that the class sees."])
Q[6] = dict(
 head="Question 6.  Aluminium Sufuria and Burning Sulphur",
 stem="Wambui’s family in Nyeri cooks in an aluminium sufuria. At school, her class puts magnesium ribbon, aluminium foil and sulphur in turn into a simple circuit with a bulb. The teacher burns a little magnesium and a little sulphur in a safe place and shakes each product in water with universal indicator. The magnesium product gives a blue solution and the sulphur product gives a red solution.",
 a_head="6a  Decide whether each statement is True or False.",
 a=["Magnesium and aluminium conduct electricity, but sulphur does not.",
    "Sulphur dioxide dissolves in rain water and makes the water acidic.",
    "Magnesium oxide dissolves in water to give an acidic solution."],
 b_head="6b  Which ONE explains BEST why the magnesium product and the sulphur product give opposite colours with universal indicator?",
 b=["Magnesium is a non-metal and sulphur is a metal, so their oxides act in opposite ways in water.",
    "Both products contain oxygen, so both must give the same kind of solution when they are in water.",
    "The oxide of a metal such as magnesium is basic, and the oxide of a non-metal such as sulphur is acidic.",
    "The oxide of a non-metal such as sulphur is basic, and the oxide of a metal such as magnesium is acidic in water."],
 c_head="6c  Which reason BEST supports your answer to 6b?",
 c=["Magnesium and aluminium shine, so their oxides must also be shiny and must be basic, not acidic.",
    "Sulphur dioxide is a gas, and every gas that dissolves in water gives an acidic solution of some kind.",
    "Aluminium and magnesium both conduct electricity, so both of their oxides must be acidic in water.",
    "Across Period 3 the elements go from metals to non-metals, and the oxides go from basic to acidic."])
Q[7] = dict(
 head="Question 7.  How Big Are the Atoms Across Period 3?",
 stem="At a school in Eldoret, three learners study the atoms of some Period 3 elements, from sodium to chlorine, using data from their notes. They give their ideas about the size of the atoms across the period.",
 claims=["Njoki: “Atoms get bigger across Period 3, because each element has more electrons than the one before.”",
         "Barasa: “Atoms get smaller across Period 3, because the nucleus has more protons and pulls the electrons closer, while the electrons go into the same shell.”",
         "Chebet: “All the atoms are the same size, because every one of them has three electron shells.”"],
 a_head="7a  Do you Agree or Disagree with each learner?",
 names=["Njoki", "Barasa", "Chebet"],
 b_head="7b  The table shows sample data (approximate values) for five Period 3 atoms. Which claim do the data support BEST?",
 table=[["Element", "Protons", "Electron shells", "Outer electrons", "Atomic radius (pm)"],
        ["sodium", "11", "3", "1", "186"], ["magnesium", "12", "3", "2", "160"], ["aluminium", "13", "3", "3", "143"],
        ["phosphorus", "15", "3", "5", "110"], ["chlorine", "17", "3", "7", "99"]],
 b=["Njoki’s claim", "Barasa’s claim", "Chebet’s claim"],
 c_head="7c  On your answer sheet: (i) Explain how the data support the claim you chose. (ii) Name ONE more piece of evidence you would collect to test that claim.")

# key: part -> (correct, {item: code}); True/False parts: correct is 'i F  ii T ...'
KEY = {
 "1a": ("i F   ii T   iii T", ["i: M1", "ii: M1", "iii: M9"]),
 "1b": ("B", ["A: M2", "C: M2", "D: M1"]),
 "1c": ("A", ["B: M1", "C: SF", "D: M1"]),
 "2a": ("i T   ii F   iii T", ["i: M4", "ii: M4", "iii: M4"]),
 "2b": ("D", ["A: M2", "B: M4", "C: M7"]),
 "2c": ("C", ["A: M7", "B: M4", "D: SF"]),
 "3a": ("i F   ii F   iii T", ["i: M5", "ii: M5", "iii: M9"]),
 "3b": ("A", ["B: SF", "C: M5", "D: M5"]),
 "3c": ("D", ["A: M5", "B: SF", "C: M5"]),
 "4a": ("i T   ii F   iii F", ["i: M3", "ii: M3", "iii: M3"]),
 "4b": ("C", ["A: M3", "B: M3", "D: M2"]),
 "4c": ("B", ["A: SF", "C: M3", "D: M3"]),
 "5a": ("B", ["A: M6", "C: M6", "D: M1"]),
 "5b": ("A", ["B: M9", "C: M1", "D: SF"]),
 "6a": ("i T   ii T   iii F", ["i: M8", "ii: M8", "iii: M8"]),
 "6b": ("C", ["A: M8", "B: M8", "D: M8"]),
 "6c": ("D", ["A: SF", "B: M8", "C: M8"]),
 "7a": ("i Disagree   ii Agree   iii Disagree", ["i: M7", "ii: M7", "iii: M7"]),
 "7b": ("B", ["A: M7", "C: M7"]),
}
CODES = {
 "M1": ("Thinks elements in the same group, or next to each other, react alike, or gets the Group I pattern wrong (lithium the most violent, no alkali left in the water), or thinks argon reacts as its neighbour chlorine does.",
        "Group I and cold water (L2, L4); why reactivity rises (L8); the anchoring puzzle: neighbours that behave very differently (L1, L22, L23).",
        "Group I pattern wrong; neighbours react alike", [1, 2, 4, 8, 22, 23]),
 "M2": ("Explains why an atom gives up or takes in electrons by the number of protons or electrons alone, and ignores the distance of the outer shell and the shielding.",
        "Distance, shielding and ionisation energy (L2, L8); Group II (L15); Group VII (L21); trends across and down together (L33).",
        "Protons or electron count alone; ignores shielding", [2, 8, 15, 21, 33]),
 "M3": ("Uses one trend everywhere: bigger atoms are always more reactive (the Group I pattern applied to Group VII), or the halogens all react alike.",
        "Displacement and the order Cl > Br > I (L19); the Group VII trend is the reverse of Group I (L21); trends together (L33).",
        "Group I trend used for Group VII", [19, 21, 33]),
 "M4": ("Thinks Group II metals react with cold water as fast as Group I metals, or that every Group II metal behaves the same as magnesium or calcium.",
        "Magnesium, calcium, cold water and steam (L9, L11); Group II is calmer than Group I (L15).",
        "Group II reacts as fast as Group I", [9, 11, 15]),
 "M5": ("Gets chlorine wrong: thinks dry chlorine bleaches, that the gas or its colour bleaches without water, that chlorine water is alkaline, or that the halogens are all gases.",
        "Physical states of the halogens (L16); chlorine reacts with water and bleaching needs water (L18); chlorine water is acidic (L18).",
        "Chlorine and bleaching wrong (dry, gas, alkaline)", [16, 17, 18]),
 "M6": ("Gives a wrong reason for the noble gases not reacting: no outer electrons, they are gases, or the atoms are the wrong size.",
        "Full outer shell and very high ionisation energy (L22, L23); patterns of eight (L24).",
        "Wrong reason for noble gases not reacting", [22, 23, 24]),
 "M7": ("Gets a trend across a period wrong: the atoms get bigger or stay the same size, or elements in one period have the same ionisation energy.",
        "Radius falls and ionisation energy rises across Period 3 because of the growing nuclear charge (L25, L32, L33); Group II against Group I in the same period (L15).",
        "Size or energy trend across a period wrong", [15, 25, 32, 33]),
 "M8": ("Mixes up metals and non-metals: thinks metal oxides are acidic and non-metal oxides basic, that every oxide gives the same kind of solution, or that non-metals conduct as metals do.",
        "Conductivity of Mg and Al against sulphur (L22); oxides of Period 3 (L25, L26, L29, L30); the pattern from metals to non-metals (L32).",
        "Metal and non-metal oxides mixed up", [22, 25, 26, 29, 30, 32]),
 "M9": ("Gets the use of an element wrong: does not know a use (lithium in batteries, chlorine to kill germs in water), or thinks an element is used because it reacts (argon burns in bulbs).",
        "Uses in Group I (L8), Group II (L15), Group VII (L21), the noble gases (L24) and the final uses lesson (L34).",
        "Wrong or unknown use of an element", [8, 21, 24, 34]),
 "SF": ("Does not link the idea to the phenomenon (an idea unrelated to the situation).",
        "The driving question and the Final Explanation (L1, L34).",
        "Does not link the idea to the situation", [1, 34]),
}

# ---------------------------------------------------------------- generic helpers
def S(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)
# The template set (The Atom v2) carries the r3 #1 timing note (scripts/prepost_timing_r3.py edits finished sets in place).
# The element indices below are those of the template WITHOUT that note, so it is dropped on load and put back at the
# end of main() by prepost_timing_r3 (2026-12-15; before this the build stopped with an AssertionError on table 24).
# Periodicity's own key letters are the KEY below; the 2026-12-15 answer-letter pass did not re-letter this set.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts"))
import prepost_timing_r3
class Doc:
    def __init__(s, path):
        s.d = docx.Document(path)
        for e in list(s.d.element.body):
            if e.tag.endswith("}p") and (Paragraph(e, s.d._body).text == prepost_timing_r3.NOTE
                                         or Paragraph(e, s.d._body).text.startswith("Re-lettered 2026-12-15")):
                e.getparent().remove(e)  # also The Atom's own answer-letter note (Build Log), which is not about this set
        s.E = list(s.d.element.body)
    def P(s, i, text):
        e = s.E[i]; assert e.tag.endswith("}p"), (i, e.tag)
        S(Paragraph(e, s.d._body), text)
    def T(s, i):
        e = s.E[i]; assert e.tag.endswith("}tbl"), (i, e.tag)
        return Table(e, s.d._body)
    def cell(s, ti, r, c, text):
        cl = s.T(ti).rows[r].cells[c]
        S(cl.paragraphs[0], text)
        for p in cl.paragraphs[1:]: S(p, "")
    def text(s, i): return Paragraph(s.E[i], s.d._body).text
    def block(s, a, b, texts):
        """paragraphs E[a:b] become len(texts) paragraphs (clone the last, or delete the surplus)"""
        els = s.E[a:b]
        for k, t in enumerate(texts):
            if k < len(els): S(Paragraph(els[k], s.d._body), t)
            else:
                new = copy.deepcopy(els[-1]); els[-1].addnext(new) if k == len(els) else prev.addnext(new)
                S(Paragraph(new, s.d._body), t); prev = new; continue
            prev = els[k]
        for e in els[len(texts):]: e.getparent().remove(e)
    def rows(s, ti, data, keep_header=True):
        t = s.T(ti); trs = list(t.rows)
        body = trs[1:]
        while len(body) < len(data):
            new = copy.deepcopy(body[-1]._tr); body[-1]._tr.addnext(new)
            from docx.table import _Row
            body.append(_Row(new, t))
        for r in body[len(data):]: r._tr.getparent().remove(r._tr)
        for r, row in zip(body, data):
            seen = []
            for c, txt in zip(r.cells, row):
                S(c.paragraphs[0], txt)
                for p in c.paragraphs[1:]: S(p, "")
    def footer(s, old, new):
        for sec in s.d.sections:
            for p in sec.footer.paragraphs:
                for r in p.runs:
                    if old in r.text: r.text = r.text.replace(old, new)
    def save(s, path): s.d.save(path); print("wrote", path)

def path(kind): return glob.glob(SRC + f"*{kind}_v2.docx")[0]
def out(kind): return DST + os.path.basename(path(kind)).replace("The_Atom", "Periodicity")

def option_list(q, L):
    d = Q[q]
    if q == 5: return d["a"] if L == "a" else d["b"]
    if q == 7 and L == "b": return d["b"]
    return d[L]

def check_options():
    """the correct letter in KEY must be the one the text of the correct option sits at (author's own list below)"""
    CORRECT_TEXT = {  # part -> start of the correct option text
     "1b": "Its outer electron is further", "1c": "First ionisation energy falls", "2b": "Magnesium has two outer electrons",
     "2c": "Removing the two outer", "3b": "Chlorine reacts with water", "3c": "The part above the water", "4b": "The outer shell of chlorine",
     "4c": "Chlorine displaces bromine", "5a": "Its outer shell is full", "5b": "The first ionisation energy of argon",
     "6b": "The oxide of a metal", "6c": "Across Period 3", "7b": "Barasa"}
    for part, start in CORRECT_TEXT.items():
        opts = option_list(int(part[0]), part[1])
        i = [k for k, o in enumerate(opts) if o.startswith(start)]
        assert len(i) == 1, part
        assert "ABCD"[i[0]] == KEY[part][0], (part, "ABCD"[i[0]], KEY[part][0])
        L = [len(o) for o in opts]
        assert part == '7b' or L[i[0]] < max(L), (part, "correct option is the longest", L)
    for part, (cor, wrong) in KEY.items():
        if cor[0] in "ABCD" and not cor.startswith("i"):
            opts = option_list(int(part[0]), part[1])
            letters = [w.split(":")[0] for w in wrong]
            assert sorted(letters + [cor]) == sorted("ABCD"[:len(opts)]), part
    from collections import Counter
    cnt = Counter(v[0] for p, v in KEY.items() if v[0] in ("A", "B", "C", "D"))
    assert max(cnt.values()) / sum(cnt.values()) <= 0.4, cnt
    return cnt

# ---------------------------------------------------------------- QUESTION BOOKLET (indices = body order of the template)
def booklet():
    d = Doc(path("QuestionBooklet"))
    d.P(0, "Periodicity: Unit Test")
    base = {1: 3, 2: 19, 3: 35, 4: 51}
    for n, b in base.items():
        q = Q[n]
        d.P(b, q["head"]); d.P(b + 1, q["stem"]); d.P(b + 2, q["a_head"])
        for k in range(3): d.P(b + 3 + k, "ivx"[0:0] + ["i.  ", "ii.  ", "iii.  "][k] + q["a"][k])
        d.P(b + 6, q["b_head"])
        for k in range(4): d.P(b + 7 + k, "ABCD"[k] + ".  " + q["b"][k])
        d.P(b + 11, q["c_head"])
        for k in range(4): d.P(b + 12 + k, "ABCD"[k] + ".  " + q["c"][k])
    # Q5: two lettered lines
    q = Q[5]
    d.P(67, q["head"]); d.P(68, q["stem"]); d.P(69, q["a_head"])
    for k in range(4): d.P(70 + k, "ABCD"[k] + ".  " + q["a"][k])
    d.P(74, q["b_head"])
    for k in range(4): d.P(75 + k, "ABCD"[k] + ".  " + q["b"][k])
    # Q6
    q = Q[6]; b = 79
    d.P(b, q["head"]); d.P(b + 1, q["stem"]); d.P(b + 2, q["a_head"])
    for k in range(3): d.P(b + 3 + k, ["i.  ", "ii.  ", "iii.  "][k] + q["a"][k])
    d.P(b + 6, q["b_head"])
    for k in range(4): d.P(b + 7 + k, "ABCD"[k] + ".  " + q["b"][k])
    d.P(b + 11, q["c_head"])
    for k in range(4): d.P(b + 12 + k, "ABCD"[k] + ".  " + q["c"][k])
    # Q7
    q = Q[7]
    d.P(95, q["head"]); d.P(96, q["stem"])
    for k in range(3): d.P(97 + k, q["claims"][k])
    d.P(100, q["a_head"])
    for k in range(3): d.P(101 + k, ["i.  ", "ii.  ", "iii.  "][k] + q["names"][k])
    d.P(104, q["b_head"])
    t = d.T(105)
    for r, row in zip(t.rows, q["table"]):
        for c, txt in zip(r.cells, row): S(c.paragraphs[0], txt)
    for k in range(3): d.P(107 + k, "ABC"[k] + ".  " + q["b"][k])
    d.P(110, q["c_head"])
    d.footer("The Atom", "Periodicity")
    d.save(out("QuestionBooklet"))

def answersheet():
    d = Doc(path("AnswerSheet"))
    d.P(0, "ANSWER SHEET  ·  Periodicity (Chemistry Grade 10)")
    d.save(out("AnswerSheet"))

# ---------------------------------------------------------------- TEACHER GUIDE
NOTES = {
 1: ("Whether learners know that reactivity rises down Group I (lithium, sodium, potassium with cold water) and can explain it: the outer electron is further from the nucleus and more shielded, so the first ionisation energy falls and the electron is lost more easily. It also checks that the solution left is alkaline (line 1a ii) and that lithium is used in batteries (line 1a iii). Sodium in Lake Victoria water is the unit’s anchoring phenomenon.",
     "Learners may think the three metals react alike, or that lithium is the most violent (M1). Some explain the trend by the number of protons or of outer electrons alone, and not by distance and shielding (M2). Some do not know a use of lithium (M9).",
     "Lesson 2 (Group I and cold water), Lesson 4 (the alkaline solution and hydrogen) and Lesson 8 (why reactivity rises: radius, shielding and ionisation energy 520, 496, 419 kJ/mol; uses). Ask: 'Which metal’s outer electron is furthest from the nucleus? Which needs the least energy to lose?'"),
 2: ("Whether learners know how Group II metals differ from Group I in water (calcium steadily, magnesium very slowly, magnesium burning in steam) and why magnesium is calmer than sodium: two outer electrons to remove and a stronger pull from the nucleus (2189 kJ/mol for magnesium against 496 kJ/mol for sodium). Magnesium and cold water is built once here, although Lessons 9 and 11 both teach it (see Build Log, Section 14).",
     "Learners may think magnesium reacts as fast as sodium (M4), that more protons make the electrons easier to lose, or that magnesium is the bigger atom (M2, M7). Some read the oil or the shine of the metal as the cause (SF).",
     "Lesson 9 (the Kisumu benchmark: magnesium against sodium), Lesson 11 (calcium in cold water, magnesium in steam) and Lesson 15 (why Group II is calmer: the 2189 and 496 kJ/mol). Ask: 'How many electrons must magnesium lose? What does the nucleus do to them?'"),
 3: ("Whether learners know that bleaching by chlorine needs water, because chlorine reacts with water to make an acid (chloric(I) acid) that bleaches; that dry chlorine does not bleach dry cloth; that chlorine is a gas but bromine is a liquid and iodine a solid; and that chlorine is used to kill germs in water. The kanga is the unit’s first supporting phenomenon. Bleaching is built once, on Lesson 18 (Lesson 16 shows the same kanga).",
     "Learners may think the dry gas bleaches by itself, that the colour of chlorine takes out the colour of the cloth, or that chlorine water is alkaline (M5). Some think all three halogens are gases (M5). Some do not know that chlorine disinfects water (M9).",
     "Lesson 18 (chlorine, water and bleaching: damp and dry cloth and litmus), Lesson 16 (states and colours of the halogens) and Lesson 21 (uses). Ask: 'What did the dry cloth do? What does chlorine make when it meets water?'"),
 4: ("Whether learners can read displacement results (chlorine takes the place of bromine and iodine; iodine displaces neither) and explain why reactivity falls down Group VII: the outer shell is further from the nucleus and more shielded, so the attraction for an extra electron is weaker. This is the opposite of Group I.",
     "Many learners carry the Group I rule over to Group VII: bigger atoms are more reactive (M3). Some explain by the number of protons alone (M2). Some read the colours or the state of a halogen as its reactivity (SF, M3).",
     "Lesson 19 (halogen against halide: who wins the electrons?) and Lesson 21 (why chlorine beats iodine; the trend is the reverse of Group I). Ask: 'Which halogen displaced which? Does a bigger atom pull an extra electron in harder or less hard?'"),
 5: ("Whether learners know why argon, the gas that protects the sodium, reacts with nothing: its outer shell is full (2, 8, 8), its first ionisation energy is very high (about three times that of sodium) and it has almost no tendency to gain electrons. It has no True/False lines: two steps only, the answer and the reason. The argon tube is the unit’s anchoring phenomenon.",
     "Learners may think argon has no electrons, that it does not react because it is a gas (M6), or that it behaves like its neighbour chlorine (M1). Some think argon is used in bulbs because it burns (M9).",
     "Lesson 22 (argon, the full shell and its ionisation energy) and Lesson 23 (why the noble gases react with nothing); Lesson 24 for the uses. Ask: 'How many electrons are in the outer shell of argon? What does that do to the energy needed to remove one?'"),
 6: ("Whether learners can use the evidence about Period 3 elements: the metals magnesium and aluminium conduct electricity and sulphur does not; the oxides change from basic (metals, alkaline solution) to acidic (non-metals, acidic solution). Sulphur dioxide and acid rain are in line 6a ii. The conductivity circuit is built once, on Lesson 22 (Lesson 28 repeats it for silicon, which is not tested).",
     "Learners may turn the oxides round, or think every oxide gives the same kind of solution (M8). Some think sulphur conducts like a metal, or that gases always make acids (M8, SF).",
     "Lesson 22 (the Metals Bench), Lesson 26 (magnesium and sodium oxides), Lesson 29 (sulphur and phosphorus: acidic oxides and acid rain), Lesson 30 (sorting the oxides) and Lesson 32 (the pattern across Period 3). Ask: 'What colour did universal indicator turn in the magnesium oxide solution? In the sulphur dioxide solution?'"),
 7: ("Whether learners can use data to decide how atomic size changes across Period 3 (the radius falls from sodium to chlorine, because the protons increase while the electrons go into the same shell), in a table of five atoms, and plan further evidence. The table is sample data (approximate values taken from Lesson 33).",
     "Many learners think the atoms get bigger because the number of electrons grows, or that they stay the same because the number of shells is the same (M7). Some ignore the table and answer from 'more electrons means a bigger atom'.",
     "Lesson 33 (trends across Period 3 and down the groups: plot the radii again) and Lesson 25 (nuclear charge with nearly constant shielding). Ask: 'What happens to the number of protons from sodium to chlorine? Do the electrons go into a new shell?'"),
}
TITLES = {1: "Sodium and Its Neighbours in Group I", 2: "Magnesium and Calcium in Water", 3: "Bleaching a Kanga",
          4: "Chlorine, Bromine and Iodine Compete", 5: "Argon in the Sealed Tube", 6: "Aluminium Sufuria and Burning Sulphur",
          7: "How Big Are the Atoms Across Period 3?"}
OUTCOMES = {
 1: ("a) trends in physical properties (first ionisation energy down Group I); b) chemical properties of group I elements (cold water); d) applications (lithium in batteries, line 1a iii)", "L1, L2, L4, L8"),
 2: ("b) chemical properties of group II elements (cold water, steam); a) trends (energy to remove electrons, Group II against Group I)", "L9, L11, L15"),
 3: ("b) chemical properties of chlorine (reaction with water, bleaching action); a) physical states of chlorine, bromine and iodine (line 3a ii); d) applications (chlorine in water treatment, line 3a iii)", "L16, L18 (L17, L21)"),
 4: ("b) chemical properties of chlorine (displacement reactions); a) trend in reactivity down Group VII", "L19, L21"),
 5: ("a) trends in group VIII (full outer shell, ionisation energy); d) applications (argon in filament bulbs, option 5b B)", "L22, L23 (L1, L24)"),
 6: ("c) trends across a period (electrical conductivity, oxides from basic to acidic; reaction with oxygen)", "L22, L26, L29, L30 (L25, L32)"),
 7: ("c) trends across a period (atomic size of period three elements), in a table of five atoms the learners met only as part of a full row", "L33 (L25, L32)"),
}
POINTS = [("1  " + TITLES[1], "1a: 1 per line (3);  1b: 1;  1c: 1", "5"), ("2  " + TITLES[2], "2a: 1 per line (3);  2b: 1;  2c: 1", "5"),
          ("3  " + TITLES[3], "3a: 1 per line (3);  3b: 1;  3c: 1", "5"), ("4  " + TITLES[4], "4a: 1 per line (3);  4b: 1;  4c: 1", "5"),
          ("5  " + TITLES[5], "5a: 1;  5b: 1", "2"), ("6  " + TITLES[6], "6a: 1 per line (3);  6b: 1;  6c: 1", "5"),
          ("7  " + TITLES[7], "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7")]

def teacherguide():
    d = Doc(path("TeacherGuide"))
    d.P(1, "Teacher Guide: Periodicity Pre/Post Assessment")
    d.P(2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.5 Periodicity  ·  Use with the Question Booklet and Answer Sheet")
    d.P(3, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)")
    d.P(6, "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 34. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.")
    d.P(11, "Posttest: one session AFTER Lesson 34. It does not replace the Final Explanation, which is the unit’s summative task.")
    d.P(14, "Not tested on paper: the hands-on and digital work (the sodium and potassium demonstrations and videos, burning magnesium (never look straight at the flame), the cold water and steam tests, the gas test with a lighted splint, making chlorine on a very small scale in the open air, the displacement tests, the circuit and the Metals Bench, plotting the graphs, the card sorts, the Driving Question Board and the information search on uses). Assess these by observation during the lessons. The paper items test the reasoning behind them. Never ask learners to try any of these reactions to check an answer.")
    d.P(15, "Learners do not need a calculator. The test has no calculation: KICD does not ask learners to calculate in this sub-strand. Lines 1c and 2c only quote ionisation energy values to read, and Question 7 reads a table of radii.")
    d.P(16, "Items test only ideas that are in the KICD design and were taught in a named lesson; the lesson plans are the reference. The unit has 34 lessons, so 31 circled lines cannot cover every lesson. These are not tested: balanced equations, flame colours and ion tests (silver nitrate, hydroxide precipitates), the reactions of Group I and Group II with oxygen, chlorine and dilute acids, the Group II chlorides and their formulae, hydrogen halides, amphoteric oxides and aluminium, silicon, the chlorides of Period 3, and melting-point and boiling-point trends. The Build Log (Section 11) gives the reason for each. Question 7 reads sample data: approximate radii taken from Lesson 33. The situations (the Kisumu water plant, the kanga, the sufuria) are used only as the situation.")
    d.P(22, "Question 5 has two steps only (the answer, then the reason) and no True/False lines. Question 7 is an argument from data, with Agree/Disagree, one choice from the data, and one short written answer.")
    d.rows(24, [(f"{n}  {TITLES[n]}", OUTCOMES[n][0], OUTCOMES[n][1]) for n in range(1, 8)])
    d.cell(24, 0, 1, "KICD Sub-Strand 1.5 learning outcome")
    d.P(26, "Outcome e is an attitude (“appreciate applications of various elements”). It is not scored. Lessons 3, 5, 6, 7, 12, 13, 14, 17, 20, 27, 28 and 31 have no line of their own (see the Build Log, Section 11, for why). Lesson 34 (uses and the Final Explanation) is carried by lines 1a iii, 3a iii and option 5b B.")
    for n, (pi, ti) in enumerate([(28, 29), (30, 31), (32, 33), (34, 35), (36, 37), (38, 39), (40, 41)], 1):
        d.P(pi, f"Question {n}.  {TITLES[n]}")
        for r in range(3): d.cell(ti, r, 1, NOTES[n][r])
    # answer key
    rows = []
    for part in ["1a", "1b", "1c", "2a", "2b", "2c", "3a", "3b", "3c", "4a", "4b", "4c", "5a", "5b", "6a", "6b", "6c", "7a", "7b"]:
        cor, wrong = KEY[part]; rows.append((part, cor, "   ".join(wrong)))
    rows.append(("7c", "Written: see Section 7", "—"))
    d.rows(44, rows)
    d.P(46, "Notes on the key: in 1a, a learner who marks ii False (the solution left is alkaline) shows M1, and one who marks iii False does not know a use of lithium (M9). In 2a, all three lines carry M4 because each one is about how Group II metals behave in water. In 4a, all three lines carry M3: each is a way of reading the halogens by the Group I rule or by their looks. In 6a, a learner who marks iii True has the oxides the wrong way round (M8). In 7a, the correct claim is Barasa’s; a learner who agrees with Njoki or Chebet shows M7. Option 2c C: magnesium 738 + 1451 = 2189 kJ/mol for two electrons (Lesson 15), sodium 496 kJ/mol for one. Option 1c A: 520, 496 and 419 kJ/mol (Lesson 8).")
    # codes
    codes = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "SF"]
    d.rows(50, [(c, CODES[c][0], CODES[c][1]) for c in codes])
    d.rows(53, [(c, CODES[c][2], "") for c in codes])
    d.P(55, "Questions 1, 2, 3, 4 and 6 can each be placed on the four KICD levels using only the circled answers. You do not need to read any writing.")
    d.cell(56, 4, 1, "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: all the Group I metals react alike; bigger atoms are always more reactive; dry chlorine bleaches).")
    d.P(58, "Question 5 (answer and reason only) and Question 7 (argument) are scored by points only and are not given a level. On the pretest, expect most learners at Approaches or Below. Meets Expectations is the goal for the end of the unit. Record each learner’s level per question on both tests so growth can be compared.")
    d.rows(61, POINTS + [("Total", "", "34")])
    d.P(62, "Question 7c rubric (3 points)")
    d.cell(63, 1, 1, "Uses at least one comparison from the table. For example: the radius falls from 186 pm (sodium) to 99 pm (chlorine) while the protons rise from 11 to 17; all five atoms have three electron shells, so the number of shells does not explain the change; magnesium (160 pm) is smaller than sodium (186 pm) although it has more electrons.")
    d.cell(63, 2, 1, "Atoms get smaller across Period 3 (Barasa is right): the nuclear charge grows while the electrons go into the same shell, so the nucleus pulls them closer. Do not give this point for a conclusion that atoms get bigger or stay the same size.")
    d.cell(63, 3, 1, "For example: the first ionisation energy of each element (it should rise as the atoms get smaller: 496 to 1251 kJ/mol); the radii of silicon, sulphur and argon; the electronegativity of each element; the same data for another period. Not valid: the colour of the elements, or asking a friend.")
    d.P(64, "A learner who chose Njoki or Chebet can still earn the evidence point if the evidence would genuinely test a claim.")
    d.footer("The Atom", "Periodicity")
    d.save(out("TeacherGuide"))

# ---------------------------------------------------------------- BUILD LOG
LESSONS = None
def lessons():
    global LESSONS
    if LESSONS is None:
        import subprocess
        js = f"const m=require('{ROOT}generators/data/chem_1_5_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
        LESSONS = json.loads(subprocess.check_output(["node", "-e", js]))
    return LESSONS

COVER = {
 1: "Q1 and Q5 stems (the sodium in Lake Victoria water and the argon tube: the anchoring phenomenon). Partly: the puzzle itself is not asked as a separate line.",
 2: "Q1 1a i, 1b D, 1c B and 1c D (Group I pattern; M1).",
 3: "Not tested (reaction with oxygen: lines cap; see Section 11).",
 4: "Q1 1a ii (the solution left is alkaline; M1).",
 5: "Not tested (sodium and chlorine; the chloride test is beyond KICD; see Section 11).",
 6: "Not tested (Group I with dilute acids is done by video only; see Section 11).",
 7: "Not tested (flame colours are beyond KICD; see Section 4).",
 8: "Q1 1b, 1c (M2, M1) and 1a iii (lithium in batteries; M9).",
 9: "Q2 2b, 2c (M2, M4, M7). Magnesium in cold water is built once here (also taught in Lesson 11).",
 10: "Q6 6a iii (magnesium oxide in water; M8) and the Q6 stem (magnesium burns).",
 11: "Q2 2a i, 2a ii, 2a iii (calcium in cold water; magnesium in steam; M4).",
 12: "Not tested (Group II with dilute acid; see Section 11).",
 13: "Not tested (Group II chlorides and formulae; see Section 11).",
 14: "Not tested (hydroxide solubility, flame colours and ion tests are beyond KICD or untested; see Section 11).",
 15: "Q2 2b, 2c (2189 and 496 kJ/mol; M2, M7, M4).",
 16: "Q3 3a ii (states of the halogens; M5) and the Q3 stem (the kanga). Bleaching itself is built once, on Lesson 18.",
 17: "Not tested (making chlorine is practical; it appears in the Q3 stem only).",
 18: "Q3 3a i, 3b, 3c (chlorine, water and bleaching; M5, SF).",
 19: "Q4 4a, 4c (displacement; M3, SF).",
 20: "Not tested (hydrogen halides and the silver nitrate tests; see Section 11).",
 21: "Q4 4b, 4a iii (the Group VII trend is the reverse of Group I; M3, M2) and 3a iii (chlorine disinfects water; M9).",
 22: "Q5 5a, 5b (M6, M1) and Q6 6a i (the circuit: Mg and Al conduct, sulphur does not; M8). The circuit is built once here.",
 23: "Q5 5a (why argon reacts with nothing; M6).",
 24: "Q5 5b B (argon in filament bulbs; M9).",
 25: "Q6 6b, 6c (metals give basic oxides, non-metals acidic oxides; M8) and Q7 (nuclear charge; M7).",
 26: "Q6 6a iii and the Q6 stem (magnesium oxide, basic; M8).",
 27: "Not tested (aluminium oxide layer and amphoteric oxides are beyond KICD; see Section 11).",
 28: "Not tested (silicon; its conductivity circuit repeats Lesson 22; see Section 14).",
 29: "Q6 6a ii (sulphur dioxide, acid rain; M8).",
 30: "Q6 6b, 6c (basic to acidic oxides; M8).",
 31: "Not tested (the chlorides of Period 3 with water are beyond KICD; see Section 11).",
 32: "Q6 6c D (basic to acidic) and Q7 (M7).",
 33: "Q7 7a, 7b, 7c (atomic size across Period 3; M7).",
 34: "Lines 1a iii, 3a iii and option 5b B (uses of lithium, chlorine and argon; M9). The Final Explanation is not tested.",
}

def main():
    cnt = check_options(); print("answer letters", dict(cnt))
    os.makedirs(DST, exist_ok=True)
    booklet(); answersheet(); teacherguide(); buildlog_all()
    codes_json()
    # r3 #1 timing (one 40-minute lesson + the note), the same edit prepost_timing_r3.py makes on finished sets
    for r in (prepost_timing_r3.guide(out("TeacherGuide"), True), prepost_timing_r3.booklet(out("QuestionBooklet"), True)):
        print(r); assert not r.startswith("FAIL"), r

def buildlog_all():
    import types
    d = Doc(path("BuildLog"))
    E = d.E  # template element list (stable references)
    def Pp(i, text): S(Paragraph(E[i], d.d._body), text)
    def Tc(ti, r, c, text):
        cl = Table(E[ti], d.d._body).rows[r].cells[c]; S(cl.paragraphs[0], text)
        for p in cl.paragraphs[1:]: S(p, "")
    def blk(a, b, texts):
        els = E[a:b]; prev = None
        for k, t in enumerate(texts):
            if k < len(els): S(Paragraph(els[k], d.d._body), t); prev = els[k]
            else:
                new = copy.deepcopy(els[-1]); prev.addnext(new); S(Paragraph(new, d.d._body), t); prev = new
        for e in els[len(texts):]: e.getparent().remove(e)
    def rws(ti, data):
        t = Table(E[ti], d.d._body); body = list(t.rows)[1:]
        from docx.table import _Row
        while len(body) < len(data):
            new = copy.deepcopy(body[-1]._tr); body[-1]._tr.addnext(new); body.append(_Row(new, t))
        for r in body[len(data):]: r._tr.getparent().remove(r._tr)
        for r, row in zip(body, data):
            for c, txt in zip(r.cells, row):
                S(c.paragraphs[0], txt)
                for p in c.paragraphs[1:]: S(p, "")
    Pp(1, "Build Log: Periodicity Pre/Post Assessment (v2)")
    Pp(2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.5 Periodicity  ·  Built by Claude (P1), 6 December 2026")
    Pp(3, f"Unit ID (META.unitId in chem_1_5_data.js): {UNIT_ID}")
    files = [
     ("Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (version 2.0, approved 3 December 2026). Followed as written, with one difference: no calculation question, because KICD gives no calculation in this sub-strand (Section 5)."),
     ("Unit (lesson sequence)", "generators/data/chem_1_5_data.js (the source of truth, modified 6 December 2026 10:22, after the Chemistry teacher-response and safe-wording edits) and the matching data/outputs/v2/Chemistry/SS1.5_Periodicity/Chemistry_Periodicity_CBE_LessonSequence.docx (6 December 2026 10:22). 34 lessons, numbered 1 to 34; META.unitId as above. The unit’s own title line reads 'Sub-Strand 1.5 (34 Lessons)'. The teachers’ decision is to keep the 34-lesson split, so the test refers to Lessons 1 to 34. No file starting 'Codex_' and no Archive folder was used. The quiz file and the Final Explanation were not used."),
     ("KICD", "data/raw/curriculum_pdfs/Grade10_Chemistry_CBE_Curriculum.pdf, Strand 1.0 Inorganic Chemistry, Sub-Strand 1.5 Periodicity (34 lessons), read as text with pdftotext. KICD gives no 'include', 'exclude' or 'omit' limits for this sub-strand."),
     ("Template (this set)", "data/pre_post_assessments/Chemistry_The_Atom_v2/ (the finished Chemistry set whose structure fits best: seven questions, five three-part bundles, one two-line item, one argument item, 31 lines, 34 points, nine codes plus SF). Acids and Bases and Introduction to Salts have six questions and were not used, because 34 lessons need the seventh question. All text was swapped in place by data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_5.py; the Atom’s calculation code and its calculation slot were not kept (Section 5). No question was copied."),
     ("Earlier sets", "data/cfu_pilot_2026-12-06/audit/_chem_no_set.md lists chem_1_5 as having no earlier pre/post set; this is a new build."),
     ("Number check", "No calculation is asked. The numbers quoted in the items (ionisation energies and radii) were checked against the unit’s own text and re-added by hand (Section 7)."),
    ]
    rws(5, [(a, b) for a, b in files])
    cov = COV_ROWS
    rws(7, cov)
    Pp(9, "Nine misconception codes (M1 to M9) plus SF. There is no 'calc' code: KICD gives no calculation for this sub-strand, and the template’s calculation slot became the noble gas item (Q5). The codes are listed with the unit lessons in the Teacher Guide, Section 5, and in prepost_v2_chem_1_5_codes.json. The unit’s own named ideas are followed: neighbouring elements (sodium and magnesium; chlorine and argon) behave very differently (Lesson 1), and the Group VII trend is the reverse of the Group I trend (Lesson 21).")
    Pp(10, "Seven questions: 1 Sodium and Its Neighbours in Group I (a, b, d), 2 Magnesium and Calcium in Water (b, a), 3 Bleaching a Kanga (b, a, d), 4 Chlorine, Bromine and Iodine Compete (b, a), 5 Argon in the Sealed Tube (a, d), 6 Aluminium Sufuria and Burning Sulphur (c, b), 7 How Big Are the Atoms Across Period 3? (c, the argument item). Pattern A for Q1, Q2, Q3, Q4 and Q6; a two-step item (answer and reason, no True/False) for Q5; Pattern B once (Q7); Pattern C is not used (no calculation in KICD 1.5).")
    Pp(11, "The anchoring phenomenon (sodium in Lake Victoria water, and the argon tube, at the Kisumu water plant) is used in Q1, Q2 and Q5. Supporting phenomenon used: the bleached kanga (Q3). The second supporting phenomenon (the street-light spectrum: sodium lamps) is not used, because flame and lamp colours are beyond KICD. Transfer situation: Q7 asks learners to judge three claims against a five-row table of Period 3 atoms (the unit plotted all eight; the claims and the five-row table are new), and Q6 joins three activities that the unit teaches separately. This is a modest transfer; see Section 8.")
    blk(13, 23, PROB)
    # Section 5 assumptions (template P24..P39)
    blk(24, 40, ASSUME)
    # Section 6 invented numbers  T41 + P42
    rws(41, INVENTED)
    Pp(42, "No other number or data set was invented. There are no constants to state: the ionisation energies are read, not used in a calculation.")
    rws(44, CHECK)
    blk(46, 53, JUDGE)
    Pp(54, "Built: Chemistry KICD Sub-Strand 1.5 Periodicity (this set). Skipped: all other units. Mathematics is not covered by this guide. The set is a draft for teacher review and sign-off; it has not been uploaded to Drive.")
    # section 10 lesson ids T57
    L = lessons()
    rws(57, [(str(k), lid, title) for k, (lid, title) in enumerate(L, 1)])
    Pp(58, "11  Not tested, and why (34 lessons, 31 lines)")
    blk(59, 63, NOTTESTED)
    Pp(63, "12  Misconception codes and where the unit addresses them")
    blk(64, 66, CODEPARA)
    Pp(66, "13  Lesson coverage (by permanent lessonId)")
    rws(67, [(str(k), lid, COVER[k]) for k, (lid, title) in enumerate(L, 1)])
    Pp(68, "Weakest links: Lessons 3, 5, 6, 7, 12, 13, 14, 17, 20, 27, 28 and 31 have no line (Section 11). Lessons 1, 23 and 24 have one or two lines only. Lessons 8 and 33 are tested through one question each. If lessons are added or renumbered, re-check the lesson numbers in the Teacher Guide and Section 10.")
    Pp(69, "14  Overlaps in the lesson plans, and the safety record")
    blk(70, 74, OVERLAP)
    d.footer("The Atom", "Periodicity")
    d.save(out("BuildLog"))

# ---- build log content
COV_ROWS = [
 ("a) describe the trends in physical properties of elements of the periodic table", "L1, L2, L8, L9, L15, L16, L21, L22, L23, L32, L33", "Group I radius and ionisation energy (L8); Group II (L9, L15); halogen states and colours (L16); Group VIII (L22, L23); Period 3 radius, ionisation energy, melting point (L32, L33).", "Yes: Q1, Q2 (energy to remove electrons), Q3 (states), Q5, Q7 (radius). Not tested: melting and boiling points, density, electron affinity and electronegativity (Section 11)."),
 ("b) investigate the chemical properties of elements in groups of the periodic table", "L3 to L6, L9 to L14, L16 to L21", "Group I and II with oxygen, chlorine, cold water, steam and dilute acid; chlorine with metals, water, halides, hydrogen; bleaching.", "Yes: Q1 and Q2 (cold water, steam), Q3 (chlorine and water; bleaching), Q4 (displacement). Not tested: oxygen, chlorine and acids with Group I and II."),
 ("c) describe the trends in properties across a period", "L22, L25 to L33", "Conductivity, malleability and ductility; oxides; chlorides; structure; melting points; radius and ionisation energy (L33).", "Yes: Q6 (conductivity, oxides), Q7 (radius). Not tested: chlorides, silicon, aluminium, melting points."),
 ("d) outline applications of elements of the periodic table", "L8, L15, L21, L24, L34", "Uses of sodium, lithium, potassium, lime, magnesium hydroxide, chlorine, iodine and the noble gases; sector table (L34).", "Yes, lightly: lines 1a iii (lithium), 3a iii (chlorine), option 5b B (argon). Not tested: uses of Group II, iodine, helium, neon, silicon, aluminium."),
 ("e) appreciate applications of various elements of the periodic table", "L34", "Attitude.", "Not scored."),
 ("Content: trends in groups I, II, VII, VIII and period 3", "L1, L2, L8, L9, L15, L21, L23, L32, L33", "As (a) and (c).", "Yes: Q1, Q2, Q4, Q5, Q7."),
 ("Content: gradation in size of atoms and ions, appearance, ionisation energy, electron affinity, melting and boiling points", "L8, L15, L21, L22, L23, L32, L33", "Radius, ionisation energy values, electron affinity and electronegativity (L21, L33), melting points (L8, L23, L32).", "Yes: radius (Q7), ionisation energy (Q1c, Q2c, Q5b). Not tested: ions, electron affinity, melting and boiling points."),
 ("Content: ductility, malleability and electrical conductivity", "L22, L28", "Metals Bench: Mg and Al conduct, bend and flatten; sulphur shatters and does not conduct.", "Yes: line 6a i (conductivity only). Ductility and malleability are not asked."),
 ("Content: chemical properties of group I and II elements (oxygen, chlorine, cold water, steam, dilute acids)", "L3 to L6, L10 to L13", "Equations and observations for each reagent.", "Cold water and steam: Q1, Q2. Oxygen (magnesium): Q6 stem and 6a iii. Chlorine and dilute acids: not tested."),
 ("Content: physical properties of chlorine, bromine and iodine (appearance, smell, solubility in water, physical states)", "L16, L17", "Gas, liquid, solid; colours; chlorine is slightly soluble.", "Yes: line 3a ii (states). Smell and appearance only appear in the Q3 stem."),
 ("Content: chemical properties of chlorine (reaction with water, hydrogen, metals, displacement reactions, bleaching action)", "L17 to L21", "Chlorine with iron wool, water, hydrogen, halides; bleaching needs water.", "Yes: Q3 (water, bleaching), Q4 (displacement). Not tested: hydrogen, metals."),
 ("Content: physical properties of period three elements (atomic size, ionisation energy, electron affinity, electronegativity, melting and boiling points)", "L22, L32, L33", "Data tables and graphs.", "Yes: Q7 (atomic size). Not tested: the rest."),
 ("Content: chemical properties of period three elements with oxygen, water, chlorine and dilute acids", "L25 to L31", "Oxides acidic, basic, amphoteric; water, acid and chlorine tests.", "Yes: oxides (Q6). Not tested: water, chlorine, acids, amphoteric oxides."),
 ("Content: uses of selected elements in groups I, II, VII and VIII", "L8, L15, L21, L24, L34", "As (d).", "Yes, lightly (see (d))."),
 ("Beyond KICD: flame colours and the electron explanation of flame colour", "L7, L14", "Lithium crimson, sodium yellow, potassium lilac; excited electrons fall back and give out light.", "Beyond KICD: not tested."),
 ("Beyond KICD: tests for ions (silver nitrate for chloride, bromide and iodide; sodium hydroxide with magnesium ions) and starch with iodine", "L5, L14, L19, L20", "White, cream and yellow precipitates; white precipitate with Mg2+.", "Beyond KICD: not tested. The starch result is only in the Q4 stem."),
 ("Beyond KICD: amphoteric oxides and hydroxides, the aluminium oxide layer; Period 3 chlorides and water; structure and bonding; silicon as a semiconductor", "L27, L28, L30, L31, L32", "Giant metallic, giant covalent, simple molecular; AlCl3 and SiCl4 with water; Al2O3 with acid and alkali.", "Beyond KICD (KICD lists oxygen, water, chlorine and dilute acids for Period 3, and not amphoterism, bonding or chlorides with water): not tested."),
 ("Beyond KICD: elements outside the KICD lists (rubidium, caesium, fluorine, strontium, barium, krypton, xenon, radon) and sodium peroxide", "L3, L8, L14, L20, L23", "Named as data points or exceptions.", "Beyond KICD: not tested."),
]

PROB = [
 "•  Lesson count. KICD: 'Periodicity (34 lessons)'. Unit: '34 lessons (25 double periods of 80 minutes and 9 single periods of 40 minutes = 59 periods × 40 minutes = 2360 minutes)'. The two agree on the count, and the teachers’ decision is to keep the 34-lesson split. The test refers to Lessons 1 to 34.",
 "•  Overlaps in the lesson plans (no item was built twice on the same activity; full quotes in Section 14). Lessons 9 and 11 both teach magnesium in cold water (Lesson 26 repeats it); Lessons 22 and 28 both run a conductivity circuit; Lessons 16 and 18 both bleach cloth with chlorine water.",
 "•  Safety wording. The chem_1_5 safety notes had cyclohexane removed (commit a3d7a9f9, 'Chemistry safe wording fixes … cyclohexane removed'). Lesson 19 now reads: 'No cyclohexane or hexane is used in this lesson (flammable and harmful); starch is enough to show free iodine.' The test uses no organic solvent and no halogen colour in a solvent. Left over in the unit: Lesson 19 knowledge (3) still lists colours 'in an organic solvent (bromine orange, iodine violet)', which the safety note says is not done. That knowledge item is not tested; the SoW owner should re-check it.",
 "•  The unit’s content is wider than KICD. KICD lists oxygen, chlorine, cold water, steam and dilute acids for Groups I and II, and oxygen, water, chlorine and dilute acids for Period 3. The unit adds flame colours and the electron explanation (Lessons 7, 14), silver nitrate tests (Lessons 5, 20), sodium peroxide (Lesson 3), rubidium and caesium (Lesson 8), amphoteric oxides (Lessons 27, 30), silicon as a semiconductor (Lesson 28), the chlorides of Period 3 with water (Lesson 31) and structure and bonding (Lesson 32). None is tested.",
 "•  Lesson 1 (unit focus text) describes sodium that 'explodes violently when dropped into a beaker of Lake Victoria water, skimming across the surface, fizzing furiously and igniting into an orange flame'. Lesson 4 says sodium 'melts to a ball and skims across the surface (sometimes with a yellow flame)'. The two accounts differ in violence; Q1 uses only 'skims across the surface and fizzes'.",
 "•  The unit’s anchoring phenomenon compares Period 3 reactivity with water (Na > Mg >> Al >> Ar) and the Group I trend. Only the Group I and Group II parts are tested (Q1, Q2); aluminium and water (Lesson 27) is not.",
 "•  The unit writes 'sulfur', 'sulfate' and 'sulfuric' in several lessons (for example Lessons 12 and 33) and 'sulphur' in others; KICD writes 'sulphur'. The test uses 'sulphur'.",
 "•  Lesson 33 labels its tables 'illustrative (approximate) values for this lesson, not measured results'. The Q7 radii come from that table; protons, shells and outer electrons are exact.",
 "•  Many ARES resource links in the unit are marked 'Related topic' (not an exact match). They were not used.",
 "•  KICD outcome e is an attitude and has no item. Twelve lessons (3, 5, 6, 7, 12, 13, 14, 17, 20, 27, 28, 31) have no line of their own (Section 11).",
]
ASSUME = [
 "•  Pretest and posttest are identical, and the test refers to Lesson 34 as the end of the unit (the unit’s count, the same as KICD’s).",
 "•  KICD numbering is used in all labels: 'KICD Sub-Strand 1.5 Periodicity'. The repository folder is SS1.5_Periodicity; the file names use the repository title.",
 "•  Permanent ID rule (coordination issue 23): the unit’s unitId ARES-U-FXSZEXTM is printed in the Teacher Guide header and in this log. It was read from META.unitId in generators/data/chem_1_5_data.js.",
 "•  The answer sheet follows the Pressure sheet format (as for the other sets). The keys are by line, so they carry over to a redesigned sheet.",
 "•  Pattern C was not built. The guide says 'include at least one calculation question (Pattern C) if KICD includes calculations'. KICD 1.5 has none (only 'balanced chemical equations' in a core competency, which are not a calculation). The template’s calculation slot (two lettered lines) was reused for the noble gas question (Q5, answer and reason). Q1c and Q2c quote ionisation energies as evidence to read, not to compute. The guide does not cover this case; the cautious choice was to leave the calculation out.",
 "•  34 lessons cannot all be tested with 31 lines. The KICD outcomes were chosen first (a, b, c, d), then the lessons that carry the unit’s central ideas (reactivity trends and their cause, bleaching, displacement, the full shell, the oxides, atomic size). What was left out is in Section 11. Balanced equations are not tested because the line cap and the swap-only layout left no room; the Atom’s calculation slot was used for the noble gases because Group VIII is named in KICD’s trends and uses.",
 "•  Lines on uses (1a iii, 3a iii, option 5b B) are light on purpose: KICD asks learners to 'outline' applications, and Lesson 34 holds the Final Explanation, which is the unit’s own summative task.",
 "•  First ionisation energies in Q1c and Q2c are the unit’s own values (Lessons 8 and 15), used as given: no learner has to recall them. The word 'ionisation energy' is KICD’s. Line 6a i tests conductivity only, not malleability or ductility, to keep Q6 to one situation.",
 "•  Q3 says the teacher makes the chlorine 'in the open air' in a small amount, as Lesson 17 does. No item asks learners to make chlorine or to try any reaction. Sodium and potassium are shown by the teacher or by video; Q1 says so in the situation (the officer drops the sodium).",
 "•  Q4 uses only dilute solutions made by the teacher, as Lesson 19 does. No organic solvent appears (see Section 14).",
 "•  Q5 gives the electron arrangement of argon (2, 8, 8) in the stem and does not ask learners to write it. Option 5a C ('a gas can never react with a metal') is false for the unit (chlorine, a gas, reacts with sodium).",
 "•  Q6 asks about the oxides of magnesium and sulphur only, not aluminium’s amphoteric oxide (beyond KICD) or silicon. 'Magnesium product' and 'sulphur product' are used in the stem so the words 'oxide' and 'basic' do not give the answer away before 6a and 6b.",
 "•  Q7 uses 'atoms', 'shells', 'protons' and 'outer electrons' only. The table gives five of the eight Period 3 atoms (sodium, magnesium, aluminium, phosphorus, chlorine); silicon, sulphur and argon are left out to keep the table short, and argon’s radius is the least reliable value. The anomalies in ionisation energy (aluminium and sulphur, Lesson 33) are therefore not in the data.",
 "•  Words outside KICD and the unit, used only in the situations: kanga, sufuria, bleaching powder, tube, foil, ribbon, universal indicator (in the unit), safe place. All other terms come from KICD or the unit.",
 "•  Kenyan places: Kisumu, Nakuru, Nyeri, Eldoret (and Lake Victoria). Names: Wambui, Njoki, Barasa, Chebet. Every name and place is used only as a label.",
 "•  KICD levels are given for the five bundle questions (1, 2, 3, 4, 6). Q5 and Q7 are points only; no level rule was invented for them. Overall cut-offs are the exemplar’s (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
]
INVENTED = [
 ("Q1c", "First ionisation energy: lithium 520, sodium 496, potassium 419 kJ/mol", "Not invented: the unit’s values (Lesson 8). Real values: 520, 496, 419 kJ/mol."),
 ("Q2c", "Magnesium 2189 kJ/mol for two electrons; sodium 496 kJ/mol for one", "Not invented: the unit’s values (Lesson 15). Hand check: 738 + 1451 = 2189 kJ/mol (first plus second ionisation energy of magnesium)."),
 ("Q5b", "Argon’s first ionisation energy is 'about three times' that of sodium", "The unit’s statement (Lesson 22; 1521 against 496 kJ/mol gives 3.07). No number is printed in the item."),
 ("Q4 stem", "Colours: chlorine water with bromide gives orange-brown; with iodide gives brown, then blue-black with starch; iodine with bromide gives no change", "The unit’s observations (Lessons 19 and 20). No number."),
 ("Q7 table (sample data)", "Sodium 11 protons, 3 shells, 1 outer electron, 186 pm. Magnesium 12, 3, 2, 160. Aluminium 13, 3, 3, 143. Phosphorus 15, 3, 5, 110. Chlorine 17, 3, 7, 99.", "Protons, shells and outer electrons are exact atomic facts. The radii are the approximate values on the unit’s Lesson 33 data card (186, 160, 143, 110, 99 pm), which the unit labels 'illustrative (approximate) values'. The trend (a steady fall) is real. The table is labelled 'sample data (approximate values)'. Check: every row has 3 shells; outer electrons equal the group number of each element in Period 3 (1, 2, 3, 5, 7)."),
]
CHECK = [
 ("Every question tests a KICD outcome; nothing beyond KICD is tested.", "Done. Every line is in the KICD lists (Section 2) and in a named lesson (Section 13). Nothing in Section 2's 'beyond KICD' rows is tested."),
 ("Every term used appears in the KICD design or the unit.", "Done, with the everyday words listed in Section 5."),
 ("28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.", "Done. 31 circled lines; one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34)."),
 ("Answer sheet fits on ONE A4 page.", "Checked by the checker script (converted to PDF)."),
 ("Correct answers spread across A–D (no letter above 40%).", "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5a, 5b, 6b, 6c, 7b): BADCADCBBACDB. Shares: A 3/13 = 23%, B 4/13 = 31%, C 3/13 = 23%, D 3/13 = 23%. The 'BEST' answers sit in different positions (1b B, 2b D, 3b A, 4b C, 5a B, 6b C). The correct option is not the longest in any lettered line (checked by script)."),
 ("True/False order varies between bundles.", "Done. Q1 F T T; Q2 T F T; Q3 F F T; Q4 T F F; Q6 T T F. Q7a: D A D."),
 ("Every wrong option has a misconception code.", "Done. Each wrong option and each False line has exactly one code in the key; none was left uncoded. Every code in the key is in the Teacher Guide code table and tally sheet."),
 ("All contexts Kenyan; British spelling; SI units; constants stated.", "Done. Kisumu, Nakuru, Nyeri, Eldoret; energies in kJ/mol and radii in pm. No constants are needed."),
 ("Every calculation re-worked by hand; every answer key entry double-checked.", "Done. No calculation is asked. Q2c: 738 + 1451 = 2189 kJ/mol. Q1c values (520, 496, 419) descend: 520 > 496 > 419. Q7 radii (186, 160, 143, 110, 99) fall steadily while protons (11, 12, 13, 15, 17) rise. Key entries re-read against the options by script."),
 ("Data tables realistic and labelled 'sample data'.", "Done (Q7b); see Section 6."),
 ("No item depends on a practice KICD advises against.", "Done. No unsafe experiment is described as a good idea. Sodium and potassium are shown by the teacher or video; chlorine is made by the teacher in the open air at very small scale; no organic solvent (cyclohexane) appears; nobody tastes or handles a chemical. KICD gives no safety limit for this sub-strand."),
 ("Build log lists all unit problems, assumptions and invented numbers.", "Done (Sections 4, 5, 6, 11 and 14)."),
]
JUDGE = [
 "•  Only 31 lines for 34 lessons. Twelve lessons have none (Section 11). Is the choice right, or should a line on reactions with acids (Lessons 6, 12) or on Group I with oxygen (Lesson 3) replace one of the lines on uses?",
 "•  Balanced equations are not tested, although KICD’s core competencies mention writing them for groups I, II and VII. Should the test carry one equation line (for example 4Na + O2 gives 2Na2O)? It would replace a line in Q5 or Q6.",
 "•  Q5 has no True/False lines (two steps only), so it has no KICD level. Is that acceptable, or should it be a full bundle with one of the other questions shortened?",
 "•  Q7 is a modest transfer: the radius table is built from the unit’s own Lesson 33 data. Should the transfer be a Period 2 or another group that the unit never taught?",
 "•  Lines on uses (1a iii, 3a iii, option 5b B) are the only check of outcome d. Is that enough?",
 "•  Q1c and Q2c print ionisation energy values from the unit. Do learners meet the unit ‘kJ/mol’ values, or should the lines say only 'falls' and 'rises'?",
 "•  Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes).",
]
NOTTESTED = [
 "Twelve lessons have no line of their own. The reason is the cap (31 lines) and, for seven of them, that the content is beyond KICD or repeats another lesson.",
 "•  Lesson 3 (Group I with oxygen), Lesson 5 (sodium with chlorine), Lesson 6 (Group I with dilute acids, by video only), Lesson 12 (Group II with acid), Lesson 13 (Group II chlorides and formulae): in KICD (reaction with oxygen, chlorine and dilute acids) but not tested, because Q1 and Q2 already use the same pattern (reactivity and its cause) on water, the same lesson-wide idea. Lesson 10 (burning magnesium) is used in Q6 (magnesium oxide). Balanced equations and formulae are not tested (Section 8).",
 "•  Lesson 7 (flame colours), Lesson 14 (Group II hydroxides, flame colours, tests for Mg2+), Lesson 20 (hydrogen halides, silver nitrate tests), Lesson 27 (aluminium and its oxide layer, amphoteric oxides), Lesson 31 (the chlorides of Period 3 with water): content beyond KICD, or not in KICD’s lists. Not tested.",
 "•  Lesson 17 (making chlorine): practical, on a very small scale in the open air. Not tested on paper. Lesson 28 (silicon): the properties of silicon are beyond KICD’s lists, and its conductivity circuit repeats Lesson 22.",
 "•  Not tested although KICD lists them: melting and boiling points (Lessons 8, 23, 32), electron affinity and electronegativity, ions and their size, ductility and malleability, the uses of Group II, iodine, helium, neon and silicon. The cap, and the choice to test the trends that the lessons use to explain reactivity (radius, ionisation energy), left no room.",
]
CODEPARA = [
 "M1 to M9 and SF are defined in the Teacher Guide (Section 5) with the unit lessons. The mapping of each code to its lessons and to the question lines that carry it is in data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_5_codes.json, for use when the lesson-deck checks for understanding are written.",
 "Codes were chosen from the unit’s own named ideas and from research-based common ideas on periodicity: neighbours behave alike; reactivity of Group VII follows the Group I rule; protons or electron count alone decide reactivity; dry chlorine bleaches; noble gases have no electrons; size and energy trends across a period; metal and non-metal oxides turned round; uses. M2 and M3 are separate because the unit teaches explanations by distance and shielding (Lessons 8, 21) and by 'the reverse of Group I' (Lesson 21) in different lessons.",
]
OVERLAP = [
 "•  L9 and L11 both teach magnesium in cold water. L9 knowledge (2): 'that magnesium reacts only very slowly with cold water, in sharp contrast with sodium'. L11 knowledge (2): 'magnesium reacts extremely slowly with cold water but burns in steam to give magnesium oxide and hydrogen'. L26 repeats it for the Period 3 comparison. Built once, in Q2 (2a ii, 2b, 2c); not built again on L11 or L26.",
 "•  L22 and L28 both run a conductivity circuit. L22 skills: 'carry out simple tests of electrical conductivity (a low-voltage circuit with dry cells and a bulb), malleability and ductility on samples of Mg, Al and non-metals'. L28 overview: 'test conductivity of aluminium foil, graphite, sand and glass with a simple circuit'. Built once, on L22 (line 6a i); silicon’s conduction is not tested.",
 "•  L16 and L18 both bleach cloth. L16 knowledge (2): 'that chlorine water bleaches coloured cloth, the first clue to its chemical behaviour'. L18 knowledge (3): 'dry chlorine does not bleach dry litmus or dry cloth; bleaching needs water'. Built once, in Q3, on the L18 idea (bleaching needs water); the kanga of L16 is only the situation.",
 "•  Safety record: the chem_1_5 safety notes had cyclohexane removed (commit a3d7a9f9). The test contains no organic solvent, no use of cyclohexane or hexane, no live Group I or Group II demonstration done by learners, and no step that asks learners to handle chlorine. Lesson 19 knowledge (3) still names the solvent colours; see Section 4.",
]

def codes_json():
    lines = {c: [] for c in CODES}
    for part, (cor, wrong) in KEY.items():
        for w in wrong:
            k, code = [x.strip() for x in w.split(":")]
            if part in ("1a", "2a", "3a", "4a", "6a", "7a"): lines[code].append(f"{part} {k}")
            else: lines[code].append(f"{part} {k}")
    out = []
    for c, (wording, where, short, lessonnums) in CODES.items():
        out.append({"id": c, "wording": wording, "short": short, "lessons": [f"L{n}" for n in lessonnums],
                    "where_unit_addresses_it": where, "question_lines": lines[c]})
    p = os.path.join(HERE, "prepost_v2_chem_1_5_codes.json")
    json.dump({"module": "chem_1_5", "unit": "Chemistry Periodicity", "unitId": UNIT_ID,
               "note": "For True/False and Agree/Disagree lines the code is carried by the WRONG answer (the line number, e.g. '1a i', is the statement); for lettered lines the code is carried by the wrong option (e.g. '1b A').",
               "codes": out}, open(p, "w"), indent=1, ensure_ascii=False)
    print("wrote", p)

if __name__ == "__main__": main()
