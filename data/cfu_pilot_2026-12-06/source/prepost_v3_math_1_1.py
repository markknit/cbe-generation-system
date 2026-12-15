#!/usr/bin/env python3
"""Unit data for Mathematics_Real_Numbers_v3 (module math_1_1, unit ARES-U-PCX5Z1XC). Built with prepost_v3_math_engine.py.
Run from the repo root:  venv/bin/python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_1_1.py"""
import sys
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import math
from fractions import Fraction as F
import prepost_v3_math_engine as E
from prepost_v3_math_engine import mcq, tf, asn, w2

UNIT_ID = "ARES-U-PCX5Z1XC"; MODULE = "math_1_1"; KICD_ID = "1.1"
PFX = "Mathematics_Real_Numbers_"; TITLE_SUB = "Real Numbers"; OUT_NAME = "Mathematics_Real_Numbers_v3"
FOLDER = "SS1.1_Real_Numbers"
HEADER_TXT = "Grade 10 Mathematics · Real Numbers · Pre/Post Assessment v3 (draft)"

LESSONS = [
    (1, "ARES-L-VWGQ2VQ4", "What Kind of Number Is That? (Predict & Classify)"),
    (2, "ARES-L-47K90K9D", "Sorting the Number World: Classifying Real Numbers from Kenyan Contexts"),
    (3, "ARES-L-CNKEAX95", "Lesson 3 — \"Rational or Irrational? Sorting the Number Family\""),
    (4, "ARES-L-TFRDQQ0Y", "Placing Numbers on the Line: Can We Always Find the Exact Spot?"),
    (5, "ARES-L-RVN7CN8M", "Reciprocal of Real Numbers by Division: What Do We Multiply By to Get 1?"),
    (6, "ARES-L-7D2FBEX2", "Reciprocal of Real Numbers from Mathematical Tables: Reading the Value Instead of Dividing"),
    (7, "ARES-L-RX7MNFF6", "Reciprocal of Real Numbers Using Calculators and Digital Devices: Fast, Accurate and Checked"),
    (8, "ARES-L-WQWDNEY4", "Applying the Reciprocal in Everyday Computations, and the Final Explanation of the Real Number System"),
]

