#!/usr/bin/env python3
"""Unit data for Mathematics_Quadratic_Expressions_and_Equations_v3 (module math_1_3, unit ARES-U-38N2HYA8). Built with prepost_v3_math_engine.py.
Run from the repo root:  venv/bin/python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_1_3.py"""
import sys
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_math_engine as E
from prepost_v3_math_engine import mcq, tf, asn, w2

UNIT_ID = "ARES-U-38N2HYA8"; MODULE = "math_1_3"; KICD_ID = "1.3"
PFX = "Mathematics_Quadratic_Expressions_and_Equations_"; TITLE_SUB = "Quadratic Expressions and Equations"
OUT_NAME = "Mathematics_Quadratic_Expressions_and_Equations_v3"; FOLDER = "SS1.3_Quadratic_Expressions_and_Equations"
HEADER_TXT = "Grade 10 Mathematics · Quadratic Expressions and Equations · Pre/Post Assessment v3 (draft)"

LESSONS = [
    (1, "ARES-L-Q3FVJEWE", "Forming Quadratic Expressions from Areas: Mama Wanjiru's Kericho Garden"),
    (2, "ARES-L-84XCR7C8", "Deriving the Squares Identities from Area: Why 12² = (10 + 2)² and 8² = (10 − 2)²"),
    (3, "ARES-L-EKEXWHK7", "Cutting a Small Square from a Large Square: Difference of Two Squares"),
    (4, "ARES-L-SFZCVQCK", "Factorising x² + bx + c: Running the Expansion Backwards to Find the Garden"),
    (5, "ARES-L-67PJPW40", "Factorising ax² + bx + c (a ≠ 1) and Special Cases: Which Method Works Best?"),
    (6, "ARES-L-14MVT2X0", "One Equation, One Garden: Solving Quadratic Equations by Factorisation"),
    (7, "ARES-L-K73J4TVR", "Forming and Solving Quadratic Equations from Real-Life Situations: Mandazi Tray, Path Around the Shamba and Thrown Ball"),
    (8, "ARES-L-PVADMKM1", "Applying and Synthesising: Design a School-Garden Plot for a Target Area"),
]

