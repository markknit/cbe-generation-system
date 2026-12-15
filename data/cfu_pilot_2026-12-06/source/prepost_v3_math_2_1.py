#!/usr/bin/env python3
"""Unit data for Mathematics_Similarity_and_Enlargement_v3 (module math_2_1, unit ARES-U-B9J93CZA). Built with prepost_v3_math_engine.py.
Run from the repo root:  venv/bin/python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_1.py"""
import sys
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from fractions import Fraction as F
import prepost_v3_math_engine as E
from prepost_v3_math_engine import mcq, tf, asn, w2

UNIT_ID = "ARES-U-B9J93CZA"; MODULE = "math_2_1"; KICD_ID = "2.1"
PFX = "Mathematics_Similarity_and_Enlargement_"; TITLE_SUB = "Similarity and Enlargement"
OUT_NAME = "Mathematics_Similarity_and_Enlargement_v3"; FOLDER = "SS2.1_Similarity_and_Enlargement"
HEADER_TXT = "Grade 10 Mathematics · Similarity and Enlargement · Pre/Post Assessment v3 (draft)"

LESSONS = [
    (1, "ARES-L-PVKQN0W0", "Anchoring Phenomenon & Properties of Similar Figures"),
    (2, "ARES-L-Z8RZ0DXB", "Centre of Enlargement and Linear Scale Factor — Finding the Fixed Point"),
    (3, "ARES-L-1QGPJR2H", "Constructing Images under Enlargement on a Plane Surface"),
    (4, "ARES-L-C5QMAJ6R", "Enlargement on the Cartesian Plane: Positive and Negative Linear Scale Factors"),
    (5, "ARES-L-7NKK62XM", "Area Scale Factor: Discovering How Area Grows When You Enlarge a Shape"),
    (6, "ARES-L-ECZFT9DY", "Volume Scale Factor and the LSF–ASF–VSF Relationship"),
    (7, "ARES-L-AV38V1P8", "Application to Real-Life Situations & Model-Building Project Launch"),
    (8, "ARES-L-AEDVKQJW", "Project Presentations, Model Exhibition & Unit Consolidation — Final Explanation"),
]

