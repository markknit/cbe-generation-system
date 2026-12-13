#!/usr/bin/env python3
"""Essential_Mathematics_Volume_and_Capacity_v3 (module essmath_2_7, unit ARES-U-8PZ18J0K): ONE paper (Essential Mathematics,
30 minutes, no calculator, no tables, same test pre and post). Batch 5 (P0 brief 20261213T152159Z-P1).
EM SOLIDS RULE (set on essmath_2_6; the EM geometry rules applied to solids):
  1. No calculator. Where a value is needed, π = 22/7 is printed in the stem and every radius is a multiple of 7;
     otherwise the answer stays in terms of π.
  2. Heights come from printed Pythagorean triples where a slant is given (7-24-25, 3-4-5), so no square root is needed;
     the one geometric-mean term (F2) is a perfect square (√(100 × 16) = 40).
  3. No diagrams: every solid is described in words (base, radius, vertical height, slant height, inside or outside).
  4. "Which working" items (F1) set up the formula without evaluating it.
  5. Unit facts used: 1 L = 1 000 cm³, 1 m³ = 1 000 L, 1 cm³ = 1 mL (taught in Lesson 1; not printed, they are the tested idea).
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_7.py"""
import sys, datetime
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-8PZ18J0K"
P = "ess"
PI = "(Use π = 22/7.)"
LESSONS = [
    (1, "ARES-L-HP2AJCB6", "Does exterior volume equal usable capacity?"),
    (2, "ARES-L-1YZ8NQZJ", "When is a cone one-third of a cylinder?"),
    (3, "ARES-L-JW9VRAAK", "Which height belongs in a pyramid volume?"),
    (4, "ARES-L-SM258HQY", "Why does a cone frustum need similar-cone geometry?"),
    (5, "ARES-L-29J7MHN8", "Can a measured tapered object be treated as a frustum?"),
    (6, "ARES-L-6RADSM89", "Which pyramid-frustum ends belong together?"),
    (7, "ARES-L-14KNCCAG", "Can different-size models preserve the intended shape?"),
    (8, "ARES-L-4FMENGNH", "Can different-size frustums keep matching ends?"),
    (9, "ARES-L-E5YNHGXV", "What documentation proves an actual process step?"),
    (10, "ARES-L-ZVMHYPJQ", "How does usable fill affect a capacity plan?"),
    (11, "ARES-L-4Q6YHQTQ", "Which capacity claims survive a dimension audit?"),
    (12, "ARES-L-902TAT07", "Independent volume and capacity evidence"),
]
CODES = [
    ("M1", "Converts volume units wrongly: takes 1 m³ as 100 L, uses the length factor (100) instead of the cubed factor, or treats cm³ as litres.", "Volume and capacity units"),
    ("M2", "Treats the outside volume, or the full geometric volume, as the usable capacity: ignores wall thickness, freeboard or a planned fill level.", "Capacity"),
    ("M3", "Gets the one-third wrong: leaves it out of a cone or pyramid volume, or thinks any cone is one third of any cylinder.", "Cones and pyramids"),
    ("M4", "Uses the slant height (or the face height) where the vertical height is needed in a volume.", "Cones and pyramids"),
    ("M5", "Finds a frustum volume wrongly: averages the two end areas, leaves out the middle term, subtracts radii or heights instead of volumes.", "Frustums of cones"),
    ("M6", "Uses the diameter where the radius is needed (for example a measured diameter not halved).", "Cones and frustums"),
    ("M7", "Uses a cone (circle) formula for a pyramid frustum, or thinks any two end shapes fit one frustum formula.", "Frustums of pyramids"),
    ("M8", "Gets scaling wrong: thinks doubling (or halving) every length doubles (or halves) the volume, or uses the area factor.", "Similar solids"),
    ("M9", "Treats one photo or record as proof of more than it shows (that everyone built the model, or that it holds its ideal capacity).", "Real-life applications (records)"),
    ("calc", "A slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: units, cones and pyramids (L1 to L3)
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("1 m³ is the same as 1 000 litres.", "T", "M1"),
                ("The cone frustum formula πh/3 × (R² + Rr + r²) can be used for a frustum of a square pyramid.", "F", "M7"),
                ("If every length of a cone is halved, its volume is halved.", "F", "M8"),
                ("The capacity of a container can be found from its outside measurements alone.", "F", "M2")],
         outcome="a) units; b), c) frustums; d) capacity in real life", lessons="L1, L6, L7"),
    mcq("U1", P, "A water tank holds 2.5 m³. How many litres is that?",
        [("250 L", "M1"), ("2 500 L", None), ("25 000 L", "calc"), ("2 500 000 L", "M1")],
        "a) volume and capacity units", "L1"),
    mcq("C1", P, "A cone has base radius 7 cm, vertical height 24 cm and slant height 25 cm. What is its volume?   " + PI,
        [("1 283⅓ cm³", "M4"), ("3 696 cm³", "M3"), ("1 232 cm³", None), ("176 cm³", "calc")],
        "a) volume of cones", "L2"),
    mcq("P1", P, "A pyramid has a square base of side 6 cm. Its vertical height is 4 cm and each triangular face has a height of 5 cm. What is its volume?",
        [("48 cm³", None), ("60 cm³", "M4"), ("144 cm³", "M3"), ("8 cm³", "calc")],
        "a) volume of pyramids", "L3"),
    mcq("R1", P, "Inside, a pyramid-shaped container has a rectangular base 30 cm by 20 cm and a vertical height of 25 cm. What is its capacity?",
        [("15 L", "M3"), ("50 L", "M1"), ("0.5 L", "M1"), ("5 L", None)],
        "a) capacity of pyramids", "L3"),
    # ---- Section 2: frustums (L4 to L6)
    mcq("F1", P, "A frustum of a cone has end radii 6 cm and 3 cm and a vertical height of 7 cm. Which working gives its volume?",
        [("π × 7 × (6² + 3²) ÷ 2", "M5"), ("(π × 7 ÷ 3) × (6 − 3)²", "M5"),
         ("(π × 7 ÷ 3) × (6² + 6 × 3 + 3²)", None), ("(π × 7 ÷ 3) × (12² + 12 × 6 + 6²)", "M6")],
        "b) volume of a frustum of a cone", "L4"),
    mcq("F2", P, "A frustum of a square pyramid has a 10 cm square bottom, a 4 cm square top and a vertical height of 6 cm. Use V = (h ÷ 3) × (A₁ + A₂ + √(A₁ × A₂)). What is its volume?",
        [("312 cm³", None), ("232 cm³", "M5"), ("348 cm³", "M5"), ("936 cm³", "M3")],
        "c) volume of a frustum of a pyramid", "L6"),
    mcq("K1", P, "Model B is a cone with every length twice that of model A. Model A holds 100 mL. How much does model B hold?",
        [("200 mL", "M8"), ("400 mL", "M8"), ("1 000 mL", "calc"), ("800 mL", None)],
        "a), d) similar models (scale)", "L7, L8"),
    # ---- Section 3: using volume and capacity (L5, L9, L10)
    mcq("A1", P, "In Machakos, a tank’s inside volume is 2 000 L. It is filled only to 80%. Water flows in at 40 L a minute. How long does it take to fill to that level from empty?",
        [("50 minutes", "M2"), ("40 minutes", None), ("10 minutes", "calc"), ("64 000 minutes", "calc")],
        "d) apply capacity in real life (usable fill)", "L10"),
    mcq("A2", P, "A bucket’s rim measures 30 cm across from the outside. The wall is 0.5 cm thick. Which radius should a capacity estimate use?",
        [("15 cm", "M2"), ("29 cm", "M6"), ("14.5 cm", None), ("14 cm", "calc")],
        "d) apply capacity in real life (inside measurements)", "L5"),
    mcq("D1", P, "A group report in Embu shows one photo of a finished paper cone model, with its ID and the date. What does the photo show?",
        [("That a model like this existed then", None), ("That every learner in the group built it", "M9"),
         ("That it holds exactly its calculated capacity", "M2"), ("That every step was done correctly", "M9")],
        "d), e) records of model making", "L9"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="The volume of a cone is one third of the volume of a cylinder.", ans="Sometimes", wrong="M3",
         outcome="Understanding check (a)", lessons="L2"),
    dict(code="S2", kind="asn", paper=P, stem="A pyramid has less volume than a cuboid with the same base and the same vertical height.", ans="Always", wrong="M3",
         outcome="Understanding check (a)", lessons="L3"),
    dict(code="S3", kind="asn", paper=P, stem="Using the slant height in place of the vertical height gives the correct volume of a cone.", ans="Never", wrong="M4",
         outcome="Understanding check (a)", lessons="L3"),
    # ---- Section 5: who is right (the unit phenomenon)
    mcq("W1", P, "Who is right?",
        [("Achieng", "M2"), ("Kiprotich", None), ("Both of them", "M2"), ("Neither of them", "calc")], "a), d) outside volume is not usable capacity (the unit phenomenon)", "L1"),
    dict(code="W2", kind="w2", paper=P, outcome="a), d) outside volume is not usable capacity (the unit phenomenon)", lessons="L1, L5"),
]
SECTIONS_ESS = [("Units, Cones and Pyramids", ["T1", "U1", "C1", "P1", "R1"]), ("Frustums and Similar Models", ["F1", "F2", "K1"]),
                ("Using Volume and Capacity", ["A1", "A2", "D1"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]),
                ("Who Is Right?", ["W1", "W2"])]