CODES = [
    ("M1", "Squares a bracket term by term or gets the middle term wrong: (x + 3)² = x² + 9, or (a + b)² = a² + b².", "Expressions and identities"),
    ("M2", "Expands by multiplying only some of the terms, or doubles instead of squaring: x(x + 5) = x² + 5; (x + 3)² = 2x + 6.", "Expressions and identities"),
    ("M3", "Factorises by looking at the last number only, or gets the signs wrong: x² + 7x + 12 = (x + 2)(x + 6); x² + 2x − 15 = (x − 5)(x + 3).", "Factorising"),
    ("M4", "Mixes up the identities: a² − b² = (a − b)², or 52² − 48² = 52 − 48.", "Identities (Core)"),
    ("M5", "Does not reverse the sign when solving: (x + 4)(x − 3) = 0 gives x = 4 or x = −3.", "Equations"),
    ("M6", "Thinks a product equal to a number other than 0 can be split into factors equal to that number (x(x + 2) = 15 gives x = 15 or x + 2 = 15), or does not know why the product must be 0.", "Equations"),
    ("M7", "Does not use the situation: keeps a negative length, gives only one of the two solutions, or says an equation always has two.", "Equations"),
    ("M8", "Forms the expression wrongly from words: “4 more than” as 4x, or a path of width w adds w (not 2w) to each side.", "Forming"),
    ("M9", "Ignores the number in front of x² or leaves a common factor in the answer: 2x² + 7x + 3 = (x + 1)(x + 3); 3x² + 6x = x(3x + 6).", "Factorising"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    mcq("I1", "both", "A rectangular plot is x metres wide. It is 5 metres longer than it is wide. Which expression gives its area in square metres?",
        [("5x²", "M8"), ("x² + 5", "M2"), ("x² + 5x", None), ("4x + 10", "calc")], "1.3 a", "L1"),
    mcq("I2", "both", "(x + 3)² = ?",
        [("x² + 9", "M1"), ("x² + 6x + 9", None), ("2x + 6", "M2"), ("x² + 12x + 9", "calc")], "1.3 b, c", "L2"),
    mcq("I3", "both", "Which working gives the correct answer to I2?",
        [("(x + 3)² = x² + 3² = x² + 9", "M1"), ("(x + 3)² = x² + 2 × 3 = x² + 6", "M2"),
         ("(x + 3)² = 2 × (x + 3) = 2x + 6", "M2"), ("(x + 3)(x + 3) = x² + 6x + 9", None)], "1.3 b, c", "L2"),
    mcq("I4", "both", "Factorise  x² + 7x + 12.",
        [("(x + 2)(x + 6)", "M3"), ("(x + 1)(x + 12)", "M3"), ("(x + 3)(x + 4)", None), ("(x − 3)(x − 4)", "M3")], "1.3 d", "L4"),
    mcq("I5", "both", "Factorise  2x² + 7x + 3.",
        [("(x + 1)(x + 3)", "M9"), ("(2x + 1)(x + 3)", None), ("(2x + 3)(x + 1)", "M3"), ("2(x + 1)(x + 3)", "M9")], "1.3 d", "L5"),
    mcq("I6", "core", "Factorise  x² − 49.",
        [("(x − 7)²", "M4"), ("(x − 7)(x + 7)", None), ("(x + 7)²", "M4"), ("(x − 49)(x + 1)", "M3")], "1.3 b, d", "L3"),
    mcq("I7", "core", "Use a² − b² = (a − b)(a + b) to work out 52² − 48².",
        [("400", None), ("16", "M4"), ("4", "M4"), ("10 000", "M4")], "1.3 c", "L3"),
    mcq("I8", "core", "Factorise  x² + 2x − 15.",
        [("(x − 5)(x + 3)", "M3"), ("(x + 5)(x + 3)", "M3"), ("(x + 5)(x − 3)", None), ("(x − 15)(x + 1)", "M3")], "1.3 d", "L4"),
    tf("I9", "ess", "Decide whether each statement is True or False.",
       [("(x + 2)(x + 3) = x² + 5x + 6", "T", "M2"), ("(x + 4)² = x² + 16", "F", "M1"),
        ("x² − 25 = (x − 5)(x + 5)", "T", "M4"), ("The solutions of (x − 1)(x + 6) = 0 are x = 1 and x = 6", "F", "M5")], "1.3 b, c, f", "L2–L4, L6"),
    mcq("E1", "both", "The solutions of (x + 4)(x − 3) = 0 are",
        [("x = 4 or x = −3", "M5"), ("x = −4 or x = 3", None), ("x = −4 only", "M7"), ("x = 4 or x = 3", "M5")], "1.3 f", "L6"),
    mcq("E2", "both", "A tray holds 45 mandazi in rows. There are x rows and 4 more columns than rows. Which equation is correct?",
        [("x² + 4x = 45", None), ("x² + 4 = 45", "M2"), ("4x² = 45", "M8"), ("x + (x + 4) = 45", "calc")], "1.3 e, g", "L7"),
    mcq("E3", "both", "A rectangle has width w metres and length (w + 2) metres. Its area is 24 square metres, and (w + 6)(w − 4) = 0. What is the width?",
        [("6 m", "M5"), ("4 m or −6 m", "M7"), ("−6 m", "M7"), ("4 m", None)], "1.3 f, g", "L6, L7"),
    mcq("E4", "core", "The solutions of x² − 5x + 6 = 0 are",
        [("x = −2 or x = −3", "M5"), ("x = 6 or x = −1", "M3"), ("x = 2 or x = 3", None), ("x = 2 only", "M7")], "1.3 f", "L6"),
    mcq("E5", "core", "A path of width w metres goes all round a plot that is 12 m long and 8 m wide. Which expression gives the length of the outer rectangle in metres?",
        [("12 + w", "M8"), ("12 + 2 \u00d7 8", "calc"), ("12w", "M8"), ("12 + 2w", None)], "1.3 e, g", "L7"),
    mcq("E6", "ess", "Factorise  3x² + 6x.",
        [("x(3x + 6)", "M9"), ("3(x² + 2x)", "M9"), ("3x(x + 2)", None), ("3x(x + 6)", "M9")], "1.3 d", "L5"),
    asn("S1", "both", "For any numbers a and b, (a + b)² = a² + b².", "Sometimes", "M1", "Understanding check (1.3 b)", "L2"),
    asn("S2", "core", "For any numbers a and b, (a + b)(a − b) = a² − b².", "Always", "M4", "Understanding check (1.3 b)", "L3"),
    asn("S3", "both", "If two numbers multiply to give 0, then at least one of them is 0.", "Always", "M6", "Understanding check (1.3 f)", "L6"),
    asn("S4", "core", "A quadratic equation has two different solutions.", "Sometimes", "M7", "Understanding check (1.3 f)", "L6"),
    asn("S5", "ess", "The width of a rectangle can be a negative solution of an equation.", "Never", "M7", "Understanding check (1.3 g)", "L6, L7"),
    mcq("W1", "both", "Who is right?",
        [("Otieno", None), ("Wanjiru", "M6"), ("Both of them", "M6"), ("Neither of them", "calc")], "1.3 f", "L6"),
    w2("1.3 f", "L6"),
]

W1 = dict(intro="Two learners solved  x(x + 2) = 15.",
          cols=[("Wanjiru’s working", ["x(x + 2) = 15", "x = 15  or  x + 2 = 15", "x = 15  or  x = 13"]),
                ("Otieno’s working", ["x(x + 2) = 15", "x² + 2x − 15 = 0", "(x + 5)(x − 3) = 0", "x = −5  or  x = 3"])])

PAPERS = {
    "core": dict(name="Core", long="Core Mathematics", mins=35, sections=[
        ("Expressions and Identities", ["I1", "I2", "I3", "I6", "I7"]), ("Factorising", ["I4", "I5", "I8"]),
        ("Quadratic Equations", ["E1", "E2", "E3", "E4", "E5"]),
        ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]), ("Who Is Right?", ["W1", "W2"])]),
    "ess": dict(name="Essential", long="Essential Mathematics", mins=30, sections=[
        ("Expressions and Identities", ["I1", "I2", "I3", "I9"]), ("Factorising", ["I4", "I5", "E6"]),
        ("Quadratic Equations", ["E1", "E2", "E3"]),
        ("Always, Sometimes or Never True?", ["S1", "S3", "S5"]), ("Who Is Right?", ["W1", "W2"])])}