CODES = [
    ("M1", "Adds or subtracts instead of multiplying or dividing: sides 4 and 6 become 10 and 12 (each + 6) and the figures are called similar; the scale factor from 6 cm to 15 cm is 15 − 6 = 9.", "Similar figures"),
    ("M2", "Mixes up what stays the same in an enlargement: thinks equal angles alone make figures similar (any two rectangles), or that the angles change when a figure is enlarged.", "Similar figures"),
    ("M3", "Turns the scale factor upside down: object ÷ image instead of image ÷ object (6 ÷ 15 = 0.4), or reads a plan or map the wrong way round.", "Scale factor"),
    ("M4", "Thinks the sign of the scale factor changes nothing: a negative scale factor makes the image smaller or leaves it on the same side of the centre.", "Enlargement (Core)"),
    ("M5", "On the Cartesian plane adds the scale factor to the coordinates, scales only one coordinate, or ignores the centre: (3, 2) with factor 2 becomes (5, 4); with centre (1, 1) the image of (2, 3) is (6, 9).", "Enlargement"),
    ("M6", "Thinks area scales like length: doubling every length doubles the area (area scale factor = k), or uses the area factor for a length.", "Area and volume"),
    ("M7", "Thinks volume scales like length or area: volume scale factor = k, k² or 3k.", "Area and volume"),
    ("M8", "Goes the wrong way between the scale factors: from an area ratio of 1 : 9 gives a length ratio of 1 : 9, or takes the square root when a cube root is needed (8 : 27 gives 4 : 9).", "Area and volume"),
    ("M9", "Converts a scale wrongly: reads 1 cm for 200 cm as 1 cm for 200 m, or loses a factor of 10 in the units (1 cm on a 1 : 50 000 map is 5 km).", "Scale in real life"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    mcq("I1", "both", "Rectangle P is 4 cm by 6 cm. Which rectangle is similar to P?",
        [("10 cm by 12 cm", "M1"), ("4 cm by 9 cm", "M2"), ("5 cm by 7 cm", "M1"), ("8 cm by 12 cm", None)], "2.1 a", "L1"),
    mcq("I2", "both", "A side of 6 cm in a small triangle matches a side of 15 cm in a similar large triangle. What is the linear scale factor from the small to the large triangle?",
        [("9", "M1"), ("0.4", "M3"), ("2.5", None), ("90", "calc")], "2.1 a", "L2"),
    mcq("I3", "both", "Which working gives the correct answer to I2?",
        [("15 − 6 = 9", "M1"), ("6 ÷ 15 = 0.4", "M3"), ("15 × 6 = 90", "calc"), ("15 ÷ 6 = 2.5", None)], "2.1 a", "L2"),
    mcq("I4", "core", "Triangle ABC is enlarged with centre O and scale factor −2. Which statement about the image is correct?",
        [("Twice as long, on the same side of O", "M4"), ("Half as long, on the opposite side of O", "M4"),
         ("Twice as long, on the opposite side of O", None), ("Two units shorter, still on the same side of O", "M4")], "2.1 b", "L3, L4"),
    mcq("I5", "both", "The point (3, 2) is enlarged with the origin as centre and scale factor 2. What is the image?",
        [("(6, 4)", None), ("(5, 4)", "M5"), ("(6, 2)", "M5"), ("(1.5, 1)", "M3")], "2.1 b", "L4"),
    mcq("I6", "both", "The centre of enlargement is C(1, 1) and the scale factor is 3. What is the image of P(2, 3)?",
        [("(6, 9)", "M5"), ("(4, 7)", None), ("(3, 5)", "calc"), ("(7, 10)", "M5")], "2.1 b", "L4"),
    tf("I7", "ess", "Decide whether each statement is True or False.",
       [("All squares are similar to each other", "T", "M2"), ("All rectangles are similar to each other", "F", "M2"),
        ("If every length of a solid is doubled, its volume is doubled", "F", "M7"), ("If every length is multiplied by 3, the area is multiplied by 9", "T", "M6")], "2.1 a, c, d", "L1, L5, L6"),
    mcq("A1", "both", "A rectangle has area 12 cm². It is enlarged with linear scale factor 3. What is the area of the image in cm²?",
        [("36", "M6"), ("15", "M1"), ("324", "M7"), ("108", None)], "2.1 c", "L5"),
    mcq("A2", "core", "A figure has area 40 cm². It is reduced with linear scale factor 1/2. What is the area of the image in cm²?",
        [("20", "M6"), ("10", None), ("80", "M3"), ("5", "M7")], "2.1 c", "L5"),
    mcq("V1", "both", "The linear scale factor is 2. What are the area scale factor and the volume scale factor?",
        [("4 and 8", None), ("4 and 6", "M7"), ("2 and 4", "M6"), ("8 and 4", "M8")], "2.1 d", "L6"),
    mcq("V2", "core", "The volumes of two similar tanks are in the ratio 8 : 27. What is the ratio of their heights?",
        [("8 : 27", "M8"), ("2 : 3", None), ("4 : 9", "M8"), ("3 : 2", "M3")], "2.1 c, d", "L6"),
    mcq("R1", "both", "The floor areas of two similar classrooms are in the ratio 1 : 9. What is the ratio of their lengths?",
        [("1 : 9", "M8"), ("1 : 81", "M8"), ("1 : 3", None), ("1 : 4.5", "M8")], "2.1 c, d", "L5, L6"),
    mcq("P1", "both", "A plan has scale 1 : 200. A classroom block is 4 cm long on the plan. What is its real length in metres?",
        [("8", None), ("800", "M9"), ("0.02", "M3"), ("80", "M9")], "2.1 e", "L2, L7"),
    mcq("P2", "core", "On a map with scale 1 : 50 000, 1 cm on the map is how many kilometres on the ground?",
        [("5", "M9"), ("50", "M9"), ("0.05", "calc"), ("0.5", None)], "2.1 e", "L7"),
    asn("S1", "both", "Two figures with equal corresponding angles are similar.", "Sometimes", "M2", "Understanding check (2.1 a)", "L1"),
    asn("S2", "core", "The image of an enlargement lies on the opposite side of the centre from the object.", "Sometimes", "M4", "Understanding check (2.1 b)", "L3, L4"),
    asn("S3", "both", "When a figure is enlarged, each of its angles stays the same size.", "Always", "M2", "Understanding check (2.1 a)", "L1"),
    asn("S4", "core", "If the linear scale factor is k, the volume scale factor is 3k.", "Never", "M7", "Understanding check (2.1 d)", "L6"),
    asn("S5", "ess", "When the linear scale factor is 3, the area scale factor is also 3.", "Never", "M6", "Understanding check (2.1 c)", "L5"),
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", "M7"), ("Otieno", None), ("Both of them", "M7"), ("Neither of them", "calc")], "2.1 d", "L6"),
    w2("2.1 d", "L6"),
]

W1 = dict(intro="A water tank holds 100 litres. A similar tank is twice as high (every length is twice as long). Two learners worked out how much the bigger tank holds.",
          cols=[("Wanjiru’s working", ["Every length is 2 times as long,", "so the volume is 2 times as big:", "100 × 2 = 200 litres."]),
                ("Otieno’s working", ["Volume scale factor = 2³ = 8,", "so the volume is 8 times as big:", "100 × 8 = 800 litres."])])

PAPERS = {
    "core": dict(name="Core", long="Core Mathematics", mins=35, sections=[
        ("Similar Figures and Enlargement", ["I1", "I2", "I3", "I4", "I5", "I6"]),
        ("Scale Factors for Area, Volume and Real Life", ["A1", "A2", "V1", "V2", "R1", "P1", "P2"]),
        ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]), ("Who Is Right?", ["W1", "W2"])]),
    "ess": dict(name="Essential", long="Essential Mathematics", mins=30, sections=[
        ("Similar Figures and Enlargement", ["I1", "I2", "I3", "I5", "I6", "I7"]),
        ("Scale Factors for Area, Volume and Real Life", ["A1", "V1", "R1", "P1"]),
        ("Always, Sometimes or Never True?", ["S1", "S3", "S5"]), ("Who Is Right?", ["W1", "W2"])])}

