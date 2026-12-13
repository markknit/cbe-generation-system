#!/usr/bin/env python3
"""Essential_Mathematics_Area_of_Polygons_v3 (module essmath_2_4, unit ARES-U-1WHZAW8J): ONE paper (Essential Mathematics, 30 minutes,
no calculator, no tables, same test pre and post). Batch 3 (P0 brief 20261213T075353Z-P1). EM geometry rules (scaling note,
data/cfu_pilot_2026-12-06/EM_GS_PILOT_2026-12-11.md): no diagrams (every figure in words), any value needed is printed in the
question (sin 30° = 0.5; the apothem of the pentagon; the area of one equilateral triangle of the hexagon), Heron side sets give
whole-number square roots, "which working" items set up a result without evaluating it by calculator.
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_4.py"""
import sys, datetime
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-1WHZAW8J"
P = "ess"
LESSONS = [
    (1, "ARES-L-3J9W9V7Z", "Why must the two sides enclose the angle?"),
    (2, "ARES-L-8ZEDTD15", "Can actual measurements check the sine-area method?"),
    (3, "ARES-L-YV19GK05", "How does Heron use three sides?"),
    (4, "ARES-L-HWRHY6VR", "Can every three lengths form a triangle?"),
    (5, "ARES-L-6FXACP1B", "Which height belongs to a parallelogram base?"),
    (6, "ARES-L-KCBV1QQY", "When do two rhombus area methods agree?"),
    (7, "ARES-L-DEVW9JET", "How does regularity determine a pentagon area?"),
    (8, "ARES-L-3G0W68R5", "Why does a regular hexagon split into equilateral triangles?"),
    (9, "ARES-L-4RKM2HJB", "What can a measured design area actually predict?"),
    (10, "ARES-L-J39MR45K", "Which area claims survive a formula audit?"),
    (11, "ARES-L-XEX3WX6E", "Independent polygon area and application"),
]
CODES = [
    ("M1", "Uses an angle that is not between the two given sides: puts any angle of the triangle into Area = ½ab sin C.", "Area of a triangle"),
    ("M2", "Gets the ½ wrong: leaves out the ½ for a triangle (½ab sin C, ½ × base × height, each triangle of a regular polygon) or puts a ½ into the parallelogram area ab sin θ.", "Area of a triangle; parallelogram"),
    ("M3", "Takes s in Heron’s formula as the whole perimeter, not half the perimeter.", "Heron’s formula"),
    ("M4", "Stops Heron’s formula before the square root (gives s(s − a)(s − b)(s − c) as the area).", "Heron’s formula"),
    ("M5", "Thinks any three lengths make a triangle: does not check that the two shorter sides add up to more than the longest.", "Heron’s formula (valid side sets)"),
    ("M6", "Uses a sloping side as the height: multiplies two sides as if the angle were 90°, or thinks fixed side lengths fix the area of a parallelogram.", "Rhombus and parallelogram"),
    ("M7", "Gets the rhombus area wrong: multiplies the diagonals without the ½, or multiplies side by side as for a square.", "Rhombus"),
    ("M8", "Misuses the regular-polygon method: treats any shape with equal sides as regular, or uses the wrong number of equal triangles (one triangle, or five for a hexagon).", "Pentagon and hexagon"),
    ("M9", "Treats an area result as exact for a real job or for scaling: takes area ÷ tile area as the exact tile count, or thinks doubling every length doubles the area.", "Real-life applications"),
    ("calc", "A slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: area of a triangle (L1 to L4)
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("To use Area = ½ab sin C, the angle C must be between the sides a and b.", "T", "M1"),
                ("In Heron’s formula, s is the perimeter of the triangle.", "F", "M3"),
                ("Lengths of 2 cm, 3 cm and 5 cm make a triangle with an area.", "F", "M5"),
                ("A pentagon with five equal sides is always a regular pentagon.", "F", "M8")],
         outcome="a) two sides and the included angle; b) Heron’s formula; d) regular pentagon", lessons="L1, L3, L4, L7"),
    mcq("A1", P, "In triangle PQR, PQ = 8 cm, PR = 10 cm and angle QPR = 30°. Use sin 30° = 0.5. What is the area of the triangle?",
        [("40 cm²", "M2"), ("20 cm²", None), ("80 cm²", "M6"), ("10 cm²", "calc")], "a) area from two sides and the included angle", "L1"),
    mcq("A2", P, "In triangle ABC, AB = 6 cm, BC = 9 cm and angle BAC = 30°. Amina writes: Area = ½ × 6 × 9 × sin 30°. What is wrong?",
        [("Nothing: any angle of the triangle can be used here", "M1"), ("The ½ is not needed when a sine is used", "M2"),
         ("The 30° angle is not between those two sides", None), ("She should use 6 × 9 and leave out the sine", "M6")],
        "a) the angle must be included", "L1"),
    mcq("H1", P, "A triangle has sides 5 cm, 5 cm and 6 cm. Which working gives its area using Heron’s formula?",
        [("s = 8; √(8 × 3 × 3 × 2) = 12 cm²", None), ("s = 16; √(16 × 11 × 11 × 10)", "M3"),
         ("s = 8; 8 × 3 × 3 × 2 = 144 cm²", "M4"), ("½ × 6 × 5 = 15 cm², with a side as the height", "M6")],
        "b) Heron’s formula", "L3"),
    mcq("V1", P, "Which set of three lengths can form a triangle?",
        [("3 cm, 4 cm and 8 cm", "M5"), ("4 cm, 5 cm and 9 cm", "M5"), ("2 cm, 3 cm and 6 cm", "M5"), ("5 cm, 6 cm and 9 cm", None)],
        "b) Heron’s formula needs a valid side set", "L4"),
    # ---- Section 2: parallelogram and rhombus (L5, L6)
    mcq("P1", P, "A parallelogram has sides 10 cm and 6 cm, with an angle of 30° between them. Use sin 30° = 0.5. What is its area?",
        [("60 cm²", "M6"), ("15 cm²", "M2"), ("30 cm²", None), ("32 cm²", "calc")], "c) area of a parallelogram", "L5"),
    mcq("R1", P, "A rhombus has diagonals 12 cm and 16 cm, and each side is 10 cm. What is its area?",
        [("192 cm²", "M7"), ("100 cm²", "M7"), ("56 cm²", "calc"), ("96 cm²", None)], "c) area of a rhombus", "L6"),
    # ---- Section 3: regular pentagon and hexagon (L7, L8)
    mcq("G1", P, "A five-sided garden bed has all sides 4 m, but its angles are not all equal. A planner uses the regular-pentagon area method. What is wrong?",
        [("The method also needs all five angles equal", None), ("Nothing: five equal sides make a pentagon regular", "M8"),
         ("The method works only for six-sided shapes", "M8"), ("He should add the five sides and square the total", "calc")],
        "d) regular pentagon (regularity)", "L7"),
    mcq("G2", P, "A regular pentagon has sides of 10 cm. The perpendicular from its centre to a side is 6.9 cm. What is its area?",
        [("345 cm²", "M2"), ("34.5 cm²", "M8"), ("172.5 cm²", None), ("50 cm²", "calc")], "d) area of a regular pentagon", "L7"),
    mcq("X1", P, "A regular hexagon has sides of 4 cm. It splits into equilateral triangles, each of area 6.9 cm² (rounded). What is the area of the hexagon?",
        [("6.9 cm²", "M8"), ("34.5 cm²", "M8"), ("82.8 cm²", "calc"), ("41.4 cm²", None)], "d) area of a regular hexagon", "L8"),
    # ---- Section 4: using areas (L9)
    mcq("U1", P, "A storeroom floor of 6 m² in Nyeri is to be covered with tiles of 0.15 m² each. Which statement is best?",
        [("Exactly 40 tiles: area ÷ tile area is the count", "M9"), ("At least 40, plus spares for cut edges", None),
         ("4 tiles, as 6 ÷ 0.15 = 4", "calc"), ("0.9 tiles, as 6 × 0.15 = 0.9", "calc")],
        "e) apply areas of polygons in real life", "L9"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="Two parallelograms, each with sides 10 cm and 6 cm, have the same area.", ans="Sometimes", wrong="M6",
         outcome="Understanding check (c)", lessons="L5"),
    dict(code="S2", kind="asn", paper=P, stem="If a polygon is enlarged so that every side is doubled, its area is doubled.", ans="Never", wrong="M9",
         outcome="Understanding check (scaling)", lessons="L10"),
    dict(code="S3", kind="asn", paper=P, stem="The area of a rhombus is half the product of its diagonals.", ans="Always", wrong="M7",
         outcome="Understanding check (c)", lessons="L6"),
    # ---- Section 6: who is right
    mcq("W1", P, "Who is right?",
        [("Achieng", "M6"), ("Kiprotich", None), ("Both of them", "M6"), ("Neither of them", "calc")], "c) parallelogram height (the unit phenomenon)", "L5"),
    dict(code="W2", kind="w2", paper=P, outcome="c) parallelogram height (the unit phenomenon)", lessons="L5"),
]
SECTIONS_ESS = [("Area of a Triangle", ["T1", "A1", "A2", "H1", "V1"]), ("Parallelogram and Rhombus", ["P1", "R1"]),
                ("Regular Pentagon and Hexagon", ["G1", "G2", "X1"]), ("Using Areas", ["U1"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"A1": [40, 20, 80, 10], "P1": [60, 15, 30, 32], "R1": [192, 100, 56, 96], "G2": [345, 34.5, 172.5, 50], "X1": [6.9, 34.5, 82.8, 41.4]}


def extra():
    errs = []
    h = F(1, 2)
    if h * 8 * 10 * h != 20 or 8 * 10 * h != 40 or h * 8 * 10 * h * h != 10: errs.append("A1")
    def heron2(a, b, c):  # returns area squared
        s = F(a + b + c, 2); return s * (s - a) * (s - b) * (s - c)
    if heron2(5, 5, 6) != 144 or F(5 + 5 + 6, 2) != 8: errs.append("H1")
    for t in [(3, 4, 8), (4, 5, 9), (2, 3, 6)]:
        if sorted(t)[0] + sorted(t)[1] > sorted(t)[2]: errs.append(f"V1 distractor {t} is a triangle")
    if not (5 + 6 > 9): errs.append("V1 key")
    if heron2(2, 3, 5) != 0: errs.append("T1 iii degenerate")
    if 10 * 6 * h != 30 or 10 * 6 * h * h != 15 or 2 * (10 + 6) != 32: errs.append("P1")
    if h * 12 * 16 != 96 or 12 * 16 != 192 or 6 * 6 + 8 * 8 != 10 * 10 or 2 * (12 + 16) != 56: errs.append("R1")
    if 5 * h * 10 * F("6.9") != F("172.5") or 5 * 10 * F("6.9") != 345 or h * 10 * F("6.9") != F("34.5"): errs.append("G2")
    if 6 * F("6.9") != F("41.4") or 5 * F("6.9") != F("34.5") or 12 * F("6.9") != F("82.8"): errs.append("X1")
    if F(6) / F("0.15") != 40 or F(6) * F("0.15") != F("0.9"): errs.append("U1")
    # W1: base 10, sloping side 6, height 5 -> 50; 5 < 6 so such a parallelogram exists
    if 10 * 5 != 50 or 10 * 6 != 60 or not 5 < 6: errs.append("W1")
    return errs


spec = dict(
    MODULE="essmath_2_4", UNIT_ID=UID, TITLE_SUB="Area of Polygons", SS_NUM="2.4", SS_FOLDER="SS2.4_Area_of_Polygons",
    OUT_NAME="Essential_Mathematics_Area_of_Polygons_v3", PFX="Essential_Mathematics_Area_of_Polygons_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Area of Polygons · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A plot shaped like a parallelogram has a base of 10 m and a sloping side of 6 m. The perpendicular height from the base to the opposite side is 5 m. Two learners found its area.",
            heads=("Achieng’s working", "Kiprotich’s working"),
            rows=(["Area = base × side", "= 10 × 6", "= 60 m²"],
                  ["Area = base × perpendicular height", "= 10 × 5", "= 50 m²"])),
    NOT_TESTED=["Not tested on this paper: drawing and measuring real triangles and templates with ruler and protractor (Lessons 2, 4 and 9), and the digital or measured comparisons. Check these in the learners’ records.",
                "The paper has no diagrams (EM geometry rule 4): every figure is described in words. Any value a learner needs (sin 30° = 0.5, the pentagon’s perpendicular, the area of one triangle of the hexagon) is printed in the question, so no calculator or table is needed. Learners may sketch on the back of the answer sheet."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 40 cm² in A1 means the ½ was left out).",
                 "“Which working…?” (H1) shows whether a learner halves the perimeter and takes the square root in Heron’s formula.",
                 "True / False (T1) checks four facts: the included angle, s in Heron’s formula, a side set that cannot make a triangle, and regularity.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer. It uses the unit phenomenon (a sloping side taken as the height).",
                 "The real-life question (U1) uses floor tiles in a Nyeri storeroom: it asks what the area result can and cannot promise."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.4 Area of Polygons, as printed in the unit data (UNIT.learningOutcomes): a) area of a triangle from two sides and an included acute angle, b) area of a triangle from three sides (Heron’s formula), c) area of a rhombus and parallelogram, d) area of a regular pentagon and hexagon, e) appreciate the application of areas of polygons (attitude, not scored; U1 tests the application). Lesson numbers are the lessons of the 11-lesson unit essmath_2_4. Lesson 11 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Area of a Triangle", "Whether learners use the angle between the two given sides, halve the perimeter and take the square root in Heron’s formula, and check that three lengths can make a triangle.",
            "A non-included angle (M1); the ½ left out (M2); s as the whole perimeter (M3); no square root (M4); 2, 3, 5 or 3, 4, 8 accepted as a triangle (M5); a side used as the height (M6).",
            "Lessons 1, 3 and 4: sketch the triangle and mark the angle between the two sides used. Ask: “Is the angle between these two sides?” and “Do the two shorter sides add up to more than the longest?”"),
           ("Section 2: Parallelogram and Rhombus", "Whether learners use the perpendicular height (or ab sin θ) for a parallelogram, and half the product of the diagonals for a rhombus.",
            "Sides multiplied as if the angle were 90° (M6); a ½ put into the parallelogram area (M2); the diagonals multiplied without the ½, or side × side (M7).",
            "Lessons 5 and 6: cut a paper parallelogram and slide the triangle across to make a rectangle. Ask: “Which length is the height of the rectangle?” Draw both diagonals of a rhombus and count the four right-angled triangles."),
           ("Section 3: Regular Pentagon and Hexagon", "Whether learners check regularity before using the regular method, and use the right number of equal triangles.",
            "Five equal sides taken as regular (M8); one triangle only, or five triangles for a hexagon (M8); the ½ left out of each triangle (M2).",
            "Lessons 7 and 8: join the centre to each corner. Ask: “How many triangles? Are they all the same? What is the angle at the centre?”"),
           ("Section 4: Using Areas", "Whether learners know an area division gives a minimum count, not an exact order, for a real floor.",
            "Exactly 40 tiles (M9); arithmetic slips (4 or 0.9 tiles).",
            "Lesson 9: ask: “What happens at the walls and corners? Can every tile be used whole?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Sometimes”, S2 is “Never” and S3 is “Always”.",
            "S1: learners who say “Always” think fixed sides fix the area (M6). S2: learners who say “Always” or “Sometimes” think area grows like length (M9). S3: learners who say “Sometimes” or “Never” leave out the ½ (M7).",
            "Ask: “Can you find a case that breaks the rule?” (a rectangle and a slanted parallelogram with the same sides for S1; a 1 cm square and a 2 cm square for S2)."),
           ("Who Is Right?", "Whether learners use the perpendicular height, not the sloping side.",
            "Learners who choose Achieng or “Both” take the sloping side as the height (M6), the error of the unit phenomenon.",
            "Lesson 5: push a stack of exercise books into a slant. The sides stay the same length, but the height falls, and so does the area.")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Triangle, Parallelogram and Rhombus, Pentagon and Hexagon; 13 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Triangle, Parallelogram and Rhombus, Pentagon and Hexagon (13 lines)", 13)],
    W2_RUBRIC=["1 point: says Achieng used the sloping side (6 m) as if it were the height.",
               "1 point: gives the reason: the area of a parallelogram is base × perpendicular height, so 10 × 5 = 50 m²; 10 × 6 would be right only if the angle were 90° (a rectangle).",
               "1 point: shows a check, e.g. cutting off a triangle and moving it to make a 10 m by 5 m rectangle, or a sketch with the height drawn at right angles to the base, or noting the height (5 m) must be less than the sloping side (6 m)."],
    W2_NOTE="A learner who chose Achieng or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (area of triangle; area of rhombus and parallelogram; area of a pentagon and hexagon) and UNIT.learningOutcomes. The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.4 lists the area of a triangle (two sides and an included angle; Heron’s formula), of a rhombus and parallelogram, and of a regular pentagon and hexagon. The paper has no calculator, so every sine value and length a learner needs is printed. Coverage below.",
    BL_COVER_ROWS=[
        ["a) compute area of a triangle given two sides and an included acute angle", "L1, L2", "Yes (sin 30° printed)", "T1 i, A1, A2"],
        ["b) determine the area of a triangle given three sides using Heron’s formula", "L3, L4", "Yes", "T1 ii, iii, H1, V1"],
        ["c) determine the area of a rhombus and parallelogram", "L5, L6", "Yes", "P1, R1, S1, S3, W1, W2"],
        ["d) determine the area of regular pentagon and hexagon", "L7, L8", "Yes (the perpendicular and the triangle area printed)", "T1 iv, G1, G2, X1"],
        ["e) appreciate the application of areas of polygons (attitude)", "L9, L10", "Not scored; the application is tested", "U1, S2"]],
    BL_SECTIONS="Area of a Triangle (the True/False set T1, A1, A2, H1 with “Which working…?”, V1), Parallelogram and Rhombus (P1, R1), Regular Pentagon and Hexagon (G1 to X1), Using Areas (U1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (H1), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No diagrams (EM geometry rule 4, scaling note). Every figure is described in words (triangle PQR with two sides and the angle between them; a parallelogram with sides and angle; a rhombus with diagonals and side). Black and white only; no colour-dependent item. Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. The only sine used is sin 30° = 0.5, printed in A1 and P1. Heron side sets give whole-number roots (5, 5, 6: √144 = 12). The pentagon’s perpendicular (6.9 cm, from 5 ÷ tan 36° ≈ 6.88) and the hexagon’s triangle area (6.9 cm², from √3/4 × 16 ≈ 6.93) are printed, so learners only multiply. No √3 or tangent is needed.",
    BL_NOTATION="Notation: Area = ½ab sin C with the angle named (angle QPR), s for half the perimeter, √( ) for the square root, cm² and m² for areas, the true minus sign. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (13 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and knowledge statements: M1 (Lesson 1: must the two sides enclose the angle?), M2 (Lessons 1, 5 and 7: the ½ of a triangle against ab sin θ), M3 and M4 (Lesson 3: is s the perimeter or half of it; the square root and squared units), M5 (Lesson 4: is 2, 3, 5 a triangle?), M6 (Lesson 5 and the unit phenomenon: a sloping side taken as the height; do fixed sides force a fixed area?), M7 (Lesson 6: half the product of the diagonals), M8 (Lessons 7 and 8 and the unit phenomenon: do five equal sides justify the regular formula; any six-sided outline), M9 (Lessons 9 and 10: does area division guarantee a tile count; length-versus-area scaling).",
    BL_REAL_LIFE="Real-life items: U1 (floor tiles in a Nyeri storeroom; Lesson 9), G1 (a garden bed), W1 (a plot). All numbers invented.",
    BL_PROBLEMS=[
        "1. KICD outcome a) says “included acute angle”. The paper uses only 30°, because it is the one sine value learners can use without a calculator or table (printed as 0.5). Other angles are left to the lessons, where calculators are used.",
        "2. The lessons rely on companion cards PA1 to PA11 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “Predict whether any30degree angle”). Readable, but should be cleaned before teachers use it. Not changed here.",
        "4. The lessons use calculators (Lesson 11 lists one). The paper does not; that is the P0 no-calculator decision for EM, and every value is printed.",
        "5. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): only the shapes KICD names (triangle, rhombus, parallelogram, regular pentagon and hexagon). No trapezium, no irregular polygon areas.",
        "ASSUMPTION: A2 uses AB = 6 cm, BC = 9 cm and angle A = 30°; such a triangle exists (BC is longer than AB, so there is one triangle), but the 30° angle is between AB and AC, so ½ × 6 × 9 × sin 30° is wrong.",
        "ASSUMPTION: H1 uses 5, 5, 6 (s = 8, area 12 cm²): the same as half of 6 × 4, so a learner can check it with base and height.",
        "ASSUMPTION: U1’s key is “at least 40, plus spares” (Lesson 9: area division alone does not guarantee a tile count, because of cut edges, fit and waste)."],
    BL_INVENTED=[
        ["T1", "four statements", "i T (M1). ii F (s is half the perimeter, M3). iii F (2 + 3 = 5: a straight line, no area, M5). iv F (equal sides do not make equal angles, M8). Keys T F F F."],
        ["A1", "8 cm, 10 cm, 30°", "20 cm² (key). 40 (no ½, M2); 80 (8 × 10, the sides as base and height, M6); 10 (halved twice, slip)."],
        ["A2", "AB 6, BC 9, angle A 30°", "The angle is not between those sides (key). Any angle (M1); no ½ with a sine (M2); 6 × 9 without the sine (M6)."],
        ["H1", "5, 5, 6", "s = 8, √144 = 12 cm² (key). s = 16 (M3); 144 with no root (M4); ½ × 6 × 5 with a side as height (M6)."],
        ["V1", "four side sets", "5, 6, 9 (key: 5 + 6 > 9). 3, 4, 8; 4, 5, 9 (equal: a straight line); 2, 3, 6 (all M5)."],
        ["P1", "10 cm, 6 cm, 30°", "30 cm² (key: 10 × 6 × 0.5). 60 (as a rectangle, M6); 15 (a ½ added, M2); 32 (the perimeter, slip)."],
        ["R1", "diagonals 12, 16; side 10", "96 cm² (key). 192 (no ½, M7); 100 (side × side, M7); 56 (sum of diagonals doubled, slip)."],
        ["G1", "five sides of 4 m, angles not equal", "Needs equal angles too (key). Five equal sides make it regular (M8); only for six sides (M8); add and square (slip)."],
        ["G2", "side 10 cm, perpendicular 6.9 cm", "172.5 cm² (key: 5 × ½ × 10 × 6.9). 345 (no ½, M2); 34.5 (one triangle, M8); 50 (the perimeter, slip)."],
        ["X1", "side 4 cm, triangle 6.9 cm²", "41.4 cm² (key: 6 × 6.9). 6.9 (one triangle, M8); 34.5 (five triangles, M8); 82.8 (12 triangles, slip)."],
        ["U1", "6 m², tiles of 0.15 m²", "At least 40 plus spares (key). Exactly 40 (M9); 4 and 0.9 (arithmetic slips)."],
        ["S1 to S3", "sides 10, 6; doubling; rhombus", "S1 Sometimes (the angle can change; equal only if the angles match). S2 Never (the area is multiplied by 4). S3 Always."],
        ["W1, W2", "base 10 m, sloping side 6 m, height 5 m", "Kiprotich is right: 10 × 5 = 50 m². Achieng uses the sloping side (M6)."]],
    BL_JUDGE=[
        "Is sin 30° = 0.5 the right single angle for a no-calculator paper, or should sin 60° ≈ 0.87 also appear?",
        "G2 and X1 print the perpendicular and the triangle area. Does that still test “determine the area of a regular pentagon and hexagon” well enough?",
        "U1 key “at least 40, plus spares”: is this fair for Essential learners, or should the item ask only for 40?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 and 3 to 10 (Lesson 2’s sine-area method through A1; Lesson 10’s scaling through S2). NOT reached: Lesson 2’s measurement records (not testable on paper) and Lesson 11 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to handle trigonometric values on a no-calculator paper; this set prints the one value used (sin 30° = 0.5) and any length or area that would need a table."],
)

if __name__ == "__main__":
    S1.run_single(spec)