NUM = {"I7": [400, 16, 4, 10000]}

def check():
    xs = range(-10, 11)
    def eq(f, g): return all(f(x) == g(x) for x in xs)
    def ne(f, g): return not eq(f, g)
    assert 5 * 0 + 0 == 0 and eq(lambda x: x * (x + 5), lambda x: x * x + 5 * x) and ne(lambda x: x * (x + 5), lambda x: x * x + 5) and ne(lambda x: x * (x + 5), lambda x: 5 * x * x)
    assert ne(lambda x: x * (x + 5), lambda x: 4 * x + 10)           # perimeter 2(x + x + 5) = 4x + 10
    assert eq(lambda x: (x + 3) ** 2, lambda x: x * x + 6 * x + 9) and all(ne(lambda x: (x + 3) ** 2, f) for f in (lambda x: x * x + 9, lambda x: 2 * x + 6, lambda x: x * x + 12 * x + 9))
    assert eq(lambda x: (x + 3) * (x + 3), lambda x: x * x + 6 * x + 9)
    for f in (lambda x: (x + 2) * (x + 6), lambda x: (x + 1) * (x + 12), lambda x: (x - 3) * (x - 4)): assert ne(f, lambda x: x * x + 7 * x + 12)
    assert eq(lambda x: (x + 3) * (x + 4), lambda x: x * x + 7 * x + 12)
    assert eq(lambda x: (2 * x + 1) * (x + 3), lambda x: 2 * x * x + 7 * x + 3)
    for f in (lambda x: (x + 1) * (x + 3), lambda x: (2 * x + 3) * (x + 1), lambda x: 2 * (x + 1) * (x + 3)): assert ne(f, lambda x: 2 * x * x + 7 * x + 3)
    assert eq(lambda x: (x - 7) * (x + 7), lambda x: x * x - 49) and ne(lambda x: (x - 7) ** 2, lambda x: x * x - 49) and ne(lambda x: (x + 7) ** 2, lambda x: x * x - 49) and ne(lambda x: (x - 49) * (x + 1), lambda x: x * x - 49)
    assert 52 ** 2 - 48 ** 2 == 400 == (52 - 48) * (52 + 48) and (52 - 48) ** 2 == 16 and 52 - 48 == 4 and (52 + 48) ** 2 == 10000
    assert eq(lambda x: (x + 5) * (x - 3), lambda x: x * x + 2 * x - 15)
    for f in (lambda x: (x - 5) * (x + 3), lambda x: (x + 5) * (x + 3), lambda x: (x - 15) * (x + 1)): assert ne(f, lambda x: x * x + 2 * x - 15)
    assert eq(lambda x: 3 * x * (x + 2), lambda x: 3 * x * x + 6 * x) and eq(lambda x: x * (3 * x + 6), lambda x: 3 * x * x + 6 * x) and eq(lambda x: 3 * (x * x + 2 * x), lambda x: 3 * x * x + 6 * x)   # M9 options are equal but not fully factorised
    assert ne(lambda x: 3 * x * (x + 6), lambda x: 3 * x * x + 6 * x)
    # I9: (x+2)(x+3), (x+4)^2, x^2-25, roots of (x-1)(x+6)
    assert eq(lambda x: (x + 2) * (x + 3), lambda x: x * x + 5 * x + 6) and ne(lambda x: (x + 4) ** 2, lambda x: x * x + 16) and eq(lambda x: x * x - 25, lambda x: (x - 5) * (x + 5))
    assert [x for x in xs if (x - 1) * (x + 6) == 0] == [-6, 1]
    # E1, E4: roots
    assert [x for x in xs if (x + 4) * (x - 3) == 0] == [-4, 3] and [x for x in xs if x * x - 5 * x + 6 == 0] == [2, 3]
    assert (6 * -1) == -6 and 6 + -1 != -5     # E4 option B: product 6 but wrong sum 5
    # E2: x rows, x+4 columns, 45 mandazi: x = 5 gives 5 * 9
    assert 5 * (5 + 4) == 45 and [x for x in xs if x * x + 4 * x - 45 == 0] == [-9, 5]
    # E3: w(w+2) = 24, w = 4 gives 4*6; (w+6)(w-4)
    assert 4 * 6 == 24 and eq(lambda w: (w + 6) * (w - 4), lambda w: w * w + 2 * w - 24)
    # E5: outer length 12 + 2w
    assert 12 + 2 * 3 == 18
    # S1 Sometimes: a = 0 works, a = b = 1 fails; S2 Always; S4 Sometimes (x^2 = 0 has one, x^2 - 1 has two)
    assert (0 + 5) ** 2 == 0 ** 2 + 5 ** 2 and (1 + 1) ** 2 != 1 + 1
    assert all((a + b) * (a - b) == a * a - b * b for a in xs for b in xs)
    assert [x for x in xs if x * x == 0] == [0] and [x for x in xs if x * x - 1 == 0] == [-1, 1]
    # W1: x(x+2) = 15 : roots 3 and -5; Wanjiru's x = 13 gives 13*15
    assert [x for x in xs if x * (x + 2) == 15] == [-5, 3] and 13 * 15 == 195 and 3 * 5 == 15 and eq(lambda x: (x + 5) * (x - 3), lambda x: x * x + 2 * x - 15)

