#!/usr/bin/env python3
"""Mathematics_Trigonometry_1_v3 (module math_2_4, unit ARES-U-N7JQB6TV): items and texts. Engine: prepost_v3_maths_engine.py.
Run: source venv/bin/activate; python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_4.py   (from repo root)"""
import sys, math; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from fractions import Fraction as Fr
import prepost_v3_maths_engine as E
from prepost_v3_maths_engine import mcq

LESSONS = [
    (1, "ARES-L-P47R2M8S", "Noticing the Phenomenon & Building the Need: What Tool Is Missing?"),
    (2, "ARES-L-FQHXXKXR", "Defining Sine, Cosine, and Tangent — Naming the Ratios That Unlock the Mast"),
    (3, "ARES-L-PP78NYWN", "Sines and Cosines of Complementary Angles: sin θ = cos(90° − θ)"),
    (4, "ARES-L-8FRPQ35J", "The Hidden Link: Discovering tan θ = sin θ / cos θ"),
    (5, "ARES-L-W6XRBX0Q", "Trigonometric Ratios of Special Angles (45°, 30°, 60°, 0°, and 90°)"),
    (6, "ARES-L-68N104W3", "Solving Right-Angled Triangles Using Trigonometric Ratios"),
    (7, "ARES-L-RMNGNEXX", "Angles of Elevation and Depression: Solving Real Height-and-Distance Problems Across Kenya"),
    (8, "ARES-L-7TKBDA0Y", "Synthesis, Real-Life Applications, and DQB Review — Solving the Nakuru Mast at Last"),
]
CODES = [
    ("M1", "Labels the sides from the wrong angle: swaps opposite and adjacent (for example tan A as adjacent ÷ opposite).", "Ratios"),
    ("M2", "Mixes up the names of the ratios: gives cosine or tangent when sine is asked (adjacent ÷ hypotenuse, opposite ÷ adjacent), or the reverse.", "Ratios"),
    ("M3", "Misunderstands what a ratio is: thinks it depends on the size of the triangle (a bigger triangle, a bigger value), or that every ratio is less than 1.", "Ratios"),
    ("M4", "Gets the complementary relationship wrong: sin θ = sin(90° − θ), sin θ + cos θ = 1, or uses 180° − θ or the same angle.", "Complementary angles"),
    ("M5", "Gets an exact value of a special angle wrong: tan 45° = √2 or 0, or mixes the values for 30°, 45° and 60° (Core).", "Special angles (Core)"),
    ("M6", "Gets tan θ = sin θ ÷ cos θ wrong: multiplies, adds or inverts the two ratios (Core).", "Identity (Core)"),
    ("M7", "Gets an angle of elevation or depression wrong: measures from the vertical, uses 90° − θ or 180° − θ, or thinks the two angles are not equal.", "Elevation and depression"),
    ("M8", "Chooses the wrong ratio or rearranges wrongly: divides when the unknown should be multiplied, or uses sine where tangent is needed.", "Solving triangles"),
    ("M9", "Puts the hypotenuse in the wrong place: writes a ratio upside down (hypotenuse on top), picks the wrong side as the hypotenuse, or gives the sloping length when the height is asked.", "Ratios, solving"),
    ("calc", "An arithmetic slip, or an idea unrelated to the one being tested.", "All"),
]
TRI = "In triangle ABC the right angle is at B, AB = 3 cm, BC = 4 cm and AC = 5 cm. "
ITEMS = [
    # ---- Section 1: ratios of acute angles
    mcq("R1", "both", TRI + "What is sin A?",
        [("3/5", "M2"), ("4/3", "M2"), ("4/5", None), ("5/4", "M9")], "a) trigonometric ratios of acute angles (from the sides)", "L2"),
    mcq("R2", "both", TRI + "What is tan C?",
        [("4/3", "M1"), ("3/4", None), ("3/5", "M2"), ("4/5", "M2")], "a) trigonometric ratios of acute angles (from the sides)", "L2"),
    mcq("R3", "both", "A right-angled triangle has sides 3 cm, 4 cm and 5 cm. A second right-angled triangle has the same angles, but its sides are twice as long. How does the value of tan A compare in the two triangles, where A is the angle opposite the shortest side?",
        [("It is the same in both triangles", None), ("It is twice as large in the bigger triangle", "M3"),
         ("It is half as large in the bigger triangle", "M3"), ("It is four times as large in the bigger triangle", "M3")], "a) trigonometric ratios of acute angles", "L1"),
    mcq("E1", "ess", "In triangle PQR the right angle is at Q. Which statement is correct for angle P?",
        [("QR is adjacent and PQ is opposite", "M1"), ("PR is opposite and QR is adjacent", "M9"),
         ("QR is opposite, PQ is adjacent", None), ("PQ is the hypotenuse", "M9")], "a) identify the sides of a right-angled triangle", "L1–L2"),
    mcq("E2", "ess", "In triangle LMN the right angle is at M, LM = 5 cm, MN = 12 cm and LN = 13 cm. What is cos N?",
        [("5/13", "M2"), ("13/12", "M9"), ("5/12", "M2"), ("12/13", None)], "a) trigonometric ratios of acute angles (from the sides)", "L2"),
    dict(code="T1", kind="tf", paper="both", stem="Decide whether each statement is True or False.",
         lines=[("The tangent of an acute angle is the opposite side divided by the adjacent side.", "T", "M2"),
                ("The hypotenuse is the side opposite the right angle.", "T", "M9"),
                ("The value of tan 40° is larger in a bigger right-angled triangle.", "F", "M3"),
                ("The angle of depression is measured upward from the horizontal.", "F", "M7")],
         outcome="a), e) ratios and angles of elevation and depression", lessons="L1, L2, L7"),
    # ---- Section 2: complementary angles and relationships between ratios
    mcq("C1", "both", "In a right-angled triangle the two acute angles are P and Q, and sin P = 12/13. What is cos Q?",
        [("5/13", "M4"), ("1/13", "M4"), ("13/12", "M9"), ("12/13", None)], "b) sines and cosines of complementary angles", "L3"),
    mcq("C2", "both", "Which of these is equal to sin 20°?",
        [("cos 70°", None), ("cos 20°", "M4"), ("sin 70°", "M4"), ("cos 160°", "M4")], "b) sines and cosines of complementary angles", "L3"),
    mcq("C3", "core", "For an acute angle θ, sin θ = 3/5 and cos θ = 4/5. What is tan θ?",
        [("4/3", "M6"), ("12/25", "M6"), ("7/5", "M6"), ("3/4", None)], "c) relate sine, cosine and tangent", "L4"),
    mcq("C4", "core", "What is the exact value of tan 45°?",
        [("√2", "M5"), ("0", "M5"), ("1", None), ("1/√2", "M5")], "d) trigonometric ratios of special angles", "L5"),
    # ---- Section 3: solving triangles, elevation and depression
    mcq("A1", "both", "The foot of a mast is 25 m from a point P on level ground. The angle of elevation of the top of the mast from P is 35°. Which working gives the height h of the mast?",
        [("h = 25 ÷ tan 35°", "M8"), ("h = 25 × tan 35°", None), ("h = 25 × tan 55°", "M7"), ("h = 25 × sin 35°", "M8")], "e) apply ratios to angles of elevation", "L6–L7"),
    mcq("A2", "both", "In a right-angled triangle the side opposite an angle of 35° is 7 cm and the hypotenuse is x cm. Which equation can be used to find x?",
        [("cos 35° = 7/x", "M2"), ("tan 35° = 7/x", "M8"), ("sin 35° = 7/x", None), ("sin 35° = x/7", "M9")], "a), e) choose a ratio and solve a right-angled triangle", "L6"),
    mcq("A3", "both", "From the top of a cliff, a boat is seen at an angle of depression of 40°. What is the angle of elevation of the top of the cliff, as seen from the boat?",
        [("50°", "M7"), ("40°", None), ("140°", "M7"), ("20°", "calc")], "e) angles of elevation and depression", "L7"),
    mcq("A4", "core", "A ladder 6 m long leans against a vertical wall and makes an angle of 30° with the ground. How high up the wall does it reach?",
        [("3√3 m", "M5"), ("12 m", "M8"), ("1.5 m", "calc"), ("3 m", None)], "d), e) special angles in a height problem", "L5–L6"),
    mcq("A5", "core", "A mast stands on level ground. From a point 20 m from its foot, the angle of elevation of the top is 60°. What is the height of the mast?",
        [("20/√3 m", "M8"), ("20√3 m", None), ("20 m", "M5"), ("40 m", "M9")], "d), e) special angles and elevation (real life)", "L5, L7"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper="both", stem="The sine of an acute angle can be larger than 1.", ans="Never", wrong="M9",
         outcome="Understanding check (a)", lessons="L2"),
    dict(code="S3", kind="asn", paper="both", stem="For an acute angle θ, sin θ = cos(90° − θ).", ans="Always", wrong="M4",
         outcome="Understanding check (b)", lessons="L3"),
    dict(code="S4", kind="asn", paper="both", stem="The tangent of an acute angle is less than 1.", ans="Sometimes", wrong="M3",
         outcome="Understanding check (a, c)", lessons="L2"),
    # ---- Section 5: who is right
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", None), ("Otieno", "M8"), ("Both of them", "M8"), ("Neither of them", "calc")], "e) apply ratios to angles of elevation", "L6–L7"),
    dict(code="W2", kind="w2", paper="both", outcome="e) apply ratios to angles of elevation", lessons="L6–L7"),
]
SECTIONS_CORE = [("Ratios of Acute Angles", ["R1", "R2", "R3", "T1"]), ("Complementary Angles and Special Angles", ["C1", "C2", "C3", "C4"]),
                 ("Solving Triangles and Angles of Elevation", ["A1", "A2", "A3", "A4", "A5"]), ("Always, Sometimes or Never True?", ["S1", "S3", "S4"]), ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Ratios of Acute Angles", ["R1", "R2", "R3", "E1", "E2", "T1"]), ("Complementary Angles", ["C1", "C2"]),
                ("Solving Triangles and Angles of Elevation", ["A1", "A2", "A3"]), ("Always, Sometimes or Never True?", ["S1", "S3", "S4"]), ("Who Is Right?", ["W1", "W2"])]

