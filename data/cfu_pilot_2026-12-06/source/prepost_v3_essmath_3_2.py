#!/usr/bin/env python3
"""Essential_Mathematics_Probability_I_v3 (module essmath_3_2, unit ARES-U-X474VD19): ONE paper (Essential Mathematics, 30 minutes,
no calculator, no tables, same test pre and post). Batch 2 (P0 brief 20261213T070804Z-P1).
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_3_2.py"""
import sys, datetime, itertools
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-X474VD19"
P = "ess"
LESSONS = [
    (1, "ARES-L-G0DEJJWY", "Which weights belong to two outcomes?"),
    (2, "ARES-L-YRRH7DE3", "Can we perform an honest single coin chance?"),
    (3, "ARES-L-YYC2QDE8", "Can a different binary draw be equally likely?"),
    (4, "ARES-L-0F3DJHRY", "Are exclusive events independent?"),
    (5, "ARES-L-FQ7CYE5H", "How can two binary components be independent?"),
    (6, "ARES-L-69PHR3ZN", "Can we perform the same two components in paired trials?"),
    (7, "ARES-L-0A0Z511W", "Which selected joint events should add?"),
    (8, "ARES-L-TYY9C79D", "How can probability help without promising a win?"),
    (9, "ARES-L-S9A87CEZ", "Which claims survive a binary-evidence audit?"),
    (10, "ARES-L-0PTRHCWB", "Independent binary probability and evidence"),
]
CODES = [
    ("M1", "Thinks two possible outcomes are always equally likely: gives each a probability of 1/2 because there are two of them (“it happens or it doesn’t”), whatever the counts or weights.", "Equally likely outcomes"),
    ("M2", "Gets the range of probability wrong: gives a probability above 1 or below 0, or thinks a certain event has probability 0.", "Range of probability"),
    ("M3", "Treats a short run of results as the exact probability: thinks a fair coin must give exactly half heads in 20 tosses, calls a coin unfair when it does not, or changes the record to fit the model.", "Experiments, relative frequency"),
    ("M4", "Thinks a label makes a draw fair: does not see that mixing, drawing without looking and replacing are what make the outcomes equally likely.", "Experiments"),
    ("M5", "Mixes up mutually exclusive and independent events: multiplies the probabilities of two events that cannot happen together, or thinks such events are independent.", "Mutually exclusive events"),
    ("M6", "Adds the probabilities of independent events when both must happen (P(head and 6) = 1/2 + 1/6), instead of multiplying.", "Independent events"),
    ("M7", "Miscounts the outcomes of two experiments: lists three results for two coins (two heads, two tails, one of each), or counts 2 + 6 = 8 results for a coin and a die.", "Independent events"),
    ("M8", "Picks the wrong joint outcomes: counts only one order (HT but not TH) for “exactly one”, or uses “not both” for “neither”.", "Independent events"),
    ("M9", "Thinks chance has a memory: after a run of tails a head is “due”, or a probability promises a result.", "Probability in real life"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: equally likely outcomes and experiments (L1 to L3)
    mcq("E1", P, "A bag in Kakamega holds 3 maize grains and 5 beans of the same size, well mixed. One seed is taken without looking. What is the probability that it is a maize grain?",
        [("1/2", "M1"), ("3/5", "calc"), ("1/8", "calc"), ("3/8", None)], "b) probability of equally likely outcomes", "L1, L3"),
    dict(code="E2", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("A probability can be greater than 1.", "F", "M2"),
                ("An event that is certain to happen has a probability of 1.", "T", "M2"),
                ("A drawing pin can land point up or point down, so each way has a probability of 1/2.", "F", "M1"),
                ("Shaking the bag and drawing without looking help to make each counter equally likely.", "T", "M4")],
         outcome="c) range of probability; a) equally likely outcomes (method)", lessons="L1, L3"),
    mcq("E3", P, "Akinyi tosses a coin 20 times and records 13 heads. What is the relative frequency of heads?",
        [("1/2", "M3"), ("7/20", "calc"), ("13/20", None), ("13/7", "calc")], "a) experiments; relative frequency", "L2"),
    mcq("E4", P, "A group tosses a fair coin 20 times, honestly, and gets 12 heads. Which conclusion is best?",
        [("The coin is unfair, because it was not 10 heads", "M3"), ("A short run varies; 12 of 20 is near 1/2", None),
         ("The record must be wrong, so change it to 10 heads", "M3"), ("Tails is now more likely, to even out the record", "M9")],
        "a) experiments (observed and ideal)", "L2, L6"),
    # ---- Section 2: mutually exclusive events (L4)
    mcq("X1", P, "Ten cards are numbered 1 to 10. One card is picked without looking. What is the probability that it shows 3 or 8?",
        [("1/100", "M5"), ("1/10", "calc"), ("1/2", "M1"), ("1/5", None)], "f) probability of a single chance (exclusive events)", "L4"),
    mcq("X2", P, "A fair die is thrown once. Event A is “an even number”. Event B is “a 5”. Which statement is true?",
        [("P(A or B) = 1/2 × 1/6 = 1/12", "M5"), ("A and B are independent, so P(A and B) = 1/2 × 1/6", "M5"),
         ("A and B cannot both happen, so P(A and B) = 0", None), ("A and B can both happen, as 5 is a number", "calc")],
        "d) identify mutually exclusive events", "L4"),
    # ---- Section 3: independent events (L5 to L7)
    mcq("I1", P, "Two fair coins are tossed together. How many different ordered results (such as HT) are possible?",
        [("2", "M7"), ("3", "M7"), ("8", "calc"), ("4", None)], "g), h) independent events (listing outcomes)", "L5"),
    mcq("I2", P, "A fair coin is tossed and a fair die is thrown. What is the probability of a head and a 6?",
        [("1/12", None), ("2/3", "M6"), ("1/36", "calc"), ("1/8", "M7")], "h) probability of independent events", "L5, L7"),
    mcq("I3", P, "In a seed trial in Bungoma, each of two seeds grows with probability 3/4, independently. Which working gives the probability that neither seed grows?",
        [("1 − 3/4 × 3/4", "M8"), ("1/4 × 1/4", None), ("1/4 + 1/4", "M6"), ("1 − 3/4 − 3/4", "calc")], "h) probability of independent events", "L7"),
    mcq("I4", P, "In the same trial, what is the probability that both seeds grow?",
        [("3/2", "M6"), ("3/4", "calc"), ("9/16", None), ("3/8", "calc")], "h) probability of independent events", "L7"),
    mcq("R1", P, "A seed packet says each seed grows with probability 9/10. Halima plants 10 of the seeds. Which statement is best?",
        [("Exactly 9 will grow, because the packet promises it", "M9"), ("About 9 are expected; it could be more or fewer", None),
         ("All 10 will grow, because 9/10 is nearly certain", "M9"), ("Only 1 will grow, because 1/10 is what is left", "calc")],
        "i) probability in real life (it does not promise a result)", "L8"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="If an experiment has two possible outcomes, each has a probability of 1/2.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (a, b)", lessons="L1"),
    dict(code="S2", kind="asn", paper=P, stem="Two mutually exclusive events, each with a probability above 0, are independent.", ans="Never", wrong="M5",
         outcome="Understanding check (d, h)", lessons="L4"),
    dict(code="S3", kind="asn", paper=P, stem="After five tails in a row with a fair coin, the probability of a head on the next toss is 1/2.", ans="Always", wrong="M9",
         outcome="Understanding check (i)", lessons="L8"),
    # ---- Section 5: who is right
    mcq("W1", P, "Who is right?",
        [("Otieno", None), ("Wanjiru", "M7"), ("Both of them", "M7"), ("Neither of them", "calc")], "h) independent events (exactly one)", "L5, L7"),
    dict(code="W2", kind="w2", paper=P, outcome="h) independent events (exactly one)", lessons="L5, L7"),
]
SECTIONS_ESS = [("Equally Likely Outcomes", ["E1", "E2", "E3", "E4"]), ("Mutually Exclusive Events", ["X1", "X2"]),
                ("Independent Events and Using Probability", ["I1", "I2", "I3", "I4", "R1"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"E1": [0.5, 0.6, 0.125, 0.375], "E3": [0.5, 0.35, 0.65, 13 / 7], "X1": [0.01, 0.1, 0.5, 0.2], "I1": [2, 3, 8, 4],
       "I2": [1 / 12, 2 / 3, 1 / 36, 1 / 8], "I4": [1.5, 0.75, 0.5625, 0.375]}


def extra():
    errs = []
    chk = [
        (F(3, 3 + 5), F(3, 8)), (F(3, 5), F(3, 5)),                                                    # E1
        (F(13, 20), F(13, 20)), (F(20 - 13, 20), F(7, 20)),                                            # E3
        (F(2, 10), F(1, 5)), (F(1, 10) * F(1, 10), F(1, 100)),                                         # X1 (3 or 8: exclusive, add)
        (F(1, 2) * F(1, 6), F(1, 12)), (F(1, 2) + F(1, 6), F(2, 3)), (F(1, 6) * F(1, 6), F(1, 36)),    # I2
        (F(1, 4) * F(1, 4), F(1, 16)), (F(3, 4) * F(3, 4), F(9, 16)), (F(3, 4) + F(3, 4), F(3, 2)), (F(3, 4) * F(1, 2), F(3, 8)),  # I3, I4
    ]
    for got, want in chk:
        if got != want: errs.append(f"key check {got} != {want}")
    coins = list(itertools.product("HT", repeat=2))
    if len(coins) != 4: errs.append("I1")
    if F(sum(1 for c in coins if c.count("H") == 1), 4) != F(1, 2): errs.append("W1 exactly one head")
    die = range(1, 7)
    if any(d % 2 == 0 and d == 5 for d in die): errs.append("X2 exclusive")
    # neither = 1/16 by enumeration of independent outcomes
    if sum(F(1 if a else 3, 4) * F(1 if b else 3, 4) for a in (0, 1) for b in (0, 1) if a and b) != F(1, 16): errs.append("I3 enum")
    # S2 Never: P(A)P(B) > 0 but P(A and B) = 0
    if F(1, 2) * F(1, 6) == 0: errs.append("S2")
    return errs


spec = dict(
    MODULE="essmath_3_2", UNIT_ID=UID, TITLE_SUB="Probability I", SS_NUM="3.2", SS_FOLDER="SS3.2_Probability_I",
    OUT_NAME="Essential_Mathematics_Probability_I_v3", PFX="Essential_Mathematics_Probability_I_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Probability I · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="Two fair coins are tossed together. Two learners worked out the probability of getting exactly one head.",
            heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["The results are: two heads, two tails,", "or one of each.", "So P(exactly one head) = 1/3."],
                  ["The results are HH, HT, TH and TT.", "Exactly one head: HT or TH.", "So P(exactly one head) = 2/4 = 1/2."])),
    NOT_TESTED=["Not tested on this paper: carrying out and recording real coin tosses, token draws and paired trials (Lessons 2, 3 and 6; KICD outcomes a, e and g say “perform experiments”). Check these by observation and with the learners’ own records.",
                "The paper has no diagrams and needs no calculator: every probability is a simple fraction."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 1/2 for any two outcomes, or 1/2 + 1/6 for a head and a 6).",
                 "“Which working…?” (I3) shows whether a learner multiplies the two “does not grow” chances for “neither”.",
                 "True / False (E2) checks the range of probability and what makes outcomes equally likely.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions use seeds in a bag in Kakamega and a seed trial in Bungoma; no item uses betting or money."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 3.2 Probability I, as printed in the unit data (UNIT.learningOutcomes): a) perform experiments with equally likely outcomes, b) compute probability of equally likely outcomes, c) range of probability, d) identify mutually exclusive events, e) perform single-chance experiments with mutually exclusive events, f) probability of a single chance, g) perform experiments with independent events, h) probability of independent events, i) appreciate the role of probability (attitude, not scored). Lesson numbers are the lessons of the 10-lesson unit essmath_3_2. Lesson 10 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Equally Likely Outcomes", "Whether learners find a probability by counting equally likely outcomes, keep probabilities between 0 and 1, read a relative frequency from a record, and know a short run need not match the model.",
            "1/2 for any two outcomes (M1); a probability above 1, or certain = 0 (M2); the model value 1/2 given as the relative frequency, or an honest record called wrong (M3); a label taken as enough to make a draw fair (M4); “tails is due” (M9).",
            "Lessons 1 to 3: count what is in the bag before saying “equally likely”. Ask: “Two kinds of seed, but how many of each?” and “Would 20 more tosses give exactly 10 heads?”"),
           ("Section 2: Mutually Exclusive Events", "Whether learners add the probabilities of events that cannot happen together, and know such events are not independent.",
            "Multiplying for “3 or 8”, or calling exclusive events independent (M5); “it happens or it doesn’t” (M1).",
            "Lesson 4: list the outcomes of one throw and circle each event. Ask: “Can one throw be even and a 5? Then what is P(both)?”"),
           ("Section 3: Independent Events", "Whether learners list the outcomes of two experiments, multiply for “and” with independent events, choose the right joint outcomes, and know a probability does not promise a result.",
            "Three results for two coins, or 2 + 6 = 8 results (M7); adding for “and” (M6); “not both” used for “neither” (M8); a probability read as a promise (M9, R1).",
            "Lessons 5, 7 and 8: make a two-way table (coin × coin, coin × die). Ask: “How many boxes? Which boxes fit the event?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Sometimes”, S2 is “Never” and S3 is “Always”.",
            "S1: learners who say “Always” give 1/2 to any two outcomes (M1). S2: learners who say “Always” or “Sometimes” mix up exclusive and independent (M5). S3: learners who say “Sometimes” or “Never” think a head is due, or less likely (M9).",
            "Ask: “Can you find a case that breaks the rule?” (a drawing pin for S1; even and 5 on one die for S2; a coin has no memory for S3)."),
           ("Who Is Right?", "Whether learners list ordered outcomes for two coins and count the ones that fit “exactly one head”.",
            "Learners who choose Wanjiru or “Both” count “one of each” as one result (M7).",
            "Lesson 5: toss two different coins (a 5-shilling and a 10-shilling coin) and list which coin shows what. HT and TH are different results.")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Equally Likely, Mutually Exclusive and Independent Events; 14 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Equally Likely, Mutually Exclusive and Independent Events (14 lines)", 14)],
    W2_RUBRIC=["1 point: says Wanjiru counted “one of each” as one result, but it happens in two ways (HT and TH).",
               "1 point: gives the reason: the four ordered results HH, HT, TH, TT are equally likely (each 1/2 × 1/2 = 1/4), and two of them have exactly one head, so the probability is 2/4 = 1/2.",
               "1 point: shows a check, e.g. a two-way table of the two coins, or 1/4 + 1/4 = 1/2, or the four probabilities adding to 1."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (equally likely events; mutually exclusive events; independent events, maximum of two experiments and two outcomes) and UNIT.learningOutcomes a) to i). The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 3.2 lists equally likely, mutually exclusive and independent events (at most two experiments with two outcomes each), and asks learners to perform experiments. A paper cannot test performing; it tests reading records and computing probabilities. Coverage below.",
    BL_COVER_ROWS=[
        ["a) perform experiments involving equally likely outcomes", "L2, L3", "Partly: reading a record (E3, E4) and the method (E2 iv); performing NOT tested", "E2 iv, E3, E4"],
        ["b) compute probability of equally likely outcomes", "L1, L3", "Yes", "E1, S1"],
        ["c) determine the range of probability of an event", "L1", "Yes", "E2 i, ii"],
        ["d) identify mutually exclusive events in real life", "L4", "Yes", "X2, S2"],
        ["e) perform single-chance experiments with mutually exclusive events", "L4", "Not tested (performing)", "—"],
        ["f) calculate the probability of an event involving a single chance", "L4", "Yes", "X1"],
        ["g) perform experiments involving independent events", "L6", "Not tested (performing)", "—"],
        ["h) determine the probability of independent events", "L5, L7", "Yes", "I1 to I4, W1, W2"],
        ["i) appreciate the role of probability in real life (attitude)", "L8", "Attitude not scored; the ideas that probability promises no result and has no memory are tested", "R1, S3"]],
    BL_SECTIONS="Equally Likely Outcomes (E1, the True/False set E2, E3, E4), Mutually Exclusive Events (X1, X2), Independent Events and Using Probability (I1 to I4, with “Which working…?” I3, and R1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (I3), a True/False set (E2), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. Every probability is a simple fraction (halves, quarters, sixths, eighths, tenths, twentieths); the largest product is 3/4 × 3/4 = 9/16.",
    BL_NOTATION="Notation: fractions with a slash (3/8), P(A) for the probability of A, H and T for head and tail, × and + written out, the true minus sign. Magenta headings print as dark grey in black and white; no question depends on colour (E1 uses maize grains and beans, not coloured counters).",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (14 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s lesson knowledge statements: M1 and M2 (Lesson 1: possible outcomes and probability weights are different information; the 0–1 range, impossible and certain events), M3 (Lessons 2 and 6: finite frequencies need honest records; evidence is not forced model frequencies), M4 (Lesson 3: blind uniform mixing and replacement is a method condition, not just a label), M5 (Lesson 4: disjoint positive events have joint probability 0, not a positive product), M7 (Lesson 5 and the unit phenomenon: two binary components have four ordered joint descriptions, not four experiments), M6 and M8 (Lesson 7: multiply independent components and sum the selected disjoint joint descriptions), M9 (Lesson 8: probability does not guarantee an individual outcome or make up for independent losses).",
    BL_REAL_LIFE="Real-life items: E1 (maize grains and beans in a bag, Kakamega), I3 and I4 (a seed trial, Bungoma). E3 and E4 use the coin experiment of Lesson 2. No item uses betting, stakes or money (Lesson 8 keeps gambling to an awareness discussion). All numbers invented.",
    BL_PROBLEMS=[
        "1. KICD outcomes a), e) and g) ask learners to perform experiments. A paper cannot test performing; Lessons 2, 3 and 6 are the evidence for these outcomes.",
        "2. The lessons rely on companion cards EP1 to EP10 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “Possibleoutcomesandprobabilityweightsaredifferentinformation”). It is readable but should be cleaned before teachers use it. Not changed here.",
        "4. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): KICD limits independent events to two experiments with two outcomes. I2 (a coin and a die) goes beyond two outcomes for the die; it is a standard single-step product and is kept because the lessons and the Final Explanation use “different contexts”. Teachers may replace it (Section 8).",
        "ASSUMPTION: E2 iii (a drawing pin) follows Lesson 1: two outcomes do not give equal weights.",
        "ASSUMPTION: X1 (3 or 8 from ten cards) is a single chance with two exclusive outcomes, added (Lesson 4).",
        "ASSUMPTION: I3 uses “neither” and I4 “both”; “at least one” is left to the lessons (Lesson 7), to keep the paper short."],
    BL_INVENTED=[
        ["E1", "3 maize grains, 5 beans", "3/8 (key). 1/2 (two kinds, so equal, M1); 3/5 (maize to beans, slip); 1/8 (one seed out of 8, slip)."],
        ["E2", "four statements", "i F (M2). ii T (M2). iii F (a pin is not equally likely to land each way, M1). iv T (mixing and not looking, M4). Keys F T F T."],
        ["E3", "13 heads in 20", "13/20 (key). 1/2 (the model, not the record, M3); 7/20 (tails, slip); 13/7 (heads to tails, slip)."],
        ["E4", "12 heads in 20, honest", "A short run varies (key). Unfair coin (M3); change the record (M3); tails is due (M9)."],
        ["X1", "3 or 8 from cards 1 to 10", "1/10 + 1/10 = 1/5 (key). 1/100 (multiplied, M5); 1/10 (one card only, slip); 1/2 (it is or it isn’t, M1)."],
        ["X2", "even, and a 5, on one die", "Cannot both happen: P(A and B) = 0 (key). Two options multiply (M5); “can both happen” (slip)."],
        ["I1", "two coins", "4: HH, HT, TH, TT (key). 3 (one of each counted once, M7); 2 (M7); 8 (slip)."],
        ["I2", "a head and a 6", "1/2 × 1/6 = 1/12 (key). 2/3 (added, M6); 1/8 (2 + 6 results, M7); 1/36 (two dice, slip)."],
        ["I3", "two seeds, 3/4 each, neither", "1/4 × 1/4 = 1/16 (key). 1 − 9/16 (not both, M8); 1/4 + 1/4 (added, M6); 1 − 3/4 − 3/4 (slip)."],
        ["I4", "both grow", "3/4 × 3/4 = 9/16 (key). 3/2 (added, M6); 3/4 (one seed, slip); 3/8 (3/4 × 1/2, slip)."],
        ["R1", "10 seeds, 9/10 each", "About 9 expected, could be more or fewer (key). Exactly 9 promised (M9); all 10 (M9); only 1 (slip)."],
        ["S1 to S3", "two outcomes; exclusive; coin memory", "S1 Sometimes (a fair coin yes, a drawing pin no). S2 Never (P(A and B) = 0 but P(A) × P(B) > 0). S3 Always (a coin has no memory)."],
        ["W1, W2", "two coins, exactly one head", "Otieno is right: HT or TH, 2/4 = 1/2. Wanjiru counts “one of each” once (M7)."]],
    BL_JUDGE=[
        "I2 (a coin and a die) goes beyond KICD’s “two outcomes” for independent events. Keep it, or change the die to a second coin or a two-token bag?",
        "E4 and E3 use a 20-toss record. Is “a short run varies” fair for Essential learners before Lesson 2?",
        "The performing outcomes (a, e, g) are not tested. Is it acceptable that they are checked only in the lessons?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 8 (Lesson 6 only through E4: a record need not match the model). NOT reached: Lesson 9 (claim audit; its ideas are tested in Sections 1 to 3) and Lesson 10 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to treat KICD outcomes that ask learners to perform experiments; this set tests reading records and flags performing as not tested (Section 8)."],
)

if __name__ == "__main__":
    S1.run_single(spec)
