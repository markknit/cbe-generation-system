#!/usr/bin/env python3
"""Build Mathematics_Vectors_v3 (module math_2_8, unit ARES-U-CQBCJ5SQ) in the Maths format of guide v0.4 (Core about 35 min, Essential 30 min).
Shared engine: prepost_v3_maths_lib.py (copy of the structure of prepost_v3_math_1_2.py, which is not modified).
Run: venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_8.py   (from repo root)"""
T_NOTE = "Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test if most learners cannot finish."   # teacher reply r3 #1
import sys, math
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_maths_lib as lib
from prepost_v3_maths_lib import mcq

LESSONS = [
    (1, "ARES-L-DG56V78R", "Why Does 8 km Take You to Westlands or South B? Launching the Matatu Phenomenon"),
    (2, "ARES-L-9TVHTGQ1", "Observe + Represent — Drawing the Matatu Journey as an Arrow"),
    (3, "ARES-L-RJ9VDQ7F", "Adding Vectors: Finding the Resultant of a Two-Leg Matatu Journey"),
    (4, "ARES-L-A2QAFXHY", "Scaling the Journey: Scalar Multiplication and Subtraction of Vectors"),
    (5, "ARES-L-RCGSRT0H", "Column Vectors & Position Vectors — Giving Every Nairobi Landmark an Address"),
    (6, "ARES-L-NKYSFBC4", "Magnitude & Midpoint — How Far Is the Fishing Ground, and Where Is the Halfway Mark?"),
    (7, "ARES-L-57YTPT6J", "Translation Vector as a Transformation: Moving Shapes the Matatu Way"),
    (8, "ARES-L-W6KGTC06", "Model Build, Consolidation & Final Explanation — Vectors in Nakuru: Synthesising the Complete Journey"),
]

