"""CFU drafts for essmath_1_1 (Essential Mathematics, Real Numbers, unit ARES-U-K9X64NKT). Codes from prepost_v3_essmath_1_1_codes.json.
40-minute rule (Mark, 2026-12-09): at most ONE CFU per 40-minute lesson. Every lesson here is 40 minutes.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/cfu_essmath_1_1.py
then: balance_answers.py essmath_1_1 and cfu_math_validate.py essmath_1_1 (the builder runs both)."""
import sys, json, subprocess
sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson_math import make, H
from cfu_math_common import coverage
from cfu_common_v2 import C

MOD, UID = 'essmath_1_1', 'ARES-U-K9X64NKT'
PP = 'Essential_Mathematics_Real_Numbers_v3'
cfus = [
 C(1, 'OBSERVE', "After learners complete RN1 and compare fraction forms in pairs, before the Explain phase on why 0 is rational and √9 is an integer.", "the Explain phase (0, √9 and √2)",
   "A number is rational if it can be written as a fraction of two integers (bottom not 0). √16 = 4/1 is rational; √3 cannot be written so, so it is irrational.",
   "M1", "decides a number's class by how it looks",
   "Which of these numbers is irrational: √16, 0, −7 or √3?",
   ("√3: it is not a fraction of two integers.", "√16 = 4, 0 = 0/1 and −7 = −7/1 are rational; √3 is not."),
   [("√16, because every square root is irrational.", "M1", "thinks every root is irrational.", '"it has a root sign" (M1).'),
    ("0, because it is neither positive nor negative.", "M1", "thinks 0 is not rational.", '"0 is not a proper number" (M1).'),
    ("−7, because negative numbers are not rational.", "M1", "thinks negatives are not rational.", '"rational numbers are positive" (M1).')],
   "√16 = 4, 0 = 0/1 and −7 = −7/1 can be written as fractions; √3 cannot.",
   "Ask each learner to write each number as a fraction of two integers if they can. Ask: \"Which one will not go into a fraction?\" Then ask one similar question about √25, 1/2, −3 and √7.",
   "Pre/post items C1 (a list of rational numbers), C2 and S1 classify numbers. This asks for the one irrational number in a new set.",
   ""),
 C(2, 'EXPLAIN', "After learners correct the RN2 claims and bracket √2, during the Explain phase when they compare 1.411 and 1.414, before the Driving Question Board step.", "the Driving Question Board step (which claims need exact notation)",
   "Different exact numbers can round to the same display, so a rounded display does not tell you the exact number.",
   "M2", "thinks a rounded display is the exact value",
   "1.411 and 1.414 both show as 1.41 when rounded. Does a display of 1.41 tell you which number it was?",
   ("No: rounding drops digits, so both show 1.41.", "Information is lost when a number is rounded."),
   [("Yes: 1.41 is exactly the number that was entered.", "M2", "takes the display as exact.", '"the screen shows the number" (M2).'),
    ("Yes: it must be √2, because √2 is exactly 1.41.", "M2", "thinks √2 equals its rounded value.", '"√2 is 1.41" (M2).'),
    ("No: 1.411 rounds to 1.42, so it was 1.414.", "calc", "rounds wrongly, a slip unrelated to the idea.", '"round up the 1" (calc).')],
   "both numbers round to 1.41, so the display cannot tell them apart.",
   "Write 1.411 → 1.41 and 1.414 → 1.41 on the board. Ask: \"What was lost when we rounded? Can we get it back from 1.41?\" Then ask one similar question about π and 3.14.",
   "Pre/post items C2 iii (π is exactly 3.14) and W1, W2 (1/3 on a screen) test exact against rounded. This uses the Lesson 2 pair 1.411 and 1.414, which no pre/post line uses.",
   ""),
 C(3, 'OBSERVE', "After learners solve RN3 (a) to (d) and analyse the two worked-error claims, before the Explain phase on common denominators and signs.", "the Explain phase (common denominators, signs and division by zero)",
   "To add fractions, write them with a common denominator first, then add the tops: 3/5 + 1/3 = 9/15 + 5/15 = 14/15.",
   "M3", "adds the tops and the bottoms separately",
   "Baraka writes 3/5 + 1/3 = 4/8. What is the correct sum?",
   ("14/15, using fifteenths: 9/15 + 5/15", "A common denominator of 15 lets the tops be added."),
   [("4/8, as the tops and bottoms are added", "M3", "adds tops and bottoms separately.", '"3 + 1 over 5 + 3" (M3).'),
    ("4/15, as the bottoms are multiplied", "M3", "uses a common denominator without changing the tops.", '"15 at the bottom, 3 + 1 on top" (M3).'),
    ("3/15, as the tops are multiplied", "calc", "multiplies, an operation unrelated to the idea.", '"times across" (calc).')],
   "both fractions must be in fifteenths before the tops are added: 9/15 + 5/15 = 14/15.",
   "Ask learners to estimate first: \"3/5 is more than a half. Can the answer be 4/8, which is only a half?\" Then rewrite both fractions in fifteenths and ask one similar question about 1/2 + 1/3.",
   "Pre/post item O1 (2/3 + 1/4) tests the same error. This asks learners to correct a worked error, the RN3 task type, with new numbers.",
   "The lesson's exit uses 3/4 + 1/2; this CFU uses 3/5 + 1/3 so the exit stays fresh."),
 C(4, 'EXPLAIN', "After learners solve RN4 A to D and compare entries, during the Explain phase when they test the rule \"multiplication before division\", before the Driving Question Board step.", "the Driving Question Board step (open key-sequence questions)",
   "Division and multiplication have equal priority: work from left to right. 20 ÷ 5 × 2 = 4 × 2 = 8.",
   "M5", "always multiplies before dividing",
   "Why is 20 ÷ 5 × 2 equal to 8 and not 2?",
   ("÷ and × have equal priority, so we work left to right.", "20 ÷ 5 = 4, then 4 × 2 = 8."),
   [("It is 2, because multiplication always comes before division.", "M5", "always multiplies first.", '"BODMAS: D after M" (M5).'),
    ("It is 8 because × is always done last in any sum.", "M5", "uses a fixed order for × and ÷ instead of left to right.", '"times goes last" (M5).'),
    ("It is 8 because 20 − 5 × 2 = 10 and 10 − 2 = 8.", "calc", "uses an operation unrelated to the expression.", '"take away" (calc).')],
   "÷ and × have the same priority, so work left to right: 4 × 2 = 8.",
   "Write 20 ÷ 5 × 2 and 20 ÷ (5 × 2) side by side. Ask: \"Which one means divide by 10? Which does the first one ask for?\" Then ask one similar question about 18 ÷ 3 × 2.",
   "Pre/post item O3 (24 ÷ 6 × 2) asks for the value. This asks for the reason, a different facet.",
   ""),
 C(5, 'OBSERVE', "After learners complete RN5 with key sequences and exact values, before the Explain phase on rounded products and zero.", "the Explain phase (rounded products and why 0 has no reciprocal)",
   "The reciprocal of x (not 0) is the number that multiplies with x to give 1. The reciprocal of −0.25 is −4.",
   "M7", "changes the sign of the reciprocal",
   "What is the reciprocal of −0.25, and how can you check it?",
   ("−4, since −0.25 × −4 = 1.", "−0.25 = −1/4, and its reciprocal is −4/1 = −4."),
   [("4, since a reciprocal is always positive.", "M7", "drops the sign.", '"reciprocals are positive" (M7).'),
    ("0.25, found by changing the sign.", "M7", "treats the reciprocal as the opposite number.", '"flip the sign" (M7).'),
    ("−0.52, found by reversing the digits.", "calc", "reverses digits, an operation unrelated to the idea.", '"turn it round" (calc).')],
   "−0.25 = −1/4, so its reciprocal is −4, and −0.25 × −4 = 1.",
   "Write −0.25 = −1/4. Ask: \"What do we multiply −1/4 by to get 1? Does the sign stay?\" Then ask one similar question about −0.5.",
   "Pre/post items P1 (reciprocal of −2/5), P2 and S2 test reciprocals. This uses a negative decimal and asks for the check, the Lesson 5 prediction.",
   ""),
 C(6, 'PREDICT', "During the Predict phase, when learners represent \"used\" and \"added\" for the tank before any numbers are worked, before RN6.", "the Observe phase (the four RN6 models)",
   "Water used is subtracted and water added is added: amount now = start − used + added.",
   "M8", "builds a model that does not match the situation",
   "A tank holds 40 L. Then 12.5 L is used and 7.5 L is added. Which expression gives the amount now?",
   ("40 − 12.5 + 7.5", "Used is subtracted and added is added: 35 L."),
   [("40 + 12.5 + 7.5", "M8", "adds every number.", '"add them all" (M8).'),
    ("40 − 12.5 − 7.5", "M8", "treats water added as water used.", '"both are changes, so take away" (M8).'),
    ("7.5 − 12.5, the change", "M8", "gives the change, not the amount now.", '"it went down by 5" (M8).')],
   "used means subtract and added means add: 40 − 12.5 + 7.5 = 35 L.",
   "Draw the tank with arrows: one out (12.5 L), one in (7.5 L). Ask: \"Which arrow makes the water go down? Is the tank fuller or emptier than at the start?\" Then ask one similar question about a phone credit balance.",
   "Pre/post item A1 (water drunk and added) tests the same model with fractions. This asks for the expression before any calculation, the Lesson 6 prediction.",
   ""),
 C(7, 'OBSERVE', "After learners solve RN7 and critique the erroneous result in pairs, before the Explain phase where they defend the corrected promise.", "the Explain phase (the reverse volume check)",
   "To find how many cups of 1/4 L fit in 2 L, divide: 2 ÷ 1/4 = 2 × 4 = 8 cups.",
   "M8", "multiplies when the situation divides",
   "A poster says 2 L of juice fills 2 × 1/4 = 1/2 a cup, with cups of 1/4 L. What is the error?",
   ("It should divide: 2 ÷ 1/4 = 8 cups.", "How many quarter litres are in 2 L? Eight."),
   [("There is no error: half a cup is right.", "M8", "accepts multiplication for a sharing question.", '"of means times" (M8).'),
    ("It should add: 2 + 1/4 = 2¼ cups.", "M8", "adds the numbers.", '"put them together" (M8).'),
    ("It should divide the other way: 1/4 ÷ 2 = 1/8 cup.", "M8", "divides the wrong number by the other.", '"small over big" (M8).')],
   "the question asks how many 1/4 L cups fit in 2 L, which is 2 ÷ 1/4 = 8; check 8 × 1/4 = 2 L.",
   "Ask: \"How many quarter litres make 1 litre? How many make 2 litres?\" Then check backwards: 8 × 1/4 = 2. Ask one similar question about 3 L and cups of 1/2 L.",
   "Pre/post item A3 (full cups after a reserve) tests division by a fraction in context. This asks learners to find the error in a poster, the RN7 task type, with no reserve.",
   ""),
]
none = {8: "Independent numerical decision task (the unit's summative task): individual work only, no shared checks; the task itself is the check."}
findings = [
 "7 CFUs for 8 lessons, one per 40-minute lesson (Lessons 1 to 7); Lesson 8 (independent task) has none.",
 coverage(cfus) + ". M4 (signs) and M9 (−4²) have no CFU; they are taught in Lessons 3 and 4, whose CFUs check common denominators (M3, the lesson's exit idea) and left-to-right order (M5).",
 "No calculator is needed for any CFU; the Lesson 5 CFU asks for an exact reciprocal and its product check.",
 "Lesson 6's CFU is in the Predict phase because the lesson's prediction (more or less water?) is the model check.",
 "The unit's companion cards (RN1 to RN8) are not in generators/data; 'when' lines name them as the lesson does, but their contents were not checked.",
]
make(MOD, 'Essential Mathematics', 'Real Numbers', PP, none, cfus, findings)
f = H + f'substrands/{MOD}.json'; j = json.load(open(f))
j = {k: v for kv in [[(k, v)] + ([('unitId', UID)] if k == 'module' else []) for k, v in j.items() if k != 'unitId'] for k, v in kv}
json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False); open(f, 'a').write('\n')
py = sys.executable
subprocess.run([py, '-I', H + 'source/balance_answers.py', MOD], check=True)
subprocess.run([py, '-I', H + 'source/cfu_math_validate.py', MOD], check=False)
