# CHANGES_bio.md: Biology edits outside wording_edit (teacher-reply pass, 14 Dec 2026)

Sources: r2 = "Priority 1_ Grade10_Teacher_Questions_Round2.docx"; r3 = "Priority 2_ Check CFU and Pre_Post Assessments.docx". Mark's decisions of 14 Dec 2026 (triage NEEDS MARK #11, #12, #13; BIO-N-14 apply).
CFU edits were made identically (same text) in `data/cfu_pilot_2026-12-06/source/cfu_bio_<m>.py` and `data/cfu_pilot_2026-12-06/substrands/bio_<m>.json`, keeping each file's own option letters; outputs rebuilt with `build_cfu_outputs.py` (the cfu_bio_*.py scripts were NOT run).
Lesson-plan edits made through wording_edit are in `changes_bio.jsonl`.

## BIO-N-16 (r2; Mark #11): bio_2_3 L4 bean-seed CFU (second L4 CFU, code M5)
Files: source/cfu_bio_2_3.py, substrands/bio_2_3.json
- question: "Soaked bean seeds in a sealed flask with no air turn limewater milky. What does this show?" -> "Soaked bean seeds sit in a flask with all the oxygen removed. The limewater turns milky. What does this show?"
- correct-option reasoning: "...so the seeds made CO2 even without air." -> "...even without oxygen."
- prepostCheck: "...a sealed flask, a new organism and set-up." -> "...in a flask with the oxygen removed, a new organism and set-up."
- teacherCheck: "Bean seeds are not in the lesson text; ... Reword to a plant example learners know if needed." -> states the oxygen-free set-up and why (a sealed flask still holds air), BIO-N-16.
- findings[3]: bean-seed part marked settled.
- Options, answer letter (JSON: B), codes unchanged. Science: germinating seeds kept without oxygen respire anaerobically, giving ethanol and carbon dioxide (standard school-biology result, e.g. KLB Biology / Cambridge IGCSE Biology, anaerobic respiration in plants).

## BIO-N-02 (r2, Accept + "Reword it to ask which mosquitoes bite and why"): bio_3_1 L3 mosquito CFU (code M5)
Files: source/cfu_bio_3_1.py, substrands/bio_3_1.json
- question: "At a pond, most mosquitoes caught in a sugar-water trap are males. Why?" -> "At night, a mosquito bites a learner's arm and takes blood. Which mosquito was it, and why?"
- options (same codes, same positions): correct "Males feed on nectar and plant juices, so sugar water attracts them." -> "A female, because only females take blood; males feed on nectar and plant juices."; M5 "Males also need blood, so they came to the trap looking for blood." -> "A male or a female, because all mosquitoes take blood and blood is their only food."; M1 "Males are stronger than females, so they can feed on anything." -> "A male, because males are stronger than females and can pierce the skin."; SF "Sugar is sweet, so any animal that smells it will come." -> "Either one, because mosquitoes bite more when the night is hot."
- correctNote, two reasonLooks, reteach follow-up question, prepostCheck and teacherCheck reworded to match (sugar-water trap dropped).
- Answer letter unchanged (JSON: D). Pre/post 3a iii kept as is. Science: only female mosquitoes take blood meals; both sexes feed on nectar/plant sugars (CDC, "Mosquito life cycle"; WHO malaria vector fact sheets).

## BIO-N-14 (r2, "replace sorghum with maize or sugarcane and include both stem and root"): bio_2_2 L5 CFU (code M4)
Files: source/cfu_bio_2_2.py, substrands/bio_2_2.json
- bigIdea: adds "In the root, a dicot has a central star of xylem and a monocot a ring of xylem and phloem round a pith."
- question: "A thin slice of a sorghum stem (a monocot like maize) is stained. What do the bundles look like?" -> "Thin slices of a sugarcane stem and root (a monocot like maize) are stained. What do the bundles look like?"
- options (same codes, same positions): correct "Small bundles scattered across the stem, like maize." -> "Stem: scattered bundles. Root: xylem and phloem in a ring round a central pith."; "A ring of bundles, because every stem has its bundles in a ring." -> "Stem: a ring of bundles. Root: a star of xylem in the centre, the same as in a bean."; "One large bundle in the middle, because a stem has a single pipe." -> "Stem and root: one large bundle in the middle, because each has a single pipe."; "No bundles, because a solid stem lets the liquid spread through all of it." -> "No bundles in either: liquid spreads through every cell of a solid stem or root."
- correctNote, one wrong-option note, two reasonLooks, reteach, prepostCheck, teacherCheck, findings[4] updated (sorghum removed; matches the Lesson 4 root comparison added earlier today).
- Answer letter unchanged (JSON: D). Correct option is not the longest (79 chars; others 84/78/80).

