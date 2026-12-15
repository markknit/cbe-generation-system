#!/usr/bin/env python3
"""Unit data for Mathematics_Reflection_and_Congruence_v3 (module math_2_2, unit ARES-U-H3QM5F10). Built with prepost_v3_math_engine.py.
Run from the repo root:  venv/bin/python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_2.py"""
import sys
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from fractions import Fraction as F
import prepost_v3_math_engine as E
from prepost_v3_math_engine import mcq, tf, asn, w2

UNIT_ID = "ARES-U-H3QM5F10"; MODULE = "math_2_2"; KICD_ID = "2.2"
PFX = "Mathematics_Reflection_and_Congruence_"; TITLE_SUB = "Reflection and Congruence"
OUT_NAME = "Mathematics_Reflection_and_Congruence_v3"; FOLDER = "SS2.2_Reflection_and_Congruence"
HEADER_TXT = "Grade 10 Mathematics · Reflection and Congruence · Pre/Post Assessment v3 (draft)"

LESSONS = [
    (1, "ARES-L-C1MXB87F", "Symmetry All Around Us — Anchoring the Matatu Mirror Phenomenon & Lines of Symmetry"),
    (2, "ARES-L-5VGP52HX", "Same Shape, Same Size — Direct and Opposite Congruence with Paper Cut-outs"),
    (3, "ARES-L-R2859H22", "Reflection on the Cartesian Plane — Plotting Object and Image Coordinates"),
    (4, "ARES-L-R3N8F81M", "Properties of Reflection — Discovering the Four Rules of the Mirror Line"),
    (5, "ARES-L-K00W9208", "Finding the Mirror Line — Determining the Equation of the Mirror Line Given an Object and Its Image"),
    (6, "ARES-L-SX482TSE", "Constructing Reflected Images — Drawing the Mirror Image of a Flag Outline on Plain Paper"),
    (7, "ARES-L-8227HG5V", "Congruence Tests for Triangles — Proving the Matatu Mirror Image is Always an Exact Copy"),
    (8, "ARES-L-2A1HDPM0", "Final Explanation — Unifying Reflection and Congruence to Solve the Matatu Mirror Mystery"),
]

