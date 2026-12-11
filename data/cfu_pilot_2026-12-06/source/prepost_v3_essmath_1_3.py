#!/usr/bin/env python3
"""Essential_Mathematics_Quadratic_Equations_I_v3 (module essmath_1_3, unit ARES-U-BRYNC4W6): ONE paper (Essential Mathematics,
30 minutes, no calculator, no tables, same test pre and post). Engine: prepost_v3_maths_engine.py via prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_1_3.py"""
import sys, datetime
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

P = "ess"
LESSONS = [
    (1, "ARES-L-JRY7Q2DA", "What does the letter measure?"),
    (2, "ARES-L-8HYXJDS0", "Which condition makes an equation?"),
    (3, "ARES-L-GB8QSXSN", "Can multiplication be undone?"),
    (4, "ARES-L-69VNAJA5", "Which pair has both the right sum and product?"),
    (5, "ARES-L-QEAY8NMT", "How does a non-unit leading coefficient change factoring?"),
    (6, "ARES-L-2155S1E0", "Which roots does zero product permit?"),
    (7, "ARES-L-FG1XS28W", "Which algebraic roots describe possible designs?"),
    (8, "ARES-L-JVD1H2B4", "Can another team reproduce our model audit?"),
    (9, "ARES-L-2ECH03Z4", "Independent quadratic design audit"),
]
CODES = [
    ("M1", "Mixes up area and perimeter: adds the side lengths for an area (x + (x + 3)), or uses a perimeter when the area is given.", "Forming"),
    ("M2", "Expands a product only partly: x(x + 3) = x² + 3, multiplying only the first term.", "Forming"),
    ("M3", "Chooses a factor pair with the right product but the wrong sum (2 and 9 for x² + 9x + 18).", "Factorising"),
    ("M4", "Gets the signs wrong: in a factor pair ((x + 5)(x − 4) for x² − x − 20), in a root (x − 5 = 0 read as x = −5), or when moving a term to the other side.", "Factorising, solving"),
    ("M5", "Misuses the difference of two squares: factorises a sum of squares, or square-roots only one term (4p² − 49 as (4p − 7)(p + 7)).", "Factorising"),
    ("M6", "Factorises a non-unit leading coefficient wrongly: matches only the first and last terms, or drops the leading coefficient.", "Factorising"),
    ("M7", "Uses the zero-product rule when the product is not 0: from x(x + 2) = 15 writes x = 15 or x + 2 = 15, or sets the factors to 0 before rearranging; or thinks one factor must equal the product.", "Solving"),
    ("M8", "Loses or doubles a root: divides x² = 7x by x and loses x = 0, or counts a repeated root as two different solutions.", "Solving"),
    ("M9", "Keeps a root that the situation rules out: accepts a negative length as a design.", "Applications"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: forming expressions and equations (L1, L2, L3)
    mcq("F1", P, "Chairs in a hall are set out in n rows. Each row has (n + 4) chairs. Which expression gives the number of chairs?",
        [("n² + 4n", None), ("2n + 4", "M1"), ("n² + 4", "M2"), ("4n²", "calc")], "a), b) form quadratic expressions", "L1"),
    mcq("F2", P, "A rectangular garden is x m wide and (x + 3) m long. Its area is 40 m². Which equation is correct?",
        [("2x + 3 = 40", "M1"), ("x² + 3 = 40", "M2"), ("x² + 3x − 40 = 0", None), ("4x + 6 = 40", "M1")], "b) form quadratic equations from real-life situations", "L2"),
    dict(code="F3", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("x(x + 5) = x² + 5x", "T", "M2"), ("x² + 16 = (x + 4)(x − 4)", "F", "M5"),
                ("(x − 2)(x + 6) = x² + 4x − 12", "T", "M4"), ("x² = 3x has only one solution, x = 3.", "F", "M8")],
         outcome="a), c), d) expanding, factorising, roots", lessons="L1, L3, L4, L6"),
    # ---- Section 2: factorising (L3 to L5)
    mcq("K1", P, "Factorise 4p² − 49.",
        [("(2p − 7)(2p − 7)", "M4"), ("(4p − 7)(p + 7)", "M5"), ("(2p − 49)(2p + 1)", "calc"), ("(2p − 7)(2p + 7)", None)], "c) factorise (difference of two squares)", "L3"),
    mcq("K2", P, "Factorise x² − x − 20.",
        [("(x + 5)(x − 4)", "M4"), ("(x − 5)(x + 4)", None), ("(x − 10)(x + 2)", "M3"), ("(x − 5)(x − 4)", "M4")], "c) factorise (signed pairs)", "L4"),
    mcq("K3", P, "Which working factorises x² + 9x + 18 correctly?",
        [("(x + 3)(x + 6), since 3 × 6 = 18 and 3 + 6 = 9", None), ("(x + 2)(x + 9), since 2 × 9 = 18 and 9 is the middle number", "M3"),
         ("(x + 1)(x + 18), since 1 × 18 = 18, the last number", "M3"), ("(x − 3)(x − 6), since −3 × −6 = 18 and 3 + 6 = 9", "M4")], "c) factorise (sum and product)", "L4"),
    mcq("K4", P, "Factorise 3x² + 7x + 2.",
        [("(3x + 2)(x + 1)", "M6"), ("(x + 1)(x + 2)", "M6"), ("(3x + 1)(x + 2)", None), ("(3x − 1)(x − 2)", "M4")], "c) factorise (leading coefficient 3)", "L5"),
    # ---- Section 3: solving and using quadratic equations (L6, L7)
    mcq("E1", P, "Solve x² = 7x.",
        [("x = 7 only", "M8"), ("x = 0 or x = 7", None), ("x = −7 or x = 0", "M4"), ("x = 0 only", "calc")], "d) solve by factorisation (common factor)", "L6"),
    mcq("E2", P, "Solve x(x + 2) = 15.",
        [("x = 15 or x = 13", "M7"), ("x = 0 or x = −2", "M7"), ("x = −3 or x = 5", "M4"), ("x = 3 or x = −5", None)], "d) solve by factorisation (rearrange first)", "L6"),
    mcq("E3", P, "How many different solutions does x² − 10x + 25 = 0 have?",
        [("One: x = 5", None), ("Two: x = 5 and x = 5", "M8"), ("Two: x = 5 and x = −5", "M4"), ("None, as 25 is positive", "calc")], "d) solve by factorisation (repeated root)", "L6"),
    mcq("A1", P, "A rectangular plot in Nyandarua is twice as long as it is wide. Its area is 50 m². How wide is it?",
        [("25 m", "calc"), ("8⅓ m", "M1"), ("5 m", None), ("−5 m", "M9")], "b), d), e) form and solve in a real-life situation", "L2, L7"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="If two numbers multiply to give 12, then one of them is 12.", ans="Sometimes", wrong="M7",
         outcome="Understanding check (d)", lessons="L6"),
    dict(code="S2", kind="asn", paper=P, stem="x² − 9 = (x − 3)(x + 3), whatever the value of x.", ans="Always", wrong="M5",
         outcome="Understanding check (c)", lessons="L3"),
    dict(code="S3", kind="asn", paper=P, stem="Dividing both sides of x² = 4x by x keeps every solution of the equation.", ans="Never", wrong="M8",
         outcome="Understanding check (d)", lessons="L6"),
    # ---- Section 5: who is right
    mcq("W1", P, "Who is right?",
        [("Wanjiru", "M9"), ("Otieno", None), ("Both of them", "M9"), ("Neither of them", "calc")], "d), e) roots in a real-life situation", "L7"),
    dict(code="W2", kind="w2", paper=P, outcome="d), e) roots in a real-life situation", lessons="L6, L7"),
]
SECTIONS_ESS = [("Forming Expressions and Equations", ["F1", "F2", "F3"]), ("Factorising", ["K1", "K2", "K3", "K4"]),
                ("Solving and Using Quadratic Equations", ["E1", "E2", "E3", "A1"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]),
                ("Who Is Right?", ["W1", "W2"])]
