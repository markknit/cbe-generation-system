#!/usr/bin/env python3
"""Build Mathematics_Indices_and_Logarithms_v2 (module math_1_2, unit ARES-U-RMM3PZ0P) from the finished Physics Energy/Work/Power/Machines v2 set
(same structure: 5 bundles, 1 calculation, 1 argument item; 31 lines, 34 points). ALL text is replaced; layout, tables and styles are kept.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_math_1_2.py   (from repo root; python-docx from venv)"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import sys, os, re, copy, glob, json
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import R, set_text, module_lessons, ROOT
import docx
from docx.table import Table, _Row
from docx.text.paragraph import Paragraph

SRC = R + "Physics_Energy_Work_Power_and_Machines_v2/"
DST = R + "Mathematics_Indices_and_Logarithms_v2/"
UNIT_ID = "ARES-U-RMM3PZ0P"
KINDS = ("QuestionBooklet", "AnswerSheet", "TeacherGuide", "BuildLog")

# ---------------------------------------------------------------- helpers
def body_paras(d):
    """non-empty paragraphs that are direct children of the body, in order"""
    return [Paragraph(ch, d) for ch in d.element.body.iterchildren() if ch.tag.endswith("}p") and Paragraph(ch, d).text.strip()]

def set_all(d, new):
    ps = body_paras(d)
    assert len(ps) == len(new), f"paragraph count {len(ps)} != {len(new)}"
    for p, n in zip(ps, new):
        if n is not None: set_text(p, n)

def directives(d, items):
    """sequential: each (startswith, new) finds the next body paragraph at/after the pointer that starts with the prefix"""
    ps = body_paras(d); i = 0
    for pre, new in items:
        while i < len(ps) and not ps[i].text.startswith(pre): i += 1
        if i >= len(ps): sys.exit(f"directive not found: {pre[:60]}")
        set_text(ps[i], new); i += 1

def fill_table(t, rows, clone=1):
    """rows = list of lists (None = keep cell). Row 0 is the header. Adds/removes data rows (clone row index `clone`) to match."""
    while len(t.rows) < len(rows):
        t.rows[-1]._tr.addnext(copy.deepcopy(t.rows[clone]._tr))
    while len(t.rows) > len(rows):
        t._tbl.remove(t.rows[-1]._tr)
    for r, vals in zip(t.rows, rows):
        cells = []
        for c in r.cells:
            if not cells or c._tc is not cells[-1]._tc: cells.append(c)
        for c, v in zip(cells, vals):
            if v is None: continue
            set_text(c.paragraphs[0], v)
            for p in c.paragraphs[1:]: set_text(p, "")

def set_paras(d, start_prefix, newtexts):
    """replace the run of consecutive body paragraphs beginning with the paragraph that starts with start_prefix (run ends at a table or a numbered heading)"""
    kids = list(d.element.body.iterchildren())
    start = None
    for k, ch in enumerate(kids):
        if ch.tag.endswith("}p") and Paragraph(ch, d).text.startswith(start_prefix): start = k; break
    if start is None: sys.exit(f"run start not found: {start_prefix}")
    run = []
    k = start
    while k < len(kids) and kids[k].tag.endswith("}p"):
        t = Paragraph(kids[k], d).text
        if k > start and re.match(r"^\d+\s\s", t): break
        run.append(kids[k]); k += 1
    proto = run[-1] if len(run) > 1 else run[0]
    while len(run) < len(newtexts):
        new = copy.deepcopy(proto); run[-1].addnext(new); run.append(new)
    while len(run) > len(newtexts):
        run[-1].getparent().remove(run[-1]); run.pop()
    for ch, n in zip(run, newtexts): set_text(Paragraph(ch, d), n)

def add_section(d, heading_proto_prefix, body_proto_prefix, heading, paras):
    """append a heading + paragraphs at the end of the body, cloned from existing ones"""
    ps = body_paras(d)
    hp = [p for p in ps if p.text.startswith(heading_proto_prefix)][0]
    bp = [p for p in ps if p.text.startswith(body_proto_prefix)][0]
    sect = d.element.body[-1]
    h = copy.deepcopy(hp._p); sect.addprevious(h); set_text(Paragraph(h, d), heading)
    for t in paras:
        b = copy.deepcopy(bp._p); sect.addprevious(b); set_text(Paragraph(b, d), t)

# ---------------------------------------------------------------- the content (ONE source for booklet, key, codes json)
# lines: part -> (correct, {wrong letter: code})
Q = {}
BOOKLET = []   # filled below
def mc(part, stem, opts, correct, codes):
    Q[part] = dict(stem=stem, opts=opts, correct=correct, codes=codes)

SP = " "  # thin space is not used; plain spaces are used for thousands as in the lessons
TITLE = "Indices and Logarithms"

# ---- Q1
Q1_STEM = "At a tea estate in Kericho, one tea plant gives 2⁵ grams of processed tea in one harvest cycle. The manager expects 2⁶ grams from each plant next season."
Q1a = ["2⁵ means 2 × 5.", "2⁶ grams is double 2⁵ grams.", "In 2⁵, the base is 5 and the exponent is 2."]
Q1b = ["10", "25", "32", "16"]
Q1c = ["2⁵ means 2 multiplied by itself 5 times: 2 × 2 × 2 × 2 × 2.",
       "Each time the exponent goes up by 1, the value goes up by 2, so 2⁵ is 2 + 2 + 2 + 2 + 2.",
       "The exponent is the number that is multiplied, so 2⁵ means 5 × 5.",
       "Index notation is only for numbers above a thousand, so 2⁵ has no ordinary value."]
# ---- Q2
Q2_STEM = "A farmer in Kisumu has a rectangular plot 5³ metres long and 5² metres wide. At the market, a trader shares 2⁹ kg of dried fish equally among 2³ stalls."
Q2a = ["Each stall gets 2⁶ kg of fish.", "The area of the plot, 5³ × 5², is 5⁶ square metres.", "The length of the plot, 5³ metres, is 15 metres."]
Q2b = ["5⁶", "25⁵", "5⁴", "5⁵"]
Q2c = ["The exponents are multiplied: 3 × 2 = 6, so the area is 5⁶ square metres.",
       "Written out, (5 × 5 × 5) × (5 × 5) has five 5s.",
       "The area is found by adding the two sides, so the area is 5³ + 5².",
       "The bases are multiplied, 5 × 5 = 25, and the exponents are added: 25⁵."]
# ---- Q3
Q3_STEM = "In a maths club at a school in Nyeri, learners check these rules for powers: (2⁴)³, 7⁰, 2⁻² and 3⁻²."
Q3a = ["(2⁴)³ = 2⁷.", "7⁰ = 0.", "2⁻² is a number smaller than 1."]
Q3b = ["1/9", "−9", "1/6", "9"]
Q3c = ["A negative index makes the number negative, so 3⁻² is −3².",
       "A negative index means multiply the base by the index: 3 × 2 = 6, so 3⁻² = 1/6.",
       "Any power with an index of zero or less is 0, because 3⁰ = 0.",
       "A negative index means the reciprocal, so 3⁻² = 1/3²."]
# ---- Q4
Q4_STEM = ("A cube-shaped water tank at a school in Machakos holds 27 cubic metres of water. If the volume of a cube is V cubic metres, the area of one face is V^(2/3) square metres. "
           "The cube root of a number, written a^(1/3), is the number that gives a when it is multiplied by itself three times. Do not use a calculator.")
Q4a = ["18 m²", "9 m²", "3 m²", "6 m²"]
Q4b = ["27 × 2 ÷ 3 = 18", "27^(1/3) = 3", "(27^(1/3))² = 3²", "27^(1/3) × 2 = 3 × 2"]
# ---- Q5
Q5_STEM = ("Learners at a school in Nyeri use logarithms to base 10. The meaning of a logarithm is: log₁₀ x = n means 10ⁿ = x. "
           "From four-figure tables, log₁₀ 6.3 = 0.7993.")
Q5a = ["log₁₀ 0.01 = 2.", "log₁₀ 100 = 2, because 10² = 100.", "log₁₀ 1 000 = 100, because 1 000 ÷ 10 = 100."]
Q5b = ["4.7993", "3.7993", "2.3979", "0.7993"]
Q5c = ["6 300 has 4 digits, so the characteristic is 4.",
       "log₁₀ 6 300 = log₁₀ 6.3 × log₁₀ 1 000 = 0.7993 × 3.",
       "The table is for numbers between 1 and 10, so it cannot be used for 6 300.",
       "6 300 is between 10³ and 10⁴, so its logarithm is between 3 and 4."]
# ---- Q6
Q6_STEM = ("A trader at a market in Nakuru buys 16 sacks of maize. Each sack has a mass of 125 kg. She finds the total mass with logarithms. "
           "First, her class checks a law with easy numbers (6a). Then they use it for the maize (6b and 6c). From tables: log₁₀ 16 = 1.2041 and log₁₀ 125 = 2.0969.")
Q6a = ["log₁₀ 10 + log₁₀ 100 = log₁₀ 1 000.", "log₁₀ 10 × log₁₀ 100 = log₁₀ 1 000.", "log₁₀ (10 + 100) = log₁₀ 10 + log₁₀ 100."]
Q6b = ["2.5249", "0.8928", "3.3010", "3.2010"]
Q6c = ["1.2041 + 2.0969", "1.2041 × 2.0969", "2.0969 − 1.2041", "log₁₀ (16 + 125)"]
# ---- Q7
Q7_STEM = ("A square plot in Eldoret has an area of 900 m². Three learners use logarithms to find the length of its side, which is √900. "
           "They write the first line as log √900 = … and give the side in metres.")
Q7_CLAIMS = ["Akinyi: “log √900 = 2 × log 900 = 2 × 2.9542 = 5.9084. The antilogarithm of 5.9084 is about 810 000, so the side is 810 000 m.”",
             "Kiprop: “log √900 = log 900 − log 2 = 2.9542 − 0.3010 = 2.6532. The antilogarithm of 2.6532 is 450, so the side is 450 m.”",
             "Mwende: “log √900 = ½ × log 900 = ½ × 2.9542 = 1.4771. The antilogarithm of 1.4771 is 30, so the side is 30 m.”"]
Q7_TABLE = [["Number", "Logarithm (four-figure tables)", "Check"],
            ["900", "2.9542", "Area of the plot, in m²"],
            ["450", "2.6532", "450 × 450 = 202 500, not 900"],
            ["30", "1.4771", "30 × 30 = 900"]]
Q7_AGREE = ["Akinyi", "Kiprop", "Mwende"]
Q7b = ["Akinyi's solution", "Kiprop's solution", "Mwende's solution"]

# correct answers and codes (wrong option -> ONE code); T/F: statement truth + the code a wrong answer suggests
KEY = {
 "1a": ("i F   ii T   iii F", "i: M6   ii: M6   iii: M6"),
 "1b": ("C", "A: M6   B: M6   D: calc"),
 "1c": ("A", "B: M6   C: M6   D: SF"),
 "2a": ("i T   ii F   iii F", "i: M1   ii: M1   iii: M6"),
 "2b": ("D", "A: M1   B: M1   C: calc"),
 "2c": ("B", "A: M1   C: SF   D: M1"),
 "3a": ("i F   ii F   iii T", "i: M2   ii: M3   iii: M4"),
 "3b": ("A", "B: M4   C: M6   D: M4"),
 "3c": ("D", "A: M4   B: M6   C: M3"),
 "4a": ("B  (9 m²)", "A: M5: multiplied 27 by 2 and divided by 3, instead of taking a root   C: calc: stopped after the cube root and did not square it   D: M5: multiplied the cube root by 2 instead of squaring it"),
 "4b": ("C  ((27^(1/3))² = 3²)", "A: M5: multiplied 27 by 2 and divided by 3   B: calc: stopped after the cube root   D: M5: multiplied the cube root by 2"),
 "5a": ("i F   ii T   iii F", "i: M7   ii: M7   iii: M7"),
 "5b": ("B", "A: M7   C: M8   D: M7"),
 "5c": ("D", "A: M7   B: M8   C: SF"),
 "6a": ("i T   ii F   iii F", "i: M8   ii: M8   iii: M8"),
 "6b": ("C", "A: M8   B: M8   D: calc"),
 "6c": ("A", "B: M8   C: M8   D: M8"),
 "7a": ("i Disagree   ii Disagree   iii Agree", "i: M9   ii: M9   iii: M9"),
 "7b": ("C", "A: M9   B: M9"),
}
LETTER = {"A": 0, "B": 1, "C": 2, "D": 3}
# self-consistency of the content against the key
for part, opts in (("1b", Q1b), ("1c", Q1c), ("2b", Q2b), ("2c", Q2c), ("3b", Q3b), ("3c", Q3c), ("4a", Q4a), ("4b", Q4b), ("5b", Q5b), ("5c", Q5c), ("6b", Q6b), ("6c", Q6c)):
    cor = KEY[part][0][0]; L = [len(o) for o in opts]
    assert L[LETTER[cor]] < max(L) or L.count(max(L)) > 1, f"{part}: correct option is the longest {L}"
    wrong = [l for l in "ABCD" if l != cor]
    for l in wrong: assert re.search(rf"\b{l}: ", KEY[part][1]), (part, l)
# hand checks (all numbers used in the test)
from math import log10
assert 2**5 == 32 and 2**6 == 2 * 2**5 and 5**3 * 5**2 == 5**5 and 2**9 // 2**3 == 2**6 == 64 and 5**3 == 125
assert (2**4)**3 == 2**12 and 7**0 == 1 and abs(3**-2 - 1/9) < 1e-12 and 2**-2 == 0.25
assert 3**3 == 27 and 3**2 == 9 and 27 * 2 // 3 == 18
assert abs(log10(6.3) - 0.7993) < 5e-5 and abs(log10(6300) - 3.7993) < 5e-5 and round(0.7993 * 3, 4) == 2.3979
assert abs(log10(16) - 1.2041) < 5e-5 and abs(log10(125) - 2.0969) < 5e-5 and round(1.2041 + 2.0969, 4) == 3.3010 and abs(log10(2000) - 3.3010) < 5e-5
assert round(1.2041 * 2.0969, 4) == 2.5249 and round(2.0969 - 1.2041, 4) == 0.8928 and 16 * 125 == 2000
assert log10(10) + log10(100) == log10(1000) and log10(10) * log10(100) != log10(1000) and abs(log10(110) - 3) > 0.9
assert abs(log10(900) - 2.9542) < 5e-5 and abs(log10(30) - 1.4771) < 5e-5 and abs(log10(450) - 2.6532) < 5e-5 and abs(log10(2) - 0.3010) < 5e-5
assert round(2.9542 / 2, 4) == 1.4771 and round(2 * 2.9542, 4) == 5.9084 and round(2.9542 - 0.3010, 4) == 2.6532
assert 30 * 30 == 900 and 450 * 450 == 202500 and 10**(5.9084 - 5) > 8.09 and 10**(5.9084 - 5) < 8.11

def booklet_paras():
    out = [f"{TITLE}: Unit Test",
           "DO NOT WRITE IN THIS BOOKLET. Mark all your answers on the answer sheet.",
           "Time: 40 minutes.  Do not use a calculator. Answer every question. If you are not sure, make your best guess."]
    def bundle(n, head, stem, a, b_stem, b, c_stem, c):
        out.extend([f"Question {n}.  {head}", stem, f"{n}a  Decide whether each statement is True or False."])
        out.extend(f"{r}.  {s}" for r, s in zip(("i", "ii", "iii"), a))
        out.append(f"{n}b  {b_stem}"); out.extend(f"{l}.  {o}" for l, o in zip("ABCD", b))
        out.append(f"{n}c  {c_stem}"); out.extend(f"{l}.  {o}" for l, o in zip("ABCD", c))
    bundle(1, "Powers on the Tea Estate", Q1_STEM, Q1a, "Which ONE is the number of grams in 2⁵?", Q1b, "Which reason BEST supports your answer to 1b?", Q1c)
    bundle(2, "The Plot and the Fish Stalls", Q2_STEM, Q2a, "Which ONE is the area of the plot, 5³ × 5², written as a single power of 5?", Q2b, "Which working BEST supports your answer to 2b?", Q2c)
    bundle(3, "Zero, Negative and Power Indices", Q3_STEM, Q3a, "Which ONE is the value of 3⁻²?", Q3b, "Which reason BEST supports your answer to 3b?", Q3c)
    out.extend(["Question 4.  The Water Tank", Q4_STEM, "4a  What is the area of one face of the tank?"]); out.extend(f"{l}.  {o}" for l, o in zip("ABCD", Q4a))
    out.append("4b  Which working gives the correct answer to 4a?"); out.extend(f"{l}.  {o}" for l, o in zip("ABCD", Q4b))
    bundle(5, "Logarithms of Numbers", Q5_STEM, Q5a, "Which ONE is log₁₀ 6 300?", Q5b, "Which reason BEST supports your answer to 5b?", Q5c)
    bundle(6, "The Maize Order", Q6_STEM, Q6a, "Which ONE is the logarithm of the total mass of maize?", Q6b, "Which working gives your answer to 6b?", Q6c)
    out.extend(["Question 7.  The Square Plot", Q7_STEM]); out.extend(Q7_CLAIMS)
    out.append("7a  Do you Agree or Disagree with each learner?"); out.extend(f"{r}.  {n}" for r, n in zip(("i", "ii", "iii"), Q7_AGREE))
    out.append("7b  Some values from four-figure tables are shown (sample data in the table). Which solution is correct?")
    out.extend(f"{l}.  {o}" for l, o in zip("ABC", Q7b))
    out.append("7c  On your answer sheet: (i) Choose a learner whose working is wrong. Write the first line where it goes wrong and say why. (ii) Write ONE more check that shows which answer is right.")
    out.append("End of test. Check that your admission number is on your answer sheet.")
    return out

# the table sits between 7b statement and its options in the template: body_paras skips tables, so the order of paragraphs is unchanged

def build_booklet(d):
    set_all(d, booklet_paras())
    fill_table(d.tables[0], Q7_TABLE)

def build_answersheet(d):
    directives(d, [("ANSWER SHEET", f"ANSWER SHEET  ·  {TITLE} (Mathematics Grade 10)"),
                   ("7c", "7c  (i) Which learner is wrong, and on which line does the working first go wrong? Why?  (ii) What ONE more check would you do?")])

# ---------------------------------------------------------------- teacher guide
QNOTES = [
 ("Question 1.  Powers on the Tea Estate",
  "Whether learners can read index notation: 2⁵ is 2 multiplied by itself five times, which is 32; the base is the number multiplied and the exponent says how many times; and when the exponent of 2 goes up by 1 the value doubles (2⁶ is double 2⁵).",
  "Many learners read 2⁵ as 2 × 5 = 10, or swap the base and the exponent (M6). Some think a power has no ordinary value (SF), or lose one factor when they write the product out (calc: 16).",
  "Lesson 1 (the powers-of-2 table built by repeated doubling; 2³ = 2 × 2 × 2 = 8 and 2¹⁰ = 1 024; naming the base and the exponent; the ×2 and ÷2 bridge between 2ⁿ⁻¹, 2ⁿ and 2ⁿ⁺¹)."),
 ("Question 2.  The Plot and the Fish Stalls",
  "Whether learners can use factors to multiply and divide powers of one base: 5³ × 5² = (5 × 5 × 5) × (5 × 5) = 5⁵, and 2⁹ ÷ 2³ = 2⁶. Exponents are added for a product and subtracted for a quotient; the base stays the same.",
  "Many learners multiply the exponents (5⁶), divide them (2⁹ ÷ 2³ = 2³) or multiply the bases (25⁵) (M1). Some add the sides to find an area (SF), and some read 5³ as 5 × 3 = 15 (M6).",
  "Lesson 2 (the tables of numeric examples 2² × 2³, 3² × 3³ and 5¹ × 5⁴, each with final exponent 5; cancelling common factors for the quotient; the plot problem 3⁴ m by 3² m). Lesson 1 for index notation."),
 ("Question 3.  Zero, Negative and Power Indices",
  "Whether learners know the power rule, (2⁴)³ = 2¹²; that a non-zero number to the power 0 is 1 (7⁰ = 1); and that a negative index means a reciprocal (3⁻² = 1/3² = 1/9, and 2⁻² = 1/4 is positive and smaller than 1).",
  "Many learners add the exponents for a power of a power, giving 2⁷ (M2), say 7⁰ = 0 (M3), or think a negative index gives a negative number or can be ignored (M4). Some multiply the base by the index, 3 × 2 = 6 (M6).",
  "Lesson 2 (zero index law: 2³ ÷ 2³ = 2⁰ = 1) and Lesson 3 (Station A, the power rule with (2³)² written out as six 2s; Station B, 2³ ÷ 2⁵ = 2⁻² = 1/4; the rule audit that shows (2⁴)³ = 2⁷ as a wrong answer; the reciprocal recall)."),
 ("Question 4.  The Water Tank",
  "Whether learners can use a fractional index: 27^(2/3) is the cube root of 27, which is 3, squared, which is 9. The face of a cube of volume 27 m³ has area 9 m². Learners can check by hand that 3 × 3 × 3 = 27.",
  "Learners multiply 27 by 2 and divide by 3, giving 18, or multiply the cube root by 2, giving 6 (M5). Some stop after the cube root and give 3 (calc).",
  "Lesson 3 (Station C: (2^(1/2))² = 2, so 2^(1/2) is the square root of 2; the Tier 1 examples 9^(1/2) and 8^(2/3); the sentence that a fractional index is a root)."),
 ("Question 5.  Logarithms of Numbers",
  "Whether learners can use the meaning log₁₀ x = n means 10ⁿ = x: log₁₀ 100 = 2, log₁₀ 0.01 = −2 (not 2) and log₁₀ 1 000 = 3 (not 100). With log₁₀ 6.3 = 0.7993 from tables, log₁₀ 6 300 = 3.7993, because 6 300 is between 10³ and 10⁴ and so the characteristic is 3, one less than the number of digits.",
  "Many learners count all the digits for the characteristic (4.7993), drop the sign for a number below 1, divide by 10, or leave out the characteristic (0.7993) (M7). Some multiply the logarithms, 0.7993 × 3 = 2.3979 (M8). Some think the table cannot be used for 6 300 (SF).",
  "Lesson 4 (the definition; log₁₀ 1 000 = 3 and log₁₀ 0.01 = −2; characteristic and mantissa; the rule 'one less than the number of digits'; reading 356 and 3 500 from the table) and Lesson 5 (the characteristic places the decimal point)."),
 ("Question 6.  The Maize Order",
  "Whether learners know that the logarithm of a product is the SUM of the logarithms. Easy numbers show it: log₁₀ 10 + log₁₀ 100 = 1 + 2 = 3 = log₁₀ 1 000. So log₁₀ (16 × 125) = 1.2041 + 2.0969 = 3.3010, which is log₁₀ 2 000. Logarithms are not multiplied, and the logarithm of a sum is not the sum of the logarithms.",
  "Many learners multiply the logarithms (2.5249), subtract them (0.8928), or take the logarithm of 16 + 125 (M8). Some add wrongly, 3.2010 (calc).",
  "Lesson 6 (the product law, log(M × N) = a + b; the unit's red flags 'log M × log N' and 'log(M + N)'; the test M = N = 10, where log 20 = 1.301 but log 10 + log 10 = 2; the maize trader's 346 bags of 91.5 kg)."),
 ("Question 7.  The Square Plot",
  "Whether learners can judge worked solutions in a new situation (the side of a square plot of area 900 m², not taught directly): log √900 = ½ × log 900 = ½ × 2.9542 = 1.4771, which is log₁₀ 30, so the side is 30 m. A root needs HALF the logarithm; doubling gives the logarithm of 900², and subtracting log 2 divides the number by 2.",
  "Many learners double the logarithm (Akinyi) or subtract log 2 (Kiprop) (M9). Others agree because a working looks tidy, without checking the answer against the table.",
  "Lesson 7 (the root law log(ⁿ√a) = (1/n) × log a, derived from (aᵐ)ⁿ = aᵐⁿ; the Nakuru square plot of 8 464 m², log 8 464 = 3.9276, half is 1.9638, side about 92.0 m) and Lesson 8 (naming the law used at every step)."),
]
CODES = [
 ("M1", "Multiplies or divides the exponents when multiplying or dividing powers of one base (5³ × 5² = 5⁶; 2⁹ ÷ 2³ = 2³), or multiplies the bases (25⁵).",
  "Product and quotient laws (L2): the tables of numeric examples where the final exponent is 5, and cancelling common factors.",
  "Exponents multiplied or divided instead of added or subtracted", ["L2"], ["2a i", "2a ii", "2b A", "2b B", "2c A", "2c D"]),
 ("M2", "Adds the exponents for a power of a power: (2⁴)³ = 2⁷.",
  "Power rule (L3), Station A, and the rule audit that shows (2⁴)³ = 2⁷ as a wrong answer.",
  "Power of a power: exponents added", ["L3"], ["3a i"]),
 ("M3", "Thinks a number to the power 0 is 0 (7⁰ = 0).",
  "Zero index law (L2): 2³ ÷ 2³ = 2⁰ = 1. The unit's reflection asks whether learners first predict 2⁰ = 0.",
  "Zero index taken as 0", ["L2"], ["3a ii", "3c C"]),
 ("M4", "Thinks a negative index makes the number negative (3⁻² = −9) or ignores the minus sign (3⁻² = 9).",
  "Negative index rule (L3), Station B: 2⁻² = 1/2² = 1/4; reciprocal recall.",
  "Negative index taken as negative, or ignored", ["L3"], ["3a iii", "3b B", "3b D", "3c A"]),
 ("M5", "Treats a fractional index as ordinary multiplication or division (27^(2/3) = 27 × 2 ÷ 3), instead of a root and a power.",
  "Fractional index rule (L3), Station C: a fractional index is a root.",
  "Fractional index handled as multiplication or division", ["L3"], ["4a A", "4a D", "4b A", "4b D"]),
 ("M6", "Reads a power as multiplication by the exponent (2⁵ = 10), swaps the base and the exponent (2⁵ = 5²), or multiplies the base by the index of a negative power (3⁻² = 1/6).",
  "Index notation (L1): base, exponent, repeated multiplication; also L2 and L3.",
  "Power read as multiplication by the exponent", ["L1", "L2", "L3"], ["1a i", "1a ii", "1a iii", "1b A", "1b B", "1c B", "1c C", "2a iii", "3b C", "3c B"]),
 ("M7", "Does not use the meaning of a logarithm (log₁₀ x = n means 10ⁿ = x): counts all the digits for the characteristic, drops the sign for a number below 1, divides by 10, or leaves out the characteristic.",
  "Definition, characteristic and mantissa (L4); the characteristic places the decimal point (L5). The unit names 'the characteristic as the number of digits instead of digits minus 1' (L5).",
  "Meaning of a logarithm: characteristic, sign, digits", ["L4", "L5"], ["5a i", "5a ii", "5a iii", "5b A", "5b D", "5c A"]),
 ("M8", "Uses the wrong operation in the product law of logarithms: multiplies the logarithms, subtracts them, or takes the logarithm of a sum.",
  "Product and quotient laws (L6): the unit names 'log M × log N' and 'log(M + N)' as errors to watch for.",
  "Product law of logarithms: wrong operation", ["L6"], ["5b C", "5c B", "6a i", "6a ii", "6a iii", "6b A", "6b B", "6c B", "6c C", "6c D"]),
 ("M9", "Uses the wrong operation in the root law of logarithms: doubles the logarithm, or subtracts log 2 instead of halving.",
  "Power and root laws (L7); naming the law used at each step (L8). The unit does not name these two errors.",
  "Root law of logarithms: wrong operation", ["L7", "L8"], ["7a i", "7a ii", "7a iii", "7b A", "7b B"]),
 ("SF", "Chooses a method that does not fit the situation (adds sides to find an area; says a table cannot be used or that a power has no ordinary value).",
  "The driving question and the Final Explanation (L1, L8).",
  "Does not link the method to the situation", ["L1", "L5", "L8"], ["1c D", "2c C", "5c C"]),
 ("calc", "Arithmetic slip (loses one factor, adds wrongly, stops one step early).",
  "Worked examples and practice throughout (L1 to L8).",
  "Arithmetic or step slip", ["L1-L8"], ["1b D", "2b C", "4a C", "4b B", "6b D"]),
]
CODE_ROWS = [["Code", None, None]] + [[c[0], c[1], c[2]] for c in CODES]
TALLY_ROWS = [["Code", None, None]] + [[c[0], c[3], ""] for c in CODES]
KEY_ROWS = [["Part", None, None]] + [[p, KEY[p][0], KEY[p][1]] for p in ("1a","1b","1c","2a","2b","2c","3a","3b","3c","4a","4b","5a","5b","5c","6a","6b","6c","7a","7b")] + [["7c", "Written: see Section 7", "—"]]
Q_OUTCOME_ROWS = [[None, None, None],
 ["1  Powers on the Tea Estate", "a) express numbers in index form", "L1"],
 ["2  The Plot and the Fish Stalls", "b) derive the laws of indices using factors; c) apply the laws of indices in different situations (product and quotient laws)", "L2"],
 ["3  Zero, Negative and Power Indices", "c) apply the laws of indices in different situations (power rule, zero index, negative index)", "L2, L3"],
 ["4  The Water Tank", "c) apply the laws of indices in different situations (fractional index)", "L3"],
 ["5  Logarithms of Numbers", "d) relate index notation to logarithm notation to base 10; e) determine common logarithms of numbers from mathematical tables (the table value is given)", "L4, L5"],
 ["6  The Maize Order", "f) apply common logarithms in multiplication (the product law)", "L6"],
 ["7  The Square Plot", "f) apply common logarithms in powers and roots of numbers (the root law)", "L7, L8"]]
POINTS_ROWS = [[None, None, None],
 ["1  Powers on the Tea Estate", None, None], ["2  The Plot and the Fish Stalls", None, None], ["3  Zero, Negative and Power Indices", None, None],
 ["4  The Water Tank", None, None], ["5  Logarithms of Numbers", None, None], ["6  The Maize Order", None, None], ["7  The Square Plot", None, None], [None, None, None]]
RUBRIC_ROWS = [[None, None],
 ["1 point: finds the wrong line", "Names a wrong learner and the first line where the working goes wrong: Akinyi, the first line (log √900 = 2 × log 900), or Kiprop, the first line (log √900 = log 900 − log 2). A learner may also use the table: 450 × 450 = 202 500, not 900."],
 ["1 point: says why", "A square root needs HALF the logarithm (log √900 = ½ × log 900). Doubling gives the logarithm of 900², and subtracting log 2 divides the number by 2, not its square root. The correct side is 30 m (Mwende)."],
 ["1 point: names a valid extra check", "For example: square the answer (30 × 30 = 900); add the logarithm of the side to itself and compare it with log 900 (1.4771 + 1.4771 = 2.9542); estimate (a side of 450 m or 810 000 m is far too big for a plot of 900 m²); use the same method on a plot of 100 m²."]]

def build_guide(d):
    directives(d, [
        ("DRAFT v2 FOR REVIEW", "DRAFT v2 FOR REVIEW  ·  MATHEMATICS PILOT"),
        ("Teacher Guide:", "Teacher Guide: Indices and Logarithms Pre/Post Assessment"),
        ("Physics Grade 10", f"Mathematics Grade 10  ·  KICD Sub-Strand 1.2 Indices and Logarithms  ·  Unit ID {UNIT_ID}  ·  Use with the Question Booklet and Answer Sheet"),
        ("The pretest and the posttest are the SAME test.", "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 8. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions."),
        ("Posttest: one session AFTER", "Posttest: one session AFTER Lesson 8. It does not replace the Final Explanation, which is the unit's summative task."),
        ("Admission numbers matter.", "Admission numbers matter. They are how each learner's pretest is matched to their posttest."),
        ("Not tested on paper:", "Not tested on paper: using a scientific calculator, and handling a printed four-figure table (finding a row, a column and a difference). Assess these by observation in Lessons 4 to 6. The paper items test the reasoning behind them, with the table values printed in the question."),
        ("Learners do not need a calculator.", "Learners must NOT use a calculator. Every number is hand-friendly, and the logarithm values that learners would normally read from four-figure tables are printed in the questions (Questions 5, 6 and 7). Given in the questions: the meaning of a logarithm (Question 5), the face area V^(2/3) of a cube and the meaning of a cube root (Question 4). Not given: the laws of indices and the product and root laws of logarithms."),
        ("Taught in the unit but not tested here", "Taught in the unit but not tested here (the 28 to 32 line limit leaves no room): reading a logarithm or an antilogarithm table (rows, columns, mean differences), antilogarithm steps beyond the one in Question 7, the quotient law and the power law of logarithms (they appear only inside wrong workings), the compound-interest and combined-operations problems (Lessons 7 and 8), and the concept map. A teacher may want a second form for these."),
        ("Question 4 is a calculation", "Question 4 is a calculation (answer, then the correct working). Question 6 has three True/False lines on a law of logarithms, then a calculation from table values. Question 7 is an argument: three learners' workings, one table of sample data and one written answer."),
        ("Outcome d is an attitude", "Outcome g is an attitude (“appreciate”). It is not scored; applications (the tea estate, the fish stalls, the water tank, the maize order, the square plot) appear inside the questions."),
    ])
    for i, (h, chk, watch, miss) in enumerate(QNOTES):
        directives(d, [(f"Question {i + 1}.  ", h)])
        t = d.tables[2 + i]
        fill_table(t, [[None, chk], [None, watch], [None, miss]])
    fill_table(d.tables[1], Q_OUTCOME_ROWS)
    fill_table(d.tables[9], KEY_ROWS)
    directives(d, [("Question 4 working:",
        "Question 1 to 3: 2⁵ = 32; 5³ × 5² = 5⁵; 2⁹ ÷ 2³ = 2⁶ = 64; 5³ = 125; (2⁴)³ = 2¹²; 7⁰ = 1; 3⁻² = 1/9; 2⁻² = 1/4. Question 4: 27^(1/3) = 3 because 3 × 3 × 3 = 27; 3² = 9 m². Question 5: log₁₀ 6 300 = 3 + 0.7993 = 3.7993. Question 6: log₁₀ 10 + log₁₀ 100 = 1 + 2 = 3 = log₁₀ 1 000; 1.2041 + 2.0969 = 3.3010 = log₁₀ 2 000 (16 × 125 = 2 000). Question 7: ½ × 2.9542 = 1.4771 = log₁₀ 30 (30 × 30 = 900); 2 × 2.9542 = 5.9084; 2.9542 − 0.3010 = 2.6532 = log₁₀ 450 (450 × 450 = 202 500)."),])
    fill_table(d.tables[10], CODE_ROWS)
    fill_table(d.tables[11], TALLY_ROWS)
    t = d.tables[12]
    fill_table(t, [[None, None], [None, None], [None, None], [None, None],
        ["Below Expectations", "Both the answer and the reason are wrong. The learner uses a false rule (for example: multiply the exponents; 7⁰ = 0; log(a + b) = log a + log b)."]])
    fill_table(d.tables[13], POINTS_ROWS)
    fill_table(d.tables[14], RUBRIC_ROWS)
    directives(d, [("A learner who chose Akinyi's", "A learner who agrees with a wrong solution can still earn the check point if the check would genuinely test an answer.")])

# ---------------------------------------------------------------- build log
def lesson_rows():
    return [["Lesson no.", "lessonId", "Title"]] + [[str(k), lid, title] for k, (lid, title) in enumerate(module_lessons("math_1_2"), 1)]

def data_file_date():
    import datetime
    p = ROOT + "generators/data/math_1_2_data.js"
    return datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%Y-%m-%d %H:%M")

def build_log(d):
    set_paras(d, "Build Log:", ["Build Log: Indices and Logarithms Pre/Post Assessment (v2, Mathematics pilot)",
        f"Mathematics Grade 10  ·  KICD Sub-Strand 1.2 Indices and Logarithms (repo module math_1_2, folder SS1.2_Indices_and_Logarithms)  ·  Unit ID {UNIT_ID}  ·  Built by Claude (P1), 6 December 2026"])
    fill_table(d.tables[0], [[None, None],
        ["Unit ID", f"{UNIT_ID} (META.unitId in generators/data/math_1_2_data.js). Printed in the Teacher Guide header and here (permanent-ID rule)."],
        ["Build Guide", "PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.1.docx (NOT APPROVED; Mark said to proceed as proposed, so the draft's defaults apply), with Science Build Guide v2.0 where the draft says 'as science guide', and the rules encoded in scripts/prepost_check.py (the checker wins). The v2.0 document and the draft were read as plain-text copies."],
        ["Unit", f"generators/data/math_1_2_data.js, file modified {data_file_date()} (schemaVersion 1.2.0), 8 lessons of 40 minutes. data/outputs/ was not read. No 'Codex_' file and no Archive folder was used."],
        ["KICD", "data/raw/curriculum_pdfs/Grade10_Mathematics_Curriculum.pdf, Strand 1.0 Numbers and Algebra, Sub-Strand 1.2 Indices and Logarithms (8 lessons), outcomes a) to g)."],
        ["Exemplars", "Template: data/pre_post_assessments/Physics_Energy_Work_Power_and_Machines_v2/ (31 circled lines, 34 points: five bundles, one calculation, one argument item). ALL text was replaced; only layout, tables and styles are kept. No Physics question or number was reused."],
        ["Other sets", "The other finished sets were not read for content; their structure is the same."]])
    set_paras(d, "The KICD design for 1.6", ["The KICD design for 1.2 has no 'include', 'exclude' or 'omit' wording limiting depth. Outcome e and the suggested experiences name tables AND calculators ('read and obtain common logarithms of numbers from tables and calculators'; 'use digital devices or other resources to work out mathematical tasks involving common logarithms'). The unit teaches both (Lessons 4 to 7). See Section 4, problem 1."])
    fill_table(d.tables[1], [[None] * 4,
        ["a) express numbers in index form", "L1", "Base, exponent, repeated multiplication; the powers-of-2 table to 2¹⁰; the ×2 and ÷2 bridge.", "Yes: Q1"],
        ["b) derive the laws of indices using factors", "L2, L3", "Product, quotient and zero index (L2); power, negative and fractional index (L3), derived by writing out factors and from the quotient rule.", "Yes, as factor working: Q2 (2c). The derivation itself cannot be tested on paper."],
        ["c) apply the laws of indices in different situations", "L2, L3", "Plots, shared fish, tea rows, the cost formula C = k^(3/2).", "Yes: Q2, Q3, Q4"],
        ["d) relate index notation to logarithm notation to base 10", "L4", "log₁₀ x = n and 10ⁿ = x; powers of 10 including negative ones.", "Yes: Q5"],
        ["e) determine common logarithms of numbers from mathematical tables and calculators", "L4, L5", "Four-figure tables, mean differences, antilogarithm tables, a calculator check.", "Partly: Q5, Q6 and Q7 use table VALUES printed in the question. Reading a table and calculators are NOT tested (Section 4, problem 1)."],
        ["f) apply common logarithms in multiplication, division, powers and roots", "L6, L7, L8", "Product and quotient laws (L6); power and root laws (L7); combined operations (L8).", "Partly: Q6 (product), Q7 (root). Division, the power law and combined operations are not tested (line limit)."],
        ["g) appreciate the use of indices and common logarithms", "L1 to L8", "Concept map and Driving Question Board.", "Not scored (an attitude)."],
        ["Content: indices", "L1 to L3", "As (a) to (c).", "Yes: Q1 to Q4"],
        ["Content: logarithms to base 10", "L4, L5", "As (d) and (e).", "Yes: Q5 (table values given)"],
        ["Content: application of indices and logarithms", "L6 to L8", "As (f); the M-Pesa example (L5), compound interest and the square plot (L7).", "Yes: Q6, Q7. Compound interest and combined operations are not tested."]])
    set_paras(d, "Seven misconception codes", [
        "Nine misconception codes (M1 to M9) plus SF and calc. They are listed with the unit lessons in the Teacher Guide, Section 5. All are procedural false rules, written as a learner would think them. The unit itself names or implies: the prediction 2⁰ = 0 (L2, M3), (2⁴)³ = 2⁷ as a wrong answer (L3, M2), the characteristic as the number of digits (L5, M7), 'log M × log N' and 'log(M + N)' (L6, M8). M1, M4, M5 and M6 come from the unit's teacher moves and common learner errors. M9 (doubling the logarithm, or subtracting log 2, for a root) is NOT named in the unit; it is a research-based error that the root law (L7) addresses by being taught.",
        "Seven questions: 1 Powers on the Tea Estate (a), 2 The Plot and the Fish Stalls (b, c), 3 Zero, Negative and Power Indices (c), 4 The Water Tank (c, calculation), 5 Logarithms of Numbers (d, e), 6 The Maize Order (f), 7 The Square Plot (f, the argument item).",
        "Anchoring phenomenon: the unit's Kericho tea farm and its log-table puzzle. Q1 uses a Kericho tea plant with new numbers (2⁵ and 2⁶ grams; the unit uses 2³ and 2¹⁰). Q2, Q4, Q6 and Q7 use fresh Kenyan situations (a plot and fish stalls in Kisumu, a water tank in Machakos, a maize order in Nakuru, a square plot in Eldoret). Q3 and Q5 have no natural situation (a school maths club): the draft says 'do not force a context'. Transfer situations never taught directly: the cube-shaped tank (Q4) and the square plot found with the root law (Q7).",
        "Exactly one argument item (Q7, Pattern B) and one calculation (Q4, Pattern C). Q1, Q2, Q3, Q5, Q6 are Pattern A bundles. The draft wants Pattern C 'in most questions': here the second tier of Q2, Q3, Q5 and Q6 is a working or a rule instead of a reason, and Q6 ends in a calculation from table values. See Section 10.",
        "This is a new set, not a revision of an earlier one (there is no v1 for Mathematics). The v2 file suffix follows the naming that the checker is run with.",
        "SF is used in three distractors (1c D, 2c C, 5c C); calc in five (1b D, 2b C, 4a C, 4b B, 6b D). Not tested: reading a table, calculators, the quotient law and the power law of logarithms, antilogarithm steps beyond Q7, compound interest, combined operations (Lessons 5 to 8).",
        "All numbers were re-worked by hand and by python (Section 6).",
        "No diagrams are used; every situation is described fully in words."])
    set_paras(d, "1. Sub-strand numbering.", [
        "1. Calculators and tables. KICD outcome e: 'determine common logarithms of numbers from mathematical tables and calculators'; experiences: 'read and obtain common logarithms of numbers from tables and calculators'. The unit uses four-figure tables (Lessons 4 to 7) and a calculator check (Lesson 5: 'Recognise that a scientific calculator's log and 10ˣ ... keys give the same results'). The draft guide's default is NO calculators. That conflicts with KICD. It was NOT decided here: the test forbids calculators and prints the table values in the question. A later form with a printed table extract and calculators allowed would test outcome e fully. For Mark to decide.",
        "2. Lesson count. KICD: '1.2. Indices and Logarithms (8 lessons)'. Unit: '8 lessons × 40 minutes = 320 minutes total'. They agree. The test refers to Lessons 1 to 8.",
        "3. Negative and fractional indices. KICD outcome b says 'derive the laws of indices using factors' and the content bullets are only 'Indices; Logarithms to base 10; Application of indices and logarithms'. The unit (Lesson 3) derives the power, negative and fractional index rules; the fractional rule is derived from the power rule in reverse, not 'using factors'. Q3 and Q4 test them under outcome c ('apply the laws of indices in different situations'). This is a wide reading of KICD. Flagged for Mark and the teachers to confirm.",
        "4. Reciprocals. Lesson 1 says reciprocals and negative indices are not met in Lesson 1; Lesson 3 opens with a reciprocal recall and says reciprocals were met in Sub-Strand 1.1. Q3 (line iii, 3b, 3c) relies on that recall. Not corrected.",
        "5. Rounding. Lesson 4 gives log₁₀ 356 = 2.5514; to five figures log₁₀ 356 = 2.55145, so a four-figure table may show 2.5514 or 2.5515. Cosmetic; this value is not used in the test.",
        "6. Concept map, Driving Question Board and the Final Explanation are the unit's own tasks and are not tested.",
        "7. Spelling. The unit's text uses at least one American spelling ('Analyzing'). The test uses British spelling.",
        "8. Values checked by hand and by python and agreeing: L1 2¹⁰ = 1 024 and 8 × 1 024 = 8 192; L4 log₁₀ 3 500 = 3.5441; L5 log₁₀ 3 240 = 3.5105, log₁₀ 47.6 = 1.6776, 10^0.5922 = 3.910, 10^0.8751 = 7.500; L6 346 × 91.5 = 31 659 and 7 820 ÷ 34 = 230; L7 log₁₀ 8 464 = 3.9276, 1.045¹² = 1.696. No disagreement found. None of these numbers is used in the test (Q5 to Q7 use new numbers)."])
    set_paras(d, "Pretest and posttest are identical", [
        "Pretest and posttest are identical, taken before Lesson 1 and after Lesson 8 (8 lessons, the unit's count and KICD's).",
        "NO calculators. Decided by Mark on 7 December 2026: KICD writes for learners with access to calculators and tables, but poorer rural schools do not have them. KICD names calculators (Section 4, problem 1): recorded as a KICD conflict, resolved by Mark. Logarithm values that learners would read from four-figure tables are printed in the questions: Q5 log₁₀ 6.3 = 0.7993; Q6 log₁₀ 16 = 1.2041 and log₁₀ 125 = 2.0969; Q7 the sample table and log 2 = 0.3010.",
        "Formulas and meanings GIVEN: Q4 gives the face area V^(2/3) and the meaning of a cube root; Q5 gives 'log₁₀ x = n means 10ⁿ = x'. NOT given (learners must recall or recognise): the product, quotient, power, zero, negative and fractional index laws (Q2 to Q4); the product law of logarithms (Q6); the root law (Q7: the right working shows it, wrong workings misuse it). Reason: KICD outcomes b, c and f are about APPLYING the laws, and the unit derives them. Choice recorded as the draft requires.",
        "Exactly ONE written item (7c, 3 points), the draft's default. It asks for the first line where a working goes wrong and why, then one more check (draft wording, not the science wording 'how do the data support your claim'). Rubric 1 + 1 + 1.",
        "Q2 has two situations in one stem (a plot and fish stalls) so that the product law and the quotient law each get a line. Q6a uses easy numbers (10 and 100) with no situation; the maize order starts at 6b.",
        "Q3 and Q5 have no Kenyan situation (a school maths club in Nyeri), following the draft: 'Do not force a context'.",
        "Q4: a cube-shaped tank of 27 m³ (27 000 litres) is a realistic size for a school. The face area V^(2/3) is true for any cube (side V^(1/3), face side²). The formula is given so that the fractional index, not geometry, is the thing tested.",
        "Q7: the plot area 900 m² (side 30 m) was chosen so that log 900 = 2.9542, half is 1.4771 = log 30 and 2.9542 − 0.3010 = 2.6532 = log 450 all agree to four figures. Akinyi's antilogarithm 'about 810 000' is the antilogarithm of 5.9084 (10^0.9084 = 8.098); it is within four-figure accuracy.",
        "Written spellings and symbols: numbers use a space for thousands (1 000, 810 000) as the unit does; a fractional index is written 27^(2/3) because no superscript fraction prints reliably; fractions such as 1/9 are on one line; the minus sign is the true minus (−).",
        "KICD levels are given for the five bundle questions (1, 2, 3, 5, 6) from circled answers. Q4 and Q7 are points only. No level rule was invented for them.",
        "Overall cut-offs are the exemplar's (80, 60, 40 per cent). With 34 points: Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
        "Answer sheet is in the Pressure format (handwritten name and admission number, circle T/F and A–D). Question and part labels (1a, 1b, 1c … 7c) are stable, so a later sheet or an ARES/Kolibri form can reuse them. The 7c box labels on the answer sheet were reworded for Maths.",
        "Hands-on skills (using a printed log table, using a calculator, the concept map) are not tested on paper; the Teacher Guide says so.",
        "Kenyan places: Kericho, Kisumu, Machakos, Nyeri, Nakuru, Eldoret. Names: Akinyi, Kiprop, Mwende. Objects: tea plant, fish stalls, water tank, sacks of maize, square plot.",
        "Time estimate: about 30 to 35 minutes for a Grade 10 learner (31 circled lines at about 45 seconds, plus reading the stems and the written answer). Claude has NOT timed any learner. Teachers to record the real time on first use."])
    fill_table(d.tables[2], [[None] * 3,
        ["Q1", "2⁵ and 2⁶ grams per plant", "2⁵ = 32 and 2⁶ = 64, double. Hand: 2 × 2 × 2 × 2 × 2 = 32. Wrong options 10 (2 × 5), 25 (5²), 16 (one factor lost). Python agrees."],
        ["Q2", "Plot 5³ m by 5² m; 2⁹ kg of fish among 2³ stalls", "5³ × 5² = 5⁵ (3 125 m²); 2⁹ ÷ 2³ = 2⁶ = 64 kg per stall (512 ÷ 8 = 64); 5³ = 125, not 15. Wrong powers 5⁶, 25⁵, 5⁴ come from the three errors named in the key. Hand and python agree."],
        ["Q3", "(2⁴)³, 7⁰, 2⁻², 3⁻²", "(2⁴)³ = 2¹² = 4 096 (16³ = 4 096); 7⁰ = 1; 2⁻² = 1/4, smaller than 1; 3⁻² = 1/9. Distractors −9, 1/6 (3 × 2 = 6), 9. Hand and python agree."],
        ["Q4", "Tank volume 27 m³; face area V^(2/3)", "A cube of volume 27 m³ has side 3 m (3 × 3 × 3 = 27) and a face of 9 m². Distractors 18 (27 × 2 ÷ 3), 3 (the root only), 6 (3 × 2). Hand and python agree."],
        ["Q5", "log₁₀ 6.3 = 0.7993; 0.01, 100, 1 000", "log₁₀ 6.3 = 0.79934 (python), 0.7993 to four figures; 6 300 = 6.3 × 10³ gives 3.7993 (python 3.79934). Distractors 4.7993 (4 digits), 0.7993 (no characteristic), 2.3979 (0.7993 × 3). log₁₀ 0.01 = −2, log₁₀ 100 = 2, log₁₀ 1 000 = 3."],
        ["Q6", "16 sacks × 125 kg; logs 1.2041 and 2.0969; easy numbers 10 and 100", "16 × 125 = 2 000 kg. log₁₀ 16 = 1.20412 and log₁₀ 125 = 2.09691 (python); sum 3.3010 = log₁₀ 2 000 (3.30103). Distractors 1.2041 × 2.0969 = 2.5249, 2.0969 − 1.2041 = 0.8928, 3.2010 (addition slip). Easy numbers: 1 + 2 = 3 = log₁₀ 1 000, but 1 × 2 = 2 and log₁₀ 110 is about 2.04."],
        ["Q7 table", "Plot 900 m²; logs 2.9542, 1.4771, 2.6532; log 2 = 0.3010", "Table labelled 'sample data' (values from four-figure tables, python to five figures: 2.95424, 1.47712, 2.65321, 0.30103). Half of 2.9542 = 1.4771; 2 × 2.9542 = 5.9084; 2.9542 − 0.3010 = 2.6532. Checks: 30 × 30 = 900; 450 × 450 = 202 500. Hand and python agree."]])
    fill_table(d.tables[3], [[None, None],
        [None, "Done, with one flag: negative and fractional indices (Section 4, problem 3). Nothing else is beyond KICD or the unit's lessons."],
        [None, "Done. Everyday words not in KICD or the unit: tank, sacks, stalls, plot, fish, club. 'Characteristic' appears in the unit (L4) and in distractors (5c)."],
        [None, "Done. 31 circled lines (15 true/false, 3 agree/disagree, 13 lettered); one written item (7c, 3 points); 34 points; 91% auto-scorable (31 of 34)."],
        [None, "Done. Converted to PDF: 1 page (the checker confirms)."],
        [None, "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4a, 4b, 5b, 5c, 6b, 6c, 7b): CADBADBCBDCAC. Shares: A 3/13 = 23%, B 3/13 = 23%, C 4/13 = 31%, D 3/13 = 23%. The correct answer is never the unique longest option (checked by character count)."],
        [None, "Done. Every wrong option and every false True/False line has one code in the key; none was left uncoded."],
        [None, "Done. Metres, square metres, cubic metres, kilograms. Formulas and meanings given are listed in Section 5."],
        [None, "Done. Q4 to Q7 numbers re-worked by hand and by python (Section 6). The lettered key was read back from the finished booklet file by the checker."],
        [None, "Done (Q7b table labelled sample data)."],
        [None, "Done. No unsafe practice is asked of the learner."],
        [None, "Done (Sections 4, 5, 6 and 10)."]])
    set_paras(d, "Elastic potential energy", [
        "Calculators: should a Maths version allow calculators and a printed table extract, because KICD outcome e names both? This set forbids calculators and prints the table values.",
        "Q3 and Q4: are negative and fractional indices expected in this unit at Grade 10? KICD lists no separate content bullet for them (Section 4, problem 3).",
        "Q4 gives the face area V^(2/3) and the meaning of a cube root. Should learners have to recall a^(m/n) themselves? That would make the question harder.",
        "Q5 gives the meaning of a logarithm in the question. Should learners have to recall it?",
        "Q6 and Q7 print four-figure values (sample data). Are they close enough to the tables learners use in class?",
        "Q3 and Q5 have no Kenyan situation. Is a clean worked problem acceptable here?",
        "Q7c asks for the first wrong line and one more check. Is the 3-point rubric easy to mark?",
        "Q2 puts a plot and fish stalls in one stem. Is that acceptable, or should the quotient law have its own bundle? The quotient law of logarithms, the power law and combined operations are not tested at all.",
        "Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes). Claude's estimate is 30 to 35 minutes, not tested with learners.",
        "Q4 and Q7 are points only. Do teachers want KICD levels for them as well?"])
    fill_table(d.tables[4], lesson_rows())
    add_section(d, "8  For the teacher to judge", "Calculators:", "10  Maths guide issues (so the guide can be corrected before the other 13 sets)", [
        "1. Calculators and tables. The draft says 'no calculators' but KICD outcome e (and the unit) name tables and calculators. The draft should say how to test outcomes that name a tool: this build prints the table values in the question and does not test table reading.",
        "2. Pattern C. The draft says Pattern C is 'used in most Maths questions', but the checker and the template fix the bundle shape (3 True/False lines, 'Which ONE', 'Which reason BEST') and one two-line calculation. I used 'Which working' or 'Which rule' as the second tier by hand (Q2c, Q3c, Q5c, Q6c); the checker does not mind. The guide should say this is allowed, and that a Maths set may have only about two calculation-style questions because every question also needs three True/False lines.",
        "3. Science wording is built into the template. The Teacher Guide's SF code reads 'ideas unrelated to the phenomenon'; the Question Booklet 7c and the Answer Sheet 7c read 'explain how the data support the claim you chose' and 'name one more piece of evidence'; the 7c rubric reads 'uses the data / draws the conclusion / extra evidence'; the Levels table says 'everyday ideas'. The draft's written item ('first line where a working goes wrong, and one more check') needed new text in five places. The guide should give the Maths wording.",
        "4. Pattern B in the draft says 'a small table or diagram'; the template table has 3 data rows and 3 columns, and the science guide says 4 to 5 rows. The checker does not count rows. A Maths argument item often needs a worked solution, not a table; here the table is a set of table values with a check column.",
        "5. Checker and template quirks found: the code regex counts 'calc' or 'SF' anywhere in a key segment, so explanations must not repeat them; a key explanation may not start with a capital A to D; 'NOT' in capitals is banned in question stems; the American-spelling hint list includes 'meter ' and 'meters'; any booklet paragraph that starts with a digit and a letter (for example '2a ...') is read as a part heading; the T/F warning looks at the first two lines of every bundle, so Maths bundles must vary their first line. The Teacher Guide template also repeats lesson numbers ('after Lesson 10') in several places, which must all be changed by hand.",
        "6. Notation. Unicode superscripts and subscripts (2⁵, 3⁻², log₁₀) print well, but a fractional index has to be written with a caret and brackets, 27^(2/3). The guide should say which notation to use and that fractions go on one line.",
        "7. Things I wanted to write but the 4-option / 85% rule made awkward: (a) reading a row, column and mean difference from a table (needs a printed table extract and would take more space than the booklet allows); (b) the quotient law of logarithms and an antilogarithm step in the same item (needs a second calculation line, which would exceed 32 lines); (c) 'simplify and give the answer in index form' (a free answer; as options each error becomes a ready-made wrong answer, which makes the item easier to guess); (d) 'show that log 20 = log 2 + log 10' (a derivation, only possible as the written item); (e) the characteristic of a number below 1 in bar notation, which does not print reliably as an option; (f) the compound-interest problem of Lesson 7.",
        "8. The 85% rule and the written item. Maths teachers want to see working, but the one written item carries only 3 of 34 points (9%). The draft already lists this as a decision; the pilot keeps one item.",
        "9. Letter spread with numeric options. The 40% rule does not stop numeric options from giving the answer away by rank (for example the correct value being the largest). I varied the rank of the correct option by hand (1b largest, 4a middle, 5b second largest). The guide could add a rule about this.",
        "10. Draft section 3 lists module names and lesson counts; the unit's lessonIds come from the data files and the build log template needs the 'Lesson IDs' table filled from them (done by the script)."])

BUILDERS = {"QuestionBooklet": build_booklet, "AnswerSheet": build_answersheet, "TeacherGuide": build_guide, "BuildLog": build_log}

def main():
    os.makedirs(DST, exist_ok=True)
    for k in KINDS:
        src = glob.glob(SRC + f"*{k}_v2.docx")[0]
        d = docx.Document(src)
        BUILDERS[k](d)
        out = DST + f"Mathematics_Indices_and_Logarithms_PrePost_{k}_v2.docx"
        d.save(out); print("wrote", out)
    # codes json for the later CFUs
    cj = {"module": "math_1_2", "unitId": UNIT_ID, "unit": "Mathematics Grade 10, Indices and Logarithms (KICD 1.2)",
          "note": "M1-M9 plus SF and calc. SF = chooses a method that does not fit the situation; calc = arithmetic or step slip. Each wrong option carries exactly one code. A CFU never repeats a pre/post item.",
          "codes": [{"id": c[0], "wording": c[1], "lessons": c[4], "lines": c[5]} for c in CODES]}
    with open("/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source/prepost_v2_math_1_2_codes.json", "w", encoding="utf-8") as f:
        json.dump(cj, f, ensure_ascii=False, indent=1)
    print("wrote codes json")

if __name__ == "__main__":
    main()