PAPER_NOTE = "Difference of two squares (I6, I7, S2), the equations E4 and E5, and the statement S4 are Core only."
NOT_TESTED = "Not tested on paper: deriving the identities from area tiles and cut-out squares (Lessons 1 to 3), and designing a plot for a target area (Lesson 8). These are hands-on tasks; check them during the lessons."
HOW_BULLETS = [
    "Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
    "“Which working…?” (I3) shows whether a right answer came from the right method.",
    "True / False (I9, Essential only) checks four statements about expanding, factorising and solving.",
    "Always / Sometimes / Never tests understanding, not procedure.",
    "Who is right? (W1, W2) is the only written answer.",
    "Real-life questions (I1 a plot, E2 a tray of mandazi, E3 a rectangle, E5 a path round a plot) apply the algebra to Kenyan situations."]
MAP_NOTE = "Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 1.3 (a to h). Lesson numbers are the Core lessons of the 8-lesson unit (Lessons 1 to 8; Lesson 8 is taught in two 40-minute periods). Lesson 8 has no question (see the Build Log). Essential lesson numbers are not shown: the Maths leads will add them."
NOTES = [
    ("Section 1: Expressions and Identities", "Whether learners form an area expression, expand (x + 3)² and use the identities (including 52² − 48² on Core).",
     "Squaring term by term (M1); multiplying only some terms or doubling (M2); the wrong word-to-algebra step (M8); mixing up the identities (M4, Core).",
     "Lessons 1 to 3. Ask: “What is the area of the whole square? Draw (x + 3) by (x + 3).”"),
    ("Section 2: Factorising", "Whether learners find two numbers with the right sum and product, take care with signs, and cope with a number in front of x².",
     "Looking at the product only or wrong signs (M3); ignoring the 2 in 2x² + 7x + 3, or leaving a common factor outside the answer (M9).",
     "Lessons 4 and 5. Always check by expanding the answer."),
    ("Section 3: Quadratic Equations", "Whether learners solve a factorised equation, use the situation to choose the answer and form equations from words.",
     "Not reversing the sign of the bracket number (M5); keeping a negative width or giving one root (M7); the wrong expression from the words (M8).",
     "Lessons 6 and 7. Substitute the answer into the situation."),
    ("Always / Sometimes / Never", "Understanding behind the procedures. Core: S1 and S4 are “Sometimes”, S2 and S3 are “Always”. Essential: S1 is “Sometimes”, S3 is “Always”, S5 is “Never”.",
     "S1: learners who say “Always” think (a + b)² = a² + b² (M1). S3: the zero-product rule (M6). S4 and S5: M7.",
     "Ask: “Can you find numbers that break the rule?” (a = 1, b = 1 for S1; x² = 0 for S4)."),
    ("Who Is Right?", "Whether learners see that a product equal to 15 cannot be split into factors equal to 15, and can check by substituting.",
     "Learners who choose Wanjiru or “Both” set each bracket equal to 15 (M6).",
     "Lesson 6: rearrange to 0 first, then factorise. Check: 13 × 15 is not 15.")]
