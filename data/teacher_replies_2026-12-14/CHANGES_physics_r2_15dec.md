# Physics teacher replies of 15 Dec (r2 15 Dec): edits made outside wording_edit

Source: "Priority 1_ Grade10_Teacher_Questions_Round2.docx" (file replaced 15 Dec; extract `_extracted/physics_round2_15dec.txt`).
Lesson-plan edits are in `changes_phys_r2_15dec.jsonl` (wording_edit log, item ids marked "(r2 15 Dec)").
CFU edits below were made as exact-text replacements in both `source/cfu_<m>.py` and `substrands/<m>.json`
(the source scripts were NOT re-run; see the warning in CHANGES_physics.md).

| Item | File | Old -> new (short) |
|---|---|---|
| PHYS-N-22, PHYS-12 | cfu_phys_4_1.py + substrands/phys_4_1.json, L2 CFU | bigIdea "as large as industry" -> "several times more than industry"; teacherCheck "the sheet is the teacher's to confirm ... If your emissions chart does not show farming larger than industry, skip" -> names the source of the sheet's 2022 figures (agriculture about 32%, industrial processes and waste together about 7%); skip only if a sheet from another source does not show it |
| PHYS-N-05 | cfu_phys_1_2.py + substrands/phys_1_2.json, L3 RESERVE CFU (straight line / curve) | "Up to the elastic limit the graph is a straight line" -> "Up to the limit of proportionality ..."; option A "past its limit" -> "past its limit of proportionality"; correctNote, "when" and reserveReason likewise. No letter, key or count changed |
| PHYS-N-05 | same files, L3 CFU option D | "until the spring passes its limit" -> "passes its elastic limit". (The reserveReason text exists only in the JSON; it was written there by cfu_fix_2026-12-09.py.) |
| PHYS-N-05 | Physics_Mechanical_Properties_of_Materials_quiz.json (hand-edited, no model call) | L3 safe-working-load rationale no longer says Hooke's Law holds up to the elastic limit; L4 two stems "within its elastic limit" -> "within its limit of proportionality", one rationale; L4 beyond-elastic-limit rationale notes the curve starts at the limit of proportionality; L6 Hooke-range option + rationale "up to the limit of proportionality (here taken to be at the elastic limit)". validate_quiz 0 failures (4 count warnings, as before); build_quiz.js rebuilt |
| PHYS-N-05 | prepost_v2_phys_1_2.py -> Physics_Mechanical_Properties_of_Materials_v2 | Booklet Q2 stem "within their elastic limit up to 5 N" -> "within their limit of proportionality (the straight-line part of the graph) up to 5 N"; Teacher Guide "proportional to force up to the elastic limit" -> "up to the limit of proportionality (a different point ...)"; Build Log problem 2 and the open question marked resolved. No item, letter, key or code changed. The builder now also fixes the v1 template footers (Moments and Equilibrium -> Mechanical Properties, ARES-U-TSC48A4C), which on 2026-12-09 had been patched only in the output. prepost_timing_r3.py re-applied. prepost_check v2: 0 FAIL, 0 WARN, 42 PASS |
| PHYS-N-03 | Physics_Pressure_quiz.json (hand-edited), L5 item | "Mombasa (101 kPa) to Nairobi (83 kPa)" -> "Nairobi (about 82 kPa)"; validate_quiz 0 failures; build_quiz.js rebuilt |
| PHYS-15 (review) | Physics_Current_Electricity_quiz.json, L10 (two items) and L12 (one item) | tube-cost prompts add "ignoring ballast losses"; validate_quiz 0 failures; only L10/L12 decks rebuilt (other lessons restored, text identical) |
| PHYS-N-05 (review) | substrands/phys_1_2.json + cfu_phys_1_2.py, L3 CFU reasonLooks D | "energy is stored only beyond the limit" -> "beyond the elastic limit" |

Review fixes (independent reviewer, 15 Dec) via wording_edit, marked "(r2 15 Dec; review)" in the jsonl: phys_4_2 CME "about 2 days" labelled
illustrative in L6 model and summary rows; L6 reflection and summary rows match the four-cards-and-swap set-up; L8 video preview note;
phys_3_1 "Kenyan pitchblende" -> "pitchblende" (3 places; PHYS-19 spirit); phys_3_2 L3 any-identical-bulbs line (PHYS-16), L7 "in the
class model" (PHYS-N-16), L12 ballast note (PHYS-15); chem_1_5 UNIT phenomenon names Jik for L16 and chlorine water for L18.
PHYS-N-14: reviewer flagged that nothing changed; decision stands (the reply is PHYS-21's text and does not fit N-14).