## BIO-N-14: bio_2_2 pre/post (Biology_Plant_Transport_v2), line 3a iv
File: data/cfu_pilot_2026-12-06/source/prepost_v2_bio_2_2.py (rebuilt all four v2 docx)
- Booklet 3a iv: "In a bean stem the vascular bundles lie in a ring, but in a maize stem they are scattered." -> "In a bean stem the vascular bundles lie in a ring, but in a maize stem they are scattered; in a bean root the xylem forms a star in the centre."
- Key unchanged (3a: i T ii F iii F iv T); code unchanged (iv: M4). No line or point added (31 lines, 34 points).
- Teacher guide: Q3 lessons "L2, L3, L5, L6" -> "L2, L3, L4, L5, L6"; Q3 "What it checks" and "If many miss it" add the root (Lesson 4); M4 "where addressed" adds the root arrangement (L4).
- Build log: new paragraph after "v2 changes" recording the 14 Dec edit.

## BIO-N-11 (r2; Mark #12): bio_2_1 CFUs
Files: source/cfu_bio_2_1.py, substrands/bio_2_1.json
- Removed CFUs: L3 (M3, mango leaf stomata/air spaces), L8 (M4, greenhouse limiting factor), L9 (M1, fertiliser without light). Lessons 3, 8, 9 now `cfu: false` with reason "Optional extension lesson (...): no CFU, and the unit test does not test it (BIO-N-11, teachers and Mark, 14 Dec 2026)." (py: added to the `none` dict). Built CFUs 8 -> 5 (L2, L4, L6 x2, L7); reserve L4 chlorophyll CFU unchanged.
- L6 M7 CFU (answer letter unchanged, JSON B): question "A chloroplast's thylakoid membranes are damaged..." -> "A chloroplast's stacked membranes are damaged..."; correct option "The light stage stops making ATP and NADPH, so sugar making soon stops." -> "The light stage stops, so the dark stage soon has nothing to make sugar with."; bigIdea, correctNote, two reasonLooks, reteach, prepostCheck reworded without ATP/NADPH/thylakoid/stroma.
- L6 M5 CFU: reteach "Draw the thylakoid diagram on the board" -> "Draw the stacked membranes of the chloroplast on the board".
- L7 M6 CFU (answer letter unchanged, JSON C): correct option "Less light, less ATP and NADPH, so the dark stage makes less sugar." -> "Less light, so the light stage makes less, and the dark stage makes less sugar."; bigIdea, correctNote, reasonLooks, reteach, prepostCheck reworded.
- findings[0], [2], [3], [4] updated (no CFU on L3/8/9; M3 unused; M4 back to v1 meaning).

## BIO-N-11: bio_2_1 pre/post (Biology_Plant_Nutrition_v2)
File: data/cfu_pilot_2026-12-06/source/prepost_v2_bio_2_1.py (rewritten; old copy not kept in repo). 31 lines, 34 points unchanged; no item added or removed.
- 2a ii: "Its roots take in minerals such as nitrogen and magnesium; the plant needs them to grow, but they are not its food." (T, M1) -> v1 line "It takes in ready-made food from the soil through its roots." (F, M1). KEY 2a: i T ii T iii F -> i T ii F iii F.
- 4a iii: "If the torch is moved closer and closer, the weed keeps making more and more bubbles, with no limit." (F, M4) -> v1 line "The light stage is where carbon dioxide is changed into sugar." (F, M7). Key unchanged (F); CODE 4a iii: M4 -> M7.
- 5a i: "The palisade cells near the top of a leaf hold many chloroplasts, so they catch a lot of light." (T, M3) -> "Chlorophyll traps light energy and is not used up when the plant makes food." (T, M8). Key unchanged (T); CODE 5a i: M3 -> M8. 5a stem back to v1 ("Decide whether each statement is True or False." without "About photosynthesis in the leaf…").
- Q3 stem, 3a i-iii, 3b stem, 3c A: "thylakoids"/"stroma" -> "stacks of (flat) membranes"/"the fluid (around the stacks)". Keys and codes unchanged.
- 4a iv: "The dark stage uses the ATP and NADPH made in the light stage." -> "The dark stage uses substances made in the light stage to make sugar." Key (T) and code (M7) unchanged.
- Codes: M2 keeps the merged feeding-mode meaning; M3 now "Not used"; M1 and M4 back to v1 text. Teacher guide question table rows 2, 4, 5 back to v1; Q3/Q4 notes and the KICD-scope paragraph say the extension words are not used. Build log sections 11-14 rewritten (history, coverage: Lessons 3, 8, 9 not tested).
- Lettered answers (1b-6b) unchanged.

