#!/usr/bin/env python3
"""Essential_Mathematics_Reflection_v3 (module essmath_2_2, unit ARES-U-Y2QY5Q9C): ONE paper (Essential Mathematics, 30 minutes,
no calculator, no tables, same test pre and post). Batch 2 (P0 brief 20261213T070804Z-P1). EM geometry rules (scaling note,
data/cfu_pilot_2026-12-06/EM_GS_PILOT_2026-12-11.md): no diagrams (every figure and point in words or coordinates), "which working"
items set up a result without drawing it. Rules 1-3 and 6 (pi, angles, segments, chords) do not arise in this unit.
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_2.py"""
import sys, datetime
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-Y2QY5Q9C"
P = "ess"
LESSONS = [
    (1, "ARES-L-QXT8S80W", "Which folds establish a line of symmetry?"),
    (2, "ARES-L-PQP0580Y", "What does a plane reflection preserve?"),
    (3, "ARES-L-D3H70T88", "How can we draw a reflection without axes?"),
    (4, "ARES-L-DWCTGPWG", "Which coordinate changes across x=0?"),
    (5, "ARES-L-VB8KJ7V5", "Which coordinate changes across y=0?"),
    (6, "ARES-L-HSHSVF3W", "Why does y=x swap the coordinates?"),
    (7, "ARES-L-Q2RN8FQB", "Can we recover the missing mirror?"),
    (8, "ARES-L-PE6JJD2E", "Do all supplied pairs fit one reflection?"),
    (9, "ARES-L-4WYEHN8W", "How does reflection help a practical design?"),
    (10, "ARES-L-GK891KMH", "Which claims survive a construction audit?"),
    (11, "ARES-L-T35M5DFE", "Independent reflection construction and explanation"),
]
CODES = [
    ("M1", "Decides symmetry by the outline, not by folding: thinks every diagonal of a rectangle is a line of symmetry, or that two equal halves always make a line of symmetry.", "Symmetry"),
    ("M2", "Thinks a reflection changes size or distance: the image is nearer, farther, larger or smaller than the object, or the mirror is placed at the image instead of halfway.", "Properties of reflection"),
    ("M3", "Thinks a reflection keeps the orientation: the image is labelled the same way round (clockwise stays clockwise).", "Properties of reflection"),
    ("M4", "Does not use the perpendicular: measures the distance to the mirror along a slanted line, or takes any line through the midpoint as the mirror.", "Reflection on a plane surface"),
    ("M5", "Mixes up the mirror lines x = 0 and y = 0: changes the y-coordinate for a reflection in x = 0 (or the x-coordinate for y = 0), or names x = 0 as the x-axis.", "Cartesian plane"),
    ("M6", "Changes both signs for a reflection in an axis (a half-turn), instead of only one coordinate.", "Cartesian plane"),
    ("M7", "Gets the reflection in y = x wrong: changes the signs instead of swapping the coordinates, or swaps and also changes the signs.", "Cartesian plane"),
    ("M8", "Draws the wrong mirror line from a point and its image: takes the segment joining them, instead of its perpendicular bisector.", "Mirror lines"),
    ("M9", "Tests a reflection with one pair only: accepts a mirror because one point-image pair fits, without checking every pair (or thinks a point on the mirror moves).", "Mirror lines"),
    ("calc", "A slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: symmetry and properties (L1, L2)
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("Each diagonal of a rectangle that is not a square is a line of symmetry.", "F", "M1"),
                ("A square has 4 lines of symmetry.", "T", "M1"),
                ("In a flat mirror, the image is the same size as the object.", "T", "M2"),
                ("In a reflection, a point on the mirror line stays where it is.", "T", "M9")],
         outcome="a) lines of symmetry; b) properties of reflection", lessons="L1, L2"),
    mcq("R1", P, "A marker stands 30 cm in front of a flat mirror. It is moved back until it is 45 cm from the mirror. How far behind the mirror is its image now?",
        [("30 cm", "M2"), ("45 cm", None), ("90 cm", "calc"), ("15 cm", "M2")], "b) properties of reflection (equal distances)", "L2"),
    mcq("R2", P, "The corners of triangle ABC go A, B, C clockwise. The triangle is reflected in a line. How do the image corners A′, B′, C′ go?",
        [("Anticlockwise", None), ("Clockwise, because a reflection keeps everything", "M3"),
         ("Anticlockwise, but the image is smaller", "M2"), ("It depends on how far the triangle is from the line", "calc")],
        "b) properties of reflection (orientation)", "L2"),
    mcq("R3", P, "On plain paper (no axes), point P is 3 cm from the mirror line m. How should a learner place its image P′?",
        [("Go 3 cm past m along any slanted line", "M4"), ("Go 6 cm past m, on a line at right angles to m", "M2"),
         ("Mark P′ on the line m, 3 cm from the foot", "M2"), ("Go 3 cm past m on a line at right angles to m", None)],
        "c) draw an image on a plane surface", "L3"),
    # ---- Section 2: the Cartesian plane (L4 to L6)
    mcq("C1", P, "The point (4, 2) is reflected in the line x = 0. What is its image?",
        [("(−4, 2)", None), ("(4, −2)", "M5"), ("(−4, −2)", "M6"), ("(2, 4)", "M7")], "d) image on a Cartesian plane (x = 0)", "L4"),
    mcq("C2", P, "The point (−3, 5) is reflected in the line y = 0. What is its image?",
        [("(3, −5)", "M6"), ("(3, 5)", "M5"), ("(−3, −5)", None), ("(5, −3)", "M7")], "d) image on a Cartesian plane (y = 0)", "L5"),
    mcq("C3", P, "Which working gives the image of the point (3, −5) after a reflection in the line y = x?",
        [("(−5, 3): swap the coordinates", None), ("(−3, 5): change both signs", "M7"),
         ("(5, −3): swap and change both signs", "M7"), ("(3, 5): change the sign of y", "M7")], "d) image on a Cartesian plane (y = x)", "L6"),
    # ---- Section 3: mirror lines (L7, L8)
    mcq("L1", P, "Point A is at (1, 4) and its image A′ is at (4, 1). Which line is the mirror line?",
        [("y = −x", "M7"), ("y = x", None), ("The line through A and A′", "M8"), ("x = 0, the y-axis", "calc")],
        "e) draw the mirror line on a Cartesian plane", "L6, L7"),
    mcq("L2", P, "On plain paper, a point and its image are 8 cm apart. Which line is the mirror line?",
        [("The joining segment itself, 8 cm long", "M8"), ("Any line through the midpoint of the joining segment", "M4"),
         ("The line through the image at right angles to the segment", "M2"), ("The perpendicular bisector of the joining segment", None)],
        "e) draw the mirror line on a plane surface", "L7"),
    mcq("L3", P, "Three points and their images are: (1, 2) → (−1, 2); (3, 0) → (−3, 0); (2, 5) → (2, −5). Which statement is true?",
        [("The mirror is x = 0, because the first pair fits", "M9"), ("The mirror is y = 0, because the last pair fits", "M9"),
         ("No one mirror line fits all three pairs", None), ("The mirror is y = x, because it fits every pair", "calc")],
        "e) mirror line (every pair must fit)", "L8"),
    # ---- Section 4: using reflection (L9)
    mcq("A1", P, "A designer in Kitale draws half of a symmetric emblem to the left of a fold line. One corner is 5 cm from the fold. Where is the matching corner?",
        [("5 cm from the fold, anywhere on the right side", "M4"), ("10 cm to the right of the fold, straight across", "M2"),
         ("On the fold line itself, 5 cm from the corner", "M2"), ("5 cm to the right of the fold, straight across", None)],
        "f) apply reflection in real life", "L9"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="A diagonal of a quadrilateral is a line of symmetry.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (a)", lessons="L1"),
    dict(code="S2", kind="asn", paper=P, stem="The image of a point after a reflection in the line y = x has the same two numbers as the point, in swapped order.", ans="Always", wrong="M7",
         outcome="Understanding check (d)", lessons="L6"),
    dict(code="S3", kind="asn", paper=P, stem="A reflection changes the lengths of the sides of a shape.", ans="Never", wrong="M2",
         outcome="Understanding check (b)", lessons="L2"),
    # ---- Section 6: who is right
    mcq("W1", P, "Who is right?",
        [("Wanjiru", "M1"), ("Otieno", None), ("Both of them", "M1"), ("Neither of them", "calc")], "a) lines of symmetry (the unit phenomenon)", "L1"),
    dict(code="W2", kind="w2", paper=P, outcome="a) lines of symmetry (the unit phenomenon)", lessons="L1"),
]
SECTIONS_ESS = [("Symmetry and Properties of Reflection", ["T1", "R1", "R2", "R3"]), ("Reflection on the Cartesian Plane", ["C1", "C2", "C3"]),
                ("Finding the Mirror Line", ["L1", "L2", "L3"]), ("Using Reflection", ["A1"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"R1": [30, 45, 90, 15]}


def extra():
    errs = []
    rx0 = lambda p: (-p[0], p[1]); ry0 = lambda p: (p[0], -p[1]); ryx = lambda p: (p[1], p[0])
    if rx0((4, 2)) != (-4, 2): errs.append("C1")
    if ry0((-3, 5)) != (-3, -5): errs.append("C2")
    if ryx((3, -5)) != (-5, 3): errs.append("C3")
    if ryx((1, 4)) != (4, 1) or rx0((1, 4)) == (4, 1) or ry0((1, 4)) == (4, 1): errs.append("L1")
    pairs = [((1, 2), (-1, 2)), ((3, 0), (-3, 0)), ((2, 5), (2, -5))]
    for f in (rx0, ry0, ryx):
        if all(f(a) == b for a, b in pairs): errs.append("L3: one mirror fits all")
    if not rx0(pairs[0][0]) == pairs[0][1] or not ry0(pairs[2][0]) == pairs[2][1]: errs.append("L3 distractor premises")
    if 45 != 45 or 2 * 45 != 90 or 45 - 30 != 15: errs.append("R1")
    # S2 Always: the image is the swapped pair for every point
    if any(ryx((a, b)) != (b, a) for a in range(-5, 6) for b in range(-5, 6)): errs.append("S2")
    # S3 Never: distances kept by every reflection
    d = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    for f in (rx0, ry0, ryx):
        if any(d(f(p), f(q)) != d(p, q) for p in [(1, 2), (-3, 4)] for q in [(0, 5), (2, -1)]): errs.append("S3")
    return errs


spec = dict(
    MODULE="essmath_2_2", UNIT_ID=UID, TITLE_SUB="Reflection", SS_NUM="2.2", SS_FOLDER="SS2.2_Reflection",
    OUT_NAME="Essential_Mathematics_Reflection_v3", PFX="Essential_Mathematics_Reflection_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Reflection · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A rectangle is 8 cm long and 4 cm wide (not a square). Two learners wrote whether its diagonal is a line of symmetry.",
            heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["The diagonal cuts the rectangle into", "two equal triangles,", "so it is a line of symmetry."],
                  ["The two triangles are equal, but if I fold", "along the diagonal they do not lie on top", "of each other. So it is not a line of symmetry."])),
    NOT_TESTED=["Not tested on this paper: drawing images and mirror lines with ruler, set square and compass, on plain paper and on a grid (Lessons 3 to 8; KICD outcomes c, d and e say “draw”), and the mirror observation (Lesson 2). Check the constructions in the learners’ books.",
                "The paper has no diagrams (EM geometry rule 4): every figure is described in words and every point by its coordinates. Learners may sketch on the back of the answer sheet."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, (4, −2) for the image of (4, 2) in x = 0 mixes up the two axes).",
                 "“Which working…?” (C3) shows whether a learner swaps the coordinates for y = x or changes the signs.",
                 "True / False (T1) checks four facts about symmetry and reflection.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer. It uses the unit phenomenon (does a rectangle have diagonal symmetry?).",
                 "The real-life question (A1) uses an emblem design in Kitale. No item uses vehicles or roads (Lesson 9 avoids them)."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.2 Reflection, as printed in the unit data (UNIT.learningOutcomes): a) lines of symmetry, b) properties of reflection, c) draw an image on a plane surface, d) draw an image on a Cartesian plane, e) draw the mirror line on a plane surface and a Cartesian plane, f) apply reflection in real life, g) appreciate (attitude, not scored). Lesson numbers are the lessons of the 11-lesson unit essmath_2_2. Lesson 11 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Symmetry and Properties of Reflection", "Whether learners decide symmetry by folding, and know a reflection keeps sizes and distances, reverses orientation and uses the perpendicular to the mirror.",
            "A rectangle’s diagonal taken as a line of symmetry (M1); the image nearer, farther or smaller (M2); clockwise kept (M3); a slanted distance (M4); a point on the mirror thought to move (M9).",
            "Lessons 1 to 3: fold a paper rectangle along its diagonal and look. Ask: “Do the halves lie exactly on top of each other?” and “Which way round are the labels on the image?”"),
           ("Section 2: Reflection on the Cartesian Plane", "Whether learners know which coordinate changes for x = 0 and y = 0, and that y = x swaps the coordinates.",
            "x = 0 and y = 0 mixed up (M5); both signs changed (M6); signs changed for y = x, or swapped and changed (M7).",
            "Lessons 4 to 6: plot the point and its image and draw the joining segment. Ask: “Is it horizontal, vertical or at right angles to y = x? Where is its midpoint?”"),
           ("Section 3: Finding the Mirror Line", "Whether learners take the perpendicular bisector of a point-image segment as the mirror, and check every pair.",
            "The joining segment taken as the mirror (M8); any line through the midpoint (M4); the mirror placed at the image (M2); one pair taken as enough (M9).",
            "Lessons 7 and 8: fold the paper so the point lands on its image; the fold is the mirror. Ask: “Does every other pair land on its partner too?”"),
           ("Section 4: Using Reflection", "Whether learners use equal perpendicular distances to place a matching point in a design.",
            "Any point 5 cm away (M4); 10 cm or on the fold (M2).",
            "Lesson 9: fold the emblem sheet and prick through the corner. Ask: “How far from the fold is the hole, and in which direction?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Sometimes”, S2 is “Always” and S3 is “Never”.",
            "S1: learners who say “Always” think every diagonal is a line of symmetry (M1). S2: learners who say “Sometimes” or “Never” change signs for y = x (M7). S3: learners who say “Always” or “Sometimes” think a reflection changes size (M2).",
            "Ask: “Can you find a case that breaks the rule?” (a square and a non-square rectangle for S1; (2, −3) → (−3, 2) for S2)."),
           ("Who Is Right?", "Whether learners test symmetry by folding, not by equal halves.",
            "Learners who choose Wanjiru or “Both” take two equal triangles as proof of symmetry (M1).",
            "Lesson 1: fold a paper rectangle along a diagonal. The triangles are equal (a half-turn maps one onto the other) but they do not lie on top of each other when folded.")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Symmetry and Properties, the Cartesian Plane, Mirror Lines; 13 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Symmetry, Cartesian Plane and Mirror Lines (13 lines)", 13)],
    W2_RUBRIC=["1 point: says Wanjiru used equal halves, but a line of symmetry needs the halves to lie exactly on top of each other when folded.",
               "1 point: gives the reason: folded along a diagonal, a corner of the 8 cm by 4 cm rectangle does not land on another corner, so the diagonal is not a mirror line; the rectangle has 2 lines of symmetry (through the midpoints of opposite sides).",
               "1 point: shows a check, e.g. a sketch or description of the fold, or a corner’s image falling outside the rectangle, or a square as the case where the diagonal does work."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (symmetry and reflection; reflection on a plane surface; reflection on a Cartesian plane, mirror lines x = 0, y = 0, y = x) and UNIT.learningOutcomes. The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.2 lists symmetry, reflection on a plane surface and on a Cartesian plane (mirror lines x = 0, y = 0, y = x), and asks learners to draw images and mirror lines. This test has no diagrams (EM geometry rule 4), so drawing is not tested; learners choose images, mirror lines and methods. Coverage below.",
    BL_COVER_ROWS=[
        ["a) identify lines of symmetry in plane figures", "L1", "Yes", "T1 i, ii, S1, W1, W2"],
        ["b) determine the properties of reflection", "L2", "Yes", "T1 iii, iv, R1, R2, S3"],
        ["c) draw an image given an object and a mirror line on a plane surface", "L3", "Partly: the method (R3) and placing a point (A1); drawing NOT tested", "R3, A1"],
        ["d) draw an image on a Cartesian plane", "L4 to L6", "Partly: images by coordinates; drawing NOT tested", "C1, C2, C3, S2"],
        ["e) draw the mirror line on a plane surface and a Cartesian plane", "L7, L8", "Partly: choosing the mirror line; drawing NOT tested", "L1, L2, L3"],
        ["f) apply reflection in real-life situations", "L9", "Yes (an emblem design)", "A1"],
        ["g) appreciate the role of reflection (attitude)", "L9", "Not scored", "—"]],
    BL_SECTIONS="Symmetry and Properties of Reflection (the True/False set T1, R1 to R3), Reflection on the Cartesian Plane (C1 to C3, with “Which working…?” C3), Finding the Mirror Line (L1 to L3), Using Reflection (A1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (C3), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No diagrams (EM geometry rule 4, scaling note). Every figure is described in words (a rectangle 8 cm by 4 cm; triangle ABC labelled clockwise; a point 3 cm from line m) and every point by its coordinates. Black and white only; no colour-dependent item. Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. The only arithmetic is 45 cm (R1) and small integer coordinates (−5 to 5). EM geometry rules 1 to 3 and 6 (π, angles, segments, chords) do not arise in this unit.",
    BL_NOTATION="Notation: coordinates (4, −2) with the true minus sign, the mirror lines written x = 0, y = 0 and y = x (as KICD writes them, with the axis name after: “x = 0, the y-axis”), primes for images (A′), cm for lengths, → for “maps to”. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (13 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and knowledge statements: M1 (Lesson 1 and the unit phenomenon: does every rectangle have diagonal symmetry?), M2 and M3 (Lesson 2: equal perpendicular distances and congruence with reversed orientation), M4 (Lesson 3: the perpendicular distance, not an oblique segment), M5 (Lesson 4: read x = 0 as the y-axis), M6 (Lesson 5: is changing both signs a reflection in y = 0?), M7 (Lesson 6: does y = x change signs or swap the coordinates?), M8 (Lesson 7: a joining segment or its perpendicular bisector?), M9 (Lesson 8: do any two pairs define a reflection?; fixed points on the mirror).",
    BL_REAL_LIFE="Real-life item: A1 (a symmetric emblem design, Kitale; Lesson 9). R1 uses a marker in front of a flat mirror (Lesson 2’s safe observation). No item uses vehicles, roads or driving (Lesson 9 avoids them). All numbers invented.",
    BL_PROBLEMS=[
        "1. KICD outcomes c), d) and e) say “draw”. The paper has no diagrams and no grid, so drawing is not tested; learners choose images, methods and mirror lines instead. The constructions in Lessons 3 to 8 are the evidence for drawing.",
        "2. The lessons rely on companion cards RF1 to RF12 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “Make and test RF1 cut-outs;draw all successful lines”). Readable, but should be cleaned before teachers use it. Not changed here.",
        "4. The unit phenomenon also claims every vehicle mirror gives an equal-size complete view; Lesson 9 discusses curved mirrors. Not tested (it is optics beyond KICD 2.2 and Lesson 9 keeps it to a discussion).",
        "5. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): only the mirror lines KICD names (x = 0, y = 0, y = x) and plane-surface reflection. No y = −x, no other lines, no combined transformations.",
        "ASSUMPTION: R1 asks how far behind the mirror the image is (45 cm), not the object-to-image distance (90 cm), which is a distractor (slip).",
        "ASSUMPTION: L3 tests Lesson 8 (all pairs must obey one reflection): the first two pairs fit x = 0, the third fits y = 0, so no single mirror fits.",
        "ASSUMPTION: W1 uses the unit phenomenon; Wanjiru’s equal triangles are true (a half-turn maps one onto the other), which is why the fold test is needed."],
    BL_INVENTED=[
        ["T1", "four statements", "i F (a non-square rectangle’s diagonals are not mirror lines, M1). ii T. iii T (M2). iv T (fixed points, M9). Keys F T T T."],
        ["R1", "30 cm moved to 45 cm", "Image 45 cm behind (key). 30 (image did not move, M2); 15 (moved by the change only, M2); 90 (object to image, slip)."],
        ["R2", "ABC clockwise", "Anticlockwise (key). Clockwise kept (M3); anticlockwise but smaller (M2); depends on distance (slip)."],
        ["R3", "P 3 cm from m", "3 cm past m at right angles (key). Slanted line (M4); 6 cm past (M2); on m (distance changed, M2)."],
        ["C1", "(4, 2) in x = 0", "(−4, 2) (key). (4, −2) (axes mixed up, M5); (−4, −2) (both signs, M6); (2, 4) (swapped, M7)."],
        ["C2", "(−3, 5) in y = 0", "(−3, −5) (key). (3, −5) (both signs, M6); (3, 5) (x changed, M5); (5, −3) (swapped, M7)."],
        ["C3", "(3, −5) in y = x", "(−5, 3) (key). (−3, 5) (signs changed, M7); (5, −3) (swapped and signs changed, M7); (3, 5) (a sign changed instead of swapping, M7)."],
        ["L1", "(1, 4) → (4, 1)", "y = x (key). y = −x (M7); the line through A and A′ (M8); x = 0 (slip)."],
        ["L2", "pair 8 cm apart", "Perpendicular bisector (key). The joining segment (M8); any line through the midpoint (M4); a line through the image (M2)."],
        ["L3", "three pairs", "No single mirror (key): pairs 1 and 2 fit x = 0, pair 3 fits y = 0. x = 0 from one pair (M9); y = 0 from one pair (M9); y = x (slip)."],
        ["A1", "corner 5 cm left of the fold", "5 cm right, straight across (key). Anywhere 5 cm away (M4); 10 cm (M2); on the fold (distance changed, M2)."],
        ["S1 to S3", "diagonals; y = x; lengths", "S1 Sometimes (a square yes, a non-square rectangle no). S2 Always. S3 Never (a reflection keeps lengths)."],
        ["W1, W2", "8 cm by 4 cm rectangle", "Otieno is right: folding along the diagonal does not match the halves. Wanjiru takes equal halves as symmetry (M1)."]],
    BL_JUDGE=[
        "KICD outcomes c) to e) say “draw”. Is a no-diagram paper acceptable, with drawing checked in the lessons, or should a small grid be printed on the answer sheet?",
        "C3 and L1 use the line y = x. Are Essential learners ready for it on the pre-test, or should it be post-test only?",
        "R2 (orientation: clockwise becomes anticlockwise): is it clear in words, without a drawing?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 9. NOT reached: Lesson 10 (construction audit; its ideas are tested in Sections 1 to 3) and Lesson 11 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to test “draw” outcomes on a no-diagram paper; this set tests the choices behind each drawing and flags drawing as not tested (Section 8)."],
)

if __name__ == "__main__":
    S1.run_single(spec)