NUM = {"I2": [9, 0.4, 2.5, 90], "A1": [36, 15, 324, 108], "A2": [20, 10, 80, 5], "P1": [8, 800, 0.02, 80], "P2": [5, 50, 0.05, 0.5]}

def check():
    assert F(4, 6) == F(8, 12) and F(4, 6) != F(10, 12) and F(4, 6) != F(4, 9) and F(4, 6) != F(5, 7)
    assert 15 / 6 == 2.5 and 15 - 6 == 9 and 6 / 15 == 0.4 and 15 * 6 == 90
    assert (3 * 2, 2 * 2) == (6, 4) and (3 + 2, 2 + 2) == (5, 4) and (3 * 2, 2) == (6, 2) and (3 / 2, 2 / 2) == (1.5, 1)
    c, p, k = (1, 1), (2, 3), 3
    assert tuple(c[i] + k * (p[i] - c[i]) for i in range(2)) == (4, 7)
    assert (k * p[0], k * p[1]) == (6, 9) and (k * p[0] + c[0], k * p[1] + c[1]) == (7, 10)
    assert 12 * 3 ** 2 == 108 and 12 * 3 == 36 and 12 + 3 == 15 and 12 * 3 ** 3 == 324
    assert 40 * F(1, 2) ** 2 == 10 and 40 * F(1, 2) == 20 and 40 * 2 == 80 and 40 * F(1, 2) ** 3 == 5
    assert (2 ** 2, 2 ** 3) == (4, 8) and 3 * 2 == 6
    assert F(8, 27) == F(2, 3) ** 3 and F(4, 9) == F(2, 3) ** 2
    assert F(1, 9) == F(1, 3) ** 2 and 9 / 2 == 4.5 and 9 ** 2 == 81
    assert 4 * 200 == 800 and 800 / 100 == 8 and 4 / 200 == 0.02
    assert 50000 / 100 / 1000 == 0.5 and 50000 / 100 == 500            # 1 cm = 500 m = 0.5 km
    assert 100 * 2 ** 3 == 800 and 100 * 2 == 200
    assert 3 ** 2 == 9 and 3 ** 2 != 3

