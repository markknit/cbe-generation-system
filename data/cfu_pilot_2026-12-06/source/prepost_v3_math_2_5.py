#!/usr/bin/env python3
"""Mathematics_Area_of_Polygons_v3 (module math_2_5, unit ARES-U-R4K22G5J): items and texts. Engine: prepost_v3_maths_engine.py.
Run: source venv/bin/activate; python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_5.py   (from repo root)"""
import sys, math; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_maths_engine as E
from prepost_v3_maths_engine import mcq

LESSONS = [
    (1, "ARES-L-53Y84MM0", "Anchoring the Phenomenon — The Kericho Land Plot: How Much Land Is There, and Can We Share It Fairly?"),
    (2, "ARES-L-9VNWM0FS", "Quadrilaterals — Parallelograms, Rhombuses, Trapeziums and Kites"),
    (3, "ARES-L-1RRXY996", "Trigonometric Area of Triangles — When the Height Is Hidden"),
    (4, "ARES-L-CX2ZZZ0N", "Heptagons — Decomposing the Kericho Land Plot into Triangles"),
    (5, "ARES-L-PFPDW6BX", "Octagons — Decomposing the Mombasa Courtyard"),
    (6, "ARES-L-SXYMTK50", "Irregular Polygons — Triangulation of the Nakuru School Shamba"),
    (7, "ARES-L-TZXVJ5S5", "Composite Polygons and Real-Life Application: Solving the Kericho Land-Division Problem"),
    (8, "ARES-L-ZBSZGZSM", "Model Building, DQB Resolution & Final Assessment — Solving the Kericho Land Division Problem"),
]
CODES = [
    ("M1", "Uses a sloping side as the height: multiplies by a slant side instead of the perpendicular height.", "Triangles, quadrilaterals"),
    ("M2", "Gets the ½ wrong: leaves it out (triangle, rhombus, trapezium) or uses it twice.", "All"),
    ("M3", "Gets the area formula with an angle wrong: leaves out sin C, or leaves out the ½.", "Trig area"),
    ("M4", "Gets Heron’s formula wrong: uses the perimeter or the mean of the sides for s, stops at s, or leaves out the square root.", "Heron"),
    ("M5", "Counts the triangles or uses the angles of a polygon wrongly: as many triangles as sides, one triangle for the whole polygon, or the interior angle for the angle at the centre.", "Regular and irregular polygons"),
    ("M6", "Gets a scale or unit conversion wrong: multiplies the area by the scale instead of the scale squared, or forgets to square the unit of a tile.", "Scale, real life"),
    ("M7", "Mixes up the quadrilateral formulas: multiplies the parallel sides of a trapezium, or treats a rhombus as a square.", "Quadrilaterals"),
    ("M8", "Adds a part that should be taken away in a composite shape (or ignores it).", "Composite shapes (Core)"),
    ("M9", "Confuses area with perimeter: adds the lengths of the sides, or gives an answer in length units.", "All"),
    ("calc", "An arithmetic slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: triangles
    mcq("A1", "both", "A triangle has base 12 m, a sloping side of 10 m, and a perpendicular height of 8 m. Which working gives its area?",
        [("½ × 12 × 10 = 60 m²", "M1"), ("½ × 12 × 8 = 48 m²", None), ("12 × 8 = 96 m²", "M2"), ("12 + 10 + 8 = 30 m²", "M9")], "area of a triangle (base and height)", "L1"),
    mcq("A2", "both", "A triangular solar panel has two sides of 8 m and 6 m, with an angle of 30° between them. Use sin 30° = 1/2. What is its area?",
        [("24 m²", "M3"), ("48 m²", "M3"), ("6 m²", "M2"), ("12 m²", None)], "b) area of a triangle given two sides and the included angle", "L3"),
    mcq("A3", "both", "A triangle has sides 5 cm, 5 cm and 6 cm. What is its area, using Heron’s formula?",
        [("12 cm²", None), ("144 cm²", "M4"), ("16 cm²", "M9"), ("8 cm²", "M4")], "c) area of a triangle using Heron’s formula", "L6"),
    mcq("D2", "both", "A triangular plot has a base of 20 m and a perpendicular height of 15 m. One bag of fertiliser covers 10 m². How many bags are needed for the plot?",
        [("30", "M2"), ("7.5", "M2"), ("15", None), ("150", "calc")], "g) area in real life (a farming plot)", "L1"),
    # ---- Section 2: quadrilaterals
    mcq("B1", "core", "A trapezium has parallel sides of 9 m and 5 m, a perpendicular distance of 4 m between them, and a sloping side of 5 m. What is its area?",
        [("56 m²", "M2"), ("35 m²", "M1"), ("22.5 m²", "M7"), ("28 m²", None)], "d) area of quadrilaterals", "L2"),
    mcq("B2", "both", "A parallelogram has base 10 cm, a sloping side of 6 cm and a perpendicular height of 5 cm. What is its area?",
        [("60 cm²", "M1"), ("25 cm²", "M2"), ("50 cm²", None), ("32 cm²", "M9")], "d) area of quadrilaterals", "L2"),
    mcq("E1", "ess", "A parallelogram has adjacent sides of 10 cm and 6 cm, and the angle between them is 30°. Use sin 30° = 1/2. What is its area?",
        [("60 cm²", "M3"), ("15 cm²", "M2"), ("32 cm²", "M9"), ("30 cm²", None)], "d) area of a parallelogram from two sides and the angle", "L2–L3"),
    mcq("E3", "ess", "A rhombus has sides of 13 cm and a perpendicular height of 12 cm. What is its area?",
        [("78 cm²", "M2"), ("156 cm²", None), ("169 cm²", "M7"), ("52 cm²", "M9")], "d) area of a rhombus", "L2"),
    # ---- Section 3: regular and irregular polygons, composite shapes, real life
    mcq("C1", "core", "A heptagon (7 sides) is divided into triangles by drawing diagonals from one vertex. How many triangles are formed?",
        [("5", None), ("7", "M5"), ("6", "M5"), ("4", "M5")], "e), f) polygons by decomposition into triangles", "L4"),
    mcq("C2", "core", "A regular octagon has sides of 5 m and an apothem of 6 m (the distance from the centre to the middle of a side). It is divided into 8 equal triangles from the centre. What is its area?",
        [("15 m²", "M5"), ("240 m²", "M2"), ("120 m²", None), ("40 m²", "M9")], "e) area of a regular octagon", "L5"),
    mcq("C3", "core", "A regular octagon is divided into 8 equal triangles that meet at its centre. What is the angle at the centre in each triangle?",
        [("135°", "M5"), ("45°", None), ("22.5°", "M5"), ("90°", "calc")], "e) area of a regular octagon", "L5"),
    mcq("E2", "ess", "A regular hexagon has sides of 4 cm and an apothem of 3.5 cm. It is divided into 6 equal triangles from the centre. What is its area?",
        [("42 cm²", None), ("7 cm²", "M5"), ("84 cm²", "M2"), ("24 cm²", "M9")], "area of a regular hexagon", "L5"),
    mcq("C4", "core", "A plot is a rectangle 20 m by 14 m with a rectangular corner 8 m by 5 m removed. What is the area of the plot?",
        [("320 m²", "M8"), ("280 m²", "M8"), ("68 m²", "M9"), ("240 m²", None), ], "f) area of composite and irregular polygons", "L7"),
    mcq("C5", "core", "A plan of a shamba is drawn to the scale 1 cm to 4 m. On the plan its area is 25 cm². What is its real area?",
        [("400 m²", None), ("100 m²", "M6"), ("6.25 m²", "M6"), ("1 600 m²", "calc")], "f), g) scale and area of an irregular polygon", "L6"),
    mcq("D1", "both", "A rectangular floor 12 m by 8 m is covered with square tiles of side 0.5 m. How many tiles are needed?",
        [("192", "M6"), ("384", None), ("96", "M6"), ("1 536", "M6")], "g) area in real life (tiling)", "L5"),
    # ---- Section 4: true / false
    dict(code="F1", kind="tf", paper="both", stem="Decide whether each statement is True or False.",
         lines=[("The perpendicular height of a triangle is the same as its sloping side.", "F", "M1"),
                ("The area of a triangle is half the area of the parallelogram with the same base and height.", "T", "M2"),
                ("The area of a rectangle 5 m by 3 m is 16 m.", "F", "M9"),
                ("Two different ways of splitting the same polygon into triangles give the same total area.", "T", "M5")],
         outcome="area of triangles and polygons", lessons="L1, L2, L4"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper="both", stem="The perpendicular height of a triangle is one of its sides.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (triangles)", lessons="L1"),
    dict(code="S2", kind="asn", paper="both", stem="The area of a polygon is found by adding the lengths of its sides.", ans="Never", wrong="M9",
         outcome="Understanding check (area)", lessons="L1–L2"),
    dict(code="S3", kind="asn", paper="both", stem="Two different ways of splitting the same polygon into triangles give the same total area.", ans="Always", wrong="M5",
         outcome="Understanding check (decomposition)", lessons="L4"),
    # ---- Section 6: who is right
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", None), ("Otieno", "M2"), ("Both of them", "M2"), ("Neither of them", "calc")], "d) area of quadrilaterals (rhombus)", "L2"),
    dict(code="W2", kind="w2", paper="both", outcome="d) area of quadrilaterals (rhombus)", lessons="L2"),
]
SECTIONS_CORE = [("Triangles", ["A1", "A2", "A3", "D2"]), ("Quadrilaterals", ["B1", "B2"]),
                 ("Polygons, Composite Shapes and Real Life", ["C1", "C2", "C3", "C4", "C5", "D1"]), ("True or False?", ["F1"]),
                 ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Triangles", ["A1", "A2", "A3", "D2"]), ("Quadrilaterals", ["B2", "E1", "E3"]),
                ("Polygons and Real Life", ["E2", "D1"]), ("True or False?", ["F1"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]

def extra():
    errs = []
    assert 0.5 * 12 * 10 == 60 and 0.5 * 12 * 8 == 48 and 12 * 8 == 96 and 12 + 10 + 8 == 30                              # A1
    assert 0.5 * 8 * 6 * 0.5 == 12 and 0.5 * 8 * 6 == 24 and 8 * 6 == 48 and 12 / 2 == 6 and abs(0.5 * 8 * 6 * math.sin(math.radians(30)) - 12) < 1e-9   # A2 (6 = a half used twice, then 1/2 again)
    s = (5 + 5 + 6) / 2; area = math.sqrt(s * (s - 5) * (s - 5) * (s - 6))   # A3: 5-5-6 triangle (teacher reply r3 #7, was 13-14-15)
    assert s == 8 and area == 12 and s * (s - 5) * (s - 5) * (s - 6) == 144 and 5 + 5 + 6 == 16 and 0.5 * 6 * 4 == 12       # A3
    assert 0.5 * 20 * 15 == 150 and 150 / 10 == 15 and 20 * 15 / 10 == 30 and 150 / 10 / 2 == 7.5                          # D2
    assert 0.5 * (9 + 5) * 4 == 28 and (9 + 5) * 4 == 56 and 0.5 * (9 + 5) * 5 == 35 and 0.5 * 9 * 5 == 22.5               # B1
    assert 10 * 5 == 50 and 10 * 6 == 60 and 0.5 * 10 * 5 == 25 and 2 * (10 + 6) == 32                                      # B2
    assert 10 * 6 * math.sin(math.radians(30)) - 30 < 1e-9 and 10 * 6 == 60 and 0.5 * 30 == 15 and 2 * (10 + 6) == 32       # E1
    assert 13 * 12 == 156 and 0.5 * 13 * 12 == 78 and 13 * 13 == 169 and 4 * 13 == 52                                      # E3
    assert 7 - 2 == 5 and 8 - 2 == 6 and all(n - 2 == len(range(n - 2)) for n in (5, 6, 7, 8))                              # C1 (n - 2 triangles)
    assert 8 * 0.5 * 5 * 6 == 120 and 0.5 * 5 * 6 == 15 and 8 * 5 * 6 == 240 and 8 * 5 == 40                              # C2
    assert 360 / 8 == 45 and 180 - 360 / 8 == 135 and 180 / 8 == 22.5                                                      # C3 (interior angle of an octagon is 135)
    assert 6 * 0.5 * 4 * 3.5 == 42 and 0.5 * 4 * 3.5 == 7 and 6 * 4 * 3.5 == 84 and 6 * 4 == 24                            # E2
    assert 20 * 14 - 8 * 5 == 240 and 20 * 14 + 8 * 5 == 320 and 20 * 14 == 280 and 2 * (20 + 14) == 68                    # C4
    assert 25 * 4 ** 2 == 400 and 25 * 4 == 100 and 25 / 4 == 6.25                                     # C5 (6.25 = 25 / 4, area divided by the scale)
    assert 25 * 4 ** 2 == 400 and 25 * 64 == 1600
    assert 12 * 8 / 0.25 == 384 and 12 * 8 / 0.5 == 192 and 12 * 8 == 96 and 12 * 8 / 0.0625 == 1536                       # D1
    assert 0.5 * 10 * 24 == 120 and 10 * 24 == 240                                                                          # W1
    # rhombus 10 and 24 diagonals fits in a 10 x 24 rectangle: area is half of it
    assert 0.5 * (10 * 24) == 120 < 240
    # five triangles from one vertex of a heptagon give the angle sum 5 x 180 = 900
    assert 5 * 180 == 900 == (7 - 2) * 180
    return errs

spec = dict(
    MODULE="math_2_5", UNIT_ID="ARES-U-R4K22G5J", TITLE_SUB="Area of Polygons", SS_NUM="2.5", SS_FOLDER="SS2.5_Area_of_Polygons", OUT_NAME="Mathematics_Area_of_Polygons_v3",
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS,
    NUM={"A1": [60, 48, 96, 30], "A2": [24, 48, 6, 12], "A3": [12, 144, 16, 8], "D2": [30, 7.5, 15, 150], "B1": [56, 35, 22.5, 28], "B2": [60, 25, 50, 32],
         "E1": [60, 15, 32, 30], "E3": [78, 156, 169, 52], "C1": [5, 7, 6, 4], "C2": [15, 240, 120, 40], "C3": [135, 45, 22.5, 90], "E2": [42, 7, 84, 24],
         "C4": [320, 280, 68, 240], "C5": [400, 100, 6.25, 1600], "D1": [192, 384, 96, 1536]},
    EXTRA_VERIFY=extra,
    W1=dict(intro="Two learners find the area of a rhombus with diagonals of 10 cm and 24 cm.", heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["A = ½ × 10 × 24", "A = 120 cm²"], ["A = 10 × 24", "A = 240 cm²"])),
    ESS_NOTE="The Essential paper has no trapezium, no octagon or heptagon, no composite shapes and no scale drawing; it adds E1 (a parallelogram from two sides and the angle), E2 (a regular hexagon) and E3 (a rhombus from side and height).",
    NOT_TESTED=["Not tested on paper: measuring with rulers and geometrical sets, drawing scale diagrams, reading sines from tables or a calculator (Lesson 3), the shoelace extension (Lesson 6, not KICD), and the model-building tasks (Lesson 8). Where a sine is needed, the stem gives it (sin 30° = 1/2).",
                "Every shape is described in words with its measurements, and a small sketch, not to scale, is printed with it (teacher reply r3 #8)."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example the sloping side used as the height, the ½ left out, or perimeter given for area).",
                 "“Which working…?” (A1) shows whether a learner uses the perpendicular height, not the sloping side.",
                 "True / False (F1, both papers) checks four statements about height, area units and decomposition.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions (D1 tiling a floor, D2 a farming plot, and C5 a plan drawn to scale on Core) are set in Kenyan situations."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 2.5 (a to g). Lesson numbers are the lessons of the 8-lesson unit math_2_5. Lesson 8 (final task) has no question of its own (see the Build Log). Essential lesson numbers are not shown: the Essential Area of Polygons unit (essmath_2_4, 11 lessons) is numbered differently; the Maths leads will add them.",
    NOTES=[("Section 1: Triangles", "Whether learners find the area of a triangle from base and perpendicular height, from two sides and the angle between them, and from three sides (Heron).",
            "A sloping side used as the height (M1), the ½ left out or used twice (M2), sin C left out (M3), the square root left out or s used as the area (M4), perimeter instead of area (M9).", "Lessons 1, 3 and 6: draw the perpendicular height with a set-square; check against ½bh."),
           ("Section 2: Quadrilaterals", "Whether learners use base × perpendicular height for a parallelogram and rhombus, ½(a + b)h for a trapezium (Core), and ab sin C for a parallelogram (Essential).",
            "The sloping side used (M1), the ½ for a trapezium left out (M2), the parallel sides multiplied (M7), perimeter given (M9).", "Lesson 2: cut and rearrange a parallelogram into a rectangle."),
           ("Section 3: Polygons, Composite Shapes and Real Life", "Whether learners split a polygon into triangles (n − 2 from one vertex, n from the centre), use the angle at the centre of a regular polygon, subtract a removed part, and use a scale and tile sizes.",
            "As many triangles as sides (M5), 135° for the angle at the centre (M5), the removed corner added (M8), the scale not squared (M6, D1), perimeter (M9).", "Lessons 4 to 7: draw the diagonals; compare the total of the triangles with the whole."),
           ("True or False? and Always / Sometimes / Never", "Understanding behind the procedures. S1 is “Sometimes” (the height is a side only in a right-angled triangle), S2 is “Never”, S3 is “Always”.",
            "S1: learners who say “Never” or “Always” have one type of triangle in mind (M1). S2: area read as perimeter (M9).", "Ask for a triangle where the height is a side and one where it is not."),
           ("Who Is Right?", "Whether learners spot a rhombus area with the ½ left out and check it.",
            "Learners who choose Otieno or “Both” forget the ½ in ½ × d₁ × d₂ (M2).", "Lesson 2: the rhombus is half of the rectangle drawn round it, 10 cm by 24 cm.")],
    LEVEL_TEXT="Give each learner a level for Section 1 (Triangles) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Section 1 Triangles, Core and Essential", 4), ("Section 3 Polygons and real life, Core", 6)],
    W2_RUBRIC=["1 point: says Otieno left out the ½ (he multiplied the diagonals, 10 × 24).",
               "1 point: gives the reason: the area of a rhombus is ½ × d₁ × d₂, because the rhombus is half of the rectangle formed by its diagonals (or four equal right-angled triangles).",
               "1 point: shows a check, e.g. the rhombus fits inside the 10 cm by 24 cm rectangle, whose area is 240 cm², so its area must be less than 240 cm² (half of it is 120 cm²)."],
    W2_NOTE="A learner who chose Otieno or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["Essential unit", "generators/data/essmath_2_4_data.js (Essential Mathematics Area of Polygons, 11 lessons, ARES-U-1WHZAW8J, a Codex evaluation copy). Read only, used to set the Essential scope (triangle from two sides and the angle, Heron, parallelogram, rhombus, regular pentagon and hexagon). Its lessons are not mapped one by one (Section 5)."]],
    BL_COVER_INTRO="KICD 2.5 outcomes a) to g) are quoted from the unit data. Outcome a) (derive the formula) cannot be tested on paper as a derivation; the formula is applied. Outcomes that rely on tables or calculators (Lesson 3 sine values) are avoided by giving sin 30° = 1/2 in the stem (the idea tested is the formula).",
    BL_COVER_ROWS=[
        ["a) derive the area of a triangle from two sides and the included angle", "L3", "Applied only (A2, E1, S-statements); a derivation cannot be tested on paper", "A2, E1"],
        ["b) area of a triangle from two sides and an included angle", "L3", "Yes (sin 30° given)", "A2"],
        ["c) area of a triangle using Heron’s formula", "L6", "Yes (5, 5, 6)", "A3"],
        ["d) area of quadrilaterals in different situations", "L2", "Yes: parallelogram (both), trapezium (Core), rhombus (W1, E3 Essential); kite not tested", "B1, B2, E1, E3, W1, W2"],
        ["e) area of regular heptagon and octagon", "L4, L5", "Partly (Core): splitting into triangles (heptagon) and the octagon from the apothem. The exact octagon formula 2(1 + √2)s² is not tested (it needs √2 values)", "C1, C2, C3, E2 (hexagon, Essential)"],
        ["f) area of irregular polygons", "L6, L7", "Yes (Core): composite shape by subtraction, scale; shoelace not tested (not KICD)", "C4, C5"],
        ["g) explore the area of polygons in real life", "L1–L8", "Yes: tiling, fertiliser, plan scale (not an attitude here)", "D1, D2, C5"]],
    BL_SECTIONS="Triangles (diagnostic multiple choice, including “Which working…?” A1), Quadrilaterals, Polygons, Composite Shapes and Real Life, True or False, Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_CODES_NOTE="M1 and M2 come from the Lesson 1 and 2 teacher moves (the altitude versus the slant side); M3 from Lesson 3 (sin C = h/a versus h/b); M4 from Lesson 6 (Heron); M5 from Lessons 4 and 5 (“as many triangles as sides”, the 135° central angle flag); M6 from Lesson 6 (cm² to m², “multiplying by 4 instead of 16”); M7 from Lesson 2; M8 from Lesson 7; M9 is the standard area/perimeter confusion and is NOT named in the unit.",
    BL_TF_NOTE="a True/False set (F1), ",
    BL_REAL_LIFE="Real-life items: D1 (tiles on a floor), D2 (fertiliser for a plot), C5 (Core: a plan to scale), as in the unit’s tiling and land contexts.",
    BL_PROBLEMS=[
        "1. Calculators and tables. Lesson 3 (sine values from tables or calculators) and the apothem and sine values in Lessons 4 to 6 need a calculator or tables. This test has none (Mark, 7 December 2026): the sine value is given in the stem (A2, E1) and the apothem of a regular polygon is given (C2, E2). Recorded.",
        "2. The octagon formula 2(1 + √2)s² (Lesson 5) needs √2; it is not tested. The unit gives the apothem 3.62 m (rounded) for a side of 3 m; the test uses invented round numbers (side 5 m, apothem 6 m, which is not a true regular octagon: the true apothem for side 5 m is about 6.04 m).",
        "3. Lesson 4 and 5 numbers (apothems of regular heptagon, nonagon and decagon) need tan 25.7°, 20° and 18° from tables; not tested.",
        "4. KICD outcome e) names a regular heptagon and octagon only, but Lesson 5 Part F also treats a nonagon and a decagon. Not tested.",
        "5. Lesson 6 ends with the shoelace formula (not KICD). Not tested.",
        "6. The kite is taught in Lesson 2 (with the formula ½d₁d₂, the same as the rhombus). Not tested separately; the rhombus covers the formula."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: the Essential scope is set from the Essential Area of Polygons unit (essmath_2_4), which teaches the triangle from two sides and the included angle, Heron’s formula, the parallelogram, the rhombus and the regular pentagon and hexagon, but not trapeziums, kites, heptagons, octagons, composite shapes or scale drawings. The Essential paper keeps the shared items on triangles (A1 to A3, D2), the parallelogram (B2), tiling (D1), F1, the always/sometimes/never set and the rhombus W1, and adds E1 (a parallelogram with sin 30°), E2 (a regular hexagon from the apothem) and E3 (a rhombus from side and height). It drops B1, C1 to C5. The leads must confirm Essential learners meet A1, A2, A3 and D2 (the shared triangle items) in the same form, and that tiling (D1) and the unit conversion of tile size are in their course.",
        "ASSUMPTION: invented numbers are chosen for easy arithmetic without a calculator; apothems of 6 m (octagon) and 3.5 cm (hexagon) are rounded and labelled as invented in Section 6.",
        "ASSUMPTION: sin 30° = 1/2 is given in the stem of A2 and E1 so the test does not depend on Trigonometry 1.",
        "Heron’s formula is NOT given in A3 (the formula is the idea tested; guide v0.4: laws not given when they are the idea tested)."],
    BL_INVENTED=[
        ["A1", "base 12, slant 10, height 8", "½ × 12 × 8 = 48 m². 60 (slant, M1), 96 (no ½, M2), 30 (adds lengths, M9)."],
        ["A2", "8 m, 6 m, 30°", "½ × 8 × 6 × ½ = 12 m². 24 (no sin, M3), 48 (no ½ and no sin, M3), 6 (a second ½ on the answer, M2)."],
        ["A3", "5, 5, 6 (teacher reply r3 #7: was 13, 14, 15, whose √7056 is too heavy by hand)", "s = 8, area √(8 × 3 × 3 × 2) = √144 = 12 cm² (check: ½ × 6 × 4 = 12, the height to the 6 cm side is 4 cm). 144 (no root, M4), 8 (s, M4), 16 (perimeter, M9)."],
        ["D2", "base 20, height 15, 10 m² a bag", "Area 150 m², 15 bags. 30 (no ½, M2), 7.5 (½ twice, M2), 150 (area, calc)."],
        ["B1", "trapezium 9 m, 5 m, height 4, slant 5", "½ × 14 × 4 = 28 m². 56 (M2), 35 (slant, M1), 22.5 (½ × 9 × 5, M7)."],
        ["B2", "parallelogram 10, slant 6, height 5", "10 × 5 = 50 cm². 60 (slant, M1), 25 (½, M2), 32 (perimeter, M9)."],
        ["E1", "parallelogram 10, 6, 30°", "10 × 6 × ½ = 30 cm². 60 (no sin, M3), 15 (½ twice, M2), 32 (perimeter, M9)."],
        ["E3", "rhombus side 13, height 12", "13 × 12 = 156 cm². 78 (½, M2), 169 (square, M7), 52 (perimeter, M9)."],
        ["C1", "heptagon", "7 − 2 = 5 triangles. 7, 6, 4 (M5)."],
        ["C2", "octagon side 5, apothem 6 (invented, rounded)", "8 × ½ × 5 × 6 = 120 m². 15 (one triangle, M5), 240 (no ½, M2), 40 (perimeter, M9)."],
        ["C3", "octagon centre angle", "360° ÷ 8 = 45°. 135° (interior angle, M5), 22.5° (M5), 90° (calc)."],
        ["E2", "hexagon side 4, apothem 3.5 (invented, rounded)", "6 × ½ × 4 × 3.5 = 42 cm². 7 (one triangle, M5), 84 (no ½, M2), 24 (perimeter, M9)."],
        ["C4", "20 × 14 minus 8 × 5", "280 − 40 = 240 m². 320 (added, M8), 280 (ignored, M8), 68 (perimeter, M9)."],
        ["C5", "scale 1 cm : 4 m, 25 cm²", "25 × 16 = 400 m². 100 (×4, M6), 6.25 (÷4, M6), 1 600 (calc)."],
        ["D1", "12 m by 8 m, tiles 0.5 m", "96 ÷ 0.25 = 384. 192 (÷0.5, M6), 96 (area, M6), 1 536 (÷0.0625, M6)."],
        ["F1", "four statements", "i F (height is not the slant side), ii T, iii F (area in m², 16 m is a perimeter), iv T. Keys F, T, F, T."],
        ["S1 to S3", "height; sum of sides; two decompositions", "S1 Sometimes (a right-angled triangle); S2 Never; S3 Always."],
        ["W1, W2", "rhombus 10 cm and 24 cm", "½ × 10 × 24 = 120 cm² (Wanjiru). Otieno 240 (M2). Check: 240 is the rectangle."]],
    BL_JUDGE=[
        "Essential scope (Section 5): which shapes are in the Essential course? Is the hexagon from the apothem (E2) in scope, and are Heron (A3) and the trig area (A2, E1) taught in the same form?",
        "Size: the papers have 20 (Core) and 17 (Essential) circled lines because of the 85% rule; guide v0.4 proposes 9 to 12 and 6 to 9. Which should win? Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
        "C2 and E2 give the apothem (rounded, invented). Is that acceptable, given that learners compute the apothem from tables in Lessons 4 and 5?",
        "Heron’s formula is not given in A3; sin 30° is given in A2 and E1. Right balance?",
        "Kites are not tested separately; the rhombus stands for the ½d₁d₂ formula. Accept?",
        "W2: is the 3-point rubric easy to mark?",
        "Time check: take each paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached: Lesson 8 (model building and final task). Lesson 6 is reached by A3 and C5 only (the shoelace extension is not tested).",
    BL_GUIDE_ISSUES=[
        "1. The 85% rule and the size proposal cannot both hold with a 3-point written item (needs at least 17 circled lines).",
        "2. The guide does not say how to treat apothem values that learners compute from tables; this build gives them (rounded, invented).",
        "3. The Essential unit covers fewer shapes than the Core unit; the guide does not say whether the Essential paper may add Essential-only shapes (this build adds the hexagon and the rhombus from side and height)."],
)
if __name__ == "__main__":
    E.run_spec(spec)