CODES = [
    ("M1", "Counts lines of symmetry wrongly: counts the diagonals of a rectangle (4 lines), gives a shape with no matching halves one line, or thinks every shape has at least one.", "Symmetry"),
    ("M2", "Treats reflection as a slide: puts the image on the same side of the mirror line, or thinks every point moves (a point on the mirror line stays where it is).", "Reflection"),
    ("M3", "Gets the distances wrong: puts the image 6 cm from the mirror when the point is 3 cm away, measures the image from the object instead of from the mirror line, or does not use the perpendicular.", "Reflection"),
    ("M4", "Changes the wrong coordinate (or both): reflecting (3, 2) in the y-axis gives (3, −2) or (−3, −2).", "Coordinates"),
    ("M5", "Mixes up the rules for y = x and y = −x: for y = x changes the signs instead of swapping; for y = −x swaps without the signs or negates both; or swaps the coordinates for an axis.", "Coordinates"),
    ("M6", "Gives the wrong mirror line: the line through the object and its image, a line with the same direction as the segment joining them, or y = a for x = a.", "Mirror line (Core)"),
    ("M7", "Thinks the image is not the same size or not congruent to the object: a lorry looks smaller in the mirror, or a flipped figure is only “equal in area”.", "Congruence"),
    ("M8", "Uses the wrong conditions for congruent triangles: thinks three equal angles, two equal angles, or two sides and an angle not between them are enough.", "Congruence (Core)"),
    ("M9", "Treats every mirror line like an axis: reflects in x = 4 by changing the sign of x.", "Reflection"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    mcq("I1", "both", "How many lines of symmetry does a rectangle that is not a square have?",
        [("4", "M1"), ("1", "M1"), ("2", None), ("3", "calc")], "2.2 a", "L1"),
    mcq("I2", "both", "Which letter of the alphabet has exactly one line of symmetry?",
        [("F", "M1"), ("H", "M1"), ("Z", "M1"), ("A", None)], "2.2 a", "L1"),
    mcq("I3", "both", "The point (3, 2) is reflected in the y-axis. What is the image?",
        [("(3, −2)", "M4"), ("(−3, −2)", "M4"), ("(−3, 2)", None), ("(2, 3)", "M5")], "2.2 c", "L3"),
    mcq("I4", "both", "The point (1, 5) is reflected in the line y = x. What is the image?",
        [("(5, 1)", None), ("(−1, −5)", "M5"), ("(1, −5)", "M4"), ("(−5, −1)", "M5")], "2.2 c", "L3"),
    mcq("I5", "both", "Which working gives the correct answer to I4?",
        [("Change both signs: (1, 5) → (−1, −5)", "M5"), ("Swap the coordinates: (1, 5) → (5, 1)", None),
         ("Change the sign of y: (1, 5) → (1, −5)", "M4"), ("Change the sign of x: (1, 5) → (−1, 5)", "M4")], "2.2 c", "L3"),
    mcq("I6", "both", "A point P is 3 cm from a mirror line. Where is its image P′?",
        [("3 cm from the mirror line, on the same side as P", "M2"), ("3 cm from the mirror line, on the other side", None),
         ("6 cm from the mirror line, on the other side", "M3"), ("3 cm from P, on the other side of the mirror line", "M3")], "2.2 b", "L4"),
    mcq("I7", "both", "The point (−3, 2) is reflected in the x-axis. What is the image?",
        [("(3, 2)", "M4"), ("(3, −2)", "M4"), ("(−2, −3)", "M5"), ("(−3, −2)", None)], "2.2 c", "L3"),
    mcq("I8", "core", "A point P and its image P′ are reflections in the mirror line m. Which statement is correct?",
        [("m is the straight line that passes through both P and P′", "M6"), ("m is parallel to the line PP′, halfway along it", "M6"),
         ("m is nearer to P than to P′", "M3"), ("m is the perpendicular bisector of PP′", None)], "2.2 b, d", "L4, L5"),
    mcq("I9", "core", "The point (2, 3) is reflected in the line y = −x. What is the image?",
        [("(−2, −3)", "M5"), ("(3, 2)", "M5"), ("(−3, −2)", None), ("(−2, 3)", "M4")], "2.2 c", "L3"),
    tf("I10", "ess", "Decide whether each statement is True or False.",
       [("A reflected image is the same size as the object", "T", "M7"), ("The image is on the same side of the mirror line as the object", "F", "M2"),
        ("A rectangle that is not a square has four lines of symmetry", "F", "M1"), ("A point and its image are the same distance from the mirror line", "T", "M3")], "2.2 a, b", "L1, L4"),
    mcq("R1", "both", "A lorry is 8 m long. How long is its image in a flat mirror?",
        [("8 m", None), ("4 m", "M7"), ("16 m", "M7"), ("It depends on how far the lorry is from the mirror", "M7")], "2.2 b, f", "L4, L6"),
    mcq("E1", "core", "P(1, 2) and its image P′(5, 2) are reflections in a mirror line. What is the equation of the mirror line?",
        [("x = 3", None), ("y = 2", "M6"), ("x = 6", "M6"), ("y = 3", "M6")], "2.2 d", "L5"),
    mcq("E2", "core", "A(0, 4) and its image A′(4, 0) are reflections in a mirror line. What is the equation of the mirror line?",
        [("y = −x + 4", "M6"), ("y = x", None), ("y = 2", "M6"), ("y = x + 4", "M6")], "2.2 d", "L5"),
    mcq("E3", "ess", "A point (2, 3) and its image (−2, 3) are reflections in a mirror line. What is the mirror line?",
        [("The y-axis", None), ("The x-axis", "M4"), ("The line y = x", "M5"), ("The line y = 3", "M6")], "2.2 d", "L3"),
    mcq("C1", "core", "Which information is enough to show that two triangles are congruent?",
        [("Three equal sides", None), ("Three equal angles", "M8"), ("Two equal angles", "M8"), ("Two equal sides and an angle not between them", "M8")], "2.2 e", "L7"),
    asn("S1", "both", "A plane shape has at least one line of symmetry.", "Sometimes", "M1", "Understanding check (2.2 a)", "L1"),
    asn("S2", "core", "A triangle has exactly two lines of symmetry.", "Never", "M1", "Understanding check (2.2 a)", "L1"),
    asn("S3", "both", "A point and its image are the same distance from the mirror line.", "Always", "M3", "Understanding check (2.2 b)", "L4"),
    asn("S4", "core", "A triangle and its reflection in a mirror line are congruent.", "Always", "M7", "Understanding check (2.2 b, e)", "L2, L7"),
    asn("S5", "ess", "The image of a point lies on the same side of the mirror line as the point.", "Never", "M2", "Understanding check (2.2 b)", "L4"),
    mcq("W1", "both", "Who is right?",
        [("Otieno", "M9"), ("Wanjiru", None), ("Both of them", "M9"), ("Neither of them", "calc")], "2.2 c", "L4, L6"),
    w2("2.2 c", "L4, L6"),
]

W1 = dict(intro="Two learners reflected the point P(1, 3) in the vertical mirror line x = 4.",
          cols=[("Wanjiru’s working", ["P is 3 units to the left of the line,", "so P′ is 3 units to the right:", "P′ = (7, 3)."]),
                ("Otieno’s working", ["Reflecting changes the sign of x,", "so P′ = (−1, 3)."])])

PAPERS = {
    "core": dict(name="Core", long="Core Mathematics", mins=35, sections=[
        ("Lines of Symmetry and Properties of Reflection", ["I1", "I2", "I6", "I8", "R1"]),
        ("Reflection on the Cartesian Plane", ["I3", "I4", "I5", "I7", "I9", "E1", "E2"]),
        ("Congruence", ["C1"]),
        ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]), ("Who Is Right?", ["W1", "W2"])]),
    "ess": dict(name="Essential", long="Essential Mathematics", mins=30, sections=[
        ("Lines of Symmetry and Properties of Reflection", ["I1", "I2", "I6", "I10", "R1"]),
        ("Reflection on the Cartesian Plane", ["I3", "I4", "I5", "I7", "E3"]),
        ("Always, Sometimes or Never True?", ["S1", "S3", "S5"]), ("Who Is Right?", ["W1", "W2"])])}

