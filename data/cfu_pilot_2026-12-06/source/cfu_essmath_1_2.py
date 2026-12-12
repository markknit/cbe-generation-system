"""CFU drafts for essmath_1_2 (Essential Mathematics, Indices, unit ARES-U-C1DF7840). Codes from prepost_v3_essmath_1_2_codes.json.
40-minute rule (Mark, 2026-12-09): at most ONE CFU per 40-minute lesson. Every lesson here is 40 minutes.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/cfu_essmath_1_2.py
then: balance_answers.py essmath_1_2 and cfu_math_validate.py essmath_1_2 (the builder runs both)."""
import sys, json, subprocess
sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson_math import make, H
from cfu_math_common import coverage
from cfu_common_v2 import C

MOD, UID = 'essmath_1_2', 'ARES-U-C1DF7840'
PP = 'Essential_Mathematics_Indices_v3'
cfus = [
 C(1, 'EXPLAIN', "After the class contrasts repeated multiplication with base × index, before the Driving Question Board step.", "the Driving Question Board step",
   "A power counts repeated factors: 5 × 5 × 5 is three factors of 5, written 5³, and its value is 125, not 5 × 3.",
   "M1", "reads a power as base × index, or swaps the base and the index",
   "Amina writes 5 × 5 × 5 as one power. Which power is it, and what is its value?",
   ("5³, and its value is 125.", "Three factors of 5: 5 × 5 = 25, 25 × 5 = 125."),
   [("5³, and its value is 15.", "M1", "reads 5³ as 5 × 3.", '"five times three" (M1).'),
    ("3⁵, and its value is 243.", "M1", "swaps the base and the index.", '"three fives, so 3 to the 5" (M1).'),
    ("5³, and its value is 8.", "calc", "adds the base and the index, an operation unrelated to the idea.", '"5 and 3 make 8" (calc).')],
   "there are three 5s multiplied, so it is 5³ = 5 × 5 × 5 = 125.",
   "Write 4 × 4 × 4 = 4³ under the lesson's exit line. Ask: \"How many 4s are multiplied? Is that the same as 4 × 3?\" Then ask one similar question about 2 × 2 × 2 × 2.",
   "Pre/post items N1 (−3⁴), T1 iv (4³ = 12) and S2 use a power's meaning. This asks learners to write repeated factors as one power and give its value, with a new base (5).",
   "Lesson 1's exit asks why 4 × 4 × 4 is 4³, not 4 × 3; this CFU checks the same idea just before the Driving Question Board."),
 C(2, 'OBSERVE', "After groups solve the IX2 examples and test the false claims A to C, before the class generalises m + n in the Explain phase.", "generalising the product law (m + n) in the Explain phase",
   "Written out, 3⁴ × 3² is four 3s and then two more 3s: six factors of 3, so 3⁶. The base stays 3 and the indices add.",
   "M3", "multiplies the indices in a product (or uses another wrong operation on them)",
   "Written out in full, how many factors of 3 are in 3⁴ × 3², and which single power is it?",
   ("Six factors of 3, so it is 3⁶.", "Four 3s and two more 3s make six 3s."),
   [("Eight factors of 3, so it is 3⁸.", "M3", "multiplies the indices, 4 × 2.", '"4 times 2 is 8" (M3).'),
    ("Six factors of 9, so it is 9⁶.", "M4", "multiplies the bases as well.", '"3 times 3 is 9" (M4).'),
    ("Two factors of 3, so it is 3².", "M3", "subtracts the indices in a product.", '"4 take away 2" (M3).')],
   "four 3s and then two more 3s is six 3s, so 3⁶.",
   "Write 3 × 3 × 3 × 3 and 3 × 3 side by side and join them. Ask: \"How many 3s are there now? Did the base change?\" Then ask one similar question about 2⁵ × 2².",
   "Pre/post items P1 (7² × 7⁵ as one power) and S1 test the product law. This asks learners to count written-out factors of 3⁴ × 3², the lesson's factor-string method, with new numbers.",
   ""),
 C(3, 'EXPLAIN', "After groups expand and cancel the three IX3 quotients, during the Explain phase when the class states m − n, before the Driving Question Board step.", "the Driving Question Board step (the equal-index question)",
   "In 5⁶ ÷ 5², two of the six 5s on top cancel with the two 5s below, so four 5s are left: 5⁴. The indices subtract.",
   "M3", "divides (or adds) the indices in a quotient instead of subtracting",
   "In 5⁶ ÷ 5², the factors are written out and cancelled. How many 5s are left?",
   ("Four 5s are left, so the answer is 5⁴.", "Six 5s over two 5s: two cancel, four are left."),
   [("Three 5s are left, so the answer is 5³.", "M3", "divides the indices, 6 ÷ 2.", '"6 divided by 2 is 3" (M3).'),
    ("Eight 5s are left, so the answer is 5⁸.", "M3", "adds the indices.", '"6 and 2 make 8" (M3).'),
    ("Four 1s are left, so the answer is 1⁴.", "M4", "divides the bases as well, 5 ÷ 5 = 1.", '"5 over 5 is 1" (M4).')],
   "two 5s cancel from the six on top, so four 5s are left.",
   "Write the six 5s over the two 5s and cross out pairs. Ask: \"How many 5s are left on top? What happened to the indices?\" Then check by multiplying back: 5⁴ × 5² = 5⁶. Ask one similar question about 2⁷ ÷ 2³.",
   "Pre/post item P2 asks which working gives 6⁹ ÷ 6³. This asks learners to count the factors left after cancelling in 5⁶ ÷ 5², the lesson's own method, with new numbers.",
   "Lesson 3's exit justifies 5⁴ ÷ 5² = 25; this CFU uses 5⁶ ÷ 5² so the exit stays fresh."),
 C(4, 'EXPLAIN', "After groups solve IX4 with expanded groups, during the Explain phase when the class contrasts m × n with m + n, before the Driving Question Board step.", "the Driving Question Board step (sorting examples by operation)",
   "(2³)² means two groups of 2³: two groups of three 2s is six 2s, so 2⁶. The indices multiply.",
   "M7", "adds the indices in a power of a power",
   "(2³)² means two groups of 2³. How many factors of 2 is that, and which single power is it?",
   ("Six factors of 2, so it is 2⁶.", "Two groups of three 2s make six 2s."),
   [("Five factors of 2, so it is 2⁵.", "M7", "adds the indices, 3 + 2.", '"3 and 2 make 5" (M7).'),
    ("Nine factors of 2, so it is 2⁹.", "calc", "works out 3², an operation unrelated to the idea.", '"3 squared is 9" (calc).'),
    ("Six factors of 4, so it is 4⁶.", "M4", "changes the base as well.", '"2 times 2 is 4" (M4).')],
   "two groups of three 2s is six 2s, so 2⁶.",
   "Draw two boxes, each holding 2 × 2 × 2. Ask: \"How many groups? How many 2s in each? How many 2s in all?\" Then ask one similar question about (3²)³.",
   "Pre/post items P3 ((5²)³), T1 ii ((2⁴)² = 2⁸) and W1, W2 ((3⁴)²) test the same law. This asks learners to count groups of factors, the lesson's grouping diagram, with new numbers; the teacher may judge it close to T1 ii.",
   ""),
 C(5, 'OBSERVE', "After learners complete IX5 by ordinary division and by index subtraction, before the Explain phase states the zero-index rule.", "the Explain phase (the zero-index rule and its domain)",
   "7³ ÷ 7³ is 1, because any non-zero number divided by itself is 1. By the quotient law it is also 7⁰, so 7⁰ = 1.",
   "M8", "thinks a zero index gives 0 or leaves the base",
   "Using 7³ ÷ 7³ two ways, what must 7⁰ be?",
   ("1, because a non-zero number divided by itself is 1.", "7³ ÷ 7³ = 343 ÷ 343 = 1, and also 7³⁻³ = 7⁰."),
   [("0, because the index is 0.", "M8", "reads a zero index as making the value 0.", '"power zero means zero" (M8).'),
    ("7, because a zero index leaves the base 7 as it was before.", "M8", "thinks a zero index leaves the base.", '"the 7 stays" (M8).'),
    ("343, because 7³ = 343.", "calc", "works out one power and stops, an unrelated step.", '"seven cubed" (calc).')],
   "7³ ÷ 7³ is 1, and the quotient law gives 7⁰, so 7⁰ = 1.",
   "Write 343 ÷ 343 = 1 and 7³ ÷ 7³ = 7³⁻³ = 7⁰ on one line. Ask: \"Both are the same division. So what is 7⁰?\" Then ask one similar question about 9⁰ using 9² ÷ 9².",
   "Pre/post items P4 (4⁰ × 4²), T1 iii (0⁴ = 0) and S3 (zero index, Always) test the zero index. This asks why 7⁰ = 1 from the lesson's two-way division, a different facet (the reason).",
   "Lesson 5 says this unit assigns no value to 0⁰; this CFU uses 7, a non-zero base."),
 C(6, 'OBSERVE', "After learners complete the IX6 count models and rounded reports, before the Explain phase on the stage formula.", "the Explain phase (why the starting 3 stays in the stage formula)",
   "Stage 0 has 3 dots and each stage triples them, so stage n has 3 × 3ⁿ dots. Stage 4 has 3 × 3⁴ = 3⁵ = 243 dots.",
   "M9", "uses the wrong operation for a counting situation (drops or adds a factor)",
   "Stage 0 of a pattern has 3 dots. Each stage triples the dots: 9, 27, 81, … How many dots are at stage 4?",
   ("243, which is 3 × 3⁴.", "Stage 1 = 9, stage 2 = 27, stage 3 = 81, stage 4 = 243."),
   [("81, which is 3⁴.", "M9", "drops the starting 3 (uses 3ⁿ for stage n).", '"stage 4 is 3 to the 4" (M9).'),
    ("12, which is 3 × 4.", "M1", "reads the power as base × index.", '"3 times 4" (M1).'),
    ("15, which is 3 + 3 × 4.", "M9", "adds 3 at each stage instead of multiplying.", '"add three each time" (M9).')],
   "each stage multiplies by 3: 3, 9, 27, 81, 243, so stage 4 has 3 × 3⁴ = 243.",
   "Write the stages in a table: stage 0, 3; stage 1, 9; stage 2, 27; stage 3, 81. Ask: \"What do we multiply by each time? What is stage 0 when n = 0 in 3 × 3ⁿ?\" Then ask one similar question about a pattern that starts with 2 and doubles.",
   "Pre/post items A1 (sweets in packets and boxes), A2 (two stacks) and A3 (nearest thousand) use counting models. This asks about the lesson's stage pattern (3 × 3ⁿ), which no pre/post line uses.",
   "Lesson 6 says all population data are fictional and the stage pattern is stipulated; the CFU keeps the pattern as given."),
 C(7, 'OBSERVE', "After groups build the four-law sheet and audit the store model, before the Explain phase where each learner defends one derivation.", "the Explain phase (defending one derivation)",
   "The four laws for one base a: aᵐ × aⁿ = aᵐ⁺ⁿ, aᵐ ÷ aⁿ = aᵐ⁻ⁿ, (aᵐ)ⁿ = aᵐⁿ, a⁰ = 1 (a not 0).",
   "M3", "uses the wrong operation on the indices (multiplies in a product, divides in a quotient)",
   "Juma’s four-law sheet has one law written correctly. Which one?",
   ("(a³)² = a⁶", "Two groups of three factors of a: 3 × 2 = 6."),
   [("a³ × a² = a⁶", "M3", "multiplies the indices in a product.", '"3 times 2" (M3).'),
    ("a⁶ ÷ a² = a³", "M3", "divides the indices in a quotient.", '"6 divided by 2" (M3).'),
    ("a⁰ = 0", "M8", "thinks a zero index gives 0.", '"power zero is zero" (M8).')],
   "(a³)² is two groups of three a's, six in all, so a⁶; the others should be a⁵, a⁴ and 1.",
   "Put the four statements on the board. For each, ask: \"Is this a product, a quotient or a power of a power? Write it out with a = 2 and count.\" Then ask learners to correct the three wrong lines.",
   "Pre/post items P1 to P4 and T1 test the laws with numbers. This asks learners to audit the general laws on a sheet with the letter a, the Lesson 7 task, which no pre/post line does.",
   "Check that Essential learners use the letter a in the Lesson 7 sheet (the unit content writes the laws with a, m and n)."),
]
none = {8: "Independent index-model audit (the unit's summative task): individual work only, no shared checks; the task itself is the check."}
findings = [
 "7 CFUs for 8 lessons, one per 40-minute lesson (Lessons 1 to 7); Lesson 8 (independent audit) has none.",
 coverage(cfus) + ". M2 (minus sign) and M6 (prime factors) have no CFU as main code or option; both are taught in Lesson 1, whose CFU checks the meaning of a power (M1, the lesson's exit idea). M5 (adding powers) is tested by pre/post P5 only.",
 "No calculator or table is needed; the largest value is 343 (7³) and 243 (3⁵).",
 "Lesson 4's CFU uses (2³)², close in form to pre/post T1 ii ((2⁴)² = 2⁸); the numbers and the question type differ (count groups, not true or false). Teachers may prefer (3²)³.",
 "Lesson 7 uses the letter a (algebraic form of the laws). If Essential teachers keep the sheet numeric, replace a by 2.",
]
make(MOD, 'Essential Mathematics', 'Indices', PP, none, cfus, findings)
# stamp the permanent unitId (as regen_placement_plan.py does), right after 'module'
f = H + f'substrands/{MOD}.json'; j = json.load(open(f))
j = {k: v for kv in [[(k, v)] + ([('unitId', UID)] if k == 'module' else []) for k, v in j.items() if k != 'unitId'] for k, v in kv}
json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False); open(f, 'a').write('\n')
py = sys.executable
subprocess.run([py, '-I', H + 'source/balance_answers.py', MOD], check=True)
subprocess.run([py, '-I', H + 'source/cfu_math_validate.py', MOD], check=False)
