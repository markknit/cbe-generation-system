#!/usr/bin/env python3
"""Build Mathematics_Area_of_a_Part_of_a_Circle_v3 (module math_2_6, unit ARES-U-CW66Y5EG) in the Maths format of guide v0.4:
ONE test for the sub-strand, a Core paper (about 35 min) and an Essential paper (30 min) sharing questions under the same codes.
Shared engine: prepost_v3_maths_lib.py (copy of the structure of prepost_v3_math_1_2.py, which is not modified).
Run: venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_6.py   (from repo root)"""
T_NOTE = "Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test if most learners cannot finish."   # teacher reply r3 #1
import sys, math
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_maths_lib as lib
from prepost_v3_maths_lib import mcq

LESSONS = [
    (1, "ARES-L-JPYFT0CS", "Anchoring Phenomenon & Area of an Annulus"),
    (2, "ARES-L-6PD604QF", "Area of a Sector: The Pivot's Sweep"),
    (3, "ARES-L-816BK291", "Consolidation: Mixed Sector and Annulus Problems in Kericho and Laikipia"),
    (4, "ARES-L-FX7VXRKP", "Area of an Annular Sector: Combining the Ring and the Wedge"),
    (5, "ARES-L-QT87EV5B", "Area of a Segment of a Circle: Cutting a Sector Along Its Chord"),
    (6, "ARES-L-5XK6HDWC", "Applying the Segment Formula: Borehole Hatch, Sufuria Lid and the Major Segment"),
    (7, "ARES-L-VNN33DJG", "Common Region of Two Intersecting Circles: Tracing the Lens and Finding the Angles"),
    (8, "ARES-L-8NAP2KB8", "Common Region of Two Intersecting Circles: Computing the Lens Area"),
    (9, "ARES-L-P7E1SBTA", "Mixed Application and Problem Solving 1: Annular Sector with a Segment, and a Circle with a Segment Removed"),
    (10, "ARES-L-4HMNTJM2", "Mixed Application and Problem Solving 2: Overlapping Ponds, a Fencing Plan and Peer Assessment"),
    (11, "ARES-L-91NA2H4Q", "Class Written Test on the Area of a Part of a Circle"),
    (12, "ARES-L-SATEZPPY", "Model Revision and Consolidation: Answering the Farmer's Question"),
]