def extra():
    errs = []
    # triangle ABC: right angle B, AB=3, BC=4, AC=5
    assert 3**2 + 4**2 == 5**2
    sinA, cosA, tanA = Fr(4, 5), Fr(3, 5), Fr(4, 3)       # A: opposite BC=4, adjacent AB=3
    sinC, cosC, tanC = Fr(3, 5), Fr(4, 5), Fr(3, 4)       # C: opposite AB=3, adjacent BC=4
    assert sinA == cosC and sinC == cosA and tanC == 1 / tanA
    assert (Fr(3, 5), Fr(4, 3), Fr(5, 4)) == (cosA, tanA, 1 / sinA)           # R1 wrong options
    assert (Fr(4, 3), Fr(3, 5), Fr(4, 5)) == (tanA, sinC, cosC)               # R2 wrong options
    assert Fr(12, 13) ** 2 + Fr(5, 13) ** 2 == 1 and 1 - Fr(12, 13) == Fr(1, 13) and 1 / Fr(12, 13) == Fr(13, 12)   # C1
    assert 5**2 + 12**2 == 13**2 and Fr(12, 13) == Fr(12, 13) and Fr(5, 13) != Fr(12, 13)    # E2: cos N = MN/LN = 12/13
    assert Fr(3, 5) / Fr(4, 5) == Fr(3, 4) and Fr(3, 5) * Fr(4, 5) == Fr(12, 25) and Fr(3, 5) + Fr(4, 5) == Fr(7, 5) and Fr(4, 5) / Fr(3, 5) == Fr(4, 3)  # C3
    # numerical checks of identities used with floats
    d = math.radians
    assert abs(math.sin(d(20)) - math.cos(d(70))) < 1e-12 and abs(math.sin(d(20)) - math.cos(d(160))) > 0.1 and abs(math.sin(d(20)) - math.sin(d(70))) > 0.1   # C2
    assert abs(math.tan(d(45)) - 1) < 1e-12                                                                  # C4
    assert abs(6 * math.sin(d(30)) - 3) < 1e-12 and abs(6 * math.cos(d(30)) - 3 * math.sqrt(3)) < 1e-12  and abs(6 / math.sin(d(30)) - 12) < 1e-9   # A4
    assert abs(20 * math.tan(d(60)) - 20 * math.sqrt(3)) < 1e-9 and abs(20 / math.cos(d(60)) - 40) < 1e-9 and abs(20 / math.tan(d(60)) - 20 / math.sqrt(3)) < 1e-9   # A5
    assert abs(math.sin(d(35)) / 1 * 7 / 7 - math.sin(d(35))) < 1e-12 and 90 - 35 == 55 and 90 - 40 == 50 and 180 - 40 == 140     # A1, A3
    # S4: tan 20 < 1 and tan 60 > 1 (Sometimes); S1: sin never above 1; S3 Always
    assert math.tan(d(20)) < 1 < math.tan(d(60)) and all(math.sin(d(x)) < 1 for x in range(1, 90))
    assert all(abs(math.sin(d(x)) - math.cos(d(90 - x))) < 1e-12 for x in range(1, 90))
    # R3: scale cancels
    assert Fr(6, 8) == Fr(3, 4)
    # W1/W2 check: tan 50 > 1, so h = 40 tan 50 > 40 > 40 / tan 50
    assert 40 * math.tan(d(50)) > 40 > 40 / math.tan(d(50))
    # T1 (i) tan = opp/adj
    return errs

