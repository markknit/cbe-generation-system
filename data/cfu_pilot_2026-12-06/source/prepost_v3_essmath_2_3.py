#!/usr/bin/env python3
"""Essential_Mathematics_Trigonometry_v3 (module essmath_2_3, unit ARES-U-Y7JKY2B9): ONE paper (Essential Mathematics, 30 minutes,
no calculator, no tables, same test pre and post). Batch 4 (P0 brief 20261213T144043Z-P1).
EM TRIGONOMETRY RULE (no sine tables; set for this unit, see the scaling note):
  1. No calculator and no mathematical tables.
  2. Ratios come from printed side lengths of Pythagorean triples (5-12-13, 6-8-10), so every ratio is an exact fraction.
  3. The only angle value used in a calculation is tan 45° = 1, printed in the question. Any other angle appears only in
     "which working" items (the equation is set up, not evaluated), in angle-reasoning items (90° − θ), or in a relation item
     where one rounded value is printed (sin 25° ≈ 0.42).
  4. No diagrams: every triangle is named in words (where the right angle is, which sides have which lengths).
  5. Calculator mode and table reading (Lesson 3) are not tested; C1 tests only the longest-side reasonableness check.
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_3.py"""
import sys, datetime
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-Y7JKY2B9"
P = "ess"
LESSONS = [
    (1, "ARES-L-NF4XYY3W", "Which angle gives a side its name?"),
    (2, "ARES-L-SKKHQ6S4", "Why do similar triangles give the same ratios?"),
    (3, "ARES-L-PDQXM1TR", "What changes when a calculator uses degrees?"),
    (4, "ARES-L-1QX1JM5N", "Why does sine match complementary cosine?"),
    (5, "ARES-L-DKJFH2N8", "Which ratio connects the known and needed lengths?"),
    (6, "ARES-L-B61XAPYA", "Where does an elevation angle begin?"),
    (7, "ARES-L-9PGAYHKD", "How does depression relate to elevation?"),
    (8, "ARES-L-S227AYK3", "Can we build and calibrate a working clinometer?"),
    (9, "ARES-L-DKPV5J5J", "What do repeated elevation and depression readings show?"),
    (10, "ARES-L-BYHW4ARF", "What makes a real-life ratio claim useful?"),
    (11, "ARES-L-3QX73PXD", "Which trigonometry claims survive a labelled diagram?"),
    (12, "ARES-L-D57Z72YG", "Independent trigonometry model and application"),
]
CODES = [
    ("M1", "Names the sides wrongly: thinks the hypotenuse changes with the angle or the page’s turn, calls the hypotenuse “adjacent” because it touches the angle, or swaps opposite and adjacent.", "Sides of a right-angled triangle"),
    ("M2", "Uses the wrong pair of sides for a ratio: puts the hypotenuse on top, turns the ratio upside down, or uses cosine’s or tangent’s sides for sine.", "Sine, cosine and tangent"),
    ("M3", "Thinks a ratio depends on the size of the triangle: doubling the sides doubles the sine, or a ratio carries a length unit.", "Sine, cosine and tangent (similar triangles)"),
    ("M4", "Uses a calculator or table result without checking it: ignores the degree mode, or accepts a sine or cosine greater than 1.", "Sine, cosine and tangent (calculator and tables)"),
    ("M5", "Gets the complementary relation wrong: thinks sin θ = cos θ, or pairs sin θ with cos θ or sin (90° − θ) instead of cos (90° − θ).", "Sines and cosines of complementary angles"),
    ("M6", "Chooses the ratio from a word, not from the sides: thinks “height” always means sine, whatever sides are known.", "Choosing a ratio"),
    ("M7", "Measures elevation or depression from the wrong line: from the vertical instead of the horizontal, or uses the sightline as the horizontal distance.", "Angles of elevation and depression"),
    ("M8", "Leaves out the eye height: reports the rise above eye level as the total height (or subtracts the eye height).", "Angles of elevation (application)"),
    ("M9", "Treats one reading or a neat diagram as exact: expects repeat readings to be identical, or ignores calibration, level ground and a vertical pole.", "Real-life applications"),
    ("calc", "A slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: sides and ratios (L1 to L4)
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("In a right-angled triangle, the hypotenuse is always the side opposite the right angle.", "T", "M1"),
                ("If every side of a right-angled triangle is doubled, the sine of each acute angle is doubled.", "F", "M3"),
                ("sin 30° = cos 60°.", "T", "M5"),
                ("An angle of depression is measured down from the vertical.", "F", "M7")],
         outcome="a) sides; b) ratios; c) complementary angles; d) elevation and depression", lessons="L1, L2, L4, L7"),
    mcq("N1", P, "Triangle ABC has its right angle at C. AB = 13 cm, BC = 5 cm and AC = 12 cm. Which side is adjacent to angle A?",
        [("AC, 12 cm", None), ("AB, 13 cm, as it also touches angle A", "M1"), ("BC, 5 cm, the side across from A", "M1"),
         ("BC, 5 cm, as it is the shortest side", "calc")],
        "a) identify the sides in relation to a particular angle", "L1"),
    mcq("R1", P, "Triangle PQR has its right angle at R. PQ = 13 cm, QR = 5 cm and PR = 12 cm. What is sin P?",
        [("12/13", "M2"), ("13/5", "M2"), ("5/13", None), ("5/12", "M2")],
        "b) sine of an acute angle in a right-angled triangle", "L2"),
    mcq("R2", P, "Triangle XYZ has its right angle at Z. XY = 10 cm, YZ = 6 cm and XZ = 8 cm. A similar triangle has every side 3 times as long. What is sin X in the larger triangle?",
        [("9/5, three times 3/5", "M3"), ("4/5", "M2"), ("18 cm, the side opposite X", "M3"), ("3/5", None)],
        "b) ratios are the same in similar triangles", "L2"),
    mcq("C1", P, "A learner works out that sin A = 1.25 for an acute angle A in a right-angled triangle. What is best?",
        [("Accept it: a sine can be any number, even more than 1", "M4"), ("It is wrong: no side is longer than the hypotenuse", None),
         ("Accept it, but round it to 1.3", "M4"), ("Change it to 125°, as 1.25 × 100", "calc")],
        "b) a reasonableness check on a sine value", "L3"),
    mcq("K1", P, "Use sin 25° ≈ 0.42 (rounded). Which of these is also about 0.42?",
        [("cos 65°", None), ("cos 25°", "M5"), ("sin 65°", "M5"), ("tan 25°", "calc")],
        "c) relate sines and cosines of complementary angles", "L4"),
    # ---- Section 2: choosing a ratio (L5)
    mcq("H1", P, "A ramp is modelled as triangle ABC with the right angle at B. Angle A = 40° and the flat length AB = 20 m. Which working gives the height BC?",
        [("BC = 20 × sin 40°, as height means sine", "M6"), ("BC = 20 ÷ tan 40°", "M2"),
         ("BC = 20 × cos 40°", "M6"), ("BC = 20 × tan 40°", None)],
        "b) choose the ratio from the known and needed sides", "L5"),
    # ---- Section 3: elevation and depression (L6, L7)
    mcq("E1", P, "Achieng looks up at a roof. Her line of sight makes an angle of 60° with the vertical. What is the angle of elevation?",
        [("60°, the angle she measured", "M7"), ("15°, a quarter of 60°", "calc"), ("30°", None), ("120°, as 180° − 60°", "calc")],
        "d) angle of elevation is measured from the horizontal", "L6"),
    mcq("D1", P, "From the top of a cliff 50 m high, the angle of depression of a boat is 35°. Which working gives the horizontal distance d to the boat?",
        [("tan 35° = 50 ÷ d", None), ("tan 55° = 50 ÷ d", "M7"), ("sin 35° = 50 ÷ d, with d along the sightline", "M7"), ("tan 35° = d ÷ 50", "M2")],
        "d) apply trigonometric ratios to angles of depression", "L7"),
    mcq("D2", P, "From the top of a tower, the angle of depression of a gate on level ground is 28°. What is the angle of elevation of the tower top from the gate?",
        [("62°, as 90° − 28°", "M7"), ("28°", None), ("14°, half of 28°", "calc"), ("152°, as 180° − 28°", "calc")],
        "d) depression and elevation angles are equal", "L7"),
    # ---- Section 4: using trigonometry (L8 to L10)
    mcq("U1", P, "In Machakos, a group measures the same angle of elevation three times with a home-made clinometer: 31°, 33° and 32°. Which is best?",
        [("Only one can be right, so two are mistakes", "M9"), ("Use 31°, the first reading", "M9"),
         ("Add them: the angle is 96°", "calc"), ("Use about 32°, with a spread of about 1°", None)],
        "e) recognise the use of trigonometry in real-life situations (repeat readings)", "L9"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="The sine of an acute angle is less than 1.", ans="Always", wrong="M4",
         outcome="Understanding check (b)", lessons="L3"),
    dict(code="S2", kind="asn", paper=P, stem="In a right-angled triangle, the side opposite an acute angle is longer than the side adjacent to it.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (a)", lessons="L1"),
    dict(code="S3", kind="asn", paper=P, stem="The angle of depression from A down to B is greater than the angle of elevation from B up to A.", ans="Never", wrong="M7",
         outcome="Understanding check (d)", lessons="L7"),
    # ---- Section 6: who is right (the unit phenomenon)
    mcq("W1", P, "Who is right?",
        [("Achieng", "M8"), ("Kiprotich", None), ("Both of them", "M8"), ("Neither of them", "calc")], "d) elevation with eye height (the unit phenomenon)", "L6"),
    dict(code="W2", kind="w2", paper=P, outcome="d) elevation with eye height (the unit phenomenon)", lessons="L6"),
]
SECTIONS_ESS = [("Sides and Ratios", ["T1", "N1", "R1", "R2", "C1", "K1"]), ("Choosing a Ratio", ["H1"]),
                ("Elevation and Depression", ["E1", "D1", "D2"]), ("Using Trigonometry", ["U1"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"E1": [60, 15, 30, 120], "D2": [62, 28, 14, 152]}


def extra():
    errs = []
    # Pythagorean triples used
    if 5 * 5 + 12 * 12 != 13 * 13 or 6 * 6 + 8 * 8 != 10 * 10: errs.append("triples")
    # N1: right angle at C; angle A is between AB (hypotenuse) and AC, so AC is adjacent, BC opposite
    # R1: right angle at R; angle P: opposite QR = 5, hypotenuse PQ = 13 -> 5/13; cos 12/13; tan 5/12
    if F(5, 13) == F(12, 13) or F(5, 13) == F(5, 12): errs.append("R1")
    # R2: sin X = YZ/XY = 6/10 = 3/5; tripled 18/30 = 3/5; 9/5 = 3 x 3/5; cos X = 8/10 = 4/5
    if F(6, 10) != F(3, 5) or F(18, 30) != F(3, 5) or 3 * F(3, 5) != F(9, 5) or F(8, 10) != F(4, 5): errs.append("R2")
    # K1: complementary 25 + 65 = 90
    if 25 + 65 != 90: errs.append("K1")
    # H1: tan A = BC / AB (opposite / adjacent), so BC = 20 x tan 40
    # E1: elevation = 90 - 60 = 30; D2: alternate angles, 28; 90 - 28 = 62
    if 90 - 60 != 30 or 90 - 28 != 62 or 180 - 28 != 152 or 180 - 60 != 120 or F(60, 4) != 15 or F(28, 2) != 14: errs.append("E1/D2")
    # D1: angle at the boat = 35 (alternate angles); tan 35 = opposite / adjacent = 50 / d
    # U1: mean of 31, 33, 32 = 32; spread 1 either side; 31 + 33 + 32 = 96
    if F(31 + 33 + 32, 3) != 32 or 31 + 33 + 32 != 96: errs.append("U1")
    # W1: 15 x tan 45 = 15 (rise above eye level); + 1.5 eye height = 16.5
    if 15 * 1 + F(3, 2) != F(33, 2): errs.append("W1")
    return errs


spec = dict(
    MODULE="essmath_2_3", UNIT_ID=UID, TITLE_SUB="Trigonometry", SS_NUM="2.3", SS_FOLDER="SS2.3_Trigonometry",
    OUT_NAME="Essential_Mathematics_Trigonometry_v3", PFX="Essential_Mathematics_Trigonometry_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Trigonometry · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="Wanjiru stands on level ground 15 m from a vertical pole. Her eyes are 1.5 m above the ground. The angle of elevation of the top of the pole is 45°. Use tan 45° = 1. Two learners found the height of the pole.",
            heads=("Achieng’s working", "Kiprotich’s working"),
            rows=(["Height = 15 × tan 45°", "= 15 × 1", "= 15 m"],
                  ["Height = 15 × tan 45° + 1.5", "= 15 + 1.5", "= 16.5 m"])),
    NOT_TESTED=["Not tested on this paper: reading the mathematical tables and using a calculator (Lessons 3 and 4), building and calibrating the clinometer (Lesson 8), taking repeat readings (Lesson 9) and the digital or print source check (Lesson 10). Check these in the learners’ records.",
                "No sine tables (EM trigonometry rule, set for this unit): no calculator and no tables. Ratios come from printed Pythagorean triples (5, 12, 13 and 6, 8, 10); the only angle value used in a calculation is tan 45° = 1, printed in W1. Other angles appear only in “which working” items, angle reasoning (90° − θ) or with one printed rounded value (K1). There are no diagrams: every triangle is described in words. Learners may sketch on the back of the answer sheet."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 12/13 in R1 means cosine’s sides were used for sine).",
                 "“Which working…?” (H1, D1) shows whether a learner chooses the ratio from the sides and measures the angle from the horizontal, without any calculation.",
                 "True / False (T1) checks four facts: the hypotenuse, ratios in similar triangles, complementary angles and where depression is measured from.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer. It uses the unit phenomenon (the rise above eye level reported as the whole height).",
                 "The real-life question (U1) uses three clinometer readings from a group in Machakos: it asks what repeat readings show."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.3 Trigonometry, as printed in the unit data (UNIT.learningOutcomes): a) identify the sides of a right-angled triangle in relation to a particular angle, b) determine the sine, cosine and tangent of acute angles, c) relate sines and cosines of complementary angles, d) apply trigonometric ratios to angles of elevation and depression, e) recognise the use of trigonometry in real-life situations (attitude, not scored; U1 tests an application). Lesson numbers are the lessons of the 12-lesson unit essmath_2_3. Lesson 12 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Sides and Ratios", "Whether learners name the sides from the reference angle, use the right pair of sides for sine, know that ratios do not change with size, check that a sine is less than 1, and pair sin θ with cos (90° − θ).",
            "The hypotenuse called adjacent, or opposite and adjacent swapped (M1); the wrong pair of sides (M2); a ratio that grows with the triangle or has a unit (M3); a sine greater than 1 accepted (M4); sin θ paired with cos θ or sin (90° − θ) (M5).",
            "Lessons 1 to 4: label the triangle H, O and A from the reference angle, then from the other acute angle. Ask: “Which side never changes its name? Which two swap?” Write sin = O/H with the letters, then the numbers."),
           ("Section 2: Choosing a Ratio", "Whether learners choose the ratio from the known and needed sides, not from the word “height”.",
            "Sine chosen because the side is a height (M6); cosine chosen for the opposite side (M6); the tangent turned upside down (M2).",
            "Lesson 5: ask: “Which side do I know? Which side do I need? What are their names from angle A?” Then pick the ratio that uses those two."),
           ("Section 3: Elevation and Depression", "Whether learners measure elevation and depression from the horizontal and know the two angles are equal.",
            "The angle from the vertical used (M7); the sightline taken as the horizontal distance (M7); the tangent turned upside down (M2).",
            "Lessons 6 and 7: draw two horizontal lines, one at each end of the sightline. Ask: “Where does each angle start? Why are they equal?”"),
           ("Section 4: Using Trigonometry", "Whether learners expect repeat readings to vary a little and report a typical value with its spread.",
            "Two readings treated as mistakes, or the first one kept (M9); the readings added (slip).",
            "Lesson 9: ask: “Would three careful people get exactly the same reading? What number best describes all three?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Always”, S2 is “Sometimes” and S3 is “Never”.",
            "S1: learners who say “Sometimes” or “Never” accept a sine above 1 (M4). S2: learners who say “Always” or “Never” fix the side names without the angle (M1). S3: learners who say “Always” or “Sometimes” measure one of the angles from the vertical (M7).",
            "Ask: “Can you find a case that breaks the rule?” (a 30° angle and a 60° angle in the same triangle for S2)."),
           ("Who Is Right?", "Whether learners add the eye height to the rise above eye level.",
            "Learners who choose Achieng or “Both” report the rise above eye level as the whole height (M8), the error of the unit phenomenon.",
            "Lesson 6: stand a learner beside a wall and mark their eye level. Ask: “Where does the sightline start? What is below it?”")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Sides and Ratios, Choosing a Ratio, Elevation and Depression; 13 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Sides and Ratios, Choosing a Ratio, Elevation and Depression (13 lines)", 13)],
    W2_RUBRIC=["1 point: says Achieng found only the rise above Wanjiru’s eye level (15 m).",
               "1 point: gives the reason: the sightline starts at her eyes, 1.5 m above the ground, so the pole’s height is 15 + 1.5 = 16.5 m.",
               "1 point: shows a check, e.g. a sketch with the horizontal at eye level and the 1.5 m marked below it, or noting that at 45° the rise equals the 15 m distance, so the pole must be taller than 15 m."],
    W2_NOTE="A learner who chose Achieng or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (sines and cosines of complementary angles; application of trigonometric ratios, angles of elevation and depression) and UNIT.learningOutcomes. The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.3 lists the sides of a right-angled triangle, sine, cosine and tangent of acute angles, sines and cosines of complementary angles, and angles of elevation and depression. The paper has no calculator and no tables, so ratios come from Pythagorean triples and the only angle value used in a calculation (tan 45° = 1) is printed. Coverage below.",
    BL_COVER_ROWS=[
        ["a) identify the sides of a right-angled triangle in relation to a particular angle", "L1", "Yes", "T1 i, N1, S2"],
        ["b) determine the sine, cosine and tangent of acute angles", "L2, L3, L5", "Yes (from side lengths)", "T1 ii, R1, R2, C1, H1, S1"],
        ["c) relate sines and cosines of complementary angles", "L4", "Yes", "T1 iii, K1"],
        ["d) apply trigonometric ratios to angles of elevation and depression", "L6, L7", "Yes", "T1 iv, E1, D1, D2, S3, W1, W2"],
        ["e) recognise the use of trigonometry in real-life situations (attitude)", "L8 to L10", "Not scored; an application is tested", "U1"]],
    BL_SECTIONS="Sides and Ratios (the True/False set T1, N1, R1, R2, C1, K1), Choosing a Ratio (H1 with “Which working…?”), Elevation and Depression (E1, D1 with “Which working…?”, D2), Using Trigonometry (U1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (H1, D1), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No diagrams (EM geometry rule 4, scaling note). Every triangle is described in words (where the right angle is and the lengths of the sides; a ramp, a cliff, a tower, a pole). Black and white only; no colour-dependent item. Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision) and the EM TRIGONOMETRY RULE (no sine tables, set for this unit): no calculators and no mathematical tables. Ratios come from printed side lengths of Pythagorean triples (5, 12, 13 and 6, 8, 10), so they are exact fractions. The only angle value used in a calculation is tan 45° = 1, printed in W1. Other angles appear only in “which working” items (H1, D1: the equation is set up, not evaluated), in angle reasoning (E1, D2: 90° − θ and equal alternate angles), or with one printed rounded value (K1: sin 25° ≈ 0.42). C1 asks learners to judge a sine value greater than 1 (the Lesson 3 longest-side check); no calculator is used.",
    BL_NOTATION="Notation: sin, cos and tan with the degree sign (sin 30°), the right angle named by its vertex (right angle at C), sides by their end letters (AB), fractions for exact ratios (5/13), ≈ for a rounded value, m and cm, the true minus sign. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (13 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and knowledge statements: M1 (Lesson 1 and the unit phenomenon: does turning the page change the hypotenuse; the wrong adjacent side), M2 (Lessons 2 and 11: numerator and denominator choice; wrong denominators), M3 (Lesson 2: does doubling every side double a ratio?), M4 (Lesson 3: is entering 30 without checking the mode enough?), M5 (Lesson 4: does sin 20° equal cos 20° or cos 70°?), M6 (Lesson 5: does “height” always mean sine?), M7 (Lessons 6 and 7: horizontal or sightline baseline; is depression measured from the vertical?), M8 (Lesson 6 and the unit phenomenon: rise above eye level reported as total height), M9 (Lessons 8 to 10: any protractor attachment; must three readings be identical; does a neat diagram guarantee an accurate height?).",
    BL_REAL_LIFE="Real-life items: U1 (clinometer readings by a group in Machakos; Lesson 9), H1 (a ramp), D1 (a cliff and a boat), D2 (a tower and a gate), W1 (a pole). All numbers invented.",
    BL_PROBLEMS=[
        "1. The lessons use a calculator and the mathematical tables throughout (Lessons 3, 4 and 12). The paper uses neither: the EM trigonometry rule (no sine tables) set for this unit keeps every calculation exact, so “determine the sine of an acute angle” is tested from side lengths, not from tables.",
        "2. The lessons rely on companion cards TR1 to TR12 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “Predict whether sin20equalscos20orcos70”). Readable, but should be cleaned before teachers use it. Not changed here.",
        "4. K1 prints one rounded value (sin 25° ≈ 0.42, from 0.4226); the item tests the relation, not the value.",
        "5. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): acute angles in right-angled triangles only, as KICD states; no sine or cosine rule.",
        "ASSUMPTION: C1 tests Lesson 3’s longest-side reasonableness check (a sine above 1 is impossible), not the calculator mode itself, which the paper cannot test without a calculator.",
        "ASSUMPTION: D1 and D2 use parallel horizontals at the top and the bottom (Lesson 7): the depression angle equals the elevation angle, so the angle at the boat is 35°.",
        "ASSUMPTION: W1 assumes level ground and a vertical pole (Lesson 6); the eye height is 1.5 m."],
    BL_INVENTED=[
        ["T1", "four statements", "i T (the hypotenuse is fixed by the right angle, M1). ii F (ratios do not change with size, M3). iii T (complementary, M5). iv F (from the horizontal, M7). Keys T F T F."],
        ["N1", "right angle at C; 13, 5, 12", "AC (key). AB, touches A (the hypotenuse, M1); BC across from A (opposite, M1); BC the shortest (slip)."],
        ["R1", "right angle at R; 13, 5, 12", "5/13 (key). 12/13 (cosine, M2); 13/5 (upside down, M2); 5/12 (tangent, M2)."],
        ["R2", "right angle at Z; 10, 6, 8; tripled", "3/5 (key, unchanged). 9/5 (tripled, M3); 4/5 (cosine, M2); 18 cm (a length, M3)."],
        ["C1", "sin A = 1.25", "Wrong, no side is longer than the hypotenuse (key). Any value (M4); round to 1.3 (M4); 125° (slip)."],
        ["K1", "sin 25° ≈ 0.42", "cos 65° (key). cos 25° (M5); sin 65° (M5); tan 25° (slip)."],
        ["H1", "right angle at B; A = 40°; AB = 20 m", "BC = 20 × tan 40° (key). 20 × sin 40° (height means sine, M6); 20 ÷ tan 40° (M2); 20 × cos 40° (M6)."],
        ["E1", "60° from the vertical", "30° (key). 60° (from the vertical, M7); 15° and 120° (slips)."],
        ["D1", "cliff 50 m; depression 35°", "tan 35° = 50 ÷ d (key). tan 55° (from the vertical, M7); sin 35° with d along the sightline (M7); tan 35° = d ÷ 50 (M2)."],
        ["D2", "depression 28°", "28° (key). 62° (90° − 28°, M7); 14° and 152° (slips)."],
        ["U1", "31°, 33°, 32°", "About 32° with a spread of about 1° (key). Two are mistakes; keep the first (M9); 96° (slip)."],
        ["S1 to S3", "sine; opposite and adjacent; depression and elevation", "S1 Always (the opposite side is shorter than the hypotenuse). S2 Sometimes (only when the angle is more than 45°). S3 Never (the angles are equal)."],
        ["W1, W2", "15 m away, eyes 1.5 m, 45°", "Kiprotich is right: 15 × 1 + 1.5 = 16.5 m. Achieng reports the rise above eye level (M8)."]],
    BL_JUDGE=[
        "The EM trigonometry rule (no sine tables): is it right to test “determine the sine of an acute angle” from side lengths only, with tables and calculators left to the lessons?",
        "C1 tests the Lesson 3 reasonableness check (a sine above 1), not the calculator mode. Is the mode check better left to the lessons, as here?",
        "H1 and D1 are “which working” items. Do they test outcome d) well enough without a computed answer?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7 and 9 (Lesson 3’s reasonableness check through C1; Lesson 9 through U1). Lessons 8, 10 and 11 are reached only through M9 and the claim audit idea in W1. NOT reached: the practical work of Lessons 8 and 9 (not testable on paper) and Lesson 12 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to handle trigonometric values on a no-calculator paper; this set uses the EM trigonometry rule (no sine tables) set for this unit and printed in the module docstring and the scaling note."],
)

if __name__ == "__main__":
    S1.run_single(spec)