CODES = [
    ("M1", "Thinks a decimal that never ends cannot be rational: calls 0.333… or 0.4545… irrational (or “not a proper number”) because it goes on for ever.", "Number types"),
    ("M2", "Treats an approximation or a fraction-looking form as the number itself: 22/7 or 3.14 is exactly π, so π is rational; the reciprocal of π is rational because it is written as a fraction.", "Number types"),
    ("M3", "Misunderstands square roots: halves the number (√12 = 6), or thinks every square root is irrational (√49 is irrational).", "Number types"),
    ("M4", "Mixes up the number sets: thinks −7 is a natural or whole number, or that only whole numbers (or only fractions written p/q) are rational, so −7 or 5 is “not rational”.", "Number types"),
    ("M5", "Confuses prime and composite numbers: thinks 1 is prime, that every odd number is prime, or that 2 is not prime.", "Number types (Core)"),
    ("M6", "Thinks the reciprocal is the opposite number: the reciprocal of 4 is −4, or the sign of the number is changed or dropped (the reciprocal of −8 is 8).", "Reciprocals"),
    ("M7", "Flips only part of a fraction, or divides by the parts separately: the reciprocal of 3/4 is 1/3 or 1/4; 6 ÷ 3/4 is 6 ÷ 3 ÷ 4.", "Reciprocals"),
    ("M8", "Thinks dividing, or taking a reciprocal, always gives a smaller number: 6 ÷ 3/4 = 4.5 (multiplies instead), or a number is always bigger than its reciprocal.", "Reciprocals"),
    ("M9", "Thinks zero has a reciprocal (0), or that the reciprocal of 1 is 0.", "Reciprocals"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    mcq("I1", "both", "Which of these numbers is irrational?",
        [("0.333…", "M1"), ("22/7", "M2"), ("√5", None), ("√49", "M3")], "1.1 b", "L1, L3"),
    mcq("I2", "both", "The decimal 0.4545… repeats the digits 45 for ever. Which statement is correct?",
        [("It is irrational, because it never ends", "M1"), ("It is rational: it is the fraction 5/11", None),
         ("It is not a real number, because it never ends", "M1"), ("It is irrational, because it is not a whole number", "M4")], "1.1 b", "L3"),
    mcq("I3", "core", "Which list has only prime numbers?",
        [("2, 7, 11", None), ("3, 5, 9", "M5"), ("1, 3, 7", "M5"), ("5, 11, 15", "M5")], "1.1 a", "L2"),
    mcq("I4", "both", "√12 lies between which two whole numbers?",
        [("3 and 4", None), ("6 and 7", "M3"), ("12 and 13", "calc"), ("2 and 3", "calc")], "1.1 b", "L4"),
    mcq("I5", "core", "Which statement about −7 is correct?",
        [("It is a natural number and an integer", "M4"), ("It is an integer and a rational number", None),
         ("It is irrational, because it is negative", "M4"), ("It is a whole number and a rational number", "M4")], "1.1 b", "L2"),
    mcq("I6", "both", "Which statement about 22/7 is correct?",
        [("It is irrational, because π is irrational", "M2"), ("It is exactly equal to π", "M2"),
         ("It is irrational, because its decimal is very long", "M1"), ("It is rational and only close to π", None)], "1.1 b", "L1, L3"),
    tf("I7", "ess", "Decide whether each statement is True or False.",
       [("−5 is a rational number", "T", "M4"), ("√9 is an irrational number", "F", "M3"),
        ("π is exactly equal to 22/7", "F", "M2"), ("0.7777… is a rational number", "T", "M1")], "1.1 b", "L2, L3"),
    mcq("R1", "both", "The reciprocal of 0.25 is",
        [("−4", "M6"), ("4", None), ("40", "calc"), ("0.75", "calc")], "1.1 c", "L5"),
    mcq("R2", "both", "The reciprocal of 3/4 is",
        [("1/3", "M7"), ("−4/3", "M6"), ("4/3", None), ("7/4", "calc")], "1.1 c", "L5"),
    mcq("R3", "both", "Which working gives the correct answer to R2?",
        [("1 ÷ 3/4 = 1/3", "M7"), ("1 ÷ 3/4 = −3/4", "M6"), ("1 ÷ 3/4 = 1 − 3/4 = 1/4", "calc"), ("1 ÷ 3/4 = 1 × 4/3", None)], "1.1 c", "L5"),
    mcq("R4", "both", "A trader has 5 litres of cooking oil. She fills small bottles that each hold 1/4 litre. How many bottles can she fill?",
        [("20", None), ("1.25", "M8"), ("9", "calc"), ("25", "calc")], "1.1 e", "L8"),
    mcq("R5", "core", "The reciprocal of 2.5 is",
        [("0.2", "M7"), ("−2.5", "M6"), ("0.4", None), ("1.5", "calc")], "1.1 c", "L5"),
    mcq("R6", "core", "The reciprocal of π is",
        [("1/π", None), ("−π", "M6"), ("7/22", "M2"), ("π²", "calc")], "1.1 c", "L5"),
    mcq("R7", "core", "Which expression has the same value as 6 ÷ 3/4?",
        [("6 × 3/4", "M8"), ("6 ÷ 3 ÷ 4", "M7"), ("6 − 3/4", "calc"), ("6 × 4/3", None)], "1.1 e", "L8"),
    mcq("R8", "ess", "The reciprocal of 1 is",
        [("0", "M9"), ("−1", "M6"), ("1", None), ("2", "calc")], "1.1 c", "L5"),
    asn("S1", "both", "A decimal that goes on for ever is irrational.", "Sometimes", "M1", "Understanding check (1.1 b)", "L3"),
    asn("S2", "core", "The reciprocal of an irrational number is a rational number.", "Never", "M2", "Understanding check (1.1 c)", "L5"),
    asn("S3", "both", "Every integer is a rational number.", "Always", "M4", "Understanding check (1.1 b)", "L2"),
    asn("S4", "core", "A number is bigger than its reciprocal.", "Sometimes", "M8", "Understanding check (1.1 c)", "L5, L8"),
    asn("S5", "ess", "The number 0 has a reciprocal.", "Never", "M9", "Understanding check (1.1 c)", "L5"),
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", "M6"), ("Otieno", None), ("Both of them", "M6"), ("Neither of them", "calc")], "1.1 c", "L5"),
    w2("1.1 c", "L5"),
]

W1 = dict(intro="Two learners worked out the reciprocal of −8.",
          cols=[("Wanjiru’s working", ["The reciprocal of −8 is 8,", "because the reciprocal changes the sign."]),
                ("Otieno’s working", ["The reciprocal of −8 is −1/8,", "because −8 × (−1/8) = 1."])])

PAPERS = {
    "core": dict(name="Core", long="Core Mathematics", mins=35, sections=[
        ("Number Types", ["I1", "I2", "I3", "I4", "I5", "I6"]), ("Reciprocals", ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]),
        ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]), ("Who Is Right?", ["W1", "W2"])]),
    "ess": dict(name="Essential", long="Essential Mathematics", mins=30, sections=[
        ("Number Types", ["I1", "I2", "I4", "I6", "I7"]), ("Reciprocals", ["R1", "R2", "R3", "R4", "R8"]),
        ("Always, Sometimes or Never True?", ["S1", "S3", "S5"]), ("Who Is Right?", ["W1", "W2"])])}