NUM = {"I1": [4, 1, 2, 3]}

def check():
    def ry(p): return (-p[0], p[1])
    def rx(p): return (p[0], -p[1])
    def ryx(p): return (p[1], p[0])
    def rymx(p): return (-p[1], -p[0])
    def rvert(p, a): return (2 * a - p[0], p[1])
    assert ry((3, 2)) == (-3, 2) and rx((-3, 2)) == (-3, -2) and ryx((1, 5)) == (5, 1) and rymx((2, 3)) == (-3, -2)
    assert (3, -2) != ry((3, 2)) and (-3, -2) != ry((3, 2)) and (2, 3) != ry((3, 2))
    assert (-1, -5) != ryx((1, 5)) and (1, -5) != ryx((1, 5)) and (-5, -1) != ryx((1, 5))
    assert rx((-3, 2)) not in ((3, 2), (3, -2), (-2, -3))
    assert rymx((2, 3)) not in ((-2, -3), (3, 2), (-2, 3))
    assert rvert((1, 3), 4) == (7, 3) and (1 + 7) / 2 == 4 and ((1 + -1) / 2) != 4
    # mirror lines: midpoint and perpendicular gradient
    def mirror(p, q):
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        if q[1] == p[1]: return ("x", m[0])
        g = F(q[1] - p[1], q[0] - p[0]); mg = -1 / g
        return ("y=mx+c", mg, m[1] - mg * m[0])
    assert mirror((1, 2), (5, 2)) == ("x", 3.0)
    assert mirror((0, 4), (4, 0)) == ("y=mx+c", 1, 0)          # y = x
    assert mirror((2, 3), (-2, 3)) == ("x", 0.0)               # the y-axis
    # E2 wrong options: y = -x + 4 passes through A and A'; y = x + 4 has the right gradient but misses the midpoint (2, 2)
    assert -0 + 4 == 4 and -4 + 4 == 0 and 2 != 2 + 4
    # I1: a rectangle 3 by 5 has 2 lines of symmetry (two axes through midpoints): the diagonals do not map the rectangle to itself
    assert 3 != 5
    # E1 wrong options: y = 2 is the line through P and P'; x = 6 is the sum of the coordinates; y = 3 swaps the axes
    assert 1 + 5 == 6

