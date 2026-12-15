# Maths lesson plans, quick checks and CFUs: edits not made through wording_edit (P1 run 20261214T200001Z-P1)

Lesson-plan edits are in `changes_math_lp.jsonl` (64 lines: 61 from the earlier cut-off runs, verified in this run; 3 added in this run, lines 62-64).
This file lists the edits made outside wording_edit.

| Item | Source | File | Old -> new |
|---|---|---|---|
| M2 / math_2_6 L3 lesson check (Mark decision #9: drop Problem 1) | r2, "Priority 1_ Grade10_Teacher_Questions_Round2.docx" | `data/outputs/v2/Maths/SS2.6_Area_of_a_Part_of_a_Circle/Mathematics_Area_of_a_Part_of_a_Circle_quiz.json`, L3 Q5 `placement` | "Individual practice: Problem 2 (Laikipia pivot ring)" -> "Individual practice: Problem 1 (Laikipia pivot ring)" |
| same | same | same file, L3 Q6 `placement` | "Individual practice: Problem 3 (Laikipia farm, mixed)" -> "Individual practice: Problem 2 (Laikipia farm, mixed)" |
| r3 #6 (Real Numbers L2 natural numbers) | r3, "Priority 2_ Check CFU and Pre_Post Assessments.docx" | `data/cfu_pilot_2026-12-06/source/cfu_math_1_1.py`, L2 CFU note | "Some Kenyan textbooks count 0 as a natural number. Lesson 2 uses 1, 2, 3 for the natural numbers and adds 0 for the whole numbers; confirm the class uses the same convention." -> "Natural numbers here are 1, 2, 3, ... (Lesson 2; Mathematics teachers confirmed this convention, 2026-12-14), so the expected answer is No. Some Kenyan textbooks count 0 as a natural number: if your class textbook does, accept 'Yes' when the learner gives a correct reason (for example, 'our textbook starts the natural numbers at 0, so every whole number is natural')." |
| r3 #6 | same | same file, `findings` last line | "Teachers to decide: the natural-number convention (L2); whether 0.1234567891011... (L3) ..." -> "Natural-number convention (L2): teachers confirmed 1, 2, 3, ... (r3 #6, accepted 2026-12-14); the guide note accepts 'Yes' with a correct reason where a textbook counts 0. Teachers to decide: whether 0.1234567891011... (L3) ..." |

Quiz item text, options, keys and question counts are unchanged (only the two placement strings). The CFU question, options and key are unchanged (only the guide note).

Rebuilt: `substrands/math_1_1.json` and `outputs/Mathematics_Real_Numbers_CFUs.docx/.pptx` (earlier run, 11:27 local); math_2_6 Quick Checks (`build_quiz.js`, this run; all 12 lessons are rewritten by the builder, only L3 content differs).