## BIO-N-24 (r2; Mark #13): bio_3_3 pre/post (Biology_Animal_Gaseous_Exchange_and_Respiration_v2)
File: data/cfu_pilot_2026-12-06/source/prepost_v2_bio_3_3.py
- Q5 stem: appended "The RQ of each fuel: carbohydrate 1.0, protein about 0.9, fat 0.7." Keys unchanged (5a A = 0.7; 5b C = fat); no line added.
- Teacher guide Q5 "What it checks": "The RQ values of the fuels are not given." -> printed in the stem; 0.7 accepted as fat. Build log: assumption note and teacher-to-judge question marked answered.

## r3 #3 (r3, Accept): bio_1_2 pre/post (Biology_Chemicals_of_Life_v2)
File: data/cfu_pilot_2026-12-06/source/prepost_v2_bio_1_2.py
- Teacher guide Q3 "What it checks": added "The question explains the DCPIP method itself (juice added drop by drop until the blue colour disappears), so it stays fair where the class used the iodine-and-starch alternative in Lesson 5." Booklet unchanged.
- Plant Transport L7 leaf-tip CFU: already says "This one is optional ... Skip it if the guttation station was not run." (no change).

## Lesson-plan edits this pass (via wording_edit; logged in changes_bio.jsonl)
- BIO-12 (r2): bio_3_2 L2 teacherMoves, sensemakingStrategy, summaryTablePrompt.observed, SUMMARY_TABLE.lessons[1].observed: "Kipchoge curve" -> "illustrative elite-runner curve ... (not Kipchoge's actual data)".
- BIO-10 (r2): bio_3_3 L10 summaryTablePrompt.observed and SUMMARY_TABLE.lessons[9].observed: "(~70 m²)" -> "(about 70 square metres; textbook estimate)".
- Re-rendered: node generators/generate.js bio_3_2, bio_3_3 (docx needing PDF: SS3.2_Animal_Transport and SS3.3_Animal_Gaseous_Exchange_and_Respiration LessonSequence + SummaryTable docx).

## BIO-L10 (P0 brief 20261215T132935Z-P1, 15 Dec 2026; follows Mark #12 / BIO-N-11): bio_2_1 Lesson 10 aligned with the revised scope
Reason: P2's review (`cbe-presentations/logs/production_20261212/reletter_20261215/review.md`, "Source decision still open") found that L10's
model and its summative written task still required leaf cross-sections (L3), limiting factors (L8) and minerals (L9) and the words ATP/NADPH,
which the revised Final Explanation no longer assesses. A summative task must not assess optional content.
Sources for all new wording (no new facts): the revised bio_2_1 FINAL_EXPLANATION (Parts 1-4 and exemplars), L4 (water through xylem/stomata,
light drives transpiration), L1-L2 (autotroph/heterotroph), L5 (starch test), and the UNIT "Optional extension" paragraph.
Edits: 24 exact-text edits via `scripts/wording_edit.py`, each with old/new in `changes_bio.jsonl` (item "BIO-L10 ..."). Only LESSONS[9] and
SUMMARY_TABLE.lessons[9] changed. Before -> after, in short:
- Summative task (Model Building Phase): Part 1 words "stomata, transpiration, turgor pressure, limiting factor, and light intensity" ->
  "stomata, transpiration, xylem and turgor"; Part 2 words "chlorophyll, light-dependent reactions, ATP and glucose" + optional nitrogen ->
  "chlorophyll, light stage, dark stage and glucose"; Part 3 "ideas from mineral nutrition, limiting factors, or photosynthesis rate" ->
  "ideas from your explanation, for example when to water and where to plant" + "ideas from the optional Lessons 3, 8 and 9 are not needed".
  Marking: Part 2 chain "less ATP and NADPH" -> "a slower light stage that supplies less to the dark stage"; "confuses wilting with mineral
  deficiency" -> "...with pallor (less food made)"; optional-lesson ideas not required and not marked.
- Group model brief (Explain Phase): leaf cross-section, light-dependent/independent reactions, limiting-factor arrows and two minerals ->
  plant sketch with water up the xylem and out through the stomata, raw materials + word equation, starch-test evidence, light and dark stage
  (where, and how the light stage supplies the dark stage), arrows for light shortage in the shade; optional EXTENSION box allowed, not marked.
  Teacher prompts: minerals prompt -> starch-test prompt; thylakoid/CO2-fixation error prompt -> "stacks of flat membranes" / "which part of the
  chloroplast". 4-point rubric level 3 "includes limiting factors and minerals" -> "includes the starch-test evidence and the link between the two stages".
- Gallery walk (Observe Phase): cards from "Lessons 2 to 9" -> "Lessons 1 to 7"; Station 1 leaf cross-section (L3) -> water through xylem and
  stomata (L4); Station 4 diagram worded at FE level; Station 5 rate graph + mineral table (L8, L9) -> autotroph vs heterotroph (L1, L2);
  optional-lesson cards may be pinned up separately as EXTENSION. Station 1 and 5 questions and the FA example chain follow.
