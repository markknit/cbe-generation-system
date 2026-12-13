"""CFU drafts for essmath_2_8 (Essential Mathematics, Commercial Arithmetic 1, unit ARES-U-R7M0R665). Codes from prepost_v3_essmath_2_8_codes.json.
40-minute rule (Mark, 2026-12-09): at most ONE CFU per 40-minute lesson. Every lesson here is 40 minutes.
No calculator: every number can be worked by hand.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/cfu_essmath_2_8.py
then: balance_answers.py essmath_2_8 and cfu_math_validate.py essmath_2_8 (the builder runs both)."""
import sys, json, subprocess
sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson_math import make, H
from cfu_math_common import coverage
from cfu_common_v2 import C

MOD, UID = 'essmath_2_8', 'ARES-U-R7M0R665'
PP = 'Essential_Mathematics_Commercial_Arithmetic_1_v3'
cfus = [
 C(1, 'EXPLAIN', "After pairs complete the E1 budget and the class builds the income, planned allocation and remaining funds columns, before the Driving Question Board step.", "the Driving Question Board step (questions about cheaper purchases)",
   "Money kept in reserve is part of the planned allocation but has not been spent; allocation plus unallocated funds equals the income.",
   "M8", "leaves the reserve out of the allocation, or counts it as spent",
   "A club has KES 3 000. It plans KES 2 100 for T-shirts and keeps KES 400 in reserve. How much is unallocated?",
   ("KES 500", "3 000 − 2 100 − 400 = 500; the reserve is planned, so it is taken away too."),
   [("KES 900", "M8", "leaves the reserve out of the plan.", '"the reserve is still free money" (M8).'),
    ("KES 0, as a balanced budget spends it all", "M8", "thinks the allocation must equal the income.", '"balanced means nothing left" (M8).'),
    ("KES 5 500", "calc", "adds every amount.", '"put all the numbers together" (calc).')],
   "the reserve is part of the plan, so 3 000 − 2 100 − 400 = 500 is unallocated.",
   "Draw the three columns: income, planned allocation (T-shirts, reserve), unallocated. Ask: \"Which column does the reserve go in? Do the columns add back to 3 000?\" Then ask one similar question with a KES 2 000 income.",
   "Pre/post B1 (total planned allocation) and B2 i, ii and iv test the same idea. This asks for the unallocated funds, a different quantity.",
   ""),
 C(2, 'OBSERVE', "After learners work E2 individually and compare the net prices, before the Explain phase on the cheaper offer.", "the Explain phase (explaining the cheaper offer using both totals)",
   "A bigger percentage discount does not settle which offer is cheaper: the price paid depends on the marked price too.",
   "M1", "picks the bigger percentage without looking at the price",
   "Offer A: KES 200 less 10%. Offer B: KES 150 less 5%. Which costs less to buy?",
   ("Offer B: KES 142.50 against KES 180", "A: 200 − 20 = 180. B: 150 − 7.50 = 142.50, so B is cheaper."),
   [("Offer A, because 10% is a bigger discount", "M1", "compares the percentages only.", '"the bigger percent saves more" (M1).'),
    ("Offer A, because it takes KES 20 off, not 7.50", "M3", "compares the discount amounts, not the prices.", '"more shillings off" (M3).'),
    ("Offer A, as a dearer shop gives better value", "calc", "a reason unrelated to the price paid.", '"dearer is better" (calc).')],
   "work out the price paid for each offer: 180 against 142.50.",
   "Write each offer as marked price − discount = price paid. Ask: \"What does 10% refer to? Which price would you actually pay?\" Then ask one similar question: KES 100 less 20% against KES 90 less 10%.",
   "Pre/post D1 (two shops, 10% and 4%) and S1 test the same idea. This uses new prices and asks for the cheaper offer with its two prices.",
   "In this CFU the cheaper offer also has the smaller discount, so learners who use the percentage alone choose wrongly."),
 C(3, 'OBSERVE', "After pairs solve both E3 cases and test the doubling claim, before the Explain phase on recovering a rate.", "the Explain phase (rate = commission ÷ sales × 100%)",
   "Commission is the rate times the sales: 4% means 4/100 = 0.04, so 4% of KES 15 000 is KES 600.",
   "M5", "handles a percentage as an ordinary number",
   "On a KES 25 000 sale, an agent is paid at a rate of 4%. How should the class work out her pay?",
   ("0.04 × 25 000 = KES 1 000", "4% = 4/100 = 0.04, and 0.04 × 25 000 = 1 000."),
   [("0.4 × 25 000 = KES 10 000", "M5", "writes 4% as 0.4.", '"4 percent is 0.4" (M5).'),
    ("25 000 ÷ 4 = KES 6 250", "M5", "divides by the percentage number.", '"share the sales by 4" (M5).'),
    ("25 000 + 1 000 = KES 26 000", "M4", "adds the commission to the sales.", '"the agent gets it on top" (M4).')],
   "4% is 4 hundredths, so the commission is 0.04 × 25 000 = 1 000.",
   "Write 4% = 4/100 = 0.04 on the board. Ask: \"What is 1% of 25 000? Then 4%?\" Then ask one similar question: 3% of KES 20 000.",
   "Pre/post K1 (3% of 40 000) and K2 (which working gives the rate) test the same idea. This asks which working gives the commission, with new numbers.",
   ""),
 C(4, 'OBSERVE', "After pairs work E4 and annotate the numerator and the denominator, before the Explain phase on percentage profit as a comparison with money invested.", "the Explain phase (the amount at risk before the sale)",
   "Percentage profit compares the profit with the cost price, the money at risk before the sale.",
   "M2", "uses the selling price as the base",
   "Sandals cost Atieno KES 1 500; she gets KES 2 000 for them. Find the percentage profit she makes.",
   ("33⅓%, as 500 ÷ 1 500 × 100", "The profit 500 is compared with the cost 1 500."),
   [("25%, as 500 ÷ 2 000 × 100", "M2", "divides by the selling price.", '"divide by what she got" (M2).'),
    ("133⅓%, as 2 000 ÷ 1 500 × 100", "M2", "gives the selling price as a percentage of cost.", '"compare the two prices" (M2).'),
    ("500%, as the profit is KES 500", "calc", "writes the profit as a percentage.", '"500 shillings, so 500%" (calc).')],
   "the base is the cost price: 500 ÷ 1 500 = 1/3 = 33⅓%.",
   "Ask: \"What amount was at risk before the sale?\" Label the fraction profit/cost. Then ask one similar question: bought at KES 800, sold at KES 1 000.",
   "Pre/post P1 (cost 4 000, sold 5 000), P2 and S2 test the same base. This uses a non-whole percentage, a different case.",
   ""),
 C(5, 'EXPLAIN', "After pairs solve E5 and annotate KES/USD on each rate, during the Explain phase on why the customer pays more to buy the same USD amount, before the Driving Question Board step.", "the Driving Question Board step (the reverse-conversion question)",
   "Choose the rate by what the bureau does: when a customer sells dollars, the bureau buys them at its buying rate (the lower one).",
   "M6", "chooses the wrong rate",
   "A bureau buys USD at KES 128 and sells USD at KES 132. A visitor sells USD 10. Which working gives her shillings?",
   ("10 × 128 = KES 1 280", "The bureau is buying her dollars, so it uses its buying rate."),
   [("10 × 132 = KES 1 320", "M6", "uses the bureau's selling rate.", '"use the bigger rate" (M6).'),
    ("10 × 130 = KES 1 300, the middle rate", "M6", "averages the two rates.", '"in between is fair" (M6).'),
    ("128 ÷ 10 = KES 12.80", "M7", "divides the rate by the amount.", '"divide to change money" (M7).')],
   "the bureau buys her dollars at 128, so she gets 10 × 128 = 1 280.",
   "Act it out with two paper slips (USD, KES): one learner is the bureau, one the visitor. Ask: \"Is the bureau buying or selling dollars here?\" Then ask one similar question: a visitor buys USD 10.",
   "Pre/post X1 (sells USD 60 at 120/125) tests the same choice. This asks which working, with the lesson's own rates.",
   ""),
 C(6, 'OBSERVE', "After learners calculate both E6 conversions and check the units, before the Explain phase on the round-trip loss.", "the Explain phase (explaining the round-trip loss)",
   "Shillings to dollars divides by the KES-per-USD rate. After a round trip at two different rates, the customer gets back less than at the start.",
   "M9", "thinks a round trip returns the same amount",
   "Musa changes USD 20 to shillings at 125, then buys dollars back at 130. What does he get back?",
   ("Less than USD 20: 2 500 ÷ 130 is about 19.2", "20 × 125 = 2 500 KES; 2 500 ÷ 130 is about 19.2 dollars."),
   [("Exactly USD 20, as it is the same money", "M9", "thinks the round trip is free.", '"money in, same money out" (M9).'),
    ("More than USD 20, because 130 is bigger than 125", "M6", "thinks buying back at the higher rate gives more dollars.", '"a bigger rate, more money" (M6).'),
    ("About USD 325 000, as 2 500 × 130", "M7", "multiplies shillings by the rate.", '"times to change money" (M7).')],
   "dividing 2 500 KES by the higher rate 130 gives about 19.2 dollars, less than 20.",
   "Trace the trip with arrows: USD → KES (× 125), KES → USD (÷ 130). Ask: \"Which rate is bigger? Does dividing by it give back what you started with?\" Then ask one similar question: USD 10 at the same two rates.",
   "Pre/post X3 (USD 100 at 120/125) and S3 test the same idea. This is asked after the class has worked the E6 round trip, with new numbers.",
   "The CFU comes after the Observe phase, so learners answer with the lesson's evidence; it checks the idea the lesson's prediction raised."),
 C(7, 'EXPLAIN', "After learners complete E7 and annotate which items changed, during the Explain phase when they defend the revised total and reconcile to the income, before the Driving Question Board step.", "the Driving Question Board step (whether the driving question is answered)",
   "A budget changes only when the club's own income or costs change. A commission the shop pays its salesperson is not a club cost.",
   "M4", "counts a commission the employer pays as a cost of the club",
   "A shop pays its salesperson 5% commission on the club's KES 2 000 order. What does the club budget for?",
   ("KES 2 000, the order", "The shop pays the commission, so the club's cost is only the order."),
   [("KES 2 100, the order and the commission", "M4", "adds the shop's commission to the club's cost.", '"commission is extra" (M4).'),
    ("KES 1 900, the order less the commission", "M3", "treats the commission as a discount to the buyer.", '"the club saves it" (M3).'),
    ("KES 100, the commission only", "calc", "gives the commission instead of the cost.", '"just the 5%" (calc).')],
   "the club pays only for its order; the shop pays the salesperson.",
   "Ask: \"Who pays the salesperson? Does the club's money change because of it?\" Then ask one similar question about a delivery fee the club does pay.",
   "Pre/post B2 iii (a commission the shop pays) tests the same idea as True/False. This asks for the budgeted amount.",
   ""),
 C(8, 'OBSERVE', "After learners create the E8 cards and exchange them for checking, before the Explain phase on one correction and its consequence.", "the Explain phase (one correction and its consequence for a customer)",
   "A discount in shillings or per cent tells you little without the marked price: you need the price you pay for the same goods.",
   "M3", "compares discount amounts instead of prices",
   "Card 1: \"KES 300 off!\" Card 2: \"KES 100 off!\" What must you know to tell which deal is cheaper?",
   ("Each marked price, to find each price paid", "Price paid = marked price − discount; the cards show only the discount."),
   [("Nothing: KES 300 off is always the cheaper deal", "M3", "compares discount amounts.", '"more off is cheaper" (M3).'),
    ("The percentage only: the bigger percentage wins", "M1", "compares percentages without prices.", '"turn it into percent" (M1).'),
    ("The shop's name, to know if it is a good shop", "calc", "a reason unrelated to the price.", '"good shops are cheaper" (calc).')],
   "you need each marked price to find what you would pay.",
   "Write: marked price − discount = price paid, with the marked price blank. Ask: \"Can you fill it in from the card?\" Then ask one similar question about \"20% off\" cards.",
   "Pre/post D1 C and D2 A carry the same error (M3). This asks what is missing from an offer, the Lesson 8 task.",
   "Use invented cards only; no real trader is named (Lesson 8)."),
]
none = {9: "Independent application and reflection (the unit's summative task): individual work only, no shared checks; the task itself is the check."}
findings = [
 "8 CFUs for 9 lessons, one per 40-minute lesson (Lessons 1 to 8); Lesson 9 (independent task) has none.",
 coverage(cfus) + ".",
 "No calculator: every number can be worked by hand (Lesson 4 gives 33⅓%; Lesson 6 needs only 'about 19.2').",
 "Lessons 2, 6 and 8 CFUs check the idea each lesson's prediction raises; they come after the Observe phase (no CFU is in the Predict phase; P0 decision 2026-12-13).",
 "The unit's companion cards (E1 to E9) are not in generators/data; 'when' lines name them as the lesson does, but their contents were not checked. Lesson 5 uses the lesson's own rates (128 and 132, from the summary-table prompt).",
]
make(MOD, 'Essential Mathematics', 'Commercial Arithmetic 1', PP, none, cfus, findings)
f = H + f'substrands/{MOD}.json'; j = json.load(open(f))
j = {k: v for kv in [[(k, v)] + ([('unitId', UID)] if k == 'module' else []) for k, v in j.items() if k != 'unitId'] for k, v in kv}
json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False); open(f, 'a').write('\n')
py = sys.executable
subprocess.run([py, '-I', H + 'source/balance_answers.py', MOD], check=True)
subprocess.run([py, '-I', H + 'source/cfu_math_validate.py', MOD], check=False)
