#!/usr/bin/env python3
"""Build Chemistry_The_Periodic_Table_v2 (chem_1_3): a NEW set, first build under Build Guide v2.0 (there is no v1).
Method: copy the structure of Chemistry_The_Atom_v2 (same 7-question layout: five bundles, one calculation-style item, one argument item;
31 lines, 34 points) and replace ALL text. The Atom v2 folder is only read. Also writes prepost_v2_chem_1_3_codes.json.
Run: source venv/bin/activate; python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_3.py   (from the repo root)
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, subprocess, sys
import docx

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC = R + "Chemistry_The_Atom_v2/"
DST = R + "Chemistry_The_Periodic_Table_v2/"
SRC_DIR = ROOT + "data/cfu_pilot_2026-12-06/source/"
UNIT_ID = "ARES-U-7PSVF3C2"
KINDS = ("QuestionBooklet", "AnswerSheet", "TeacherGuide", "BuildLog")

# ---------------------------------------------------------------- helpers
def set_text(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)

def fill_table(t, rows, header_rows=1):
    """rows = list of cell-text lists for the data rows; clones or removes rows as needed"""
    while len(t.rows) - header_rows < len(rows): t._tbl.append(copy.deepcopy(t.rows[-1]._tr))
    while len(t.rows) - header_rows > len(rows): t._tbl.remove(t.rows[-1]._tr)
    for r, texts in zip(t.rows[header_rows:], rows):
        assert len(texts) == len(r.cells), (texts, len(r.cells))
        for c, txt in zip(r.cells, texts):
            set_text(c.paragraphs[0], txt)
            for p in c.paragraphs[1:]: set_text(p, "")

def set_block(ps, start, end, texts):
    """replace body paragraphs ps[start..end] by texts (clone the last one to add, delete extras)"""
    n = end - start + 1
    for i in range(min(n, len(texts))): set_text(ps[start + i], texts[i])
    last = ps[end]
    for extra in texts[n:]:
        new = copy.deepcopy(last._p); last._p.addnext(new)
        from docx.text.paragraph import Paragraph
        last = Paragraph(new, last._parent); set_text(last, extra)
    for i in range(len(texts), n): ps[start + i]._p.getparent().remove(ps[start + i]._p)

def footers(d, old, new):
    for s in d.sections:
        for p in s.footer.paragraphs:
            for r in p.runs:
                if old in r.text: r.text = r.text.replace(old, new)

def lessons():
    js = f"const m=require('{ROOT}generators/data/chem_1_3_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
    return json.loads(subprocess.check_output(["node", "-e", js]))
LESSONS = lessons()
assert len(LESSONS) == 16
LID = {i + 1: l[0] for i, l in enumerate(LESSONS)}

# ---------------------------------------------------------------- QUESTION BOOKLET (111 body paragraphs, same order as the template)
BOOKLET = [
"The Periodic Table: Unit Test",
"DO NOT WRITE IN THIS BOOKLET. Mark all your answers on the answer sheet.",
"Time: 40 minutes.  Answer every question. If you are not sure, make your best guess.",
# Q1
"Question 1.  Sorting the Element Cards",
"Wanjiku and Otieno’s class in Kisumu sorts cards for the first 20 elements. Each card shows the symbol, the atomic number and the relative atomic mass. Argon has atomic number 18 and relative atomic mass 40. Potassium has atomic number 19 and relative atomic mass 39. Lithium, sodium and potassium have very different masses (7, 23 and 39), but all three react strongly with water.",
"1a  Decide whether each statement is True or False.",
"i.  Lithium, sodium and potassium are in the same period (the same row) of the table.",
"ii.  Mendeleev left gaps in his table for elements that were not yet discovered.",
"iii.  Mendeleev’s order by relative atomic mass fitted every element with no puzzles.",
"1b  Which ONE explains BEST why argon (relative atomic mass 40) comes before potassium (39)?",
"A.  Atomic number sets the order: argon has 18 and potassium has 19.",
"B.  Mass sets the order, so the mass given for argon must be a mistake.",
"C.  Argon was discovered before potassium, so it was put first in the table.",
"D.  A noble gas is always put in front of the metals in the table.",
"1c  Which reason BEST supports your answer to 1b?",
"A.  Mendeleev put the elements in order of mass, and his order had no exceptions.",
"B.  Elements in one group have the same mass, so mass fixes their place.",
"C.  Moseley showed that atomic number, not mass, is the true basis of the order.",
"D.  The columns are called periods, so heavier elements go lower down.",
# Q2
"Question 2.  Lithium, Sodium and Potassium in Water",
"Mwalimu Achieng shows the class a video of lithium, sodium and potassium dropped into water. All three fizz strongly. Their electron arrangements are: lithium 2,1; sodium 2,8,1; potassium 2,8,8,1.",
"2a  Decide whether each statement is True or False.",
"i.  Sodium (2,8,1) has electrons in three energy levels, so it is in Period 3.",
"ii.  Sodium (2,8,1) has electrons in three energy levels, so it is in Group 3.",
"iii.  Lithium, sodium and potassium each have one electron in the outer energy level.",
"2b  Which ONE explains BEST why lithium, sodium and potassium all react strongly with water?",
"A.  They have almost the same mass, so they react alike.",
"B.  Each has one electron in its outer energy level.",
"C.  They all have the same number of energy levels, so they are in one period.",
"D.  They sit side by side in the same row of the table.",
"2c  Which reason BEST supports your answer to 2b?",
"A.  Heavier elements are always more reactive, whatever their group.",
"B.  Elements in the same period have the same number of outer electrons.",
"C.  Alkali metals are kept under oil, so all of them must be alike.",
"D.  Elements in the same group have the same number of outer electrons.",
# Q3
"Question 3.  Neon and Argon Do Nothing",
"In the same video, Mwalimu Achieng says that neon and argon do not react at all. Neon has the arrangement 2,8 and argon has 2,8,8. Sodium (2,8,1) reacts strongly. Chlorine (2,8,7) is used to disinfect drinking water in Nairobi and Mombasa.",
"3a  Decide whether each statement is True or False.",
"i.  Neon and argon do not react because their atoms are very light.",
"ii.  A sodium atom reaches a full outer level by gaining 7 electrons.",
"iii.  Argon (2,8,8) has a full outer energy level.",
"3b  Which ONE explains BEST why a chlorine atom (2,8,7) gains one electron rather than losing seven?",
"A.  Atoms always gain electrons and never lose them.",
"B.  A full outer level makes an atom very reactive, so chlorine needs one.",
"C.  Gaining an electron makes the nucleus of chlorine bigger and stronger.",
"D.  One electron gained gives it 2,8,8, a full outer level.",
"3c  Which reason BEST supports your answer to 3b?",
"A.  A full outer level is stable, so the atom makes the smaller change.",
"B.  Only metals can lose electrons, so a non-metal can only gain them.",
"C.  A full outer level holds the most energy, so atoms try to reach it.",
"D.  Chlorine treats water, so it must be an atom that gains electrons.",
# Q4
"Question 4.  Making Ions",
"At a school in Kisumu, learners study how atoms of table salt, sodium chloride, change into ions. A magnesium atom has 12 electrons: 1s² 2s² 2p⁶ 3s². Learners also meet oxygen (2,6) and strontium, an element they have not studied, with the arrangement 2,8,18,8,2.",
"4a  Decide whether each statement is True or False.",
"i.  An oxygen atom (2,6) becomes an O²⁻ ion by losing two electrons.",
"ii.  A strontium atom (2,8,18,8,2) forms an Sr²⁺ ion.",
"iii.  A sodium ion, Na⁺, has the same electron arrangement as a neon atom.",
"4b  Which ONE shows BEST the ion that magnesium forms, with its electron arrangement?",
"A.  Mg²⁻, 1s² 2s² 2p⁶ 3s² 3p²",
"B.  Mg²⁺, 1s² 2s² 2p⁶ 3s²",
"C.  Mg²⁺, 1s² 2s² 2p⁶",
"D.  Mg⁺, 1s² 2s² 2p⁶ 3s¹",
"4c  Which reason BEST supports your answer to 4b?",
"A.  Atoms keep all their electrons in an ion; only the charge changes.",
"B.  Magnesium loses its 2 outer electrons, so it matches neon.",
"C.  Losing electrons gives a negative ion, because there is less to hold.",
"D.  Magnesium gains 6 electrons to reach a full outer level of 8.",
# Q5
"Question 5.  Calcium Nitrate for the Tea Farm",
"A farm shop in Kericho sells calcium nitrate as a fertiliser. Calcium has valency 2. The nitrate ion, NO₃⁻, is a radical (a group of atoms that stays together) and has valency 1. Use the criss-cross method: swap the valencies, write them as subscripts, leave out a subscript 1, and put brackets round a radical when its subscript is more than 1. You do not need a calculator.",
"5a  What is the formula of calcium nitrate?",
"A.  One calcium and one nitrate join: CaNO₃",
"B.  One calcium and two nitrates: Ca(NO₃)₂",
"C.  One calcium and two nitrates, no brackets: CaNO₃₂",
"D.  Two calcium and one nitrate, as written: Ca₂NO₃",
"5b  Which working gives the correct answer to 5a?",
"A.  Swap 2 and 1 to get Ca₁(NO₃)₂, then leave out the 1.",
"B.  Swap 2 and 1 to get Ca₁NO₃₂, and write it without brackets.",
"C.  Do not swap: write the valencies as they are, to get Ca₂NO₃₁.",
"D.  One calcium and one nitrate join, so there is nothing to swap.",
# Q6
"Question 6.  Sodium Meets Water",
"Mwalimu Achieng shows a video of sodium reacting with water. Sodium hydroxide and hydrogen gas form. A learner writes the equation Na + H₂O → NaOH + H₂. The learners must now balance it.",
"6a  Decide whether each statement is True or False.",
"i.  A balanced equation has the same number of atoms of each element on both sides.",
"ii.  Na + H₂O → NaOH + H₂ is balanced, because each side has one sodium atom and one oxygen atom.",
"iii.  To balance an equation, we may change a small number inside a formula, for example H₂O to H₂O₂.",
"6b  Which ONE shows BEST how to balance Na + H₂O → NaOH + H₂?",
"A.  Change H₂O to H₂O₂ to get more hydrogen: Na + H₂O₂ → NaOH + H₂",
"B.  Put 2 before NaOH only, so there are 2 sodium atoms: Na + H₂O → 2NaOH + H₂",
"C.  Put 2 before Na, H₂O and NaOH: 2Na + 2H₂O → 2NaOH + H₂",
"D.  Put 2 before H₂ only, so the hydrogen matches: Na + H₂O → NaOH + 2H₂",
"6c  Which reason BEST supports your answer to 6b?",
"A.  Changing a small number inside a formula does not change the substance, so it is allowed.",
"B.  Only the metal has to be balanced, and the other atoms follow.",
"C.  Sodium reacts so strongly that more sodium is always needed.",
"D.  Atoms are not lost or made, so only the numbers in front can change.",
# Q7
"Question 7.  Rust and Iron Compounds",
"Jua kali workers in Kisumu make gates and roofing sheets from iron, and old sheets rust. A group of learners studies compounds of iron and magnesium. In a compound, the oxidation numbers add up to zero. Three learners give their ideas about iron.",
"Njeri: “Iron has the oxidation number +2 in every compound, as magnesium does.”",
"Kiplagat: “Iron can have different oxidation numbers, and the formula shows which one it has in a compound.”",
"Halima: “In Fe₂(SO₄)₃ the iron is +2, because each sulfate is 2−.”",
"7a  Do you Agree or Disagree with each learner?",
"i.  Njeri",
"ii.  Kiplagat",
"iii.  Halima",
"7b  The table shows sample data for five compounds. Which claim do the data support BEST?",
"",
"A.  Njeri’s claim",
"B.  Kiplagat’s claim",
"C.  Halima’s claim",
"7c  On your answer sheet: (i) Explain how the data support the claim you chose. (ii) Name ONE more piece of evidence you would collect to test that claim.",
"End of test. Check that your admission number is on your answer sheet.",
]
assert len(BOOKLET) == 111, len(BOOKLET)
BOOK_TABLE = [
 ["iron(II) chloride", "FeCl₂", "−2", "Fe", "+2"],
 ["iron(III) chloride", "FeCl₃", "−3", "Fe", "+3"],
 ["iron(II) sulfate", "FeSO₄", "−2", "Fe", "+2"],
 ["iron(III) sulfate", "Fe₂(SO₄)₃", "−6", "Fe", "+3"],
 ["magnesium chloride", "MgCl₂", "−2", "Mg", "+2"],
]
BOOK_TABLE_HEAD = ["Compound", "Formula", "Total charge of the non-metal part", "Metal", "Oxidation number of each metal atom"]

# ---------------------------------------------------------------- ANSWER KEY (part, correct, if wrong)
KEY = [
 ("1a", "i F   ii T   iii F", "i: M2   ii: M1   iii: M1"),
 ("1b", "A", "B: M1   C: M1   D: SF"),
 ("1c", "C", "A: M1   B: M3   D: M2"),
 ("2a", "i T   ii F   iii T", "i: M2   ii: M2   iii: M3"),
 ("2b", "B", "A: M3   C: M2   D: M2"),
 ("2c", "D", "A: M3   B: M2   C: SF"),
 ("3a", "i F   ii F   iii T", "i: M4   ii: M5   iii: M4"),
 ("3b", "D", "A: M5   B: M4   C: M6"),
 ("3c", "A", "B: M5   C: M4   D: SF"),
 ("4a", "i F   ii T   iii T", "i: M6   ii: M5   iii: M6"),
 ("4b", "C", "A: M6   B: M6   D: M5"),
 ("4c", "B", "A: M6   C: M6   D: M5"),
 ("5a", "B  Ca(NO₃)₂", "A: M8   C: calc   D: calc"),
 ("5b", "A  Swap 2 and 1 to get Ca₁(NO₃)₂, then leave out the 1", "B: calc   C: calc   D: M8"),
 ("6a", "i T   ii F   iii F", "i: M9   ii: M9   iii: M9"),
 ("6b", "C", "A: M9   B: M9   D: M9"),
 ("6c", "D", "A: M9   B: M9   C: SF"),
 ("7a", "i Disagree   ii Agree   iii Disagree", "i: M7   ii: M7   iii: M7"),
 ("7b", "B", "A: M7   C: M7"),
 ("7c", "Written: see Section 7", "—"),
]
CODES = [  # id, wording (plain words), where the unit addresses it (lesson numbers), short tally text
 ("M1", "Thinks the table is ordered by mass (or by when the elements were found), not by atomic number, so a heavier element must come later.", [1, 2], "Orders the table by mass or discovery, not atomic number"),
 ("M2", "Mixes up groups and periods: calls a row a group, or reads the group from the number of energy levels and the period from the number of outer electrons.", [2, 3, 4], "Mixes up group and period (row and column; levels and outer electrons)"),
 ("M3", "Thinks mass decides how an element behaves (‘heavier means more reactive’, similar masses react alike), not the outer electrons.", [1, 3, 4], "Thinks mass, not outer electrons, sets behaviour"),
 ("M4", "Does not link a full outer energy level to stability: noble gases are unreactive because they are light, or a full outer level makes an atom reactive.", [4, 5], "Does not link full outer level to stability (noble gases ‘light’)"),
 ("M5", "Does not use the full outer level to decide how many electrons an atom loses or gains (sodium gains 7, magnesium loses 1, strontium forms Sr⁺, atoms only gain).", [5, 6, 16], "Wrong number or direction of electrons lost or gained"),
 ("M6", "Mixes up positive and negative ions, or gets the ion wrong: losing electrons gives a negative ion, the ion keeps the atom’s electrons, or the nucleus changes.", [6, 7], "Gets the ion wrong (sign, electrons, nucleus)"),
 ("M7", "Mixes up valency and oxidation number, thinks an element has one fixed oxidation number (iron always +2), or ignores that the oxidation numbers in a compound add up to zero.", [7, 9, 10], "One fixed oxidation number; valency and oxidation number mixed"),
 ("M8", "Writes a formula by joining one of each part, without balancing the charges (CaNO₃).", [8, 11, 12], "Joins one of each part in a formula (no charge balance)"),
 ("M9", "Balances an equation by changing a small number inside a formula, or by balancing one element only; the numbers in front are not used.", [13, 14, 15], "Balances by changing subscripts or one element only"),
 ("SF", "Does not link the idea to the phenomenon (a reason unrelated to the situation).", [1, 16], "Does not link the idea to the situation"),
 ("calc", "Working error in the criss-cross method (keeps the valencies where they are, swaps them wrongly, or leaves out the brackets round the radical).", [8, 11, 12], "Criss-cross working error"),
]
CODE_ROW_TG = {
 "M1": "The unit names ‘heavier atoms must always come later’ (L2). Mendeleev to Moseley; Ar before K (L1, L2).",
 "M2": "The unit names ‘period means column’, ‘groups are rows’ and confusing total electrons with outer electrons (L2, L3). Group and period from electron arrangement (L3, L4).",
 "M3": "The unit names ‘heavier means more reactive’ and ‘mass decides reactivity’ (L1, L4). Li, Na and K alike because of one outer electron (L3, L4).",
 "M4": "The unit names ‘noble gases are unreactive because they are light’ (L4); full outer level and stability (L5).",
 "M5": "How many electrons are lost or gained, and why (L5, L6). The unit logs ‘Sr+ formed’ for the strontium prediction (L16).",
 "M6": "Cations and anions, dot-and-cross diagrams, ions and noble gases (L6). The unit names ‘atoms always gain electrons’, ‘the nucleus changes’ and ‘the ion becomes the noble gas atom’ (L6); Mg²⁺ and the ladder (L7, L10).",
 "M7": "Valency (no sign) and oxidation number (with sign); ‘all metals form one ion’ (L7); zero-sum rule and Roman numerals (L9); iron and copper (L10).",
 "M8": "Formulae from valencies (L8), radicals (L11) and graded practice with the charge-balance check (L12).",
 "M9": "Word and symbol equations (L13); balancing with coefficients only (L14); ‘balancing means editing subscripts’ and ‘atoms are used up’ (L13, L14, L15).",
 "SF": "The driving question and the Final Explanation (L1, L16).",
 "calc": "Criss-cross method with the charge-balance check (L8, L11, L12).",
}

# ---------------------------------------------------------------- verification of the science and of the structure
def parse_formula(s):
    sub = {"₀":0,"₁":1,"₂":2,"₃":3,"₄":4,"₅":5,"₆":6,"₇":7,"₈":8,"₉":9}
    s = "".join(str(sub[ch]) if ch in sub else ch for ch in s)
    def grp(tok):
        tot = {}
        pos = 0
        while pos < len(tok):
            if tok[pos] == "(":
                depth, j = 1, pos + 1
                while depth: depth += (tok[j] == "(") - (tok[j] == ")"); j += 1
                inner = grp(tok[pos+1:j-1]); m = re.match(r"\d+", tok[j:]); k = int(m.group()) if m else 1
                for a, n in inner.items(): tot[a] = tot.get(a, 0) + n * k
                pos = j + (len(m.group()) if m else 0)
            else:
                m = re.match(r"([A-Z][a-z]?)(\d*)", tok[pos:]); a, n = m.group(1), int(m.group(2) or 1)
                tot[a] = tot.get(a, 0) + n; pos += len(m.group())
        return tot
    return grp(s)
def side(expr):
    tot = {}
    for term in expr.split("+"):
        term = term.strip(); m = re.match(r"(\d*)(.*)", term); k = int(m.group(1) or 1)
        for a, n in parse_formula(m.group(2)).items(): tot[a] = tot.get(a, 0) + n * k
    return tot
def balanced(eq):
    l, r = eq.split("→"); return side(l) == side(r)
def electrons(conf):
    sup = {"⁰":0,"¹":1,"²":2,"³":3,"⁴":4,"⁵":5,"⁶":6}
    return sum(sup[m.group(1)] for m in re.finditer(r"[spd]([⁰¹²³⁴⁵⁶])", conf))

def verify():
    # Q4: neutral Mg has 12 electrons; options: Mg2- = 14, Mg2+ (wrong, 12 kept) = 12, Mg2+ = 10, Mg+ = 11
    assert electrons("1s² 2s² 2p⁶ 3s²") == 12
    assert electrons("1s² 2s² 2p⁶ 3s² 3p²") == 14 and electrons("1s² 2s² 2p⁶") == 12 - 2 and electrons("1s² 2s² 2p⁶ 3s¹") == 11
    assert 2 + 8 + 18 + 8 + 2 == 38 and sum([2, 8, 18, 8, 2][-1:]) == 2          # strontium: 38 electrons, 2 outer
    assert 2 + 8 + 1 == 11 and 2 + 8 == 10                                         # Na and Na+ = Ne
    # Q5: charge balance and swaps
    assert 1 * (+2) + 2 * (-1) == 0                                                # Ca(NO3)2
    assert parse_formula("Ca(NO₃)₂") == {"Ca": 1, "N": 2, "O": 6}
    # Q6: atom counts
    assert not balanced("Na + H₂O → NaOH + H₂")
    assert not balanced("Na + H₂O₂ → NaOH + H₂")
    assert not balanced("Na + H₂O → 2NaOH + H₂")
    assert balanced("2Na + 2H₂O → 2NaOH + H₂")
    assert not balanced("Na + H₂O → NaOH + 2H₂")
    # Q7: total non-metal charge / number of metal atoms = oxidation number of the metal
    for name, formula, tot, metal, ox in BOOK_TABLE:
        t = int(tot.replace("−", "-")); o = int(ox.replace("+", ""))
        n_metal = parse_formula(formula)[metal]
        assert -t == n_metal * o, (formula, t, o)
    assert 3 * (-2) == -6 and 2 * (+3) + 3 * (-2) == 0                             # Fe2(SO4)3
    # structure: options, key, codes, lengths, letters
    opts, cur = {}, None
    for l in BOOKLET:
        m = re.match(r"^(\d[a-c])\s", l)
        if m: cur = m.group(1); opts[cur] = {}; continue
        m = re.match(r"^([A-D])\.\s+(.*)", l)
        if m and cur: opts[cur][m.group(1)] = m.group(2)
    letters = []
    for part, cor, why in KEY:
        if re.match(r"^[A-D]\b", cor):
            c = cor[0]; letters.append(c); o = opts[part]
            wrong = [x for x in o if x != c]
            pairs = re.findall(r"([A-D]):\s*(\S+)", why)
            assert sorted(p[0] for p in pairs) == sorted(wrong), part
            L = {x: len(v) for x, v in o.items()}
            assert len(L) < 4 or not (max(L, key=L.get) == c and sorted(L.values())[-1] > sorted(L.values())[-2]), ("correct longest", part, L)
    assert len(letters) == 13
    from collections import Counter
    cnt = Counter(letters); assert max(cnt.values()) / 13 <= 0.40, cnt
    assert "".join(letters) == "ACBDDACBBACDB"
    used = {c for _, _, w in KEY for c in re.findall(r"\b(M\d|SF|calc)\b", w)}
    assert used == {c[0] for c in CODES}, used ^ {c[0] for c in CODES}
    return cnt
CNT = verify()

# ---------------------------------------------------------------- TEACHER GUIDE
Q_TITLES = ["Sorting the Element Cards", "Lithium, Sodium and Potassium in Water", "Neon and Argon Do Nothing", "Making Ions",
            "Calcium Nitrate for the Tea Farm", "Sodium Meets Water", "Rust and Iron Compounds"]
QL = [f"{i + 1}  {t}" for i, t in enumerate(Q_TITLES)]

TG_MAP = [
 ["Question", "KICD Sub-Strand 1.3 learning outcome", "Unit lessons"],
 [QL[0], "e) appreciate the role of electron arrangement in the development of the periodic table (Mendeleev, Moseley; groups and periods); content: development of the periodic table", "L1, L2"],
 [QL[1], "a) relate the position of an element in the periodic table to its electron arrangement (group, period, chemical families)", "L3, L4 (L2)"],
 [QL[2], "a) relate position to electron arrangement; b) illustrate ion formation (experience: discuss the stability of atoms, loss or gain of electrons)", "L5 (L4)"],
 [QL[3], "b) illustrate ion formation of elements (cations and anions; electron arrangement of ions in s and p notation; predict the ion from a given arrangement)", "L6 (L5, L16)"],
 [QL[4], "c) derive the formulae of compounds (valencies and radicals)", "L8, L11 (L12)"],
 [QL[5], "d) write balanced equations for chemical reactions", "L13, L14 (L15)"],
 [QL[6], "c) derive the formulae of compounds (oxidation numbers; elements with variable oxidation numbers); b) valency and oxidation number", "L7, L9 (L10)"],
]
TG_NOTES = [
 ("Whether learners know how the periodic table was developed and ordered: Mendeleev ordered the elements by relative atomic mass and left gaps; Moseley showed that atomic number is the true basis of the order; groups are columns and periods are rows. It uses the puzzle that opens the unit: argon (relative atomic mass 40) comes before potassium (39), and lithium, sodium and potassium differ widely in mass but sit in one column.",
  "Many learners think the order follows mass or the order of discovery (M1; the unit names ‘heavier atoms must always come later’). Some call a row a group or a column a period (M2; the unit names ‘period means column’ and ‘groups are rows’). A few choose a reason that has nothing to do with the cards (SF).",
  "Lesson 2 (Mendeleev to Moseley): lay out the Element Cards for argon and potassium again. Ask: 'If we order by mass, where do argon and potassium go? Which number puts them in the right place?' Lesson 1 (sorting the cards): ask 'Which cards behaved alike? Do they sit in a row or a column?'"),
 ("Whether learners can relate position to electron arrangement (sodium, 2,8,1: three energy levels, so Period 3; one outer electron, so Group 1) and can explain why lithium, sodium and potassium, with very different masses, behave alike: each has one outer electron. The family names (alkali metals) are only mentioned, as KICD asks.",
  "Learners may read the group from the number of energy levels (M2; the unit names confusing the total number of electrons with the number in the outer level). Some think mass decides behaviour, ‘heavier means more reactive’ (M3; named in Lessons 1 and 4).",
  "Lesson 3 (writing electron arrangements): rebuild lithium, sodium and potassium with counters. Ask: 'How many energy levels? How many outer electrons? Which one gives the period, and which one gives the group?' Lesson 4: return to the Family Table."),
 ("Whether learners can explain why neon and argon do not react (a full outer energy level) and why other atoms lose or gain the smallest number of electrons to reach one, using sodium and chlorine (the chlorine in Nairobi and Mombasa water). This is KICD’s ‘stability of atoms’.",
  "Some learners think noble gases are unreactive because they are light (M4; named in Lesson 4, revisited in Lesson 5; argon is heavier than sodium). Others think atoms ‘want’ electrons, always gain electrons, or lose or gain any number (M5; named in Lessons 5 and 6). A few think a full outer level makes an atom reactive (M4).",
  "Lesson 5 (stability of atoms): repeat the electron-counter card sort for Na and Cl. Ask: 'How many electrons must move for sodium to have a full outer level, 1 or 7? Which is the smaller change for chlorine?' Lesson 4: ask 'Which is heavier, argon or sodium? Which reacts?'"),
 ("Whether learners can predict the ion an atom forms from its electron arrangement (magnesium loses 2 electrons and forms Mg²⁺ with the arrangement of neon, written in s and p notation), tell cations from anions (oxygen forms O²⁻ by gaining 2), and use the same rule on an element they have not met (strontium, with its arrangement given).",
  "Learners may think losing electrons gives a negative ion, that an ion keeps the atom’s electrons, or that the nucleus changes (M6; named in Lesson 6). Some stop at one electron lost (Sr⁺, M5; logged in Lesson 16) or think magnesium gains 6 (M5).",
  "Lesson 6 (cations and anions): rebuild Mg and O with the dot-and-cross cards and counters. Ask: 'How many electrons leave magnesium? Is the ion positive or negative? Which noble gas has the same arrangement?' Lesson 16: return to the strontium prediction."),
 ("Whether learners can derive the formula of a compound that contains a radical from valencies (calcium nitrate, a fertiliser used on Kericho farms) and choose the correct working. The method is given in the question. KICD 1.3 has no numerical calculation, so this criss-cross item is the unit’s Pattern C question.",
  "Learners may join one of each part (CaNO₃, M8), keep the valencies where they are, or leave out the brackets round the radical (calc).",
  "Lessons 8 and 11 (criss-cross method and radicals): redo calcium and nitrate with the Valency Cards and Radical Cards. Ask: 'What must the total charge be? How many nitrates are needed to cancel the 2+ of one calcium?' Lesson 12 (Level 3) has similar practice."),
 ("Whether learners know that a balanced equation has the same atoms of each element on both sides, and that balancing changes only the numbers in front of the formulae, never the formulae themselves, using sodium and water (Lessons 13 and 14).",
  "Learners may change a small number inside a formula or balance one element only (M9; the unit names ‘balancing means editing subscripts’ and ‘atoms are used up’). Some pick a reason about how strongly sodium reacts (SF).",
  "Lesson 14 (balancing with coefficients): rebuild each side with atom counters and an atom table. Ask: 'Which atoms are not equal? What may we change, and what must stay the same?' Lesson 15: use the Balancing Clinic for more practice."),
 ("Whether learners can use data to decide whether iron has one oxidation number or more than one, in a new situation (iron(II) and iron(III) sulfate, including Fe₂(SO₄)₃, which the lessons do not write out), apply the rule that oxidation numbers add up to zero, and plan more evidence.",
  "Many learners think each metal has one fixed oxidation number, ‘all metals form one ion’ (M7; named in Lesson 7). Some mix valency and oxidation number, or forget that one total is shared by two iron atoms (M7).",
  "Lessons 9 and 10 (zero-sum rule, iron(II) and iron(III), the Oxidation Number Ladder): return to the card game and the colour table. Ask: 'What do the numbers in Fe₂(SO₄)₃ add up to? How many iron atoms share the 6−?'"),
]
TG_POINTS = [
 ["Question", "How to score", "Points"],
 [QL[0], "1a: 1 per line (3);  1b: 1;  1c: 1", "5"],
 [QL[1], "2a: 1 per line (3);  2b: 1;  2c: 1", "5"],
 [QL[2], "3a: 1 per line (3);  3b: 1;  3c: 1", "5"],
 [QL[3], "4a: 1 per line (3);  4b: 1;  4c: 1", "5"],
 [QL[4], "5a: 1;  5b: 1", "2"],
 [QL[5], "6a: 1 per line (3);  6b: 1;  6c: 1", "5"],
 [QL[6], "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7"],
 ["Total", "", "34"],
]
TG_RUBRIC = [
 ["Points", "What earns it"],
 ["1 point: uses the data", "Says that iron has +2 in FeCl₂ and FeSO₄ but +3 in FeCl₃ and Fe₂(SO₄)₃. Or says that in Fe₂(SO₄)₃ three sulfates give 6−, shared by two iron atoms, so each iron is +3, not +2. Or says that magnesium is +2 but iron is not always +2."],
 ["1 point: draws the conclusion", "Iron can have more than one oxidation number (+2 and +3). The formula, with the rule that the oxidation numbers add up to zero, shows which one it has in a compound."],
 ["1 point: names valid extra evidence", "For example: check another iron compound, such as FeO and Fe₂O₃ (rust); check copper (Cu₂O and CuO); compare the colours of iron(II) and iron(III) solutions, or of the precipitates with sodium hydroxide (Lesson 10); check whether magnesium forms any other compound."],
]

def build_teacher_guide(d):
    ps = list(d.paragraphs); T = d.tables
    assert ps[4].text.startswith("1  Before") and ps[16].text.startswith("2  How") and ps[25].text.startswith("3  Question") and ps[33].text.startswith("4  Answer")
    for i, q in enumerate(QL): assert ps[26 + i].text.startswith(f"Question {i + 1}.") if i < 7 else True
    st = lambda i, s: set_text(ps[i], s)
    st(1, "Teacher Guide: The Periodic Table Pre/Post Assessment")
    st(2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.3 The Periodic Table  ·  Use with the Question Booklet and Answer Sheet")
    st(3, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)")
    st(6, "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 16. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.")
    st(10, "Posttest: one session AFTER Lesson 16. It does not replace the Final Explanation, which is the unit’s summative task.")
    st(13, "Not tested on paper: the hands-on and card work (sorting the Element Cards, building electron arrangements and ions from counters, dot-and-cross diagrams, the Valency and Oxidation Number Cards and the Zero-Sum game, the iron and copper colour experiment and the Oxidation Number Ladder, the formula and balancing practice circuits, the sodium and water demonstration or video, and the Class Model poster). Assess these by observation during the lessons. The paper items test the reasoning behind them.")
    st(14, "Learners do not need a calculator. In Question 5 the criss-cross method is given and the numbers are 1 and 2.")
    st(15, "Items test ideas that are in the KICD design and were taught in a named lesson; the lesson plans are the reference. One line goes a little beyond KICD’s ‘first 20 elements’: line 4a ii (Lesson 16) uses strontium, whose arrangement (2,8,18,8,2) is given in the question; KICD’s experience ‘predict the type of ion formed from a given electron arrangement’ has no such limit. Not tested: the way reactivity changes down a group (KICD only asks learners to mention the families), the rule ‘group = outer electrons + 10’ for groups 13 to 18, the colours and precipitates of Lesson 10, and state symbols. Question 7 offers colours only as possible evidence in the written answer.")
    st(21, "Question 5 is a calculation-style item (the answer, then the correct working). Question 7 is an argument from data, with Agree/Disagree, one choice from the data, and one short written answer.")
    st(24, "Outcome e is an attitude (‘appreciate’). It is not scored, but Question 1 tests the history it rests on. Lessons 10, 12 and 15 have no line of their own: Lesson 10 (the colour experiment) appears only as possible evidence in 7c, and Lessons 12 and 15 (graded practice) repeat the ideas of Lessons 8 to 11 and 13 and 14.")
    for i, (t, q) in enumerate(zip(Q_TITLES, range(1, 8))): st(26 + i, f"Question {q}.  {t}")
    st(36, "Question 5 working: calcium has valency 2 and nitrate has valency 1. Swap the numbers: calcium gets 1 and nitrate gets 2, giving Ca₁(NO₃)₂. Leave out the 1 and keep the brackets round the radical: Ca(NO₃)₂. Check: 1 × (+2) + 2 × (−1) = 0. Wrong answers: CaNO₃ joins one of each (M8); CaNO₃₂ leaves out the brackets (calc); Ca₂NO₃ keeps the valencies in place (calc).")
    # tables
    fill_table(T[1], TG_MAP[1:])
    for k, (a, b, c) in enumerate(TG_NOTES):
        fill_table(T[2 + k], [["What it checks", a], ["Watch for", b], ["If many miss it", c]], header_rows=0)
    fill_table(T[9], [[p, c, w] for p, c, w in KEY])
    fill_table(T[10], [[c[0], c[1], CODE_ROW_TG[c[0]]] for c in CODES])
    fill_table(T[11], [[c[0], c[3], ""] for c in CODES])
    set_text(T[12].rows[4].cells[1].paragraphs[0], "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: heavier atoms come later in the table; atoms want electrons).")
    fill_table(T[13], TG_POINTS[1:])
    fill_table(T[14], TG_RUBRIC[1:])
    st(49, "A learner who chose Njeri or Halima can still earn the evidence point if the evidence would genuinely test a claim.")
    footers(d, "The Atom", "The Periodic Table")

# ---------------------------------------------------------------- BUILD LOG
COVERAGE = [
 ["a) relate the position of an element in the periodic table to its electron arrangement", "L2, L3, L4 (L5)", "Group = column, period = row (L2); energy-level and s and p arrangements of H to Ca; period = occupied energy levels, group = outer electrons (L3); families by outer electrons (L4).", "Yes: Q2 (also Q1)"],
 ["b) illustrate ion formation of elements", "L5, L6, L7", "Full outer level and stability (L5); cations and anions, dot-and-cross, noble-gas arrangements of ions (L6); charges as oxidation numbers (L7).", "Yes: Q3, Q4"],
 ["c) derive the formulae of compounds", "L7 to L12", "Valency (L7, L8), oxidation numbers and Roman numerals (L9), iron and copper (L10), radicals and brackets (L11), graded practice (L12).", "Yes: Q5, Q7"],
 ["d) write balanced equations for chemical reactions", "L13, L14, L15", "Word to symbol equations (L13); balancing with coefficients, Na, K, Li, Al, Ca (L14); graded practice (L15).", "Yes: Q6"],
 ["e) appreciate the role of electron arrangement in the development of the periodic table", "All (L1, L2, L16)", "Attitude.", "Not scored. The history it rests on is tested in Q1."],
 ["Content: development of the periodic table (groups and periods)", "L1, L2, L3", "Element Cards, Mendeleev 1869 (gaps), Moseley 1913 (atomic number), groups and periods for H to Ca.", "Yes: Q1, Q2"],
 ["Content: ion formation (oxidation number, valency, radicals)", "L5 to L11", "As (b) and (c).", "Yes: Q3, Q4, Q5, Q7"],
 ["Content: formulae and chemical equations", "L8 to L15", "As (c) and (d).", "Yes: Q5, Q6, Q7"],
 ["Content limit: ‘(mention alkali metals, alkaline earth metals, halogens, noble gases and transition elements)’", "L4", "The unit names the five families and links each to its outer electrons; it also teaches the reactivity trend (Li < Na < K) and Mg and Ca.", "Mention only. Q2 and Q3 use the families only through outer electrons; the reactivity trend is not tested."],
 ["Experience: brainstorm on the historical development; arrange the first 20 elements into groups and periods", "L1, L2", "Card sort; Mendeleev to Moseley; arranging H to Ca by atomic number.", "Yes: Q1 (reasoning). The card sort is practical: not tested."],
 ["Experience: identify the chemical families of elements; discuss the stability of atoms (loss or gain of electrons)", "L4, L5", "Family Table; electron-counter card sort for He, Ne, Ar, Na, Mg, O, Cl.", "Yes: Q2, Q3"],
 ["Experience: predict the type of ion from a given electron arrangement (cation and anion); write the electron arrangement of ions in s and p notation", "L6 (L16)", "Na⁺, Mg²⁺, Al³⁺, O²⁻, F⁻, Cl⁻, K⁺, Ca²⁺; s and p notation of ions; strontium prediction in L16.", "Yes: Q4 (4b is in s and p notation; 4a ii uses strontium)"],
 ["Experience: relationship between valency and oxidation number; infer both from the electron arrangement", "L7", "Valency is unsigned, oxidation number is signed; Na +1, Mg +2, Al +3, Cl −1, O −2.", "Yes: Q7 (oxidation number); valency is used in Q5."],
 ["Experience: discuss elements with variable oxidation numbers", "L7, L9, L10", "Fe 2+ and 3+, Cu 1+ and 2+; Roman numerals; the colour experiment and the Oxidation Number Ladder (L10).", "Yes: Q7. The colours and the ladder are practical: not tested."],
 ["Experience: practise writing formulae using valencies, oxidation states and radicals", "L8 to L12", "Criss-cross method; zero-sum game; radicals NO₃⁻, OH⁻, SO₄²⁻, CO₃²⁻, NH₄⁺, PO₄³⁻.", "Yes: Q5, Q7"],
 ["Experience: write balanced chemical equations for simple chemical reactions", "L13 to L15", "Coefficients only; atom tables; state symbols.", "Yes: Q6. State symbols are not tested."],
 ["Beyond the KICD wording: strontium (atomic number 38, arrangement 2,8,18,8,2); reactivity trend down a group; groups 13 to 18 = outer electrons + 10; colours and precipitates of iron and copper compounds; state symbols; criss-cross for covalent compounds (H₂O, NH₃, CH₄)", "L3, L4, L8, L10, L12, L13 to L16", "Taught in the lesson plans.", "Mostly not tested. Strontium: only the ion (line 4a ii, arrangement given). See Section 4."],
]
UNIT_PROBLEMS = [
 "•  Lesson count conflict. KICD: ‘The Periodic Table (30 lessons)’. Unit: ‘14 single lessons × 40 minutes + 2 double lessons (Lessons 10 and 16) × 80 minutes = 560 + 160 = 720 minutes total’, 16 lessons. The test refers to the unit’s Lessons 1 to 16 and was built from the sequence as it stands. Teachers answered the Chemistry review items for 1.3 and added no lessons: the current plans are final for the purpose of this test.",
 "•  The unit’s learning outcomes (a to e) and content list match KICD’s wording. No conflict was found there.",
 "•  Beyond KICD’s ‘first 20 elements’: Lessons 12 and 16 use strontium (atomic number 38, arrangement 2,8,18,8,2, Period 5). KICD’s experience reads ‘arrange the first 20 elements of the periodic table into groups and periods’, but ‘predict the type of ion formed from a given electron arrangement of an atom’ has no limit. Line 4a ii tests only the ion, with the arrangement given in the question.",
 "•  Beyond the 1.3 content limit ‘(mention alkali metals, alkaline earth metals, halogens, noble gases and transition elements)’: Lesson 4 teaches the reactivity trend (‘Reactivity of alkali metals with water increases down the group: Li < Na < K’) and compares Mg and Ca. KICD asks only to mention the families here; the Group 1 and Group 2 reactions belong to Sub-Strand 1.5 Periodicity. Not tested.",
 "•  Lesson 3 teaches ‘groups 13 to 18 = outer electrons + 10 (He, with 2 outer electrons, is in group 18)’. KICD gives no rule for numbering groups. Not tested; Q2 uses only Group 1 and the period rule.",
 "•  Lesson 10 (the colour experiment) uses dilute sodium hydroxide, solutions of iron and copper salts and an optional hydrogen peroxide demonstration, and teaches colours and precipitates (Fe(OH)₂, Fe(OH)₃, Cu(OH)₂). KICD says only ‘discuss elements with variable oxidation numbers’. The colours are not tested; they are accepted as evidence in the written answer 7c.",
 "•  Lesson 8 applies the criss-cross method to covalent compounds (H₂O, NH₃, CH₄), whose bonding is the subject of Sub-Strand 1.4. The test uses only ionic compounds.",
 "•  State symbols (s), (l), (g), (aq) are taught in Lessons 13 to 15 and are not in KICD’s wording. Not tested.",
 "•  Atomic masses are rounded in the unit (argon 40, potassium 39; real values about 39.95 and 39.10). The order puzzle still holds, so there is no internal error. Q1 uses the unit’s rounded values.",
 "•  Safety: the unit says potassium must NOT be demonstrated in school and that only a trained teacher may use a rice-grain piece of sodium or lithium behind a screen. Q6 refers only to a video. No item describes an unsafe practice as good.",
 "•  Spelling: the unit writes ‘sulfate’ (30 uses in the data module, ‘sulphate’ never). The test follows the unit’s word, which is also the current British standard.",
 "•  Many ARES resource links in the unit are marked as related topics that are not an exact match. They were not used. The full activity steps and teacher moves in each lesson’s framework were not read line by line.",
]
ASSUMPTIONS = [
 "•  Pretest and posttest are identical, and the test refers to Lesson 16 as the end of the unit (the unit’s count), not KICD’s 30.",
 "•  KICD numbering is used in all labels: ‘KICD Sub-Strand 1.3 The Periodic Table’. The repository folder is SS1.3_The_Periodic_Table; the file names use the repository title.",
 f"•  Permanent ID rule (coordination issue 23): the unit’s unitId {UNIT_ID} is printed in the Teacher Guide header and in this log. It was read from META.unitId in generators/data/chem_1_3_data.js.",
 "•  The answer sheet follows the Pressure sheet exactly (name, admission number, class, PRE/POST, circling grid, one written box); only its title changed. The keys are by line, so they will carry over to a redesigned sheet.",
 "•  Pattern C. KICD 1.3 contains no numerical calculation. The nearest item is deriving a formula, so Q5 uses the Pattern C structure (the answer, then the correct working) for the criss-cross method, with real arithmetic: swapping the valencies and checking that 1 × (+2) + 2 × (−1) = 0. The wrong answers come from real errors (joining one of each; keeping the valencies in place; leaving out brackets). A teacher may judge that this is not a calculation; the structure (2 lines) is the same either way.",
 "•  The method is GIVEN in Q5 (swap, subscripts, drop 1, brackets). KICD says ‘derive’ and ‘practise writing formulae’, and Lessons 8 and 11 teach the steps; a teacher may judge that learners should recall them, which would make Q5 harder.",
 "•  Q4 4b and 4c are written in s and p notation because KICD asks learners to ‘write electron arrangement of ions using s and p notation’. Other questions give arrangements in energy-level form (2,8,1), which is the form the unit uses in Lessons 3 to 7.",
 "•  Q2 mentions only that the three metals ‘fizz strongly’. The reactivity order and the family names are not used as answers, because KICD only asks to mention the families. ‘Alkali metals’ appears once, in a wrong option (2c C).",
 "•  Ion charges are written with signs after the number (Mg²⁺, O²⁻), oxidation numbers with the sign first (+2, −1), as the unit does in Lessons 6 and 7.",
 "•  Subscripts and superscripts are real Unicode characters (for example Ca(NO₃)₂ and 1s² 2s² 2p⁶), not formatting, so they survive any converter. Teachers should still check one printed copy.",
 "•  Q6 refers only to a video; learners are never asked to imagine doing the reaction. Wrong options in 6b are chosen so that every one is unbalanced (checked by script); no wrong option is a balanced equation.",
 "•  Q7 uses the words ‘oxidation number’, ‘compound’ and ‘sulfate’ only; it never uses the word ‘variable’, so the word does not give the answer away. The rule ‘oxidation numbers add up to zero’ is stated in the stem because the unit teaches it (Lesson 9) and the data need it.",
 "•  Words outside KICD and the unit, used only in the situations: video, fizz, dropped, farm shop, tea farm, gates, roofing sheets (in the unit, Lesson 7), rust (in the unit, Lesson 7), jua kali (in the unit, Lesson 7), fertiliser (in the unit, Lesson 11), disinfect (in the unit, Lesson 1). All other terms come from KICD or the unit.",
 "•  Kenyan places: Kisumu, Kericho, Nairobi, Mombasa. Names: Wanjiku and Otieno (in the unit’s examples), Mwalimu Achieng (the unit’s teacher), Njeri, Kiplagat, Halima.",
 "•  KICD levels are given for the five bundle questions (1, 2, 3, 4, 6). Q5 and Q7 are points only; no level rule was invented for them. Overall cut-offs are the exemplar’s (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
]
INVENTED = [
 ["Where", "Value", "Why it is realistic"],
 ["Q1 stem", "Argon: atomic number 18, relative atomic mass 40. Potassium: 19 and 39. Li, Na, K: 7, 23, 39.", "The unit’s own rounded values (Lesson 1). Real values: Ar 39.95, K 39.10."],
 ["Q2 stem", "Li 2,1; Na 2,8,1; K 2,8,8,1", "Real arrangements, as in Lesson 3. Sodium has 3 energy levels (Period 3, Group 1)."],
 ["Q3 stem", "Ne 2,8; Ar 2,8,8; Na 2,8,1; Cl 2,8,7", "Real, as in Lesson 5. Chlorine gains 1 to reach 2,8,8."],
 ["Q4 stem and options", "Mg: 12 electrons, 1s² 2s² 2p⁶ 3s². Options total 14, 12, 10 and 11 electrons. O 2,6. Sr 2,8,18,8,2 (38 electrons, 2 outer).", "Real. Mg²⁺ has 10 electrons and matches neon (Lesson 6). Option A is Mg with 2 electrons gained (14), B keeps all 12, D has lost 1 (11). Checked by script."],
 ["Q5", "Calcium valency 2; nitrate valency 1; Ca(NO₃)₂", "Real. Total charge 1 × (+2) + 2 × (−1) = 0. Calcium nitrate is a real fertiliser (Lesson 11 uses Ca(NO₃)₂)."],
 ["Q6", "Na + H₂O → NaOH + H₂ (left: Na 1, H 2, O 1; right: Na 1, O 1, H 3). Answer: 2Na + 2H₂O → 2NaOH + H₂ (Na 2, H 4, O 2 on both sides).", "Real reaction (Lesson 14). Wrong options: A has H 2, O 2 against H 3, O 1; B has Na 1, H 2, O 1 against Na 2, H 4, O 2; D has H 2 against H 5. All unbalanced (checked by script)."],
 ["Q7 table (sample data)", "FeCl₂: −2, Fe +2. FeCl₃: −3, Fe +3. FeSO₄: −2, Fe +2. Fe₂(SO₄)₃: −6 over 2 iron atoms, Fe +3. MgCl₂: −2, Mg +2.", "All five are real compounds with the oxidation numbers the unit teaches (Lessons 7, 9, 11, 13). Total non-metal charge ÷ number of metal atoms = oxidation number in every row (checked by script). Fe₂(SO₄)₃ is the transfer: the lessons give Fe³⁺ and SO₄²⁻ but never write this formula. The table is labelled ‘sample data’."],
]
SELFCHECK = [
 ["Check", "Result and evidence"],
 ["Every question tests a KICD outcome; nothing beyond KICD is tested.", "Done, with one scoped exception: line 4a ii (strontium, arrangement given; Lesson 16) goes beyond KICD’s ‘first 20 elements’ but inside the experience ‘predict the ion from a given electron arrangement’. Map in Section 2 and the Teacher Guide. The reactivity trend, group numbering beyond Group 1, colours and state symbols are not tested."],
 ["Every term used appears in the KICD design or the unit.", "Done, with the everyday words listed in Section 5."],
 ["28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.", "Done. 31 circled lines; one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34)."],
 ["Answer sheet fits on ONE A4 page.", "Checked by the checker script (converted to PDF)."],
 ["Correct answers spread across A–D (no letter above 40%).", "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5a, 5b, 6b, 6c, 7b): ACBDDACBBACDB. Shares: A 3/13 = 23%, B 4/13 = 31%, C 3/13 = 23%, D 3/13 = 23%. The ‘BEST’ answers are in different positions (1b A, 2b B, 3b D, 4b C, 6b C). The correct option is not the longest in any lettered item (checked by script and by the checker)."],
 ["True/False order varies between bundles.", "Done. Q1 F T F; Q2 T F T; Q3 F F T; Q4 F T T; Q6 T F F. Q7a: D A D."],
 ["Every wrong option has a misconception code.", "Done. Each wrong option and each True/False line has exactly one code in the key (checked by script)."],
 ["All contexts Kenyan; British spelling; SI units; constants stated.", "Done. No constants or units are needed: formulae, charges and arrangements only."],
 ["Every calculation re-worked by hand; every answer key entry double-checked.", "Done. Q5: swap 2 and 1 → Ca₁(NO₃)₂ → Ca(NO₃)₂; 1 × (+2) + 2 × (−1) = 0. Q4: Mg 12 electrons; Mg²⁺ has 12 − 2 = 10 = 1s² 2s² 2p⁶; Mg²⁻ 14; Mg⁺ 11. Q6: 2Na + 2H₂O → 2NaOH + H₂ has Na 2, H 4, O 2 each side. Q7: −6 ÷ 2 = −3 per iron… i.e. each iron +3, since 2 × (+3) + 3 × (−2) = 0. All re-run by the build script."],
 ["Data tables realistic and labelled ‘sample data’.", "Done (Q7b); see Section 6."],
 ["No item depends on a practice KICD advises against.", "Done. Q6 refers only to a video. KICD gives no safety limit for this sub-strand."],
 ["Build log lists all unit problems, assumptions and invented numbers.", "Done (Sections 4, 5, 6)."],
]
SELFCHECK[9][1] = SELFCHECK[9][1].replace("−6 ÷ 2 = −3 per iron… i.e. each iron +3, since", "6 ÷ 2 = 3, so each iron is +3, since")
JUDGE = [
 "•  Q5 is a formula derivation, not a numerical calculation (KICD 1.3 has none). Is it right as the unit’s Pattern C question? The method is given; should learners recall it?",
 "•  Q4 4b and 4c use s and p notation, as KICD asks for ions. Are the superscripts clear on a printed page, and is it fair for every learner, or only for the learners who met the notation in Lessons 3 and 6?",
 "•  Q4 4a ii uses strontium (38 electrons, arrangement given). The unit teaches this prediction in Lesson 16, but KICD limits the arranging work to 20 elements. Is it too far?",
 "•  Q7 uses iron(III) sulfate, Fe₂(SO₄)₃, which no lesson writes out. Is the transfer fair, given that learners meet Fe³⁺ and SO₄²⁻ in Lessons 7 and 11?",
 "•  Lessons 10 (colour experiment), 12 and 15 (practice) have no line of their own. Lesson 13 (word to symbol equations) appears only in Q6’s stem and line 6a ii. Is the spread across 16 lessons enough, or should Q6 test state symbols or word equations?",
 "•  The unit teaches the reactivity trend of Group 1 (Lesson 4), which KICD 1.3 only asks learners to ‘mention’. It is not tested; teachers may want it tested after Sub-Strand 1.5.",
 "•  Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes).",
]
COVER_LESSON = {
 1: "Q1 1b and 1c (the argon and potassium puzzle; M1, SF); Q2 2b (lithium, sodium and potassium alike despite their masses; M3). Sorting by properties and the DQB launch are not asked.",
 2: "Q1 1a, 1b, 1c (Mendeleev’s gaps, Moseley, groups and periods; M1, M2, M3).",
 3: "Q2 2a (period from energy levels, group from outer electrons; M2); Q4 4b (s and p notation of the ion).",
 4: "Q2 2a iii, 2b, 2c (families alike because of outer electrons; M2, M3, SF); Q3 3a i (noble gases not unreactive because they are light; M4).",
 5: "Q3 3a, 3b, 3c (full outer level, loss and gain; M4, M5, M6, SF).",
 6: "Q4 4a, 4b, 4c (cations, anions, charge and arrangement of the ion; M5, M6).",
 7: "Q7 7a, 7b (oxidation number, one fixed value; M7). Valency is used in Q5.",
 8: "Q5 5a, 5b (criss-cross from valencies; M8, calc).",
 9: "Q7 7a, 7b (oxidation numbers add up to zero; Roman numerals in the compound names; M7).",
 10: "No line of its own. Q7 7c, if a learner offers the colours of iron(II) and iron(III) compounds as evidence.",
 11: "Q5 5a, 5b (the nitrate radical, brackets; M8, calc); Q7 table (the sulfate radical).",
 12: "No line of its own (graded practice repeats Lessons 8 to 11): Q5 and Q7 draw on it.",
 13: "Q6 stem (a word equation turned into symbols) and 6a ii (is the given equation balanced?; M9).",
 14: "Q6 6a, 6b, 6c (balancing sodium and water with coefficients only; M9, SF).",
 15: "No line of its own (graded practice repeats Lesson 14).",
 16: "Q4 4a ii (the strontium prediction; M5). The whole test is the capstone.",
}

def main():
    os.makedirs(DST, exist_ok=True)
    for k in KINDS:
        src = glob.glob(SRC + f"*{k}_v2.docx")[0]
        d = docx.Document(src)
        if k == "QuestionBooklet":
            ps = list(d.paragraphs)
            assert len(ps) == 111
            for p, txt in zip(ps, BOOKLET):
                set_text(p, txt)
            tb = d.tables[0]
            fill_table(tb, BOOK_TABLE)
            for c, txt in zip(tb.rows[0].cells, BOOK_TABLE_HEAD): set_text(c.paragraphs[0], txt)
            footers(d, "The Atom", "The Periodic Table")
        elif k == "AnswerSheet":
            set_text(d.paragraphs[0], "ANSWER SHEET  ·  The Periodic Table (Chemistry Grade 10)")
            footers(d, "The Atom", "The Periodic Table")
        elif k == "TeacherGuide":
            build_teacher_guide(d)
        else:
            build_log_doc(d)
        out = DST + os.path.basename(src).replace("The_Atom", "The_Periodic_Table")
        d.save(out); print("wrote", out)
    write_codes_json()

def build_log_doc(d):
    ps = list(d.paragraphs); T = d.tables
    heads = {4: "1  Files used", 5: "2  KICD coverage", 6: "3  Misconceptions", 10: "4  Unit problems", 21: "5  Assumptions", 38: "6  Invented", 40: "7  Step 7", 41: "8  For the teacher", 49: "9  Hand-over", 51: "10  Lesson IDs", 53: "11  v2 changes", 58: "12  Code changes", 61: "13  Lesson coverage", 63: "14  For the teacher"}
    for i, h in heads.items(): assert ps[i].text.startswith(h), (i, ps[i].text[:30])
    st = lambda i, s: set_text(ps[i], s)
    st(1, "Build Log: The Periodic Table Pre/Post Assessment (v2)")
    st(2, "Chemistry Grade 10  ·  KICD Sub-Strand 1.3 The Periodic Table  ·  Built by Claude (P1), 6 December 2026. First build under Guide v2.0: there is no v1 of this unit.")
    st(3, f"Unit ID (META.unitId in chem_1_3_data.js): {UNIT_ID}")
    fill_table(T[0], BL_FILES[1:]); fill_table(T[1], COVERAGE)
    st(7, BL_P7); st(8, BL_P8); st(9, BL_P9)
    # paragraph blocks (use the original object list, so indices stay valid)
    set_block(ps, 11, 20, UNIT_PROBLEMS)
    set_block(ps, 22, 37, ASSUMPTIONS)
    fill_table(T[2], INVENTED[1:])
    fill_table(T[3], SELFCHECK[1:])
    set_block(ps, 42, 48, JUDGE)
    st(50, "Built: Chemistry KICD Sub-Strand 1.3 The Periodic Table (this set; a first build under Guide v2.0, with no v1). Skipped: all other units. Mathematics is not covered by this guide. The set is a draft for teacher review and sign-off; it has not been uploaded to Drive. The Teacher Guide and this log were written together with data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_3_codes.json, which lists each code with its lessons and question lines for the later checks for understanding.")
    fill_table(T[4], [[str(i + 1), l[0], l[1]] for i, l in enumerate(LESSONS)])
    # sections 11 and 12 (v2 changes, code changes) and 14 do not apply to a first build: remove; section 13 becomes 11
    for i in list(range(53, 61)) + list(range(63, 68)):
        ps[i]._p.getparent().remove(ps[i]._p)
    st(61, "11  Lesson coverage (by permanent lessonId)")
    fill_table(T[5], [[str(i + 1), LID[i + 1], COVER_LESSON[i + 1]] for i in range(16)])
    st(62, "Weakest links: Lessons 10, 12 and 15 have no line of their own (the colour experiment and the two practice lessons); Lesson 13’s word equations are tested only in Q6’s stem and line 6a ii; Lesson 7’s valency is tested only through Q5 and Q7; Lesson 16 is tested only by the strontium line (4a ii). If lessons are added or renumbered, re-check the lesson numbers in the Teacher Guide and Section 10.")
    footers(d, "The Atom", "The Periodic Table")

BL_FILES = [
 ["Input", "File and notes"],
 ["Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (version 2.0, approved 3 December 2026). Followed as written. This is a FIRST build under Guide v2.0: no v1 of The Periodic Table exists, so the set was written new and carries the _v2 suffix of the guide version. The guide’s work plan lists Chemistry 1.3 The Periodic Table as not yet built. Mark’s earlier answers were applied: KICD numbering is authoritative; the answer sheet keeps the Pressure format; inputs and outputs stay in the repository; Mathematics is not in scope."],
 ["Unit (lesson sequence)", f"generators/data/chem_1_3_data.js (META.unitId {UNIT_ID}; sixteen lessons numbered 1 to 16; the source of truth, read on 6 December 2026) and its rendering data/outputs/v2/Chemistry/SS1.3_The_Periodic_Table/Chemistry_The_Periodic_Table_CBE_LessonSequence.docx, modified 6 December 2026 10:22 (the data module was read, not the docx). No file starting ‘Codex_’ and no Archive folder was used. The unit’s own title line reads ‘Sub-Strand 1.3 (16 Lessons)’. The Chemistry_The_Periodic_Table_quiz.json and the Final Explanation were not used. The purpose, knowledge and overview of every lesson were read in full, and the lines on misconceptions in each framework. Teachers answered the Chemistry review items for 1.3: no extra lessons were added, so the current plans are final for this test."],
 ["KICD", "data/raw/curriculum_pdfs/Grade10_Chemistry_CBE_Curriculum.pdf, Strand 1.0 Inorganic Chemistry, Sub-Strand 1.3 The Periodic Table (30 lessons), read as text with pdftotext. KICD gives no ‘include’, ‘exclude’ or ‘omit’ limits for this sub-strand. The only limit is in the content list: ‘Formulae and chemical equations (mention alkali metals, alkaline earth metals, halogens, noble gases and transition elements)’, and the experience ‘arrange the first 20 elements of the periodic table into groups and periods’."],
 ["Template and exemplars", "Structural template: data/pre_post_assessments/Chemistry_The_Atom_v2/ (seven questions: five bundles, one calculation-style item, one argument item; 31 lines; 34 points). It fits best because KICD 1.3 has a formula-derivation item that suits Pattern C, and the 16 lessons spread well over five bundles plus one Pattern C and one Pattern B question. Chemistry Acids and Bases v2 (no calculation item) and Introduction to Salts v2 (29 lines, 32 points) were the other candidates. All questions, options, tables, codes and notes were replaced by data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_3.py; no question was copied. The Atom v2 files were only read."],
 ["Style models", "Carbon TIME PDFs were not read for this unit; the bundle pattern (True/False, choose, give the reason, written reasoning) was taken from the finished sets."],
 ["Calculation check", "The build script re-checks before it writes: the electron count of every Q4 option (Mg 12; options 14, 12, 10, 11), the charge balance of Ca(NO₃)₂ and Fe₂(SO₄)₃, the atom counts of every Q6 equation (only 2Na + 2H₂O → 2NaOH + H₂ is balanced), and every Q7 table row (non-metal charge ÷ metal atoms). Hand working is in Sections 6 and 7."],
]
BL_P7 = "Nine misconception codes (M1 to M9) plus SF and calc. They are listed with the unit lessons in the Teacher Guide, Section 5. The unit itself names several of them in its lesson frameworks, and the guide quotes them: ‘heavier atoms must always come later’ (L2), ‘period means column’ and ‘groups are rows’ (L2), confusing total electrons with outer electrons (L3), ‘mass decides reactivity’ and ‘noble gases are unreactive because they are light’ (L4), ‘atoms always gain electrons’ and ‘the nucleus changes’ (L6), ‘valency and oxidation number are exactly the same thing’ and ‘all metals form one ion’ (L7), ‘balancing means editing subscripts’ (L14), and ‘Sr+ formed’ (L16)."
BL_P8 = "Seven questions: 1 Sorting the Element Cards (development, groups and periods), 2 Lithium, Sodium and Potassium in Water (a; families), 3 Neon and Argon Do Nothing (a, b; stability), 4 Making Ions (b), 5 Calcium Nitrate for the Tea Farm (c; the calculation-style item), 6 Sodium Meets Water (d), 7 Rust and Iron Compounds (c; the argument item). Pattern A for Q1, Q2, Q3, Q4 and Q6; Pattern C once (Q5); Pattern B once (Q7)."
BL_P9 = "Anchoring phenomenon (why elements of very different mass behave alike, and why neighbours and the unreactive gases differ) is used in Q1 (element cards, argon and potassium), Q2 (lithium, sodium and potassium in water) and Q3 (neon and argon). Supporting phenomena used: sodium chloride (Q4), chlorine in Nairobi and Mombasa water (Q3), fertiliser on Kericho farms (Q5), the sodium and water video (Q6), rust on roofing sheets (Q7). Transfer situations never taught: strontium (Q4 4a ii; the unit teaches its prediction in Lesson 16, but learners have not studied the element) and iron(III) sulfate, Fe₂(SO₄)₃ (Q7), a formula that no lesson writes out."

def write_codes_json():
    lines = {c[0]: [] for c in CODES}
    for part, cor, why in KEY:
        if part == "7c": continue
        if re.match(r"^[A-D]\b", cor):
            for letter, code in re.findall(r"([A-D]):\s*(\S+)", why): lines[code].append(f"{part} {letter}")
        else:
            for item, code in re.findall(r"([ivx]+):\s*(\S+)", why): lines[code].append(f"{part} {item}")
    out = {"module": "chem_1_3", "unit": "Chemistry The Periodic Table", "unitId": UNIT_ID, "set": "data/pre_post_assessments/Chemistry_The_Periodic_Table_v2/",
           "note": "Each line is a question line of the booklet (part + item letter or roman numeral). A line carries the code when the learner chooses that wrong option or gives the wrong True/False/Agree/Disagree answer.",
           "codes": [{"id": c[0], "wording": c[1], "lessons": c[2], "lessonIds": [LID[n] for n in c[2]], "lines": lines[c[0]]} for c in CODES]}
    p = SRC_DIR + "prepost_v2_chem_1_3_codes.json"
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("wrote", p)

if __name__ == "__main__": main()
