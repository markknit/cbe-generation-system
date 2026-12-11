"""CFU drafts for essmath_1_3 (Essential Mathematics, Quadratic Equations I, unit ARES-U-BRYNC4W6). Codes from prepost_v3_essmath_1_3_codes.json.
40-minute rule (Mark, 2026-12-09): at most ONE CFU per 40-minute lesson. Every lesson here is 40 minutes.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/cfu_essmath_1_3.py
then: balance_answers.py essmath_1_3 and cfu_math_validate.py essmath_1_3 (the builder runs both)."""
import sys, json, subprocess
sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson_math import make, H
from cfu_math_common import coverage
from cfu_common_v2 import C

MOD, UID = 'essmath_1_3', 'ARES-U-BRYNC4W6'
PP = 'Essential_Mathematics_Quadratic_Equations_I_v3'
cfus = [
 C(1, 'OBSERVE', "After learners draw and complete QE1 and compare with a partner, before the Explain phase on why the area is quadratic and the perimeter linear.", "the Explain phase (area is a product, perimeter is a sum)",
   "A perimeter adds the lengths of the sides (a linear expression); an area multiplies two lengths (a quadratic expression).",
   "M1", "mixes up area and perimeter",
   "A photo is y cm wide and (y + 2) cm tall. Which expression gives its perimeter?",
   ("4y + 4", "y + (y + 2) + y + (y + 2) = 4y + 4."),
   [("y² + 2y", "M1", "gives the area for the perimeter.", '"multiply the sides" (M1).'),
    ("2y + 2", "calc", "adds only two sides, a slip.", '"width plus height" (calc).'),
    ("y² + 2", "M2", "multiplies only the first term.", '"y times y, then the 2" (M2).')],
   "the perimeter goes all round: y + (y + 2) + y + (y + 2) = 4y + 4.",
   "Draw the photo, label the four sides, and trace round it with a finger. Ask: \"Are we going round the edge or covering the inside? Which needs adding?\" Then ask one similar question about its area.",
   "Pre/post items F1 (chairs in rows) and F2 (a garden's area) ask for products. This asks for a perimeter, the linear case the lesson contrasts with the area.",
   ""),
 C(2, 'EXPLAIN', "After learners complete both QE2 models, during the Explain phase on subtracting the known total from both sides, before the Driving Question Board step.", "the Driving Question Board step (how a product might reveal a missing side)",
   "To write an equation in zero form, expand and then subtract the known total from both sides: x(x − 2) = 35 becomes x² − 2x − 35 = 0.",
   "M4", "gets the sign wrong when a term moves",
   "Amina writes x(x − 2) = 35. Which zero form is equivalent?",
   ("x² − 2x − 35 = 0", "Expand to x² − 2x, then subtract 35 from both sides."),
   [("x² − 2x + 35 = 0", "M4", "makes −35 into +35 when moving it.", '"just bring it over" (M4).'),
    ("x² − 2 − 35 = 0", "M2", "expands only the first term.", '"x times x, then take 2" (M2).'),
    ("x² − 2x = 0", "M7", "sets the product to 0 before using the total.", '"equations equal zero" (M7).')],
   "subtracting 35 from both sides keeps the equation true and gives x² − 2x − 35 = 0.",
   "Write x² − 2x = 35 and ask: \"What do we do to both sides to make the right side 0?\" Then check with x = 7: 49 − 14 − 35 = 0. Ask one similar question about x(x + 1) = 30.",
   "Pre/post item F2 asks which equation models a garden. This asks only for the zero form of a given equation, the step the lesson explains.",
   ""),
 C(3, 'OBSERVE', "After learners expand the three QE3 products and factor the two new expressions, before the Explain phase on common factors and a² − b².", "the Explain phase (common factors and a² − b² = (a − b)(a + b))",
   "Only a difference of two squares, a² − b², factorises as (a − b)(a + b). A sum of squares such as x² + 49 does not.",
   "M5", "factorises a sum of squares as if it were a difference",
   "Which of these can be factorised as a difference of two squares?",
   ("25m² − 1", "(5m)² − 1² = (5m − 1)(5m + 1)."),
   [("25m² + 1", "M5", "treats a sum of squares as a difference.", '"two squares, so it works" (M5).'),
    ("x² + 49", "M5", "treats a sum of squares as a difference.", '"49 is 7 squared" (M5).'),
    ("25m − 1", "calc", "misses that 25m is not a square.", '"25 is a square" (calc).')],
   "only 25m² − 1 is a square minus a square: (5m − 1)(5m + 1).",
   "Expand (5m − 1)(5m + 1) and (x + 7)(x − 7) on the board. Ask: \"What sign is between the squares each time? Can any product of this kind give a plus?\" Then ask one similar question about 16 − y².",
   "Pre/post items K1 (factorise 4p² − 49), F3 ii (x² + 16) and S2 use the same rule. This asks learners to pick which expression fits it, a different facet.",
   ""),
 C(4, 'EXPLAIN', "After learners factor the three QE4 expressions, during the Explain phase on the sum and product rule, before the Driving Question Board step.", "the Driving Question Board step (what changes with a leading coefficient 2 or 3)",
   "In (x + p)(x + q), p × q is the last number and p + q is the middle coefficient. Both must match.",
   "M3", "chooses a pair with the right product but the wrong sum",
   "Why does (x + 12)(x + 1) not factorise x² + 7x + 12?",
   ("It gives 13x, not 7x, in the middle.", "12 + 1 = 13; the pair must add to 7 (3 and 4)."),
   [("It does: 12 × 1 = 12, so it is right.", "M3", "checks only the product.", '"the last number works" (M3).'),
    ("It does, as long as both signs are negative.", "M4", "thinks changing the signs fixes it.", '"make them minus" (M4).'),
    ("The x² term would come out as 12x².", "calc", "expands wrongly, a slip.", '"12 times x squared" (calc).')],
   "the product is right but the sum is 13, not 7; 3 and 4 give both.",
   "Expand (x + 12)(x + 1) in full on the board. Ask: \"Which term is wrong? Which pair multiplies to 12 AND adds to 7?\" Then ask one similar question about x² + 8x + 12.",
   "Pre/post items K2 (x² − x − 20) and K3 (which working for x² + 9x + 18) test sum and product. This asks why a product-only pair fails, with a new pair.",
   "The lesson's exit uses 6 and 2; this CFU uses 12 and 1 so the exit stays fresh."),
 C(5, 'OBSERVE', "After learners split and group both QE5 expressions and multiply back, before the Explain phase on the sum 7, product 6 choice.", "the Explain phase (why the split pair multiplies to a × c)",
   "To factorise ax² + bx + c by splitting, find two numbers that add to b and multiply to a × c.",
   "M6", "matches only the first and last terms",
   "To factorise 2x² + 7x + 6 by splitting 7x, the two parts must multiply to what?",
   ("12, which is 2 × 6.", "3 × 4 = 12 and 3 + 4 = 7: 2x² + 3x + 4x + 6."),
   [("6, the last number.", "M6", "ignores the leading coefficient.", '"same as before, the last number" (M6).'),
    ("7, the middle number.", "M3", "mixes up the sum and the product.", '"they must make 7" (M3).'),
    ("2, the first number.", "M6", "uses only the leading coefficient.", '"the number in front of x²" (M6).')],
   "the pair must multiply to a × c = 12 and add to 7, so 3 and 4.",
   "Write 2x² + 3x + 4x + 6 and group it: x(2x + 3) + 2(2x + 3). Ask: \"Why did 3 and 4 work? What do they multiply to?\" Then ask one similar question about 3x² + 5x + 2.",
   "Pre/post item K4 (factorise 3x² + 7x + 2) tests the result. This asks for the a × c step, a different facet.",
   ""),
 C(6, 'OBSERVE', "After learners solve the four QE6 equations and substitute the roots, before the Explain phase on the zero-product condition.", "the Explain phase (the zero-product rule and the lost root)",
   "If (x + 4)(3x − 2) = 0, then x + 4 = 0 or 3x − 2 = 0, so x = −4 or x = 2/3.",
   "M4", "gets the sign of a root wrong",
   "Which value is a root of (x + 4)(3x − 2) = 0?",
   ("x = 2/3", "3x − 2 = 0 gives 3x = 2, so x = 2/3."),
   [("x = −2/3", "M4", "takes the wrong sign.", '"the root is the number in the bracket" (M4).'),
    ("x = 4", "M4", "takes the wrong sign for x + 4 = 0.", '"plus 4, so 4" (M4).'),
    ("x = 2", "calc", "forgets to divide by 3.", '"take the 2 over" (calc).')],
   "3x − 2 = 0 gives x = 2/3; check: 3(2/3) − 2 = 0.",
   "Write the two branches: x + 4 = 0 and 3x − 2 = 0. Ask: \"What value of x makes each bracket 0? Substitute to check.\" Then ask one similar question about (3x − 2)(x + 5) = 0.",
   "Pre/post items E1 to E3 ask for full solution sets. This asks for one root of a non-unit factor, the QE6 case, which no pre/post line uses.",
   ""),
 C(7, 'OBSERVE', "After learners solve both QE7 models and test every root, before the Explain phase on why negative roots fail the context.", "the Explain phase (rejecting a root for a stated reason)",
   "Both roots satisfy the equation, but a count of rows must be a positive whole number, so the negative root is rejected.",
   "M9", "keeps a root the situation rules out",
   "A display has n rows of (n + 1) cans, 56 cans in all: (n + 8)(n − 7) = 0. How many rows are there?",
   ("7 rows of 8 cans", "n = 7 or n = −8; a count cannot be negative, so n = 7."),
   [("−8 rows", "M9", "keeps the negative root.", '"it solves the equation" (M9).'),
    ("7 or −8 rows", "M9", "keeps both roots as answers.", '"both work in the equation" (M9).'),
    ("8 rows of 9 cans", "M4", "takes the wrong sign for n + 8 = 0.", '"8 from the bracket" (M4).')],
   "n = 7 or n = −8, and a number of rows must be positive, so 7 rows of 8 cans (7 × 8 = 56).",
   "Write both roots, then ask: \"Does each make the equation true? Can you set out −8 rows?\" Check 7 × 8 = 56. Then ask one similar question about a garden x m wide.",
   "Pre/post items A1 (a plot's width) and W1, W2 (a sign) test rejecting a root. This uses a row count, the second QE7 context.",
   ""),
 C(8, 'OBSERVE', "After learners audit the four QE8 claims, before the Explain phase where each names the failed operation.", "the Explain phase (naming the check that failed)",
   "Expanding checks a factorisation or a square: (x + 3)² = (x + 3)(x + 3) = x² + 6x + 9, so the claim x² + 9 is missing 6x.",
   "M2", "expands a product only partly",
   "A claim says (x + 3)² = x² + 9. Which check shows the claim is wrong?",
   ("Expanding (x + 3)(x + 3) gives x² + 6x + 9.", "The middle term 6x is missing from the claim."),
   [("It is right: square each term inside the bracket.", "M2", "squares each term separately.", '"square the x, square the 3" (M2).'),
    ("It should be x² + 3x + 9, with one 3x in the middle.", "M2", "multiplies out only part of the product.", '"x times 3 once" (M2).'),
    ("Put x = 0: both sides give 9, so it is right.", "calc", "uses a test value that cannot show the error.", '"it worked for 0" (calc).')],
   "(x + 3)(x + 3) = x² + 3x + 3x + 9 = x² + 6x + 9, so the claim is missing 6x.",
   "Draw a square of side (x + 3) split into four parts: x², 3x, 3x and 9. Ask: \"Which parts did the claim forget?\" Then test x = 1: 16 against 10. Ask one similar question about (x − 2)².",
   "Pre/post item F3 i (x(x + 5) = x² + 5x) checks an expansion. This audits a squared bracket, the Lesson 8 claim type, which no pre/post line uses.",
   "Lesson 8 is an audit lesson; the CFU uses one claim of the same type, not a QE8 claim itself."),
]
none = {9: "Independent quadratic design audit (the unit's summative task): individual work only, no shared checks; the task itself is the check."}
findings = [
 "8 CFUs for 9 lessons, one per 40-minute lesson (Lessons 1 to 8); Lesson 9 (independent task) has none.",
 coverage(cfus) + ". M8 (losing or doubling a root) has no CFU; pre/post E1, E3, F3 iv and S3 test it, and Lesson 6's CFU checks the sign of a root instead.",
 "No calculator is needed; the largest product is 56.",
 "The unit's companion cards (QE1 to QE9) are not in generators/data; 'when' lines name them as the lesson does, but their contents were not checked.",
]
make(MOD, 'Essential Mathematics', 'Quadratic Equations I', PP, none, cfus, findings)
f = H + f'substrands/{MOD}.json'; j = json.load(open(f))
j = {k: v for kv in [[(k, v)] + ([('unitId', UID)] if k == 'module' else []) for k, v in j.items() if k != 'unitId'] for k, v in kv}
json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False); open(f, 'a').write('\n')
py = sys.executable
subprocess.run([py, '-I', H + 'source/balance_answers.py', MOD], check=True)
subprocess.run([py, '-I', H + 'source/cfu_math_validate.py', MOD], check=False)