PAPER_NOTE = "Negative scale factors (I4, S2), the reduction A2, the cube-root question V2, the map scale P2 and the statement S4 are Core only."
NOT_TESTED = "Not tested on paper: constructing images with ruler and set square, and the model-building project (Lessons 3, 7 and 8). Enlargement is tested through coordinates and properties; the only sketch is I2 (two similar triangles, teacher reply r3 #8). Check the constructions in the lessons."
HOW_BULLETS = [
    "Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
    "“Which working…?” (I3) shows whether a right answer came from the right method.",
    "True / False (I7, Essential only) checks four statements about similar figures and scale factors.",
    "Always / Sometimes / Never tests understanding, not procedure.",
    "Who is right? (W1, W2) is the only written answer.",
    "Real-life questions (P1 a school plan, P2 a map, W1 a water tank) apply scale factors to Kenyan situations. Every figure is described in words or by coordinates; I2 also has a small sketch (teacher reply r3 #8)."]
MAP_NOTE = "Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 2.1 (a to f). Lesson numbers are the Core lessons of the 8-lesson unit (Lessons 1 to 8). Lesson 8 has no question (see the Build Log). Essential lesson numbers are not shown: the Maths leads will add them."
NOTES = [
    ("Section 1: Similar Figures and Enlargement", "Whether learners know what makes figures similar, find a linear scale factor, and locate an image on the Cartesian plane (and, on Core, with a negative factor).",
     "Adding instead of multiplying (M1); thinking equal angles alone are enough, or that angles change (M2); the scale factor upside down (M3); the sign of the factor ignored (M4, Core); adding the scale factor to the coordinates or ignoring the centre (M5).",
     "Lessons 1 to 4. Ask: “Do the sides grow by the same amount or by the same multiple?”"),
    ("Section 2: Scale Factors for Area, Volume and Real Life", "Whether learners use k, k² and k³ for length, area and volume, go backwards from an area or volume ratio, and read a plan or map scale.",
     "Area or volume scaled like length (M6, M7); the wrong way between the factors (M8); a scale converted wrongly (M9).",
     "Lessons 5 to 7. Ask: “How many small squares (or cubes) fit in the big one?”"),
    ("Always / Sometimes / Never", "Understanding behind the procedures. Core: S1 and S2 are “Sometimes”, S3 is “Always”, S4 is “Never”. Essential: S1 is “Sometimes”, S3 is “Always”, S5 is “Never”.",
     "S1: learners who say “Always” think equal angles alone give similar figures (M2). S2: negative factors (M4). S4 and S5: M7 and M6.",
     "Ask: “Can you find an example that breaks the rule?” (a 2 cm by 4 cm and a 3 cm by 3 cm rectangle for S1)."),
    ("Who Is Right?", "Whether learners see that volume scales as k³, not k, and can check with a small example.",
     "Learners who choose Wanjiru or “Both” multiply the volume by the linear scale factor only (M7).",
     "Lesson 6: use 1 m and 2 m cubes; eight small cubes fill the big one.")]
LEVEL_INTRO = "Give each learner a level for each of the two main sections and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The Always / Sometimes / Never and Who Is Right? lines are few and count in the whole-paper level only."
LEVEL_SECS = [("Similar Figures and Enlargement, Core", "core", "Similar"), ("Similar Figures and Enlargement, Essential", "ess", "Similar"),
              ("Scale Factors for Area, Volume and Real Life, Core", "core", "Scale"), ("Scale Factors for Area, Volume and Real Life, Essential", "ess", "Scale")]
W2_RUBRIC = ["1 point: says Wanjiru multiplied the volume by the linear scale factor only (2), although all three lengths are doubled.",
             "1 point: gives the reason: volume scales as the cube of the linear scale factor, so the factor is 2 × 2 × 2 = 8.",
             "1 point: shows a check with a small example: a cube of edge 1 m and a cube of edge 2 m; eight 1 m cubes fill the 2 m cube, so the volume is 8 times as big (100 × 8 = 800 litres)."]

FILES_ROWS = [
    ["KICD", "data/raw/curriculum_pdfs/Grade10_Mathematics_Curriculum.pdf, Strand 2.0, Sub-Strand 2.1; the outcomes a) to f) as printed in generators/data/math_2_1_data.js (UNIT.learningOutcomes)."],
    ["Essential plan", "generators/data/essmath_2_1_data.js (unit ARES-U-3B38YBRX, 12 lessons, read only) was used ONLY to check the Essential scope. Its outcomes: properties of similar figures, centre and linear scale factor, drawing the image, area and volume scale factors, applications. Its materials are not in the repository, so no Essential question was matched to an Essential lesson."]]
