#!/usr/bin/env python3
"""Essential_Mathematics_Area_of_a_Part_of_a_Circle_v3 (module essmath_2_5, unit ARES-U-NBGMVY5B): ONE paper (Essential
Mathematics, 30 minutes, no calculator, no tables, same test pre and post). First EM geometry set: the EM geometry rules
(no calculator, no diagram) are written in data/cfu_pilot_2026-12-06/EM_GS_PILOT_2026-12-11.md and applied here.
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_5.py"""
import sys, datetime
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

P = "ess"
PI = "(Use π = 22/7.)"
LESSONS = [
    (1, "ARES-L-Q7HXCXZS", "Which boundary makes a sector or a segment?"),
    (2, "ARES-L-P5XCKHVV", "How does central angle determine a sector fraction?"),
    (3, "ARES-L-2GZACPCC", "Can we make and measure a genuine sector?"),
    (4, "ARES-L-ZF04GXA2", "Why is a minor segment smaller than its sector?"),
    (5, "ARES-L-AVBG5YEC", "How does the major segment differ from the major sector?"),
    (6, "ARES-L-NYP938BW", "What does a measured segment model establish?"),
    (7, "ARES-L-RVVF5ZD6", "What does a door-sweep sector represent?"),
    (8, "ARES-L-DJERANP2", "Which area remains after removing a cap?"),
    (9, "ARES-L-E72X2B9R", "Which curved-area claims survive an audit?"),
    (10, "ARES-L-5JQBDN6R", "Independent circle-part area and application"),
]
CODES = [
    ("M1", "Mixes up the radius and the diameter: uses the diameter where the radius is needed.", "Sectors"),
    ("M2", "Uses the wrong angle fraction: θ/180 instead of θ/360, 360/θ, no fraction at all (the whole circle), or reads a fraction such as ¼ as 25°.", "Sectors"),
    ("M3", "Mixes up length and area: uses the arc length (θ/360 × 2πr) or the circumference instead of the area.", "Sectors, applications"),
    ("M4", "Mixes up the regions: calls the region between two radii and an arc a segment (or a chord and an arc a sector), or works out the other part of the circle instead of the part asked for.", "Regions"),
    ("M5", "Splits a segment wrongly: adds the triangle to the sector, takes the triangle from the whole circle, or removes the triangle as well as the sector.", "Segments"),
    ("M6", "Treats the major segment as the major sector: leaves out the central triangle.", "Segments"),
    ("M7", "Thinks cutting off a cap removes a whole wedge: subtracts the sector, not the segment.", "Applications"),
    ("M8", "Gets the squared radius wrong: uses πr instead of πr², or thinks that doubling the radius doubles the area.", "Sectors"),
    ("M9", "Uses the chord length as if it were the radius.", "Segments"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: regions and sectors (L1, L2, L9)
    dict(code="B1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("A sector is the region between two radii and an arc.", "T", "M4"),
                ("The region between two radii and the minor arc is called a minor segment.", "F", "M4"),
                ("A minor segment has a larger area than the minor sector with the same two ends.", "F", "M5"),
                ("If the radius of a sector is doubled and the angle stays the same, the area is doubled.", "F", "M8")],
         outcome="a) sector; b) segment (boundaries); radius scaling", lessons="L1, L4, L9"),
    mcq("R1", P, "A round mat in Nyeri has a diameter of 28 cm. A sector of the mat with a central angle of 135° is painted. What is the area of the painted sector?   " + PI,
        [("33 cm²", "M3"), ("231 cm²", None), ("924 cm²", "M1"), ("462 cm²", "M2")], "a) area of a sector", "L2"),
    mcq("R2", P, "Which working gives the area of a sector with radius 6 cm and central angle 120°?",
        [("(120/360) × π × 6²", None), ("(120/360) × 2 × π × 6", "M3"), ("(360/120) × π × 6²", "M2"), ("(120/360) × π × 12²", "M1")],
        "a) area of a sector", "L2"),
    mcq("R3", P, "A sector has radius 10 cm and central angle 72°. What is its area, in terms of π?",
        [("2π cm²", "M8"), ("4π cm²", "M3"), ("20π cm²", None), ("40π cm²", "M2")], "a) area of a sector (exact form)", "L2"),
    mcq("R4", P, "A circle has an area of 616 cm². A sector of this circle has an area of 154 cm². What is the central angle of the sector?",
        [("25°", "M2"), ("45°", "M2"), ("90°", None), ("270°", "M4")], "a) sector fraction of the circle", "L2"),
    # ---- Section 2: segments (L4 to L6)
    mcq("G1", P, "A chord cuts off a minor segment from a circle of radius 4 cm. The ends of the chord make an angle of 90° at the centre. What is the area of the minor segment, in terms of π?",
        [("(4π + 8) cm²", "M5"), ("(16π − 8) cm²", "M5"), ("(4π − 16) cm²", "calc"), ("(4π − 8) cm²", None)], "b) area of a segment", "L4"),
    mcq("G2", P, "A round table top in Machakos has radius 21 cm. A straight cut removes a minor segment of area 126 cm². The ends of the cut make an angle of 90° at the centre. What is the area of the major segment that is left?   " + PI,
        [("1 039.5 cm²", "M6"), ("1 260 cm²", None), ("1 165.5 cm²", "M5"), ("1 512 cm²", "calc")], "b) area of a segment (major segment)", "L5"),
    mcq("G3", P, "A circle has centre O and radius 10 cm. The chord AB is about 14.1 cm long and angle AOB is 90°. Which working gives the area of sector AOB?",
        [("(90/360) × π × 10²", None), ("(90/360) × π × 14.1²", "M9"), ("(90/360) × 2 × π × 10", "M3"), ("(90/180) × π × 10²", "M2")],
        "a), b) the radius, not the chord", "L6"),
    # ---- Section 3: using area of part of a circle (L7, L8)
    mcq("A1", P, "A school gate in Nakuru is 1.4 m wide. It swings through 90° about its hinge. On a plan of the ground, the region it sweeps is a sector. What is the area of this sector?   " + PI,
        [("1.1 m²", "M8"), ("2.2 m²", "M3"), ("6.16 m²", "M2"), ("1.54 m²", None)], "c) apply in real-life situations", "L7"),
    mcq("A2", P, "A decorator cuts a cap (a minor segment) off a round board along the chord AB. O is the centre. Which expression gives the area of the board that is left?",
        [("circle − sector AOB", "M7"), ("circle − sector AOB − triangle AOB", "M5"), ("major sector AOB + triangle AOB", None), ("major sector AOB on its own", "M6")],
        "b), c) major segment in an application", "L5, L8"),
    mcq("A3", P, "A round cake in Mombasa has a diameter of 28 cm. It is cut into 8 equal slices from the centre. What is the area of the top of one slice?   " + PI,
        [("77 cm²", None), ("11 cm²", "M3"), ("308 cm²", "M1"), ("154 cm²", "M2")], "a), c) sector in a real-life situation", "L2, L7"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="A sector of a circle has a larger area than a segment of the same circle.", ans="Sometimes", wrong="M4",
         outcome="Understanding check (a, b)", lessons="L5, L9"),
    dict(code="S2", kind="asn", paper=P, stem="The central angle of a sector is doubled, the radius stays the same and the new angle is less than 360°. The area of the sector is doubled.",
         ans="Always", wrong="M2", outcome="Understanding check (a)", lessons="L2, L9"),
    dict(code="S3", kind="asn", paper=P, stem="A chord that is not a diameter cuts a circle into two segments. The major segment has the same area as the major sector with the same two ends.",
         ans="Never", wrong="M6", outcome="Understanding check (b)", lessons="L5"),
    # ---- Section 5: who is right
    mcq("W1", P, "Who is right?",
        [("Wanjiru", "M7"), ("Otieno", None), ("Both of them", "M7"), ("Neither of them", "calc")], "b), c) area left after a cap is removed", "L8"),
    dict(code="W2", kind="w2", paper=P, outcome="b), c) area left after a cap is removed", lessons="L4, L8"),
]
SECTIONS_ESS = [("Regions and Sectors", ["B1", "R1", "R2", "R3", "R4"]), ("Segments", ["G1", "G2", "G3"]),
                ("Using Area of a Part of a Circle", ["A1", "A2", "A3"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]),
                ("Who Is Right?", ["W1", "W2"])]
