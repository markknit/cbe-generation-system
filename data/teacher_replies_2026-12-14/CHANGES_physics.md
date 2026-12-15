# Physics: changes made outside wording_edit (P1 run 20261214T200001Z-P1, continuing the work of runs 1 and 2)

Lesson-plan edits are in `changes_phys.jsonl` (56 edits: 52 from the first run, 4 from this run). This file lists the
edits that were not made through wording_edit. They are CFU teacher-guide lines (field `teacherCheck`). Each one was edited
in both `data/cfu_pilot_2026-12-06/source/cfu_phys_<m>.py` and `substrands/phys_<m>.json`, as exact-text appends (the first run did this).
No question, option, answer letter, key or CFU count changed. No quiz JSON or pre/post source changed.

| Item | Source | File | Old -> new (short) |
|---|---|---|---|
| r3 #5 (PhET) | r3, "Priority 2_ Check CFU and Pre_Post Assessments.docx" | cfu_phys_3_3.py + substrands/phys_3_3.json, L5 CFU | "Without it teachers may use Lesson 3's thermistor table instead." -> "If the PhET simulation was not used, ask the Electronics check from the Lesson 3 thermistor table instead." |
| r3 #5 (Stellarium) | r3, same docx | cfu_phys_4_2.py + substrands/phys_4_2.json, L3 CFU | appended: "If Stellarium was not used, show the printed star and planet descriptions." |
| r3 #5 (emissions chart); PHYS-N-22 | r3, same docx; r2, "Priority 1_ Grade10_Teacher_Questions_Round2.docx" | cfu_phys_4_1.py + substrands/phys_4_1.json, L2 CFU | appended: "If your emissions chart does not show farming larger than industry, skip the Lesson 2 check." |
| PHYS-N-15 | r2, "Priority 1_ Grade10_Teacher_Questions_Round2.docx" | cfu_phys_3_1.py + substrands/phys_3_1.json, L5 CFU | appended: "Teachers may swap in a nuclide from their own lesson." (the L1 calcium-40 CFU already said "Teachers may swap in another stable nucleus.") |
| PHYS-N-10 | r2, same docx | cfu_phys_1_4.py + substrands/phys_1_4.json, L9 second CFU | appended: "If time is short, this second Lesson 9 CFU and the Lesson 1 CFU are the first to drop." |

CFU outputs rebuilt with `build_cfu_outputs.py` (lead's current working copy, so the lead's r3 #2 timing paragraph is in them):
Physics_Energy,_Work,_Power_and_Machines, Physics_Radioactivity_and_Stability_of_Isotopes, Physics_Introduction_to_Electronics,
Physics_Greenhouse_Effect_and_Climate_Change, Physics_Introduction_to_Space_Physics (`_CFUs.docx` + `_CFUs.pptx`). All five new lines were checked in the docx.

Warning for whoever edits CFUs next: do NOT re-run `source/cfu_phys_<m>.py`. It rewrites `substrands/<m>.json` to the state before the re-letter
pass (answer letters back to A, unitId missing, held CFUs back) and rewrites `MANIFEST.json` (status `drafted`, cfus count, indent).
This run did that by mistake for 5 modules while testing. The JSON was restored from a backup made just before, and MANIFEST.json from HEAD; HEAD was
the state at the start of the run (it was not in the start-of-session `git status`). Both were checked: the substrands diff against HEAD is back to the 2-line teacherCheck change per module, and MANIFEST.json is clean.