NUM = {"R1": [-4, 4, 40, 0.75], "R2": [1 / 3, -4 / 3, 4 / 3, 7 / 4], "R4": [20, 1.25, 9, 25], "R5": [0.2, -2.5, 0.4, 1.5], "R8": [0, -1, 1, 2]}

def check():
    assert F(45, 99) == F(5, 11) and str(F(5, 11).limit_denominator()) == "5/11"
    assert 3 * 3 < 12 < 4 * 4 and 49 ** 0.5 == 7 and int(5 ** 0.5) ** 2 != 5 and 12 / 2 == 6
    assert 1 / 0.25 == 4 and F(1) / F(3, 4) == F(4, 3) and 1 / 2.5 == 0.4 and F(5) / F(1, 4) == 20
    assert 5 * 0.25 == 1.25 and 5 + 4 == 9 and 5 * 5 == 25
    assert F(6) / F(3, 4) == 8 == F(6) * F(4, 3) and F(6) * F(3, 4) == F(9, 2) and F(6) / 3 / 4 == F(1, 2) and 6 - F(3, 4) != 8
    assert (-8) * F(-1, 8) == 1 and (-8) * 8 == -64 and 1 / 1 == 1 and F(3, 4) - 1 == F(-1, 4)
    assert abs(math.pi * (1 / math.pi) - 1) < 1e-12 and abs(22 / 7 - math.pi) > 1e-4
    assert 4 > F(1, 4) and F(1, 2) < 2          # S4 Sometimes
    assert F(0.5).limit_denominator() == F(1, 2) # 0.7777... = 7/9: checked next
    assert F(7, 9) * 9 == 7 and all(F(n, 1) / 1 == n for n in (-5, 7))   # I7: -5 = -5/1, 0.7777... = 7/9

# ------------------------------------------------------------------ guide / log text
PAPER_NOTE = "The prime-number question (I3) and the questions on negative numbers (I5) and on reciprocals of decimals and of π (R5, R6, R7, S2, S4) are Core only."
NOT_TESTED = "Not tested on this paper: reading values from mathematical tables and using a calculator. The paper allows no tables or calculators (decision of 7 December 2026), so check these skills in the lessons. In this unit: reciprocals from tables (Lesson 6) and calculators and digital devices (Lesson 7)."
HOW_BULLETS = [
    "Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
    "“Which working…?” (R3) shows whether a right answer came from the right method.",
    "True / False (I7, Essential only) checks four statements about rational and irrational numbers.",
    "Always / Sometimes / Never tests understanding, not procedure.",
    "Who is right? (W1, W2) is the only written answer.",
    "The real-life question (R4, filling bottles with cooking oil) applies the reciprocal to a Kenyan situation."]