NUM = {"R1": [33, 231, 924, 462], "R4": [25, 45, 90, 270], "G2": [1039.5, 1260, 1165.5, 1512], "A1": [1.1, 2.2, 6.16, 1.54], "A3": [77, 11, 308, 154]}
PI7 = F(22, 7)


def extra():
    errs = []
    sec = lambda deg, r: F(deg, 360) * PI7 * F(r) ** 2
    arc = lambda deg, r: F(deg, 360) * 2 * PI7 * F(r)
    chk = [
        # R1: d = 28, r = 14, 135 deg
        (sec(135, 14), 231), (arc(135, 14), 33), (sec(135, 28), 924), (F(135, 180) * PI7 * 196, 462),
        # R3: r = 10, 72 deg, coefficient of pi
        (F(72, 360) * 100, 20), (F(72, 360) * 10, 2), (F(72, 360) * 2 * 10, 4), (F(72, 180) * 100, 40),
        # R4: 154 / 616 = 1/4 of 360
        (F(154, 616) * 360, 90), (F(154, 616) * 180, 45), (360 - F(154, 616) * 360, 270),
        # G1: r = 4, 90 deg: sector 4 pi, triangle 8 (pi coefficients and constants checked separately)
        (F(90, 360) * 16, 4), (F(1, 2) * 4 * 4, 8), (F(1, 1) * 16, 16), (4 * 4, 16),
        # G2: r = 21, 90 deg, minor segment 126 given
        (PI7 * 441, 1386), (sec(90, 21) - F(1, 2) * 21 * 21, 126), (PI7 * 441 - 126, 1260), (sec(270, 21), F(2079, 2)),
        (PI7 * 441 - 126 + F(441, 2), F(2961, 2)), (PI7 * 441 + 126, 1512),
        # G3: chord of a 90 deg sector of radius 10 is 10 * sqrt 2 = 14.14...
        (round((2 * 10 ** 2) ** 0.5, 1), 14.1),
        # A1: r = 1.4 m, 90 deg
        (sec(90, F(14, 10)), F(154, 100)), (F(90, 360) * PI7 * F(14, 10), F(11, 10)), (arc(90, F(14, 10)), F(22, 10)), (PI7 * F(196, 100), F(616, 100)),
        # A3: d = 28, r = 14, 8 slices = 45 deg
        (PI7 * 196 / 8, 77), (arc(45, 14), 11), (PI7 * 784 / 8, 308), (F(45, 180) * PI7 * 196, 154),
        # W1, W2: r = 14, 90 deg cap
        (PI7 * 196, 616), (sec(90, 14), 154), (F(1, 2) * 14 * 14, 98), (sec(90, 14) - 98, 56), (616 - 56, 560), (616 - 154, 462), (462 + 98, 560),
    ]
    for got, want in chk:
        if got != want: errs.append(f"key check {got} != {want}")
    # B1: i T, ii F (that is a sector), iii F (segment = sector - triangle < sector), iv F (area x 4)
    if not (sec(90, 6) - F(1, 2) * 6 * 6 < sec(90, 6) and sec(60, 12) == 4 * sec(60, 6)): errs.append("B1")
    # S1 Sometimes: quarter sector (r = 14) 154 < major segment 560, but > minor segment 56
    if not (154 < 560 and 154 > 56): errs.append("S1")
    # S2 Always: area is linear in the angle
    if any(sec(2 * a, 7) != 2 * sec(a, 7) for a in range(1, 180)): errs.append("S2")
    # S3 Never: major segment - major sector = central triangle area = (1/2) r^2 sin(theta) > 0 for 0 < theta < 180
    import math
    if any(0.5 * 49 * math.sin(math.radians(t)) <= 0 for t in range(1, 180)): errs.append("S3")
    return errs