NUM = {"A1": [25, 25/3, 5, -5]}


def extra():
    errs = []
    rng = range(-30, 31)
    same = lambda f, g: all(f(x) == g(x) for x in rng)
    # F1, F2, F3
    if not same(lambda n: n * (n + 4), lambda n: n * n + 4 * n): errs.append("F1")
    if not all((x * (x + 3) == 40) == (x * x + 3 * x - 40 == 0) for x in rng): errs.append("F2")
    if not (same(lambda x: x * (x + 5), lambda x: x * x + 5 * x) and not same(lambda x: x * x + 16, lambda x: (x + 4) * (x - 4))
            and same(lambda x: (x - 2) * (x + 6), lambda x: x * x + 4 * x - 12) and {x for x in rng if x * x == 3 * x} == {0, 3}): errs.append("F3")
    # K1 to K4: the key is an identity, every distractor is not
    keys = [(lambda p: 4 * p * p - 49, lambda p: (2 * p - 7) * (2 * p + 7), [lambda p: (2 * p - 7) ** 2, lambda p: (4 * p - 7) * (p + 7), lambda p: (2 * p - 49) * (2 * p + 1)]),
            (lambda x: x * x - x - 20, lambda x: (x - 5) * (x + 4), [lambda x: (x + 5) * (x - 4), lambda x: (x - 10) * (x + 2), lambda x: (x - 5) * (x - 4)]),
            (lambda x: x * x + 9 * x + 18, lambda x: (x + 3) * (x + 6), [lambda x: (x + 2) * (x + 9), lambda x: (x + 1) * (x + 18), lambda x: (x - 3) * (x - 6)]),
            (lambda x: 3 * x * x + 7 * x + 2, lambda x: (3 * x + 1) * (x + 2), [lambda x: (3 * x + 2) * (x + 1), lambda x: (x + 1) * (x + 2), lambda x: (3 * x - 1) * (x - 2)])]
    for i, (orig, key, wrongs) in enumerate(keys):
        if not same(orig, key): errs.append(f"K{i + 1} key")
        if any(same(orig, w) for w in wrongs): errs.append(f"K{i + 1} a distractor is also right")
    # E1 to E3, A1: solution sets by search (all roots are integers here)
    sol = lambda f: {x for x in rng if f(x) == 0}
    if sol(lambda x: x * x - 7 * x) != {0, 7}: errs.append("E1")
    if sol(lambda x: x * (x + 2) - 15) != {3, -5}: errs.append("E2")
    if sol(lambda x: x * x - 10 * x + 25) != {5}: errs.append("E3")
    if sol(lambda x: 2 * x * x - 50) != {5, -5} or 5 * 10 != 50: errs.append("A1")
    # W1, W2: x(x + 1) = 12 -> x^2 + x - 12 = (x + 4)(x - 3)
    if sol(lambda x: x * (x + 1) - 12) != {3, -4} or not same(lambda x: x * x + x - 12, lambda x: (x + 4) * (x - 3)) or 3 * 4 != 12: errs.append("W1")
    # S1 Sometimes (12 x 1; 3 x 4), S2 Always (identity), S3 Never (x = 0 is lost)
    if not (12 * 1 == 12 and 3 * 4 == 12): errs.append("S1")
    if not same(lambda x: x * x - 9, lambda x: (x - 3) * (x + 3)): errs.append("S2")
    if sol(lambda x: x * x - 4 * x) != {0, 4}: errs.append("S3")
    return errs