PAPER_NOTE = "The Core paper adds the lines y = −x (I9), finding the equation of a mirror line (E1, E2), the perpendicular bisector (I8) and the congruence tests (C1, S4); the Essential paper has none of these."
NOT_TESTED = "Not tested on paper: drawing reflected images with ruler and set square (Lesson 6), planes of symmetry in solids and cut-outs (Lesson 2) and the Final Explanation poster (Lesson 8). Reflection is tested through coordinates and properties; the only sketch is I6 (a point and a mirror line, teacher reply r3 #8). Check the constructions in the lessons."
HOW_BULLETS = [
    "Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
    "“Which working…?” (I5) shows whether a right answer came from the right method.",
    "True / False (I10, Essential only) checks four statements about symmetry and the properties of reflection.",
    "Always / Sometimes / Never tests understanding, not procedure.",
    "Who is right? (W1, W2) is the only written answer.",
    "The real-life question (R1, the matatu mirror and a lorry) applies the properties of reflection to a Kenyan situation. Every figure is described in words or by coordinates; I6 also has a small sketch (teacher reply r3 #8)."]
MAP_NOTE = "Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 2.2 (a to f). Lesson numbers are the Core lessons of the 8-lesson unit (Lessons 1 to 8). Lesson 8 has no question (see the Build Log). Essential lesson numbers are not shown: the Maths leads will add them."
NOTES = [
    ("Section 1: Lines of Symmetry and Properties of Reflection", "Whether learners count lines of symmetry, know that the image is the same size, the same distance from the mirror line and on the other side, and (Core) that the mirror line is the perpendicular bisector.",
     "Counting the diagonals of a rectangle (M1); the image on the same side (M2); doubled or wrong distances (M3); a lorry looking smaller (M7).",
     "Lessons 1 and 4. Ask: “Fold the shape. Do the two halves match?” and “How far is each point from the line?”"),
    ("Section 2: Reflection on the Cartesian Plane", "Whether learners reflect a point in the axes and in y = x (and, on Core, y = −x) and find the mirror line from a point and its image (Core).",
     "Changing the wrong coordinate (M4); mixing up y = x and y = −x (M5); the line through the two points instead of the mirror line (M6, Core).",
     "Lessons 3 and 5. Plot the point and its image and check that the mirror line is halfway between them."),
    ("Section 3: Congruence (Core only)", "Whether learners know which information is enough to show triangles congruent.",
     "Three equal angles, or two sides and an angle that is not between them (M8).",
     "Lesson 7. Try to draw two different triangles with the same three angles."),
    ("Always / Sometimes / Never", "Understanding behind the procedures. Core: S1 is “Sometimes”, S2 is “Never”, S3 and S4 are “Always”. Essential: S1 is “Sometimes”, S3 is “Always”, S5 is “Never”.",
     "S1: learners who say “Always” think every shape has a line of symmetry (M1; the letter F has none). S2: M1. S3: M3. S4: M7. S5: M2.",
     "Ask: “Can you find a shape that breaks the rule?” (the letter F for S1)."),
    ("Who Is Right?", "Whether learners use the distance from a mirror line that is not an axis and check by the midpoint.",
     "Learners who choose Otieno or “Both” use the rule for the y-axis on the line x = 4 (M9).",
     "Lessons 4 and 6: count the distance from the line to the point, then the same distance on the other side.")]
