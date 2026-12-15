#!/usr/bin/env python3
"""Mathematics_Surface_Area_and_Volume_of_Solids_v3 (module math_2_7, unit ARES-U-Q347E62V): items and texts. Engine: prepost_v3_maths_engine.py.
Run: source venv/bin/activate; python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_7.py   (from repo root)"""
import sys, math; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from fractions import Fraction as Fr
import prepost_v3_maths_engine as E
from prepost_v3_maths_engine import mcq

LESSONS = [
    (1, "ARES-L-0E7JQF2A", "Anchoring Phenomenon & Surface Area of Prisms: Same Metal, Different Grain"),
    (2, "ARES-L-9HK9FS7E", "Surface Area of Pyramids: Slant Height, Vertical Height and Roof Cover"),
    (3, "ARES-L-5KJVGH0P", "Surface Area of Cones and Frustums: From Sector Nets to Turkana Water Tanks"),
    (4, "ARES-L-Z4VWSZM7", "Surface Area of Spheres and Composite Solids: Wrapping the Football, Decomposing the Container"),
    (5, "ARES-L-HGNXABPS", "Volume of Prisms and Pyramids: How Much Maize Can the Box Hold?"),
    (6, "ARES-L-HZHJ85SS", "Volume of Cones, Frustums and Spheres: Resolving Why the Drum Holds More Maize"),
    (7, "ARES-L-3KK1VTJS", "Composite Solids: Volume, Surface Area & Real-Life Applications"),
    (8, "ARES-L-0SS9KXQ8", "Project Presentations, Model Building & Unit Consolidation: Why the Drum Holds More Than the Box"),
]
CODES = [
    ("M1", "Confuses surface area with volume: thinks equal surface area means equal volume, or uses a volume for the covering (or the reverse).", "Understanding"),
    ("M2", "Uses the slant height where the vertical height is needed (volume), or the vertical height where the slant height is needed (surface area).", "Pyramids, cones"),
    ("M3", "Gets the ⅓ wrong: leaves it out for a cone or a pyramid, or uses it for a prism.", "Volume"),
    ("M4", "Gets a formula wrong by the powers: πr² for the surface of a sphere, r not squared in a cone, 4πr³ for the volume of a sphere.", "Formulas"),
    ("M5", "Uses the diameter as the radius.", "All"),
    ("M6", "Gets a composite solid or a frustum wrong: counts the joined face, leaves a part out, or adds when a part should be taken away.", "Composite solids, frustums"),
    ("M7", "Gets the faces wrong: leaves out the base, counts only one of each pair of faces, or adds a base to a roof that has none.", "Surface area (Core)"),
    ("M8", "Gets a capacity or percentage conversion wrong: 1 m³ is 1 000 litres, 1 000 cm³ is 1 litre; or takes the wrong share of the capacity.", "Capacity"),
    ("M9", "Gets the curved surface of a cone wrong: 2πrl, πr²l, or the base area.", "Surface area (Core)"),
    ("calc", "An arithmetic slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Surface area (Core)
    mcq("SA1", "core", "A closed rectangular box measures 6 cm by 4 cm by 3 cm. What is its total surface area?",
        [("72 cm²", "M1"), ("108 cm²", None), ("54 cm²", "M7"), ("216 cm²", "M7")], "a) surface area of prisms", "L1"),
    mcq("SA2", "core", "A pyramid-shaped roof has a square base of side 10 m. Its vertical height is 12 m and its slant height is 13 m. How much iron sheet covers the four sloping faces?",
        [("240 m²", "M2"), ("360 m²", "M7"), ("260 m²", None), ("130 m²", "calc")], "a) surface area of pyramids (real life)", "L2"),
    mcq("SA3", "core", "Take π = 22/7. A cone has base radius 7 cm and slant height 10 cm. What is its curved surface area?",
        [("440 cm²", "M9"), ("1 540 cm²", "M9"), ("154 cm²", "M9"), ("220 cm²", None)], "a) surface area of cones", "L3"),
    mcq("SA4", "core", "Take π = 22/7. A football is a sphere of radius 7 cm. What is its surface area?",
        [("616 cm²", None), ("154 cm²", "M4"), ("308 cm²", "M4"), ("2 464 cm²", "M5")], "a) surface area of spheres", "L4"),
    mcq("SA5", "core", "Take π = 22/7. A container is a cylinder of radius 7 cm and height 8 cm with a hemisphere of the same radius joined on top. The base is closed. What is the outer surface area of the whole container?",
        [("968 cm²", "M6"), ("506 cm²", "M6"), ("660 cm²", "M6"), ("814 cm²", None)], "b) surface area of composite solids", "L4"),
    # ---- Volume and capacity
    mcq("V1", "both", "Take π = 22/7. A cone has a base radius of 7 cm and a vertical height of 9 cm. What is its volume?",
        [("1 386 cm³", "M3"), ("462 cm³", None), ("1 848 cm³", "M5"), ("154 cm³", "calc")], "c) volume of cones", "L6"),
    mcq("V2", "both", "A square-based pyramid has a base of side 12 m, a vertical height of 8 m and a slant height of 10 m. What is its volume?",
        [("1 152 m³", "M3"), ("480 m³", "M2"), ("384 m³", None), ("96 m³", "calc")], "c) volume of pyramids", "L5"),
    mcq("V3", "both", "A rectangular tank has a volume of 2.4 m³. How many litres of water can it hold when it is full?",
        [("240", "M8"), ("24 000", "M8"), ("2 400", None), ("2.4", "M8")], "c), e) volume and capacity in real life", "L5–L7"),
    mcq("V4", "both", "A cone has base radius 3 cm, vertical height 4 cm and slant height 5 cm. Which working gives its volume?",
        [("⅓ × π × 3² × 4", None), ("⅓ × π × 3² × 5", "M2"), ("π × 3² × 4", "M3"), ("⅓ × π × 3 × 4", "M4")], "c) volume of cones", "L6"),
    mcq("V5", "both", "A cone of height 12 cm and base radius 6 cm has a small cone of height 4 cm and base radius 2 cm cut off its top, leaving a frustum. Which working gives the volume of the frustum?",
        [("⅓π(6²)(12) − ⅓π(2²)(4)", None), ("⅓π(6²)(12) + ⅓π(2²)(4)", "M6"), ("⅓π(6² − 2²)(12 − 4)", "M6"), ("⅓π(6 − 2)²(12 − 4)", "M6")], "c) volume of frustums", "L6"),
    mcq("SV1", "core", "A sphere has a radius of 6 cm. What is its volume? Leave your answer in terms of π.",
        [("144π cm³", "M1"), ("288π cm³", None), ("864π cm³", "M4"), ("48π cm³", "M4")], "c) volume of spheres", "L6"),
    mcq("CV1", "core", "Take π = 22/7. A solid is a cylinder of radius 7 cm and height 10 cm with a cone of the same radius and height 6 cm on top. What is its volume?",
        [("2 464 cm³", "M3"), ("1 232 cm³", "M6"), ("1 848 cm³", None), ("1 540 cm³", "M6")], "d) volume of composite solids", "L7"),
    mcq("E1", "ess", "A cone-shaped tank has a volume of 3 000 litres. It is filled to 80% of its volume. How many litres of water does it hold?",
        [("600", "M8"), ("2 400", None), ("3 750", "M8"), ("3 000", "M8")], "e) capacity and usable fill", "L6–L7"),
    mcq("E2", "ess", "A pyramid and a prism have the same base and the same vertical height. The prism holds 90 litres. How many litres does the pyramid hold?",
        [("270", "M3"), ("90", "M3"), ("10", "calc"), ("30", None)], "c) volume of pyramids and prisms", "L5"),
    mcq("E3", "ess", "Take π = 22/7. A cone-shaped container has a base radius of 7 cm and a vertical height of 15 cm. What is its capacity in cm³?",
        [("2 310", "M3"), ("770", None), ("3 080", "M5"), ("154", "calc")], "c) volume and capacity of cones", "L6"),
    mcq("E4", "ess", "A big cone has a volume of 270 cm³. A small cone of volume 10 cm³ is cut off its top. What is the volume of the frustum that is left?",
        [("260 cm³", None), ("280 cm³", "M6"), ("27 cm³", "M6"), ("2 700 cm³", "M6")], "c) volume of frustums", "L6"),
    dict(code="F1", kind="tf", paper="both", stem="Decide whether each statement is True or False.",
         lines=[("Surface area tells us how much space is inside a solid.", "F", "M1"),
                ("The vertical height of a cone is shorter than its slant height.", "T", "M2"),
                ("1 litre is equal to 1 000 cm³.", "T", "M8"),
                ("A pyramid has the same volume as a prism with the same base and the same vertical height.", "F", "M3")],
         outcome="a), c) surface area and volume", lessons="L1, L2, L5"),
    dict(code="S1", kind="asn", paper="both", stem="Two solids have the same surface area. They have the same volume.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (a, c)", lessons="L1, L5"),
    dict(code="S2", kind="asn", paper="both", stem="A cone holds one third of the amount that a cylinder with the same base and the same height holds.", ans="Always", wrong="M3",
         outcome="Understanding check (c)", lessons="L6"),
    dict(code="S3", kind="asn", paper="both", stem="The volume of a pyramid is found using its slant height.", ans="Never", wrong="M2",
         outcome="Understanding check (c)", lessons="L5"),
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", "M1"), ("Both of them", "M1"), ("Neither of them", "calc"), ("Otieno", None)], "a), c) surface area is not volume", "L1, L5"),
    dict(code="W2", kind="w2", paper="both", outcome="a), c) surface area is not volume", lessons="L1, L5"),
]
SECTIONS_CORE = [("Surface Area of Solids", ["SA1", "SA2", "SA3", "SA4", "SA5"]), ("Volume and Capacity of Solids", ["V1", "V2", "V3", "V4", "V5", "SV1", "CV1"]),
                 ("True or False?", ["F1"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Volume and Capacity of Solids", ["V1", "V2", "V3", "V4", "V5", "E1", "E2", "E3", "E4"]),
                ("True or False?", ["F1"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]

PI = Fr(22, 7)
def extra():
    errs = []
    assert 2 * (6 * 4 + 6 * 3 + 4 * 3) == 108 and 6 * 4 * 3 == 72 and 6 * 4 + 6 * 3 + 4 * 3 == 54 and 2 * 108 == 216                # SA1
    assert 4 * Fr(1, 2) * 10 * 13 == 260 and 4 * Fr(1, 2) * 10 * 12 == 240 and 260 + 100 == 360 and Fr(1, 2) * 10 * 13 * 2 == 130  # SA2 (12 vertical, 13 slant; slant^2 = 12^2 + 5^2)
    assert 12 ** 2 + 5 ** 2 == 13 ** 2
    assert PI * 7 * 10 == 220 and 2 * PI * 7 * 10 == 440 and PI * 49 * 10 == 1540 and PI * 49 == 154                                # SA3
    assert 4 * PI * 49 == 616 and PI * 49 == 154 and 2 * PI * 49 == 308 and 4 * PI * 14 ** 2 == 2464                                # SA4
    base, side, hemi = PI * 49, 2 * PI * 7 * 8, 2 * PI * 49                                                                         # SA5
    assert (base, side, hemi) == (154, 352, 308) and base + side + hemi == 814 and 814 + 154 == 968 and base + side == 506 and side + hemi == 660
    assert Fr(1, 3) * PI * 49 * 9 == 462 and PI * 49 * 9 == 1386 and Fr(1, 3) * PI * 14 ** 2 * 9 == 1848 and PI * 49 == 154        # V1
    assert Fr(1, 3) * 144 * 8 == 384 and 144 * 8 == 1152 and Fr(1, 3) * 144 * 10 == 480 and 12 * 8 == 96 and 6 ** 2 + 8 ** 2 == 10 ** 2   # V2 (half side 6, vertical 8, slant 10)
    assert 2.4 * 1000 == 2400 and 3 ** 2 + 4 ** 2 == 5 ** 2                                                                         # V3, V4 (3-4-5 cone)
    big = Fr(1, 3) * 36 * 12; small = Fr(1, 3) * 4 * 4                                                                              # V5 (times pi): 144 and 16/3
    assert big == 144 and small == Fr(16, 3) and Fr(2, 4) == Fr(6, 12)                                                              # similar cones: 2/4 = 6/12
    assert Fr(4, 3) * 6 ** 3 == 288 and 4 * 36 == 144 and 4 * 6 ** 3 == 864 and Fr(4, 3) * 36 == 48                                 # SV1 (times pi)
    cyl, cone = PI * 49 * 10, Fr(1, 3) * PI * 49 * 6
    assert (cyl, cone) == (1540, 308) and cyl + cone == 1848 and cyl - cone == 1232 and cyl + PI * 49 * 6 == 2464                    # CV1
    assert 3000 * 0.8 == 2400 and 3000 * 0.2 == 600 and 3000 / 0.8 == 3750                                                          # E1
    assert 90 / 3 == 30 and 90 * 3 == 270                                                                                           # E2
    assert Fr(1, 3) * PI * 49 * 15 == 770 and PI * 49 * 15 == 2310 and Fr(1, 3) * PI * 196 * 15 == 3080                              # E3
    assert 270 - 10 == 260 and 270 + 10 == 280 and 270 / 10 == 27                                                                   # E4
    # W1: both boxes have surface area 216 cm2; volumes 216 and 184 cm3
    assert 2 * (6 * 6 * 3) == 216 and 2 * (4 * 4 + 4 * 11.5 + 4 * 11.5) == 216 and 6 ** 3 == 216 and 4 * 4 * 11.5 == 184
    return errs

spec = dict(
    MODULE="math_2_7", UNIT_ID="ARES-U-Q347E62V", TITLE_SUB="Surface Area and Volume of Solids", SS_NUM="2.7", SS_FOLDER="SS2.7_Surface_Area_and_Volume_of_Solids", OUT_NAME="Mathematics_Surface_Area_and_Volume_of_Solids_v3",
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS,
    NUM={"SA1": [72, 108, 54, 216], "SA2": [240, 360, 260, 130], "SA3": [440, 1540, 154, 220], "SA4": [616, 154, 308, 2464], "SA5": [968, 506, 660, 814],
         "V1": [1386, 462, 1848, 154], "V2": [1152, 480, 384, 96], "V3": [240, 24000, 2400, 2.4], "SV1": [144, 288, 864, 48], "CV1": [2464, 1232, 1848, 1540],
         "E1": [600, 2400, 3750, 3000], "E2": [270, 90, 10, 30], "E3": [2310, 770, 3080, 154], "E4": [260, 280, 27, 2700]},
    EXTRA_VERIFY=extra,
    W1=dict(intro="Two boxes are made from the same amount of sheet metal, 216 cm². Box A is a cube of edge 6 cm. Box B is a closed box 4 cm by 4 cm by 11.5 cm. Two learners compare how much each box can hold.",
            heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["Both boxes use 216 cm² of sheet,", "so they hold the same amount."], ["Box A: 6 × 6 × 6 = 216 cm³", "Box B: 4 × 4 × 11.5 = 184 cm³", "They hold different amounts."])),
    ESS_NOTE="The Essential paper has no surface-area questions (the Essential unit is Volume and Capacity); it adds E1 (usable fill), E2 (pyramid and prism), E3 (a cone’s capacity) and E4 (a frustum as a difference of two cones).",
    NOT_TESTED=["Not tested on paper: making nets, filling models with sand or water, measuring, and the project and model-building tasks (Lessons 1, 5, 6 and 8). The value of π is given (22/7) wherever a number is needed; no calculator is needed.",
                "Every solid is described in words with its measurements, and a small sketch, not to scale, is printed with it (teacher reply r3 #8)."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example surface area read as volume, the slant height used for volume, or the ⅓ left out).",
                 "“Which working…?” (V4, V5) shows whether a learner sets up the volume correctly without needing to calculate.",
                 "True / False (F1, both papers) checks four statements about surface area, height, litres and pyramids.",
                 "Always / Sometimes / Never (Section on Core, same wording on Essential) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions (SA2 a roof, V3 and E1 tanks) use iron-sheet roofs and water tanks, as in the unit."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 2.7 (a to e). Lesson numbers are the lessons of the 8-lesson unit math_2_7. Lesson 8 (projects) has no question of its own (see the Build Log). Essential lesson numbers are not shown: the Essential Volume and Capacity unit (essmath_2_7, 12 lessons) is numbered differently; the Maths leads will add them.",
    NOTES=[("Surface Area of Solids (Core)", "Whether learners find the total surface area of a prism, the covered faces of a pyramid roof, the curved surface of a cone, the surface of a sphere, and a composite solid.",
            "Volume given for area (M1), the vertical height used for a slant face (M2), faces left out (M7), the wrong cone formula (M9), the sphere formula wrong (M4), the joined face counted (M6).", "Lessons 1 to 4: build the net and add the faces; mark the slant height on the net."),
           ("Volume and Capacity of Solids", "Whether learners use the right height and the ⅓ for cones and pyramids, build a frustum as a difference of two cones, convert cubic units to litres, and (Core) find the volume of a sphere and a composite solid.",
            "The ⅓ left out (M3), slant height used (M2), the diameter used as the radius (M5), a frustum as a sum (M6), 1 000 cm³ and 1 m³ conversions (M8).", "Lessons 5 to 7: pour sand from a cone into a cylinder of the same base and height; write the litres next to the cubic units."),
           ("True or False? and Always / Sometimes / Never", "Understanding behind the procedures. S1 is “Sometimes”, S2 is “Always”, S3 is “Never”.",
            "S1: learners who say “Always” think the same sheet of metal holds the same amount (M1). S3: the slant height used in volume (M2).", "Use the drum and the box: they use the same sheet but hold different amounts."),
           ("Who Is Right?", "Whether learners know that equal surface area does not mean equal volume, and can check by calculating.",
            "Learners who choose Wanjiru or “Both” confuse the covering with the space inside (M1).", "Lesson 1 and Lesson 5: compare the sheet used with the maize held.")],
    LEVEL_TEXT="Give each learner a level for the Surface Area section (Core), the Volume and Capacity section and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Surface Area of Solids, Core", 5), ("Volume and Capacity, Core", 7), ("Volume and Capacity, Essential", 9)],
    W2_RUBRIC=["1 point: says Wanjiru thinks that equal surface area means equal volume (she confused the sheet used with the space inside).",
               "1 point: gives the reason: surface area is the amount of material that covers a solid, but volume is the space inside it; they measure different things.",
               "1 point: shows a check by calculating the volumes: 6 × 6 × 6 = 216 cm³ and 4 × 4 × 11.5 = 184 cm³, which are different."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["Essential unit", "generators/data/essmath_2_7_data.js (Essential Mathematics Volume and Capacity, 12 lessons, ARES-U-8PZ18J0K, a Codex evaluation copy). Read only, used to set the Essential scope (volume and capacity of cones, pyramids and frustums, usable fill). It has no surface area and no sphere. Its lessons are not mapped one by one (Section 5)."]],
    BL_COVER_INTRO="KICD 2.7 outcomes a) to e) are quoted from the unit data. π is given as 22/7 (as the unit does) so that no calculator is needed; surds and decimals of π are avoided, except in SV1 where the answer is left in terms of π.",
    BL_COVER_ROWS=[
        ["a) surface area of prisms, pyramids, cones, frustums and spheres", "L1–L4", "Yes (Core): prism, pyramid roof, cone, sphere. The surface area of a frustum is not tested (it needs π(R + r)l with slant lengths)", "SA1–SA4, F1, S1, W1"],
        ["b) surface area of composite solids", "L4, L7", "Yes (Core): cylinder with hemisphere", "SA5"],
        ["c) volume of prisms, pyramids, cones, frustums and spheres", "L5, L6", "Yes: pyramid, cone, frustum (working and difference), sphere (Core); prisms by statements", "V1, V2, V4, V5, SV1, E2–E4, F1, S2, S3"],
        ["d) volume of composite solids", "L7", "Yes (Core): cylinder with a cone", "CV1"],
        ["e) use of surface area and volume in real life", "L1–L8", "Yes: roof sheet, tank capacity, usable fill", "SA2, V3, E1"]],
    BL_SECTIONS="Surface Area of Solids (Core only), Volume and Capacity of Solids (diagnostic multiple choice, including “Which working…?” V4 and V5), True or False, Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_CODES_NOTE="M1 from Lessons 1, 5, 6 (surface area and volume confusion, the unit’s main idea); M2 from Lessons 2, 3, 6 (slant and vertical height); M3 from Lesson 5 and 6; M4 and M5 from the formulas of Lesson 4 and 6 (the diameter is not named in the unit); M6 from Lesson 4 (the hidden joined face) and Lesson 6 (frustum as a difference); M7 from Lessons 1 and 2; M8 from Lesson 7 (litres); M9 from Lesson 3 (“forgot π or unit”, the curved surface).",
    BL_TF_NOTE="a True/False set (F1), ",
    BL_REAL_LIFE="Real-life items: SA2 (an iron-sheet roof), V3 and E1 (tanks), W1 (the two containers). A real-life item is not forced elsewhere.",
    BL_PROBLEMS=[
        "1. The unit uses π = 22/7 throughout; test items state “Take π = 22/7” (SA3 to SA5, V1, CV1, E3).",
        "2. Lesson 7 composite surface areas (94.38 m², 116.16 m²) and volumes (74.844 m³) use decimals that need a calculator; the test uses 22/7 and whole numbers.",
        "3. Lesson 6 says the frustum (Turkana tank) volume 11.319 m³ needs a calculator; the test asks only the working (V5) or the difference of two volumes (E4).",
        "4. The frustum surface area π(R + r)l (Lesson 3) is not tested: it needs a slant length that does not come out in whole numbers without a diagram.",
        "5. Lesson 8’s sphere question (a sphere made from the same sheet) needs a square root and π; not tested.",
        "6. The tank in Lesson 7 states capacity in litres from m³; V3 uses the same conversion."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: the Essential unit (essmath_2_7) is Volume and Capacity of cones, pyramids and frustums, with usable fill; it has no surface area, sphere or composite solids. The Essential paper keeps the shared volume and capacity items (V1 to V5), F1, the always/sometimes/never set and the surface-area-versus-volume item W1, and adds E1 to E4. It drops the five surface-area items, SV1 and CV1. W1 and S1 use surface area as given data and as an idea (the sheet used), which the Essential unit does touch (“Does exterior volume equal usable capacity?”), but the leads must confirm that Essential learners meet the idea of surface area at all, and the always/sometimes/never wording of S1.",
        "ASSUMPTION: π = 22/7 is given in the stem wherever a numerical value is needed (the unit does the same). The unit’s own answers (for example 902 cm² for the Lesson 4 container, 616 cm³ for the Lesson 6 cone) are not reused; the numbers here are new (r = 7 cm, h = 8 cm, 9 cm, 10 cm).",
        "ASSUMPTION: S1 “Two solids have the same surface area. They have the same volume.” is keyed Sometimes (two copies of the same solid do). Reworded 2026-12-10, and every Maths paper now prints the meaning of Always, Sometimes and Never, so “Never” should not be read as “not always”; the leads must confirm.",
        "ASSUMPTION: capacity: 1 m³ = 1 000 litres and 1 000 cm³ = 1 litre are recalled, not given."],
    BL_INVENTED=[
        ["SA1", "6 × 4 × 3 box", "2(24 + 18 + 12) = 108 cm². 72 (volume, M1), 54 (half, M7), 216 (twice, M7)."],
        ["SA2", "base 10, vertical 12, slant 13", "4 × ½ × 10 × 13 = 260 m². 240 (vertical, M2), 360 (adds the 100 m² base, M7), 130 (two faces)."],
        ["SA3", "r 7, l 10", "πrl = 22/7 × 7 × 10 = 220. 440 (2πrl), 1 540 (πr²l), 154 (base, M9)."],
        ["SA4", "sphere r 7", "4πr² = 616. 154 (πr²) and 308 (2πr², M4), 2 464 (r = 14, M5)."],
        ["SA5", "cylinder r 7, h 8 and hemisphere", "154 (base) + 352 (side) + 308 (hemisphere) = 814. 968 (joined face added), 506 (no hemisphere), 660 (no base) (M6)."],
        ["V1", "cone r 7, h 9", "⅓ × 154 × 9 = 462. 1 386 (no ⅓, M3), 1 848 (r = 14, M5), 154 (calc)."],
        ["V2", "pyramid 12, 8, slant 10", "⅓ × 144 × 8 = 384. 1 152 (no ⅓), 480 (slant, M2). Slant 10 from half-base 6 and height 8."],
        ["V3", "2.4 m³", "2 400 litres. 240, 24 000, 2.4 (M8)."],
        ["V4", "cone 3, 4, 5", "⅓π3²·4. Slant (M2), no ⅓ (M3), r not squared (M4). Not evaluated."],
        ["V5", "cone 12 and 6, small cone 4 and 2", "Big minus small. Plus, or differences of radius and height (M6). Similar cones: 2/4 = 6/12."],
        ["SV1", "sphere r 6", "⅓·4·216 = 288π. 144π is the surface area (M1), 864π (M4), 48π (M4)."],
        ["CV1", "cylinder r 7, h 10 and cone h 6", "1 540 + 308 = 1 848. 2 464 (no ⅓), 1 232 (subtracts), 1 540 (cone left out)."],
        ["E1", "3 000 litres, 80%", "2 400. 600 (20%), 3 750 (÷ 0.8), 3 000 (all) (M8)."],
        ["E2", "prism 90 litres", "90 ÷ 3 = 30. 270, 90 (M3), 10 (calc)."],
        ["E3", "cone r 7, h 15", "⅓ × 154 × 15 = 770. 2 310 (no ⅓), 3 080 (r = 14), 154 (base)."],
        ["E4", "270 − 10", "260. 280 (+), 27 (÷), 2 700 (×) (M6)."],
        ["F1", "four statements", "i F, ii T, iii T, iv F. Keys F, T, T, F."],
        ["S1 to S3", "same surface; cone and cylinder; slant height", "S1 Sometimes; S2 Always; S3 Never."],
        ["W1, W2", "boxes 216 cm²", "Cube 6³ = 216; box 4 × 4 × 11.5 = 184, same sheet 2(36 × 3) = 216 and 2(16 + 46 + 46) = 216. Otieno is right."]],
    BL_JUDGE=[
        "Essential scope (Section 5): is surface area in the Essential course at all (W1, S1, F1 i)? Do Essential learners use π = 22/7 and the litre conversions? Is V5 (the frustum working) in scope?",
        "Size: the papers have 20 (Core) and 17 (Essential) circled lines because of the 85% rule; guide v0.4 proposes 9 to 12 and 6 to 9. Which should win? Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right? The Core paper has many calculations with 22/7.",
        "S1 (same surface area, same volume): is “Sometimes” the right key?",
        "Should π = 22/7 be given in the stem (as here) or recalled?",
        "The surface area of a frustum is not tested; the volume of a frustum is tested as a working (V5) and a difference (E4). Accept?",
        "W2: is the 3-point rubric easy to mark?",
        "Time check: take each paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached: Lesson 8 (projects and model building). Lesson 3 is reached by SA3 only. The frustum surface area (Lesson 3) is not tested.",
    BL_GUIDE_ISSUES=[
        "1. The 85% rule and the size proposal cannot both hold with a 3-point written item (needs at least 17 circled lines).",
        "2. The guide does not say whether π should be given; this build gives 22/7 as the unit does.",
        "3. The Essential unit (volume and capacity) has no surface area; the guide does not say how an Essential paper should treat a Core sub-strand that is only partly in the Essential course."],
)
if __name__ == "__main__":
    E.run_spec(spec)
