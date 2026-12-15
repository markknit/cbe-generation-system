#!/usr/bin/env python3
"""Mathematics_Rotation_v3 (module math_2_3, unit ARES-U-EW9VN9TM): items and texts. Engine: prepost_v3_maths_engine.py.
Run: source venv/bin/activate; python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_3.py   (from repo root)"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_maths_engine as E
from prepost_v3_maths_engine import mcq

LESSONS = [
    (1, "ARES-L-BK5EVGVB", "The Spinning Hands of Nairobi's Clock Tower: What Is Really Happening?"),
    (2, "ARES-L-J5N0G1QW", "Discovering the Properties of Rotation"),
    (3, "ARES-L-2JGJM8FK", "Rotating Objects on a Plane Surface — Constructing Images with a Geometrical Set"),
    (4, "ARES-L-R0BQWMHJ", "Rotation on the Cartesian Plane — Discovering and Applying Coordinate Rules"),
    (5, "ARES-L-WK3ZRQZX", "INVESTIGATE: Finding the Centre and Angle of Rotation"),
    (6, "ARES-L-YRZHC9VE", "Rotational Symmetry of Plane Figures and Solids"),
    (7, "ARES-L-5T8QN7NM", "Rotation and Congruence: Same Shape, Different Story"),
    (8, "ARES-L-0ART10XR", "Model Building, Application & Assessment: \"Putting It All Together\""),
]
CODES = [
    ("M1", "Treats a rotation as a reflection: thinks the image is a mirror image (left and right swapped), or uses a reflection in an axis as the rotation rule.", "Properties, Cartesian"),
    ("M2", "Treats a rotation as a slide: thinks the image keeps the same orientation and has only moved to a new place.", "Properties"),
    ("M3", "Mixes up clockwise and anticlockwise: uses the clockwise rule for an anticlockwise turn (or the reverse), or thinks the two directions give the same result every time.", "Direction"),
    ("M4", "Thinks a rotation changes the object: a different size or shape, or different parts turn through different angles.", "Properties"),
    ("M5", "Uses a wrong coordinate rule: swaps the coordinates without the sign change, or puts the minus sign on the wrong coordinate.", "Cartesian"),
    ("M6", "Gets a half-turn or the centre wrong: changes the sign of only one coordinate for 180°, uses the 180° rule for another angle, or uses the origin rule when the centre is not the origin (or forgets to move back).", "Cartesian (Core)"),
    ("M7", "Misunderstands the centre of rotation: thinks the centre moves, must be inside the shape, is the midpoint of an object point and its image, or that points move to different distances from it.", "Centre"),
    ("M8", "Gives the wrong order of rotational symmetry: counts the wrong thing (mirror lines, all positions, faces) or says a regular shape has no rotational symmetry.", "Symmetry"),
    ("M9", "Mixes up direct and opposite congruence: thinks a rotated image must be flipped over to fit its object.", "Congruence"),
    ("calc", "An arithmetic slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: properties
    mcq("P1", "both", "A triangle is rotated 90° clockwise about a point O. Which statement about its image is correct?",
        [("It is a mirror image of the triangle, with left and right swapped", "M1"), ("It is bigger, because it has moved round the point O", "M4"),
         ("It has exactly the same size and shape", None), ("It faces the same way but has slid to a new place", "M2")], "a) properties of rotation", "L1–L2"),
    mcq("P3", "both", "A flat shape is turned about a fixed point P. Which statement is correct?",
        [("Every point moves to a new place, including P", "M7"), ("Points far from P turn through a bigger angle than points near P", "M4"),
         ("The point of the shape nearest to P is the only one that stays fixed", "M7"), ("P stays fixed; all other points turn through the same angle", None)], "a) properties of rotation", "L1–L2"),
    mcq("P4", "both", "The minute hand of the clock on a tower in Nairobi moves from 12:00 to 12:30. Which turn about the centre of the clock describes this?",
        [("A turn of 180° anticlockwise", "M3"), ("A turn of 30° clockwise", "calc"), ("A turn of 180° clockwise", None), ("A slide across the face of the clock", "M2")], "a) properties of rotation (real life)", "L1"),
    mcq("P5", "ess", "A shape is turned 90° clockwise about a point O. Which turn about O brings it back to where it started?",
        [("90° clockwise", "M3"), ("270° anticlockwise", "M3"), ("180° clockwise", "calc"), ("90° anticlockwise", None)], "a) properties of rotation", "L2"),
    dict(code="T1", kind="tf", paper="both", stem="Decide whether each statement is True or False.",
         lines=[("A shape and its rotated image are congruent.", "T", "M4"),
                ("A rotation of 90° clockwise about O is the same turn as 90° anticlockwise about O.", "F", "M3"),
                ("The image of a shape under a rotation is a mirror image of the shape.", "F", "M1"),
                ("A rotation turns every point of the shape about the same fixed centre.", "T", "M7")],
         outcome="a) properties of rotation", lessons="L2"),
    # ---- Section 2: Cartesian plane
    mcq("C1", "both", "The point P(4, 1) is rotated 180° about the origin O. What is its image?",
        [("(−4, 1)", "M6"), ("(−4, −1)", None), ("(1, 4)", "M5"), ("(4, −1)", "M6")], "b) rotate on the Cartesian plane", "L4"),
    mcq("C2", "both", "Which working correctly rotates A(2, 5) through 90° anticlockwise about the origin O?",
        [("A(2, 5) → A′(5, −2)", "M3"), ("A(2, 5) → A′(5, 2)", "M5"), ("A(2, 5) → A′(−2, 5)", "M1"), ("A(2, 5) → A′(−5, 2)", None)], "b) rotate on the Cartesian plane", "L4"),
    mcq("C3", "both", "The point Q(−3, 2) is rotated 90° clockwise about the origin O. What is its image?",
        [("(−2, −3)", "M3"), ("(2, 3)", None), ("(−3, −2)", "M1"), ("(2, −3)", "M5")], "b) rotate on the Cartesian plane", "L4"),
    mcq("C4", "core", "The point P(6, 2) is rotated 90° anticlockwise about the point C(3, 1). What is its image?",
        [("(−2, 6)", "M6"), ("(4, −2)", "M3"), ("(4, 4)", "M5"), ("(2, 4)", None)], "b) rotate on the Cartesian plane (centre not the origin)", "L4"),
    mcq("C5", "core", "A point is rotated 270° anticlockwise about the origin O. Which rule gives the image of (x, y)?",
        [("(x, y) → (y, −x)", None), ("(x, y) → (−y, x)", "M3"), ("(x, y) → (y, x)", "M5"), ("(x, y) → (−x, −y)", "M6")], "b) rotate on the Cartesian plane", "L4"),
    mcq("C6", "ess", "The point P(3, −1) is rotated 90° anticlockwise about the origin O. What is its image?",
        [("(−1, −3)", "M3"), ("(−3, 1)", "M6"), ("(1, 3)", None), ("(−1, 3)", "M5")], "b) rotate on the Cartesian plane", "L4"),
    # ---- Section 3: centre, angle, symmetry, congruence
    mcq("Y1", "core", "A rotation maps point A to point A′. On which line must the centre of rotation lie?",
        [("Somewhere on the straight line through A and A′", "M7"), ("Exactly at the midpoint of the line joining A and A′", "M7"),
         ("On the perpendicular bisector of AA′", None), ("Anywhere on the page, because every point can be a centre", "M7")], "c) centre and angle of rotation", "L5"),
    mcq("Y3", "both", "What is the order of rotational symmetry of a regular hexagon?",
        [("6", None), ("3", "M8"), ("12", "M8"), ("1", "M8")], "d) order of rotational symmetry of plane figures", "L6"),
    mcq("Y5", "core", "A square-based pyramid is turned about the axis from its apex to the centre of its base. What is its order of rotational symmetry about this axis?",
        [("1", "M8"), ("2", "M8"), ("4", None), ("5", "M8")], "e) axis and order of rotational symmetry in solids", "L6"),
    mcq("Y6", "both", "Which statement about a figure and its image after a rotation is correct?",
        [("They are not congruent, because turning changes the shape", "M4"), ("They are directly congruent, with no flipping needed", None),
         ("They are oppositely congruent: one must be flipped over to fit", "M9"), ("They are congruent only when the angle of rotation is 90°", "M4")], "f) deduce congruence from rotation", "L7"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper="both", stem="A rotation changes the size of a shape.", ans="Never", wrong="M4",
         outcome="Understanding check (a)", lessons="L2"),
    dict(code="S2", kind="asn", paper="both", stem="The centre of rotation lies inside the shape being rotated.", ans="Sometimes", wrong="M7",
         outcome="Understanding check (a, c)", lessons="L3"),
    dict(code="S3", kind="asn", paper="both", stem="A rotation of 180° about a point gives the same image whether it is clockwise or anticlockwise.", ans="Always", wrong="M3",
         outcome="Understanding check (a)", lessons="L2"),
    # ---- Section 5: who is right
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", None), ("Otieno", "M6"), ("Both of them", "M6"), ("Neither of them", "calc")], "b) rotate on the Cartesian plane", "L4"),
    dict(code="W2", kind="w2", paper="both", outcome="b) rotate on the Cartesian plane", lessons="L4"),
]
SECTIONS_CORE = [("Properties of Rotation", ["P1", "P3", "P4", "T1"]), ("Rotation on the Cartesian Plane", ["C1", "C2", "C3", "C4", "C5"]),
                 ("Centre, Symmetry and Congruence", ["Y1", "Y3", "Y5", "Y6"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Properties of Rotation", ["P1", "P3", "P4", "P5", "T1"]), ("Rotation on the Cartesian Plane", ["C1", "C2", "C3", "C6"]),
                ("Centre, Symmetry and Congruence", ["Y3", "Y6"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]

def rot(p, deg, c=(0, 0)):  # anticlockwise degrees about c
    x, y = p[0] - c[0], p[1] - c[1]
    for _ in range((deg // 90) % 4): x, y = -y, x
    return (x + c[0], y + c[1])
def extra():
    errs = []
    chk = [(rot((4, 1), 180), (-4, -1)), (rot((2, 5), 90), (-5, 2)), (rot((-3, 2), -90 % 360), (2, 3)), (rot((6, 2), 90, (3, 1)), (2, 4)),
           (rot((3, -1), 90), (1, 3)), (rot((3, 2), 180), (-3, -2))]
    for got, want in chk:
        if got != want: errs.append(f"rotation check {got} != {want}")
    # wrong options re-derived
    assert rot((2, 5), 270) == (5, -2) and rot((-3, 2), 90) == (-2, -3) and rot((6, 2), 270, (3, 1)) == (4, -2) and rot((6, 2), 90) == (-2, 6)
    assert rot((6, 2), 90, (3, 1)) != (4, 4) and (1 + 3, 3 + 1) == (4, 4) and rot((3, -1), 270) == (-1, -3) and rot((3, -1), 180) == (-3, 1)
    # 270 anticlockwise = (y, -x); 90 anticlockwise = (-y, x)
    for p in ((1, 2), (-3, 5), (4, -1)):
        assert rot(p, 270) == (p[1], -p[0]) and rot(p, 90) == (-p[1], p[0]) and rot(p, 180) == (-p[0], -p[1])
    # 180 either direction gives the same image, 90 does not (S3, T1 ii)
    assert rot((3, 2), 180) == rot((3, 2), -180 % 360) and rot((3, 2), 90) != rot((3, 2), 270)
    # midpoint check in W2 rubric
    assert ((3 + -3) / 2, (2 + -2) / 2) == (0, 0) and ((3 + -3) / 2, (2 + 2) / 2) == (0, 2)
    # symmetry orders: 360/n turns; order of a hexagon 6, square-based pyramid 4
    assert 360 // 6 == 60 and 360 // 4 == 90
    # 270 clockwise = 90 anticlockwise; half hour = 180 degrees; 30 min on clock = 6 degrees per minute
    assert (270 + 90) % 360 == 0 and 30 * 6 == 180
    return errs

spec = dict(
    MODULE="math_2_3", UNIT_ID="ARES-U-EW9VN9TM", TITLE_SUB="Rotation", SS_NUM="2.3", SS_FOLDER="SS2.3_Rotation", OUT_NAME="Mathematics_Rotation_v3",
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS,
    NUM={"Y3": [6, 3, 12, 1], "Y5": [1, 2, 4, 5]}, EXTRA_VERIFY=extra,
    W1=dict(intro="Two learners rotate the point P(3, 2) through 180° about the origin O.", heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["180° about O:", "(x, y) → (−x, −y)", "P′ = (−3, −2)"], ["180° about O:", "only the x changes sign", "P′ = (−3, 2)"])),
    ESS_NOTE="The Essential paper has no rotation about a centre other than the origin, no 270° rule, no finding of a centre and no solids; it adds P5 (direction) and C6 (a 90° rotation about the origin).",
    NOT_TESTED=["Not tested on paper: constructing images with ruler, compass and protractor (Lesson 3), finding the centre by constructing perpendicular bisectors (Lesson 5), and the model-building tasks (Lesson 8). These are hands-on skills; check them during the lessons.",
                "The paper has no diagrams: every shape and every point is described in words and coordinates."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, a rotation read as a reflection or a slide, or clockwise read as anticlockwise).",
                 "“Which working…?” (C2) shows whether a right answer came from the right rule.",
                 "True / False (T1, both papers) checks four statements about the properties of a rotation.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life question (P4) uses the minute hand of a clock tower in Nairobi, the phenomenon of the unit."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 2.3 (a to g). Lesson numbers are the lessons of the 8-lesson unit math_2_3. Lesson 8 (final task) has no question of its own (see the Build Log). Essential lesson numbers are not shown: there is no Essential Rotation unit in the repository; the Maths leads will add them.",
    NOTES=[("Section 1: Properties of Rotation", "Whether learners know that a rotation keeps size and shape, turns every point through the same angle about a fixed centre, and has a direction.",
            "A rotation read as a reflection (M1) or a slide (M2), clockwise read as anticlockwise (M3), a rotation that changes the shape (M4), a centre that moves (M7).", "Lessons 1 and 2: turn the pinned cutout again and trace object and image; ask “Which point did not move?”"),
           ("Section 2: Rotation on the Cartesian Plane", "Whether learners can use the rules for 90° clockwise, 90° anticlockwise, 180° and 270° about the origin, and (Core) about another centre.",
            "Swapping the coordinates without the sign (M5), the clockwise rule for an anticlockwise turn (M3), a reflection rule (M1), the origin rule when the centre is C (M6).", "Lesson 4: have learners plot the point and its image and turn the page; then link each rule to the picture."),
           ("Section 3: Centre, Symmetry and Congruence", "Where the centre of rotation lies (Core), the order of rotational symmetry of a plane figure (both) and of a solid (Core), and whether a rotated image is directly congruent to its object (both).",
            "Centre at the midpoint or on the line AA′ (M7), the wrong order (M8), “you have to flip it over” (M9).", "Lessons 5 to 7: pin the cutout, turn it through 360° and count the matches; slide and turn, never flip, to fit a rotated image."),
           ("Always / Sometimes / Never", "Understanding behind the procedures. S1 is “Never”, S2 is “Sometimes” and S3 is “Always”.",
            "S1: some learners think points far from the centre end up further away (M4). S2: many say “Always” because the examples they saw had the centre inside (M7). S3: some learners think clockwise and anticlockwise always give different results (M3).",
            "Ask: “Can you find a case that breaks the rule?” (centre outside the triangle for S2; a half-turn both ways for S3)."),
           ("Who Is Right?", "Whether learners can spot a wrong coordinate rule for 180° and check an answer.",
            "Learners who choose Otieno or “Both” change the sign of only one coordinate (M6).", "Lesson 4: always check by plotting: a half-turn puts the image on the opposite side of O, in line with the object and O.")],
    LEVEL_TEXT="Give each learner a level for Section 1 (Properties), Section 2 (Cartesian plane) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Section 1 Properties, Core", 7), ("Section 1 Properties, Essential", 8), ("Section 2 Cartesian plane, Core", 5), ("Section 2 Cartesian plane, Essential", 4)],
    W2_RUBRIC=["1 point: says Otieno changed the sign of only one coordinate (x), which is a reflection in the y-axis, not a half-turn.",
               "1 point: gives the reason: a 180° turn about O changes the sign of BOTH coordinates, (x, y) → (−x, −y).",
               "1 point: shows a check, e.g. a half-turn puts the image on the opposite side of O in a straight line with P and O: the midpoint of (3, 2) and (−3, −2) is (0, 0) = O, but the midpoint of (3, 2) and (−3, 2) is (0, 2), not O (or plots the points and turns the page)."],
    W2_NOTE="A learner who chose Otieno or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["Essential unit", "No Essential Rotation unit exists in generators/data (the essmath_* units are Trigonometry, Area of Polygons, Area of a Part of a Circle, Volume and Capacity and others). The Essential paper scope is therefore an ASSUMPTION (Section 5)."]],
    BL_COVER_INTRO="The KICD design for 2.3 lists properties, rotation on a plane surface and on the Cartesian plane, finding the centre and angle, rotational symmetry (plane figures and solids), rotation and congruence, and real-life application. No “omit” wording. Outcomes a) to g) are quoted from the unit data. Constructions with compass and protractor (Lesson 3, outcome b on a plane surface) cannot be tested without a diagram and drawing instruments; they are tested only through the Cartesian version of outcome b.",
    BL_COVER_ROWS=[
        ["a) properties of rotation in different situations", "L1, L2, L3", "Yes", "P1, P3, P4, P5, T1, S1, S2, S3"],
        ["b) rotate an object given the centre and angle, on a plane surface and the Cartesian plane", "L3, L4", "Cartesian plane only (coordinates); constructing on a plane surface needs drawing instruments and a diagram, so it is not tested on paper", "C1–C6, W1, W2"],
        ["c) determine the centre and angle of rotation given an object and its image", "L5", "Partly (Core): where the centre lies (Y1). Constructing the perpendicular bisectors and measuring the angle are not tested on paper", "Y1"],
        ["d) order of rotational symmetry of plane figures", "L6", "Yes", "Y3"],
        ["e) axis and order of rotational symmetry in solids", "L6", "Yes (Core): square-based pyramid", "Y5"],
        ["f) deduce congruence from rotation", "L7", "Yes", "Y6"],
        ["g) appreciate the application of rotation in real life", "L1–L8", "Not scored (an attitude); P4 uses a real-life setting", "P4"]],
    BL_SECTIONS="Properties of Rotation (diagnostic multiple choice, True/False), Rotation on the Cartesian Plane (including “Which working…?” C2), Centre, Symmetry and Congruence, Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_CODES_NOTE="M1 to M4 come from the errors named in the unit’s teacher moves (reflection or slide read for rotation, clockwise and anticlockwise, size change); M5 and M6 from the Lesson 4 rule table and the non-origin centre; M7 from Lessons 1, 3 and 5; M8 from Lesson 6; M9 from Lesson 7. All nine are named or implied in the unit.",
    BL_TF_NOTE="a True/False set (T1), ",
    BL_REAL_LIFE="Real-life item: P4 (the minute hand of a clock tower in Nairobi, the unit’s phenomenon). Other items are clean worked problems.",
    BL_PROBLEMS=[
        "1. Lesson 2 text says the overview of 90° anticlockwise is “the same turn as 270° clockwise”; Lesson 4 gives the 270° anticlockwise rule as (x, y) → (y, −x), which equals the 90° clockwise rule. Both are correct; P5 and C5 rely on this.",
        "2. Lesson 3 teaches construction with a compass and protractor; this cannot be tested on paper without a diagram. Noted, not corrected.",
        "3. Lesson 5 (finding the centre) uses perpendicular bisectors on a printed sheet; only the idea (Y1) is tested here.",
        "4. The unit’s Lesson 6 says a triangular prism order is 3 (axis through the centres of the triangular ends, equilateral triangle). Not tested; a square-based pyramid is used for solids (Y5), because the unit names pyramids and the order 4 follows from the base.",
        "5. Lesson 8 (model building and final task) is an integrated task; no separate question reaches it."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: there is no Essential Rotation unit in the repository, so the Essential scope is based on the Core lessons. The Essential paper keeps the shared items on properties (P1, P3, P4, T1, S1 to S3), the 90° and 180° rules about the origin (C1, C2, C3, C6), the order of rotational symmetry of a regular hexagon (Y3) and congruence from rotation (Y6), and adds P5 and C6. It drops the 270° rule (C5), rotation about another centre (C4), finding the centre (Y1) and solids (Y5). The leads must confirm that Essential learners meet these.",
        "ASSUMPTION: coordinate rules are expected to be recalled, not given: Lesson 4 derives them and the learners record them in their books. KICD outcome b asks learners to rotate using coordinates; the rule itself is the idea tested (guide v0.4: laws not given when they are the idea tested).",
        "ASSUMPTION: Y6 (direct congruence) uses the unit’s words “directly congruent” and “oppositely congruent”; KICD wording is “deduce the type of congruence from rotation”.",
        "No diagrams, no protractor, no compass. Rotation questions give the point and the centre in coordinates; turns on a clock are described in words."],
    BL_INVENTED=[
        ["P4", "12:00 to 12:30", "30 minutes × 6° = 180°, clockwise. 180° anticlockwise (M3), 30° (the minutes, calc), a slide (M2)."],
        ["P5", "90° clockwise undone", "90° anticlockwise. 90° clockwise and 270° anticlockwise (M3: 270° anticlockwise is the same turn as 90° clockwise), 180° clockwise (calc)."],
        ["C1", "P(4, 1), 180°", "(−4, −1). (−4, 1) and (4, −1) (one sign, M6), (1, 4) (swap, M5)."],
        ["C2", "A(2, 5), 90° anticlockwise", "(−y, x) = (−5, 2). (5, −2) is clockwise (M3), (5, 2) swap (M5), (−2, 5) reflection (M1)."],
        ["C3", "Q(−3, 2), 90° clockwise", "(y, −x) = (2, 3). (−2, −3) is anticlockwise (M3), (−3, −2) reflection in the x-axis (M1), (2, −3) sign slip (M5)."],
        ["C4", "P(6, 2), 90° anticlockwise about C(3, 1)", "P − C = (3, 1); turn to (−1, 3); add C: (2, 4). (−2, 6) origin rule (M6), (4, −2) clockwise (M3), (4, 4) swap (M5)."],
        ["C5", "270° anticlockwise", "(x, y) → (y, −x). (−y, x) is 90° anticlockwise (M3), (y, x) (M5), (−x, −y) is 180° (M6)."],
        ["C6", "P(3, −1), 90° anticlockwise", "(−y, x) = (1, 3). (−1, −3) clockwise (M3), (−3, 1) half-turn (M6), (−1, 3) swap (M5)."],
        ["Y1", "A to A′", "Perpendicular bisector of AA′ (the centre is equidistant from A and A′). The line AA′ and the midpoint (M7) are the usual errors."],
        ["Y3", "regular hexagon", "Order 6 (360° ÷ 60°). 3, 12 and 1 (M8)."],
        ["Y5", "square-based pyramid", "Order 4 about the axis from the apex to the centre of the base. 1, 2, 5 (M8)."],
        ["Y6", "congruence from rotation", "Directly congruent (slide and turn, no flip). Others M4 and M9."],
        ["T1", "four statements", "i T (congruent), ii F (opposite directions), iii F (not a mirror image), iv T (one fixed centre). Keys T, F, F, T."],
        ["S1 to S3", "size; centre inside; 180° both ways", "S1 Never; S2 Sometimes (centre inside, outside or on the boundary: L3); S3 Always (180° clockwise = 180° anticlockwise)."],
        ["W1, W2", "P(3, 2), 180°", "Wanjiru: (−3, −2) right. Otieno: (−3, 2) changes only the sign of x, a reflection in the y-axis."]],
    BL_JUDGE=[
        "Essential scope (Section 5): is the Essential paper right for rotation (no Essential Rotation unit exists here)? Do Essential learners meet the 90° and 180° rules, the order of rotational symmetry and direct congruence?",
        "Size: the papers have 20 (Core) and 18 (Essential) circled lines because of the 85% rule; guide v0.4 proposes 9 to 12 and 6 to 9. Which should win? Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
        "Are the coordinate rules expected to be recalled (as here), or should the rule be shown in the stem?",
        "Y5: a square-based pyramid is used; should the paper use the triangular prism, cone or tetrahedron named in the KICD content instead?",
        "Constructions (outcome b on a plane surface, outcome c by construction) are not tested on paper. Accept?",
        "W2: is the 3-point rubric easy to mark?",
        "Time check: take each paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1, 2, 3 (lightly, S2), 4, 5, 6 and 7. NOT reached: Lesson 8 (consolidation and final task). Lesson 3 (construction with a geometrical set) is reached only through the idea that the centre can be inside or outside the shape (S2); the construction itself cannot be tested on paper. Lesson 5 is reached by Y1 only.",
    BL_GUIDE_ISSUES=[
        "1. The 85% rule and the size proposal cannot both hold with a 3-point written item (needs at least 17 circled lines).",
        "2. Some outcomes are practical (constructions); the guide does not say what to do with an outcome that cannot be tested without a diagram or instruments.",
        "3. The guide does not say whether a unit with no Essential counterpart should still have an Essential paper (here it does, as a subset of Core plus two Essential-only lines)."],
)
if __name__ == "__main__":
    E.run_spec(spec)