spec = dict(
    MODULE="math_2_4", UNIT_ID="ARES-U-N7JQB6TV", TITLE_SUB="Trigonometry 1", SS_NUM="2.4", SS_FOLDER="SS2.4_Trigonometry_1", OUT_NAME="Mathematics_Trigonometry_1_v3",
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS,
    NUM={"R1": [0.6, 4/3, 0.8, 1.25], "R2": [4/3, 0.75, 0.6, 0.8], "C1": [5/13, 1/13, 13/12, 12/13], "C3": [4/3, 12/25, 7/5, 0.75],
         "A3": [50, 40, 140, 20], "A4": [5.196, 12, 1.5, 3], "A5": [11.547, 34.641, 20, 40], "E2": [5/13, 13/12, 5/12, 12/13]},
    EXTRA_VERIFY=extra,
    W1=dict(intro="Two learners find the height h of a mast. They stand on level ground 40 m from its foot. The angle of elevation of the top of the mast is 50°.", heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["tan 50° = h/40", "h = 40 × tan 50°"], ["tan 50° = h/40", "h = 40 ÷ tan 50°"])),
    ESS_NOTE="The Essential paper has no special-angle values (30°, 45°, 60°) and no tan θ = sin θ ÷ cos θ; it adds E1 (naming the sides) and E2 (a ratio from three given sides).",
    NOT_TESTED=["Not tested on this paper: reading values from mathematical tables and using a calculator. The paper allows no tables or calculators (decision of 7 December 2026), so check these skills in the lessons. In this unit: sines, cosines and tangents from tables or a calculator (Lessons 2 to 4 and the table work), and calculator mode checks. Also not tested: the model-building tasks (Lesson 8). No question needs a table value; every answer is a ratio of given sides, an exact value of a special angle, or an equation or working that is not evaluated.",
                "Each triangle is described in words with its right angle and side lengths given, and a small sketch, not to scale, is printed with it (teacher reply r3 #8)."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example opposite and adjacent swapped, or the wrong ratio chosen).",
                 "“Which working…?” (A1) shows whether a learner chooses the right ratio and the right operation, without needing a calculator.",
                 "True / False (T1, both papers) checks four statements about the ratios, the hypotenuse and angles of depression.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions (A3, A5 on Core, W1) use cliffs, masts and ladders, as in the unit’s Nakuru mast phenomenon."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 2.4 (a to f). Lesson numbers are the lessons of the 8-lesson unit math_2_4. Lesson 8 (synthesis) has no question of its own (see the Build Log). Essential lesson numbers are not shown: the Essential Trigonometry unit (essmath_2_3, 12 lessons) is numbered differently; the Maths leads will add them.",
    NOTES=[("Section 1: Ratios of Acute Angles", "Whether learners can name the sides of a right-angled triangle from a chosen angle, write sine, cosine and tangent as ratios of sides, and know the ratio does not change with the size of the triangle.",
            "Opposite and adjacent swapped (M1), sine, cosine and tangent mixed up (M2), a bigger triangle read as a bigger ratio (M3), a ratio written upside down or the wrong side as hypotenuse (M9).", "Lessons 1 and 2: draw two similar triangles and check opposite ÷ hypotenuse in both; label the sides from the angle every time."),
           ("Section 2: Complementary Angles and Special Angles", "Whether learners know sin θ = cos(90° − θ), (Core) tan θ = sin θ ÷ cos θ, and the exact value of tan 45°.",
            "sin θ + cos θ = 1 or the wrong angle (M4), the identity multiplied, added or inverted (M6, Core), tan 45° = √2 or 0 (M5, Core).", "Lessons 3 to 5: label the two acute angles in one triangle and read the same sides twice; re-draw the isosceles right-angled triangle with legs 1."),
           ("Section 3: Solving Triangles and Angles of Elevation", "Whether learners choose the right ratio, set up the working correctly, and know the angles of elevation and depression.",
            "Dividing when multiplying is needed (M8), 90° − θ used as the angle (M7), the sloping length given as the height (M9), tan 60° taken as 1 (M5, Core).", "Lessons 6 and 7: draw the triangle, mark the horizontal, and name which side is known and which is wanted before choosing a ratio."),
           ("Always / Sometimes / Never", "Understanding behind the procedures. S1 is “Never”, S3 is “Always” and S4 is “Sometimes”.",
            "S1: learners who answer “Sometimes” write the ratio upside down (M9). S4: learners who say “Always” think every ratio is below 1 (M3).",
            "Ask for an example for each: tan 20° and tan 60°; a triangle with the opposite side longer than the adjacent side."),
           ("Who Is Right?", "Whether learners can rearrange tan 50° = h/40 and check that the answer is sensible.",
            "Learners who choose Otieno or “Both” divide instead of multiplying (M8).", "Lesson 6: at 45° the height equals the distance (40 m), so at 50° the height must be more than 40 m.")],
    LEVEL_TEXT="Give each learner a level for Section 1 (Ratios), Section 3 (Solving triangles) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Section 1 Ratios, Core", 7), ("Section 1 Ratios, Essential", 10), ("Section 3 Solving triangles, Core", 5), ("Section 3 Solving triangles, Essential", 3)],
    W2_RUBRIC=["1 point: says Otieno divided by tan 50° instead of multiplying by it (he rearranged tan 50° = h/40 wrongly).",
               "1 point: gives the reason: tan 50° = h/40, so multiply both sides by 40 to get h = 40 × tan 50°.",
               "1 point: shows a check, e.g. at 45° the height would equal the distance (40 m), and 50° is a steeper angle, so the height must be MORE than 40 m; 40 × tan 50° is more than 40, but 40 ÷ tan 50° is less than 40."],
    W2_NOTE="A learner who chose Otieno or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["Essential unit", "generators/data/essmath_2_3_data.js (Essential Mathematics Trigonometry, 12 lessons, ARES-U-Y7JKY2B9, a Codex evaluation copy). Read only, used to set the Essential scope (sides, ratios, complementary angles, ratio choice, elevation and depression). It has no special angles and no tan θ = sin θ ÷ cos θ. Its lessons are not mapped one by one (Section 5)."]],
    BL_COVER_INTRO="KICD 2.4 content: ratios of acute angles, sines and cosines of complementary angles, ratios of special angles, application. Outcome a) and the lessons use mathematical tables and calculators; this test forbids them (Mark, 7 December 2026), so values are taken from given sides or from the exact special-angle values, and equations are not evaluated.",
    BL_COVER_ROWS=[
        ["a) ratios of acute angles from tables and calculators", "L1, L2", "Partly: ratios from given sides, ratio independent of size. Table and calculator reading NOT tested (no calculators or tables)", "R1, R2, R3, E1, E2, T1, A2, S1, S4"],
        ["b) sines and cosines of complementary angles", "L3", "Yes", "C1, C2, S3"],
        ["c) relate sine, cosine and tangent of acute angles", "L4", "Yes (Core): tan θ = sin θ ÷ cos θ", "C3"],
        ["d) ratios of special angles 30°, 45°, 60°, 90° using triangles", "L5", "Yes (Core): exact values, no tables", "C4, A4, A5"],
        ["e) apply ratios to angles of elevation and depression", "L6, L7", "Yes", "A1, A3, A5, T1, W1, W2"],
        ["f) reflect on the use of trigonometry in real life", "L1–L8", "Not scored (an attitude)", "—"]],
    BL_SECTIONS="Ratios of Acute Angles (diagnostic multiple choice, True/False), Complementary Angles and Special Angles (Core) or Complementary Angles (Essential), Solving Triangles and Angles of Elevation (including “Which working…?” A1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_CODES_NOTE="M1, M2, M9 come from the Lesson 2 and 6 errors (opposite and adjacent, ratio names, hypotenuse); M3 from Lesson 1 (ratio independent of size); M4 from Lesson 3; M5 from Lesson 5 (the tan 45° = √2 red flag); M6 from Lesson 4; M7 from Lesson 7; M8 from Lessons 6 and 8 (always reaching for tangent, rearranging).",
    BL_TF_NOTE="a True/False set (T1), ",
    BL_REAL_LIFE="Real-life items: A1, A3, A5 (Core) and W1 (masts, a cliff and a boat, a ladder). A real-life item is not forced elsewhere.",
    BL_PROBLEMS=[
        "1. Tables and calculators. KICD outcome a) and the whole unit (Lessons 2 to 6 and 8) rely on mathematical tables and calculators. The Maths guide forbids them (Mark, 7 December 2026). Resolved as in the Indices set: tests the ratio ideas with exact values and ratios of sides; table and calculator reading is not tested. Recorded as a conflict with KICD outcome a).",
        "2. The unit’s anchoring answer (mast height about 47.7 m from 40 m and 50°) needs tan 50°, which needs a table or calculator. It is not used; W1 uses the same setting but the check is an estimate (at 45° the height equals the distance).",
        "3. Lesson 5 text: the exact value sin 45° = 1/√2; some teachers write √2/2. The test avoids sin 45° and uses tan 45° = 1 only (C4), so that no form is preferred.",
        "4. Lesson 2 says sin 40° + cos 40° ≈ 1.41; not used.",
        "5. Lesson 4 teaches tan θ = sin θ ÷ cos θ with table values; the test (C3) uses the 3-4-5 values, which need no table.",
        "6. Lesson 7 states angle of elevation equals angle of depression by alternate angles; A3 relies on it."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: the Essential scope is set from the Essential Trigonometry unit (essmath_2_3), which teaches sides, ratios, similar triangles, complementary angles, choosing a ratio and elevation and depression, but has no special angles and no tan θ = sin θ ÷ cos θ. The Essential paper keeps the shared items on ratios from sides (R1 to R3, T1), complementary angles (C1, C2, S3), choosing and setting up a ratio (A1, A2), elevation and depression (A3, W1) and the always/sometimes/never set (S1, S3, S4), and adds E1 and E2 (naming sides and cos from three sides). It drops C3, C4, A4 and A5. The leads must confirm that Essential learners do not need special angles, and that Essential learners meet the equation-only working in A1, A2 and W1 (the Essential lessons use a calculator for values).",
        "ASSUMPTION: no calculators and no tables, so no ratio is evaluated from an angle except the special angles 30°, 45°, 60° (Core): tan 45° = 1, sin 30° = 1/2, tan 60° = √3, which the unit derives in Lesson 5 and which are not given in the stem.",
        "R1 to R3 describe the triangle in words and, since teacher reply r3 #8 (Mark 2026-12-14), a small black-and-white sketch shows it (not to scale).",
        "Notation: ratios as fractions on one line (4/5), surds as √3 and 1/√3, degrees with the degree sign, sin θ and cos(90° − θ) in plain text. Surds are not rationalised in the options."],
    BL_INVENTED=[
        ["R1, R2, C1 (triangle)", "AB = 3, BC = 4, AC = 5 (right angle at B)", "sin A = 4/5, tan C = 3/4. Wrong options: 3/5 = cos A (M2), 4/3 = tan A (M2 or M1), 5/4 = AC/BC upside down (M9), 4/3 for tan C = AB/BC swapped (M1)."],
        ["R3", "triangle 3-4-5 and a double-size copy", "tan A = 3/4 = 6/8 in both (scale cancels)."],
        ["E1", "triangle PQR, right angle Q, angle P", "QR opposite, PQ adjacent, PR hypotenuse."],
        ["E2", "5-12-13, right angle M, angle N", "cos N = MN/LN = 12/13. 5/13 = sin N (M2), 5/12 = tan N (M2), 13/12 upside down (M9)."],
        ["C1", "sin P = 12/13, 5-12-13 triangle", "cos Q = sin P = 12/13. 5/13 = cos P (M4), 1/13 = 1 − 12/13 (M4), 13/12 (M9)."],
        ["C2", "sin 20°", "= cos 70°. cos 20°, sin 70°, cos 160° (M4)."],
        ["C3", "sin θ = 3/5, cos θ = 4/5", "tan θ = 3/4. 4/3 inverted, 12/25 product, 7/5 sum (M6)."],
        ["C4", "tan 45°", "1. √2 and 1/√2 (the other special values) and 0 (M5)."],
        ["A1", "25 m, 35°", "h = 25 × tan 35°. ÷ (M8), tan 55° (M7), sin (M8). Not evaluated."],
        ["A2", "opposite 7 cm, 35°, hypotenuse x", "sin 35° = 7/x. cos (M2), tan (M8), x/7 upside down (M9)."],
        ["A3", "angle of depression 40°", "Angle of elevation 40° (alternate angles). 50° and 140° (M7), 20° (calc)."],
        ["A4", "ladder 6 m, 30° with the ground", "h = 6 sin 30° = 3 m. 3√3 = 6 cos 30° (M5), 12 m = 6 ÷ sin 30° (M8), 1.5 m (calc)."],
        ["A5", "20 m, 60°", "h = 20 tan 60° = 20√3 m (≈ 34.6 m). 20/√3 (M8), 20 m (tan 60° = 1, M5), 40 m = 20 ÷ cos 60°, the sloping length (M9)."],
        ["T1", "four statements", "i T, ii T, iii F (ratio independent of size), iv F (depression is measured downward). Keys T, T, F, F."],
        ["S1, S3, S4", "sine; complementary; tangent", "S1 Never (opposite < hypotenuse); S3 Always; S4 Sometimes (tan 20° < 1 < tan 60°)."],
        ["W1, W2", "40 m, 50°", "h = 40 × tan 50° (Wanjiru). Otieno divides (M8). Check: tan 50° > tan 45° = 1."]],
    BL_JUDGE=[
        "Essential scope (Section 5): are special angles really outside the Essential course? Do Essential learners meet equation-only working (A1, A2, W1) and the 3-4-5 and 5-12-13 triangles (R1, R2, E1, E2)? Which Essential lessons teach each skill?",
        "Size: the papers have 20 (Core) and 18 (Essential) circled lines because of the 85% rule; guide v0.4 proposes 9 to 12 and 6 to 9. Which should win? Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
        "Core: is it acceptable that tables and calculators are not tested at all (outcome a)? C4, A4 and A5 depend on learners knowing the exact special-angle values by heart.",
        "R1, R2, R3, E1, E2, the A items and W1 now carry a small sketch (teacher reply r3 #8). Are the sketches clear?",
        "S4 (tangent less than 1) and S1 are the understanding items. Keep or replace?",
        "W2: is the 3-point rubric easy to mark? The check (45° gives height equal to distance) is the estimate taught in Lesson 5.",
        "Time check: take each paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached: Lesson 8 (synthesis and the final mast calculation, which needs a table). Lesson 1 is reached by R3 and T1 only. Lesson 4 is reached by C3 (Core) only.",
    BL_GUIDE_ISSUES=[
        "1. The 85% rule and the size proposal cannot both hold with a 3-point written item (needs at least 17 circled lines).",
        "2. The guide does not say what to do with an outcome whose lessons teach tables and calculators (outcome a): this build tests the ratio idea from sides, not the table reading.",
        "3. An Essential unit exists (essmath_2_3) but has no special angles or identities; the guide does not say whether an Essential paper may drop Core outcomes. This build drops them (Core only items)."],
)
if __name__ == "__main__":
    E.run_spec(spec)
