# P0 follow-ups (brief 20261215T082755Z-P1): changes made

1. **Chlorine water, Chemistry L16** (Mark #3): chem_1_5 L16 uses diluted Jik with no acid as the main route (teacher-prepared,
   labelled 'bleach solution', no chlorine gas or chlorine water made; 'never add acid to Jik' kept; video is the only alternative).
   L18 unchanged (chlorine from Jik or bleaching powder + 2 M HCl). Edits: `changes_chem_r2_15dec.jsonl` (18).
   Quick Check L16 item: "dipped into chlorine water" -> "dipped into household bleach (Jik)"; placement text likewise.
   Not changed: the Periodicity pre/post (Q3 uses the L18 chlorine), its Build Log audit quote of the old L16 knowledge line.
2. **bio_2_1 Final Explanation** (Mark #12): rewritten from 5 parts to 4. Removed: Part 2(a) leaf cross-section (L3), Part 4 limiting
   factors (L8), Part 5(a) minerals (L9), thylakoid/stroma/grana, ATP/NADPH, photosystems, electron transport, Calvin cycle,
   the mineral and limiting-factor sentences in the final explanation and the fertiliser advice. The two stages are described at the
   level of the reworded test (light stage on the stacked membranes, dark stage in the fluid around them). Rubric rows 1-4 follow.
   Instructions say Lessons 3, 8 and 9 are optional and not assessed. Edited as a whole block in `generators/data/bio_2_1_data.js`
   (nothing outside FINAL_EXPLANATION changed); re-rendered.
3. **Plant Nutrition pre/post guide** (`prepost_v2_bio_2_1.py`, set rebuilt + prepost_timing_r3.py): Q5 reteach "Lesson 4 ... and
   Lesson 9 (minerals ...)" -> "Lesson 4 ... and Lesson 2 (plants make their own food ...)"; Q4 reteach without photolysis /
   thylakoid / ATP / NADPH; Q4 lessons "L6, L7 (L8)" -> "L6, L7"; M1 'where' "(L1, L4, L9)" -> "(L1, L2, L4)". Booklet, answer
   sheet, keys and codes unchanged. prepost_check v2: 0 FAIL, 0 WARN, 40 PASS. Other teacher-facing notes in the guide still name
   ATP/NADPH/thylakoid as background (step-1 choice); the test does not use them.
4. **MANIFEST / placement plan**: bio_2_1 cfus 8 -> 5; placement CSV bio_2_1 rows regenerated from substrands/bio_2_1.json
   with the regen_placement_plan.py logic for this module only (L3, L8, L9 BUILD rows removed; 5 BUILD + 1 RESERVE). Plan now
   703 BUILD / 55 RESERVE. regen_placement_plan.py itself was not run (it would add the EM/GS rows).