spec = dict(
    MODULE="essmath_2_5", UNIT_ID="ARES-U-NBGMVY5B", TITLE_SUB="Area of a Part of a Circle", SS_NUM="2.5", SS_FOLDER="SS2.5_Area_of_a_Part_of_a_Circle",
    OUT_NAME="Essential_Mathematics_Area_of_a_Part_of_a_Circle_v3", PFX="Essential_Mathematics_Area_of_a_Part_of_a_Circle_",
    HEADER_TXT="Grade 10 Essential Mathematics · Area of a Part of a Circle · Pre/Post Assessment v3 (pilot draft) · Unit ARES-U-NBGMVY5B",
    BUILD_DATE="11 December 2026", BUILD_DT=datetime.datetime(2026, 12, 11),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A round tray in Kisii has radius 14 cm and centre O. A cap (a minor segment) is cut off along the chord AB, and angle AOB is 90°. Two learners worked out the area of the tray that is left. Use π = 22/7.",
            heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["Whole tray = (22/7) × 14² = 616 cm²", "Sector AOB = ¼ × 616 = 154 cm²", "Left = 616 − 154 = 462 cm²"],
                  ["Whole tray = 616 cm², sector AOB = 154 cm²", "Triangle AOB = ½ × 14 × 14 = 98 cm²", "Cap = 154 − 98 = 56 cm²", "Left = 616 − 56 = 560 cm²"])),
    NOT_TESTED=["Not tested on this paper: tracing, marking, cutting and measuring real sector and segment models (Lessons 3 and 6), and the independent task (Lesson 10). Check these during the lessons.",
                "The paper has no diagrams and needs no calculator: every shape is described in words with its centre, radius and angle, and every number can be worked by hand with π = 22/7 or left in terms of π."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, the diameter used as the radius, the arc length used for an area, or a cap treated as a whole wedge).",
                 "“Which working…?” (R2, G3) shows whether a learner sets up the sector formula with the right radius and the right angle fraction.",
                 "True / False (B1) checks four statements: the two kinds of region, the segment inside its sector, and what happens to the area when the radius is doubled.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions (A1 to A3) use a school gate in Nakuru, a decorator’s board and a cake in Mombasa; R1, G2 and W1 also use everyday objects (a mat, a table top, a tray)."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.5 Area of a Part of a Circle, as printed in the unit data (UNIT.learningOutcomes): a) area of a sector, b) area of a segment, c) apply in real-life situations, d) appreciate (attitude, not scored). Lesson numbers are the lessons of the 10-lesson unit essmath_2_5. Lessons 3 and 10 have no question of their own (see the Build Log).",
    NOTES=[("Section 1: Regions and Sectors", "Whether learners can name a sector and a segment by their boundaries, and work out the area of a sector from its radius and angle, in numbers and in terms of π.",
            "The diameter used as the radius (M1); 135/180 or 360/120 used for the fraction, or ¼ read as 25° (M2); the arc length used for the area (M3); the sector and segment names swapped, or the other part of the circle (M4); πr instead of πr² (M8).",
            "Lessons 1 and 2: point to the boundaries (two radii and an arc; a chord and an arc). Ask: “What fraction of the whole circle is this angle?” and “Is the answer a length or an area? What are its units?”"),
           ("Section 2: Segments", "Whether learners find a minor segment as sector minus triangle, a major segment as the whole circle minus the minor segment, and use the radius, not the chord.",
            "The triangle added, or taken from the whole circle (M5); the major sector given for the major segment (M6); the chord used as the radius (M9).",
            "Lessons 4 to 6: shade the sector, the triangle and the segment in three colours of chalk on one drawing. Ask: “Which region is left when the triangle is taken away?” and “Which line goes from the centre to the circle?”"),
           ("Section 3: Using Area of a Part of a Circle", "Whether learners choose the right region in a real situation: a swept sector, the board left after a cap is removed, and an equal slice.",
            "πr for the gate (M8), the arc length (M3) or the whole circle (M2); a whole wedge subtracted for a cap (M7); the major sector for the board left (M6); the diameter used as the radius for the cake (M1).",
            "Lessons 7 and 8: ask “What region does the gate sweep on the ground?” and “What exactly was cut off: a wedge or a cap?”"),
           ("Always / Sometimes / Never", "Understanding behind the formulas. S1 is “Sometimes”, S2 is “Always” and S3 is “Never”.",
            "S1: learners who say “Always” think every sector is bigger than every segment (M4). S2: learners who say “Never” or “Sometimes” do not see the angle as a fraction of the whole circle (M2). S3: learners who say “Always” or “Sometimes” leave out the central triangle (M6).",
            "Ask: “Can you find a case that breaks the rule?” (a quarter sector and the major segment for S1; 30° and 60° slices of the same cake for S2; the triangle between the major sector and the chord for S3)."),
           ("Who Is Right?", "Whether learners can see that cutting off a cap removes only the segment, and check it.",
            "Learners who choose Wanjiru or “Both” subtract the whole sector (M7).",
            "Lesson 8: draw the tray, the chord and the two radii. The piece left still holds the triangle AOB: 462 + 98 = 560.")],
    LEVEL_TEXT="Give each learner a level for Sections 1 and 2 together (Sectors and Segments) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 and 2 Sectors and Segments (11 lines)", 11)],
    W2_RUBRIC=["1 point: says Wanjiru subtracted the whole sector AOB (154 cm²), but the cap is only the minor segment.",
               "1 point: gives the reason: the cap is the sector minus the triangle AOB (154 − 98 = 56 cm²), so the triangle stays on the tray and only 56 cm² is removed.",
               "1 point: shows a check, e.g. cap + piece left = 56 + 560 = 616 cm² (the whole tray), or the piece left is the major sector plus the triangle: 462 + 98 = 560 cm²."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (area of a sector; area of a segment) and UNIT.learningOutcomes (a sector, a segment, real-life application, appreciation). The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.5 lists the area of a sector and the area of a segment, applied in real-life situations. The unit (and the Final Explanation) uses a calculator, keeps exact π forms and uses sin 60° for one triangle; this test has no calculator and no tables, uses π = 22/7 or exact π forms, and uses only right-angled central triangles (½ × r × r). Coverage below.",
    BL_COVER_ROWS=[
        ["a) determine the area of a sector of a circle in different situations", "L1 to L3", "Yes", "B1, R1, R2, R3, R4, G3, A1, A3, S2"],
        ["b) determine the area of a segment of a circle in different situations", "L4 to L6", "Yes (minor and major segments; triangle only for 90°)", "B1, G1, G2, G3, A2, S1, S3, W1, W2"],
        ["c) apply the area of part of a circle in real-life situations", "L7, L8", "Yes", "A1, A2, A3, W1, W2 (and the contexts of R1, G2)"],
        ["d) appreciate the application of area of part of circular objects (attitude)", "L7 to L9", "Not scored", "—"],
        ["Making and measuring actual sector and segment models (suggested experience)", "L3, L6", "Not tested on paper", "—"]],
    BL_SECTIONS="Regions and Sectors (True/False B1, R1 to R4 with “Which working…?” R2), Segments (G1 to G3 with “Which working…?” G3), Using Area of a Part of a Circle (three real-life items), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (R2, G3), a True/False set (B1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No diagrams (EM geometry rule 3, scaling note). Every shape is described in words: the centre O, the radius, the central angle and, for a chord, its two ends A and B. Black and white only; no colour-dependent item. Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision; EM geometry rules 1 and 2): no calculators and no tables. π = 22/7 is printed in every stem that needs a value, and every radius is a multiple of 7 (7, 14, 21 or 1.4); otherwise the answer is left in terms of π (R3, G1). Angles are 45°, 72°, 90°, 120° and 135°, so every fraction of 360 is simple. A segment needs a triangle area only when the central angle is 90° (½ × r × r), so no sine value is used. The largest hand calculation is (22/7) × 441 = 1 386.",
    BL_NOTATION="Notation: π, the true minus sign, ² for squared units, a space as the thousands separator (1 260) and a decimal point (1.54). Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 and 2 together (Sectors and Segments, 11 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and checks: M1 and M3 (Lesson 2: check radius/diameter and arc-length/area), M2 (Lesson 2: is a 270° sector smaller than a quarter circle?), M4 (Lesson 1: which boundary makes a sector or a segment?), M5 (Lesson 4: does subtracting the triangle from the whole circle give the minor segment?), M6 (Lesson 5: do the major sector and the major segment have equal areas?), M7 (Lessons 7 and 8 and the unit phenomenon: the decorator subtracts a whole wedge), M8 (Lesson 9: radius scaling claim), M9 (Lesson 6: can the chord length be used for the radius?).",
    BL_REAL_LIFE="Real-life items: A1 (a school gate sweeping a sector, Nakuru; plan view only, not a safety clearance, as Lesson 7 says), A2 (a decorator’s board after a cap is cut off, the unit phenomenon), A3 (equal cake slices, Mombasa); R1, G2 and W1 use a mat (Nyeri), a table top (Machakos) and a tray (Kisii). All invented.",
    BL_PROBLEMS=[
        "1. Calculator wording. The unit uses a calculator in π/degree mode (Lesson 10, Final Explanation) and keeps exact π forms; the Final Explanation uses sin 60° for a triangle. The P0 decision for this test is no calculator; the test uses π = 22/7 or exact π forms and only 90° triangles.",
        "2. The lessons rely on companion cards CP1 to CP10 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text and the Final Explanation only.",
        "3. Lesson text has many missing spaces (e.g. “majorsector270andmajorsegmenthaveequalareas”). Cosmetic; not changed.",
        "4. The unit is an evaluation copy of the lesson materials (subtitleDoc) and its outputs carry a Codex_ prefix.",
        "5. The KICD design has three scored outcomes (sector, segment, application) and an attitude; the unit adds actual model making and measuring (Lessons 3 and 6), which a paper test cannot certify (the unit says so itself)."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): only what the lessons teach AND KICD asks: sectors (minor and major), minor and major segments, real-life sectors and caps. No arc-length item is asked, but the arc length is used as a distractor (M3) because Lesson 2 checks the arc-length/area distinction. No annulus, no common region of two circles (not in the Essential unit).",
        "ASSUMPTION: the formulas are recalled, not printed (Lessons 2 and 4 build them; the Final Explanation expects them). π = 22/7 is printed where a value is needed.",
        "ASSUMPTION: G3 gives the chord as “about 14.1 cm” (10√2 rounded); the learner does not compute it. It is there to test whether the chord is used as the radius (M9).",
        "ASSUMPTION: A2 uses the words “circle”, “sector AOB”, “triangle AOB” and “major sector AOB” as names of areas; the teacher may read them aloud as “area of …”."],
    BL_INVENTED=[
        ["B1", "four statements", "i T (two radii and an arc). ii F (that region is a sector, M4). iii F: the segment is the sector minus the triangle, so it is smaller (M5). iv F: the area is multiplied by 4 (M8). Keys T F F F."],
        ["R1", "diameter 28 cm, 135°", "r = 14: (135/360) × (22/7) × 196 = (3/8) × 616 = 231. 33 = arc length (3/8) × 88 (M3); 924 = r = 28 (M1); 462 = 135/180 (M2)."],
        ["R2", "r = 6 cm, 120°", "(120/360) × π × 6² = 12π. 2πr form (M3); 360/120 (M2); 12² from the diameter (M1)."],
        ["R3", "r = 10 cm, 72°", "(72/360) × π × 100 = 20π. 2π = πr not squared (M8); 4π = arc length (M3); 40π = 72/180 (M2)."],
        ["R4", "circle 616 cm², sector 154 cm²", "154/616 = ¼, ¼ × 360° = 90°. 25° (¼ read as 25, M2); 45° (¼ of 180, M2); 270° (the rest of the circle, M4)."],
        ["G1", "r = 4 cm, 90°", "Sector ¼ × π × 16 = 4π; triangle ½ × 4 × 4 = 8; segment 4π − 8 (about 4.6 cm²). 4π + 8 and 16π − 8 (M5); 4π − 16 (½ left out of the triangle, slip)."],
        ["G2", "r = 21 cm, 90°, minor segment 126 cm²", "Circle (22/7) × 441 = 1 386; major segment 1 386 − 126 = 1 260. Check: sector 346.5 − triangle 220.5 = 126. 1 039.5 = major sector (M6); 1 165.5 = 1 386 − 220.5, the triangle taken from the whole circle (M5); 1 512 = 1 386 + 126 (slip)."],
        ["G3", "r = 10 cm, chord about 14.1 cm, 90°", "(90/360) × π × 10² = 25π. 14.1 used as the radius (M9); the 2πr form (M3); 90/180 (M2)."],
        ["A1", "gate 1.4 m, 90°", "(90/360) × (22/7) × 1.96 = 1.54 m². 1.1 = πr not squared (M8); 2.2 = arc length (M3); 6.16 = the whole circle (M2)."],
        ["A2", "cap off a board", "Board left = major segment = major sector + triangle AOB. circle − sector (M7); circle − sector − triangle (M5); major sector alone (M6)."],
        ["A3", "diameter 28 cm, 8 slices", "r = 14: 616 ÷ 8 = 77. 11 = arc 88 ÷ 8 (M3); 308 = r = 28 (M1); 154 = 45/180 (M2)."],
        ["S1 to S3", "regions; doubling the angle; major segment", "S1: a quarter sector of radius 14 (154) is larger than its minor segment (56) but smaller than the major segment (560): Sometimes. S2: area = (θ/360)πr² is proportional to θ: Always. S3: major segment = major sector + triangle, and the triangle has area > 0 when the chord is not a diameter: Never."],
        ["W1, W2", "tray r = 14 cm, 90° cap", "Otieno is right: cap 154 − 98 = 56, left 616 − 56 = 560. Wanjiru’s 462 subtracts the whole sector (M7). Check: 462 + 98 = 560."]],
    BL_JUDGE=[
        "No diagrams: is a description in words enough for Essential learners, or should the teacher draw the circle, chord and radii on the board for G1 to G3, A2 and W1 (the same drawing for every class, both times)?",
        "π = 22/7 and exact π forms: the unit keeps exact π forms with a calculator. Are the 22/7 items and the two “in terms of π” items both right for Essential learners?",
        "G1 and W1 use only a 90° central angle, so the triangle is ½ × r × r. Is that enough for KICD outcome b), or do the leads want a 60° segment with the triangle area given?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1, 2 and 4 to 9. NOT reached: Lesson 3 (making and measuring an actual sector) and Lesson 10 (the independent task, the unit’s own summative task). Lesson 6 is reached only through its chord-for-radius question (G3); its actual measuring is not tested.",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide has no rule for geometry without diagrams or a calculator. This set follows the EM geometry rules written in the scaling note (EM_GS_PILOT_2026-12-11.md)."],
)

if __name__ == "__main__":
    S1.run_single(spec)