KICD_PARA = "KICD outcomes a) to f). Outcome b (construct the image) cannot be tested with a ruler and set square on this paper, so it is tested through the Cartesian plane (coordinates) and the properties of the image. The centre of enlargement as an idea is tested only through coordinates (I5, I6). Outcome f is an attitude and is not scored."
KICD_ROWS = [
    ["a) centre of enlargement and linear scale factor", "L1, L2", "Yes: similar figures and the scale factor; the centre only through coordinates", "I1, I2, I3, I7, S1, S3"],
    ["b) construct the image given the centre and scale factor", "L3, L4", "Partly: coordinates and properties; no construction on paper", "I4, I5, I6, S2"],
    ["c) area and volume scale factors", "L5, L6", "Yes", "A1, A2, V2, R1, I7, S5"],
    ["d) relate the linear, area and volume scale factors", "L5, L6", "Yes", "V1, V2, R1, S4, W1, W2"],
    ["e) apply similarity and enlargement in real life", "L2, L7", "Yes", "P1, P2, W1"],
    ["f) appreciate similarity and enlargement", "L1 to L8", "Not scored (an attitude)", "—"]]
CODE_ORIGIN = "Nine misconception codes (M1 to M9) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. They come from the Observable indicators and teacher moves in the unit: M1 (Lesson 1: 10 − 4 = 6 instead of dividing), M2 (Lessons 1 and 2), M3 (Lessons 2 and 4: object ÷ image), M4 (Lessons 3 and 4: negative factor), M5 (Lesson 4: doubling only one coordinate, centre not the origin), M6 and M7 (Lessons 5 and 6: area doubles, volume doubles), M8 (Lessons 5 to 7: square and cube roots), M9 (Lessons 2 and 7: the 1 : 200 plan and 1 : 50 000 map)."
REAL_LIFE = "Real-life items: P1 (a school plan, scale 1 : 200), P2 (a map, scale 1 : 50 000), W1 (a water tank). The other items are clean worked problems."
MISC_BULLETS = [
    "Formulas and meanings GIVEN: none. The rules scale factor = image ÷ object, area scale factor = k² and volume scale factor = k³ are the ideas tested (guide v0.4, Section 6). Constants: none.",
    "Notation: coordinates (3, 2) on one line; ratios written with a spaced colon (1 : 9); scale 1 : 200; the minus sign is the true minus."]
PROBS = [
    "1. Construction (outcome b). KICD asks learners to construct the image. A ruler-and-set-square construction cannot be marked on a circle-the-answer sheet and the guide prefers no diagrams. Enlargement is tested through coordinates and the properties of the image. Recorded as partly tested.",
    "2. Lesson 8 (project presentations, exhibition and final explanation) is taught as group work and has no question.",
    "3. Negative scale factors (Lessons 3 and 4) are Core only here. The Essential plan names positive scale factors and enlargements smaller than the object (essmath_2_1, Lesson 3); a negative factor is not named.",
    "4. L.S.F, A.S.F and V.S.F. The unit writes the abbreviations with full stops; the test writes the words in full.",
    "5. Lesson 7 uses a 1 : 50 000 map (Kisumu to Ahero). P2 asks only what 1 cm on such a map stands for, using the lesson’s own scale, and does not repeat the lesson’s distances.",
    "6. The unit describes diagrams (the two tanks, the school plan); the test uses none."]
ASSUMPTIONS = [
    "ASSUMPTION FOR THE MATHS LEADS TO CHECK (Essential scope): the Essential plan essmath_2_1 (12 lessons) names similar figures, the centre and the scale factor, drawing images, area and volume scale factors and applications; Lesson 3 asks whether a positive enlargement can make a figure smaller, and Lesson 4 what changes when the centre is not the origin. The Essential paper therefore keeps I1 to I3, I5, I6, A1, V1, R1, P1, S1, S3, W1. Negative scale factors (I4, S2), the reduction A2, V2 (volumes to heights), the map P2 and S4 are Core only. Essential-only items: I7 (True/False) and S5 (area scale factor is not the linear factor). The leads must confirm that Essential learners meet a centre that is not the origin (I6) . R1 needs a square root only; no cube root is on the Essential paper.",
    "ASSUMPTION: the true length 800 cm in P1 is asked in metres (8 m), as the lesson does."]