- DQB phase: questions only L3/8/9 answer go in an EXTENSION column; FA example "Calvin cycle intermediates / mineral-enzyme" -> core examples.
- SLO knowledge, purposeInStoryline, overview, summary-table row (observed/learned/explained, in the lesson and SUMMARY_TABLE): core list;
  limiting factors and minerals kept only in a marked "(Extension ... not assessed)" sentence.
Not changed: timing (phase minutes and the 8-minute writing/model windows), aresKeywords (it drives the ARES resource search; changing it
would change resource links), L3/L8/L9, the Final Explanation (re-rendered byte-identical), CFUs, pre/post, quizzes (L10 has no CFU or
change in its Quick Check).
Outputs rebuilt: `node generators/generate.js bio_2_1` (link check PASS, consistency PASS): LessonSequence.docx, SummaryTable.docx, data.json;
PDFs of the two docx re-converted with soffice. `source/cfu_<unit>.py` not run.
Checks: validate_corpus PASS; ids 0 errors (97 modules); check_cfu_ids --prepost PASS; check_attribution 0 FAIL (data/outputs/v2,
data/pre_post_assessments); key_integrity --before c365029f worktree --after main: 0 mismatches (699 CFU, 1,299 pre/post rows, 38 bundle, 108 citations).

## BIO-L10-QC — Plant Nutrition L10 Quick Check at Final Explanation level (P0 brief 20261215T174942Z-P1, Mark: "fix it"), 2026-12-15

Why: after BIO-L10, five of L10's seven Quick Check items still asked about extension content (Q3 ATP/NADPH, Q4 ATP/NADPH in shade,
Q5 limiting factor, Q6 nitrogen, Q7 fertiliser) and Q3/Q5 placements named the old Station 4/5 (two-stage diagram with molecules, rate graph).
Q3-Q7 rewritten by hand; Q1 and Q2 unchanged. Same item count (7), same phases, same correct letters (DACACBC), so the unit's answer-letter
counts are unchanged (A 18, B 15, C 24, D 20). No correct option is strictly the longest. Wording only from the unit: FE Part 3(b)/(c),
Part 4 exemplar and advice (b); L4 (raw materials, word equation, CO2 in and water vapour out through the stomata); L10 Station 1/4 and the
written task Part 3. No new facts. Full old/new objects in `changes_bio.jsonl` (item "BIO-L10-QC").
- Q3 (observe): "What do the light-dependent reactions supply to the Calvin cycle? -> ATP and NADPH" -> "How are the light stage (stacks of
  flat membranes) and dark stage (fluid around them) linked? -> the light stage traps light energy and supplies what the dark stage needs
  to change carbon dioxide into sugar". Placement: Station 4 two-stage diagram "with key molecules labelled" -> "light stage on the stacks
  of flat membranes and dark stage in the fluid around them".
- Q4 (explain): shade answer "less ATP and NADPH" -> "less light slows the light stage, so it supplies less to the dark stage, less glucose".
- Q5 (observe): limiting-factor rate graph (Station 5, no longer in L10) -> what passes through open stomata at midday (CO2 in, water vapour
  out by transpiration). Placement -> Station 1 (water through the xylem and stomata, Lesson 4).
- Q6 (explain): nitrogen and chlorophyll -> the correct word equation (carbon dioxide + water gives glucose + oxygen, with light energy and
  chlorophyll). Placement -> "the raw materials and the word equation" in the group model brief.
- Q7 (end): "more sunlight and add nitrogen manure/fertiliser" -> "move to a place with enough sunlight, so the light stage is faster and
  more glucose is made" (FE Part 4(b) advice). Distractor "spray with iodine" kept, rewritten.
Rebuilt: `node generators/build_quiz.js <quiz.json> --lessons 10 --pdf` (validate_quiz gate: 0 failures; L10 no warnings) -> L10
QuickCheck.pptx, AnswerKey.html/.docx, and PDF copies (QuickCheck.pdf, AnswerKey.pdf, AnswerKey.html). Other lessons not rebuilt.

## BIO-L10-RES — L10 Observe/Explain videos "Photosynthesis: Calvin cycle" (EN and Kiswahili dub): KEEP, 2026-12-15

Decision: keep. The dark stage is core content (Lesson 7; FE Part 3(b)-(c); L10 Station 4 and the model brief), and these are the same
two videos core Lesson 7 uses for it, so they match what L10's gallery walk and model review. The only other stage-level video in the unit
list ("Breaking down photosynthesis stages") is already L10's Predict/Model video; swapping would duplicate it and would need either an
`aresKeywords` change (which re-ranks every L10 link) or a hand override outside the matcher. The term "Calvin cycle" appears in the video
title only; teachers can say "the dark stage (the Calvin cycle)". Nothing changed.