MAP_NOTE = "Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 1.1 (a to f). Lesson numbers are the Core lessons of the 8-lesson unit (Lessons 1 to 8). Lessons 6 and 7 have no question (see the Build Log). Essential lesson numbers are not shown: the Maths leads will add them."
NOTES = [
    ("Section 1: Number Types", "Whether learners can tell rational from irrational numbers, place a square root between whole numbers, name the number sets for a negative number and (Core) pick out prime numbers.",
     "A decimal that never ends called irrational (M1); 22/7 or 3.14 taken as exactly π (M2); square roots halved or all called irrational (M3); a negative number put in the natural numbers, or “not rational” (M4); 1 or every odd number called prime (M5, Core).",
     "Lessons 1 to 4. Ask: “Can this number be written as a fraction of two integers?” and “Does the decimal repeat or stop?”"),
    ("Section 2: Reciprocals", "Whether learners find the reciprocal of a whole number, decimal or fraction by division and use it to divide by a fraction.",
     "The reciprocal as the opposite number (M6); flipping only part of a fraction (M7); thinking that dividing always makes the number smaller (M8); the reciprocal of 1 as 0 (M9, Essential).",
     "Lessons 5 and 8. Always check: the number times its reciprocal must be 1."),
    ("Always / Sometimes / Never", "Understanding behind the procedures. Core: S1 and S4 are “Sometimes”, S2 is “Never”, S3 is “Always”. Essential: S1 is “Sometimes”, S3 is “Always”, S5 is “Never”.",
     "S1: learners who say “Always” think 0.333… is irrational (M1). S4: learners who say “Always” think a reciprocal is always smaller (M8). S5: 0 has no reciprocal (M9).",
     "Ask: “Can you find a number that breaks the rule?” (0.333… for S1; 1/2 and 2 for S4)."),
    ("Who Is Right?", "Whether learners can spot an error in reasoning and check a reciprocal by multiplying back.",
     "Learners who choose Wanjiru or “Both” think the reciprocal is the opposite number (M6).",
     "Lesson 5: always multiply back. −8 × 8 = −64, not 1; −8 × (−1/8) = 1.")]
LEVEL_INTRO = "Give each learner a level for the Number Types section, the Reciprocals section, and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The Always / Sometimes / Never and Who Is Right? lines are few and count in the whole-paper level only."
LEVEL_SECS = [("Number Types, Core", "core", "Number Types"), ("Number Types, Essential", "ess", "Number Types"),
              ("Reciprocals, Core", "core", "Reciprocals"), ("Reciprocals, Essential", "ess", "Reciprocals")]
W2_RUBRIC = ["1 point: says Wanjiru changed the sign (she took the opposite number, 8, as the reciprocal of −8).",
             "1 point: gives the reason: the reciprocal of a number is the number that multiplies it to give 1, so the reciprocal of −8 keeps the sign: −1/8.",
             "1 point: shows a check by multiplying: −8 × 8 = −64, not 1, but −8 × (−1/8) = 1."]

FILES_ROWS = [
    ["KICD", "data/raw/curriculum_pdfs/Grade10_Mathematics_Curriculum.pdf, Strand 1.0, Sub-Strand 1.1 Real Numbers; the outcomes a) to f) as printed in generators/data/math_1_1_data.js (UNIT.learningOutcomes)."],
    ["Essential plan", "generators/data/essmath_1_1_data.js (unit ARES-U-K9X64NKT, 8 lessons, read only) was used ONLY to check the Essential scope. It lists outcomes and lesson titles; its lesson materials (RN1 to RN8) are not in the repository, so no Essential question was copied or matched to an Essential lesson."]]
KICD_PARA = "KICD outcomes a) to f). Outcome d (reciprocals from mathematical tables and calculators) cannot be tested on this paper (no calculators or tables, Mark 7 December 2026). Outcome f is an attitude and is not scored. Lessons 6 and 7 teach tables and calculators and have no question."
KICD_ROWS = [
    ["a) classify whole numbers as odd, even, prime, composite", "L2", "Yes, lightly (Core): I3. Lesson 2 spends a few minutes on four cards (1, 7, 28, 160).", "I3"],
    ["b) classify real numbers as rational and irrational", "L1 to L4", "Yes", "I1, I2, I4, I5, I6, I7, S1, S3"],
    ["c) determine the reciprocal by division", "L5", "Yes", "R1, R2, R3, R5, R6, R8, S2, S4, S5, W1, W2"],
    ["d) determine the reciprocal from tables and calculators", "L6, L7", "NO: tables and calculators are not allowed on this paper (Mark, 7 December 2026).", "—"],
    ["e) apply the reciprocal in computations", "L8", "Yes: dividing by a fraction", "R4, R7"],
    ["f) promote the use of real numbers", "L1 to L8", "Not scored (an attitude)", "—"]]