spec = dict(
    MODULE="essmath_1_3", UNIT_ID="ARES-U-BRYNC4W6", TITLE_SUB="Quadratic Equations I", SS_NUM="1.3", SS_FOLDER="SS1.3_Quadratic_Equations_I",
    OUT_NAME="Essential_Mathematics_Quadratic_Equations_I_v3", PFX="Essential_Mathematics_Quadratic_Equations_I_",
    HEADER_TXT="Grade 10 Essential Mathematics · Quadratic Equations I · Pre/Post Assessment v3 (pilot draft) · Unit ARES-U-BRYNC4W6",
    BUILD_DATE="11 December 2026", BUILD_DT=datetime.datetime(2026, 12, 11),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A sign is x m wide and (x + 1) m long. Its area is 12 m², so x² + x − 12 = 0, which factorises as (x + 4)(x − 3) = 0. Two learners wrote their conclusions.",
            heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["x = −4 or x = 3.", "Both make the equation true,", "so the sign can be −4 m or 3 m wide."],
                  ["x = −4 or x = 3.", "Both make the equation true, but a width", "cannot be negative, so the sign is 3 m wide", "and 4 m long."])),
    NOT_TESTED=["Not tested on this paper: drawing area and row models on squared paper (Lesson 1), writing a source note and making an application for another team (Lesson 8), and the independent task (Lesson 9). Check these during the lessons.",
                "The paper has no diagrams and needs no calculator: every situation is described in words, and every root is a whole number."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, a factor pair with the right product but the wrong sum, or a root lost by dividing by x).",
                 "“Which working…?” (K3) shows whether a learner checks both the sum and the product of a factor pair.",
                 "True / False (F3) checks four statements: an expansion, a sum of squares, a signed product and the roots of x² = 3x.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions (F1, F2, A1 and W1) use chairs in a hall, a garden, a plot in Nyandarua and a sign."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 1.3 Quadratic Equations (I), as printed in the unit data (UNIT.learningOutcomes): a) form algebraic expressions, b) form quadratic expressions and equations from real-life situations, c) factorise, d) solve by factorisation, e) recognise use in real life. Lesson numbers are the lessons of the 9-lesson unit essmath_1_3. Lesson 9 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Forming Expressions and Equations", "Whether learners write a product for an area or a row array, write an equation from a known total, and expand correctly.",
            "Sides added for an area or a perimeter used (M1); only the first term multiplied, x(x + 3) = x² + 3 (M2); a sum of squares factorised (M5); a root lost (M8).",
            "Lessons 1 and 2: draw the rectangle and label the sides. Ask: “Is this an area or a perimeter? What units?” and “What must equal 40?”"),
           ("Section 2: Factorising", "Whether learners find the pair with the right sum AND product, keep the signs, use the difference of two squares, and handle a leading coefficient 3.",
            "A pair with the right product only (M3); signs swapped (M4); 4p² − 49 not square-rooted in both terms (M5); only the first and last terms matched for 3x² + 7x + 2 (M6).",
            "Lessons 3 to 5: multiply the answer back out. Ask: “Does the middle term come back?” A factorisation is right only if its expansion is the whole expression."),
           ("Section 3: Solving and Using Quadratic Equations", "Whether learners rearrange to 0 before using the zero-product rule, keep the root 0, count a repeated root once, and choose a root that fits the situation.",
            "Factors set equal to 15 (M7); x = 0 lost by dividing (M8); a repeated root counted twice (M8); signs of roots (M4); 25 m from x² = 25 (slip).",
            "Lessons 6 and 7: “Is one side 0 yet?” Substitute every root back into the original equation, then ask “Can this be a length?”"),
           ("Always / Sometimes / Never", "Understanding behind the methods. S1 is “Sometimes”, S2 is “Always” and S3 is “Never”.",
            "S1: learners who say “Always” think the zero-product idea works for any product (M7). S2: learners who say “Sometimes” or “Never” do not trust the identity (M5). S3: learners who say “Always” or “Sometimes” divide by x and lose x = 0 (M8).",
            "Ask: “Can you find a case that breaks the rule?” (3 × 4 = 12 for S1; x = 10 gives 91 = 7 × 13 for S2; x = 0 in x² = 4x for S3)."),
           ("Who Is Right?", "Whether learners keep both roots in the working but reject the one the situation rules out, with a reason.",
            "Learners who choose Wanjiru or “Both” accept a negative width (M9).",
            "Lesson 7: both roots make the equation true; only the positive one is a width. Check: 3 m × 4 m = 12 m².")],
    LEVEL_TEXT="Give each learner a level for Sections 2 and 3 together (Factorising and Solving) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 2 and 3 Factorising and Solving (8 lines)", 8)],
    W2_RUBRIC=["1 point: says Wanjiru kept x = −4 as a width, but a width cannot be negative.",
               "1 point: gives the reason: both roots make the equation true, but the situation needs a positive length, so x = −4 is rejected and x = 3 is used.",
               "1 point: shows a check, e.g. the sign is 3 m by 4 m and 3 × 4 = 12 m², or substitutes x = 3: 3 × (3 + 1) = 12."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (formation of quadratic expressions; factorisation and solving quadratic equations; applications) and UNIT.learningOutcomes a) to e). The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 1.3 lists forming quadratic expressions and equations, factorising, solving by factorisation and applications. Coverage below.",
    BL_COVER_ROWS=[
        ["a) form algebraic expressions from different situations", "L1", "Yes", "F1, F3 i"],
        ["b) form quadratic expressions and equations from real-life situations", "L1, L2", "Yes", "F1, F2, A1"],
        ["c) factorise quadratic expressions", "L3 to L5", "Yes (common factor, difference of two squares, monic, leading coefficient 3)", "K1 to K4, F3 ii, iii, S2"],
        ["d) solve quadratic equations by factorisation", "L6, L7", "Yes", "E1, E2, E3, A1, F3 iv, S1, S3, W1"],
        ["e) recognise use of quadratic expressions in real life", "L7, L8", "Yes (rejecting a root a situation rules out)", "A1, W1, W2"]],
    BL_SECTIONS="Forming Expressions and Equations (F1, F2 and the True/False set F3), Factorising (K1 to K4), Solving and Using Quadratic Equations (E1 to E3, A1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (K3), a True/False set (F3), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. Every root is a whole number (largest 7 in E1, 5 in A1), and the largest product is 70 or less; nothing needs to be printed in a question.",
    BL_NOTATION="Notation: ² for squares, the true minus sign, brackets for factors, “or” between roots. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 2 and 3 together (Factorising and Solving, 8 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and checks: M1 (Lesson 1: can x + (x + 3) be the area?), M2 (Lesson 1: expand x(x + 3)), M3 (Lesson 4: do 6 and 2 factor x² + 7x + 12?), M4 (Lesson 4: signed pairs), M5 (Lesson 3: a sum of squares is not a difference of squares), M6 (Lesson 5: why the split pair must multiply to 6, not 3), M7 (Lesson 6 exit: x(x + 2) = 12 is not yet a zero product), M8 (Lesson 6: dividing x² = 5x by x loses a root; a repeated root is one root), M9 (Lesson 7 and the unit phenomenon: a negative side length).",
    BL_REAL_LIFE="Real-life items: F1 (chairs in rows in a hall), F2 (a garden’s area), A1 (a plot in Nyandarua, twice as long as wide), W1 (a sign with a negative root, the unit phenomenon). All numbers invented.",
    BL_PROBLEMS=[
        "1. The lessons rely on companion cards QE1 to QE9 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text and the Final Explanation only.",
        "2. Lesson 9 allows a calculator to check completed arithmetic. The P0 decision for this test is no calculator; the test needs none.",
        "3. Lesson text has many missing spaces (e.g. “Predict whether6 and2 will factor”). Cosmetic; not changed.",
        "4. The unit is an evaluation copy of the lesson materials (subtitleDoc) and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): only what the lessons teach AND KICD asks: expressions from area and row models, equations in zero form, common factor, difference of two squares, monic trinomials with signs, a leading coefficient 3 by grouping, the zero-product rule, repeated roots and rejecting a root that a situation rules out. No completing the square, no formula, no graphs.",
        "ASSUMPTION: A1 needs learners to form 2x² = 50 themselves (twice as long as wide). It is the hardest item; the teacher may judge it too long for Essential learners.",
        "ASSUMPTION: K4 uses a leading coefficient 3 (Lesson 5 uses 2 and 3). Lesson 5 is the only lesson on it; one item only."],
    BL_INVENTED=[
        ["F1", "n rows of (n + 4) chairs", "n(n + 4) = n² + 4n. 2n + 4 (added, M1); n² + 4 (partial expansion, M2); 4n² (slip)."],
        ["F2", "x by (x + 3), area 40", "x(x + 3) = 40, so x² + 3x − 40 = 0. 2x + 3 = 40 (sides added, M1); 4x + 6 = 40 (perimeter, M1); x² + 3 = 40 (M2)."],
        ["F3", "four statements", "i T. ii F: (x + 4)(x − 4) = x² − 16 (M5). iii T: x² + 6x − 2x − 12. iv F: x² = 3x gives x = 0 or 3 (M8). Keys T F T F."],
        ["K1", "4p² − 49", "(2p)² − 7² = (2p − 7)(2p + 7). (2p − 7)² (sign, M4); (4p − 7)(p + 7) (M5); (2p − 49)(2p + 1) (slip)."],
        ["K2", "x² − x − 20", "−5 × 4 = −20, −5 + 4 = −1: (x − 5)(x + 4). (x + 5)(x − 4) gives +x (M4); (x − 10)(x + 2) gives −8x (M3); (x − 5)(x − 4) gives +20 (M4)."],
        ["K3", "x² + 9x + 18", "3 + 6 = 9 and 3 × 6 = 18: (x + 3)(x + 6). (x + 2)(x + 9) and (x + 1)(x + 18) have product 18 but sums 11 and 19 (M3); (x − 3)(x − 6) gives −9x (M4)."],
        ["K4", "3x² + 7x + 2", "ac = 6, split 7x = 6x + x: 3x(x + 2) + 1(x + 2) = (3x + 1)(x + 2). (3x + 2)(x + 1) = 3x² + 5x + 2 (M6); (x + 1)(x + 2) drops the 3 (M6); (3x − 1)(x − 2) gives −7x (M4)."],
        ["E1", "x² = 7x", "x(x − 7) = 0: x = 0 or 7. 7 only (divided by x, M8); −7 (sign, M4); 0 only (slip)."],
        ["E2", "x(x + 2) = 15", "x² + 2x − 15 = (x + 5)(x − 3) = 0: x = 3 or −5. 15 or 13 (factors set to 15, M7); 0 or −2 (factors set to 0 too early, M7); −3 or 5 (signs, M4)."],
        ["E3", "x² − 10x + 25 = 0", "(x − 5)² = 0: one solution, x = 5. Counted twice (M8); ±5 (M4); none (slip)."],
        ["A1", "twice as long as wide, 50 m²", "x × 2x = 50, x² = 25, x = 5 m (the plot is 5 m by 10 m). 25 (no square root, slip); 8⅓ (2(x + 2x) = 50, the area used as a perimeter, M1); −5 (the negative root kept as a width, M9)."],
        ["S1 to S3", "products; identity; dividing by x", "S1: 12 × 1 = 12 but 3 × 4 = 12: Sometimes. S2: (x − 3)(x + 3) = x² − 9 for every x: Always. S3: x² = 4x has x = 0 and 4; dividing by x loses 0: Never."],
        ["W1, W2", "sign x by (x + 1), area 12", "(x + 4)(x − 3) = 0: x = −4 or 3. Otieno is right: 3 m by 4 m, 3 × 4 = 12. Wanjiru keeps a negative width (M9)."]],
    BL_JUDGE=[
        "A1 asks learners to form 2x² = 50 themselves. Is it fair for Essential learners in 30 minutes, or should the equation be given?",
        "K4 (leading coefficient 3): Lesson 5 is the only lesson on it. Keep one item, or drop it for Essential learners?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached: Lesson 8 (auditing claims and making an application for another team; its ideas are tested through F3, E1 and W1) and Lesson 9 (the independent design audit, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how many factorising methods an Essential paper should test; this set has one item per method taught (Lessons 3 to 5)."],
)

if __name__ == "__main__":
    S1.run_single(spec)
