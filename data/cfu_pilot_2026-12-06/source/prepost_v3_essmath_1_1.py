#!/usr/bin/env python3
"""Essential_Mathematics_Real_Numbers_v3 (module essmath_1_1, unit ARES-U-K9X64NKT): ONE paper (Essential Mathematics, 30 minutes,
no calculator, no tables, same test pre and post). Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_1_1.py"""
import sys, datetime, math
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

P = "ess"
LESSONS = [
    (1, "ARES-L-G20XZSFT", "Which exact numbers belong together?"),
    (2, "ARES-L-STB8HRPC", "Can a rounded display tell the whole story?"),
    (3, "ARES-L-HC7QDVZ1", "Do signs and fractions follow the same rules?"),
    (4, "ARES-L-WZ0BYE1Y", "Which operation does the expression actually request?"),
    (5, "ARES-L-Y5636JJM", "What undoes multiplication by a nonzero number?"),
    (6, "ARES-L-1AYAPXFM", "Which signed calculation matches the situation?"),
    (7, "ARES-L-P942R4TM", "Can we defend the number of full servings?"),
    (8, "ARES-L-3SYXS5QC", "Independent numerical decision and explanation"),
]
CODES = [
    ("M1", "Decides a number’s class by how it looks, not by whether it can be written as a fraction of two integers: thinks every square root is irrational (√9), or that √2 is rational, or that 0 or a negative whole number is not rational.", "Classifying"),
    ("M2", "Thinks a rounded display is the exact value: π is exactly 3.14, or 1/3 is exactly 0.3333333 because a screen shows it.", "Exact and approximate"),
    ("M3", "Adds or subtracts fractions by working on the tops and the bottoms separately (2/3 + 1/4 = 3/7), or writes a common denominator without changing the tops.", "Operations"),
    ("M4", "Gets the sign wrong: thinks a negative divided by a negative is negative, or treats subtracting a negative number as subtracting.", "Operations, applications"),
    ("M5", "Uses a fixed order for × and ÷ instead of working from left to right: always multiplies before dividing (24 ÷ 6 × 2 = 2), or always leaves × until last.", "Operations"),
    ("M6", "Divides fractions wrongly: multiplies by the divisor instead of its reciprocal, or turns the first fraction upside down.", "Operations"),
    ("M7", "Gets the reciprocal wrong: changes the sign (the reciprocal of −2/5 is 5/2 or 2/5), or thinks 0 has a reciprocal (0 or 1).", "Reciprocals"),
    ("M8", "Builds a model that does not match the situation: adds every number, treats water added as water used, multiplies when the situation divides, gives a final reading for a change, or rounds a count of full servings up.", "Applications"),
    ("M9", "Puts the minus sign inside the power: reads −4² as (−4)² = 16.", "Operations"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: classifying real numbers (L1, L2)
    mcq("C1", P, "Which list contains only rational numbers?",
        [("0, √2, 5", "M1"), ("√9, π, 1/2", "M2"), ("1/3, √5, −2", "M1"), ("0, √9, −3/4", None)], "a) classify real numbers", "L1, L2"),
    dict(code="C2", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("0 is a rational number.", "T", "M1"), ("√9 is irrational because it is a square root.", "F", "M1"),
                ("π is exactly 3.14.", "F", "M2"), ("−5 is a rational number, because −5 = −5/1.", "T", "M1")],
         outcome="a) classify real numbers (exact and approximate)", lessons="L1, L2"),
    # ---- Section 2: operations on rational numbers (L3, L4)
    mcq("O1", P, "What is 2/3 + 1/4?",
        [("3/7", "M3"), ("11/12", None), ("11/7", "M3"), ("1/6", "calc")], "b) combined operations on rational numbers", "L3"),
    mcq("O2", P, "What is (−3/4) ÷ (−3/2)?",
        [("−1/2", "M4"), ("1/2", None), ("9/8", "M6"), ("2", "M6")], "b) operations on rational numbers (signs, division)", "L3"),
    mcq("O3", P, "What is the value of 24 ÷ 6 × 2?",
        [("2", "M5"), ("30", "calc"), ("8", None), ("288", "calc")], "b) combined operations (order)", "L4"),
    mcq("O4", P, "What is the value of −4² + 10?",
        [("−6", None), ("26", "M9"), ("2", "calc"), ("−26", "calc")], "b) combined operations (powers and signs)", "L4"),
    # ---- Section 3: reciprocals (L5)
    mcq("P1", P, "What is the reciprocal of −2/5?",
        [("5/2", "M7"), ("2/5", "M7"), ("−5/2", None), ("−2/5", "calc")], "c) reciprocal of real numbers", "L5"),
    mcq("P2", P, "Why does 0 have no reciprocal?",
        [("No number multiplied by 0 gives 1.", None), ("It has one: the reciprocal of 0 is 0.", "M7"),
         ("It has one: the reciprocal of 0 is 1.", "M7"), ("0 is not a real number.", "M1")], "c) reciprocal (zero has none)", "L5"),
    # ---- Section 4: using real numbers (L6, L7)
    mcq("A1", P, "A bottle in Kitui holds 5/6 L of water. Then 1/2 L is drunk and 1/3 L is added. How much water is in the bottle now?",
        [("5/3 L", "M8"), ("0 L", "M8"), ("1/2 L", "calc"), ("2/3 L", None)], "d) rational numbers in real life", "L6"),
    mcq("A2", P, "Early one morning on the slopes of Mount Kenya the temperature was −1.5 °C. At noon it was 4.5 °C. Which working gives the change in temperature?",
        [("4.5 − (−1.5) = 6 °C", None), ("4.5 − 1.5 = 3 °C", "M4"), ("−1.5 − 4.5 = −6 °C", "M4"), ("4.5 °C, the noon reading", "M8")],
        "d) integers and rational numbers in real life (change)", "L6"),
    mcq("A3", P, "A school cook has 3 L of porridge and keeps 1/2 L in reserve. Each cup holds 3/8 L. How many full cups can the cook serve?",
        [("15/16", "M8"), ("7", "M8"), ("6", None), ("8", "calc")], "b), d) division by a fraction in real life", "L7"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="The square root of a whole number is irrational.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (a)", lessons="L1"),
    dict(code="S2", kind="asn", paper=P, stem="A number other than 0, multiplied by its reciprocal, gives 1.", ans="Always", wrong="M7",
         outcome="Understanding check (c)", lessons="L5"),
    dict(code="S3", kind="asn", paper=P, stem="A positive number divided by a negative number gives a positive answer.", ans="Never", wrong="M4",
         outcome="Understanding check (b)", lessons="L3"),
    # ---- Section 6: who is right
    mcq("W1", P, "Who is right?",
        [("Wanjiru", "M2"), ("Otieno", None), ("Both of them", "M2"), ("Neither of them", "calc")], "a) exact and approximate values", "L2"),
    dict(code="W2", kind="w2", paper=P, outcome="a) exact and approximate values", lessons="L2"),
]
SECTIONS_ESS = [("Classifying Real Numbers", ["C1", "C2"]), ("Operations on Rational Numbers", ["O1", "O2", "O3", "O4"]),
                ("Reciprocals", ["P1", "P2"]), ("Using Real Numbers", ["A1", "A2", "A3"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"O1": [3 / 7, 11 / 12, 11 / 7, 1 / 6], "O2": [-0.5, 0.5, 1.125, 2], "O3": [2, 30, 8, 288], "O4": [-6, 26, 2, -26],
       "A1": [5 / 3, 0, 0.5, 2 / 3], "A3": [15 / 16, 7, 6, 8]}


def extra():
    errs = []
    chk = [
        (F(2, 3) + F(1, 4), F(11, 12)), (F(2 + 1, 3 + 4), F(3, 7)), (F(8 + 3, 3 + 4), F(11, 7)), (F(2, 3) * F(1, 4), F(1, 6)),   # O1
        (F(-3, 4) / F(-3, 2), F(1, 2)), (F(-3, 4) * F(-3, 2), F(9, 8)), (F(-4, 3) * F(-3, 2), 2),                                # O2
        (F(24, 6) * 2, 8), (F(24, 6 * 2), 2), (24 + 6, 30), (24 * 6 * 2, 288),                                                    # O3
        (-(4 ** 2) + 10, -6), ((-4) ** 2 + 10, 26), (-4 * 2 + 10, 2), (-(4 ** 2) - 10, -26),                                      # O4
        (1 / F(-2, 5), F(-5, 2)), (F(-2, 5) * F(-5, 2), 1),                                                                       # P1
        (F(5, 6) - F(1, 2) + F(1, 3), F(2, 3)), (F(5, 6) + F(1, 2) + F(1, 3), F(5, 3)), (F(5, 6) - F(1, 2) - F(1, 3), 0), (F(5, 6) - F(1, 3), F(1, 2)),  # A1
        (F(45, 10) - F(-15, 10), 6), (F(45, 10) - F(15, 10), 3), (F(-15, 10) - F(45, 10), -6),                                     # A2
        ((F(3) - F(1, 2)) / F(3, 8), F(20, 3)), (math.floor(F(20, 3)), 6), (math.ceil(F(20, 3)), 7), (F(3) / F(3, 8), 8), ((F(3) - F(1, 2)) * F(3, 8), F(15, 16)),  # A3
        (3 * F(1, 3), 1), (3 * F(3333333, 10 ** 7), F(9999999, 10 ** 7)),                                                       # W1, W2
    ]
    for got, want in chk:
        if got != want: errs.append(f"key check {got} != {want}")
    # C1: 0, sqrt 9 = 3, -3/4 rational; sqrt 2, sqrt 5, pi irrational (perfect-square test for the roots)
    if any(math.isqrt(n) ** 2 == n for n in (2, 5)) or math.isqrt(9) ** 2 != 9: errs.append("C1 roots")
    # S1 Sometimes: sqrt 9 rational, sqrt 2 not; S2 Always; S3 Never
    if not (math.isqrt(9) ** 2 == 9 and math.isqrt(2) ** 2 != 2): errs.append("S1")
    if any(F(n, d) * (1 / F(n, d)) != 1 for n in range(-9, 10) if n for d in range(1, 9)): errs.append("S2")
    if any(F(a) / F(-b) >= 0 for a in range(1, 20) for b in range(1, 20)): errs.append("S3")
    return errs


spec = dict(
    MODULE="essmath_1_1", UNIT_ID="ARES-U-K9X64NKT", TITLE_SUB="Real Numbers", SS_NUM="1.1", SS_FOLDER="SS1.1_Real_Numbers",
    OUT_NAME="Essential_Mathematics_Real_Numbers_v3", PFX="Essential_Mathematics_Real_Numbers_",
    HEADER_TXT="Grade 10 Essential Mathematics · Real Numbers · Pre/Post Assessment v3 (pilot draft) · Unit ARES-U-K9X64NKT",
    BUILD_DATE="11 December 2026", BUILD_DT=datetime.datetime(2026, 12, 11),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A screen shows 1 ÷ 3 as 0.3333333. Two learners wrote what this tells us about 1/3.", heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["The screen shows 0.3333333,", "so 1/3 = 0.3333333 exactly."],
                  ["3 × 0.3333333 = 0.9999999,", "but 3 × 1/3 = 1.", "So 1/3 ≈ 0.3333333 (only close)."])),
    NOT_TESTED=["Not tested on this paper: finding reciprocals with a calculator and recording key sequences (Lesson 5; KICD outcome c says “using calculators”). The paper allows no calculator, so reciprocals are asked in exact fraction form. Check calculator use during the lessons.",
                "The paper has no diagrams and needs no calculator: every number can be worked by hand."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 2/3 + 1/4 = 3/7, or 24 ÷ 6 × 2 worked as 24 ÷ 12).",
                 "“Which working…?” (A2) shows whether a right answer came from the right subtraction.",
                 "True / False (C2) checks four statements about 0, √9, π and −5.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions (A1 to A3) use water in a bottle in Kitui, a temperature change on Mount Kenya and cups of porridge at a school."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 1.1 Real Numbers, as printed in the unit data (UNIT.learningOutcomes): a) classify real numbers, b) combined operations on rational numbers, c) reciprocals, d) apply rational numbers in real life, e) appreciate (attitude, not scored). Lesson numbers are the lessons of the 8-lesson unit essmath_1_1. Lesson 8 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Classifying Real Numbers", "Whether learners classify a number by whether it can be written as a fraction of two integers, not by how it looks, and know a rounded value is not exact.",
            "Every square root called irrational, √2 called rational, or 0 and −5 not seen as rational (M1); π taken as exactly 3.14 (M2).",
            "Lessons 1 and 2: write each number as a fraction if you can (0 = 0/1, √9 = 3/1, −5 = −5/1). Ask: “Can π be written that way? Is 3.14 the whole story?”"),
           ("Section 2: Operations on Rational Numbers", "Whether learners add fractions with a common denominator, divide by a fraction with its reciprocal, keep signs right, work ÷ and × from left to right, and read −4² as −(4²).",
            "Tops and bottoms added (M3); a negative ÷ a negative given as negative (M4); 24 ÷ 6 × 2 = 2 (M5); multiplying by the divisor or turning the first fraction over (M6); −4² read as 16 (M9).",
            "Lessons 3 and 4: check each answer another way. Estimate first (2/3 + 1/4 is a bit less than 1, so 3/7 cannot be right), and mark the base of every power."),
           ("Section 3: Reciprocals", "Whether learners find the reciprocal of a negative fraction and know why 0 has none.",
            "The sign changed (M7); 0 or 1 given as the reciprocal of 0 (M7); 0 called not real (M1).",
            "Lesson 5: test every reciprocal by multiplying: −2/5 × −5/2 = 1. Ask: “What times 0 gives 1?”"),
           ("Section 4: Using Real Numbers", "Whether learners choose the operation that matches the situation: water drunk and added, a change in temperature, full cups after a reserve.",
            "Every number added, or water added treated as used, or ÷ replaced by × (M8); 4.5 − 1.5 for the change (M4); the noon reading given as the change (M8); 6⅔ cups rounded up to 7 (M8).",
            "Lessons 6 and 7: before calculating, ask “What happens to the quantity?” Then check backwards: 6 cups × 3/8 L = 2¼ L, which fits in 2½ L; 7 cups need 2⅝ L, which does not."),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Sometimes”, S2 is “Always” and S3 is “Never”.",
            "S1: learners who say “Always” think every root is irrational (M1). S2: learners who say “Sometimes” or “Never” do not use the product test (M7). S3: learners who say “Always” or “Sometimes” get the sign rule wrong (M4).",
            "Ask: “Can you find a case that breaks the rule?” (√9 = 3 for S1; 3/4 × 4/3 for S2; 6 ÷ (−2) for S3)."),
           ("Who Is Right?", "Whether learners can tell an exact value from a rounded display, and check it.",
            "Learners who choose Wanjiru or “Both” take the display as exact (M2).",
            "Lesson 2: multiply back. 3 × 0.3333333 is not 1, so 0.3333333 is only close to 1/3.")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Numbers, Operations and Reciprocals) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Numbers, Operations and Reciprocals (11 lines)", 11)],
    W2_RUBRIC=["1 point: says Wanjiru took the screen’s rounded number as the exact value of 1/3.",
               "1 point: gives the reason: 1/3 is exact, but its decimal goes on for ever (0.333…), so 0.3333333 is a rounded value; we write 1/3 ≈ 0.3333333, not “=”.",
               "1 point: shows a check, e.g. 3 × 0.3333333 = 0.9999999, which is not 1, while 3 × 1/3 = 1."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (operations on rational numbers; reciprocal of numbers; application of integers) and UNIT.learningOutcomes a) to e). The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 1.1 lists classifying real numbers, combined operations on rational numbers, reciprocals using calculators, and applications. This test has no calculator, so reciprocals are asked in exact form. Coverage below.",
    BL_COVER_ROWS=[
        ["a) classify real numbers as rational or irrational", "L1, L2", "Yes", "C1, C2, S1, W1, W2"],
        ["b) perform combined operations on rational numbers", "L3, L4", "Yes", "O1 to O4, S3, A3"],
        ["c) determine the reciprocal of real numbers using calculators", "L5", "Partly: reciprocals in exact form; calculator use NOT tested (no calculators)", "P1, P2, S2"],
        ["d) apply rational numbers in real-life situations", "L6, L7", "Yes", "A1, A2, A3"],
        ["e) appreciate the use of real numbers in real life (attitude)", "L7", "Not scored", "—"]],
    BL_SECTIONS="Classifying Real Numbers (C1 and the True/False set C2), Operations on Rational Numbers (O1 to O4), Reciprocals (P1, P2), Using Real Numbers (A1 to A3, with “Which working…?” A2), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (A2), a True/False set (C2), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. Every number was chosen so that it can be worked by hand in a few lines: fractions with denominators up to 12, and whole numbers up to 288. Reciprocals are asked in exact form (−2/5), not as a calculator key sequence. W1 quotes a screen display; learners do not use one.",
    BL_NOTATION="Notation: fractions written with a slash (2/3), the true minus sign, √ for square roots, ≈ for “is about”, °C for temperature, L for litres. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (11 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and checks: M1 (Lesson 1: sort 0, √9 and √2; 0 is rational and √9 an integer), M2 (Lesson 2: is π exactly 3.14? 1/3 against 0.333333333), M3 (Lesson 3 exit: correct 3/4 + 1/2 and explain the denominator), M4 and M6 (Lesson 3: sign rules and division by the divisor’s reciprocal), M5 and M9 (Lesson 4: “multiplication before division” fails; why −3² and (−3)² differ), M7 (Lesson 5: the reciprocal of −0.2 and whether 0 has one), M8 (Lessons 6 and 7: used and added, change against final temperature, multiplication instead of division, full servings).",
    BL_REAL_LIFE="Real-life items: A1 (water drunk and added, Kitui), A2 (a temperature change below and above 0 °C on the slopes of Mount Kenya), A3 (full cups of porridge after a reserve, a school). All numbers invented.",
    BL_PROBLEMS=[
        "1. Calculator wording. KICD outcome c) and Lesson 5 find reciprocals with a calculator; Lesson 8 checks calculator access. The P0 decision for this test is no calculator, so reciprocals are asked in exact form and calculator use is not tested.",
        "2. The lessons rely on companion cards RN1 to RN8 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text and the Final Explanation only.",
        "3. Lesson 6 mentions “the two separate blood-pressure columns” in its teacher moves, but no blood-pressure model appears in the learner experience (volume, credit, temperature, bottles). Not tested; recorded.",
        "4. Lesson text has some missing spaces (e.g. “classify−3,√9 andπ”). Cosmetic; not changed.",
        "5. The unit is an evaluation copy of the lesson materials (subtitleDoc) and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): only what the lessons teach AND KICD asks: rational and irrational numbers, exact and rounded values, fraction operations with signs, order of operations, reciprocals in exact form, and contexts from Lessons 6 and 7. No recurring-decimal conversion and no surds beyond √2, √5, √9.",
        "ASSUMPTION: O4 (−4² + 10) tests the Lesson 4 base idea (−3² and (−3)² differ). It overlaps with the Indices unit (essmath_1_2, N1), which teaches the same notation.",
        "ASSUMPTION: A3 asks for full cups, so 6⅔ becomes 6 (Lesson 7: six full servings, seven do not fit). Rounding up is coded M8 (the model does not match the situation).",
        "ASSUMPTION: A2 uses a temperature below 0 °C on the slopes of Mount Kenya; such early-morning readings are plausible there, and the numbers are invented."],
    BL_INVENTED=[
        ["C1", "four lists", "0 = 0/1, √9 = 3, −3/4: all rational (key). √2 (M1), π (M2: taken as 3.14), √5 (M1) are irrational."],
        ["C2", "four statements", "i T (0 = 0/1). ii F (√9 = 3, M1). iii F (π ≈ 3.14, M2). iv T. Keys T F F T."],
        ["O1", "2/3 + 1/4", "8/12 + 3/12 = 11/12. 3/7 (tops and bottoms added, M3); 11/7 (right tops, bottoms added, M3); 1/6 (multiplied, slip)."],
        ["O2", "(−3/4) ÷ (−3/2)", "(−3/4) × (−2/3) = 1/2. −1/2 (sign, M4); 9/8 (multiplied by the divisor, M6); 2 (first fraction turned over: (−4/3) × (−3/2), M6)."],
        ["O3", "24 ÷ 6 × 2", "Left to right: 4 × 2 = 8. 2 (6 × 2 first, M5); 30 (24 + 6, slip); 288 (all multiplied, slip)."],
        ["O4", "−4² + 10", "−16 + 10 = −6. 26 ((−4)² = 16, M9); 2 (−4 × 2 + 10, slip); −26 (−16 − 10, slip)."],
        ["P1", "−2/5", "−5/2, since (−2/5) × (−5/2) = 1. 5/2 and 2/5 (sign changed, M7); −2/5 (the number itself, slip)."],
        ["A1", "5/6 L, 1/2 L drunk, 1/3 L added", "5/6 − 1/2 + 1/3 = 2/3 L. 5/3 (all added, M8); 0 (the water added treated as used, M8); 1/2 (only the 1/3 used, slip)."],
        ["A2", "−1.5 °C to 4.5 °C", "4.5 − (−1.5) = 6 °C rise. 3 (sign, M4); −6 (wrong order, M4); 4.5 (final reading, M8)."],
        ["A3", "3 L, 1/2 L reserve, 3/8 L cups", "(3 − 1/2) ÷ 3/8 = 5/2 × 8/3 = 20/3 = 6⅔, so 6 full cups (check 6 × 3/8 = 2¼ ≤ 2½). 7 (rounded up, M8); 8 (reserve left out: 3 ÷ 3/8, slip); 15/16 (multiplied, M8)."],
        ["S1 to S3", "roots; reciprocal product; signs", "S1: √9 = 3 rational, √2 irrational: Sometimes. S2: x × 1/x = 1 for x ≠ 0: Always. S3: positive ÷ negative is negative: Never."],
        ["W1, W2", "1 ÷ 3 on a screen", "Otieno is right: 3 × 0.3333333 = 0.9999999 ≠ 1, so 1/3 ≈ 0.3333333. Wanjiru takes the display as exact (M2)."]],
    BL_JUDGE=[
        "KICD outcome c) says reciprocals “using calculators”. Is it acceptable that this paper asks reciprocals in exact form only, and calculator use is checked in the lessons?",
        "O4 (−4² + 10): Lesson 4 teaches it, but it is also an Indices idea. Keep it here, or leave it to the Indices test?",
        "A2: is a temperature below 0 °C familiar to Essential learners in your area, or should another signed change (a phone credit balance, as in Lesson 6) be used?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached: Lesson 8 (the independent numerical decision task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say what to do with an outcome that names a calculator (outcome c); this set tests the reciprocal idea in exact form and flags it (Section 8)."],
)

if __name__ == "__main__":
    S1.run_single(spec)