INVENTED = [
    ["I1", "rectangle 4 cm by 6 cm", "Ratio 2 : 3. 8 by 12 is ×2 (similar). 10 by 12 (+6 each, M1), 4 by 9 (a rectangle, M2), 5 by 7 (+1, M1)."],
    ["I2, I3", "6 cm and 15 cm", "15 ÷ 6 = 2.5. 9 = 15 − 6 (M1); 0.4 = 6 ÷ 15 (M3); 90 = 15 × 6 (slip)."],
    ["I4", "scale factor −2", "Twice as long, on the opposite side of O. Half as long, same side or two units shorter (all M4)."],
    ["I5", "(3, 2), factor 2, origin", "(6, 4). (5, 4) adds 2 (M5); (6, 2) scales one coordinate (M5); (1.5, 1) halves (M3)."],
    ["I6", "C(1, 1), factor 3, P(2, 3)", "(1, 1) + 3 × (1, 2) = (4, 7). (6, 9) ignores the centre; (7, 10) adds the centre after scaling (both M5); (3, 5) uses factor 2 (slip)."],
    ["I7", "four statements", "All squares are similar (T); all rectangles similar (F); volume ×8 when lengths double, not ×2 (F); area ×9 when lengths ×3 (T). Keys T F F T."],
    ["A1", "12 cm², factor 3", "12 × 9 = 108. 36 = 12 × 3 (M6); 15 = 12 + 3 (M1); 324 = 12 × 27 (M7)."],
    ["A2", "40 cm², factor 1/2", "40 × 1/4 = 10. 20 (×1/2, M6); 80 (×2, M3); 5 (×1/8, M7)."],
    ["V1", "factor 2", "ASF 4, VSF 8. 4 and 6 (3k, M7); 2 and 4 (M6); 8 and 4 (swapped, M8)."],
    ["V2", "8 : 27", "(2 : 3)³ = 8 : 27. 8 : 27 and 4 : 9 (M8); 3 : 2 (M3)."],
    ["R1", "1 : 9", "Lengths 1 : 3. 1 : 9, 1 : 81 and 1 : 4.5 (M8)."],
    ["P1", "scale 1 : 200, 4 cm", "4 × 200 = 800 cm = 8 m. 800 and 80 (M9); 0.02 = 4 ÷ 200 (M3). Invented plan."],
    ["P2", "scale 1 : 50 000", "50 000 cm = 500 m = 0.5 km. 5 and 50 (M9); 0.05 (slip)."],
    ["S1 to S5", "angles, negative factor, volume, area", "S1: rectangles of different shape, but triangles with equal angles are similar. S2: positive factors stay on the same side. S3: angles do not change. S4: volume scale factor is k³. S5: area scale factor is 9."],
    ["W1, W2", "100 litres, tank twice as high", "2³ = 8, so 800 litres. Wanjiru’s 200 uses ×2 (M7). Invented tank."]]
JUDGE = [
    "Essential scope (Section 5): do Essential learners meet a centre that is not the origin (I6) and the area scale factor as the square of the linear one (A1, R1, I7 iv, S5)? Is the reduction A2 also in the Essential plan?",
    "Size: 18 (Core) and 17 (Essential) circled lines because of the 85% rule. Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
    "Learners do not draw on this paper, so constructions are not tested (Section 4, problem 1). Is describing an enlargement by coordinates acceptable for outcome b?",
    "V2 (a cube root without a calculator) uses 8 : 27 only. Is that within Core?",
    "S2 (the image is on the opposite side of the centre, “Sometimes”) is a hard understanding item. Keep or replace?",
    "W2: is the 3-point rubric (name, reason, check by a small example) easy to mark?",
    "Time check: take each paper yourself; on first use record how long learners actually took. Claude has not timed any learner."]
NOT_REACHED = "Lessons-covered map. Reached: Lessons 1 to 7. NOT reached by any question: Lesson 8 (project presentations, model exhibition and unit consolidation). Lesson 3 (construction on plain paper) is reached only by I4 and S2 through the properties of the image, not through a construction. Lesson 7 is reached by P1, P2 and the real-life context."
GUIDE_ISSUES = [
    "1. The question-map column says “Lessons”; the Essential lesson numbers are not given because the Essential plan materials are not in the repository.",
    "2. The guide asks for black-and-white diagrams “described in words”. For enlargement and reflection it is safer to describe by coordinates and use no diagram; the guide should say so."]

if __name__ == "__main__":
    E.main(sys.modules[__name__])