CODES = [
    ("M1", "Treats a vector like a scalar and ignores direction: thinks two vectors with the same length are equal, or that a mass or a time is a vector.", "Vectors and scalars"),
    ("M2", "Combines column vectors wrongly: adds the two numbers inside one vector, adds when asked to subtract, adds only one row, or multiplies instead of adding.", "Adding and subtracting"),
    ("M3", "Works out a length by adding the components ((5 over 12) has length 17) or forgets the square root (169), or thinks the lengths of vectors always add.", "Magnitude (Core)"),
    ("M4", "Multiplies a vector by a number wrongly: multiplies only one component, adds the number instead, or thinks a negative number does not reverse the direction.", "Scalar multiples"),
    ("M5", "Gets the order wrong: finds AB as OA − OB, finds a translation as object minus image, or gives an end point as the vector.", "Position vectors, translation"),
    ("M6", "Midpoint: adds the coordinates without halving, halves the difference, or halves only one coordinate.", "Midpoint (Core)"),
    ("M7", "Thinks AB and BA are the same vector (ignores the order of the letters and the direction).", "Notation"),
    ("M8", "Translation: applies the vector with the wrong sign, to only one coordinate, or gives the vector itself as the image (Core).", "Translation (Core)"),
    ("M9", "Reads a column vector the wrong way round (the number below first), or confuses a point’s coordinates with a vector.", "Column vectors"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    # ---- Section 1: Vectors and notation
    mcq("V1", "both", "Which of these quantities is a vector?",
        [("The mass of a sack of maize", "M1"), ("The time a matatu takes to reach Nakuru", "M1"), ("The temperature in Eldoret", "M1"), ("A walk of 3 km north", None)], "2.8 a", "L1"),
    mcq("V2", "both", "Two matatus leave Kencom. One goes 8 km north-west and the other goes 8 km south-east. Are the two journeys equal vectors?",
        [("Yes, both journeys are 8 km long", "M1"), ("No, their directions are different", None), ("Yes, because they start at the same place", "M1"), ("No, because one of the journeys must be longer", "calc")], "2.8 d", "L1–L2"),
    dict(code="E1", kind="tf", paper="ess", stem="Decide whether each statement is True or False.",
         lines=[("A vector has both a size and a direction.", "T", "M1"), ("The mass of a bag of maize is a vector.", "F", "M1"),
                ("The column vector (3 over 4) means 3 across and 4 up.", "T", "M9"), ("The column vectors (3 over 4) and (4 over 3) are equal.", "F", "M9")],
         outcome="2.8 a, b, g", lessons="L1, L2, L5"),
    # ---- Section 2: Adding and scaling
    mcq("V4", "both", "a = (2 over 5) and b = (3 over 1). What is a + b?",
        [("(5 over 6)", None), ("(7 over 4)", "M2"), ("(5 over 5)", "M2"), ("(6 over 5)", "calc")], "2.8 e, g", "L3"),
    mcq("V5", "both", "Which working gives the correct answer to V4?",
        [("(2 + 3 over 5)", "M2"), ("(2 × 3 over 5 × 1) = (6 over 5)", "calc"), ("(2 + 3 over 5 + 1)", None), ("(2 + 5 over 3 + 1)", "M2")], "2.8 e", "L3"),
    mcq("V6", "both", "Kamau walks 3 km east and 2 km north. Then he walks 1 km east and 4 km north. Which column vector gives his position from the start?",
        [("(6 over 4)", "M9"), ("(5 over 5)", "M2"), ("(2 over 2)", "calc"), ("(4 over 6)", None)], "2.8 e, g", "L3"),
    mcq("V7", "both", "a = (2 over −1). What is 3a?",
        [("(6 over −3)", None), ("(6 over −1)", "M4"), ("(5 over 2)", "M4"), ("(−6 over 3)", "calc")], "2.8 f, g", "L4"),
    mcq("V8", "both", "p = (5 over 4) and q = (2 over 1). What is p − q?",
        [("(7 over 5)", "M2"), ("(−3 over −3)", "M5"), ("(3 over 3)", None), ("(3 over 5)", "M2")], "2.8 e, f", "L4"),
    # ---- Section 3: Position, length, midpoint, translation
    mcq("V9", "both", "On a grid with origin O, the point P is at (4, 7). What is the position vector OP?",
        [("(7 over 4)", "M9"), ("(4 over 7)", None), ("(−4 over −7)", "M5"), ("(11 over 0)", "M2")], "2.8 g, h", "L5"),
    mcq("V10", "core", "What is the magnitude (length) of the vector (5 over 12)?",
        [("17", "M3"), ("169", "M3"), ("7", "calc"), ("13", None)], "2.8 i", "L6"),
    mcq("V11", "core", "A boat on Lake Victoria travels 9 km east and 12 km north. How far is it, in a straight line, from where it started?",
        [("21 km", "M3"), ("225 km", "M3"), ("15 km", None), ("3 km", "calc")], "2.8 i", "L6"),
    mcq("V12", "core", "A is the point (2, 3) and B is the point (8, 9). What are the coordinates of the midpoint of AB?",
        [("(10, 12)", "M6"), ("(5, 6)", None), ("(3, 3)", "M6"), ("(5, 9)", "M6")], "2.8 j", "L6"),
    mcq("V13", "core", "The point P(1, 2) is translated by the vector (3 over −1). What are the coordinates of the image of P?",
        [("(−2, 3)", "M8"), ("(3, −1)", "M8"), ("(4, 3)", "M8"), ("(4, 1)", None)], "2.8 k", "L7"),
    mcq("V14", "core", "A point moves from (2, 5) to (6, 3) under a translation. What is the translation vector?",
        [("(−4 over 2)", "M5"), ("(8 over 8)", "M2"), ("(4 over −2)", None), ("(4 over 2)", "M8")], "2.8 k", "L7"),
    # ---- Always / Sometimes / Never
    dict(code="S1", kind="asn", paper="both", stem="Two vectors with the same length are equal vectors.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (2.8 a, d)", lessons="L1–L2"),
    dict(code="S2", kind="asn", paper="both", stem="For two different points A and B, the vector BA is equal to the vector AB.", ans="Never", wrong="M7",
         outcome="Understanding check (2.8 b, d)", lessons="L2"),
    dict(code="S3", kind="asn", paper="both", stem="Multiplying a vector by a negative number reverses its direction.", ans="Always", wrong="M4",
         outcome="Understanding check (2.8 f)", lessons="L4"),
    dict(code="S4", kind="asn", paper="core", stem="The length of the vector a + b is equal to the length of a plus the length of b.", ans="Sometimes", wrong="M3",
         outcome="Understanding check (2.8 e, i)", lessons="L3, L6"),
    dict(code="S5", kind="asn", paper="ess", stem="For any two vectors a and b, a + b is the same vector as b + a.", ans="Always", wrong="M2",
         outcome="Understanding check (2.8 e)", lessons="L3"),
    # ---- Who is right
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", None), ("Otieno", "M5"), ("Both of them", "M5"), ("Neither of them", "calc")], "2.8 g, h", "L5"),
    dict(code="W2", kind="w2", paper="both", outcome="2.8 h", lessons="L5"),
]

SECTIONS_CORE = [("Vectors and Notation", ["V1", "V2"]),
                 ("Adding and Scaling Vectors", ["V4", "V5", "V6", "V7", "V8"]),
                 ("Position, Length, Midpoint and Translation", ["V9", "V10", "V11", "V12", "V13", "V14"]),
                 ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                 ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Vectors and Notation", ["V1", "V2", "E1"]),
                ("Adding and Scaling Vectors", ["V4", "V5", "V6", "V7", "V8"]),
                ("Position Vectors", ["V9"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S5"]),
                ("Who Is Right?", ["W1", "W2"])]


def CHECKS():
    add = lambda a, b: (a[0] + b[0], a[1] + b[1]); sub = lambda a, b: (a[0] - b[0], a[1] - b[1]); mul = lambda k, a: (k * a[0], k * a[1])
    assert add((2, 5), (3, 1)) == (5, 6) and (2 + 3, 5 + 1) == (5, 6) and (2 + 5, 3 + 1) == (7, 4) and (2 * 3, 5 * 1) == (6, 5)       # V4, V5
    assert add((3, 2), (1, 4)) == (4, 6) and (3 + 2, 1 + 4) == (5, 5) and (3 - 1, 4 - 2) == (2, 2)                                       # V6
    assert mul(3, (2, -1)) == (6, -3) and mul(-3, (2, -1)) == (-6, 3) and (2 + 3, -1 + 3) == (5, 2)                                     # V7
    assert sub((5, 4), (2, 1)) == (3, 3) and add((5, 4), (2, 1)) == (7, 5) and sub((2, 1), (5, 4)) == (-3, -3)                           # V8
    assert math.hypot(5, 12) == 13 and 5 + 12 == 17 and 5 ** 2 + 12 ** 2 == 169 and 12 - 5 == 7                                          # V10
    assert math.hypot(9, 12) == 15 and 9 + 12 == 21 and 15 ** 2 == 225 and 12 - 9 == 3                                                   # V11
    assert ((2 + 8) / 2, (3 + 9) / 2) == (5, 6) and (2 + 8, 3 + 9) == (10, 12) and ((8 - 2) / 2, (9 - 3) / 2) == (3, 3)                  # V12
    P = (1, 2); t = (3, -1)
    assert add(P, t) == (4, 1) and sub(P, t) == (-2, 3) and (1 + 3, 2 + 1) == (4, 3)                                                    # V13
    assert sub((6, 3), (2, 5)) == (4, -2) and sub((2, 5), (6, 3)) == (-4, 2) and add((6, 3), (2, 5)) == (8, 8) and (6 - 2, 5 - 3) == (4, 2)  # V14
    # W1: A(2,1), B(7,4)
    A, B = (2, 1), (7, 4); assert sub(B, A) == (5, 3) and sub(A, B) == (-5, -3) and add(A, (5, 3)) == B and add(A, (-5, -3)) != B and add(A, (-5, -3)) == (-3, -2)
    # S4 Sometimes: parallel same direction adds, perpendicular does not
    assert math.hypot(3, 0) + math.hypot(0, 4) != math.hypot(3, 4) and math.hypot(3, 0) + math.hypot(6, 0) == math.hypot(9, 0)
    # S1 Sometimes: (3 over 4) and (4 over 3) have equal length but are not equal vectors
    assert math.hypot(3, 4) == math.hypot(4, 3) and (3, 4) != (4, 3)
    # S5 Always (components commute)
    assert all(add(a, b) == add(b, a) for a in ((1, 2), (-3, 5)) for b in ((4, -1), (0, 0)))


NUM = {"V10": [17, 169, 7, 13], "V11": [21, 225, 15, 3]}

CFG = dict(
    ITEMS=ITEMS, CODES=CODES, LESSONS=LESSONS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, CHECKS=CHECKS,
    TITLE_SUB="Vectors", UNIT_ID="ARES-U-CQBCJ5SQ", MODULE="math_2_8", PFX="Mathematics_Vectors_", OUTDIR="Mathematics_Vectors_v3",
    KICD_NO="2.8", LAST_OUTCOME="l",
    BOOKLET_NOTES=["A column vector is written (x over y). The top number x is the move across (right is positive) and the bottom number y is the move up (up is positive). For example (3 over 4) means 3 across and 4 up. A point is written (x, y). The vector from A to B is written AB."],
    W1=dict(intro="Two learners found the vector AB from A(2, 1) to B(7, 4). OA and OB are the position vectors of A and B, and O is the origin.",
            left_h="Wanjiru’s working", left="AB = OB − OA\n= (7 − 2 over 4 − 1)\n= (5 over 3)",
            right_h="Otieno’s working", right="AB = OA − OB\n= (2 − 7 over 1 − 4)\n= (−5 over −3)"),
    ESS_NOTE="The Essential paper has no questions on magnitude, midpoint or translation (Core only).",
    NOT_TESTED=["Not tested on paper: drawing vectors on a grid (the grid and arrow work of Lessons 2, 3, 4 and 7 is described in words), square roots other than the exact 3-4-5 type lengths, and the Final Explanation of Lesson 8. Check these during the lessons.",
                "Column vectors are printed as a stacked column, the top number above the bottom number (teacher reply r3 #8); the booklet explains the notation at the top. V6 and V11 have a small sketch of the journey."],
    HOW=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
         "“Which working…?” (V5) shows whether a right answer came from the right method.",
         "True / False (E1, Essential only) checks four statements about vectors and column vectors.",
         "Always / Sometimes / Never (S1 to S4 on Core, S1, S2, S3 and S5 on Essential) tests understanding, not procedure.",
         "Who is right? (W1, W2) is the only written answer.",
         "The real-life questions are V2 (two matatu journeys), V6 (Kamau’s walk) and V11 (a boat on Lake Victoria)."],
    MAP_NOTE="Lesson 8 (consolidation and Final Explanation) has no question of its own (see the Build Log).",
    NOTES=[
        ("Vectors and Notation", "Whether learners know that a vector has size and direction, and that equal vectors need the same size AND direction.",
         "Choosing a mass, a time or a temperature as a vector, or two equal-length journeys as equal vectors (M1); reading (x over y) the wrong way round (M9).",
         "Lessons 1 and 2. Draw two arrows of the same length in different directions and ask: “Is this the same journey?”"),
        ("Adding and Scaling Vectors", "Whether learners add and subtract column vectors component by component, and multiply by a number.",
         "Adding the numbers inside one vector (M2); changing only one component, or adding the number (M4); subtracting in the wrong order (M5).",
         "Lessons 3 and 4. Draw the two journeys tip to tail on a grid and count the squares."),
        ("Position, Length, Midpoint and Translation (Core)", "Whether learners write a position vector, find a length with Pythagoras, find a midpoint and apply a translation.",
         "Adding the components for the length (M3); adding the coordinates and not halving (M6); a sign error or one coordinate in a translation (M8).",
         "Lessons 5 to 7. Plot the points on a grid and check the answer on the grid."),
        ("Always / Sometimes / Never", "Understanding behind the procedures. S1 and S4 are “Sometimes”, S2 is “Never”, S3 and S5 are “Always”.",
         "S1: a (3 over 4) and a (4 over 3) vector have the same length but are not equal (M1). S4: lengths add only when the vectors point the same way (M3).",
         "Ask: “Can you find two vectors that break the rule?”"),
        ("Who Is Right?", "Whether learners find AB as end point minus start point and can check by starting at A.",
         "Learners who choose Otieno or “Both” find the vector BA instead of AB (M5).",
         "Lesson 5: start at A and add the vector; you should arrive at B.")],
    LEVEL_INTRO="Give each learner a level for the whole paper (all lines plus W2). Do this on both tests to show growth. The sections have only a few lines, so they count in the whole-paper level only.",
    LEVEL_SECS=[("Adding and Scaling Vectors, Core and Essential (5 lines)", 5)],
    W2_RUBRIC=["1 point: says Otieno subtracted the wrong way round (OA − OB instead of OB − OA), so he found the vector from B to A.",
               "1 point: gives the reason: AB is the journey from A to B, so you take the end point (B) minus the start point (A).",
               "1 point: shows a check: start at A (2, 1) and add (5 over 3): (2 + 5, 1 + 3) = (7, 4) = B; Otieno’s vector (−5 over −3) takes A to (−3, −2), not B."],
    FILES_EXTRA=[["Essential scope", "No Essential plan for Vectors exists in the repository (generators/data/essmath_*_data.js has no Vectors unit; the Essential list is Real Numbers, Indices, Quadratic Equations, Similarity, Reflection, Trigonometry, Polygons, Part of a Circle, Surface Area, Volume, Commercial Arithmetic, Statistics I, Probability I). Assumption in Section 5."]],
    COVERAGE_INTRO="The KICD design for 2.8 has twelve outcomes (a to l). This test forbids calculators and tables (decision by Mark, 7 December 2026). Square roots are used only with exact 3-4-5 type lengths (5-12-13, 9-12-15).",
    COVERAGE=[
        ["a) explain vector and scalar quantities", "L1", "Yes", "V1, E1, S1"],
        ["b) use vector notation in different ways", "L2", "Partly: AB and BA, (x over y) reading; bold and underline notation not tested", "S2, E1"],
        ["c) represent vectors geometrically", "L2, L3", "Not tested on paper (arrow drawing is a hands-on skill; V6 and V11 show a sketch of the journey, the learner does not draw)", "—"],
        ["d) identify equivalent vectors", "L2", "Yes", "V2, S1, S2"],
        ["e) add vectors", "L3, L4", "Yes (column form and tip to tail in words)", "V4, V5, V6, V8, S4, S5"],
        ["f) multiply vectors by scalars", "L4", "Yes", "V7, V8, S3"],
        ["g) determine column vectors", "L5", "Yes", "V4, V6, V7, V9, E1, W1"],
        ["h) determine position vectors", "L5", "Yes", "V9, W1, W2"],
        ["i) work out the magnitude of a vector", "L6", "Yes (Core)", "V10, V11, S4"],
        ["j) determine the midpoint of a vector", "L6", "Yes (Core)", "V12"],
        ["k) determine the translation vector", "L7", "Yes (Core)", "V13, V14"],
        ["l) appreciate the use of vectors in real life", "L1–L8", "Not scored (an attitude)", "—"]],
    SECTION_SUMMARY="Vectors and Notation, Adding and Scaling Vectors (diagnostic multiple choice plus “Which working…?” V5), Position, Length, Midpoint and Translation (Core; Essential has only V9), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    CODE_SOURCES="M1 and M7 come from Lessons 1 and 2 (vector versus scalar, AB and BA); M2, M4 and M5 from Lessons 3 to 5; M3 from Lesson 6; M6 from Lesson 6; M8 from Lesson 7; M9 is the standard column-vector reading error and is NOT named in the unit.",
    TYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (V5), a True/False set (E1, Essential only), Always / Sometimes / Never (key set has Sometimes AND Always or Never on both papers), Who Is Right? (W1 and W2).",
    REALLIFE="Real-life items: V2 (matatu journeys), V6 (Kamau’s walk), V11 (a boat on Lake Victoria). The others are clean worked problems; coordinates and column vectors are used without a context because a context would not add to the idea.",
    DIAGRAMS="Two small black-and-white sketches (teacher reply r3 #8, Priority 2 #8; Mark 2026-12-14): V6 (Kamau’s two walks as arrows, no grid, the resultant not drawn) and V11 (the boat’s path, the straight-line distance marked ?). Each sketch shows only what the stem gives; the stems are unchanged. Column vectors are printed as stacked columns (an equation object in the docx; the old text form stays as hidden text for the checks). Black and white only.",
    PROBLEMS=[
        "1. Notation. KICD outcome b names several notations (bold, underline, letter pair with an arrow, column). The paper does not show an arrow over AB, bold or an underline. The test uses the letter pair (AB, BA), the stacked column (x over y) (printed as a column since teacher reply r3 #8), and names the vectors a, b, p, q. Recorded.",
        "2. Column vector in the lessons. Lesson 4 writes the column as (2, 1)ᵀ, Lesson 6 as (x; y), Lesson 7 in words as x over y. The test prints a stacked column. The unit is not consistent.",
        "3. Lesson 5 says the Nairobi grid is “not to scale”; no real distance is used in the test.",
        "4. Lesson 6 computes a magnitude of about 7.8 km for the 8 km routes (they are not exact 3-4-5 vectors); the test uses 5-12-13 and 9-12-15 so that no square root is needed.",
        "5. Spelling. The unit uses a mix of British and American spellings; the test uses British spelling."],
    ASSUMPTIONS=[
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: there is no Essential plan for Vectors in the repository, so the Essential scope is an assumption: vector and scalar, equal vectors, adding and subtracting column vectors, multiplying by a number, and the position vector (Lessons 1 to 5 of the unit). The Essential paper has NO magnitude, midpoint or translation items (Lessons 6 and 7). Essential-only items: E1 (True/False set) and S5 (a + b = b + a). The leads must confirm that Essential learners meet vectors at all, and that AB = OB − OA (W1) is taught to them.",
        "ASSUMPTION: S4 (length of a + b) is Core only because it uses the idea of the length of a vector; S5 replaces it on the Essential paper to keep a Sometimes key (S1) and two Always keys.",
        "ASSUMPTION: the column vector is read as top number across, bottom number up, as in the unit (Lesson 5 grid). The booklet says so at the top.",
        "Formulas and meanings GIVEN: the notation (x over y) and AB; position vectors OA and OB in W1. NOT given: the rules for adding, subtracting and multiplying by a number, the Pythagoras length, the midpoint rule, because KICD outcomes e to k are about applying them."],
    INVENTED=[
        ["V1", "four quantities", "A walk of 3 km north has a direction. A mass, a time and a temperature have none."],
        ["V2", "8 km north-west, 8 km south-east", "Same length, different directions, so not equal. The phenomenon of the unit."],
        ["V4", "a = (2 over 5), b = (3 over 1)", "(5 over 6). (7 over 4) = (2 + 5, 3 + 1), (5 over 5) copies the bottom of a, (6 over 5) multiplies."],
        ["V5", "same sum", "(2 + 3 over 5 + 1) is right; the others add inside one vector, multiply, or add one row only."],
        ["V6", "3 km east 2 km north, then 1 km east 4 km north", "(3 + 1 over 2 + 4) = (4 over 6). (6 over 4) swaps the rows (M9), (5 over 5) adds inside each leg (M2), (2 over 2) subtracts (slip)."],
        ["V7", "a = (2 over −1), 3a", "(6 over −3). (6 over −1) changes one row only, (5 over 2) adds 3, (−6 over 3) is −3a (slip)."],
        ["V8", "p = (5 over 4), q = (2 over 1)", "(3 over 3). (7 over 5) adds (M2), (−3 over −3) is q − p (M5), (3 over 5) subtracts one row and adds the other (M2)."],
        ["V9", "P(4, 7)", "(4 over 7). (7 over 4) swaps (M9), (−4 over −7) has the wrong signs (M5), (11 over 0) adds."],
        ["V10", "(5 over 12)", "√(25 + 144) = 13. 17 = 5 + 12, 169 = 25 + 144 (no root), 7 = 12 − 5."],
        ["V11", "9 km east, 12 km north", "√(81 + 144) = 15. 21 = 9 + 12, 225, 3 = 12 − 9."],
        ["V12", "A(2, 3), B(8, 9)", "(5, 6). (10, 12) not halved, (3, 3) half the difference, (5, 9) one coordinate only (M6)."],
        ["V13", "P(1, 2), (3 over −1)", "(1 + 3, 2 − 1) = (4, 1). (−2, 3) subtracts, (3, −1) the vector itself, (4, 3) wrong sign on one coordinate (M8)."],
        ["V14", "(2, 5) to (6, 3)", "(6 − 2 over 3 − 5) = (4 over −2). (−4 over 2) is the reverse (M5), (8 over 8) adds (M2), (4 over 2) sign error (M8)."],
        ["E1", "four statements", "T, F, T, F."],
        ["S1 to S5", "same length; BA and AB; negative scalar; length of a + b; a + b = b + a", "S1: (3 over 4) and (4 over 3) have length 5 but are different. S2: BA = −AB. S3: reverses. S4: only for vectors in the same direction. S5: components add the same either way."],
        ["W1, W2", "A(2, 1), B(7, 4)", "OB − OA = (5 over 3). Otieno’s (−5 over −3) is the vector BA. Check: A + (5 over 3) = (7, 4) = B."]],
    JUDGE=[
        "Essential scope (Section 5): do Essential learners meet vectors? If not, should this unit have an Essential paper at all?",
        "Column vectors are now printed as stacked columns (teacher reply r3 #8). Is the booklet note on the notation still needed?",
        "S4 (length of a + b) is a hard understanding item, Core only. Keep or replace?",
        "V10 and V11 use exact lengths (5-12-13, 9-12-15). Is a square root of 225 expected without a calculator?",
        "Lesson 8 (consolidation) is not tested. Is that acceptable?"],
    LESSON_MAP="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached by any question: Lesson 8 (model build, consolidation and Final Explanation).",
    GUIDE_ISSUES=[
        "1. The same guide issues as the pilot math_1_2 build log (85% rule against the size proposal; Essential-only items allowed?; Essential lesson numbers) apply here.",
        "2. The guide says Essential papers use only questions Essential learners are taught, but no Essential Vectors plan exists. The guide should say what to do when an Essential plan is missing.",
        "3. The guide has no rule for column-vector notation. This build prints a stacked column (teacher reply r3 #8) and a note in the booklet."])

if __name__ == "__main__":
    lib.main(CFG)