NUM = {"U1": [250, 2500, 25000, 2500000], "C1": [F(3850, 3), 3696, 1232, 176], "P1": [48, 60, 144, 8], "R1": [15, 50, 0.5, 5],
       "F2": [312, 232, 348, 936], "K1": [200, 400, 1000, 800], "A1": [50, 40, 10, 64000], "A2": [15, 29, 14.5, 14]}
PI7 = F(22, 7)


def extra():
    errs = []
    for a, b, c in [(3, 4, 5), (7, 24, 25)]:
        if a * a + b * b != c * c: errs.append(f"triple {a},{b},{c}")
    third = F(1, 3)
    chk = [
        # U1: 2.5 m3 = 2 500 L; 100 L per m3 -> 250; cm3 as L -> 2 500 000
        (F(25, 10) * 1000, 2500), (F(25, 10) * 100, 250), (F(25, 10) * 100 ** 3, 2500000),
        # C1: r 7, h 24, l 25
        (third * PI7 * 49 * 24, 1232), (third * PI7 * 49 * 25, F(3850, 3)), (PI7 * 49 * 24, 3696), (third * PI7 * 7 * 24, 176),
        # P1: base 6, h 4, face 5
        (third * 36 * 4, 48), (third * 36 * 5, 60), (36 * 4, 144), (third * 6 * 4, 8),
        # R1: 30 x 20 x 25 / 3 = 5 000 cm3 = 5 L; no third 15 L; 100 cm3 per L -> 50; 10 000 per L -> 0.5
        (third * 600 * 25 / 1000, 5), (F(600 * 25, 1000), 15), (third * 600 * 25 / 100, 50), (third * 600 * 25 / 10000, F(1, 2)),
        # F1: R 6, r 3, h 7 -> (7/3)(36 + 18 + 9) pi = 147 pi
        (F(7, 3) * (36 + 18 + 9), 147),
        # F2: A1 100, A2 16, sqrt 1600 = 40, h 6
        (2 * (100 + 16 + 40), 312), (2 * (100 + 16), 232), (F(100 + 16, 2) * 6, 348), (6 * (100 + 16 + 40), 936),
        # K1: scale 2 -> volume x 8
        (100 * 2 ** 3, 800), (100 * 2, 200), (100 * 2 ** 2, 400),
        # A1: 80% of 2 000 = 1 600; / 40 = 40 min; full 50 min; 20% 10 min; 1 600 x 40
        (F(8, 10) * 2000 / 40, 40), (F(2000, 40), 50), (F(2, 10) * 2000 / 40, 10), (F(8, 10) * 2000 * 40, 64000),
        # A2: inside diameter 30 - 2 x 0.5 = 29, radius 14.5
        ((30 - 2 * F(1, 2)) / 2, F(29, 2)), (F(30, 2), 15),
        # W1: outside 1/3 x 30 x 30 x 20 = 6 000 cm3 = 6 L
        (third * 900 * 20, 6000),
    ]
    for got, want in chk:
        if got != want: errs.append(f"key check {got} != {want}")
    if 40 * 40 != 100 * 16: errs.append("F2 geometric mean")
    # S1 Sometimes: true only for the same base radius and vertical height
    return errs