CODES = [
    ("M1", "Mixes up radius and diameter: uses the diameter where the radius is needed (a circle of diameter 14 cm is treated as radius 14 cm), or doubles the radius.", "Circles and sectors"),
    ("M2", "Uses the wrong fraction of the circle for a sector: turns the fraction upside down (360/90), divides the angle by 180, or ignores the angle and gives the whole circle; or reads an area as an angle.", "Sectors"),
    ("M3", "Rings: subtracts the radii before squaring, π(R − r)² instead of π(R² − r²), or gives only the outer circle.", "Annulus, annular sector (Core)"),
    ("M4", "Mixes up area and circumference: uses 2πr or πd for an area.", "Circles and sectors"),
    ("M5", "Confuses a segment with a sector or a triangle: gives the sector area, adds the triangle to the sector, or gives the triangle alone; or confuses a sector with a segment.", "Segments"),
    ("M6", "Mixes up the minor and major parts: finds the major segment by adding the minor segment to the circle, gives the minor segment itself, or gives the angle of the other part (360° minus the angle).", "Segments"),
    ("M7", "Annular sector: applies the angle fraction to only one of the two circles, (θ/360)πR² − πr².", "Annular sector (Core)"),
    ("M8", "Common region of two circles: takes one segment only, or adds the two sectors or the two circles, or subtracts.", "Common region (Core)"),
    ("M9", "Thinks area grows in step with the radius or with the angle alone: doubling the radius doubles the area, or equal angles give equal sector areas whatever the radius.", "Understanding"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

PI = "Use π = 22/7."
ITEMS = [
    # ---- Section 1: Circles and sectors
    mcq("D1", "both", "A round chapati pan lid has a diameter of 14 cm. What is its area?   (" + PI + ")",
        [("616 cm²", "M1"), ("154 cm²", None), ("44 cm²", "M4"), ("77 cm²", "calc")], "2.6 b", "L1"),
    mcq("D2", "both", "A sector of a circle has radius 28 cm and central angle 90°. What is its area?   (" + PI + ")",
        [("1 232 cm²", "M2"), ("9 856 cm²", "M2"), ("616 cm²", None), ("308 cm²", "calc")], "2.6 b", "L2"),
    mcq("D3", "both", "Which working gives the correct area of the sector in D2?",
        [("(90/360) × (22/7) × 28²", None), ("(360/90) × (22/7) × 28²", "M2"), ("(90/360) × (22/7) × (2 × 28)²", "M1"),
         ("(90/360) × 2 × (22/7) × 28", "M4")], "2.6 b", "L2"),
    mcq("D4", "both", "A centre-pivot sprinkler on a Laikipia farm has an arm 21 m long. The arm sweeps through 120°. What area is watered?   (" + PI + ")",
        [("924 m²", "M2"), ("132 m²", "M4"), ("1 848 m²", "M1"), ("462 m²", None)], "2.6 b, f", "L2–L3"),
    mcq("D5", "core", "A sector of area 77 cm² is cut from a circle of area 616 cm². What is the central angle of the sector?",
        [("77°", "M2"), ("45°", None), ("8°", "M2"), ("315°", "M6")], "2.6 b", "L2"),
    # ---- Section 2: Rings and annular sectors (Core only)
    mcq("N1", "core", "A circular flower bed in Kericho has radius 21 m. A circular pond of radius 14 m is in the middle. What is the area of the bed around the pond?   (" + PI + ")",
        [("154 m²", "M3"), ("1 386 m²", "M3"), ("770 m²", None), ("1 540 m²", "calc")], "2.6 a", "L1, L3"),
    mcq("N2", "core", "Which working gives the correct answer to N1?",
        [("(22/7) × (21 − 14)²", "M3"), ("(22/7) × 21²", "M3"), ("2 × (22/7) × (21 − 14)", "M4"), ("(22/7) × (21² − 14²)", None)], "2.6 a", "L1"),
    mcq("N3", "core", "An annular sector is cut from the ring between circles of radius 14 m and 7 m. Its central angle is 180°. What is its area?   (" + PI + ")",
        [("231 m²", None), ("154 m²", "M7"), ("924 m²", "M2"), ("77 m²", "M3")], "2.6 c", "L4"),
    # ---- Section 3: Segments and the common region
    mcq("G1", "both", "A chord cuts a minor segment from a circle of radius 14 cm. The chord makes an angle of 90° at the centre. What is the area of the minor segment?   (" + PI + ")",
        [("154 cm²", "M5"), ("56 cm²", None), ("98 cm²", "M5"), ("28 cm²", "calc")], "2.6 d", "L5"),
    mcq("G2", "both", "Which working gives the correct answer to G1?",
        [("(90/360) × (22/7) × 14² + ½ × 14²", "M5"), ("(90/360) × (22/7) × (2 × 14)² − ½ × 14²", "M1"),
         ("(90/360) × (22/7) × 14² − ½ × 14²", None), ("(22/7) × 14² − ½ × 14²", "M2")], "2.6 d", "L5"),
    mcq("G3", "both", "A circular lid has radius 7 cm. A straight crack cuts off a minor segment of area 14 cm². What is the area of the larger piece?   (" + PI + ")",
        [("168 cm²", "M6"), ("14 cm²", "M6"), ("126 cm²", "calc"), ("140 cm²", None)], "2.6 d", "L6"),
    mcq("L1", "core", "Two circular fish ponds overlap. The common chord splits the common region into two segments, one from each pond, of areas 48 m² and 40 m². What is the area of the common region?",
        [("88 m²", None), ("48 m²", "M8"), ("8 m²", "calc"), ("96 m²", "M8")], "2.6 e", "L7–L8"),
    mcq("L2", "core", "Which statement about the common region of two overlapping circles is correct?",
        [("It is one sector of the larger circle.", "M8"), ("It is made of two segments, one from each circle.", None),
         ("Its area is the sum of the areas of the two circles.", "M8"), ("Its area is the larger circle minus the smaller circle.", "M8")], "2.6 e", "L7"),
    dict(code="E1", kind="tf", paper="ess", stem="Decide whether each statement is True or False.",
         lines=[("A sector is the region between a chord and an arc.", "F", "M5"),
                ("A sector with a central angle of 180° is half of its circle.", "T", "M2"),
                ("A circle of radius 7 cm and a circle of diameter 7 cm have the same area.", "F", "M1"),
                ("The area of a sector is a fraction of the area of its circle.", "T", "M2")],
         outcome="2.6 b, d", lessons="L2, L5"),
    mcq("E2", "ess", "A circle has area 308 cm². A chord cuts off a minor segment of area 40 cm². What is the area of the major segment?",
        [("268 cm²", None), ("348 cm²", "M6"), ("40 cm²", "M6"), ("228 cm²", "calc")], "2.6 d", "L6"),
    # ---- Always / Sometimes / Never
    dict(code="S1", kind="asn", paper="both", stem="Doubling the radius of a circle doubles its area.", ans="Never", wrong="M9",
         outcome="Understanding check (2.6 b)", lessons="L1–L2"),
    dict(code="S2", kind="asn", paper="both", stem="A minor segment and its sector (same radius, same chord) have the same area.", ans="Never", wrong="M5",
         outcome="Understanding check (2.6 d)", lessons="L5"),
    dict(code="S3", kind="asn", paper="both", stem="A sector with a central angle of 90° has an area equal to one quarter of the area of its circle.", ans="Always", wrong="M2",
         outcome="Understanding check (2.6 b)", lessons="L2"),
    dict(code="S4", kind="asn", paper="both", stem="Two sectors, which may come from circles of different sizes, have the same central angle. They have the same area.", ans="Sometimes", wrong="M9",
         outcome="Understanding check (2.6 b)", lessons="L2–L3"),
    # ---- Who is right
    mcq("W1", "both", "Who is right?",
        [("Otieno", "M2"), ("Both of them", "M2"), ("Wanjiru", None), ("Neither of them", "calc")], "2.6 b", "L2"),
    dict(code="W2", kind="w2", paper="both", outcome="2.6 b", lessons="L2"),
]

SECTIONS_CORE = [("Circles and Sectors", ["D1", "D2", "D3", "D4", "D5"]),
                 ("Rings and Annular Sectors", ["N1", "N2", "N3"]),
                 ("Segments and the Common Region", ["G1", "G2", "G3", "L1", "L2"]),
                 ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                 ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Circles and Sectors", ["D1", "D2", "D3", "D4", "E1"]),
                ("Segments", ["G1", "G2", "G3", "E2"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                ("Who Is Right?", ["W1", "W2"])]


def CHECKS():
    p = F(22, 7)
    assert p * 7 ** 2 == 154 and p * 14 ** 2 == 616 and p * 7 * 14 == 308 and 2 * p * 7 == 44          # D1 (d = 14, r = 7)
    full = p * 28 ** 2; assert full == 2464 and full / 4 == 616 and full * F(90, 180) == 1232 and full * 4 == 9856 and full / 8 == 308  # D2
    assert (F(90, 360) * p * 28 ** 2) == 616                                                                       # D3 key
    assert F(120, 360) * p * 21 ** 2 == 462 and 2 * p * 21 * F(1, 3) * 3 == 132 and F(120, 360) * p * 42 ** 2 == 1848 and F(360, 120) * p * 21 ** 2 == 3 * 1386 // 1 and F(120, 180) * 1386 == 924  # D4
    assert F(77, 616) == F(1, 8) and 360 * F(1, 8) == 45 and 360 - 45 == 315 and 616 // 77 == 8                      # D5
    assert p * (21 ** 2 - 14 ** 2) == 770 and p * 7 ** 2 == 154 and p * 21 ** 2 == 1386 and 2 * 770 == 1540          # N1
    ring = p * (14 ** 2 - 7 ** 2); assert ring == 462 and ring / 2 == 231 and F(1, 2) * p * 14 ** 2 - p * 7 ** 2 == 154 and 2 * ring == 924 and F(1, 2) * p * 7 ** 2 == 77  # N3
    sec = F(90, 360) * p * 14 ** 2; tri = F(1, 2) * 14 * 14; assert sec == 154 and tri == 98 and sec - tri == 56 and (sec - tri) / 2 == 28   # G1
    assert F(90, 360) * p * 28 ** 2 - tri == 616 - 98 and p * 7 ** 2 - 14 == 140 and 154 + 14 == 168 and 154 - 28 == 126                       # G3
    assert 48 + 40 == 88 and 2 * 48 == 96 and 48 - 40 == 8                                                                              # L1
    assert 308 - 40 == 268 and 308 + 40 == 348 and 308 - 80 == 228                                                                       # E2
    # S1: area scales with the square of the radius
    assert p * 14 ** 2 == 4 * (p * 7 ** 2) and p * 14 ** 2 != 2 * (p * 7 ** 2)
    # W1: Wanjiru and Otieno
    assert F(60, 360) * p * 21 ** 2 == 231 and F(360, 60) * p * 21 ** 2 == 8316 and p * 21 ** 2 == 1386 and 231 * 6 == 1386
    # the key of D2 equals neither D1's nor D4's key (no hint between items)
    assert len({154, 616, 462, 770, 231, 56, 140, 88, 268}) == 9


NUM = {"D1": [616, 154, 44, 77], "D2": [1232, 9856, 616, 308], "D4": [924, 132, 1848, 462], "D5": [77, 45, 8, 315],
       "N1": [154, 1386, 770, 1540], "N3": [231, 154, 924, 77], "G1": [154, 56, 98, 28], "G3": [168, 14, 126, 140],
       "L1": [88, 48, 8, 96], "E2": [268, 348, 40, 228]}

CFG = dict(
    ITEMS=ITEMS, CODES=CODES, LESSONS=LESSONS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, CHECKS=CHECKS,
    TITLE_SUB="Area of a Part of a Circle", UNIT_ID="ARES-U-CW66Y5EG", MODULE="math_2_6", PFX="Mathematics_Area_of_a_Part_of_a_Circle_",
    OUTDIR="Mathematics_Area_of_a_Part_of_a_Circle_v3", KICD_NO="2.6", LAST_OUTCOME="g",
    BOOKLET_NOTES=["Use π = 22/7 in every question that needs π."],
    W1=dict(intro="Two learners worked out the area of a sector of a circle of radius 21 cm with a central angle of 60°. Use π = 22/7.",
            left_h="Wanjiru’s working", left="(60/360) × (22/7) × 21²\n= (1/6) × (22/7) × 441\n= 231 cm²",
            right_h="Otieno’s working", right="(360/60) × (22/7) × 21²\n= 6 × (22/7) × 441\n= 8 316 cm²"),
    ESS_NOTE="The Essential paper has no questions on rings (annulus), annular sectors or the common region of two circles.",
    NOT_TESTED=["Not tested on this paper: reading values from mathematical tables and using a calculator. The paper allows no tables or calculators (decision of 7 December 2026), so check these skills in the lessons. In this unit: calculator work, sin values for angles other than 90°, and Pythagoras or cosine to find the angles in a lens (Lessons 5 to 8 use them). Segment questions use a 90° angle, so the triangle is ½ r², and the common region is given as two segment areas.",
                "Every question that needs π states π = 22/7 (the value used in Lesson 3 of the unit)."],
    HOW=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
         "“Which working…?” (D3, G2 and, on Core, N2) shows whether a right answer came from the right method.",
         "True / False (E1, Essential only) checks four statements about sectors, segments and the radius.",
         "Always / Sometimes / Never (S1 to S4) tests understanding, not procedure.",
         "Who is right? (W1, W2) is the only written answer.",
         "The real-life questions are D1 (chapati pan lid), D4 (a sprinkler arm in Laikipia), N1 (a flower bed in Kericho) and L1 (fish ponds)."],
    MAP_NOTE="Lessons 9 to 12 (mixed problems, the class test and revision) have no question of their own (see the Build Log).",
    NOTES=[
        ("Circles and Sectors", "Whether learners find the area of a circle and of a sector as a fraction of the circle, using the radius, not the diameter.",
         "Using the diameter as the radius, or doubling the radius (M1); the fraction turned upside down, angle ÷ 180, or no fraction (M2); the circumference formula for an area (M4); reading an area as an angle (M2, D5).",
         "Lessons 1 and 2. Draw a circle, shade 90°, and ask what fraction of the circle it is."),
        ("Rings and Annular Sectors (Core only)", "Whether learners use π(R² − r²) and apply the angle fraction to the whole ring.",
         "Subtracting the radii first, π(R − r)² (M3); the fraction applied to the outer circle only (M7).",
         "Lessons 1, 3 and 4. Cut a ring from paper and compare it with the two circles."),
        ("Segments and the Common Region", "Whether learners find a segment as sector minus triangle, the major segment as the circle minus the minor segment, and the common region as two segments.",
         "Giving the sector (M5), adding the triangle (M5), adding the minor segment to the circle (M6), taking only one segment of the lens (M8).",
         "Lessons 5 to 8. Cut a paper sector, cut off the triangle, and look at what is left."),
        ("Always / Sometimes / Never", "Understanding behind the procedures. S1 and S2 are “Never”, S3 is “Always”, S4 is “Sometimes”.",
         "S1: area grows with the square of the radius, not the radius (M9). S4: equal angles give equal areas only when the radii are equal (M9).",
         "Ask: “Draw a 90° sector in a small circle and in a large circle. Do they have the same area?”"),
        ("Who Is Right?", "Whether learners can spot an inverted fraction and check that a sector cannot be bigger than its circle.",
         "Learners who choose Otieno or “Both” do not check the size of the answer against the whole circle (M2).",
         "Lesson 2: a sector is a part of the circle, so its area must be smaller than the whole circle (1 386 cm² here).")],
    LEVEL_INTRO="Give each learner a level for the whole paper (all lines plus W2). Do this on both tests to show growth. The sections have only a few lines, so they count in the whole-paper level only.",
    LEVEL_SECS=[("Circles and Sectors, Core (5 lines)", 5), ("Circles and Sectors, Essential (5 lines)", 8)],
    W2_RUBRIC=["1 point: says Otieno turned the fraction upside down (360 ÷ 60 = 6 instead of 60 ÷ 360 = 1/6).",
               "1 point: gives the reason: a sector is only a part of the circle, so the fraction of the circle must be less than 1 (1/6, not 6).",
               "1 point: shows a check: the whole circle is (22/7) × 21² = 1 386 cm², so a sector cannot have area 8 316 cm² (or 231 × 6 = 1 386)."],
    FILES_EXTRA=[["Essential scope", "generators/data/essmath_2_5_data.js (Essential Mathematics, 'Area of a Part of a Circle', 10 lessons): the Essential content is the area of a sector and of a segment (minor and major) in real-life situations. Read only. See Section 5."]],
    COVERAGE_INTRO="The KICD design for 2.6 has seven outcomes (a to g). The unit teaches them with calculators and a sine value for the segment. This test forbids calculators and tables (decision by Mark, 7 December 2026), uses π = 22/7, and tests the formulas, the choice of the right formula and the reasoning with numbers that work by hand.",
    COVERAGE=[
        ["a) area of an annulus", "L1, L3", "Yes (Core)", "N1, N2"],
        ["b) area of a sector of a circle in real-life situations", "L2, L3", "Yes", "D1–D5, S1, S3, S4, W1, W2, E1"],
        ["c) area of an annular sector", "L4", "Yes (Core), half ring (180°)", "N3"],
        ["d) area of a segment of a circle", "L5, L6", "Yes, with a 90° angle (no sine value needed); minor and major segment", "G1–G3, S2, E1, E2"],
        ["e) area of the common region between two intersecting circles", "L7, L8", "Partly (Core): the common region as two segments; the angles found by Pythagoras and cosine are not tested", "L1, L2"],
        ["f) apply the area of a part of a circle in real-life situations", "L2–L12", "Yes in real-life wording (D1, D4, N1, L1); the composite shapes of Lessons 9 and 10 need long working and are not tested", "D1, D4, N1, L1"],
        ["g) explore the use of the area of a part of a circle in real life", "L1–L12", "Not scored (an attitude)", "—"]],
    SECTION_SUMMARY="Circles and Sectors (diagnostic multiple choice plus “Which working…?” D3), Rings and Annular Sectors (Core only), Segments and the Common Region (Core: also the common region; Essential: also E1 and E2), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    CODE_SOURCES="M1, M2, M4 and M9 are the standard errors with radius, fraction and area; M3 and M7 come from Lessons 1 and 4; M5 and M6 from Lessons 5 and 6 (the unit says: subtract the triangle, and the major segment is πr² minus the minor); M8 from Lessons 7 and 8. M9 is NOT named in the unit.",
    TYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (D3, G2, N2), a True/False set (E1, Essential only), Always / Sometimes / Never (key set has Sometimes AND Always or Never on both papers), Who Is Right? (W1 and W2).",
    REALLIFE="Real-life items: D1 (chapati pan lid), D4 (Laikipia sprinkler), N1 (Kericho flower bed), L1 (fish ponds), G3 (lid with a crack). The others are clean worked problems.",
    DIAGRAMS="Ten small black-and-white sketches (teacher reply r3 #8, Priority 2 #8; Mark 2026-12-14): D1, D2, D4, N1, N3, G1, G3, L1, E2, W1, each printed after its stem. A sketch shows only what its stem gives; stems, options and keys are unchanged. The booklet says the sketches are not drawn to scale. Black and white only; no colour-dependent item.",
    PROBLEMS=[
        "1. Calculators and sine. Lessons 5 to 8 use calculators and sin values (sin 80°, sin 110°) and Pythagoras and cosine for the lens. The Maths guide says no calculators or tables. The test uses a 90° segment (triangle ½ r²) and gives the lens as two segment areas. Recorded as a conflict with the lessons (not corrected).",
        "2. π. Lesson 1 and Lesson 2 compute with π on a calculator (314.16 cm²); Lesson 3 uses π = 22/7. The test states π = 22/7 in every question that needs it.",
        "3. Lesson count. The unit has 12 lessons of 40 minutes (the former Lessons 5 to 8 each split into two); the KICD design does not set a count. Lessons 9 to 12 (mixed problems, test, revision) are not reached.",
        "4. Lesson 11 is itself a class written test on the same formulas. The pretest/posttest is a separate paper and does not replace it.",
        "5. Spelling. The unit uses a mix of British and American spellings; the test uses British spelling."],
    ASSUMPTIONS=[
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: the Essential scope is taken from the Essential plan generators/data/essmath_2_5_data.js (sectors and segments only: Lessons 1 to 10 of that plan are sector, segment, minor and major segment, models, and applications). So the Essential paper has NO ring, annular sector or lens items. The Essential plan teaches the segment with the isosceles triangle; the Essential segment items here use a 90° angle (triangle ½ r²) so no sine value is needed. The leads must confirm that Essential learners meet the formula for a segment as sector minus triangle, and that π = 22/7 is the value they use.",
        "ASSUMPTION: no sine value, calculator or table is printed or needed. The segment items use a 90° angle; the common-region items give the two segment areas.",
        "ASSUMPTION: the Essential-only items (E1 True/False set, E2 major segment) stay inside the Essential scope (sector, segment, major segment); the leads must confirm.",
        "Formulas GIVEN: π = 22/7 in the stems. NOT given (learners recall them): the sector formula, the annulus formula, the segment as sector minus triangle, because KICD outcomes a to e are about applying them."],
    INVENTED=[
        ["D1", "diameter 14 cm", "r = 7, (22/7) × 49 = 154. 616 (14 read as the radius, M1), 44 (the circumference, M4), 77 (half, slip)."],
        ["D2", "r = 28 cm, 90°", "(22/7) × 784 = 2 464, ÷ 4 = 616. 1 232 (90/180, M2), 9 856 (360/90 times the circle, M2), 308 (slip)."],
        ["D3", "same sector", "(90/360) × (22/7) × 28² is right; the others: 360/90 (M2), (2 × 28)² (M1), a circumference form (M4)."],
        ["D4", "arm 21 m, 120°", "(1/3) × (22/7) × 441 = 462. 924 (120/180, M2), 132 (circumference, M4), 1 848 (42 m taken as the radius, M1)."],
        ["D5", "77 cm² of 616 cm²", "77/616 = 1/8, so 45°. 77° (area read as angle), 8° (616/77), 315° (the other part, M6)."],
        ["N1", "R = 21 m, r = 14 m", "(22/7)(441 − 196) = 770. 154 = (22/7)(21 − 14)², 1 386 = outer circle only (M3), 1 540 (twice, slip)."],
        ["N2", "same ring", "(22/7) × (21² − 14²) is right; (21 − 14)² (M3), the outer circle only (M3), a circumference form (M4)."],
        ["N3", "R = 14 m, r = 7 m, 180°", "Ring = (22/7)(196 − 49) = 462; half = 231. 154 = ½π·14² − π·7² (M7), 924 = 2 × 462 (M2), 77 = ½π(14 − 7)² (M3)."],
        ["G1", "r = 14 cm, 90°", "Sector 154, triangle ½ × 14 × 14 = 98, segment 56. 154 (sector, M5), 98 (triangle, M5), 28 (half, slip)."],
        ["G2", "same segment", "Sector minus triangle is right; plus the triangle (M5), the radius doubled (M1), the whole circle (M2)."],
        ["G3", "r = 7 cm, segment 14 cm²", "Circle (22/7) × 49 = 154; 154 − 14 = 140. 168 = 154 + 14 and 14 itself (M6), 126 (slip). 14 cm² is invented and is consistent with a 90° angle (38.5 − 24.5)."],
        ["L1", "segments 48 m² and 40 m²", "48 + 40 = 88. 48 (one segment, M8), 96 (twice one segment, M8), 8 (difference, slip). The areas are invented."],
        ["L2", "words", "The common region is two segments, one from each circle."],
        ["E1", "four statements", "F, T, F, T. A sector is bounded by two radii and an arc (a segment by a chord and an arc); 180° is half a circle; a circle of radius 7 cm and one of diameter 7 cm differ (radius 3.5 cm); a sector is a fraction of its circle."],
        ["E2", "circle 308 cm², segment 40 cm²", "308 − 40 = 268. 348 = 308 + 40 and 40 (M6), 228 (slip). The areas are invented."],
        ["S1 to S4", "doubling the radius; minor segment; 90° sector; same angle", "S1: area ×4, not ×2. S2: the sector is the segment plus a triangle. S3: 90/360 = 1/4. S4: only if the radii are equal."],
        ["W1, W2", "r = 21 cm, 60°", "Wanjiru: (1/6) × (22/7) × 441 = 231 is right. Otieno: 6 × 1 386 = 8 316 is wrong (the fraction is turned upside down); 8 316 is bigger than the whole circle (1 386)."]],
    JUDGE=[
        "Essential scope (Section 5): do Essential learners meet the segment as sector minus triangle, and the major segment as the circle minus the minor segment? Is π = 22/7 their value?",
        "Segment items use a 90° angle so no sine is needed. Is that acceptable, given the unit uses sine values for 80° and 110°?",
        "The common region is given as two segment areas (L1, L2). Is that enough for outcome e, or should the angles be tested?",
        "S1 (doubling the radius) and S4 (same angle): hard understanding items. Keep or replace?",
        "Lessons 9 and 10 (composite shapes) are not tested because they need long working. Is that acceptable?"],
    LESSON_MAP="Lessons-covered map. Reached: Lessons 1 to 8. NOT reached by any question: Lesson 9 and Lesson 10 (mixed composite problems: long multi-step working), Lesson 11 (the class written test) and Lesson 12 (model revision). Lessons 3 and 4 are reached lightly (D4, N1, N3).",
    GUIDE_ISSUES=[
        "1. The same guide issues as the pilot math_1_2 build log (85% rule against the size proposal; Essential-only items allowed?; Essential lesson numbers) apply here.",
        "2. The guide has no rule for units whose lessons rely on a calculator and a sine value (here segments and the lens). This build uses a 90° angle and given segment areas. The guide should say what to do.",
        "3. Units with 12 lessons: the guide gives one test per sub-strand, but Lessons 9 to 12 are practice and revision. The guide should say whether these lessons need questions."])

if __name__ == "__main__":
    lib.main(CFG)