CODE_ORIGIN = "Nine misconception codes (M1 to M9) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. All nine come from the Observable indicators and teacher moves in the unit: M1 and M2 (Lessons 1 and 3: 0.333… and 22/7 against π), M3 and M4 (Lessons 2 to 4: √4 and the nested sets), M5 (Lesson 2: 1 is neither prime nor composite), M6 to M9 (Lessons 5 and 8: the sign of the reciprocal, flipping, dividing by a number below 1, and 0 having no reciprocal)."
REAL_LIFE = "Real-life item: R4 (a trader fills 1/4-litre bottles from 5 litres of cooking oil). The other items are clean worked problems or classification; a real-life item is not forced elsewhere."
MISC_BULLETS = [
    "Formulas and meanings GIVEN: none. Learners recall that a reciprocal multiplies the number to give 1 and the rational/irrational definitions, because KICD outcomes b, c and e are about applying them.",
    "Notation: √, π and the ellipsis (0.333…) are plain Unicode characters; fractions on one line (3/4)."]
PROBS = [
    "1. Tables and calculators. KICD outcome d: reciprocals “by use of mathematical tables and calculators”. The unit teaches the reciprocals table with standard form (Lesson 6) and the calculator reciprocal key (Lesson 7). The Maths guide says no calculators or tables (Mark, 7 December 2026), so Lessons 6 and 7 are not reached by any question. Recorded as a conflict with KICD outcome d, as for math_1_2.",
    "2. Odd, even, prime and composite. KICD outcome a names these. The unit covers them in about two minutes of Lesson 2 (the four cards 1, 7, 28, 160) and not elsewhere. I3 (Core only) tests prime numbers beyond those four cards (2, 7, 11 and 3, 5, 9, 1, 3, 7, 5, 11, 15). Teachers to confirm that learners have met 2 and 11 as primes.",
    "3. Essential scope. The Essential Real Numbers plan (essmath_1_1) has different outcomes (combined operations on rational numbers, reciprocals with calculators). It has no odd/even/prime outcome. The Essential paper here follows the Core lessons (the arbiter), so it does not test combined operations on rational numbers. Flagged for the Maths leads.",
    "4. Lesson 3 title. The title reads “Lesson 3 — ‘Rational or Irrational? Sorting the Number Family’” (the number is inside the title, unlike the other lessons). Cosmetic; not changed.",
    "5. Rational numbers from decimals. Lesson 3 (Block 2) turns recurring decimals into fractions. I2 uses the fact that 0.4545… = 5/11 but also accepts the reasoning “it repeats, so it is rational” without needing the conversion; learners need not do the conversion on paper.",
    "6. Spelling. The unit’s text is mostly British; the test uses British spelling throughout."]
ASSUMPTIONS = [
    "ASSUMPTION FOR THE MATHS LEADS TO CHECK (Essential scope): the Essential Real Numbers plan (essmath_1_1) lists outcomes but its lesson materials are not in the repository. The Essential paper therefore keeps to what both plans share: classifying numbers as rational or irrational (I1, I2, I4, I6, I7, S1, S3) and finding reciprocals by division (R1 to R4, R8, S5, W1). The prime-number item (I3), negative-number sets (I5), the reciprocals of 2.5 and π (R5, R6), the expression R7 and the statements S2 and S4 are Core only. Essential-only items: I7 (True/False), R8 (reciprocal of 1) and S5 (zero has no reciprocal). The leads must confirm that Essential learners meet 0.7777… as rational, the reciprocal of 1, and the statement that 0 has no reciprocal.",
    "ASSUMPTION: I3 (prime numbers) sits on a short part of Lesson 2 (see Section 4, problem 2). It is Core only and is the item most likely to be dropped."]