LEVEL_INTRO = "Give each learner a level for each of the three main sections and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The Always / Sometimes / Never and Who Is Right? lines are few and count in the whole-paper level only."
LEVEL_SECS = [("Expressions and Identities, Core", "core", "Expressions"), ("Expressions and Identities, Essential", "ess", "Expressions"),
              ("Factorising, Core", "core", "Factorising"), ("Factorising, Essential", "ess", "Factorising"),
              ("Quadratic Equations, Core", "core", "Quadratic Equations"), ("Quadratic Equations, Essential", "ess", "Quadratic Equations")]
W2_RUBRIC = ["1 point: says Wanjiru set each bracket equal to 15 (x = 15 or x + 2 = 15) although the product is not 0.",
             "1 point: gives the reason: the rule “one factor must be 0” works only when the product is 0, so the equation must first be rearranged to x² + 2x − 15 = 0 and factorised.",
             "1 point: shows a check by substituting: x = 3 gives 3 × 5 = 15, but Wanjiru’s x = 13 gives 13 × 15 = 195, not 15."]

FILES_ROWS = [
    ["KICD", "data/raw/curriculum_pdfs/Grade10_Mathematics_Curriculum.pdf, Strand 1.0, Sub-Strand 1.3; the outcomes a) to h) as printed in generators/data/math_1_3_data.js (UNIT.learningOutcomes)."],
    ["Essential plan", "generators/data/essmath_1_3_data.js (unit ARES-U-BRYNC4W6, titled Quadratic Equations (I), 9 lessons, read only) was used ONLY to check the Essential scope: it names forming expressions and equations, factorising (including a non-unit leading coefficient and common factors) and solving by factorisation. Its materials (QE1 to QE9) are not in the repository, so no Essential question was matched to an Essential lesson."]]
KICD_PARA = "KICD outcomes a) to h). Outcome b (derive the identities from area) cannot be tested on paper as a derivation; it is tested as use of the identities and error analysis. Outcome h (explore uses of quadratic equations) is not scored. Lesson 8 (design a plot for a target area) has no question."
KICD_ROWS = [
    ["a) form quadratic expressions", "L1", "Yes", "I1"],
    ["b) derive the identities from area", "L2, L3", "Partly: use of the identities, not the derivation", "I2, I3, I6, I9, S1, S2"],
    ["c) apply the identities in numerical cases", "L2, L3", "Yes", "I2, I3, I7"],
    ["d) factorise quadratic expressions", "L4, L5", "Yes", "I4, I5, I6, I8, E6"],
    ["e) form quadratic equations", "L6, L7", "Yes", "E2, E5"],
    ["f) solve quadratic equations by factorisation", "L6, L7", "Yes", "E1, E3, E4, S3, S4, W1, W2"],
    ["g) apply quadratic equations to real life", "L7, L8", "Yes (L7 only)", "E2, E3, E5, S5"],
    ["h) explore the use of quadratic equations", "L8", "Not scored", "—"]]