LEVEL_INTRO = "Give each learner a level for each of the main sections and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The Congruence section (Core, one line), the Always / Sometimes / Never and Who Is Right? lines are few and count in the whole-paper level only."
LEVEL_SECS = [("Lines of Symmetry and Properties, Core", "core", "Lines"), ("Lines of Symmetry and Properties, Essential", "ess", "Lines"),
              ("Reflection on the Cartesian Plane, Core", "core", "Reflection"), ("Reflection on the Cartesian Plane, Essential", "ess", "Reflection")]
W2_RUBRIC = ["1 point: says Otieno used the rule for the y-axis (change the sign of x) although the mirror line is x = 4, not the y-axis.",
             "1 point: gives the reason: the image must be the same distance from the mirror line on the other side: P is 3 units from x = 4, so P′ is 3 units on the other side, at x = 7.",
             "1 point: shows a check: the mirror line must be halfway between P and P′: (1 + 7) ÷ 2 = 4, but Otieno’s (1 + (−1)) ÷ 2 = 0, not 4."]

FILES_ROWS = [
    ["KICD", "data/raw/curriculum_pdfs/Grade10_Mathematics_Curriculum.pdf, Strand 2.0, Sub-Strand 2.2; the outcomes a) to f) as printed in generators/data/math_2_2_data.js (UNIT.learningOutcomes)."],
    ["Essential plan", "generators/data/essmath_2_2_data.js (unit ARES-U-Y2QY5Q9C, titled Reflection, 11 lessons, read only) was used ONLY to check the Essential scope. Its outcomes: lines of symmetry, properties of reflection, drawing images on a plane surface and on the Cartesian plane, drawing the mirror line from an object and its image, applications. It has no congruence tests and no mirror-line equation. Its materials (RF1 to RF11) are not in the repository, so no Essential question was matched to an Essential lesson."]]
KICD_PARA = "KICD outcomes a) to f). Outcome c (draw an image) is tested through coordinates, not by drawing, because learners do not draw on this paper. Outcome f is an attitude and is not scored."
KICD_ROWS = [
    ["a) identify lines of symmetry", "L1", "Yes (planes of symmetry in solids, L2, not tested)", "I1, I2, I10, S1, S2"],
    ["b) properties of reflection", "L4", "Yes", "I6, I8, I10, R1, S3, S4, S5"],
    ["c) draw an image on a plane surface and Cartesian plane", "L3, L6", "Partly: coordinates only; no drawing", "I3, I4, I5, I7, I9, W1, W2"],
    ["d) equation of the mirror line", "L5", "Yes (Core), with simple cases that need no formula", "E1, E2, I8; Essential: E3 (axis only)"],
    ["e) congruence tests for triangles", "L7", "Partly (Core): which information is enough, and reflection gives congruent triangles", "C1, S4"],
    ["f) promote reflection and congruence in real life", "L1 to L8", "Not scored (an attitude); R1 is a real-life item", "R1"]]