INVENTED = [
    ["I1", "√5, 22/7, 0.333…, √49", "√5 is not a perfect square, so irrational. 0.333… = 1/3 (M1); 22/7 is a fraction (M2); √49 = 7 (M3)."],
    ["I2", "0.4545…", "45/99 = 5/11, rational. Distractors: never ends (M1); not a whole number (M4)."],
    ["I3", "primes", "2, 7, 11 all prime. 3, 5, 9 (9 = 3 × 3); 1, 3, 7 (1 not prime); 5, 11, 15 (15 = 3 × 5)."],
    ["I4", "√12", "3² = 9 < 12 < 16 = 4², so between 3 and 4 (√12 = 3.46). 6 and 7 = half of 12 (M3)."],
    ["I5", "−7", "Negative whole number: an integer, and −7/1 is rational. Not natural or whole (M4)."],
    ["I6", "22/7", "A fraction, so rational; 22/7 = 3.1428…, only close to π = 3.14159…."],
    ["I7", "−5, √9, π and 22/7, 0.7777…", "−5 = −5/1 (T); √9 = 3 (F); π ≠ 22/7 (F); 0.7777… = 7/9 (T). Keys T F F T."],
    ["R1", "0.25", "1 ÷ 0.25 = 4. −4 (M6); 40 and 0.75 (slips)."],
    ["R2, R3", "3/4", "1 ÷ 3/4 = 4/3. 1/3 (M7); −4/3 (M6); 7/4 = 3/4 + 1 (slip). R3: four workings."],
    ["R4", "5 litres, 1/4 litre bottles", "5 ÷ 1/4 = 20. 1.25 = 5 × 1/4 (M8); 9 = 5 + 4, 25 = 5 × 5 (slips). Invented situation."],
    ["R5", "2.5", "1 ÷ 2.5 = 0.4. 0.2 = 1/5 (M7); −2.5 (M6); 1.5 (slip)."],
    ["R6", "π", "1/π. −π (M6); 7/22 treats 22/7 as π (M2); π² (slip)."],
    ["R7", "6 ÷ 3/4", "6 × 4/3 = 8. 6 × 3/4 = 4.5 (M8); 6 ÷ 3 ÷ 4 = 1/2 (M7); 6 − 3/4 (slip)."],
    ["R8", "1", "1 ÷ 1 = 1. 0 (M9); −1 (M6); 2 (slip)."],
    ["S1 to S5", "never-ending decimals; π reciprocal; integers; number and its reciprocal; 0", "S1: 0.333… rational, π irrational. S2: 1/π irrational. S3: n = n/1. S4: 4 > 1/4 but 1/2 < 2. S5: 1/0 is not a number."],
    ["W1, W2", "reciprocal of −8", "−1/8 is right: −8 × (−1/8) = 1; −8 × 8 = −64."]]
JUDGE = [
    "Essential scope (Section 5): do Essential learners meet 0.7777… as rational (I7 iv), the reciprocal of 1 (R8) and the zero statement (S5)? Do they need the reciprocal of a decimal (R1)?",
    "I3 (prime numbers) and Lesson 2: is it fair to test 2, 7, 11 as primes when the lesson names only 1, 7, 28 and 160?",
    "Size: 18 (Core) and 17 (Essential) circled lines because of the 85% rule. Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
    "I2 uses 0.4545… = 5/11. Is the fraction in the option acceptable, or should the option say only “it repeats, so it is rational”?",
    "S4 (a number is bigger than its reciprocal, “Sometimes”) is a hard understanding item. Keep or replace?",
    "W2: is the 3-point rubric (name, reason, check by multiplying) easy to mark?",
    "Time check: take each paper yourself; on first use record how long learners actually took. Claude has not timed any learner."]
NOT_REACHED = "Lessons-covered map. Reached: Lessons 1 to 5 and 8. NOT reached by any question: Lesson 6 (reciprocals from mathematical tables) and Lesson 7 (reciprocals with calculators and digital devices): tables and calculators are not tested on paper. Lesson 8 is reached only through R4 and R7 (dividing by a fraction); the Final Explanation is not tested."
GUIDE_ISSUES = [
    "1. The question-map column says “Lessons”; the Essential lesson numbers are not given because the Essential plan materials are not in the repository.",
    "2. Where the Core KICD outcome names tables and calculators (here outcome d), the guide should say how the build log records the untested outcome, as the pilot did."]

if __name__ == "__main__":
    E.main(sys.modules[__name__])
