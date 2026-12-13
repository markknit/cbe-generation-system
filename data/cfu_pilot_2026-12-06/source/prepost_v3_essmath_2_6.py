#!/usr/bin/env python3
"""Essential_Mathematics_Surface_Area_of_Solids_v3 (module essmath_2_6, unit ARES-U-J856DRZD): ONE paper (Essential Mathematics,
30 minutes, no calculator, no tables, same test pre and post). Batch 5 (P0 brief 20261213T152159Z-P1).
EM SOLIDS RULE (the EM geometry rules of essmath_2_5, applied to solids):
  1. No calculator. Where a value is needed, π = 22/7 is printed in the stem and every radius is a multiple of 7 (7, 14, 0.7);
     otherwise the answer stays in terms of π.
  2. Slant heights and face heights come from printed Pythagorean triples (3-4-5, 5-12-13, 6-8-10, 7-24-25), so no square root
     is needed. Where a face height is not a whole number (P2) it is printed, rounded, and the item is a "which working" item.
  3. No diagrams: every solid is described in words (base, radius, vertical height, slant or face height, which faces are open).
  4. "Which working" items (P2, F2) set up the sum of the faces without evaluating it, so they test the face list, not arithmetic.
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_6.py"""
import sys, datetime
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-J856DRZD"
P = "ess"
PI = "(Use π = 22/7.)"
LESSONS = [
    (1, "ARES-L-CECQ3CAE", "Which cone net actually fits its base?"),
    (2, "ARES-L-MFF5NW65", "How do four triangular faces meet a square base?"),
    (3, "ARES-L-13FT1NY6", "Why does a rectangular pyramid need two face heights?"),
    (4, "ARES-L-HQ2EMAJ4", "Why is a sphere not an exact flat net?"),
    (5, "ARES-L-2CSVDFKE", "Which hemisphere surface is being counted?"),
    (6, "ARES-L-7FR1XYF2", "What does an open-top cone frustum omit?"),
    (7, "ARES-L-Z5Q4NSC3", "How do four trapezoids form a pyramid frustum?"),
    (8, "ARES-L-J313XSTX", "Can our models show both open and closed frustums?"),
    (9, "ARES-L-VH255K30", "How accurately can a safe ball represent a sphere?"),
    (10, "ARES-L-CMB8EBFW", "Does a volume ratio determine an area ratio?"),
    (11, "ARES-L-EMZYPWHJ", "Which solid-area claims survive a net audit?"),
    (12, "ARES-L-N7BRR8Y6", "Independent solid surface and application audit"),
]
CODES = [
    ("M1", "Uses the vertical height where the slant height (or the face height) is needed.", "Cones, pyramids and frustums"),
    ("M2", "Counts the wrong faces: leaves out the base of a closed solid, counts the base twice, adds a face to a curved-surface answer, or adds both ends to an open-top container.", "Nets and face lists"),
    ("M3", "Gives every triangular face of a rectangular-based pyramid the same height, or matches each face height to the wrong base edge.", "Pyramids (rectangular base)"),
    ("M4", "Uses the diameter where the radius is needed (for example in 4πr² or πrl).", "Spheres and cones"),
    ("M5", "Gets the hemisphere faces wrong: takes 3πr² as the curved surface alone, or uses 2πr² or 4πr² for a closed hemisphere.", "Hemispheres"),
    ("M6", "Leaves out the wrong end of an open-top frustum: leaves out the smaller bottom disk instead of the open top.", "Frustums of cones"),
    ("M7", "Uses a cone (circle) formula for a pyramid frustum, whose faces are trapezia and squares.", "Frustums of pyramids"),
    ("M8", "Mixes up area and volume: uses a volume formula or cubic units for an area, or thinks a volume ratio gives the same area ratio.", "Units and applications"),
    ("M9", "Treats an ideal formula or one rough measurement as an exact physical surface (a real ball is not a perfect sphere).", "Real-life applications"),
    ("calc", "A slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: cones and pyramids (L1 to L3)
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("The curved surface area of a cone uses its slant height, not its vertical height.", "T", "M1"),
                ("Using the diameter in place of the radius in 4πr² gives an area four times too big.", "T", "M4"),
                ("All four triangular faces of a pyramid with an 8 cm by 6 cm base have the same height.", "F", "M3"),
                ("A cone has one third of the volume of a cylinder with the same base and height, so it has one third of its surface area.", "F", "M8")],
         outcome="a) cones and pyramids; b) sphere; d) volume and area are different", lessons="L1, L3, L4, L10"),
    mcq("N1", P, "A cone has base radius 6 cm and vertical height 8 cm. Its net is a sector and a circle. What is the radius of the sector?",
        [("6 cm, the base radius", "calc"), ("8 cm, the vertical height", "M1"), ("10 cm", None), ("12 cm, the base diameter", "M4")],
        "a) surface area of cones from the net", "L1"),
    mcq("C1", P, "A cone has base radius 5 cm and vertical height 12 cm. What is its curved surface area, in terms of π?",
        [("60π cm²", "M1"), ("65π cm²", None), ("90π cm²", "M2"), ("130π cm²", "M4")],
        "a) surface area of cones", "L1"),
    mcq("P1", P, "A closed pyramid has a square base of side 6 cm. Its vertical height is 4 cm and each triangular face has a height of 5 cm. What is its total surface area?",
        [("84 cm²", "M1"), ("132 cm²", "M2"), ("60 cm²", "M2"), ("96 cm²", None)],
        "a) surface area of pyramids from the net", "L2"),
    mcq("P2", P, "A pyramid has a rectangular base 8 cm by 6 cm. The faces on the 8 cm edges have height 5 cm; the faces on the 6 cm edges have height 5.7 cm. Which working gives the area of the four triangular faces?",
        [("2 × ½ × 8 × 5 + 2 × ½ × 6 × 5.7", None), ("4 × ½ × 8 × 5", "M3"),
         ("2 × ½ × 8 × 5.7 + 2 × ½ × 6 × 5", "M3"), ("2 × ½ × 8 × 5 + 2 × ½ × 6 × 5.7 + 8 × 6", "M2")],
        "a) surface area of pyramids (rectangular base)", "L3"),
    # ---- Section 2: spheres and hemispheres (L4, L5)
    mcq("B1", P, "A ball has a diameter of 14 cm. What is its surface area?   " + PI,
        [("616 cm²", None), ("154 cm²", "calc"), ("2 464 cm²", "M4"), ("1 437⅓ cm³", "M8")],
        "b) surface area of a sphere", "L4"),
    mcq("H1", P, "A solid hemisphere has radius 7 cm. What is its total surface area, flat face included?   " + PI,
        [("308 cm²", "M5"), ("616 cm²", "M5"), ("1 848 cm²", "M4"), ("462 cm²", None)],
        "b) surface area of a hemisphere", "L5"),
    # ---- Section 3: frustums (L6 to L8)
    mcq("F1", P, "An open-top bucket is a frustum of a cone. The top radius is 14 cm, the bottom radius is 7 cm, the vertical height is 24 cm and the slant height is 25 cm. What is the area of its outside surface (the curved side and the bottom)?   " + PI,
        [("1 738 cm²", "M1"), ("1 804 cm²", None), ("2 420 cm²", "M2"), ("2 266 cm²", "M6")],
        "c) surface area of frustums of cones", "L6"),
    mcq("F2", P, "A closed box is a frustum of a square pyramid. The top is 4 cm square, the bottom is 10 cm square, each trapezium face has height 5 cm and the vertical height is 4 cm. Which working gives its total surface area?",
        [("4 × ½ × (4 + 10) × 5", "M2"), ("π × (2 + 5) × 5 + π × 2² + π × 5²", "M7"),
         ("4 × ½ × (4 + 10) × 5 + 4² + 10²", None), ("4 × ½ × (4 + 10) × 4 + 4² + 10²", "M1")],
        "c) surface area of frustums of pyramids", "L7, L8"),
    # ---- Section 4: using surface area (L9, L10)
    mcq("A1", P, "A grain-store cover in Kitui is a cone with no base. Its radius is 0.7 m, its vertical height 2.4 m and its slant height 2.5 m. What area of canvas does it need?   " + PI,
        [("5.28 m²", "M1"), ("7.04 m²", "M2"), ("5.5 m²", None), ("11 m²", "M4")],
        "d) apply surface area of cones in real life", "L10"),
    mcq("U1", P, "In Kakamega, a group measures a ball’s diameter in three directions: 13.8 cm, 14.2 cm and 14.0 cm. They use 4πr² with r = 7 cm. Which is best?",
        [("It is an estimate: a real ball is not a perfect sphere", None), ("Say the area is exact, because the formula is exact", "M9"),
         ("Two of the readings must be mistakes, as a ball has one diameter", "M9"), ("Use 4πd², because they measured the diameter", "M4")],
        "d) apply surface area in real life (measurement limits)", "L9"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="The total surface area of a closed cone is greater than its curved surface area.", ans="Always", wrong="M2",
         outcome="Understanding check (a)", lessons="L1"),
    dict(code="S2", kind="asn", paper=P, stem="The height of a triangular face of a pyramid is equal to the vertical height of the pyramid.", ans="Never", wrong="M1",
         outcome="Understanding check (a)", lessons="L2"),
    dict(code="S3", kind="asn", paper=P, stem="The four triangular faces of a pyramid with a rectangular base (a square counts as a rectangle) have the same area.", ans="Sometimes", wrong="M3",
         outcome="Understanding check (a)", lessons="L3"),
    # ---- Section 6: who is right (the unit phenomenon)
    mcq("W1", P, "Who is right?",
        [("Achieng", "M1"), ("Kiprotich", None), ("Both of them", "M1"), ("Neither of them", "calc")], "a), d) slant height, not vertical height (the unit phenomenon)", "L1"),
    dict(code="W2", kind="w2", paper=P, outcome="a), d) slant height, not vertical height (the unit phenomenon)", lessons="L1, L11"),
]
SECTIONS_ESS = [("Cones and Pyramids", ["T1", "N1", "C1", "P1", "P2"]), ("Spheres and Hemispheres", ["B1", "H1"]),
                ("Frustums", ["F1", "F2"]), ("Using Surface Area", ["A1", "U1"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"N1": [6, 8, 10, 12], "C1": [60, 65, 90, 130], "P1": [84, 132, 60, 96], "B1": [616, 154, 2464, F(4312, 3)],
       "H1": [308, 616, 1848, 462], "F1": [1738, 1804, 2420, 2266], "A1": [5.28, 7.04, 5.5, 11]}
PI7 = F(22, 7)


def extra():
    errs = []
    for a, b, c in [(3, 4, 5), (5, 12, 13), (6, 8, 10), (7, 24, 25)]:
        if a * a + b * b != c * c: errs.append(f"triple {a},{b},{c}")
    chk = [
        # N1: r 6, h 8 -> slant 10 (sector radius); diameter 12
        (F(6 * 6 + 8 * 8), F(100)),
        # C1: pi coefficients: r l = 5 x 13 = 65; r h = 60; + r^2 = 90; d l = 130
        (5 * 13, 65), (5 * 12, 60), (5 * 13 + 25, 90), (10 * 13, 130),
        # P1: base 6, face 5, vertical 4 (3-4-5): lateral 60, base 36
        (4 * F(1, 2) * 6 * 5 + 36, 96), (4 * F(1, 2) * 6 * 5, 60), (4 * F(1, 2) * 6 * 5 + 72, 132), (4 * F(1, 2) * 6 * 4 + 36, 84),
        # B1: d 14, r 7
        (4 * PI7 * 49, 616), (PI7 * 49, 154), (4 * PI7 * 196, 2464), (F(4, 3) * PI7 * 343, F(4312, 3)),
        # H1: r 7
        (3 * PI7 * 49, 462), (2 * PI7 * 49, 308), (4 * PI7 * 49, 616), (3 * PI7 * 196, 1848),
        # F1: R 14, r 7, vertical 24, slant 25 (R - r = 7: 7-24-25)
        (PI7 * 21 * 25 + PI7 * 49, 1804), (PI7 * 21 * 24 + PI7 * 49, 1738), (PI7 * 21 * 25 + PI7 * 49 + PI7 * 196, 2420), (PI7 * 21 * 25 + PI7 * 196, 2266),
        # F2: top 4, bottom 10, face 5, vertical 4 (half difference 3: 3-4-5)
        (4 * F(1, 2) * 14 * 5 + 16 + 100, 256), (F(10 - 4, 2) ** 2 + 4 ** 2, 25),
        # A1: r 0.7, h 2.4, l 2.5
        (PI7 * F(7, 10) * F(25, 10), F(55, 10)), (PI7 * F(7, 10) * F(24, 10), F(528, 100)),
        (PI7 * F(7, 10) * F(25, 10) + PI7 * F(49, 100), F(704, 100)), (PI7 * F(14, 10) * F(25, 10), 11),
        (F(7, 10) ** 2 + F(24, 10) ** 2, F(25, 10) ** 2),
        # W1: r 3, h 4, l 5: 15 pi (key), 12 pi (vertical height)
        (3 * 5, 15), (3 * 4, 12),
    ]
    for got, want in chk:
        if got != want: errs.append(f"key check {got} != {want}")
    # P2: half-widths 3 and 4 with vertical height 4: face heights 5 and sqrt 32 = 5.66 -> 5.7
    if round((4 ** 2 + 4 ** 2) ** 0.5, 1) != 5.7 or (4 ** 2 + 3 ** 2) != 25: errs.append("P2 face heights")
    # T1 ii: (2r)^2 = 4 r^2
    # S3 Sometimes: square base, all four equal; 8 by 6 base, faces 20 and 17.1
    if 2 * 8 * 5 / 2 == 2 * 6 * 5.7 / 2: errs.append("S3")
    # U1: mean diameter 14.0
    if F(138 + 142 + 140, 30) != 14: errs.append("U1")
    return errs


spec = dict(
    MODULE="essmath_2_6", UNIT_ID=UID, TITLE_SUB="Surface Area of Solids", SS_NUM="2.6", SS_FOLDER="SS2.6_Surface_Area_of_Solids",
    OUT_NAME="Essential_Mathematics_Surface_Area_of_Solids_v3", PFX="Essential_Mathematics_Surface_Area_of_Solids_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Surface Area of Solids · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A paper cup is a cone with no lid. Its radius is 3 cm and its vertical height is 4 cm. Two learners found the area of paper in the cup (answers in terms of π).",
            heads=("Achieng’s working", "Kiprotich’s working"),
            rows=(["Area = π × r × height", "= π × 3 × 4", "= 12π cm²"],
                  ["Slant height = 5 cm (3, 4, 5)", "Area = π × 3 × 5", "= 15π cm²"])),
    NOT_TESTED=["Not tested on this paper: drawing and making the nets and models (Lessons 1, 2 and 8), measuring a real ball (Lesson 9) and the material-allowance plan (Lesson 10). Check these in the learners’ records.",
                "No calculator (EM solids rule, set for this unit): π = 22/7 is printed where a value is needed, with radii that are multiples of 7; otherwise answers stay in terms of π. Slant and face heights come from 3-4-5, 5-12-13, 6-8-10 and 7-24-25 triangles. There are no diagrams: every solid is described in words. Learners may sketch on the back of the answer sheet."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 60π in C1 means the vertical height was used for the slant height).",
                 "“Which working…?” (P2, F2) shows whether a learner lists the right faces, without the arithmetic.",
                 "True / False (T1) checks four facts: slant height, radius and diameter, the two face heights of a rectangular pyramid, and volume against area.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer. It uses the unit phenomenon (the vertical height used as the slant height).",
                 "The real-life questions use a grain-store cover in Kitui (A1) and a ball measured by a group in Kakamega (U1)."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.6 Surface Area of Solids, as printed in the unit data (UNIT.learningOutcomes): a) determine the surface area of cones and pyramids from the nets, b) calculate the surface area of a sphere and a hemisphere, c) determine the surface area of frustums of cones and pyramids, d) apply the surface area of cones, pyramids and frustums in real life situations, e) appreciate the application of surface area of solids (attitude, not scored). Lesson numbers are the lessons of the 12-lesson unit essmath_2_6. Lesson 12 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Cones and Pyramids", "Whether learners use the slant height (not the vertical height), use the radius, count the base once, and give a rectangular pyramid two face heights.",
            "The vertical height used for the slant (M1); the base left out, counted twice or added to a curved area (M2); one face height for all four faces, or the heights swapped (M3); the diameter used for the radius (M4).",
            "Lessons 1 to 3: draw the right-angled triangle inside the cone or pyramid (vertical height, radius or half-width, slant). Ask: “Which side of this triangle lies on the surface?” List every face before adding."),
           ("Section 2: Spheres and Hemispheres", "Whether learners use the radius in 4πr² and know a closed hemisphere is 2πr² + πr² = 3πr².",
            "The diameter used (M4); the curved part only, or a whole sphere, for a closed hemisphere (M5); a volume answer in cm³ (M8).",
            "Lessons 4 and 5: ask: “What is the radius? Which surfaces does this object have: curved, flat, or both?” Write the face list, then the formula."),
           ("Section 3: Frustums", "Whether learners use the slant height, leave out only the open end, and use trapezia (not circles) for a pyramid frustum.",
            "The vertical height used (M1); both ends added to an open-top bucket (M2); the small bottom left out instead of the open top (M6); a cone formula for a square frustum (M7).",
            "Lessons 6 and 7: hold up a bucket. Ask: “Which end is open? Which end holds the water?” For the box, count four trapezia, a top and a bottom."),
           ("Section 4: Using Surface Area", "Whether learners pick the slant height and the right faces in a real object, and know a real ball is not a perfect sphere.",
            "The vertical height or the floor added (M1, M2); the diameter used (M4); the area treated as exact (M9).",
            "Lessons 9 and 10: ask: “Does the cover have a floor? Would three careful people measure exactly the same diameter?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Always”, S2 is “Never” and S3 is “Sometimes”.",
            "S1: learners who say “Sometimes” or “Never” forget the base (M2). S2: learners who say “Always” or “Sometimes” take the vertical height as the face height (M1). S3: learners who say “Always” or “Never” fix the face heights without the base (M3).",
            "Ask: “Can you find a case that breaks the rule?” (a square base for S3)."),
           ("Who Is Right?", "Whether learners use the slant height for a cone’s curved surface.",
            "Learners who choose Achieng or “Both” use the vertical height (M1), the error of the unit phenomenon.",
            "Lesson 1: roll a paper sector into a cone. Ask: “Which length runs along the paper from the tip to the rim? Is it the height of the cup?”")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Cones and Pyramids, Spheres and Hemispheres, Frustums; 12 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Cones and Pyramids, Spheres and Hemispheres, Frustums (12 lines)", 12)],
    W2_RUBRIC=["1 point: says Achieng used the vertical height (4 cm), but the curved surface needs the slant height.",
               "1 point: gives the reason: the slant height runs along the paper from the tip to the rim; from 3, 4, 5 it is 5 cm, so the area is π × 3 × 5 = 15π cm².",
               "1 point: shows a check, e.g. a sketch of the right-angled triangle (radius 3, height 4, slant 5), or noting that the slant must be longer than the height, so the area must be more than 12π."],
    W2_NOTE="A learner who chose Achieng or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (surface area of cone, pyramid with a square or rectangular base, sphere, frustum; applications) and UNIT.learningOutcomes. The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.6 lists the surface area of cones, pyramids (square or rectangular base), spheres, hemispheres and frustums, and their applications. The paper has no calculator, so π = 22/7 is printed with radii that are multiples of 7, or the answer stays in terms of π. Coverage below.",
    BL_COVER_ROWS=[
        ["a) determine the surface area of cones and pyramids from the nets", "L1 to L3", "Yes (the net is described, not drawn)", "T1 i, T1 iii, N1, C1, P1, P2, S1, S2, S3, W1, W2"],
        ["b) calculate the surface area of a sphere and a hemisphere", "L4, L5", "Yes", "T1 ii, B1, H1"],
        ["c) determine the surface area of frustums of cones and pyramids", "L6 to L8", "Yes", "F1, F2"],
        ["d) apply the surface area of cones, pyramids and frustums in real life situations", "L9 to L11", "Yes", "T1 iv, A1, U1"],
        ["e) appreciate the application of surface area of solids (attitude)", "L10", "Not scored", "none"]],
    BL_SECTIONS="Cones and Pyramids (the True/False set T1, N1, C1, P1, P2 with “Which working…?”), Spheres and Hemispheres (B1, H1), Frustums (F1, F2 with “Which working…?”), Using Surface Area (A1, U1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (P2, F2), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No diagrams (EM geometry rule 4, scaling note). Every solid is described in words (base, radius, vertical height, slant or face height, which ends are open; a cone, a pyramid, a ball, a hemisphere, a bucket, a box, a cover). Black and white only; no colour-dependent item. Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision) and the EM SOLIDS RULE (set for this unit): no calculators and no tables. π = 22/7 is printed where a value is needed (B1, H1, F1, A1), and every radius there is a multiple of 7 (7, 14, 0.7); otherwise the answer stays in terms of π (C1, W1). Slant and face heights come from printed Pythagorean triples (3-4-5, 5-12-13, 6-8-10, 7-24-25). P2’s second face height (√32 ≈ 5.7 cm) is printed rounded and P2 is a “which working” item, so no square root is taken.",
    BL_NOTATION="Notation: π, r for a radius, cm² and m² for areas (cm³ appears only as a wrong option), the true minus sign, × for multiplication, ½ for one half, a space as the thousands separator (1 804). Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (12 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and the summary-table prompts: M1 (Lessons 1, 2, 6 and 7 and the unit phenomenon: vertical height 4 used for slant 5), M2 (Lessons 2, 6 and 8 and the unit phenomenon: base counted once; both end faces added to an open-top bucket), M3 (Lesson 3: are all faces on a rectangular base congruent?), M4 (Lesson 4: can the diameter replace the radius in 4πr²?), M5 (Lesson 5: is 3πr² the curved surface alone?), M6 (Lesson 6: does an open-top bucket omit the smaller bottom disk?), M7 (Lesson 7: does a cone formula fit every tapered container?), M8 (Lessons 4 and 10: area and volume units; does a 1/3 volume ratio force a 1/3 area ratio?), M9 (Lesson 9: does one rough diameter give an exact physical surface area?).",
    BL_REAL_LIFE="Real-life items: A1 (a grain-store cover in Kitui), U1 (a ball measured by a group in Kakamega; Lesson 9), F1 (an open-top bucket; the unit phenomenon), F2 (a box), W1 (a paper cup). All numbers invented.",
    BL_PROBLEMS=[
        "1. The lessons use a calculator and round to 2 decimal places (Lesson 12). The paper uses neither: the EM solids rule keeps every calculation exact with π = 22/7 or in terms of π.",
        "2. The lessons rely on companion cards SF1 to SF12 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “verticalheight4can replace slant5”). Readable, but should be cleaned before teachers use it. Not changed here.",
        "4. P2 prints one rounded face height (5.7 cm, from √32 = 5.66); the item is “which working”, so the rounding is not tested.",
        "5. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): right cones and right pyramids with the apex above the centre of the base, as in the lessons; frustums are cut parallel to the base.",
        "ASSUMPTION: an open-top bucket has its wider end open (the unit phenomenon and Lesson 6), so its outside surface is the curved side and the smaller bottom disk.",
        "ASSUMPTION: F2’s box is closed (both squares counted); F2 gives the vertical height only so that using it can be coded (M1).",
        "ASSUMPTION: A1’s cover has no base (it sits over the grain); seams and waste are not counted (Lesson 10 keeps the allowance separate)."],
    BL_INVENTED=[
        ["T1", "four statements", "i T (slant height, M1). ii T ((2r)² = 4r², M4). iii F (two face heights, M3). iv F (volume ratio is not an area ratio, M8). Keys T T F F."],
        ["N1", "r 6, vertical 8", "10 cm, the slant height (key). 8 cm (vertical height, M1); 12 cm (diameter, M4); 6 cm (base radius, slip)."],
        ["C1", "r 5, vertical 12, slant 13", "65π (key). 60π (vertical height, M1); 90π (base added, M2); 130π (diameter, M4)."],
        ["P1", "base 6, face 5, vertical 4", "96 cm² (key: 60 + 36). 84 (vertical height, M1); 60 (no base, M2); 132 (base twice, M2)."],
        ["P2", "base 8 by 6; face heights 5 and 5.7", "2 × ½ × 8 × 5 + 2 × ½ × 6 × 5.7 (key). One height for all (M3); heights swapped (M3); the base added to the triangles (M2)."],
        ["B1", "d 14, π = 22/7", "616 cm² (key). 2 464 (diameter, M4); 154 (one circle, slip); 1 437⅓ cm³ (volume, M8)."],
        ["H1", "r 7, closed", "462 cm² (key: 3πr²). 308 (curved only, M5); 616 (whole sphere, M5); 1 848 (diameter, M4)."],
        ["F1", "R 14, r 7, vertical 24, slant 25, open top", "1 804 cm² (key: 1 650 + 154). 1 738 (vertical height, M1); 2 420 (both ends, M2); 2 266 (top kept, bottom left out, M6)."],
        ["F2", "top 4, bottom 10, face 5, vertical 4", "4 trapezia + 16 + 100 (key, 256 cm²). Lateral only (M2); circle formula (M7); vertical height (M1)."],
        ["A1", "r 0.7, vertical 2.4, slant 2.5", "5.5 m² (key). 5.28 (vertical height, M1); 7.04 (base added, M2); 11 (diameter, M4)."],
        ["U1", "13.8, 14.2, 14.0 cm", "The area is an estimate (key). Exact (M9); two readings are mistakes (M9); 4πd² (M4)."],
        ["S1 to S3", "closed cone; face height; rectangular base", "S1 Always (the base adds area). S2 Never (the face height is the slant side of a right-angled triangle with the vertical height as one leg). S3 Sometimes (only when the base is a square)."],
        ["W1, W2", "paper cup r 3, vertical 4", "Kiprotich is right: slant 5, area 15π cm². Achieng uses the vertical height (M1)."]],
    BL_JUDGE=[
        "The EM solids rule: is it right to keep every value exact with π = 22/7 or in terms of π, with the lessons’ 2-decimal rounding left to the lessons?",
        "F1 needs 22/7 × 21 × 25 by hand. Is that fair for Essential learners in 30 minutes?",
        "P2 and F2 are “which working” items. Do they test the face lists well enough without a computed answer?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7, 9 and 10 (Lesson 9 through U1; Lesson 10 through T1 iv and A1). Lessons 8 and 11 are reached only through the face-list ideas (M2, M6) and the claim audit in W1. NOT reached: the model making of Lessons 1, 2 and 8 (not testable on paper) and Lesson 12 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to handle solids on a no-calculator paper; this set uses the EM solids rule (π = 22/7 with radii that are multiples of 7, Pythagorean triples) printed in the module docstring and the scaling note."],
)

if __name__ == "__main__":
    S1.run_single(spec)