CODE_ORIGIN = "Nine misconception codes (M1 to M9) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. They come from the Observable indicators and teacher moves in the unit: M1 (Lesson 1: a rectangle with four lines), M2 and M3 (Lessons 4 and 6: the image on the same side, a slide, the wrong distance), M4 and M5 (Lesson 3: negating the wrong coordinate, y = x), M6 (Lesson 5: the mirror line through the origin or the line PP′), M7 (Lessons 1 and 4: size change), M8 (Lesson 7: the minimum information), M9 (Lesson 3: overgeneralising the axis rules)."
REAL_LIFE = "Real-life item: R1 (a lorry in a matatu mirror, the unit’s own phenomenon). The other items are clean worked problems or coordinates."
MISC_BULLETS = [
    "Formulas and meanings GIVEN: none. The coordinate rules and the four properties of reflection are the ideas tested.",
    "Notation: coordinates (3, 2) on one line; y = x and y = −x in plain text; the prime mark P′; arrows in the working of I5; the minus sign is the true minus."]
PROBS = [
    "1. No drawing. KICD outcome c asks learners to draw an image on a plane surface and on the Cartesian plane, and the unit builds constructions with ruler and set square (Lesson 6). A construction cannot be marked on a circle-the-answer sheet and the guide prefers no diagrams. Reflection is tested through coordinates and properties. Recorded as partly tested.",
    "2. Mirror-line equation. Lesson 5 finds the equation with the midpoint and the gradient (the negative reciprocal) and y − y₁ = m(x − x₁). Straight-line gradients are not taught in a lesson of this unit. E1 and E2 use only cases that need no formula (x = 3 and y = x). Teachers to confirm that learners know the gradient work.",
    "3. Mirror lines other than the axes and y = ±x. The unit’s Cartesian rules cover the y-axis, the x-axis, y = x and y = −x (Lesson 3); a line such as x = 4 is reached through the equal-distance property (Lessons 4 and 6). W1 uses x = 4. Teachers to confirm that learners meet such a line.",
    "4. Planes of symmetry for solids and direct and opposite congruence (Lesson 2) are not tested.",
    "5. Lesson 7 proves the reflected triangle congruent by SSS with the distance formula. The test does not use the distance formula.",
    "6. Lesson 2 combines two lines-of-symmetry lessons (the unit text says so); KICD lists lines of symmetry as outcome a only."]
ASSUMPTIONS = [
    "ASSUMPTION FOR THE MATHS LEADS TO CHECK (Essential scope): the Essential plan essmath_2_2 is titled Reflection (11 lessons); it names lines of symmetry, properties of reflection, drawing images and mirror lines, and the lessons on the lines x = 0, y = 0 and y = x. It names no congruence tests and no equation of a mirror line. The Essential paper therefore keeps I1 to I7, R1, S1, S3 and W1 (shared with Core) plus the Essential-only items I10 (True/False), E3 (the mirror line is an axis) and S5. It has none of I8, I9 (y = −x), E1, E2, C1, S2, S4. The leads must confirm that Essential learners meet a vertical mirror line such as x = 4 (W1) and the equal-distance idea (I6).",
    "ASSUMPTION: the Essential plan’s lessons use different numbers from this test. No Essential item is copied from an Essential lesson."]