spec = dict(
    MODULE="essmath_2_7", UNIT_ID=UID, TITLE_SUB="Volume and Capacity", SS_NUM="2.7", SS_FOLDER="SS2.7_Volume_and_Capacity",
    OUT_NAME="Essential_Mathematics_Volume_and_Capacity_v3", PFX="Essential_Mathematics_Volume_and_Capacity_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Volume and Capacity · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A plastic planter is a square-based pyramid, point down. Measured from the outside, its top is 30 cm by 30 cm and its vertical height is 20 cm. Its walls are 1 cm thick. Two learners decided how much soil it holds.",
            heads=("Achieng’s working", "Kiprotich’s working"),
            rows=(["⅓ × 30 × 30 × 20 = 6 000 cm³", "6 000 cm³ = 6 L", "So it holds 6 L of soil."],
                  ["⅓ × 30 × 30 × 20 = 6 000 cm³ (outside)", "The walls take up some space,", "so it holds less than 6 L."])),
    NOT_TESTED=["Not tested on this paper: measuring real containers (Lesson 5), making the models (Lessons 7 and 8), the photo and video capture (Lesson 9) and any approved filling comparison (Lesson 2). Check these in the learners’ records.",
                "No calculator (EM solids rule, set on essmath_2_6): π = 22/7 is printed where a value is needed, with radii that are multiples of 7; otherwise answers stay in terms of π. Heights come from 3-4-5 and 7-24-25 triangles, and the one square root (F2) is exact. There are no diagrams: every solid is described in words. Learners may sketch on the back of the answer sheet."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 250 L in U1 means 1 m³ was taken as 100 L).",
                 "“Which working…?” (F1) shows whether a learner knows the frustum formula, without the arithmetic.",
                 "True / False (T1) checks four facts: litres in a cubic metre, the pyramid frustum, scaling and inside measurements.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer. It uses the unit phenomenon (the outside volume called the usable capacity).",
                 "The real-life questions use a tank in Machakos (A1), a bucket (A2) and a group’s photo record in Embu (D1)."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.7 Volume and Capacity, as printed in the unit data (UNIT.learningOutcomes): a) determine the volume and capacity of cones and pyramids, b) compute volume and capacity of a frustum of a cone, c) calculate the volume and capacity of a frustum of a pyramid, d) apply volume and capacity in real-life situations, e) appreciate volumes and capacities in real life situations (attitude, not scored). Lesson numbers are the lessons of the 12-lesson unit essmath_2_7. Lesson 12 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Units, Cones and Pyramids", "Whether learners convert m³ and cm³ to litres, include the one third, and use the vertical height.",
            "1 m³ taken as 100 L, or cm³ taken as litres (M1); the one third left out (M3); the slant or face height used (M4); outside measurements used for capacity (M2).",
            "Lessons 1 to 3: draw a 1 m cube split into 10 cm cubes. Ask: “How many 1-litre cubes fit?” For the cone and pyramid, ask: “Which height stands straight up from the base?”"),
           ("Section 2: Frustums and Similar Models", "Whether learners use the frustum formula with the radii, keep the middle term, use areas (not circles) for a square frustum, and scale volume by the cube.",
            "The end areas averaged, the middle term left out, or radii subtracted (M5); diameters used (M6); a circle formula for squares (M7); doubling lengths taken to double or quadruple the volume (M8).",
            "Lessons 4, 6 and 7: write the formula with each part named. Ask: “What is the middle term for?” Build a 2 × 2 × 2 cube from eight unit cubes: “How many times bigger?”"),
           ("Section 3: Using Volume and Capacity", "Whether learners use the inside measurements, the planned fill level and a photo record only for what it shows.",
            "The full volume used for an 80% fill (M2); the outside radius or the diameter used (M2, M6); a photo taken as proof that everyone built the model (M9).",
            "Lessons 5, 9 and 10: ask: “Is the water up to the brim? Where is the inside of the wall? Who is in the photo, and what does it not show?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Sometimes”, S2 is “Always” and S3 is “Never”.",
            "S1: learners who say “Always” forget the cone and cylinder must share a base and a height (M3). S2: learners who say “Sometimes” or “Never” forget the one third (M3). S3: learners who say “Always” or “Sometimes” use the slant height (M4).",
            "Ask: “Can you find a case that breaks the rule?” (a tall cone and a short cylinder for S1)."),
           ("Who Is Right?", "Whether learners separate the outside volume from the usable capacity.",
            "Learners who choose Achieng or “Both” take the outside volume as the capacity (M2), the error of the unit phenomenon.",
            "Lesson 1: hold up a thick-walled pot. Ask: “Where does the soil go? Is the wall part of the space inside?”")],
    LEVEL_TEXT="Give each learner a level for Sections 1 and 2 together (Units, Cones and Pyramids; Frustums and Similar Models; 11 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 and 2 Units, Cones and Pyramids; Frustums and Similar Models (11 lines)", 11)],
    W2_RUBRIC=["1 point: says Achieng found the outside volume (6 000 cm³), not the space inside.",
               "1 point: gives the reason: the walls (1 cm thick) take up part of that volume, so the soil space is smaller than 6 L.",
               "1 point: shows a check, e.g. says the inside measurements must be used (each smaller than the outside ones), or notes that a planter is not filled to the brim either."],
    W2_NOTE="A learner who chose Achieng or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (volume and capacity of cone, pyramid, frustum; applications) and UNIT.learningOutcomes. The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.7 lists the volume and capacity of cones, pyramids and frustums of cones and pyramids, and their applications. The paper has no calculator, so π = 22/7 is printed with radii that are multiples of 7, or the answer stays in terms of π. Coverage below.",
    BL_COVER_ROWS=[
        ["a) determine the volume and capacity of cones and pyramids", "L1 to L3", "Yes", "T1 i, U1, C1, P1, R1, K1, S1, S2, S3"],
        ["b) compute volume and capacity of a frustum of a cone", "L4, L5", "Yes (volume; capacity through R1 and A1)", "F1"],
        ["c) calculate the volume and capacity of a frustum of a pyramid", "L6", "Yes", "T1 ii, F2"],
        ["d) apply volume and capacity in real-life situations", "L5, L7 to L10", "Yes", "T1 iii, T1 iv, A1, A2, D1, W1, W2"],
        ["e) appreciate volumes and capacities in real life situations (attitude)", "L9, L10", "Not scored", "none"]],
    BL_SECTIONS="Units, Cones and Pyramids (the True/False set T1, U1, C1, P1, R1), Frustums and Similar Models (F1 with “Which working…?”, F2, K1), Using Volume and Capacity (A1, A2, D1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (F1), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No diagrams (EM geometry rule 4, scaling note). Every solid is described in words (base, radius, vertical height, slant height, inside or outside; a tank, a container, a bucket, a planter, paper models). Black and white only; no colour-dependent item. Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision) and the EM SOLIDS RULE (set on essmath_2_6): no calculators and no tables. π = 22/7 is printed where a value is needed (C1), with radius 7; F1 is a “which working” item in terms of π. Heights come from printed Pythagorean triples (3-4-5, 7-24-25). F2 prints its formula; its square root is exact (√1 600 = 40). Unit facts (1 L = 1 000 cm³, 1 m³ = 1 000 L) are not printed, because converting them is the tested idea (U1, R1).",
    BL_NOTATION="Notation: π, r and R for radii, h for the vertical height, A₁ and A₂ for end areas, cm³ and m³ for volume, mL and L for capacity, ⅓ for one third, the true minus sign, a space as the thousands separator (2 500). Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 and 2 together (11 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and the summary-table prompts: M1 (Lesson 1: does a 1 m³ container hold 100 L because 1 m = 100 cm?), M2 (Lessons 1, 5 and 10 and the unit phenomenon: exterior volume called usable capacity; must full capacity be the usable fill?), M3 (Lesson 2: does any cone and cylinder pair have ratio 1/3?), M4 (Lesson 3: can the face slant height be the volume height?), M5 (Lesson 4: is the average of the end areas times the height always exact?), M6 (Lesson 5: halve measured diameters), M7 (Lesson 6: do any two end shapes fit one pyramid frustum formula?), M8 (Lessons 7 and 8: does halving every length halve the capacity?), M9 (Lesson 9 and the unit phenomenon: does one model photo prove every learner built it?).",
    BL_REAL_LIFE="Real-life items: U1 (a water tank), R1 (a pyramid-shaped container), A1 (a tank in Machakos with an 80% fill), A2 (a bucket measured from outside), D1 (a group’s photo record in Embu; Lesson 9), W1 (a planter; the unit phenomenon). All numbers invented.",
    BL_PROBLEMS=[
        "1. The lessons use a calculator and round to 2 decimal places (Lesson 12). The paper uses neither: the EM solids rule keeps every calculation exact.",
        "2. The lessons rely on companion cards VC1 to VC12 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “a1m³container holds100L”). Readable, but should be cleaned before teachers use it. Not changed here.",
        "4. D1 tests what a photo record shows (Lesson 9). It is a reasoning item about evidence, not a calculation.",
        "5. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): right cones and right pyramids; frustums are cut parallel to the base, so the ends are similar (Lessons 4 and 6).",
        "ASSUMPTION: R1 and A1 give inside measurements, so the ideal capacity equals the inside volume (Lesson 1: 1 cm³ = 1 mL).",
        "ASSUMPTION: K1’s models are similar (every length doubled), so the capacity scales by 2³ = 8 (Lesson 7).",
        "ASSUMPTION: W1’s planter is not computed inside; the rubric asks only why the capacity is less than 6 L."],
    BL_INVENTED=[
        ["T1", "four statements", "i T (M1). ii F (square ends need area terms, M7). iii F (one eighth, M8). iv F (inside measurements and fill, M2). Keys T F F F."],
        ["U1", "2.5 m³", "2 500 L (key). 250 L (100 L per m³, M1); 2 500 000 L (cm³ taken as litres, M1); 25 000 L (slip)."],
        ["C1", "r 7, h 24, l 25, π = 22/7", "1 232 cm³ (key). 1 283⅓ (slant, M4); 3 696 (no third, M3); 176 (r not squared, slip)."],
        ["P1", "base 6, h 4, face 5", "48 cm³ (key). 60 (face height, M4); 144 (no third, M3); 8 (side not area, slip)."],
        ["R1", "inside 30 × 20, h 25", "5 L (key: 5 000 cm³). 15 L (no third, M3); 50 L and 0.5 L (wrong cm³ per litre, M1)."],
        ["F1", "R 6, r 3, h 7", "(π × 7 ÷ 3)(6² + 6 × 3 + 3²) (key, 147π). Average of end areas (M5); radii subtracted (M5); diameters (M6)."],
        ["F2", "squares 10 and 4, h 6", "312 cm³ (key: 2 × (100 + 16 + 40)). 232 (middle term left out, M5); 348 (average × h, M5); 936 (no third, M3)."],
        ["K1", "lengths × 2; A holds 100 mL", "800 mL (key). 200 (doubled, M8); 400 (area factor, M8); 1 000 (slip)."],
        ["A1", "2 000 L, 80%, 40 L a minute", "40 minutes (key). 50 (full tank, M2); 10 (the empty 20%, slip); 64 000 (multiplied, slip)."],
        ["A2", "30 cm outside, wall 0.5 cm", "14.5 cm (key). 15 (outside, M2); 29 (inside diameter, M6); 14 (1 cm off the radius, slip)."],
        ["D1", "one photo with an ID and date", "That a model like this existed then (key). Every learner built it (M9); it holds its capacity (M2); every step was correct (M9)."],
        ["S1 to S3", "cone and cylinder; pyramid and cuboid; slant height", "S1 Sometimes (only with the same base and height). S2 Always (one third of the cuboid). S3 Never (the slant is longer than the vertical height)."],
        ["W1, W2", "planter 30 × 30 outside, h 20, walls 1 cm", "Kiprotich is right: 6 L is the outside volume; the capacity is less. Achieng calls it the capacity (M2)."]],
    BL_JUDGE=[
        "The EM solids rule: is it right to keep every value exact, with the lessons’ 2-decimal rounding left to the lessons?",
        "D1 is about what a photo record shows (Lesson 9). Is it fair as a scored item on a maths paper?",
        "F2 prints the pyramid frustum formula. Should learners be expected to recall it instead?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7, 9 and 10 (Lesson 5 through A2; Lesson 9 through D1; Lesson 10 through A1). Lessons 8 and 11 are reached through K1 (scaling) and the claim audit in W1. NOT reached: the measuring and model making of Lessons 5, 7 and 8 (not testable on paper) and Lesson 12 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to handle solids on a no-calculator paper; this set uses the EM solids rule printed in the essmath_2_6 docstring and the scaling note."],
)

if __name__ == "__main__":
    S1.run_single(spec)