CODE_ORIGIN = "Nine misconception codes (M1 to M9) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. They come from the Observable indicators in the unit: M1 and M2 (Lessons 1 and 2: x² + 3 and 12² = 100 + 4), M3 (Lesson 4 signs and sum/product), M4 (Lesson 3: confusing a² − b² with (a − b)²), M5 (Lesson 6: (x − 12)(x + 9) sign error), M6 (Lesson 6: stopping at (x + 12)(x − 9) = 108), M7 (Lessons 6 and 7: rejecting the negative root), M8 (Lesson 7: 12 + w instead of 12 + 2w), M9 (Lesson 5: a ≠ 1)."
REAL_LIFE = "Real-life items: I1 (a plot), E2 (a tray of 45 mandazi, a new number: the lesson uses 60), E3 (a rectangle), E5 (a path round a plot). The other items are clean worked problems."
MISC_BULLETS = [
    "Formulas and meanings GIVEN: I7 gives a² − b² = (a − b)(a + b) so that the item tests using it (Lesson 3). The identity in I6 is not given. Expansion and factorising rules are not given.",
    "Notation: squares and cubes as Unicode superscripts; brackets and signs on one line; the minus sign is the true minus; thousands with a space (10 000)."]
PROBS = [
    "1. Derivation. KICD outcome b says “derive the quadratic identities from the concept of area”. The unit does this with tiles and cut-out squares (Lessons 2 and 3). A paper test cannot test the derivation, so the identities are tested by use and by error analysis (S1, S2, I2, I3, I6, I7). Recorded, not corrected.",
    "2. Lesson 8 is 80 minutes taught as two separate 40-minute periods (no double period). The unit calls this “8 lessons”; the posttest is taken after the second period of Lesson 8. Teachers should confirm.",
    "3. Lesson 7 solves a thrown-ball equation (with a table and sketch in class). It is not tested here; the equation needs a division by 5 and a context about time.",
    "4. Essential scope. The Essential plan is a separate unit with its own title (Quadratic Equations (I)) and 9 lessons. It names forming and factorising expressions and solving by factorisation. See Section 5.",
    "5. Spelling and context. The unit is consistently British. The tray lesson uses 60 mandazi; E2 uses 45 so that the pretest does not repeat the lesson’s own example."]
ASSUMPTIONS = [
    "ASSUMPTION FOR THE MATHS LEADS TO CHECK (Essential scope): the Essential plan essmath_1_3 lists forming expressions and equations, factorising and solving by factorisation, and its lesson titles mention auditing identities (Lesson 3), a non-unit leading coefficient (Lesson 5) and common-factor and repeated-root equations (Lesson 6). The Essential paper therefore keeps: forming an area expression (I1), expanding (x + 3)² and its working (I2, I3), factorising x² + 7x + 12 and 2x² + 7x + 3 (I4, I5), solving a factorised equation (E1), forming and interpreting an equation (E2, E3), and S1, S3, W1. Difference of two squares (I6, I7, S2), factorising with signs (I8), the equations E4 and E5 and S4 are Core only. Essential-only items: I9 (True/False), E6 (common factor) and S5 (negative width). The leads must confirm that Essential learners expand (x + 3)² and factorise 2x² + 7x + 3, and meet the difference of two squares in the True/False set (I9 iii).",
    "ASSUMPTION: no question tests Lesson 8. Lesson 8 is the design and synthesis lesson (target area 54 m²); the equation work it uses is tested through E1 to E5."]
