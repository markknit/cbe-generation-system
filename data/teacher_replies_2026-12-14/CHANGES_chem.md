# Chemistry: changes outside wording_edit (quiz / CFU / pre-post)

This pass (CHEM-01, CHEM-N-06, CHEM-N-19 and verification): **no quiz, CFU or pre/post edits.** Every lesson-plan edit went through wording_edit (see changes_chem.jsonl). Checked: the chem_1_4 Quick Check item on the maize-and-bean NaCl lattice is still correct (the build moved earlier in L3 but is still done); no CFU or quiz in chem_2_1 uses "hygroscopic" for CAN; no chem_1_2 quiz or CFU says that shell 3 holds only 8.

Part 1 (commit 8bbb916e), recorded here for completeness:
- CHEM-N-02 (r2, Priority 1 Round2 docx): data/outputs/v2/Chemistry/SS2.1_Acids_and_Bases/Chemistry_Acids_and_Bases_quiz.json L8 Q7 reworded to "higher pH" (correctIndex unchanged); AnswerKey rebuilt.
- r3 #4 (Priority 2 docx): data/cfu_pilot_2026-12-06/source/cfu_chem_1_3.py + substrands/chem_1_3.json and cfu_chem_1_4.py + substrands/chem_1_4.json: teacher-guide fallback line (video or supplied result first). No questions, options or keys changed.

## Review fixes (run 20261215T010001Z-P1, after the independent review)
Lesson plans (wording_edit, 10 lines appended to changes_chem.jsonl, items "... review fix"): chem_2_1 L5 gloves required for the barium tube, no gloves = teacher demonstration (Mark #5); chem_1_5 L2 "learner practical in Lesson 4" -> "Lesson 4 teacher demonstration" (4 places, Mark #4); L18 safety: sodium in chlorine was the L5 teacher demonstration, potassium video only (old text said both video only); L21 overview + summary: the water chloride test is watched (teacher), the learner silver nitrate practical is L20 (Mark #1).
- Mark #5 (r1 CHEM-REAGENT-09): data/cfu_pilot_2026-12-06/source/cfu_chem_2_1.py + substrands/chem_2_1.json CFU #5 reteach "making barium sulphate by a teacher demonstration" -> "in the group practical". CFU docx/pptx rebuilt (build_cfu_outputs.py); the rebuild also adds the r3 #2 timing paragraph. No question, option or key changed.
- Mark #3 / CHEM-04 (r1): Chemistry_Periodicity_v2 QuestionBooklet Q3 stem "The class dips half of ... kanga cloth into chlorine water." -> "The teacher dips half of ... kanga cloth into chlorine water while the class watches." Patched in the docx XML (the builder prepost_v2_chem_1_5.py, edited the same way, now fails with an AssertionError because its template set was changed in place by prepost_timing_r3.py). Key unchanged.
