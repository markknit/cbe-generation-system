#!/usr/bin/env python3
"""Essential_Mathematics_Similarity_and_Enlargement_v3 (module essmath_2_1, unit ARES-U-3B38YBRX): ONE paper (Essential Mathematics,
30 minutes, no calculator, no tables, same test pre and post). Batch 4 (P0 brief 20261213T144043Z-P1). EM geometry rules (scaling note,
data/cfu_pilot_2026-12-06/EM_GS_PILOT_2026-12-11.md): no diagrams (every figure in words, points by coordinates), whole-number or
simple-fraction scale factors only (no negative factor: KICD excludes it), "which working" items set up a result without evaluating
it by calculator.
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_1.py"""
import sys, datetime
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-3B38YBRX"
P = "ess"
LESSONS = [
    (1, "ARES-L-YY7V0WQG", "What makes two shapes similar?"),
    (2, "ARES-L-WS8WZ4S1", "Where do corresponding rays meet?"),
    (3, "ARES-L-CVS88VCB", "Can a positive enlargement make a figure smaller?"),
    (4, "ARES-L-K87SSGER", "What changes when the centre is not the origin?"),
    (5, "ARES-L-CPTKJFMD", "Why does tripling lengths multiply area by nine?"),
    (6, "ARES-L-MQ1JWPQ3", "Why does a container's ideal volume scale by k cubed?"),
    (7, "ARES-L-Y60J5MHH", "Does a square or cube root prove the shapes are similar?"),
    (8, "ARES-L-WYK6S1H6", "What does proportional resizing promise and leave open?"),
    (9, "ARES-L-5316MBC9", "Which nets preserve all three container proportions?"),
    (10, "ARES-L-2870D6P6", "Do the made containers match the planned ratios?"),
    (11, "ARES-L-13TQ7DHD", "Can we reproduce a digital resize and save the project evidence?"),
    (12, "ARES-L-5S88QTR0", "Independent similarity and enlargement audit"),
]
CODES = [
    ("M1", "Judges similarity by appearance or by angles alone: thinks any two rectangles (or any two shapes that look alike) are similar, without checking a common ratio of corresponding sides.", "Similar figures"),
    ("M2", "Uses adding instead of multiplying: thinks adding the same length to every side (or to a measurement) keeps the shape.", "Similar figures; scale factors"),
    ("M3", "Gets the scale factor or centre from the wrong comparison: divides object by image (the factor upside down), or fixes the centre from one pair of points alone.", "Centre and linear scale factor"),
    ("M4", "Thinks an enlargement must make a figure bigger: rejects a scale factor between 0 and 1, or thinks a factor of ½ doubles the figure.", "Linear scale factor (positive factors)"),
    ("M5", "Mishandles the centre: multiplies the coordinates by k when the centre is not the origin, forgets to add the centre back, or takes a vertex of the object as the centre.", "Drawing images; centre of enlargement"),
    ("M6", "Uses the linear scale factor for area: multiplies an area by k (not k²), or takes an area ratio as the length ratio.", "Area scale factor"),
    ("M7", "Uses k or k² for volume or capacity: multiplies a volume by k or k² (not k³), or scales only one dimension of a solid.", "Volume scale factor"),
    ("M8", "Misuses roots and ratios: halves an area ratio (instead of taking its square root) or squares it, or thinks equal volumes or areas prove two solids are similar.", "Relating linear, area and volume factors"),
    ("M9", "Resizes in one direction only: thinks stretching one length (a photo’s width, a container’s height) keeps the shape, or treats an ideal result as exact for a real object.", "Real-life applications"),
    ("calc", "A slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: similar figures (L1)
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("Any two rectangles are similar, because all their angles are 90°.", "F", "M1"),
                ("An enlargement with scale factor ½ gives an image smaller than the object.", "T", "M4"),
                ("If every length of a shape is tripled, its area is multiplied by 9.", "T", "M6"),
                ("Two cuboids with the same volume must be similar.", "F", "M8")],
         outcome="a) properties of similar figures; c) positive scale factors; d) area scale factor; f) relate the factors", lessons="L1, L3, L5, L7"),
    mcq("E1", P, "Rectangle A is 4 cm by 6 cm. Which rectangle is similar to A?",
        [("6 cm by 8 cm, adding 2 cm to each side", "M2"), ("8 cm by 12 cm", None),
         ("4 cm by 12 cm, doubling the length only", "M9"), ("Any rectangle, as all its angles are 90°", "M1")],
        "a) identify properties of similar figures", "L1"),
    # ---- Section 2: centre and linear scale factor (L2 to L4)
    mcq("C1", P, "Triangle ABC has A(1, 1), B(3, 1) and C(1, 2). Its image after an enlargement is A′(2, 2), B′(6, 2), C′(2, 4). What are the centre and the scale factor?",
        [("Centre (0, 0), scale factor 2", None), ("Centre (0, 0), scale factor ½", "M3"),
         ("Centre (1, 1), scale factor 2", "M5"), ("Centre (0, 0), scale factor 4, as A′B′ = 4", "calc")],
        "b) determine the centre and the linear scale factor", "L2"),
    mcq("R1", P, "A learner joins one point, A(2, 1), to its image A′(4, 2) and extends the line. What does this one pair show about the centre?",
        [("Exactly at the origin, as the line passes through it", "M3"), ("At A, the first point of the pair", "M5"),
         ("On line AA′; one more pair is needed", None), ("The centre is the midpoint of AA′", "calc")],
        "b) the centre needs two or more pairs of corresponding points", "L2"),
    mcq("N1", P, "Triangle PQR is enlarged with centre O and scale factor ½. Which statement is true?",
        [("It cannot be done: an enlargement must make it bigger", "M4"), ("Each side doubles, as ½ goes from image to object", "M4"),
         ("Each side keeps its length; only the position moves", "calc"), ("Each side halves; each image point is halfway from O", None)],
        "c) draw the image for a positive scale factor less than 1", "L3"),
    mcq("N2", P, "Point P(5, 3) is enlarged with centre E(1, 1) and scale factor 2. Where is its image P′?",
        [("P′(9, 5)", None), ("P′(10, 6), doubling each coordinate", "M5"),
         ("P′(3, 2), halving the distance from E", "M3"), ("P′(8, 4), doubling the distance from E only", "M5")],
        "c) draw the image given the centre and the scale factor", "L4"),
    # ---- Section 3: area and volume scale factors (L5 to L7)
    mcq("K1", P, "A photo 10 cm by 15 cm is enlarged so the 10 cm side becomes 30 cm. Which working gives the area of the new photo?",
        [("150 × 3 = 450 cm²", "M6"), ("30 × 15 = 450 cm², as only one side changes", "M9"),
         ("150 × 3 × 3 = 1 350 cm²", None), ("150 + 3 + 3 = 156 cm²", "calc")],
        "d) determine the area scale factor", "L5"),
    mcq("F1", P, "Two similar triangles have corresponding sides 4 cm and 10 cm. The smaller one has an area of 8 cm². What is the area of the larger one?",
        [("20 cm²", "M6"), ("125 cm²", "M7"), ("3.2 cm²", "M3"), ("50 cm²", None)],
        "d) area scale factor of similar figures", "L5"),
    mcq("V1", P, "Two similar tins: the larger is 3 times as tall as the smaller. The smaller holds 2 litres. How much does the larger hold?",
        [("6 litres", "M7"), ("54 litres", None), ("18 litres", "M7"), ("162 litres", "calc")],
        "e) volume scale factor of similar objects", "L6"),
    mcq("Q1", P, "The areas of two similar maps are in the ratio 1 : 25. What is the ratio of their corresponding lengths?",
        [("1 : 5", None), ("1 : 25", "M6"), ("1 : 12.5", "M8"), ("1 : 625", "M8")],
        "f) relate the linear scale factor to the area scale factor", "L7"),
    # ---- Section 4: using similarity (L8)
    mcq("U1", P, "A photo 6 cm wide and 4 cm tall is resized to 9 cm wide for a school notice in Kisii. Which height keeps its shape?",
        [("7 cm, as 4 + 3", "M2"), ("4 cm: the height can stay the same", "M9"), ("About 2.7 cm, as 4 ÷ 1.5", "M3"), ("6 cm", None)],
        "g) apply similarity and enlargement to real-life situations", "L8"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="Two triangles whose corresponding angles are equal are similar.", ans="Always", wrong="M1",
         outcome="Understanding check (a)", lessons="L1"),
    dict(code="S2", kind="asn", paper=P, stem="An enlargement with a positive scale factor makes a shape bigger.", ans="Sometimes", wrong="M4",
         outcome="Understanding check (c)", lessons="L3"),
    dict(code="S3", kind="asn", paper=P, stem="If every length of a container is doubled, its capacity is doubled.", ans="Never", wrong="M7",
         outcome="Understanding check (e)", lessons="L6"),
    # ---- Section 6: who is right (the unit phenomenon)
    mcq("W1", P, "Who is right?",
        [("Achieng", "M7"), ("Kiprotich", None), ("Both of them", "M7"), ("Neither of them", "calc")], "e) volume scale factor (the unit phenomenon)", "L6"),
    dict(code="W2", kind="w2", paper=P, outcome="e) volume scale factor (the unit phenomenon)", lessons="L6"),
]
SECTIONS_ESS = [("Similar Figures", ["T1", "E1"]), ("Centre and Scale Factor", ["C1", "R1", "N1", "N2"]),
                ("Area and Volume Scale Factors", ["K1", "F1", "V1", "Q1"]), ("Using Similarity", ["U1"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"F1": [20, 125, 3.2, 50], "V1": [6, 54, 18, 162], "U1": [7, 4, F(8, 3), 6]}


def extra():
    errs = []
    # E1: 8 by 12 is 2 x (4 by 6); 6 by 8 is not (6/4 != 8/6); 4 by 12 is not
    if F(8, 4) != F(12, 6) or F(6, 4) == F(8, 6) or F(4, 4) == F(12, 6): errs.append("E1")
    # C1: every image point is 2 x the object point, so centre (0, 0), k = 2
    for (x, y), (u, v) in [((1, 1), (2, 2)), ((3, 1), (6, 2)), ((1, 2), (2, 4))]:
        if (2 * x, 2 * y) != (u, v): errs.append("C1")
    # R1: A(2, 1), A'(4, 2): the line through them passes through (0, 0), but one pair fixes only the line
    if F(1, 2) != F(2, 4): errs.append("R1")
    # N2: E + 2(P - E) = (1 + 8, 1 + 4) = (9, 5); (10, 6) = 2P; (3, 2) = E + (P - E)/2; (8, 4) = 2(P - E)
    E, Pp = (1, 1), (5, 3)
    if tuple(E[i] + 2 * (Pp[i] - E[i]) for i in range(2)) != (9, 5): errs.append("N2 key")
    if tuple(2 * Pp[i] for i in range(2)) != (10, 6) or tuple(E[i] + F(Pp[i] - E[i], 2) for i in range(2)) != (3, 2) or tuple(2 * (Pp[i] - E[i]) for i in range(2)) != (8, 4): errs.append("N2 distractors")
    # K1: 10 x 15 = 150; k = 3; 150 x 9 = 1350 = 30 x 45
    if 10 * 15 * 9 != 30 * 45 or 150 * 3 != 450 or 30 * 15 != 450: errs.append("K1")
    # F1: k = 10/4 = 5/2; area 8 x 25/4 = 50; 8 x 5/2 = 20; 8 x 125/8 = 125; 8 / (5/2) = 3.2
    k = F(10, 4)
    if 8 * k * k != 50 or 8 * k != 20 or 8 * k ** 3 != 125 or F(8) / k != F("3.2"): errs.append("F1")
    # V1: 2 x 27 = 54; 2 x 3 = 6; 2 x 9 = 18; 2 x 81 = 162
    if 2 * 3 ** 3 != 54 or 2 * 3 != 6 or 2 * 9 != 18 or 2 * 3 ** 4 != 162: errs.append("V1")
    # Q1: sqrt(25) = 5
    if 5 * 5 != 25 or F(25, 2) != F("12.5") or 25 * 25 != 625: errs.append("Q1")
    # U1: k = 9/6 = 3/2; 4 x 3/2 = 6; 4 / (3/2) = 8/3 (about 2.7)
    k = F(9, 6)
    if 4 * k != 6 or F(4) / k != F(8, 3) or 4 + (9 - 6) != 7: errs.append("U1")
    # W1: 10 x 6 x 5 = 300; doubled lengths 20 x 12 x 10 = 2400 = 300 x 8
    if 20 * 12 * 10 != 300 * 8 or 10 * 6 * 5 != 300: errs.append("W1")
    return errs


spec = dict(
    MODULE="essmath_2_1", UNIT_ID=UID, TITLE_SUB="Similarity and Enlargement", SS_NUM="2.1", SS_FOLDER="SS2.1_Similarity_and_Enlargement",
    OUT_NAME="Essential_Mathematics_Similarity_and_Enlargement_v3", PFX="Essential_Mathematics_Similarity_and_Enlargement_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Similarity and Enlargement · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A designer has a box 10 cm long, 6 cm wide and 5 cm tall (300 cm³). She makes a new box with every length doubled. Two learners found the volume of the new box.",
            heads=("Achieng’s working", "Kiprotich’s working"),
            rows=(["Every length × 2, so volume × 2", "= 300 × 2", "= 600 cm³"],
                  ["Every length × 2, so volume × 2 × 2 × 2", "= 300 × 8", "= 2 400 cm³"])),
    NOT_TESTED=["Not tested on this paper: drawing images on squared paper with ruler and rays (Lessons 2 to 4), making the paper nets and containers (Lessons 9 and 10) and the digital resize (Lesson 11). Check these in the learners’ records.",
                "The paper has no diagrams (EM geometry rule 4): every figure is described in words and every point by its coordinates. Every scale factor is a whole number or a simple fraction, so no calculator or table is needed. Learners may sketch on the back of the answer sheet."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 6 litres in V1 means the volume was multiplied by k, not k³).",
                 "“Which working…?” (K1) shows whether a learner squares the length factor for an area.",
                 "True / False (T1) checks four facts: rectangles are not all similar, a factor of ½ shrinks, area grows by k², and equal volumes do not prove similarity.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer. It uses the unit phenomenon (a designer who doubles every length but expects only twice the capacity).",
                 "The real-life question (U1) resizes a photo for a school notice in Kisii: it asks which height keeps the shape."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.1 Similarity and Enlargement, as printed in the unit data (UNIT.learningOutcomes): a) identify properties of similar figures, b) determine the centre of enlargement and the linear scale factor, c) draw the image given the centre and the linear scale factor, d) determine the area scale factor, e) determine the volume scale factor, f) relate the linear scale factor to the area and volume scale factors, g) apply similarity and enlargement to real-life situations, h) appreciate the use of similarity and enlargement (attitude, not scored). Negative scale factors are excluded by KICD. Lesson numbers are the lessons of the 12-lesson unit essmath_2_1. Lesson 12 (the independent audit) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Similar Figures", "Whether learners check a common ratio of corresponding sides, not appearance or angles alone.",
            "Any two rectangles accepted as similar (M1); the same length added to each side (M2); only one length doubled (M9).",
            "Lesson 1: write the side ratios of each pair of rectangles as fractions. Ask: “Is the long-side ratio the same as the short-side ratio?”"),
           ("Section 2: Centre and Scale Factor", "Whether learners find the factor as image ÷ object, fix the centre from two or more pairs, accept a factor of ½, and enlarge from a centre that is not the origin.",
            "The factor upside down, or the centre fixed from one pair (M3); a factor of ½ rejected or read as doubling (M4); the coordinates multiplied when the centre is not the origin, or a vertex taken as the centre (M5).",
            "Lessons 2 to 4: on squared paper, draw the ray from the centre through each point. Ask: “How far is the point from the centre? How far must the image be?” Use subtract the centre, multiply, add the centre back."),
           ("Section 3: Area and Volume Scale Factors", "Whether learners use k² for area, k³ for volume, and a square root to go back from an area ratio.",
            "An area multiplied by k (M6); a volume multiplied by k or k² (M7); an area ratio halved or squared instead of square-rooted (M8); only one side scaled (M9).",
            "Lessons 5 to 7: draw a 1 by 1 square and a 3 by 3 square; count the unit squares. Build a 2 by 2 by 2 cube from unit cubes and count them. Ask: “How many times bigger is each length? Each area? Each volume?”"),
           ("Section 4: Using Similarity", "Whether learners keep the shape of a photo by using the same factor for both lengths.",
            "The same 3 cm added to the height (M2); the height left unchanged (M9); the height divided by the factor (M3).",
            "Lesson 8: ask: “By what number was the width multiplied? What must happen to the height so the photo is not stretched?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Always”, S2 is “Sometimes” and S3 is “Never”.",
            "S1: learners who say “Sometimes” or “Never” have not separated triangles from other shapes (M1). S2: learners who say “Always” think a positive factor must enlarge (M4). S3: learners who say “Always” or “Sometimes” think capacity grows like length (M7).",
            "Ask: “Can you find a case that breaks the rule?” (a scale factor of ½ for S2; a 1 cm cube and a 2 cm cube for S3)."),
           ("Who Is Right?", "Whether learners multiply a volume by k³ when every length is multiplied by k.",
            "Learners who choose Achieng or “Both” multiply the volume by the length factor (M7), the error of the unit phenomenon.",
            "Lesson 6: stack unit cubes into a 1 by 1 by 1 cube and a 2 by 2 by 2 cube. Ask: “How many small cubes fill the big one?”")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Similar Figures, Centre and Scale Factor, Area and Volume Scale Factors; 13 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Similar Figures, Centre and Scale Factor, Area and Volume Scale Factors (13 lines)", 13)],
    W2_RUBRIC=["1 point: says Achieng multiplied the volume by 2, the length factor.",
               "1 point: gives the reason: length, width and height are each doubled, so the volume is multiplied by 2 × 2 × 2 = 8, and 300 × 8 = 2 400 cm³.",
               "1 point: shows a check, e.g. 20 × 12 × 10 = 2 400 cm³ worked directly, or eight of the old boxes fitting inside the new one (two along each edge)."],
    W2_NOTE="A learner who chose Achieng or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (similarity between objects; enlargement; scale factors linear, area and volume, negative scale factor not included; application) and UNIT.learningOutcomes. The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.1 lists similar figures, the centre and linear scale factor, drawing images, the area and volume scale factors and their relation, and applications. Negative scale factors are excluded. The paper has no calculator and no diagrams, so every factor is a whole number or a simple fraction and every point is given by coordinates. Coverage below.",
    BL_COVER_ROWS=[
        ["a) identify properties of similar figures", "L1", "Yes", "T1 i, E1, S1"],
        ["b) determine the centre of enlargement and the linear scale factor", "L2", "Yes", "C1, R1"],
        ["c) draw the image of an object given the centre and the linear scale factor", "L3, L4", "Partly (the image point is found, not drawn)", "T1 ii, N1, N2, S2"],
        ["d) determine the area scale factor of similar figures", "L5", "Yes", "T1 iii, K1, F1"],
        ["e) determine the volume scale factor of similar objects", "L6", "Yes", "V1, S3, W1, W2"],
        ["f) relate the linear scale factor to area and volume scale factors", "L7", "Yes", "T1 iv, Q1"],
        ["g) apply similarity and enlargement to real-life situations", "L8 to L11", "Yes", "U1, K1, W1"],
        ["h) appreciate the use of similarity and enlargement (attitude)", "L8 to L11", "Not scored", "-"]],
    BL_SECTIONS="Similar Figures (the True/False set T1, E1), Centre and Scale Factor (C1, R1, N1, N2), Area and Volume Scale Factors (K1 with “Which working…?”, F1, V1, Q1), Using Similarity (U1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (K1), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No diagrams (EM geometry rule 4, scaling note). Every figure is described in words and every point is given by its coordinates (triangle ABC and its image; P(5, 3) with centre E(1, 1)). Black and white only; no colour-dependent item. Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. Linear factors are 2, 3, ½, 5/2 and 3/2; area and volume factors are their squares and cubes (9, 25/4, 27). The only root is √25 = 5. No decimal is needed except 3.2 and 2.7 (distractors).",
    BL_NOTATION="Notation: k for the linear scale factor, image points with a prime (A′), coordinates in brackets, ratios with a colon (1 : 25), cm², cm³ and litres, the true minus sign. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (13 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and knowledge statements: M1 (Lesson 1: are all rectangles similar?), M2 (Lesson 1 and the unit phenomenon: adding instead of multiplying), M3 (Lesson 2: why one point pair is not enough; image ÷ object), M4 (Lesson 3: is k = ½ allowed despite the word enlargement?), M5 (Lesson 4: why 2P uses the wrong centre), M6 (Lesson 5: where the second factor of k comes from), M7 (Lesson 6 and the unit phenomenon: twice the lengths is not twice the capacity; changing only the height), M8 (Lesson 7: do roots or equal volumes prove similarity?), M9 (Lessons 8 and 11 and the unit phenomenon: a photo resized in one direction loses its shape).",
    BL_REAL_LIFE="Real-life items: U1 (a photo for a school notice in Kisii; Lesson 8), K1 (an enlarged photo), V1 (similar tins), W1 (a designer’s box). All numbers invented.",
    BL_PROBLEMS=[
        "1. KICD outcome c) says “draw the image”. A paper with no diagrams cannot test drawing; N1 and N2 test where an image point goes. Drawing is left to the lessons and the learners’ records.",
        "2. The lessons rely on companion cards SE1 to SE12 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “Predict factors for all three planned pairs”, “k1/2is allowed”). Readable, but should be cleaned before teachers use it. Not changed here.",
        "4. V1 and W1 treat capacity as ideal geometric volume (thin walls), as Lesson 6 does; Lesson 8 adds that a real container may differ.",
        "5. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): positive scale factors only, as KICD states (“Negative scale factor will not be included”).",
        "ASSUMPTION: R1’s key is that one pair fixes only a line through the centre (Lesson 2: “Why is one point pair insufficient?”). The line through A(2, 1) and A′(4, 2) does pass through the origin, but one pair cannot show it.",
        "ASSUMPTION: S1 (triangles with equal corresponding angles are similar) is “Always”, as Lesson 1’s Explain phase contrasts triangle angle evidence with arbitrary quadrilaterals.",
        "ASSUMPTION: U1 keeps the photo’s shape (locked aspect ratio, Lesson 11); a cropped photo is not considered."],
    BL_INVENTED=[
        ["T1", "four statements", "i F (rectangles need a common side ratio, M1). ii T (k = ½ shrinks, M4). iii T (3² = 9, M6). iv F (equal volume does not prove similarity, M8). Keys F T T F."],
        ["E1", "4 cm by 6 cm", "8 by 12 (key, k = 2). 6 by 8 (2 cm added, M2); 4 by 12 (one length doubled, M9); any rectangle (M1)."],
        ["C1", "A(1, 1), B(3, 1), C(1, 2) to A′(2, 2), B′(6, 2), C′(2, 4)", "Centre (0, 0), k = 2 (key). k = ½ (object ÷ image, M3); centre (1, 1), a vertex (M5); k = 4 from A′B′ alone (slip)."],
        ["R1", "A(2, 1), A′(4, 2)", "One pair fixes only the line (key). The origin for sure (M3); centre at A (M5); the midpoint (slip)."],
        ["N1", "centre O, k = ½", "Each side halves, each image point halfway from O (key). Not allowed (M4); doubles (M4); same length (slip)."],
        ["N2", "P(5, 3), centre E(1, 1), k = 2", "P′(9, 5) (key: E + 2(P − E)). (10, 6) (2P, M5); (3, 2) (halved, M3); (8, 4) (centre not added back, M5)."],
        ["K1", "10 cm by 15 cm, 10 cm to 30 cm", "150 × 3 × 3 = 1 350 cm² (key). 150 × 3 (M6); 30 × 15, one side only (M9); 150 + 3 + 3 (slip)."],
        ["F1", "sides 4 and 10, area 8 cm²", "50 cm² (key: 8 × (5/2)²). 20 (× k, M6); 125 (× k³, M7); 3.2 (÷ k, M3)."],
        ["V1", "k = 3, 2 litres", "54 litres (key: × 27). 6 (× k, M7); 18 (× k², M7); 162 (× 3⁴, slip)."],
        ["Q1", "area ratio 1 : 25", "1 : 5 (key). 1 : 25 (M6); 1 : 12.5 (halved, M8); 1 : 625 (squared, M8)."],
        ["U1", "6 by 4 to 9 wide", "6 cm (key, k = 3/2). 7 (+3, M2); 4 (one direction, M9); about 2.7 (÷ k, M3)."],
        ["S1 to S3", "triangles; k > 0; doubled container", "S1 Always. S2 Sometimes (k > 1 enlarges, k < 1 reduces, k = 1 keeps the size). S3 Never (the capacity is multiplied by 8)."],
        ["W1, W2", "box 10 × 6 × 5, every length doubled", "Kiprotich is right: 300 × 8 = 2 400 cm³. Achieng multiplies by the length factor (M7)."]],
    BL_JUDGE=[
        "N1 and N2 test where an image point goes, not the drawing itself. Is that enough for outcome c) on a no-diagram paper?",
        "R1 asks what one pair of points shows. Is “another pair is needed” clear to Essential learners?",
        "S1 (triangles with equal angles are always similar): is this fair for Essential learners, given Lesson 1 only contrasts triangles with quadrilaterals?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 8 (Lesson 8 through U1 and K1). Lessons 9 to 11 (nets, made containers, digital resize) are practical and reached only through U1’s locked-shape idea. NOT reached: Lesson 12 (the independent audit, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to test “draw the image” on a paper with no diagrams; this set asks where an image point goes and leaves drawing to the lessons."],
)

if __name__ == "__main__":
    S1.run_single(spec)
