#!/usr/bin/env python3
"""Essential_Mathematics_Indices_v3 (module essmath_1_2, unit ARES-U-C1DF7840): ONE paper (Essential Mathematics, 30 minutes,
no calculator, no tables, same test pre and post; P0 decisions). Engine: prepost_v3_maths_engine.py via the one-paper wrapper
prepost_v3_ess_single.py (the engine is not changed).
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_1_2.py"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

P = "ess"
LESSONS = [
    (1, "ARES-L-RFYA4QWB", "What is being multiplied repeatedly?"),
    (2, "ARES-L-HSBVDEMX", "Why do exponents add in a same-base product?"),
    (3, "ARES-L-MDQKS971", "Why do exponents subtract in a quotient?"),
    (4, "ARES-L-AD3Y18WF", "How many groups of factors does a power contain?"),
    (5, "ARES-L-JGPXZRBH", "What value keeps the zero-exponent pattern consistent?"),
    (6, "ARES-L-TW6GY9WB", "Which count model actually uses a power?"),
    (7, "ARES-L-CJ2G7T54", "Can we audit and source-check our four-law sheet?"),
    (8, "ARES-L-BR8W70X9", "Independent index-model audit"),
]
CODES = [
    ("M1", "Mixes up the base and the index: reads a power as base × index (4³ = 12, 5² = 10), or swaps the base and the index.", "Notation"),
    ("M2", "Ignores where the minus sign is: thinks −3⁴ = 81 (the minus is part of the base) or that squaring a negative number gives a negative answer.", "Notation"),
    ("M3", "Uses the wrong operation on the indices: multiplies them in a product (2³ × 2⁴ = 2¹²), or divides them (or adds them) in a quotient (6⁹ ÷ 6³ = 6³).", "Laws"),
    ("M4", "Works on the bases as well: multiplies, adds or divides the bases (7² × 7⁵ = 49⁷, 6⁹ ÷ 6³ = 1⁶), or uses a law when the bases are different (2³ × 3² = 6⁵).", "Laws"),
    ("M5", "Treats adding powers like multiplying them: 2³ + 2² = 2⁵, or 5³ + 5³ = 5⁶.", "Laws, applications"),
    ("M6", "Stops before every factor is prime: calls 8 × 25 or 10² × 2 the prime-factor form of 200.", "Notation"),
    ("M7", "Adds the indices in a power of a power: (5²)³ = 5⁵, because it looks like 5² × 5³.", "Laws"),
    ("M8", "Thinks a zero index gives 0 or leaves the base (4⁰ = 0 or 4⁰ = 4), or mixes up a zero index with a zero base (0⁴ = 1).", "Laws"),
    ("M9", "Uses the wrong operation for a counting situation: adds the group sizes instead of multiplying them, or adds an extra factor when a count is doubled (two equal stacks of 5³ = 5⁴).", "Applications"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: index notation (L1)
    mcq("N1", P, "What is the value of −3⁴?",
        [("81", "M2"), ("−12", "M1"), ("−81", None), ("−243", "calc")], "a) express numbers in index form", "L1"),
    mcq("N2", P, "Which of these shows 200 as a product of powers of prime numbers?",
        [("8 × 25", "M6"), ("10² × 2", "M6"), ("2² × 5³", "calc"), ("2³ × 5²", None)], "a) express numbers in index form (prime factors)", "L1"),
    # ---- Section 2: laws of indices (L2 to L5)
    mcq("P1", P, "Write 7² × 7⁵ as a single power.",
        [("7¹⁰", "M3"), ("7⁷", None), ("49⁷", "M4"), ("14⁷", "M4")], "b), c) product law", "L2"),
    mcq("P2", P, "Which working gives 6⁹ ÷ 6³ correctly?",
        [("Subtract the indices: 9 − 3 = 6, so 6⁶", None), ("Divide the indices: 9 ÷ 3 = 3, so 6³", "M3"),
         ("Divide the bases and subtract: 6 ÷ 6 = 1, so 1⁶", "M4"), ("Add the indices: 9 + 3 = 12, so 6¹²", "M3")], "b), c) quotient law", "L3"),
    mcq("P3", P, "Write (5²)³ as a single power.",
        [("5⁶", None), ("5⁵", "M7"), ("5⁸", "calc"), ("10⁶", "M4")], "b), c) power of a power", "L4"),
    mcq("P4", P, "What is the value of 4⁰ × 4²?",
        [("0", "M8"), ("64", "M8"), ("8", "M1"), ("16", None)], "b), c) zero index", "L2, L5"),
    mcq("P5", P, "What is the value of 2³ + 2²?",
        [("32", "M5"), ("12", None), ("64", "M3"), ("10", "M1")], "c) numerical computation (laws apply to products, not sums)", "L2"),
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("2³ × 3² = 6⁵", "F", "M4"), ("(2⁴)² = 2⁸", "T", "M7"), ("0⁴ = 0", "T", "M8"), ("4³ = 12", "F", "M1")],
         outcome="a), b), c) notation and laws", lessons="L1, L2, L4, L5"),
    # ---- Section 3: using indices (L6, L7)
    mcq("A1", P, "A shop in Kisumu packs 3² sweets in a packet and 3³ packets in a box. How many sweets are in one box?",
        [("243", None), ("36", "M9"), ("729", "M3"), ("54", "M1")], "c), d) use of indices in computations (real life)", "L6"),
    mcq("A2", P, "A store in Eldoret has a stack of maize bags 5 long, 5 wide and 5 high, so it holds 5³ bags. "
                 "An identical second stack is added. Which expression gives the total number of bags?",
        [("5⁴", "M9"), ("10³", "M4"), ("2 × 5³", None), ("5⁶", "M5")], "c), d) use of indices in computations (real life)", "L7"),
    mcq("A3", P, "A ward has 63 480 people. Rounded to the nearest thousand, which shows this number using a power of 10?",
        [("64 × 10³", "calc"), ("63 × 30", "M1"), ("63 × 10⁴", "calc"), ("63 × 10³", None)], "a), d) index form in different situations (nearest thousand)", "L6"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="When two powers are multiplied, you can add the indices.", ans="Sometimes", wrong="M4",
         outcome="Understanding check (b)", lessons="L2"),
    dict(code="S2", kind="asn", paper=P, stem="Squaring a negative number gives a negative answer.", ans="Never", wrong="M2",
         outcome="Understanding check (a)", lessons="L1"),
    dict(code="S3", kind="asn", paper=P, stem="A number other than 0, raised to the power 0, is equal to 1.", ans="Always", wrong="M8",
         outcome="Understanding check (b)", lessons="L5"),
    # ---- Section 5: who is right
    mcq("W1", P, "Who is right?",
        [("Wanjiru", "M7"), ("Otieno", None), ("Both of them", "M7"), ("Neither of them", "calc")], "b), c) power of a power", "L4"),
    dict(code="W2", kind="w2", paper=P, outcome="b), c) power of a power", lessons="L4"),
]
SECTIONS_ESS = [("Index Notation", ["N1", "N2"]), ("Laws of Indices", ["P1", "P2", "P3", "P4", "P5", "T1"]),
                ("Using Indices", ["A1", "A2", "A3"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"N1": [81, -12, -81, -243], "P4": [0, 64, 8, 16], "P5": [32, 12, 64, 10], "A1": [243, 36, 729, 54]}


def extra():
    errs = []
    chk = [
        (-(3 ** 4), -81), ((-3) ** 4, 81), (-(3 * 4), -12), (-(3 ** 5), -243),                   # N1
        (2 ** 3 * 5 ** 2, 200), (8 * 25, 200), (10 ** 2 * 2, 200), (2 ** 2 * 5 ** 3, 500),        # N2 (8, 25, 10 not prime)
        (7 ** 2 * 7 ** 5, 7 ** 7),                                                                # P1
        (6 ** 9 // 6 ** 3, 6 ** 6), (6 ** 9 % 6 ** 3, 0),                                         # P2
        ((5 ** 2) ** 3, 5 ** 6), (2 ** 3, 8),                                                     # P3 (5^8 uses 2^3)
        (4 ** 0 * 4 ** 2, 16), (0 * 16, 0), (4 * 16, 64), (8 * 1, 8),                             # P4
        (2 ** 3 + 2 ** 2, 12), (2 ** 5, 32), (2 ** 6, 64), (6 + 4, 10),                           # P5
        (3 ** 2 * 3 ** 3, 243), (9 + 27, 36), (3 ** 6, 729), (6 * 9, 54),                         # A1
        (5 ** 3 + 5 ** 3, 2 * 5 ** 3), (2 * 5 ** 3, 250), (5 ** 4, 625), (10 ** 3, 1000),        # A2
        (round(63480, -3), 63000), (63 * 10 ** 3, 63000),                                         # A3
        ((3 ** 4) ** 2, 3 ** 8), (3 ** 8, 81 * 81), (81 * 81, 6561), (3 ** 6, 729),               # W1, W2
    ]
    for got, want in chk:
        if got != want: errs.append(f"key check {got} != {want}")
    # T1: i F, ii T, iii T, iv F
    if not (2 ** 3 * 3 ** 2 != 6 ** 5 and (2 ** 4) ** 2 == 2 ** 8 and 0 ** 4 == 0 and 4 ** 3 != 12): errs.append("T1 keys")
    # S1 Sometimes: true for 2^3 x 2^4, false for 2^3 x 3^2; S2 Never; S3 Always (a != 0)
    if not (2 ** 3 * 2 ** 4 == 2 ** 7 and 2 ** 3 * 3 ** 2 != 6 ** 5 and 2 ** 3 * 3 ** 2 != 2 ** 5 and 2 ** 3 * 3 ** 2 != 3 ** 5): errs.append("S1")
    if any((-a) ** 2 <= 0 for a in range(1, 50)): errs.append("S2")
    if any(a ** 0 != 1 for a in list(range(-20, 0)) + list(range(1, 20))): errs.append("S3")
    # no prime check: 8, 25, 10 are not prime; 2 and 5 are
    if any(all(n % k for k in range(2, n)) for n in (8, 25, 10)) or not all(all(n % k for k in range(2, n)) for n in (2, 5)): errs.append("primes")
    return errs


spec = dict(
    MODULE="essmath_1_2", UNIT_ID="ARES-U-C1DF7840", TITLE_SUB="Indices", SS_NUM="1.2", SS_FOLDER="SS1.2_Indices",
    OUT_NAME="Essential_Mathematics_Indices_v3", PFX="Essential_Mathematics_Indices_",
    HEADER_TXT="Grade 10 Essential Mathematics · Indices · Pre/Post Assessment v3 (pilot draft) · Unit ARES-U-C1DF7840",
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="Two learners wrote (3⁴)² as a single power.", heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["(3⁴)² = 3⁴⁺²", "= 3⁶"], ["(3⁴)² means 3⁴ × 3⁴,", "that is 4 + 4 = 8 factors of 3,", "so (3⁴)² = 3⁸"])),
    NOT_TESTED=["Not tested on this paper: using digital or print resources to search for the laws (Lesson 7) and the group reference sheet. Check these during the lessons.",
                "The paper has no diagrams and needs no calculator: every number can be worked by hand."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 4³ read as 4 × 3, or indices multiplied when they should be added).",
                 "“Which working…?” (P2) shows whether a right answer came from the right law.",
                 "True / False (T1) checks four statements: different bases, a power of a power, a zero base and the meaning of a power.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions (A1 to A3) use sweets packed in a shop in Kisumu, maize bags in a store in Eldoret and a rounded population count."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 1.2 Indices (a to d), as printed in the unit data (UNIT.learningOutcomes). Lesson numbers are the lessons of the 8-lesson unit essmath_1_2. Lesson 8 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Index Notation", "Whether learners read a power correctly when a minus sign is in front, and can write a number as a product of powers of prime numbers.",
            "The minus sign taken inside the base (M2); a power read as base × index (M1); a factorisation that stops at 8 × 25 or 10² × 2 (M6).",
            "Lesson 1: write the factors out. −3⁴ = −(3 × 3 × 3 × 3); (−3)⁴ = (−3) × (−3) × (−3) × (−3). For prime factors, keep splitting until every factor is prime."),
           ("Section 2: Laws of Indices", "Whether learners use the product, quotient, power-of-a-power and zero-index laws for the same base, and know that the laws do not apply to sums.",
            "Indices multiplied in a product or divided in a quotient (M3); bases multiplied or divided too (M4); 2³ + 2² written as 2⁵ (M5); (5²)³ as 5⁵ (M7); 4⁰ as 0 or 4 (M8).",
            "Lessons 2 to 5: write the factors out in full and count them. Ask: “How many factors are there now?” and “Is this a product, a quotient or a power of a power?”"),
           ("Section 3: Using Indices", "Whether learners choose the right operation in a counting situation and write a rounded count with a power of 10.",
            "Group sizes added instead of multiplied, or an extra factor 5 when a stack is doubled (M9); 5³ + 5³ written as 5⁶ (M5); 10³ read as 10 × 3 (M1).",
            "Lessons 6 and 7: ask “What does each power count?” and check with ordinary numbers (two stacks of 125 bags make 250 bags, not 625)."),
           ("Always / Sometimes / Never", "Understanding behind the laws. S1 is “Sometimes”, S2 is “Never” and S3 is “Always”.",
            "S1: learners who say “Always” add the indices even when the bases differ (M4). S2: learners who say “Always” or “Sometimes” lose the bracket (M2). S3: learners who say “Never” or “Sometimes” think a zero index gives 0 (M8).",
            "Ask: “Can you find a case that breaks the rule?” (2³ × 3² for S1; (−3)² = 9 for S2; 5² ÷ 5² for S3)."),
           ("Who Is Right?", "Whether learners can spot the power-of-a-power error and check it by writing out the factors.",
            "Learners who choose Wanjiru or “Both” add the indices in a power of a power (M7).",
            "Lesson 4: (3⁴)² is two groups of four 3s, eight 3s in all, so 3⁸.")],
    LEVEL_TEXT="Give each learner a level for Section 2 (Laws of Indices) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Section 2 Laws of Indices (9 lines)", 9)],
    W2_RUBRIC=["1 point: says Wanjiru added the indices (4 + 2 = 6), as if (3⁴)² were 3⁴ × 3².",
               "1 point: gives the reason: (3⁴)² means two groups of 3⁴, which is 4 + 4 = 8 factors of 3, so the indices are multiplied: 4 × 2 = 8.",
               "1 point: shows a check, e.g. writes out 3⁴ × 3⁴ and counts eight 3s, or works out 81 × 81 = 6 561 = 3⁸, while 3⁶ = 729."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "Two sources. (1) The KICD wording copied into the unit data: UNIT.content (indices, powers and bases; the four laws with m and n whole numbers; applications) and UNIT.learningOutcomes a) to d). "
                     "(2) The Essential Mathematics design itself IS in the repository: CBE_Curriculums/Grade 10/STEM/Essential Mathematics Grade 10 - July 2025.pdf (a one-page screenshot PDF with a DRAFT watermark and no text layer; read by rendering pages 3 and 4). It matches the unit data word for word for Sub-Strand 1.2: outcomes a) to d), the four laws “where m and n are whole numbers”, and the suggested experiences (prime factors, a population written to the nearest thousand in index form, expanded form, same base, digital or print resources). "
                     "The P0 brief said no KICD Essential PDF was in the repository; that is not so, and this note records it."]],
    BL_COVER_INTRO="The KICD Essential design for 1.2 lists indices (powers and bases), the four laws of indices with m and n whole numbers, and applications. No negative or fractional indices: the lessons teach none (Lesson 3 mentions a 1/8 case only as an optional extension, not a required rule) and none is tested. Coverage below.",
    BL_COVER_ROWS=[
        ["a) express numbers in index form in different situations", "L1, L6", "Yes", "N1, N2, A3, T1 iv, S2"],
        ["b) deduce the four laws of indices from powers and bases", "L2 to L5", "Yes: the laws as results (P1 to P4) and the reason behind them (P2 working, W1, W2, S1, S3). Deriving a law in writing is checked only through W2.", "P1, P2, P3, P4, T1, S1, S3, W1, W2"],
        ["c) apply the laws of indices in numerical computations", "L2 to L7", "Yes", "P1 to P5, A1, A2"],
        ["d) recognise the use of indices in computations", "L6, L7", "Yes (counting models and a rounded count)", "A1, A2, A3"],
        ["Digital literacy (core competence: digital resources to search for the laws)", "L7", "Not tested on paper", "—"]],
    BL_SECTIONS="Index Notation, Laws of Indices (including “Which working…?” P2 and the True/False set T1), Using Indices (three real-life items), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_CODES_NOTE="All nine come from the unit’s teacher moves and formative checks: M1 (Lesson 1 exit: 4 × 4 × 4 is 4³, not 4 × 3), M2 (Lesson 1: (−2)⁴ against −2⁴), M6 (Lesson 1: 72 = 2³ × 3² needs two prime factors), M3, M4 and M5 (Lesson 2: 2⁷ or 2¹², the matching-base condition, and the exit 2³ + 2⁴ is not 2⁷; Lesson 3: no cancellation through addition), M7 (Lesson 4 exit: (4²)³ is not 4⁵), M8 (Lesson 5: do not equate the exponent 0 with a factor 0; 0³ = 0), M9 (Lessons 6 and 7: what each power counts, and doubling a count against adding a fourth factor).",
    BL_REAL_LIFE="Real-life items: A1 (sweets in packets and boxes, Kisumu), A2 (two identical stacks of maize bags, Eldoret), A3 (a ward’s population rounded to the nearest thousand, invented). The other items are clean worked problems.",
    BL_PROBLEMS=[
        "1. Calculator wording. Every lesson’s safety note says “Use printed tasks and calculators”, and Lesson 8 says calculators may check completed work. The P0 decision for this test is no calculator; the test needs none. Not a conflict for the test, but the lessons and the test differ.",
        "2. Lesson 3 Explain mentions “label 1/8 extension as a consequence, not a required fifth rule” (a quotient with the larger index below). KICD says m and n are whole numbers and lists four laws only, so the test has no negative index or 1/8 case.",
        "3. Lesson 5 says “this unit assigns no value to 0⁰”. The test avoids 0⁰; S3 says “a number other than 0”. T1 iii uses 0⁴ = 0, which Lesson 5 teaches (0³ = 0).",
        "4. Lesson 1 and the Final Explanation use a leading minus (−2⁴, −3²); KICD does not mention negative bases. N1 and S2 rely on what Lesson 1 teaches.",
        "5. Lesson 7 says “Check that the official page’s extra properties are not silently made required”; the official page is not named in the unit. Not tested.",
        "6. Lesson text has many missing spaces after commas and semicolons (e.g. “expansion,4 prime-factor form”). Cosmetic; not changed.",
        "7. The unit is an evaluation copy of the lesson materials (subtitleDoc) and its outputs carry a Codex_ prefix; the lesson materials IX1 to IX8 are referred to but are not in generators/data, so item numbers were not checked against them."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): only what the lessons teach AND KICD asks: whole-number indices, the four laws for one base, prime factors, a minus sign in front of a power, a zero base to a positive power (Lesson 5), counting models (Lessons 6 and 7) and a count rounded to the nearest thousand written with 10³ (Lesson 6, KICD suggested experience). No negative index, fractional index, standard form or logarithm.",
        "ASSUMPTION: the laws are expected to be recalled, not printed. KICD outcome b asks learners to deduce the laws, and Lessons 2 to 5 build a four-law reference sheet; the sheet is removed before the independent task (Lesson 7), so the test does the same.",
        "ASSUMPTION: A3 uses “nearest thousand” and 63 × 10³ (the unit’s form 72 × 10³ in Lesson 6), not standard form 6.3 × 10⁴, which the Final Explanation says is not required.",
        "ASSUMPTION: N1 (−3⁴) and S2 (squaring a negative number) test the bracket idea of Lesson 1; KICD does not name negative bases. These are the items most likely to be dropped if the leads want KICD wording only."],
    BL_INVENTED=[
        ["N1", "−3⁴", "−(3 × 3 × 3 × 3) = −81. 81 = (−3)⁴ (M2); −12 = −(3 × 4) (M1); −243 = −3⁵ (slip)."],
        ["N2", "200", "200 = 8 × 25 = 2³ × 5². 8 × 25 and 10² × 2 equal 200 but 8, 25 and 10 are not prime (M6); 2² × 5³ = 500 (indices swapped, slip)."],
        ["P1", "7² × 7⁵", "Two 7s and five 7s make seven 7s: 7⁷. 7¹⁰ (M3); 49⁷ and 14⁷ (M4)."],
        ["P2", "6⁹ ÷ 6³", "Nine 6s over three 6s: three cancel, six 6s are left: 6⁶. Divide the indices 6³ (M3); 1⁶ (M4); add the indices 6¹² (M3)."],
        ["P3", "(5²)³", "Three groups of two 5s: 5⁶. 5⁵ (M7); 5⁸ uses 2³ = 8 (slip); 10⁶ changes the base 5 to 5 × 2 = 10 (M4)."],
        ["P4", "4⁰ × 4²", "1 × 16 = 16 (also 4⁰⁺² = 4²). 0 (M8: 4⁰ = 0); 64 (M8: 4⁰ = 4); 8 (M1: 4² = 8)."],
        ["P5", "2³ + 2²", "8 + 4 = 12. 32 = 2⁵ (M5); 64 = 2⁶ (M3); 10 = 6 + 4 (M1)."],
        ["T1", "four statements", "i 2³ × 3² = 72, 6⁵ = 7 776: F (M4). ii (2⁴)² = 2⁸: T (M7). iii 0⁴ = 0: T (M8). iv 4³ = 64: F (M1). Keys F T T F."],
        ["A1", "3² sweets per packet, 3³ packets per box", "3⁵ = 243. 9 + 27 = 36 (M9); 3⁶ = 729 (M3); 6 × 9 = 54 (M1). Invented shop."],
        ["A2", "two stacks of 5³ bags", "5³ + 5³ = 2 × 5³ = 250. 5⁴ = 625 (M9: an extra factor 5); 10³ = 1 000 (M4: doubles the base); 5⁶ (M5). Invented store."],
        ["A3", "63 480 people", "Nearest thousand: 63 000 = 63 × 10³. 64 × 10³ (rounds up wrongly) and 63 × 10⁴ (one zero too many) are slips; 63 × 30 reads 10³ as 10 × 3 (M1). Invented count."],
        ["S1 to S3", "same base; negative squared; zero index", "S1: 2³ × 2⁴ = 2⁷ but 2³ × 3² = 72 cannot be written by adding indices: Sometimes. S2: (−a)² = a² > 0: Never. S3: a² ÷ a² = 1 = a⁰ for a ≠ 0: Always."],
        ["W1, W2", "(3⁴)²", "Otieno is right: 3⁴ × 3⁴ = 3⁸ = 81 × 81 = 6 561. Wanjiru’s 3⁶ = 729 adds the indices (M7)."]],
    BL_JUDGE=[
        "Scope: is the leading-minus idea (N1, S2) right for Essential learners? Lesson 1 teaches it, KICD does not name it.",
        "A3: is “nearest thousand” with 63 × 10³ the form the Essential leads want (KICD suggested experience), or should it be another form?",
        "N2: is 200 = 2³ × 5² at the right level, and are the distractors 8 × 25 and 10² × 2 fair (they equal 200 but are not prime powers)?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check by writing out or by 81 × 81) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached: Lesson 8 (the independent index-model audit, the unit’s own summative task). Lesson 7 is reached by A2 only (doubling a stack); its digital source check is not tested.",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper and no Paper column.",
        "2. The guide does not say what to do with a lesson idea KICD does not name (here the leading minus sign of Lesson 1); this set tests it and flags it (Section 5)."],
)

if __name__ == "__main__":
    S1.run_single(spec)