INVENTED = [
    ["I1", "plot x by x + 5", "Area x(x + 5) = x² + 5x. 5x² (5x as the length, M8); x² + 5 (M2); 4x + 10 is the perimeter (slip)."],
    ["I2, I3", "(x + 3)²", "x² + 6x + 9. x² + 9 (M1); 2x + 6 (M2); x² + 12x + 9 (slip). I3 gives four workings."],
    ["I4", "x² + 7x + 12", "(x + 3)(x + 4): 3 + 4 = 7, 3 × 4 = 12. (x + 2)(x + 6) has product 12 and sum 8; (x + 1)(x + 12) sum 13; (x − 3)(x − 4) sum −7 (all M3)."],
    ["I5", "2x² + 7x + 3", "(2x + 1)(x + 3) = 2x² + 7x + 3. (x + 1)(x + 3) and 2(x + 1)(x + 3) ignore the 2 (M9); (2x + 3)(x + 1) = 2x² + 5x + 3 (M3)."],
    ["I6", "x² − 49", "(x − 7)(x + 7). (x − 7)², (x + 7)² (M4); (x − 49)(x + 1) = x² − 48x − 49 (M3)."],
    ["I7", "52² − 48²", "(52 − 48)(52 + 48) = 4 × 100 = 400 (2704 − 2304). 16 = 4², 4, 10 000 = 100² (M4)."],
    ["I8", "x² + 2x − 15", "(x + 5)(x − 3): 5 + (−3) = 2, 5 × (−3) = −15. Wrong signs or sums (M3)."],
    ["I9", "four statements", "(x + 2)(x + 3) = x² + 5x + 6 (T); (x + 4)² = x² + 8x + 16, not x² + 16 (F); x² − 25 = (x − 5)(x + 5) (T); (x − 1)(x + 6) = 0 gives 1 and −6 (F). Keys T F T F."],
    ["E1", "(x + 4)(x − 3) = 0", "x = −4 or 3. x = 4 or −3 and x = 4 or 3 (M5); −4 only (M7)."],
    ["E2", "45 mandazi, x rows, x + 4 columns", "x(x + 4) = 45, so x² + 4x = 45 (x = 5: 5 × 9 = 45). Invented situation."],
    ["E3", "w(w + 2) = 24", "(w + 6)(w − 4) = 0, w = 4 (4 × 6 = 24); −6 is not a width. Invented."],
    ["E4", "x² − 5x + 6 = 0", "(x − 2)(x − 3) = 0, so x = 2 or 3. −2, −3 (M5); 6 or −1 has product −6 (M3); 2 only (M7)."],
    ["E5", "path width w, plot 12 m by 8 m", "Outer length 12 + 2w (a path on both ends). 12 + w (M8); 12 + 2 \u00d7 8 (slip)."],
    ["E6", "3x² + 6x", "3x(x + 2). x(3x + 6), 3(x² + 2x) are not fully factorised; 3x(x + 6) = 3x² + 18x (all M9)."],
    ["S1 to S5", "identities and roots", "S1: a = 0 works, a = b = 1 fails. S2: always (checked for integers −6 to 6). S3: zero-product rule. S4: x² = 0 has one solution, x² − 1 = 0 has two. S5: a width is a length."],
    ["W1, W2", "x(x + 2) = 15", "x = 3 or −5 (3 × 5 = 15). Wanjiru’s x = 13 gives 13 × 15 = 195."]]
JUDGE = [
    "Essential scope (Section 5): do Essential learners expand (x + 3)² (I2, I3), factorise 2x² + 7x + 3 (I5), and meet x² − 25 as a difference of two squares (I9 iii)? Is E3 (reading a context equation) in the Essential plan?",
    "Size: 18 (Core) and 17 (Essential) circled lines because of the 85% rule. Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
    "I7 gives the identity a² − b² = (a − b)(a + b). Should learners have to recall it?",
    "S4 (a quadratic equation has two different solutions, “Sometimes”) is a hard understanding item. Keep or replace?",
    "E2 (45 mandazi) differs from the lesson’s 60 mandazi on purpose. Is a new number acceptable, or should the pretest use the lesson’s own tray?",
    "W2: is the 3-point rubric (name, reason, check by substituting) easy to mark?",
    "Time check: take each paper yourself; on first use record how long learners actually took. Claude has not timed any learner."]
NOT_REACHED = "Lessons-covered map. Reached: Lessons 1 to 7. NOT reached by any question: Lesson 8 (design a school-garden plot for a target area; two 40-minute periods). Lesson 1 is reached only by I1; Lesson 3 by I6, I7 and S2; Lesson 5 by I5 and E6; Lesson 7 by E2, E3, E5 and S5."
GUIDE_ISSUES = [
    "1. The question-map column says “Lessons”; the Essential lesson numbers are not given because the Essential plan materials are not in the repository.",
    "2. Where a lesson is taught in two periods (here Lesson 8), the guide should say whether the posttest follows the second period."]

if __name__ == "__main__":
    E.main(sys.modules[__name__])
