#!/usr/bin/env python3
"""Essential_Mathematics_Commercial_Arithmetic_1_v3 (module essmath_2_8, unit ARES-U-<see ledger>): ONE paper (Essential Mathematics,
30 minutes, no calculator, no tables, same test pre and post). Batch 2 (P0 brief 20261213T070804Z-P1).
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_2_8.py"""
import sys, datetime, json
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = {v["module"]: k for k, v in json.load(open("/home/markk/ares/cbe-generation-system/data/id_ledger.json"))["units"].items() if v["status"] == "active"}["essmath_2_8"]
P = "ess"
LESSONS = [
    (1, "ARES-L-6Z0AXQM4", "Can the club afford its plan?"),
    (2, "ARES-L-XKCFQZX3", "Which discount saves the most?"),
    (3, "ARES-L-4AZBZA7X", "Who receives commission?"),
    (4, "ARES-L-TE48F132", "Profit and loss: percentage of what?"),
    (5, "ARES-L-YRHFVAEC", "Read the exchange board"),
    (6, "ARES-L-QM4Z2E4J", "Reverse conversion and the round trip"),
    (7, "ARES-L-ZCMHQS2C", "Defend a revised club budget"),
    (8, "ARES-L-B7JMHB4F", "Communicate a fair financial decision"),
    (9, "ARES-L-9B941ES2", "Independent application and reflection"),
]
CODES = [
    ("M1", "Compares percentages instead of prices: thinks the bigger percentage discount always gives the lower price, whatever the marked price.", "Discounts"),
    ("M2", "Uses the wrong base for a percentage: works out percentage profit or loss on the selling price, or percentage discount on the price paid, instead of the cost price or the marked price.", "Discounts, profit and loss"),
    ("M3", "Mixes up the discount and the price paid: gives the discount as the price, adds the discount to the marked price, or compares discount amounts instead of prices.", "Discounts"),
    ("M4", "Gets the commission agreement wrong: adds the commission to the buyer’s price, or counts a commission the employer pays as a cost of the club.", "Commission, budgets"),
    ("M5", "Handles a percentage as an ordinary number: 3% as 0.3 or 0.003, 15% as KES 15, or turns the rate fraction upside down (sales ÷ commission).", "Commission, discounts"),
    ("M6", "Chooses the wrong exchange rate: uses the bureau’s selling rate when the customer sells, or its buying rate when the customer buys.", "Currency"),
    ("M7", "Uses the wrong operation for a conversion: multiplies shillings by the KES-per-USD rate to get dollars, or divides the rate by the amount.", "Currency"),
    ("M8", "Builds the budget wrongly: leaves the reserve out of the planned allocation, counts it as spent, or thinks the allocation must always equal the income.", "Budgets"),
    ("M9", "Thinks a currency round trip is free: changing money and straight back at a bureau returns the same amount, so the buying and selling rates make no difference.", "Currency"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: budgets (L1, L7)
    mcq("B1", P, "A youth club in Embu has an income of KES 5 000. It plans KES 2 800 for equipment and KES 1 200 for transport, and keeps KES 600 in reserve. What is its total planned allocation, in KES?",
        [("4 000", "M8"), ("5 000", "M8"), ("4 600", None), ("400", "calc")], "a) prepare a budget", "L1, L7"),
    dict(code="B2", kind="tf", paper=P, stem="Decide whether each statement is True or False. About a club budget…",
         lines=[("A balanced budget must spend all of its income straight away.", "F", "M8"),
                ("Money kept in reserve is part of the plan, but it has not been spent.", "T", "M8"),
                ("If a shop pays its salesperson’s commission, the club adds that commission to its own costs.", "F", "M4"),
                ("The planned allocation plus the unallocated funds equals the income.", "T", "M8")],
         outcome="a) prepare a budget (reserve, unallocated funds, who pays)", lessons="L1, L3, L7"),
    # ---- Section 2: discounts and commission (L2, L3)
    mcq("D1", P, "Shop P marks a pen at KES 60 and gives a 10% discount. Shop Q marks the same pen at KES 50 and gives a 4% discount. Which shop is cheaper for one pen?",
        [("Shop Q, by KES 6", None), ("Shop P, as 10% is a bigger discount than 4%", "M1"),
         ("Shop P, as its discount of KES 6 is more than KES 2", "M3"), ("Shop Q, by KES 10", "calc")], "b) discount and percentage discount", "L2"),
    mcq("D2", P, "A school bag in Thika is marked KES 1 200. The shop gives a 15% discount. How much does a customer pay, in KES?",
        [("180", "M3"), ("1 185", "M5"), ("1 380", "M3"), ("1 020", None)], "b) discount (price paid)", "L2"),
    mcq("K1", P, "A salesperson earns 3% commission on her sales. One month she sells goods worth KES 40 000. How much commission does she earn, in KES?",
        [("120", "M5"), ("1 200", None), ("41 200", "M4"), ("12 000", "M5")], "c) commission", "L3"),
    mcq("K2", P, "Wanjiku earned KES 900 commission on sales of KES 36 000. Which working gives her percentage commission?",
        [("(36 000 ÷ 900) × 100%", "M5"), ("900 × 36 000 ÷ 100", "calc"), ("900 ÷ 36 000", "M5"), ("(900 ÷ 36 000) × 100%", None)], "c) percentage commission (finding the rate)", "L3"),
    # ---- Section 3: profit and loss (L4)
    mcq("P1", P, "A trader in Kisumu buys oranges for KES 4 000 and sells them all for KES 5 000. What is her percentage profit?",
        [("25%", None), ("20%", "M2"), ("125%", "M2"), ("1 000%", "calc")], "d) percentage profit", "L4"),
    mcq("P2", P, "A farmer spends KES 3 000 on a batch of eggs and sells them all for KES 2 400. Which is right?",
        [("A loss of 25%", "M2"), ("A profit of 20%", "calc"), ("A loss of 80%", "M2"), ("A loss of 20%", None)], "d) percentage loss", "L4"),
    # ---- Section 4: currency (L5, L6)
    mcq("X1", P, "A bureau in Mombasa buys US dollars at KES 120 per USD and sells them at KES 125 per USD. A visitor sells USD 60 to the bureau. How many shillings (KES) does she get?",
        [("7 500", "M6"), ("2", "M7"), ("7 200", None), ("180", "calc")], "e) convert currencies using exchange rates", "L5"),
    mcq("X2", P, "At the same bureau (buys at KES 120, sells at KES 125 per USD), a learner buys US dollars with KES 6 000. How many dollars does he get?",
        [("USD 50", "M6"), ("about USD 0.02", "M7"), ("USD 48", None), ("USD 750 000", "M7")], "e) convert currencies (reverse conversion)", "L6"),
    mcq("X3", P, "At the same bureau, Juma sells USD 100 and at once uses all the shillings to buy dollars back. How many dollars does he get back?",
        [("USD 100, the same money both ways", "M9"), ("USD 96, fewer than he started with", None),
         ("about USD 104, more than he started with", "M6"), ("USD 4, the bureau’s share", "calc")], "e) convert currencies (round trip)", "L6"),
    # ---- Section 5: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="A bigger percentage discount gives a lower price to pay.", ans="Sometimes", wrong="M1",
         outcome="Understanding check (b)", lessons="L2"),
    dict(code="S2", kind="asn", paper=P, stem="In this unit, percentage profit is worked out with the cost price as the base.", ans="Always", wrong="M2",
         outcome="Understanding check (d)", lessons="L4"),
    dict(code="S3", kind="asn", paper=P, stem="Changing dollars to shillings and straight back at a bureau with different buying and selling rates returns the same number of dollars.",
         ans="Never", wrong="M9", outcome="Understanding check (e)", lessons="L6"),
    # ---- Section 6: who is right
    mcq("W1", P, "Who is right?",
        [("Wanjiru", "M2"), ("Otieno", None), ("Both of them", "M2"), ("Neither of them", "calc")], "b) percentage discount (the base)", "L2, L4"),
    dict(code="W2", kind="w2", paper=P, outcome="b) percentage discount (the base)", lessons="L2, L4"),
]
SECTIONS_ESS = [("Budgets", ["B1", "B2"]), ("Discounts and Commission", ["D1", "D2", "K1", "K2"]), ("Profit and Loss", ["P1", "P2"]),
                ("Changing Money", ["X1", "X2", "X3"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"B1": [4000, 5000, 4600, 400], "D2": [180, 1185, 1380, 1020], "K1": [120, 1200, 41200, 12000],
       "P1": [25, 20, 125, 1000], "P2": [-25, 20, -80, -20], "X1": [7500, 2, 7200, 180], "X2": [50, 125 / 6000, 48, 750000],
       "X3": [100, 96, 104, 4]}


def extra():
    errs = []
    pc = lambda r: F(r, 100)
    chk = [
        (2800 + 1200 + 600, 4600), (2800 + 1200, 4000), (5000 - 4600, 400),                                                   # B1
        (5000 - 4600 + 4600, 5000),                                                                                            # B2 iv
        (60 * (1 - pc(10)), 54), (50 * (1 - pc(4)), 48), (54 - 48, 6), (60 * pc(10), 6), (50 * pc(4), 2), (60 - 50, 10),      # D1
        (1200 * pc(15), 180), (1200 - 180, 1020), (1200 + 180, 1380), (1200 - 15, 1185),                                      # D2
        (40000 * pc(3), 1200), (40000 * F(3, 1000), 120), (40000 * F(3, 10), 12000), (40000 + 1200, 41200),                    # K1
        (F(900, 36000) * 100, F(5, 2)), (F(36000, 900), 40),                                                                   # K2
        (F(5000 - 4000, 4000) * 100, 25), (F(1000, 5000) * 100, 20), (F(5000, 4000) * 100, 125), (1000 * 100 // 100, 1000),    # P1
        (F(3000 - 2400, 3000) * 100, 20), (F(600, 2400) * 100, 25), (F(2400, 3000) * 100, 80),                                 # P2
        (60 * 120, 7200), (60 * 125, 7500), (F(120, 60), 2), (60 + 120, 180),                                                  # X1
        (F(6000, 125), 48), (F(6000, 120), 50), (6000 * 125, 750000),                                                          # X2
        (F(100 * 120, 125), 96), (100 * 120, 12000), (100 - 96, 4),                                                            # X3
        (2000 - 1600, 400), (F(400, 2000) * 100, 20), (F(400, 1600) * 100, 25), (2000 * (1 - pc(20)), 1600),                   # W1, W2
    ]
    for got, want in chk:
        if got != want: errs.append(f"key check {got} != {want}")
    if not (100 * 125 / 120 > 104 and 100 * 125 / 120 < 104.5): errs.append("X3 about 104")
    if not (0.02 < 125 / 6000 < 0.021): errs.append("X2 about 0.02")
    # S1 Sometimes: 10% of 60 -> 54 dearer than 4% of 50 -> 48, but 10% of 50 -> 45 cheaper than 4% of 50 -> 48
    if not (60 * (1 - pc(10)) > 50 * (1 - pc(4)) and 50 * (1 - pc(10)) < 50 * (1 - pc(4))): errs.append("S1")
    # S3 Never: buy rate < sell rate always loses dollars on a round trip
    if any(F(u * b, s) >= u for u in range(1, 200, 7) for b in range(100, 130) for s in range(b + 1, 140)): errs.append("S3")
    return errs


spec = dict(
    MODULE="essmath_2_8", UNIT_ID=UID, TITLE_SUB="Commercial Arithmetic 1", SS_NUM="2.8", SS_FOLDER="SS2.8_Commercial_Arithmetic_1",
    OUT_NAME="Essential_Mathematics_Commercial_Arithmetic_1_v3", PFX="Essential_Mathematics_Commercial_Arithmetic_1_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Commercial Arithmetic 1 · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A radio in a shop in Nakuru is marked KES 2 000. It is sold at a discount for KES 1 600. Two learners worked out the percentage discount.",
            heads=("Wanjiru’s working", "Otieno’s working"),
            rows=(["Discount = 2 000 − 1 600 = KES 400.", "400 ÷ 1 600 × 100 = 25%.", "So the discount is 25%."],
                  ["Discount = 2 000 − 1 600 = KES 400.", "400 ÷ 2 000 × 100 = 20%.", "So the discount is 20%."])),
    NOT_TESTED=["Not tested on this paper: drawing up a full club budget model (Lessons 1 and 7), writing and checking quotation cards (Lesson 8) and calculator checks (Lessons 2, 6 and 9 allow a calculator). Check these during the lessons.",
                "The paper has no diagrams and needs no calculator: every number can be worked by hand. Exchange rates are printed in the question (two rates, the bureau’s buying and selling rate), not in a separate table."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, picking the bigger discount percentage without looking at the price, or using the selling rate when the customer sells).",
                 "“Which working…?” (K2) shows whether a learner sets up the rate as commission ÷ sales × 100%.",
                 "True / False (B2) checks four statements about a club budget: reserve, unallocated funds and a commission the club does not pay.",
                 "Always / Sometimes / Never (Section 5) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer.",
                 "The real-life questions use a club in Embu, shops in Thika and Nakuru, a trader in Kisumu and a bureau in Mombasa."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 2.8 Commercial Arithmetic 1, as printed in the unit data (UNIT.learningOutcomes): a) prepare a budget, b) discount and percentage discount, c) commission and percentage commission, d) percentage profit and loss, e) convert currencies using exchange rates, f) recognise the role of commercial arithmetic (attitude, not scored). Lesson numbers are the lessons of the 9-lesson unit essmath_2_8. Lesson 9 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Budgets", "Whether learners know that a budget plans money (income, planned allocation, reserve, unallocated funds) and that a cost paid by someone else is not the club’s cost.",
            "Reserve left out of the allocation, counted as spent, or the allocation taken to be the income (M8); a commission the shop pays added to the club’s costs (M4).",
            "Lessons 1 and 7: build the three columns (income, planned allocation, remaining funds). Ask: “Where is the reserve? Does allocation plus remaining funds give the income?”"),
           ("Section 2: Discounts and Commission", "Whether learners compare prices rather than percentages, find a discount on the marked price, and work commission and its rate on the sales.",
            "The bigger percentage taken as cheaper (M1); the discount given as the price, or discount amounts compared (M3); 3% taken as 0.3 or 15% as KES 15, or sales ÷ commission (M5); commission added to the buyer’s price (M4).",
            "Lessons 2 and 3: work out the price paid for each offer before deciding. Ask: “10% of what? Who pays the commission, and on which amount?”"),
           ("Section 3: Profit and Loss", "Whether learners find percentage profit and loss on the cost price and tell a profit from a loss.",
            "Profit or loss divided by the selling price, or the selling price as a percentage of cost (M2).",
            "Lesson 4: ask “What amount was at risk before the sale?” and label the base before dividing."),
           ("Section 4: Changing Money", "Whether learners choose the bureau’s buying or selling rate by what the customer does, multiply or divide correctly, and see that a round trip loses money.",
            "The selling rate used when the customer sells, or the reverse (M6); dollars found by multiplying shillings by the rate (M7); a round trip thought to return the same amount (M9).",
            "Lessons 5 and 6: draw the arrow USD → KES or KES → USD and write the units: KES ÷ (KES per USD) = USD. Ask: “Is the bureau buying or selling dollars?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Sometimes”, S2 is “Always” and S3 is “Never”.",
            "S1: learners who say “Always” compare percentages only (M1). S2: learners who say “Sometimes” or “Never” use the selling price as the base (M2). S3: learners who say “Always” or “Sometimes” think a round trip is free (M9).",
            "Ask: “Can you find a case that breaks the rule?” (10% off KES 60 against 4% off KES 50 for S1; USD 100 there and back at 120 and 125 for S3)."),
           ("Who Is Right?", "Whether learners use the marked price as the base of a percentage discount, and check it.",
            "Learners who choose Wanjiru or “Both” divide by the price paid (M2).",
            "Lesson 2: check backwards. 20% of 2 000 is 400, and 2 000 − 400 = 1 600; 25% of 2 000 would give 1 500.")],
    LEVEL_TEXT="Give each learner a level for Sections 1 to 3 together (Budgets, Discounts and Commission, Profit and Loss; 12 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 to 3 Budgets, Discounts and Commission, Profit and Loss (12 lines)", 12)],
    W2_RUBRIC=["1 point: says Wanjiru divided by the price paid (KES 1 600) instead of the marked price.",
               "1 point: gives the reason: a percentage discount is a part of the marked price (KES 2 000), so the base is 2 000 and the discount is 20%.",
               "1 point: shows a check, e.g. 20% of 2 000 = 400 and 2 000 − 400 = 1 600; or 25% of 2 000 = 500, which would give 1 500, not 1 600."],
    W2_NOTE="A learner who chose Wanjiru or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (budget; discounts and commission; profit and loss; conversion of different currencies) and UNIT.learningOutcomes a) to f). The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 2.8 lists budgets, discounts and commission, profit and loss, and converting currencies with exchange-rate tables. This test has no calculator and no tables: the two rates of one bureau are printed in the question. Coverage below.",
    BL_COVER_ROWS=[
        ["a) prepare a budget for use in clubs or societies", "L1, L7", "Partly: reading and checking a budget (allocation, reserve, who pays); preparing a full budget NOT tested", "B1, B2"],
        ["b) calculate discount and percentage discount", "L2", "Yes", "D1, D2, S1, W1, W2"],
        ["c) determine commission and percentage commission", "L3", "Yes", "K1, K2, B2 iii"],
        ["d) determine percentage profit and loss", "L4", "Yes", "P1, P2, S2"],
        ["e) convert currencies using exchange rates tables", "L5, L6", "Yes (two printed rates in the stem, no separate table)", "X1, X2, X3, S3"],
        ["f) recognise the role of commercial arithmetic in day-to-day life (attitude)", "L8", "Not scored", "—"]],
    BL_SECTIONS="Budgets (B1 and the True/False set B2), Discounts and Commission (D1, D2, K1, K2 with “Which working…?” K2), Profit and Loss (P1, P2), Changing Money (X1 to X3), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, a True/False set (B2), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2). “Which working…?” (K2) shows whether learners divide the commission by the sales and multiply by 100%.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. Every number was chosen so that it can be worked by hand in a few lines: percentages 3%, 4%, 10%, 15%, 20%, 25%; rates KES 120 and KES 125 per USD, so every conversion is exact (60 × 120, 6 000 ÷ 125 = 48, 12 000 ÷ 125 = 96). The largest calculation is 3% of 40 000. The lessons allow a calculator for checking; this paper does not need one.",
    BL_NOTATION="Notation: KES before an amount (KES 4 600), USD for US dollars, a space as the thousands separator, the per cent sign, the true minus sign. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 to 3 together (12 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and checks: M8 (Lesson 1: does the reserve count in the plan?; Lesson 7: avoid double-counting the reserve), M1 and M3 (Lesson 2: the bigger discount percentage does not settle which is cheaper; separate the discount amount from the net price), M4 and M5 (Lesson 3: who receives the payment; 4% becomes 0.04; recover the rate as commission/sales × 100%; Lesson 7: the employer-paid commission is excluded), M2 (Lesson 4: why 20% is not the requested percentage; the base is cost), M6 (Lesson 5: choose the rate by the dealer’s action), M7 (Lesson 6: KES/(KES/USD) = USD), M9 (Lesson 6: does USD 50 return as USD 50?).",
    BL_REAL_LIFE="Real-life items: B1 (a youth club budget, Embu), D1 (pens in two shops), D2 (a school bag, Thika), K1 and K2 (a salesperson’s commission), P1 (oranges, Kisumu), P2 (eggs), X1 to X3 (a bureau in Mombasa, invented rates), W1 (a radio, Nakuru). All numbers and rates are invented, as the lessons’ rates are (Lesson 6: illustrative, not current).",
    BL_PROBLEMS=[
        "1. KICD outcome e) says “using exchange rates tables”. The paper prints the bureau’s two rates in the question instead of a table (the engine has no table for multiple-choice items). Reading a full table of several currencies is not tested.",
        "2. The lessons rely on companion cards E1 to E9 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. Lesson 4 bases profit and loss on cost “in this task”; S2 says “In this unit” to match, because some traders quote a margin on the selling price.",
        "4. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): only what the lessons teach AND KICD asks: reading a budget, discount on the marked price, commission on sales, profit and loss on cost, one bureau’s buying and selling rates. No fees, no compound changes, no successive discounts.",
        "ASSUMPTION: B2 iii (a shop pays its salesperson’s commission) follows Lesson 7: the employer-paid commission is excluded from the club budget.",
        "ASSUMPTION: X1 to X3 name the rates as the bureau sees them (it buys dollars at 120 and sells at 125), as Lesson 5 names them by the dealer’s action.",
        "ASSUMPTION: X3 asks for a whole number of dollars (96 exactly); the distractor “about USD 104” uses the two rates the wrong way round (100 × 125 ÷ 120 = 104.17)."],
    BL_INVENTED=[
        ["B1", "income 5 000; 2 800, 1 200, reserve 600", "2 800 + 1 200 + 600 = 4 600 (key). 4 000 (reserve left out, M8); 5 000 (allocation taken as the income, M8); 400 (the unallocated funds, slip)."],
        ["B2", "four statements", "i F (a reserve or unallocated funds may stay, M8). ii T. iii F (the shop pays it, M4). iv T. Keys F T F T."],
        ["D1", "P: 60 less 10%; Q: 50 less 4%", "P 54, Q 48: Q is cheaper by KES 6 (key). P because 10% > 4% (M1); P because its discount 6 > 2 (M3); Q by 10 (marked prices only, slip)."],
        ["D2", "1 200 less 15%", "15% of 1 200 = 180; pays 1 020 (key). 180 (the discount as the price, M3); 1 380 (discount added, M3); 1 185 (15% taken as KES 15, M5)."],
        ["K1", "3% of 40 000", "1 200 (key). 120 (3% as 0.003, M5); 12 000 (3% as 0.3, M5); 41 200 (commission added to the price, M4)."],
        ["K2", "900 on 36 000", "Which working: (900 ÷ 36 000) × 100% = 2.5% (key). (36 000 ÷ 900) × 100% (fraction upside down, M5); 900 ÷ 36 000 = 0.025, not a percentage (M5); 900 × 36 000 ÷ 100 (slip)."],
        ["P1", "cost 4 000, sold 5 000", "1 000 ÷ 4 000 = 25% (key). 20% (÷ 5 000, M2); 125% (5 000 ÷ 4 000, M2); 1 000% (the profit as a percentage, slip)."],
        ["P2", "cost 3 000, sold 2 400", "loss 600; 600 ÷ 3 000 = 20% loss (key). 25% (÷ 2 400, M2); 80% (2 400 ÷ 3 000, M2); a profit (direction, slip)."],
        ["X1", "sells USD 60; bureau buys at 120", "60 × 120 = 7 200 (key). 7 500 (selling rate, M6); 2 (120 ÷ 60, M7); 180 (added, slip)."],
        ["X2", "buys with KES 6 000; bureau sells at 125", "6 000 ÷ 125 = 48 (key). 50 (÷ 120, M6); 750 000 (× 125, M7); about 0.02 (125 ÷ 6 000, M7)."],
        ["X3", "USD 100 there and back", "100 × 120 = 12 000; 12 000 ÷ 125 = 96 (key). 100 (free round trip, M9); about 104 (rates reversed, M6); 4 (the loss, slip)."],
        ["S1 to S3", "discounts; base; round trip", "S1 Sometimes (10% off 60 is dearer than 4% off 50; 10% off 50 is cheaper). S2 Always (in this unit). S3 Never (buying rate below selling rate always loses)."],
        ["W1, W2", "2 000 marked, sold 1 600", "Otieno is right: 400 ÷ 2 000 = 20%. Wanjiru divides by the price paid (M2)."]],
    BL_JUDGE=[
        "KICD outcome e) names exchange-rate tables. Is printing one bureau’s two rates in the question enough, or should a short rate table (several currencies) be added to the paper?",
        "B1 and B2 read a budget but do not ask learners to prepare one (outcome a). Is that acceptable for a 30-minute paper, with budget preparation checked in Lessons 1 and 7?",
        "X3 (round trip): is the bureau context familiar to Essential learners, or should a mobile-money or cross-border trader context be used?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 1 to 7. NOT reached: Lesson 8 (communicating a fair decision; its ideas, a stated base and a checked total, run through every item) and Lesson 9 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to print an exchange-rate table without a table element in a multiple-choice item; this set prints the two rates in the stem (Section 8)."],
)

if __name__ == "__main__":
    S1.run_single(spec)
