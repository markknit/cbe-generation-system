#!/usr/bin/env python3
"""Build Mathematics_Probability_I_v3 (module math_3_2, unit ARES-U-A9KYGQBQ) in the Maths format of guide v0.4 (Core about 35 min, Essential 30 min).
Shared engine: prepost_v3_maths_lib.py (copy of the structure of prepost_v3_math_1_2.py, which is not modified).
Run: venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_3_2.py   (from repo root)"""
T_NOTE = "Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test if most learners cannot finish."   # teacher reply r3 #1
import sys
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_maths_lib as lib
from prepost_v3_maths_lib import mcq

LESSONS = [
    (1, "ARES-L-MRC7EQ1G", "Anchoring the Phenomenon: Why Can't Kamau Predict His Full Bus?"),
    (2, "ARES-L-8E045KXB", "Experimental Probability: Tossing a 10-Shilling Coin and Pooling the Class Data"),
    (3, "ARES-L-RYFB8JQD", "The Probability Scale — Placing Kamau's World on a Number Line from 0 to 1"),
    (4, "ARES-L-8WX8EZ65", "Probability Space (Sample Space): Listing Every Possibility for Kamau's Route"),
    (5, "ARES-L-5WNN07P3", "Theoretical Probability and Single Events: What Should Kamau Expect?"),
    (6, "ARES-L-7WWXG56G", "Mutually Exclusive Events and the Addition Law"),
    (7, "ARES-L-6MEE899K", "Independent Events: Does the First Toss Change the Second?"),
    (8, "ARES-L-X40J63KV", "The Multiplication Law: Can Kamau Count on Both Trips?"),
    (9, "ARES-L-9CWABZ5B", "Probability Tree Diagrams (1): Building Kamau's Two-Stop Tree"),
    (10, "ARES-L-ETQ46SV1", "Probability Tree Diagrams (2): Adding Across Branches and the Road-Safety Tree"),
    (11, "ARES-L-WNJ6D75X", "Application: Kamau's Probability Report, When the Data and the Model Disagree"),
    (12, "ARES-L-T96KHMM5", "Games and Unit Synthesis: Design, Exchange, Play, and Advise Kamau"),
]