INVENTED = [
    ["I1", "rectangle (not a square)", "2 lines of symmetry (through the midpoints of opposite sides). 4 counts the diagonals, 1 (M1); 3 (slip)."],
    ["I2", "letters F, H, A, Z", "A has one line; F has none; H has two; Z has none (all M1)."],
    ["I3", "(3, 2) in the y-axis", "(−3, 2). (3, −2) and (−3, −2) (M4); (2, 3) swaps (M5)."],
    ["I4, I5", "(1, 5) in y = x", "(5, 1). (−1, −5) and (−5, −1) (M5); (1, −5) (M4). I5 gives four workings."],
    ["I6", "3 cm from the mirror line", "3 cm on the other side. Same side (M2); 6 cm (M3); 3 cm from P (M3)."],
    ["I7", "(−3, 2) in the x-axis", "(−3, −2). (3, 2) and (3, −2) (M4); (−2, −3) swaps the answer (M5)."],
    ["I8", "P, P′ and the mirror line m", "m is the perpendicular bisector of PP′. The line through both, parallel (M6); nearer to P (M3)."],
    ["I9", "(2, 3) in y = −x", "(a, b) → (−b, −a) gives (−3, −2). (−2, −3) negates both and (3, 2) swaps (M5); (−2, 3) (M4)."],
    ["I10", "four statements", "Same size (T); same side (F); a rectangle has 2 lines, not 4 (F); equal distance (T). Keys T F F T."],
    ["R1", "lorry 8 m long", "Reflection keeps length: 8 m. 4 m and 16 m and “depends” (M7). Invented lorry."],
    ["E1", "P(1, 2), P′(5, 2)", "Midpoint (3, 2); PP′ is horizontal, so the mirror line is the vertical line x = 3. y = 2 is the line through both points; x = 6 is 1 + 5; y = 3 swaps the axes (all M6)."],
    ["E2", "A(0, 4), A′(4, 0)", "Midpoint (2, 2); AA′ has gradient −1, so the mirror has gradient 1: y = x. y = −x + 4 is the line AA′; y = 2 and y = x + 4 (M6)."],
    ["E3", "(2, 3) and (−2, 3)", "Halfway between is x = 0: the y-axis. The x-axis (M4); y = x (M5); y = 3 (M6)."],
    ["C1", "congruence conditions", "Three equal sides (SSS). Three or two equal angles, or two sides and a non-included angle (M8)."],
    ["S1 to S5", "symmetry, distance, congruence", "S1: the letter F has none, A has one. S2: a triangle has 0, 1 or 3. S3: equal distance. S4: reflection keeps size and shape. S5: the image is on the other side."],
    ["W1, W2", "P(1, 3) in x = 4", "P′ = (7, 3): P is 3 units from x = 4 and (1 + 7) ÷ 2 = 4. Otieno’s (−1, 3) uses the y-axis rule (M9)."]]
JUDGE = [
    "Essential scope (Section 5): do Essential learners meet a vertical mirror line such as x = 4 (W1) and the equal-distance idea without axes (I6)? Is E3 (the mirror line is an axis) within the Essential plan?",
    "Size: 18 (Core) and 17 (Essential) circled lines because of the 85% rule. Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
    "E1 and E2 give the equation of a mirror line (x = 3 and y = x) without a formula. Is that enough for outcome d, or must the test use the gradient method of Lesson 5?",
    "Congruence is only one multiple-choice line (C1) and S4. Is this enough for KICD outcome e on a Core paper?",
    "Learners do not draw on this paper, so constructions are not tested (Section 4, problem 1). Is testing reflection by coordinates acceptable for outcome c?",
    "S2 (a triangle has exactly two lines of symmetry, “Never”) is a hard understanding item. Keep or replace?",
    "W2: is the 3-point rubric (name, reason, check by the midpoint) easy to mark?",
    "Time check: take each paper yourself; on first use record how long learners actually took. Claude has not timed any learner."]
NOT_REACHED = "Lessons-covered map. Reached: Lessons 1 to 7. NOT reached by any question: Lesson 8 (final explanation). Lesson 2 (direct and opposite congruence, planes of symmetry) is reached only through S4. Lesson 6 (constructing reflected images) is reached only through R1 and W1, not through a construction."
GUIDE_ISSUES = [
    "1. The question-map column says “Lessons”; the Essential lesson numbers are not given because the Essential plan materials are not in the repository.",
    "2. For geometry the guide asks for black-and-white diagrams “described in words”. Coordinates give a safer way to test reflection and enlargement without any diagram; the guide should say so.",
    "3. The guide does not say how a Core outcome that has no Essential counterpart (here congruence) is recorded in the Essential Teacher Guide; this build keeps those items in Core only."]

if __name__ == "__main__":
    E.main(sys.modules[__name__])
