#!/usr/bin/env python3
"""Build Chemistry_Chemical_Bonding_v2 (chem_1_4, 13 lessons) from the finished Chemistry_The_Atom_v2 set by swapping ALL text in place (same method as prepost_v2_chem_1_5.py).
Template: Chemistry_The_Atom_v2 (7 questions: five bundles, one two-line item, one argument; 31 lines, 34 points; M1-M9 + SF).
The Atom's 'calc' code and row are dropped (KICD 1.4 has no calculation); its two-line calculation slot (Q5) becomes an answer-and-reason item on diamond and graphite.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_4.py   (from anywhere; needs python-docx from venv)
Also writes prepost_v2_chem_1_4_codes.json next to this script. The template set is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC, DST = R + "Chemistry_The_Atom_v2/", R + "Chemistry_Chemical_Bonding_v2/"
HERE = os.path.dirname(os.path.abspath(__file__))
UNIT_ID = "ARES-U-QFS7SY7H"

# ---------------------------------------------------------------- the questions
Q = {}
Q[1] = dict(
 head="Question 1.  Salt and Sugar in Water",
 stem="In a school laboratory in Kisumu, learners test four samples with a simple tester made of dry cells and a bulb: dry salt crystals, salt solution, dry sugar crystals and sugar solution. Only the salt solution makes the bulb light. The teacher tells the class that both salt and sugar dissolve in water. Nobody tastes any sample.",
 a_head="1a  Decide whether each statement is True or False.",
 a=["Dry salt crystals would make the bulb light if they were pressed firmly on the wires.",
    "Melted salt would make the bulb light.",
    "Sugar dissolves in water, but sugar solution does not make a bulb light."],
 b_head="1b  Which ONE explains BEST why salt solution lights the bulb but sugar solution does not?",
 b=["Salt solution has electrons that move through the water like a current in a wire, and sugar solution has none.",
    "Sugar is held together by ionic bonds that stay joined in water, so no charge is able to move about.",
    "Salt solution has ions that are free to move, but sugar solution has only uncharged molecules.",
    "Salt is made of molecules that each carry a charge, but sugar molecules carry no charge at all."],
 c_head="1c  Which reason BEST supports your answer to 1b?",
 c=["Dry salt does not light the bulb but salt solution does, so its ions can move only once dissolved.",
    "Salt and sugar are both white crystals that look alike, so they must behave alike in the tester when wet.",
    "Salt contains a metal, sodium, so the electrons in it are what carry the current once the salt is wet.",
    "Both salt and sugar dissolve in water, so the particles from both must carry charge in the same way."])
Q[2] = dict(
 head="Question 2.  A Clay Model of Salt",
 stem="For their class project, a group in Nakuru builds a 3-D model of a salt (sodium chloride) crystal from clay balls. Grey balls stand for sodium ions and green balls for chloride ions. Every ball touches balls of the other colour on all sides, in a repeating pattern. A sodium atom has 2, 8, 1 electrons. A chlorine atom has 2, 8, 7 electrons.",
 a_head="2a  Decide whether each statement is True or False.",
 a=["When sodium and chlorine join, a sodium atom gives its one outer electron to a chlorine atom.",
    "In the crystal, each sodium ion is joined only to the one chloride ion that took its electron.",
    "A chloride ion has 2, 8, 8 electrons, so its outer energy level is full."],
 b_head="2b  Which ONE explains BEST what holds the balls (ions) together in the real salt crystal?",
 b=["Each sodium atom shares one electron with a chlorine atom, so the balls are joined in shared pairs.",
    "Each sodium ion is joined to one chloride ion, and the pairs then rest side by side in the crystal.",
    "Sodium gains seven electrons to fill its outer energy level, and so it holds on to the chlorine atoms near it.",
    "Every ion is attracted by the oppositely charged ions all round it, in every direction."],
 c_head="2c  Which reason BEST supports your answer to 2b?",
 c=["A salt crystal bends without breaking, so its ions must slide past one another as the layers in a metal do.",
    "Salt has a very high melting point, so a lot of energy is needed to pull the ions apart from one another.",
    "Dry salt lights the tester bulb, so its ions must already be free to move around inside the crystal.",
    "The clay model has two colours of ball, so it must be an exact copy of the real salt crystal."])
Q[3] = dict(
 head="Question 3.  Ammonium in the Fertiliser",
 stem="A farmer in Kitale uses a fertiliser that contains ammonium ions, NH₄⁺. In class, learners draw dot-and-cross diagrams. In ammonia, NH₃, a nitrogen atom shares three pairs of electrons with three hydrogen atoms. An ammonium ion forms when an ammonia molecule joins a hydrogen ion, H⁺, which has no electron.",
 a_head="3a  Decide whether each statement is True or False.",
 a=["In a carbon dioxide molecule, carbon and each oxygen atom are joined by a single bond.",
    "In a water molecule, an oxygen atom gives away two electrons, one to each hydrogen atom.",
    "A dative covalent bond is still a shared pair of electrons between two atoms."],
 b_head="3b  Which ONE explains BEST how ammonia joins the hydrogen ion H⁺ to make NH₄⁺?",
 b=["The hydrogen ion and the nitrogen atom each give one electron to the new shared pair.",
    "The nitrogen atom donates a pair of electrons, so both electrons of the new shared pair come from nitrogen.",
    "The nitrogen atom gives one electron to the hydrogen ion, so the new bond is ionic and not shared.",
    "The lone pair stays on the nitrogen atom, and the hydrogen ion only sits near the molecule, not bonded to it."],
 c_head="3c  Which reason BEST supports your answer to 3b?",
 c=["A hydrogen ion H⁺ has one electron, so it can give that electron to the new bond that is formed.",
    "Nitrogen has five outer electrons, and all five are already used up in the three N–H bonds of ammonia.",
    "Ammonium fertiliser helps maize to grow well, so a strong bond must hold the ammonium ion together.",
    "In the diagram of ammonia, nitrogen has one unshared pair of dots, and H⁺ has no electron to give."])
Q[4] = dict(
 head="Question 4.  Water Boils at 100 °C",
 stem="A pot of water on a jiko in Mombasa boils at about 100 °C. Hydrogen sulphide, H₂S, has a bigger molecule than water but boils at about −60 °C. In a teacher demonstration (or a video), a few iodine crystals are warmed gently in a flask, and the solid turns straight into purple vapour.",
 a_head="4a  Decide whether each statement is True or False.",
 a=["Hydrogen bonds act between neighbouring water molecules.",
    "The forces between iodine molecules are weak, so iodine turns to vapour easily when it is warmed.",
    "When iodine turns to purple vapour, the bonds inside each I₂ molecule break."],
 b_head="4b  Which ONE explains BEST why water boils at a much higher temperature than hydrogen sulphide?",
 b=["Hydrogen bonds between water molecules are stronger than the forces between H₂S molecules.",
    "The covalent bonds inside a water molecule are stronger than those inside H₂S, so more energy is needed to break them apart.",
    "Water is ionic, so the strong ionic bonds between its ions must be broken before the water can boil and turn to steam.",
    "Lake Victoria holds a lot of water, so water needs a great deal more heat than other liquids before it will boil."],
 c_head="4c  Which reason BEST supports your answer to 4b?",
 c=["H₂S molecules are bigger than water molecules, so the forces between H₂S molecules must be stronger than in water.",
    "Iodine turns to vapour when it is warmed, so the bonds inside each iodine molecule must be weak and break easily.",
    "Water has small molecules but boils at 100 °C; H₂S has bigger ones but boils at −60 °C, so size is not the cause.",
    "Water is the most common liquid on Earth, so it must need more heat to boil than any of the other liquids."])
Q[5] = dict(
 head="Question 5.  Diamond and Graphite",
 stem="A jeweller in Nairobi scratches a ceramic tile with a diamond-tipped tool. The graphite of a pencil only leaves a grey mark on the tile. Both samples are pure carbon. When a tester is touched to each, the graphite lights the bulb and the diamond does not. In diamond, each carbon atom is joined to four others in a 3-D network. In graphite, each carbon atom is joined to three others in flat layers.",
 a_head="5a  Which ONE explains BEST why graphite lights the bulb but diamond does not?",
 a=["Graphite has some metal atoms mixed in with its carbon atoms, but diamond is made of pure carbon only.",
    "Graphite has ions that move along its layers to carry the current, but diamond has no ions at all in it.",
    "The carbon atoms in graphite are not bonded to one another, so their electrons are free to move about.",
    "Each carbon atom in graphite has one outer electron free to move along the layer; diamond has none."],
 b_head="5b  Which reason BEST supports your answer to 5a?",
 b=["Both samples are pure carbon, so the difference must come from how their carbon atoms are bonded.",
    "Diamond is clear and graphite is grey, so the grey colour is what lets the graphite carry a current.",
    "Diamond is much harder than graphite, so the two samples must be made of different kinds of atom.",
    "Diamond cuts ceramic tile, so it must conduct heat and electricity better than graphite does."])
Q[6] = dict(
 head="Question 6.  Aluminium Foil and Sufuria",
 stem="A vendor in Eldoret wraps nyama choma in aluminium foil and cooks stew in an aluminium sufuria. The foil bends and rolls without breaking, and both the foil and the sufuria conduct electricity and heat. The class watches a simulation that shows aluminium as positive ions in a ‘sea’ of moving electrons.",
 a_head="6a  Decide whether each statement is True or False.",
 a=["The outer electrons of aluminium atoms are free to move between the positive ions.",
    "When the foil is bent, the bonds between its atoms break, so the metal shatters like a salt crystal.",
    "Aluminium makes a good cooking pot because it conducts heat well."],
 b_head="6b  Which ONE explains BEST why aluminium foil can be bent without breaking?",
 b=["Its atoms are joined by shared pairs in fixed directions, which lets the foil bend like a piece of rubber.",
    "The ions and the electron sea attract in all directions, so layers slide and the bonding stays.",
    "Its positive and negative ions attract in a lattice, and the ions swap places whenever the foil is bent.",
    "Foil is very thin, so any solid that is made thin enough can be bent without breaking at all."],
 c_head="6c  Which reason BEST supports your answer to 6b?",
 c=["Aluminium conducts because its positive ions travel along the foil from one end to the other.",
    "Aluminium foil is cheap and shiny, so it is easy for its layers to slide past one another.",
    "Aluminium conducts as a solid, so free electrons are present, and they hold the ions as layers move.",
    "Aluminium has a high melting point, so it must be made of ions, like salt, with ions of both charges."])
Q[7] = dict(
 head="Question 7.  What Is Solid X?",
 stem="At a school in Kericho, three learners test an unknown white solid, X, and compare it with four known solids. The teacher says that X is one of the four kinds of structure the class has studied: giant ionic, simple molecular, giant covalent or giant metallic. The learners give their ideas.",
 claims=["Wafula: “X is a giant metallic structure, because X conducts electricity when it is dissolved.”",
         "Akinyi: “X is a giant ionic compound, because it dissolves, does not conduct as a solid, conducts when dissolved and has a high melting point.”",
         "Kiprono: “X is a simple molecular substance, because it dissolves in water, like sugar.”"],
 a_head="7a  Do you Agree or Disagree with each learner?",
 names=["Wafula", "Akinyi", "Kiprono"],
 b_head="7b  The table shows sample data from the tests. Which claim do the data support BEST?",
 table=[["Solid", "Dissolves in water?", "Conducts as a solid?", "Conducts in solution?", "Melting point (°C)"],
        ["salt (sodium chloride)", "yes", "no", "yes", "801"], ["sugar", "yes", "no", "no", "186"], ["aluminium", "no", "yes", "—", "660"],
        ["sand (silicon dioxide)", "no", "no", "—", "about 1700"], ["X", "yes", "no", "yes", "770"]],
 b=["Wafula’s claim", "Akinyi’s claim", "Kiprono’s claim"],
 c_head="7c  On your answer sheet: (i) Explain how the data support the claim you chose. (ii) Name ONE more piece of evidence you would collect to test that claim.")

# key: part -> (correct, [wrong: code])
KEY = {
 "1a": ("i F   ii T   iii T", ["i: M1", "ii: M1", "iii: M1"]),
 "1b": ("C", ["A: M1", "B: M4", "D: M2"]),
 "1c": ("A", ["B: SF", "C: M1", "D: M1"]),
 "2a": ("i T   ii F   iii T", ["i: M4", "ii: M2", "iii: M3"]),
 "2b": ("D", ["A: M4", "B: M2", "C: M3"]),
 "2c": ("B", ["A: M7", "C: M1", "D: M9"]),
 "3a": ("i F   ii F   iii T", ["i: M4", "ii: M4", "iii: M5"]),
 "3b": ("B", ["A: M5", "C: M4", "D: M5"]),
 "3c": ("D", ["A: M3", "B: M3", "C: SF"]),
 "4a": ("i T   ii T   iii F", ["i: M6", "ii: M6", "iii: M6"]),
 "4b": ("A", ["B: M6", "C: M4", "D: SF"]),
 "4c": ("C", ["A: M6", "B: M6", "D: SF"]),
 "5a": ("D", ["A: M8", "B: M1", "C: M8"]),
 "5b": ("A", ["B: SF", "C: M8", "D: M9"]),
 "6a": ("i T   ii F   iii T", ["i: M7", "ii: M7", "iii: M9"]),
 "6b": ("B", ["A: M7", "C: M7", "D: SF"]),
 "6c": ("C", ["A: M7", "B: SF", "D: M7"]),
 "7a": ("i Disagree   ii Agree   iii Disagree", ["i: M1", "ii: M2", "iii: M4"]),
 "7b": ("B", ["A: M1", "C: M4"]),
}
CODES = {
 "M1": ("Gets electrical conduction wrong: thinks dry salt conducts, that melted salt does not, that dissolving alone makes a substance conduct, or that electrons (or ions in graphite) carry the current in the wrong place.",
        "Ionic compounds conduct only when dissolved or melted (L3, L8, L9); sugar solution does not conduct (L8, L9); graphite’s free electron against diamond (L9).",
        "Conduction wrong (solid, dissolving, electrons or ions)", [3, 8, 9]),
 "M2": ("Thinks an ionic compound is made of separate molecules, or of ions joined one to one in pairs, and does not see the giant lattice in which every ion is attracted by the ions around it.",
        "The giant ionic structure of sodium chloride (L3); the lattice model built in the project (L12, L13); structure and properties of the ionic solid (L8, L9).",
        "Ionic compound seen as molecules or pairs", [3, 9, 12, 13]),
 "M3": ("Gets valence electrons or the octet rule wrong: thinks an atom gains many electrons to reach eight, counts the wrong number of outer electrons, or thinks the hydrogen ion H⁺ has an electron to share.",
        "Valence electrons, the octet and duplet rule (L2); ions with full outer levels (L3); lone pairs and shared pairs (L4).",
        "Valence electrons or octet rule wrong", [2, 3, 4]),
 "M4": ("Mixes up ionic and covalent bonding: thinks ionic bonds share electrons, that covalent molecules give away electrons or are made of ions, or gets the number of shared pairs in a double or triple bond wrong.",
        "Electron transfer against sharing (L3, L4); single, double and triple bonds in covalent molecules (L4); sugar against salt (L8, L9).",
        "Ionic and covalent bonding mixed up", [3, 4, 8, 9]),
 "M5": ("Gets the dative covalent bond wrong: thinks each atom gives one electron to it, or that it is not a real shared pair.",
        "Dative bonds in NH₄⁺ and H₃O⁺ (L4).",
        "Dative bond wrong", [4]),
 "M6": ("Gets the forces between molecules wrong: thinks boiling or sublimation breaks the bonds inside the molecules, that hydrogen bonds are bonds inside a molecule, or that bigger molecules always boil at higher temperatures.",
        "Hydrogen bonds and the boiling point of water; Van der Waals forces and iodine; forces between graphite layers (L5).",
        "Forces between molecules wrong", [5, 9]),
 "M7": ("Gets metallic bonding wrong: thinks metal ions travel to carry the current, that the bonds break when a metal bends, that a metal is held by ionic or shared-pair bonds, or applies the sliding layers of a metal to salt.",
        "The sea of delocalised electrons, conductivity, ductility and malleability (L6); metal against salt in the properties investigation (L8, L9).",
        "Metallic bonding wrong", [3, 6, 8, 9]),
 "M8": ("Explains the diamond and graphite puzzle wrongly: thinks they differ because they contain different atoms (a metal in graphite, or different kinds of carbon), or that the carbon atoms of graphite are not bonded.",
        "Diamond and graphite are both pure carbon and differ in how the atoms are bonded (L1, L4, L9, L13).",
        "Carbon puzzle explained wrongly", [1, 4, 9, 13]),
 "M9": ("Matches a use or a model to the wrong idea: thinks a use follows from a property the substance does not have (diamond cuts, so it conducts best), or thinks a model or simulation is an exact copy of the real structure.",
        "Properties and uses of diamond, graphite, salt, aluminium and sand (L10); every model is a simplification (L11, L12).",
        "Use or model misjudged", [10, 11, 12]),
 "SF": ("Does not link the idea to the phenomenon (an idea unrelated to the situation).",
        "The driving question and the Final Explanation (L1, L13).",
        "Does not link the idea to the situation", [1, 13]),
}

# ---------------------------------------------------------------- generic helpers
def S(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)
class Doc:
    def __init__(s, path):
        s.d = docx.Document(path); s.E = list(s.d.element.body)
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
def out(kind): return DST + os.path.basename(path(kind)).replace("The_Atom", "Chemical_Bonding")

def option_list(q, L):
    d = Q[q]
    if q == 5: return d["a"] if L == "a" else d["b"]
    if q == 7 and L == "b": return d["b"]
    return d[L]

def check_options():
    """the correct letter in KEY must be the one the text of the correct option sits at (author's own list below)"""
    CORRECT_TEXT = {  # part -> start of the correct option text
     "1b": "Salt solution has ions", "1c": "Dry salt does not light", "2b": "Every ion is attracted", "2c": "Salt has a very high",
     "3b": "The nitrogen atom donates", "3c": "In the diagram of ammonia", "4b": "Hydrogen bonds between water",
     "4c": "Water has small molecules", "5a": "Each carbon atom in graphite", "5b": "Both samples are pure carbon",
     "6b": "The ions and the electron sea", "6c": "Aluminium conducts as a solid", "7b": "Akinyi"}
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
    # every code is used, and each code string is a known code
    used = {w.split(":")[1].strip() for p, (c, wr) in KEY.items() for w in wr}
    assert used == set(CODES), (used ^ set(CODES))
    return cnt

# ---------------------------------------------------------------- QUESTION BOOKLET (indices = body order of the template)
def booklet():
    d = Doc(path("QuestionBooklet"))
    d.P(0, "Chemical Bonding: Unit Test")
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
    d.footer("The Atom", "Chemical Bonding")
    d.save(out("QuestionBooklet"))

def answersheet():
    d = Doc(path("AnswerSheet"))
    d.P(0, "ANSWER SHEET  ·  Chemical Bonding (Chemistry Grade 10)")
    d.save(out("AnswerSheet"))

# ---------------------------------------------------------------- TEACHER GUIDE
NOTES = {
 1: ("Whether learners can use bond type to explain what a bulb shows: salt (a giant ionic compound) conducts when dissolved or melted, because its ions are then free to move, but not as a dry solid, and sugar (a simple molecular compound) dissolves but does not conduct, because it has no ions. This is the unit’s Salt-and-Sugar supporting phenomenon.",
     "Learners may think dry salt conducts, or that melted salt does not, or that anything that dissolves conducts (M1). Some think the current in a solution is carried by electrons, or that sugar is held by ionic bonds (M1, M4). Some think salt is made of charged molecules (M2).",
     "Lesson 3 (the giant ionic structure and its properties), Lesson 8 (the conductivity stations: salt and sugar solid and dissolved) and Lesson 9 (explaining why ionic compounds conduct only when dissolved or molten). Ask: 'Are the ions free to move in the dry crystal? In the solution? In the sugar solution, what could carry charge?'"),
 2: ("Whether learners can describe how an ionic bond forms (a sodium atom gives its one outer electron to a chlorine atom; the chloride ion then has 2, 8, 8) and see that a salt crystal is a giant lattice in which every ion is attracted by the oppositely charged ions all round it. The clay model is the project of Lessons 12 and 13; the item also asks learners to remember that a model is a picture and not an exact copy (option 2c D).",
     "Learners may think the bond is a shared pair (M4), that each ion has one partner and the crystal is made of NaCl pairs (M2), or that sodium gains seven electrons (M3). Some borrow the sliding layers of a metal for a salt crystal (M7), or think dry salt conducts (M1).",
     "Lesson 2 (valence electrons and the octet rule), Lesson 3 (electron transfer, ions and the giant ionic lattice) and Lessons 12 and 13 (building and presenting the NaCl model, and what each model leaves out). Ask: 'How many electrons does sodium give away? How many ions touch one chloride ion in the model?'"),
 3: ("Whether learners can describe covalent bonds as shared pairs (single, double and triple bonds), see that a water molecule is made by sharing and not by giving away electrons, and explain how a dative covalent bond forms: one atom donates both electrons of the shared pair, as nitrogen does when ammonia joins H⁺ in the ammonium ion. A dative bond is still a shared pair.",
     "Learners may think a covalent bond gives electrons away (M4), or count a single bond for carbon dioxide (M4). Some think each atom gives one electron to a dative bond, or that the bond is not a real bond (M5). Some count the outer electrons of nitrogen wrongly, or think H⁺ has an electron (M3).",
     "Lesson 4 (covalent and dative covalent bonding: dot-and-cross diagrams for H₂O, CO₂, NH₃, NH₄⁺, H₃O⁺) and Lesson 2 (valence electrons). Ask: 'How many electrons does a hydrogen ion have? So where must both electrons of the new pair come from?'"),
 4: ("Whether learners know that hydrogen bonds act between water molecules and are why water boils at 100 °C although the bigger H₂S boils at −60 °C, and that the weak Van der Waals forces between iodine molecules explain why iodine turns to vapour easily. In both cases the forces BETWEEN molecules are overcome, not the bonds inside the molecules. The iodine demonstration is done by the teacher or on video only.",
     "Many learners think boiling or turning to vapour breaks the covalent bonds inside the molecules, or that hydrogen bonds are bonds inside the molecule, or that bigger molecules always boil higher (M6). Some think water is ionic (M4). Some give a reason that does not use the data (SF).",
     "Lesson 5 (hydrogen bonding and Van der Waals forces: the boiling points of H₂O, H₂S, H₂Se and H₂Te, and the iodine demonstration). Ask: 'When water boils, is it still H₂O in the steam? So which attractions were overcome?'"),
 5: ("Whether learners can use the unit’s own puzzle, the Carbon Paradox: diamond and graphite are both pure carbon, yet graphite conducts and diamond does not, because the carbon atoms are bonded differently. In graphite each atom is joined to three others and has one electron free to move along the layer; in diamond all four outer electrons are in bonds. It has no True/False lines: two steps only, the answer and the reason.",
     "Learners may think graphite contains a metal or that the two differ in atoms (M8), that graphite atoms are not bonded (M8), or that ions carry the current in graphite (M1). Some think the colour decides the conductivity (SF), or say a use shows a property the sample does not have (M9: diamond cuts, so it conducts best).",
     "Lesson 1 (the Carbon Paradox demonstration), Lesson 4 (graphite’s three bonds per carbon atom and one delocalised electron), Lesson 9 (graphite as the giant covalent structure that conducts) and Lesson 13 (the return to diamond and graphite). Lesson 10 for the uses. Ask: 'Do diamond and graphite have the same atoms? What differs? How many bonds does each carbon atom make?'"),
 6: ("Whether learners can explain, with the sea-of-electrons model, why aluminium conducts and why foil bends without breaking (the attraction between the ions and the electrons acts in all directions, so the layers slide and the bonding stays), and why aluminium is a good choice for cooking pots (it conducts heat well). The simulation line tests that a simulation is a model, not a copy.",
     "Learners may think the positive ions move to carry the current, that the bonds break when a metal bends, or that a metal is held by ionic or shared-pair bonds (M7). Some do not link the use to the property (M9). Some give a reason about price or thinness (SF).",
     "Lesson 6 (metallic bonding: aluminium foil, copper wire, iron nails), Lesson 10 (resultant structures and uses: aluminium in cookware and construction) and Lesson 11 (what the simulations show and leave out). Ask: 'What moves when a current flows in a metal? What happens to the layers when you bend the foil?'"),
 7: ("Whether learners can use data to decide the structure of an unknown solid: X dissolves, does not conduct as a solid, conducts in solution and has a high melting point (770 °C), so it matches salt, a giant ionic compound. Sugar, aluminium and sand are the references. The table is sample data (see Build Log, Section 6).",
     "Many learners think a substance that conducts in solution must be a metal (M1), or that anything that dissolves like sugar is simple molecular (M4). Some do not see the ionic pattern in the data and disagree with the correct claim (M2). Some ignore the table and answer from the first idea they have.",
     "Lessons 7, 8 and 9 (predict, test and explain the properties of salt, sugar, sand and aluminium: the physical properties investigation) and Lesson 13 (the unit comparison table). Ask: 'Which known solid does X match in every column? What does sugar do in solution that X does not?'"),
}
TITLES = {1: "Salt and Sugar in Water", 2: "A Clay Model of Salt", 3: "Ammonium in the Fertiliser",
          4: "Water Boils at 100 °C", 5: "Diamond and Graphite", 6: "Aluminium Foil and Sufuria",
          7: "What Is Solid X?"}
OUTCOMES = {
 1: ("b) the relationship between bond type and physical properties (solubility and electrical conductivity of a giant ionic and a simple molecular compound)", "L3, L8, L9 (L7)"),
 2: ("a) illustrate bond types (the ionic bond; valence electrons and the octet rule); c) resultant structures (the giant ionic lattice; the NaCl project model)", "L2, L3, L12 (L11, L13)"),
 3: ("a) illustrate bond types (covalent and dative covalent bonds; Lewis (dot-and-cross) diagrams)", "L2, L4"),
 4: ("a) illustrate bond types (hydrogen bond and Van der Waals forces); b) boiling point and bond type", "L5"),
 5: ("b) the relationship between bond types and physical properties (diamond, graphite: hardness, conductivity); c) bond type and structure related to uses (diamond for cutting)", "L1, L4, L9 (L10, L13)"),
 6: ("a) illustrate bond types (metallic bonding); b) properties of a metal (conductivity, bending); c) uses of aluminium", "L6, L10 (L11)"),
 7: ("b) the relationship between bond types and physical properties of giant ionic, simple molecular, giant covalent and giant metallic structures, from data", "L7, L8, L9 (L13)"),
}
POINTS = [("1  " + TITLES[1], "1a: 1 per line (3);  1b: 1;  1c: 1", "5"), ("2  " + TITLES[2], "2a: 1 per line (3);  2b: 1;  2c: 1", "5"),
          ("3  " + TITLES[3], "3a: 1 per line (3);  3b: 1;  3c: 1", "5"), ("4  " + TITLES[4], "4a: 1 per line (3);  4b: 1;  4c: 1", "5"),
          ("5  " + TITLES[5], "5a: 1;  5b: 1", "2"), ("6  " + TITLES[6], "6a: 1 per line (3);  6b: 1;  6c: 1", "5"),
          ("7  " + TITLES[7], "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7")]

def teacherguide():
    d = Doc(path("TeacherGuide"))
    d.P(1, "Teacher Guide: Chemical Bonding Pre/Post Assessment")
    d.P(2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.4 Chemical Bonding  ·  Use with the Question Booklet and Answer Sheet")
    d.P(3, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)")
    d.P(6, "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 13. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.")
    d.P(11, "Posttest: one session AFTER Lesson 13. It does not replace the Final Explanation, which is the unit’s summative task.")
    d.P(14, "Not tested on paper: the hands-on and digital work (the diamond and graphite demonstration, the conductivity tester, the iodine demonstration, the physical properties investigation stations, building the 3-D models with clay and bottle tops, the simulations and the presentations). Assess these by observation during the lessons. The paper items test the reasoning behind them. Never ask learners to try any of these tests with food, with iodine or with a battery to check an answer.")
    d.P(15, "Learners do not need a calculator. The test has no calculation: KICD does not ask learners to calculate in this sub-strand. The only numbers are the boiling points in Question 4, the electron arrangements in Questions 2 and 3, and the melting points in the Question 7 table.")
    d.P(16, "Items test only ideas that are in the KICD design and were taught in a named lesson; the lesson plans are the reference. The unit also teaches lattice energy (Lesson 3), London dispersion forces and dipole-dipole forces by name (Lesson 5), and bond angles and coordination numbers (Lesson 12). KICD does not list these, so they are not tested. The unit has 13 lessons (KICD suggests 26), so 31 circled lines cover the ideas that carry the unit and not every activity; the Build Log (Section 11) gives what is left out. Question 7 reads sample data: the melting points of salt, sugar, aluminium and sand are published values, and the values for X are invented (Build Log, Section 6). The situations (a school conductivity tester, the clay model, the fertiliser, the jiko, the foil) are used only as the situation.")
    d.P(22, "Question 5 has two steps only (the answer, then the reason) and no True/False lines. Question 7 is an argument from data, with Agree/Disagree, one choice from the data, and one short written answer.")
    d.rows(24, [(f"{n}  {TITLES[n]}", OUTCOMES[n][0], OUTCOMES[n][1]) for n in range(1, 8)])
    d.cell(24, 0, 1, "KICD Sub-Strand 1.4 learning outcome")
    d.P(26, "Outcome d is an attitude (“appreciate the uses of different substances based on their bond types and structures”). It is not scored. Lessons 1, 7 and 11 to 13 are not tested on their own activities: Lesson 1 is carried by Question 5, Lesson 7 shares Question 7 with Lessons 8 and 9, and Lessons 11 to 13 share a line in Questions 2 and 6 and the final consolidation in Questions 5 and 7. Lesson 10 (uses) is carried by lines 6a iii, 5b D and 2c D. See the Build Log, Section 13, for the lesson-by-lesson map.")
    for n, (pi, ti) in enumerate([(28, 29), (30, 31), (32, 33), (34, 35), (36, 37), (38, 39), (40, 41)], 1):
        d.P(pi, f"Question {n}.  {TITLES[n]}")
        for r in range(3): d.cell(ti, r, 1, NOTES[n][r])
    # answer key
    rows = []
    for part in ["1a", "1b", "1c", "2a", "2b", "2c", "3a", "3b", "3c", "4a", "4b", "4c", "5a", "5b", "6a", "6b", "6c", "7a", "7b"]:
        cor, wrong = KEY[part]; rows.append((part, cor, "   ".join(wrong)))
    rows.append(("7c", "Written: see Section 7", "—"))
    d.rows(44, rows)
    d.P(46, "Notes on the key: in 1a, all three lines carry M1 because each is a way of getting conduction wrong (dry salt, melted salt, dissolving). In 2a, a learner who marks i False thinks the bond is shared (M4), one who marks ii True sees pairs and not a lattice (M2), and one who marks iii False has the electron count of the chloride ion wrong (M3). In 3a, lines i and ii carry M4 (covalent bonds counted or described as transfer) and line iii carries M5. In 4a, all three lines are about the forces between molecules and the bonds inside them (M6). In 6a, a learner who marks iii False does not link the use to the property (M9). In 7a, the correct claim is Akinyi’s; a learner who agrees with Wafula shows M1, one who disagrees with Akinyi shows M2, and one who agrees with Kiprono shows M4.")
    # codes
    codes = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "SF"]
    d.rows(50, [(c, CODES[c][0], CODES[c][1]) for c in codes])
    d.rows(53, [(c, CODES[c][2], "") for c in codes])
    d.P(55, "Questions 1, 2, 3, 4 and 6 can each be placed on the four KICD levels using only the circled answers. You do not need to read any writing.")
    d.cell(56, 4, 1, "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: salt conducts when dry; covalent bonds give electrons away; boiling breaks the bonds inside molecules; diamond and graphite are different atoms).")
    d.P(58, "Question 5 (answer and reason only) and Question 7 (argument) are scored by points only and are not given a level. On the pretest, expect most learners at Approaches or Below. Meets Expectations is the goal for the end of the unit. Record each learner’s level per question on both tests so growth can be compared.")
    d.rows(61, POINTS + [("Total", "", "34")])
    d.P(62, "Question 7c rubric (3 points)")
    d.cell(63, 1, 1, "Uses at least one comparison from the table. For example: X dissolves, does not conduct as a solid and conducts in solution, as salt does; X has a high melting point (770 °C), as salt does (801 °C), and sugar melts much lower (186 °C); aluminium conducts as a solid, but X does not.")
    d.cell(63, 2, 1, "X is a giant ionic compound (Akinyi is right): it dissolves, conducts only in solution and has a high melting point, which matches salt. Do not give this point for a conclusion that X is a metal or a simple molecular substance.")
    d.cell(63, 3, 1, "For example: test whether melted X conducts (it should); check that the solution of X conducts only when the solid has dissolved; compare its melting point with more known solids; test whether the solid is brittle and cracks when struck. Not valid: the colour or the taste of X, or asking a friend.")
    d.P(64, "A learner who chose Wafula or Kiprono can still earn the evidence point if the evidence would genuinely test a claim.")
    d.footer("The Atom", "Chemical Bonding")
    d.save(out("TeacherGuide"))

# ---------------------------------------------------------------- BUILD LOG
LESSONS = None
def lessons():
    global LESSONS
    if LESSONS is None:
        import subprocess
        js = f"const m=require('{ROOT}generators/data/chem_1_4_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
        LESSONS = json.loads(subprocess.check_output(["node", "-e", js]))
    return LESSONS

COVER = {
 1: "Q5 (all of it: the Carbon Paradox, diamond and graphite; M1, M8, M9, SF). The scratch test and the tester are only the situation.",
 2: "Q2 2a iii, 2b C (M3) and Q3 3c A, 3c B (M3); the electron arrangements in the Q2 and Q3 stems.",
 3: "Q1 1a i, 1a ii, 1b, 1c (M1, M2, M4, SF) and Q2 2a i, 2a ii, 2b, 2c B (M4, M2, M3).",
 4: "Q3 3a, 3b, 3c (covalent and dative bonds; M4, M5, M3, SF) and Q5 stem (graphite three bonds, diamond four).",
 5: "Q4 4a, 4b, 4c (hydrogen bonds and Van der Waals forces; M6, M4, SF).",
 6: "Q6 6a i, 6a ii, 6b, 6c (metallic bonding; M7, SF).",
 7: "Q7 (predict the bond type from the properties; shared with Lessons 8 and 9) and Q1.",
 8: "Q1 1a, 1b, 1c (conductivity of salt and sugar, solid and dissolved), Q7 7a, 7b, 7c (data; M1, M2, M4).",
 9: "Q5 5a, 5b (graphite as the giant covalent structure that conducts; M1, M8), Q1 1b, 1c and Q7 7c (explain the properties).",
 10: "Q6 6a iii (aluminium cooking pots; M9), Q5 5b D (diamond cuts tile; M9) and the Q6 stem (foil and sufuria). Shared with Lessons 11 to 13.",
 11: "Q2 2c D and Q6 stem (a model or a simulation is not an exact copy; M9). Shared with Lessons 12 and 13.",
 12: "Q2 stem and 2c D (the clay model of the salt crystal; M9, M2). Project lesson; practical skills are not tested on paper.",
 13: "Q5 5a, 5b and Q7 (the bond type, structure, property and use chain; the return to diamond and graphite). Shared with Lessons 11 and 12.",
}

def main():
    cnt = check_options(); print("answer letters", dict(cnt))
    os.makedirs(DST, exist_ok=True)
    booklet(); answersheet(); teacherguide(); buildlog_all()
    codes_json()

def buildlog_all():
    d = Doc(path("BuildLog"))
    E = d.E  # template element list (stable references)
    def Pp(i, text): S(Paragraph(E[i], d.d._body), text)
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
    Pp(1, "Build Log: Chemical Bonding Pre/Post Assessment (v2)")
    Pp(2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.4 Chemical Bonding  ·  Built by Claude (P1), 8 December 2026")
    Pp(3, f"Unit ID (META.unitId in chem_1_4_data.js): {UNIT_ID}")
    files = [
     ("Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (version 2.0, approved 3 December 2026). Followed as written, with one difference: no calculation question, because KICD gives no calculation in this sub-strand (Section 5)."),
     ("Unit (lesson sequence)", "generators/data/chem_1_4_data.js (the source of truth; read on 8 December 2026) and the matching data/outputs/v2/Chemistry/SS1.4_Chemical_Bonding/Chemistry_Chemical_Bonding_CBE_LessonSequence.docx. 13 lessons, numbered 1 to 13 (11 double periods and 2 single periods: Lessons 9 and 13); META.unitId as above. The unit’s own title line reads 'Sub-Strand 1.4 (13 Lessons)'. The Chemistry teachers decided on 8 December 2026 that no new lesson is added, so the unit stays at 13 lessons and the test refers to Lessons 1 to 13. No file starting 'Codex_' and no Archive folder was used. The quiz file and the Final Explanation were not used. The earlier hold on this set (hold_no_prepost_codes) is released."),
     ("KICD", "data/raw/curriculum_pdfs/Grade10_Chemistry_CBE_Curriculum.pdf, Strand 1.0 Inorganic Chemistry, Sub-Strand 1.4 Chemical Bonding (26 lessons), read as text with pdftotext. KICD gives no 'include', 'exclude' or 'omit' limits for this sub-strand."),
     ("Template (this set)", "data/pre_post_assessments/Chemistry_The_Atom_v2/ (the finished Chemistry set with seven questions, five three-part bundles, one two-line item, one argument item, 31 lines, 34 points, nine codes plus SF), the same template as Chemistry_Periodicity_v2. All text was swapped in place by data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_4.py; the Atom’s calculation code and its calculation slot were not kept (Section 5). No question was copied, and no item of the Atom, Periodic Table or Periodicity sets was reused."),
     ("Earlier sets", "data/cfu_pilot_2026-12-06/audit/_chem_no_set.md and the manifest listed chem_1_4 as having no pre/post set (status hold_no_prepost_codes); this is a new build. The deck checks for understanding (CFUs) for this unit are not built yet."),
     ("Number check", "No calculation is asked. The numbers quoted in the items (boiling points, electron arrangements, melting points) were checked against the unit’s own text or published values and re-added by hand (Sections 6 and 7)."),
    ]
    rws(5, files)
    rws(7, COV_ROWS)
    Pp(9, "Nine misconception codes (M1 to M9) plus SF. There is no 'calc' code: KICD gives no calculation for this sub-strand, and the template’s calculation slot became the diamond and graphite item (Q5). The codes are listed with the unit lessons in the Teacher Guide, Section 5, and in prepost_v2_chem_1_4_codes.json. The unit’s own named ideas are followed: the Carbon Paradox (Lesson 1, M8), electron transfer against sharing (Lessons 3 and 4, M4), ions free to move only when dissolved or molten (Lessons 8 and 9, M1) and the sea of electrons (Lesson 6, M7).")
    Pp(10, "Seven questions: 1 Salt and Sugar in Water (b), 2 A Clay Model of Salt (a, c), 3 Ammonium in the Fertiliser (a), 4 Water Boils at 100 °C (a, b), 5 Diamond and Graphite (b, c), 6 Aluminium Foil and Sufuria (a, b, c), 7 What Is Solid X? (b, the argument item). Pattern A for Q1, Q2, Q3, Q4 and Q6; a two-step item (answer and reason, no True/False) for Q5; Pattern B once (Q7); Pattern C is not used (no calculation in KICD 1.4).")
    Pp(11, "The anchoring phenomenon (the Carbon Paradox: diamond and graphite) is used in Q5. Supporting phenomena used: the salt-and-sugar conductivity puzzle (Q1), water’s high boiling point and iodine (Q4), and aluminium foil (Q6). Transfer situation: Q7 asks learners to decide the structure of an unknown solid X from a five-row table of four known solids and X (the unit’s four structure types; the unknown and its data are new), and Q3 uses ammonium as a fertiliser ion on a Kitale farm. This is a modest transfer; see Section 8.")
    blk(13, 23, PROB)
    blk(24, 40, ASSUME)
    rws(41, INVENTED)
    Pp(42, "No other number or data set was invented. There are no constants to state: the boiling points and melting points are read, not used in a calculation.")
    rws(44, CHECK)
    blk(46, 53, JUDGE)
    Pp(54, "Built: Chemistry KICD Sub-Strand 1.4 Chemical Bonding (this set). Skipped: all other units. Mathematics is not covered by this guide. The set is a draft for teacher review and sign-off; it has not been uploaded to Drive.")
    L = lessons()
    rws(57, [(str(k), lid, title) for k, (lid, title) in enumerate(L, 1)])
    Pp(58, "11  Not tested, and why (13 lessons, 31 lines)")
    blk(59, 63, NOTTESTED)
    Pp(63, "12  Misconception codes and where the unit addresses them")
    blk(64, 66, CODEPARA)
    Pp(66, "13  Lesson coverage (by permanent lessonId)")
    rws(67, [(str(k), lid, COVER[k]) for k, (lid, title) in enumerate(L, 1)])
    Pp(68, "Weakest links: Lesson 7 (setup and prediction) and the project lessons 11 to 13 have no line of their own; they share lines with Lessons 8 to 10. Lessons 1 and 5 each have one question. If lessons are added or renumbered, re-check the lesson numbers in the Teacher Guide and Section 10.")
    Pp(69, "14  Overlaps in the lesson plans, and the safety record")
    blk(70, 74, OVERLAP)
    d.footer("The Atom", "Chemical Bonding")
    d.save(out("BuildLog"))

# ---- build log content
COV_ROWS = [
 ("a) illustrate bond types in elements, molecules and compounds", "L2 to L6, L11", "Valence electrons and the octet rule (L2); ionic (L3); covalent and dative covalent (L4); hydrogen bond and Van der Waals forces (L5); metallic (L6); simulations (L11).", "Yes: Q2 (ionic, valence electrons), Q3 (covalent, dative), Q4 (hydrogen bond, Van der Waals), Q6 (metallic). Not tested: drawing a diagram (a practical skill), polarity and partial charges."),
 ("b) investigate the relationship between bond types and physical properties of elements, molecules and compounds", "L1, L5, L7 to L9, L13", "Solubility, conductivity and melting point of NaCl, sugar, sand and aluminium (L7 to L9); diamond and graphite (L1, L9); boiling point of water, H₂S and iodine (L5).", "Yes: Q1, Q4, Q5, Q7. Not tested: thermal conductivity as an investigation, and the boiling points of the four investigation substances (the unit’s investigation does not collect them; Section 4)."),
 ("c) relate bond types and resultant structures to the uses of elements, molecules and compounds", "L10, L12, L13", "Diamond cutting tools, graphite pencils and torch cells, NaCl in food, aluminium cookware, SiO₂ in glass (L10); presentations (L13).", "Yes, lightly: lines 6a iii (aluminium pots), 5b D (diamond cuts tile), and the structure in Q2 and Q5. Not tested: graphite as a lubricant, sand in glass."),
 ("d) appreciate the uses of different substances based on their bond types and structures in day-to-day life", "L10, L13", "Attitude.", "Not scored."),
 ("Content: valence electron in bonding (octet rule)", "L2, L3, L4", "Valence electrons for periods 1 to 3, octet and duplet rule, Lewis dot diagrams of atoms.", "Yes: lines 2a iii, 2b C, 3c A, 3c B. Duplet rule and Lewis diagrams of atoms are not asked on their own."),
 ("Content: bond type (ionic, covalent, dative covalent, hydrogen bond, Van der Waals and metallic)", "L3 to L6", "Each bond type with its examples (NaCl, H₂O, CO₂, NH₄⁺, H₃O⁺, I₂, aluminium).", "Yes: ionic (Q1, Q2), covalent (Q3), dative (Q3), hydrogen bond and Van der Waals (Q4), metallic (Q6)."),
 ("Content: formation of Lewis diagrams, resulting structures, physical properties and uses", "L2 to L4, L7 to L10", "Dot-and-cross diagrams; giant ionic, simple molecular, giant covalent and giant metallic structures; properties and uses.", "Yes, in words: structures and properties (Q1, Q5, Q7), uses (Q6, 5b D). Drawing a diagram is a practical skill and is not tested on paper."),
 ("Content: project: model bonding in selected molecules and compounds, e.g. NaCl, SiO₂, graphite, diamond (locally available materials)", "L12, L13", "3-D models of NaCl, graphite, diamond and SiO₂ from clay, bottle tops, wire, maize cobs.", "Yes, as a situation and one line: Q2 (the clay salt model, line 2c D). Building is a practical skill and is not tested."),
 ("Suggested learning experience: carry out activities to investigate the physical properties of giant ionic, simple molecular, giant atomic/covalent and giant metallic compounds (solubility, thermal and electrical conductivity, melting point, boiling point)", "L7 to L9", "Solubility, electrical conductivity and melting point only; no thermal conductivity or boiling point stations.", "Yes: solubility, electrical conductivity and melting point (Q1, Q7). Thermal conductivity only in line 6a iii; boiling point in Q4."),
 ("Suggested learning experience: watch animations, simulations or videos on chemical bonding and resultant structures", "L11", "Three simulations and a critique card.", "Yes, lightly: models are not exact copies (2c D, Q6 stem). Digital work is not tested on paper."),
 ("Beyond KICD: lattice energy", "L3", "Lattice energy as the energy released when gaseous ions pack into a lattice.", "Beyond KICD: not tested."),
 ("Beyond KICD: London dispersion forces, dipole-dipole forces, partial charges (δ+, δ−), electronegativity", "L5", "Named types of Van der Waals force; H-bond donor and acceptor.", "Beyond KICD (KICD says 'Van der Waals forces' only): not tested. The item says 'forces between molecules' and 'Van der Waals' only."),
 ("Beyond KICD: bond angles, coordination numbers, tetrahedral geometry, MgO and the ARES counts of electrons", "L3, L12, L13", "Model labels: bond type, bond angle, coordination number.", "Beyond KICD: not tested."),
]

PROB = [
 "•  Lesson count. KICD: 'Chemical Bonding (26 lessons)'. Unit: '13 lessons: 11 double periods × 80 minutes + 2 single periods × 40 minutes = 960 minutes total'. The Chemistry teachers decided on 8 December 2026 that no new lesson is added, so the unit stays at 13. The test refers to Lessons 1 to 13. This is a matter for the SoW owner.",
 "•  Lessons 12 and 13 do not fit together. Lesson 12 (overview): 'Groups of 3–4 students are each assigned one of four structures (in a class of about 40, two or three groups build each structure)'. Lesson 13 (Observe Phase): 'Groups take turns presenting their 3-D models at the front of the room for 2 minutes each (one group per structure, four groups, 8 minutes total)'. In a class of about 40 there are 8 to 12 groups, so only four of them would present in Lesson 13. Not tested (the project is a practical).",
 "•  KICD lists 'thermal and electrical conductivity, melting point, boiling point' for the physical properties investigation. Lesson 8 collects solubility, electrical conductivity and melting points (from data cards) only; thermal conductivity and boiling point are not investigated. Lesson 7 names four unknowns (A to D) and Lesson 8 tests five substances (graphite is added), which Lesson 9 then uses for the graphite anomaly. Not corrected in the test.",
 "•  The unit’s content is wider than KICD’s. KICD gives 'Van der Waals forces'; Lesson 5 names London dispersion and dipole-dipole forces, partial charges and the 'N, O or F' rule. Lesson 3 teaches lattice energy; Lesson 12 asks for bond angles and coordination numbers. None is tested.",
 "•  Lesson 5 (Observe Phase): the iodine is warmed in 'a dry conical flask, closed with a loose stopper (never airtight while heated)', yet its waste note says the teacher 'lets the iodine cool in the sealed container'. The two instructions disagree about the closure; the SoW owner should align them. The test describes the iodine demonstration as a teacher demonstration or a video only, and asks nothing about how to do it.",
 "•  Lesson 5 predicts the trend 'based on decreasing molecular mass' for H₂Te → H₂S → H₂O. The boiling points the lesson gives (H₂O 100 °C, H₂S −60 °C, H₂Se −41 °C, H₂Te −2 °C) are correct; the 'expected' trend line is the learner’s prediction, which the lesson then breaks. Fine as written, noted only because Q4 uses H₂S and water.",
 "•  Lesson 8 K(iii) lists graphite with the giant covalent structures that are 'generally insoluble and have very high melting points'; Lesson 9 K(4) says giant covalent structures 'generally do not conduct' and K(5) makes graphite the anomaly. Consistent, but Lesson 8’s melting-point cards give graphite as sublimes at about 3,650 °C (not melts). The test does not ask for melting points of carbon.",
 "•  The unit says 'delocalised electron' for graphite and 'sea of delocalised electrons' for metals; KICD does not use 'delocalised'. The items say 'free to move' and 'sea of electrons' and never 'delocalised'.",
 "•  Lesson 1 (unit focus text) says graphite conducts 'brightly' and diamond 'does not conduct at all'; Lesson 8 notes that loose graphite shavings 'conduct poorly' and that a pencil lead is more reliable. Q5 uses 'lights the bulb' for a pencil lead.",
 "•  Many ARES resource links in the unit are marked 'Related topic' (not an exact match). They were not used.",
 "•  KICD outcome d is an attitude and has no item. Lessons 7 and 11 to 13 have no line of their own (Section 13); they share lines with Lessons 8 to 10.",
]
ASSUME = [
 "•  Pretest and posttest are identical, and the test refers to Lesson 13 as the end of the unit (the unit’s count, not KICD’s 26).",
 "•  KICD numbering is used in all labels: 'KICD Sub-Strand 1.4 Chemical Bonding'. The repository folder is SS1.4_Chemical_Bonding; the file names use the repository title.",
 "•  Permanent ID rule (coordination issue 23): the unit’s unitId ARES-U-QFS7SY7H is printed in the Teacher Guide header and in this log. It was read from META.unitId in generators/data/chem_1_4_data.js.",
 "•  The answer sheet follows the Pressure sheet format (as for the other sets). The keys are by line, so they carry over to a redesigned sheet.",
 "•  Pattern C was not built. The guide says 'include at least one calculation question (Pattern C) if KICD includes calculations'. KICD 1.4 has none. The template’s calculation slot (two lettered lines) was reused for the diamond and graphite question (Q5, answer and reason). The guide does not cover this case; the cautious choice was to leave the calculation out.",
 "•  13 lessons are covered by 31 lines. The Physical Properties Investigation (Lessons 7 to 9) shares Q1, Q5 and Q7, and the project and presentation lessons (11 to 13) share a line in Q2 and Q6 and the final consolidation in Q5 and Q7, as the build instruction allows. Nothing was added for the unit’s missing KICD lessons.",
 "•  Lines on uses (6a iii, 5b D) are light on purpose: KICD asks learners to 'relate' and 'appreciate' uses, and Lesson 13 holds the Final Explanation, which is the unit’s own summative task. Outcome d is an attitude and is not scored.",
 "•  Q1 tests a dry salt crystal, melted salt and sugar solution in words only. No item asks learners to heat or melt salt, or to try any sample on a tester. The tester in the unit is a 6 V cell pack; the item says only 'dry cells and a bulb'. 'Nobody tastes any sample' follows the unit’s own safety note in Lessons 7 and 8.",
 "•  Q2 gives the electron arrangements of sodium (2, 8, 1) and chlorine (2, 8, 7) in the stem, as Lesson 3’s electron-transfer cards do. Line 2a iii asks about the chloride ion (2, 8, 8), which Lesson 3 also gives. Lines on charges of ions are written in words (sodium ion, chloride ion); no formula with a charge is needed.",
 "•  Q3 uses the superscript characters in NH₄⁺ and H⁺ (real subscript and superscript characters). If a school prints from a converter that drops them, the Teacher Guide gives the same text. The stem says ammonia 'shares three pairs of electrons with three hydrogen atoms' and never says 'lone pair', so line 3c D carries the idea; Lesson 4 teaches the lone pair.",
 "•  Q4 describes the iodine demonstration as a teacher demonstration or a video, as Lesson 5 does (learners never handle iodine). Q4 gives the boiling point of H₂S (−60 °C) from Lesson 5. Mombasa is used only as a place; no altitude or air pressure idea is tested (the unit keeps it as a separate good-student question).",
 "•  Q5 gives the number of bonds per carbon atom (four in diamond, three in graphite) in the stem, because Lesson 4 teaches it before Lesson 9 uses it. The item then asks about the free electron, which the stem does not give away.",
 "•  Q6 describes a simulation in the stem (positive ions in a sea of moving electrons), which Lesson 11 uses. Line 6a ii compares a bent foil with a salt crystal that shatters, as Lesson 6 does.",
 "•  Q7: X is potassium chloride in the author’s mind (melting point about 770 °C), but the test never names it. Wafula’s claim confuses conduction in solution with metallic conduction; Kiprono’s confuses 'dissolves' with 'simple molecular'. The learner is told that X is one of four kinds of structure.",
 "•  Words outside KICD and the unit, used only in the situations: jiko, fertiliser, sufuria, nyama choma, foil, tester, flask, jeweller, ceramic tile, simulation. All other terms come from KICD or the unit.",
 "•  Kenyan places: Kisumu, Nakuru, Kitale, Mombasa, Nairobi, Eldoret, Kericho (and Lake Victoria). Names: Wafula, Akinyi, Kiprono. Every name and place is used only as a label.",
 "•  KICD levels are given for the five bundle questions (1, 2, 3, 4, 6). Q5 and Q7 are points only; no level rule was invented for them. Overall cut-offs are the exemplar’s (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
]
INVENTED = [
 ("Q4 stem", "Water boils at about 100 °C; H₂S at about −60 °C", "Not invented: the unit’s values (Lesson 5). Real values: 100 °C and −60.3 °C."),
 ("Q7 table (sample data): salt, sugar, aluminium, sand", "Melting points 801 °C (salt), 186 °C (sugar), 660 °C (aluminium), about 1700 °C (sand); yes/no results for dissolving and conducting", "Published values, not invented: sodium chloride 801 °C, sucrose about 186 °C, aluminium 660 °C (the unit also gives 660 °C in Lesson 6), silicon dioxide about 1700 °C. The unit’s Lesson 8 data cards say 'real published melting points' but the values are not printed in the unit text, so these were taken from published tables. The yes/no results match Lessons 8 and 9: salt, sugar dissolve; sand and aluminium do not; salt conducts only in solution; sugar never; aluminium as a solid."),
 ("Q7 table (sample data): solid X", "Dissolves: yes; conducts as a solid: no; conducts in solution: yes; melting point 770 °C", "Invented, but realistic: they match a giant ionic compound such as potassium chloride (melting point about 770 °C). The table is labelled 'sample data'. Check: the pattern (dissolves, no conduction as a solid, conducts in solution, high melting point) is the same as salt’s, and not the same as sugar, aluminium or sand."),
 ("Q2 stem", "Sodium atom 2, 8, 1; chlorine atom 2, 8, 7; chloride ion 2, 8, 8", "Not invented: the unit’s electron-transfer cards (Lesson 3). Hand check: 1 + 7 = 8 outer electrons shared out by transfer; Cl⁻ has 7 + 1 = 8."),
 ("Q3 stem", "Ammonia: three shared pairs with three hydrogen atoms; H⁺ has no electron", "Not invented: the unit’s account (Lesson 4). Hand check: N has 5 outer electrons, 3 are in bonds, 2 remain as the lone pair; NH₄⁺ has four N–H bonds."),
]
CHECK = [
 ("Every question tests a KICD outcome; nothing beyond KICD is tested.", "Done. Every line is in the KICD lists (Section 2) and in a named lesson (Section 13). Nothing in Section 2’s 'beyond KICD' rows is tested."),
 ("Every term used appears in the KICD design or the unit.", "Done, with the everyday words listed in Section 5."),
 ("28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.", "Done. 31 circled lines; one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34)."),
 ("Answer sheet fits on ONE A4 page.", "Checked by the checker script (converted to PDF)."),
 ("Correct answers spread across A–D (no letter above 40%).", "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5a, 5b, 6b, 6c, 7b): CADBBDACDABCB. Shares: A 3/13 = 23%, B 4/13 = 31%, C 3/13 = 23%, D 3/13 = 23%. The 'BEST' answers sit in different positions (1b C, 2b D, 3b B, 4b A, 5a D, 6b B). The correct option is not the longest in any lettered line (checked by script)."),
 ("True/False order varies between bundles.", "Done. Q1 F T T; Q2 T F T; Q3 F F T; Q4 T T F; Q6 T F T. Q7a: D A D."),
 ("Every wrong option has a misconception code.", "Done. Each wrong option and each False line has exactly one code in the key; none was left uncoded. Every code in the key is in the Teacher Guide code table and tally sheet."),
 ("All contexts Kenyan; British spelling; SI units; constants stated.", "Done. Kisumu, Nakuru, Kitale, Mombasa, Nairobi, Eldoret, Kericho; temperatures in °C. No constants are needed."),
 ("Every calculation re-worked by hand; every answer key entry double-checked.", "Done. No calculation is asked. Electron counts re-added: 1 + 7 = 8; 5 − 3 = 2. Key entries re-read against the options by script."),
 ("Data tables realistic and labelled 'sample data'.", "Done (Q7b); see Section 6."),
 ("No item depends on a practice KICD advises against.", "Done. No unsafe experiment is described as a good idea. Salt, sugar, iodine and the tester are never tasted, handled or heated by learners in an item; iodine is a teacher demonstration or a video; nobody tastes a sample. KICD gives no safety limit for this sub-strand."),
 ("Build log lists all unit problems, assumptions and invented numbers.", "Done (Sections 4, 5, 6, 11 and 14)."),
]
JUDGE = [
 "•  The test has no line on the Lewis diagram itself (drawing is a practical skill) and the Physical Properties Investigation, the project and the presentations share lines. Is the spread across the 13 lessons right, or should Lesson 7 or Lesson 12 have a line of its own?",
 "•  Lesson 2’s duplet rule (hydrogen and helium) is not tested. Should line 3a or 3c carry it?",
 "•  Q5 has no True/False lines (two steps only), so it has no KICD level. Is that acceptable, or should it be a full bundle with one of the other questions shortened?",
 "•  Q7 is a modest transfer: the four known solids are the unit’s own, and X is new. Should the transfer use a substance the unit never taught (for example, a metal alloy or a different molecular compound)?",
 "•  Line 4a ii uses 'forces between iodine molecules are weak' and not London dispersion, which KICD does not list. Is that wording right for the class?",
 "•  Line 2a iii (chloride ion 2, 8, 8) uses the third energy level holding 8 electrons; Lesson 3 gives it. Is that fair for learners who have only the Atom sub-strand’s '2, 8, 8' rule for the first 20 elements?",
 "•  Lessons 12 and 13 (number of groups that present; Section 4) and the iodine closure note in Lesson 5 may need a decision from the SoW owner.",
 "•  Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes).",
]
NOTTESTED = [
 "Lessons 7, 11, 12 and 13 have no question of their own, because the cap (31 lines) and the build instruction let them share lines. Lessons 7 to 9 are carried by Q1, Q5 and Q7; Lessons 11 to 13 by the lines named in Section 13.",
 "•  Lesson 2 (Lewis dot diagrams of atoms, the duplet rule for hydrogen and helium): only the octet and the outer electron counts are tested (2a iii, 2b C, 3c). Drawing a diagram is a practical skill and is not tested on paper.",
 "•  Lesson 3 (lattice energy, MgO as a second ionic example) and Lesson 5 (London dispersion and dipole-dipole forces, the hydrogen-bond rule for N, O and F): beyond KICD. Not tested.",
 "•  Lesson 10 (uses of NaCl, sand in glass, graphite as a lubricant and in dry cells): tested lightly (6a iii, 5b D). Lesson 12 (building the models, bond angles, coordination numbers) and Lesson 13 (the presentations and the exit ticket) are practical or beyond KICD.",
 "•  Not tested although KICD lists them: thermal conductivity as an investigation, the boiling points of the investigation substances, SiO₂ as a structure on its own (it appears in the Q7 table as 'sand'), the properties of the simple molecular compounds beyond sugar and iodine, and the project models themselves.",
]
CODEPARA = [
 "M1 to M9 and SF are defined in the Teacher Guide (Section 5) with the unit lessons. The mapping of each code to its lessons and to the question lines that carry it is in data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_4_codes.json, for use when the lesson-deck checks for understanding are written.",
 "Codes were chosen from the unit’s own named ideas and from research-based common ideas on bonding: conduction in solids, solutions and melts; ionic compounds as molecules; the octet rule counted wrongly; ionic and covalent bonding mixed up; the dative bond; bonds inside molecules against forces between molecules; the metallic bond; the carbon puzzle (different atoms); and uses and models. M1 and M4 carry the most lines because conduction and the ionic-covalent difference run through most of the unit.",
]
OVERLAP = [
 "•  Lessons 1 and 13 both stage the diamond and graphite demonstration. L1 (overview): 'a scratch test on a ceramic tile and a conductivity test with a simple bulb-and-battery tester'. L13: students 'return to the original diamond-and-graphite demonstration'. Built once, in Q5; the test only describes the demonstration.",
 "•  Lessons 3, 12 and 13 all model the NaCl lattice (cards, maize and beans, clay). Built once, in Q2; the clay model is the situation and line 2c D tests that a model is not an exact copy.",
 "•  Lessons 8 and 9 both treat the physical properties data; Lesson 7 predicts them. Built once, in Q1 (salt and sugar) and Q7 (unknown X).",
 "•  Safety record: the test contains no live demonstration done by learners and asks no learner to taste, heat, melt, or connect any sample to a battery. The iodine demonstration is by the teacher or on video only. The unit’s safety notes were read; the one inconsistency (loose stopper against sealed container, Lesson 5) is in Section 4.",
]

def codes_json():
    lines = {c: [] for c in CODES}
    for part, (cor, wrong) in KEY.items():
        for w in wrong:
            k, code = [x.strip() for x in w.split(":")]
            lines[code].append(f"{part} {k}")
    out_ = []
    for c, (wording, where, short, lessonnums) in CODES.items():
        out_.append({"id": c, "wording": wording, "short": short, "lessons": [f"L{n}" for n in lessonnums],
                    "where_unit_addresses_it": where, "question_lines": lines[c]})
    p = os.path.join(HERE, "prepost_v2_chem_1_4_codes.json")
    json.dump({"module": "chem_1_4", "unit": "Chemistry Chemical Bonding", "unitId": UNIT_ID,
               "note": "For True/False and Agree/Disagree lines the code is carried by the WRONG answer (the line number, e.g. '1a i', is the statement); for lettered lines the code is carried by the wrong option (e.g. '1b A').",
               "codes": out_}, open(p, "w"), indent=1, ensure_ascii=False)
    print("wrote", p)

if __name__ == "__main__": main()