CODES = [
    ("M1", "Gives a count or the odds instead of a fraction of all the outcomes: 8 full trips out of 20 is “8”, or 8 to 12 (2/3); 2 favourable outcomes out of 6 is “2” or 2 to 4 (1/2).", "Probability as a fraction"),
    ("M2", "Thinks a probability can be bigger than 1 or negative, or that the scale runs the wrong way (an impossible event is 1, a probability of 50 or 1.5).", "Range of probability"),
    ("M3", "Counts the outcomes of two or three stages wrongly: adds instead of multiplying (2 + 2 + 2 = 6), counts HT and TH as one outcome (3 outcomes for two coins), or counts the wrong things.", "Sample space"),
    ("M4", "Adds the probabilities of independent events for “and” (the chance of both is 2/5 + 2/5).", "Multiplication law"),
    ("M5", "Multiplies the probabilities of mutually exclusive events for “or” (the chance of red or blue is 4/10 × 3/10).", "Addition law"),
    ("M6", "Thinks a past result changes the next one (a coin that has landed heads is “due” to land tails).", "Independence"),
    ("M7", "Believes experimental probability must equal theoretical probability (10 tosses must give exactly 5 heads, or 7 heads means the coin is not fair).", "Experimental probability"),
    ("M8", "Tree diagrams: adds along a path, uses only one end branch, or multiplies across end branches (Core).", "Tree diagrams (Core)"),
    ("M9", "Mixes up mutually exclusive and independent events: treats events that can happen together as exclusive, or thinks mutually exclusive events are independent.", "Exclusive and independent"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    # ---- Section 1: Experiments and the scale
    mcq("P1", "both", "Kamau recorded 20 trips. His matatu was full on 8 of them. What is the experimental probability that a trip is full?",
        [("8", "M1"), ("2/5", None), ("1/5", "calc"), ("2/3", "M1")], "3.2 a", "L1–L2"),
    mcq("P2", "both", "Which of these numbers can be the probability of an event?",
        [("3/4", None), ("1.5", "M2"), ("−0.2", "M2"), ("50", "M2")], "3.2 b", "L3"),
    mcq("P5", "both", "A fair coin is tossed 10 times and lands heads 7 times. Which statement is correct?",
        [("The coin is not fair, because a fair coin gives exactly 5 heads in 10 tosses.", "M7"),
         ("7 heads is possible; more tosses usually give a share nearer to half.", None),
         ("The next toss must be tails to balance the heads.", "M6"), ("From now on the probability of heads is 7/10.", "M7")], "3.2 a", "L2"),
    mcq("P10", "both", "The probability that it rains tomorrow is 0.3. What is the probability that it does not rain?",
        [("−0.3", "M2"), ("1.3", "M2"), ("0.7", None), ("0.3", "calc")], "3.2 b", "L3"),
    # ---- Section 2: Outcomes and single events
    mcq("P3", "both", "A 10-shilling coin is tossed twice and the two results are recorded in order. How many different outcomes are there?",
        [("2", "M3"), ("3", "M3"), ("4", None), ("8", "calc")], "3.2 c", "L4"),
    mcq("T3", "core", "Kamau’s matatu stops at three towns. At each stop a seat is either taken or empty. How many different outcomes are there for the three stops?",
        [("6", "M3"), ("8", None), ("9", "M3"), ("4", "calc")], "3.2 c", "L4"),
    mcq("P4", "both", "A fair die is thrown once. What is the probability of getting a number greater than 4?",
        [("2", "M1"), ("1/2", "M1"), ("1/6", "calc"), ("1/3", None)], "3.2 c", "L5"),
    # ---- Section 3: The laws of probability
    mcq("P6", "both", "A bag holds 10 cards: 4 red, 3 blue and 3 green. One card is drawn. What is the probability that it is red or blue?",
        [("7/10", None), ("3/25", "M5"), ("1/10", "calc"), ("7", "M1")], "3.2 d, e", "L6"),
    mcq("P7", "both", "Which working gives the correct answer to P6?",
        [("4/10 × 3/10 = 12/100", "M5"), ("4 + 3 = 7 cards, so the probability is 7", "M1"), ("4/10 + 3/10 = 7/10", None), ("4/10 − 3/10 = 1/10", "calc")], "3.2 e", "L6"),
    mcq("E1", "ess", "A fair die is thrown once. Which two events cannot happen together?",
        [("Getting an even number and getting a 6", "M9"), ("Getting a prime number and getting an odd number", "M9"),
         ("Getting a number below 4 and getting a 2", "M9"), ("Getting a 1 and getting a 6", None)], "3.2 d", "L6"),
    mcq("P8", "both", "A fair die is thrown and a fair coin is tossed. The two results are independent. What is the probability of a six and a head?",
        [("2/3", "M4"), ("1/8", "M3"), ("1/24", "calc"), ("1/12", None)], "3.2 d, e", "L7–L8"),
    mcq("P9", "both", "The chance that a matatu is full is 2/5 in the morning and 2/5 in the afternoon, and the two trips are independent. What is the probability that it is full on both trips?",
        [("4/5", "M4"), ("4/25", None), ("2/5", "calc"), ("2/25", "calc")], "3.2 d, e", "L8"),
    mcq("E2", "ess", "A fair coin is tossed twice. What is the probability of exactly one head?",
        [("1/4", "M3"), ("1/3", "M3"), ("1/2", None), ("1", "M4")], "3.2 d, e", "L7, L10"),
    # ---- Section 4: Tree diagrams (Core only)
    mcq("T1", "core", "On a tree diagram, the chance of rain is 3/5 on each of two days, and the days are independent. What is the probability of rain on exactly one of the two days?",
        [("6/25", "M8"), ("9/25", "M8"), ("1", "M8"), ("12/25", None)], "3.2 f", "L9–L10"),
    mcq("T2", "core", "Rain has probability 3/5 on each of two independent days. Which working gives the probability of rain on at least one of the two days?",
        [("9/25 + 6/25 + 6/25", None), ("(9/25) × (6/25) × (6/25)", "M8"), ("3/5 + 3/5", "M4"), ("3/5 × 3/5", "M8")], "3.2 f", "L10"),
    # ---- Always / Sometimes / Never
    dict(code="S1", kind="asn", paper="both", stem="Two mutually exclusive events, each with a probability greater than 0, are independent.", ans="Never", wrong="M9",
         outcome="Understanding check (3.2 d)", lessons="L6–L7"),
    dict(code="S2", kind="asn", paper="both", stem="After four heads in a row, a fair coin is more likely to land tails on the next toss.", ans="Never", wrong="M6",
         outcome="Understanding check (3.2 d)", lessons="L7"),
    dict(code="S3", kind="asn", paper="both", stem="The probability of an event is a number from 0 to 1.", ans="Always", wrong="M2",
         outcome="Understanding check (3.2 b)", lessons="L3"),
    dict(code="S4", kind="asn", paper="both", stem="When a fair coin is tossed 10 times, it lands heads exactly 5 times.", ans="Sometimes", wrong="M7",
         outcome="Understanding check (3.2 a)", lessons="L2, L5"),
    # ---- Who is right
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", None), ("Otieno", "M4"), ("Both of them", "M4"), ("Neither of them", "calc")], "3.2 d, e", "L8"),
    dict(code="W2", kind="w2", paper="both", outcome="3.2 d", lessons="L8"),
]

SECTIONS_CORE = [("Experiments and the Probability Scale", ["P1", "P5", "P2", "P10"]),
                 ("Outcomes and Single Events", ["P3", "T3", "P4"]),
                 ("The Laws of Probability", ["P6", "P7", "P8", "P9"]),
                 ("Tree Diagrams", ["T1", "T2"]),
                 ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                 ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Experiments and the Probability Scale", ["P1", "P5", "P2", "P10"]),
                ("Outcomes and Single Events", ["P3", "P4"]),
                ("The Laws of Probability", ["P6", "P7", "E1", "P8", "P9", "E2"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                ("Who Is Right?", ["W1", "W2"])]


def CHECKS():
    assert F(8, 20) == F(2, 5) and F(8, 12) == F(2, 3) and F(4, 20) == F(1, 5)                       # P1
    assert F(2, 6) == F(1, 3) and F(2, 4) == F(1, 2) and 2 * 2 == 4 and 2 * 2 * 2 == 8 and 2 + 2 + 2 == 6   # P3, P4, T3
    assert F(4, 10) + F(3, 10) == F(7, 10) and F(4, 10) * F(3, 10) == F(3, 25) and F(4, 10) - F(3, 10) == F(1, 10)  # P6, P7
    assert F(1, 6) * F(1, 2) == F(1, 12) and F(1, 6) + F(1, 2) == F(2, 3) and F(1, 6) * F(1, 4) == F(1, 24) and 1 / (6 + 2) == 1 / 8   # P8
    assert F(2, 5) * F(2, 5) == F(4, 25) and F(2, 5) + F(2, 5) == F(4, 5) and F(2, 5) * F(2, 5) != F(2, 25)  # P9
    assert 1 - F(3, 10) == F(7, 10)                                                                   # P10
    # E1: pairs of events on a die; the key pair {1} and {6} is disjoint, the others share an outcome
    ev = lambda f: {n for n in range(1, 7) if f(n)}
    even, six, prime, odd, lt4, two = ev(lambda n: n % 2 == 0), ev(lambda n: n == 6), ev(lambda n: n in (2, 3, 5)), ev(lambda n: n % 2 == 1), ev(lambda n: n < 4), ev(lambda n: n == 2)
    assert even & six and prime & odd and lt4 & two and not (ev(lambda n: n == 1) & six)
    # E2: exactly one head in two tosses
    outcomes = [a + b for a in "HT" for b in "HT"]; assert F(sum(1 for o in outcomes if o.count("H") == 1), len(outcomes)) == F(1, 2)
    # T1, T2: rain 3/5 on each of two independent days
    r, n = F(3, 5), F(2, 5)
    assert 2 * r * n == F(12, 25) and r * r == F(9, 25) and r * n == F(6, 25) and r + n == 1                     # T1 (one path 6/25, both 9/25, adding along = 1)
    assert r * r + r * n + n * r == F(21, 25) and 1 - n * n == F(21, 25) and F(9, 25) + F(6, 25) + F(6, 25) == F(21, 25)   # T2
    # W1: P(maths) 3/4, P(English) 2/3, independent
    assert F(3, 4) * F(2, 3) == F(1, 2) and F(3, 4) + F(2, 3) == F(17, 12) and F(17, 12) > 1
    # S1: exclusive events with positive probability are not independent (P(A and B) = 0 but P(A)P(B) > 0)
    assert 0 != F(1, 6) * F(1, 6)
    # S4 Sometimes: exactly 5 heads in 10 tosses has probability 252/1024
    from math import comb; assert comb(10, 5) == 252 and F(comb(10, 5), 2 ** 10) < 1 and comb(10, 5) > 0


NUM = {"P1": [8, F(2, 5), F(1, 5), F(2, 3)], "P2": [F(3, 4), 1.5, -0.2, 50], "P4": [2, F(1, 2), F(1, 6), F(1, 3)],
       "P6": [F(7, 10), F(3, 25), F(1, 10), 7], "P8": [F(2, 3), F(1, 8), F(1, 24), F(1, 12)], "P9": [F(4, 5), F(4, 25), F(2, 5), F(2, 25)],
       "P10": [-0.3, 1.3, 0.7, 0.3], "P3": [2, 3, 4, 8], "T3": [6, 8, 9, 4], "T1": [F(6, 25), F(9, 25), 1, F(12, 25)],
       "E2": [F(1, 4), F(1, 3), F(1, 2), 1]}

CFG = dict(
    ITEMS=ITEMS, CODES=CODES, LESSONS=LESSONS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, CHECKS=CHECKS,
    TITLE_SUB="Probability I", UNIT_ID="ARES-U-A9KYGQBQ", MODULE="math_3_2", PFX="Mathematics_Probability_I_", OUTDIR="Mathematics_Probability_I_v3",
    KICD_NO="3.2", LAST_OUTCOME="g",
    BOOKLET_NOTES=["Write probabilities as fractions or decimals. All coins and dice are fair."],
    W1=dict(intro="Two learners worked out the probability that a student passes both Mathematics and English. The probability of passing Mathematics is 3/4, the probability of passing English is 2/3, and the two results are independent.",
            left_h="Wanjiru’s working", left="P(both) = 3/4 × 2/3\n= 6/12\n= 1/2",
            right_h="Otieno’s working", right="P(both) = 3/4 + 2/3\n= 9/12 + 8/12\n= 17/12"),
    ESS_NOTE="The Essential paper has no tree-diagram questions and no three-stage sample space (Core only).",
    NOT_TESTED=["Not tested on paper: running experiments and pooling class data (Lessons 1, 2 and 7 are hands-on), drawing a tree diagram or a two-way table (T1 and T2 print a part-filled tree; the learner does not draw), Lesson 11 (the report) and Lesson 12 (designing and playing a game). Check these during the lessons."],
    HOW=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
         "“Which working…?” (P7 and, on Core, T2) shows whether a right answer came from the right method.",
         "Always / Sometimes / Never (S1 to S4) tests understanding, not procedure.",
         "Who is right? (W1, W2) is the only written answer.",
         "The real-life questions are P1 (Kamau’s notebook), P6 (a bag of cards), P9 (a matatu), P10 (rain) and T1, T2 (rain on two days).",
         "There is no True/False set in this test (it is not needed to reach the line count)."],
    MAP_NOTE="Lessons 11 and 12 (application and games) have no question of their own (see the Build Log).",
    NOTES=[
        ("Experiments and the Probability Scale", "Whether learners write an experimental probability as a fraction, know that probabilities lie between 0 and 1, and do not expect a few tosses to match theory exactly.",
         "A count or odds instead of a fraction (M1); a value above 1 or below 0 (M2); 7 heads in 10 means the coin is unfair, or tails is due (M6, M7).",
         "Lessons 1 to 3. Toss a coin 10 times, record, and compare with 5 heads; pool the class results."),
        ("Outcomes and Single Events", "Whether learners list the outcomes of two or three stages and give a theoretical probability.",
         "Counting two coins as 3 outcomes, or adding the stages instead of multiplying (M3); a count or odds as the probability (M1).",
         "Lessons 4 and 5. Draw the two-way table or list HH, HT, TH, TT."),
        ("The Laws of Probability", "Whether learners add for “or” (mutually exclusive) and multiply for “and” (independent).",
         "Multiplying for “or” (M5); adding for “and” (M4); treating compatible events as exclusive (M9, Essential E1).",
         "Lessons 6 to 8. Use a bag of counters and ask: “Can both happen at once?”"),
        ("Tree Diagrams (Core only)", "Whether learners multiply along a path and add the end branches that fit the question.",
         "Adding along a path, using one path only, or multiplying across end branches (M8).",
         "Lessons 9 and 10. Draw the tree and write the four end-branch probabilities, adding to 1."),
        ("Always / Sometimes / Never", "Understanding behind the procedures. S1 and S2 are “Never”, S3 is “Always”, S4 is “Sometimes”.",
         "S1: exclusive events with positive chance are not independent (M9). S2: the coin has no memory (M6). S4: 5 heads in 10 tosses can happen but is not certain (M7).",
         "Ask: “Toss 10 times, three times. Did you always get exactly 5 heads?”"),
        ("Who Is Right?", "Whether learners multiply for independent “and” events and check that a probability cannot be above 1.",
         "Learners who choose Otieno or “Both” add the probabilities (M4).",
         "Lesson 8: 17/12 is bigger than 1, so it cannot be a probability.")],
    LEVEL_INTRO="Give each learner a level for the whole paper (all lines plus W2). Do this on both tests to show growth. The sections have only a few lines, so they count in the whole-paper level only.",
    LEVEL_SECS=[("The Laws of Probability, Core (4 lines)", 4), ("The Laws of Probability, Essential (6 lines)", 6)],
    W2_RUBRIC=["1 point: says Otieno added the probabilities instead of multiplying them.",
               "1 point: gives the reason: for two independent events both happening, you multiply (P(A and B) = P(A) × P(B)).",
               "1 point: shows a check: 17/12 is greater than 1, so it cannot be a probability; or 1/2 is smaller than both 3/4 and 2/3, as it should be."],
    FILES_EXTRA=[["Essential scope", "generators/data/essmath_3_2_data.js (Essential Mathematics, 'Probability I', 10 lessons): equally likely outcomes, range of probability, mutually exclusive events, independent events (maximum of two experiments and two outcomes). Read only. See Section 5."]],
    COVERAGE_INTRO="The KICD design for 3.2 has seven outcomes (a to g). This test forbids calculators and tables (decision by Mark, 7 December 2026); all probabilities are simple fractions that work by hand.",
    COVERAGE=[
        ["a) perform experiments involving probabilities", "L1, L2", "Partly: the meaning of experimental probability and the effect of a few trials; running the experiment is hands-on", "P1, P5, S4"],
        ["b) identify the range of probability", "L3", "Yes", "P2, P10, S3"],
        ["c) generate the probability space of different events", "L4, L5", "Yes (counting the outcomes; Core adds three stops)", "P3, T3, P4"],
        ["d) determine the probability of mutually exclusive and independent events", "L6–L8", "Yes", "P6–P9, E1, E2, S1, S2, W1, W2"],
        ["e) apply the laws of probability", "L6–L10", "Yes", "P6–P9, E2, W1"],
        ["f) determine the probability of independent events using tree diagrams", "L8–L10", "Yes (Core), a part-filled tree is printed", "T1, T2"],
        ["g) appreciate the application of probability in real life", "L1–L12", "Not scored (an attitude)", "—"]],
    SECTION_SUMMARY="Experiments and the Probability Scale, Outcomes and Single Events, The Laws of Probability (diagnostic multiple choice plus “Which working…?” P7), Tree Diagrams (Core only), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    CODE_SOURCES="M1, M2 and M7 come from Lessons 1 to 3; M3 from Lesson 4; M4 and M5 from Lessons 6 and 8; M6 from Lesson 7; M8 from Lessons 9 and 10; M9 is the standard confusion of exclusive and independent events (Lessons 6 and 7).",
    TYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (P7, T2), Always / Sometimes / Never (key set has Sometimes AND Always or Never on both papers), Who Is Right? (W1 and W2). There is no True/False set.",
    REALLIFE="Real-life items: P1 (Kamau’s tally), P6 (bag of cards), P9 (matatu), P10 and T1, T2 (rain), W1 (examination results). The others are clean worked problems with coins and dice.",
    DIAGRAMS="One small black-and-white sketch, used by T1 and T2 (teacher reply r3 #8, Priority 2 #8; Mark 2026-12-14): the two-day rain tree with the Rain branches marked 3/5; the No rain branches and the outcome probabilities are left blank. Stems, options and keys are unchanged. Black and white only.",
    PROBLEMS=[
        "1. Dependent events. Lesson 8 says dependent events arise without replacement, and Lesson 11 questions the independence of seats. The test uses only independent and mutually exclusive events (the KICD outcomes d and f).",
        "2. Tree diagram and addition. Lesson 10 adds end branches (“at least one”, “exactly one”). The Essential plan does not teach tree diagrams, so T1 and T2 are Core only.",
        "3. Data. Lessons 1 and 5 use the figure 222 of 280 seats (about 0.79); Lesson 9 turns this into 4/5. The test uses its own numbers (2/5, 3/5) and does not use the notebook data.",
        "4. Spelling. The unit uses a mix of British and American spellings; the test uses British spelling."],
    ASSUMPTIONS=[
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: the Essential scope is taken from generators/data/essmath_3_2_data.js (equally likely outcomes, range of probability, mutually exclusive events, independent events with at most two experiments and two outcomes; no tree diagrams). So the Essential paper has no tree-diagram or three-stage item (T1, T2, T3 are Core only), but it keeps P3 (two coins), P8 (a die and a coin: two events with two outcomes each: a six or not, a head or not) and P9. Essential-only items: E1 (exclusive events on a die) and E2 (exactly one head in two tosses). The leads must confirm that Essential learners meet P4 (a die has six outcomes) and E2 (the sum of two joint outcomes).",
        "ASSUMPTION: all coins and dice are fair. The booklet says so at the top.",
        "Formulas GIVEN: none. NOT given: P(E) = favourable ÷ total, the addition law for exclusive events and the multiplication law for independent events, because KICD outcomes d and e are about applying them."],
    INVENTED=[
        ["P1", "8 full trips out of 20", "8/20 = 2/5. 8 (count, M1), 1/5 (slip), 2/3 (odds 8 to 12, M1). Invented; not Kamau’s notebook figure."],
        ["P2", "3/4, 1.5, −0.2, 50", "Only 3/4 is between 0 and 1."],
        ["P3", "two coin tosses", "HH, HT, TH, TT = 4. 2 and 3 (M3), 8 (slip)."],
        ["T3", "three stops, taken or empty", "2 × 2 × 2 = 8. 6 = 2 + 2 + 2 (M3), 9 = 3 × 3 (M3), 4 (slip)."],
        ["P4", "die, greater than 4", "{5, 6}: 2/6 = 1/3. 2 (count, M1), 1/2 (odds 2 to 4, M1), 1/6 (slip)."],
        ["P5", "7 heads in 10 tosses", "A few tosses can differ from 5 heads. The wrong options: exactly 5 (M7), tails is due (M6), probability now 7/10 (M7)."],
        ["P6", "bag: 4 red, 3 blue, 3 green", "4/10 + 3/10 = 7/10. 3/25 = 4/10 × 3/10 (M5), 1/10 (slip), 7 (count, M1)."],
        ["P7", "same bag", "Add for “or” is right; multiply (M5), count (M1), subtract (slip)."],
        ["P8", "die and coin", "1/6 × 1/2 = 1/12. 2/3 = 1/6 + 1/2 (M4), 1/8 = 1 ÷ (6 + 2) (M3), 1/24 (slip)."],
        ["P9", "2/5 and 2/5, independent", "2/5 × 2/5 = 4/25. 4/5 = 2/5 + 2/5 (M4), 2/5 and 2/25 (slips). Invented chances."],
        ["P10", "rain 0.3", "1 − 0.3 = 0.7. −0.3 and 1.3 (M2), 0.3 (slip)."],
        ["E1", "pairs of events on a die", "{1} and {6} share no outcome. The other three pairs share the outcome 6, 3 and 2 (M9)."],
        ["E2", "two coins, exactly one head", "HT and TH: 2/4 = 1/2. 1/4 (one order, M3), 1/3 (three outcomes, M3), 1 (1/2 + 1/2, M4)."],
        ["T1", "rain 3/5 each day, two days", "2 × (3/5 × 2/5) = 12/25. 6/25 (one path, M8), 9/25 (both days, M8), 1 (3/5 + 2/5 along a path, M8). Invented chances."],
        ["T2", "same days, at least one", "9/25 + 6/25 + 6/25 = 21/25. The others multiply the end branches (M8), add the day chances (M4), or give both days only (M8)."],
        ["S1 to S4", "exclusive events; four heads; the range; 10 tosses", "S1: P(A and B) = 0 but P(A) × P(B) > 0. S2: the coin has no memory. S3: 0 to 1. S4: exactly 5 heads has probability 252/1024, so it happens only sometimes."],
        ["W1, W2", "3/4 and 2/3, independent", "3/4 × 2/3 = 1/2 is right. Otieno’s 3/4 + 2/3 = 17/12 is wrong (more than 1). Invented results."]],
    JUDGE=[
        "Essential scope (Section 5): do Essential learners meet P4 (a die with six outcomes) and E2 (exactly one head in two tosses)? Are P8 and P9 inside “two experiments, two outcomes”?",
        "T1 and T2 now print a part-filled tree (teacher reply r3 #8). Is it clear?",
        "S4 (exactly 5 heads in 10 tosses, “Sometimes”) and S1 (exclusive events are independent, “Never”) are hard understanding items. Keep or replace?",
        "Lessons 11 and 12 are not tested. Is that acceptable?"],
    LESSON_MAP="Lessons-covered map. Reached: Lessons 1 to 10. NOT reached by any question: Lesson 11 (application: the data and the model disagree) and Lesson 12 (games and unit synthesis). Lesson 1 is reached only lightly (P1).",
    GUIDE_ISSUES=[
        "1. The same guide issues as the pilot math_1_2 build log (85% rule against the size proposal; Essential-only items allowed?; Essential lesson numbers) apply here.",
        "2. The guide lists True/False as optional; this test has none. The checker does not require it.",
        "3. The guide says Essential papers use only questions Essential learners are taught; the Essential plan for Probability limits tree diagrams, so the tree items are Core only."])

if __name__ == "__main__":
    lib.main(CFG)
