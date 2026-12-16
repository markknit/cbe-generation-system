# Semifinal pass: the 40 HELD-NEXT-REVISION lesson-plan fixes (15 Dec 2026)

Source: `data/teacher_questions_2026-12-11/RESOLUTION_LOG.csv`, the rows whose "file change needed" column says `HELD-NEXT-REVISION` (40 rows).
The drafted wording comes from `data/pre_post_assessments/recommended_fixes_2026-12-10/fixes_{bio,chem,phys}.json`.
Every lesson-plan edit was made with `scripts/wording_edit.py` and is logged in `changes_semifinal_held.jsonl` (176 lines; item ids end in "(semifinal held)").
No lesson ID, lesson number or timing was changed. No quiz, CFU or pre/post file was changed. Nothing was re-rendered: `generate.js` was not run, so the docx, PDF and `_data.json` outputs still show the old text.

Before each fix we read the later teacher-reply passes (`CHANGES_*.md`, `ITEMS_*.md`, `changes_*.jsonl`, 14 and 15 Dec) and the current text.
Where a teacher reply had already settled a point, or had settled it differently, the teacher reply stands.
Safety greps covered the CFU JSON (`data/cfu_pilot_2026-12-06/substrands/<m>.json`) and the text of every Biology, Chemistry and Physics pre/post docx (v1 and v2).
None of the changed numbers or terms is used by a CFU, or by a pre/post item or key.

Key to field paths: Ln = lesson n (LESSONS[n-1]); fw = framework phase; LE = learnerExperience; TM = teacherMoves; FA = formativeAssessment; SS = sensemakingStrategy; stp = summaryTablePrompt; ST = SUMMARY_TABLE; FE = FINAL_EXPLANATION.
Slide impact means the changed text is learner-facing, or is phenomenon or model text that a slide would show.

| Row id | Fix | Module | Status | Lessons / field paths changed | Slide impact |
|---|---|---|---|---|---|
| bio_2_1-C01 | B3(a) | bio_2_1 | APPLIED (see B3) | as B3 | yes: Plant Nutrition L7 |
| bio_2_2-J03 | B1 | bio_2_2 | APPLIED (see B1) | as B1 | yes: Plant Transport L6, L7 |
| bio_2_2-C01 | B1 | bio_2_2 | APPLIED (see B1) | as B1 | yes: Plant Transport L6, L7 |
| bio_3_1-J06 | B7 | bio_3_1 | APPLIED (see B7) | as B7 | yes: Animal Nutrition L4, L6 |
| bio_3_3-C01 | B5(a) | bio_3_3 | ALREADY PRESENT, settled another way: the L8 Problem 2 worker "has eaten nothing since the evening before" (BIO-N-24 r2, commit e10543d7; Mark #13). The draft's 420 -> 510 mL change was NOT APPLIED because it conflicts with that later decision. RQ 0.70 for a fasting worker is correct. | none | no |
| B1 | B1 | bio_2_2 | APPLIED: (1) guard-cell sentence in L6; (2) the L7 question now asks what guard cells do in bright light; (3) L7 model "stomata open in the bright light" (the "partly close; Lesson 10" half was already added by BIO-N-12, e10543d7); (4) L10 summary "partly close" | L6.fw[2].TM; L7.fw[2].TM; L7.fw[4].LE; L10.stp.explained; ST.L10.explained | yes: Plant Transport L6 Explain, L7 Explain and Model |
| B2 | B2 | bio_2_2 | ALREADY PRESENT: phloem "in both directions, from sources to sinks" in L3 and L5 (BIO-N-13 r2, the teacher's wording, e10543d7) | none | no |
| B3 | B3 | bio_2_1 | APPLIED: (a) shaded-plant colour comes from less chlorophyll (L4); the ATP/NADPH chain ends at slower growth (L5, L6, L7, L8 text); (b) L7 teacher script says the dark stage runs in the daytime and stops at night, and so do the L7 SLO and summary. Wording note: the draft's "not only at night" is written "not at night", to match the script. The FE was rewritten on 15 Dec (Mark #12), so it was not touched. | L5.stp.explained; ST.L5.explained; L6.stp.explained; ST.L6.explained; L6.stp.learned; ST.L6.learned; L6.fw[2].FA; L7.slo.purposeInStoryline; L7.slo.knowledge; L7.fw[1].TM; L7.stp.learned; ST.L7.learned; L8.slo.purposeInStoryline | yes: Plant Nutrition L7 (Explain script, SLO) |
| B4 | B4 | bio_1_2 | ALREADY PRESENT: L7 and L8 SLO "Enzymes are proteins (Lessons 4 and 6); their detailed composition is not studied" (BIO-N-06 r2, e10543d7) | none | no |
| B5 | B5 | bio_3_3 | (b) APPLIED: "and replenish ATP/CP stores" removed from the L12 marker's answer; "lactic acid removal" becomes "breaking down the lactic acid" in the L12 writing prompt. (a) see bio_3_3-C01 (already settled, 510 mL not applied). | L12.fw[4].FA; L12.fw[2].LE | yes: Animal Gaseous Exchange L12 (writing prompt) |
| B7 | B7 | bio_3_1 | APPLIED: a seed-eater sentence in L4 Explain (weaver birds and finches, short stout beak, a crushing beak); the L6 beak list reads "crushing including stout seed-cracking" | L4.fw[2].TM; L6.fw[0].LE | yes: Animal Nutrition L4 Explain, L6 Predict |
| chem_1_2-C02 | C4 | chem_1_2 | APPLIED (see C4) | as C4 | yes: The Atom L3, L4 |
| C3 | C3 | chem_2_1 | PARTLY ALREADY PRESENT + APPLIED: one label ("deliquescent") was already applied by CHEM-N-06 (commit 707187b8). Applied now: "the ammonium nitrate in CAN" in the L6, L7 and L8 summary rows. | L6.stp.learned; ST.L6.learned; L6.stp.explained; ST.L6.explained; L7.stp.learned; ST.L7.learned; L8.stp.learned; ST.L8.learned | no (summary rows only) |
| C4 | C4 | chem_1_2 | APPLIED with the draft's lighter option: in L4 Predict the teacher says chlorine gives no flame colour, so the question is a thought experiment. The K-39/K-41 switch was not done, because it would also have to change the FE and Quick Check items. (b) L3 Part C is labelled as an extension (shell 3 holds 8 for the first 20 elements); the L3 overview was already fixed by CHEM-N-19 (707187b8). | L4.fw[0].TM; L3.fw[2].LE | yes: The Atom L3 Explain (Part C), L4 Predict |
| C5 | C5 | chem_3_1 | ALREADY PRESENT: L9 "a weak acid (0.1 M ethanoic acid, pH about 3; ethanoic acid is the acid in vinegar)" (CHEM-N-01, commit 8bbb916e). The draft's optional Station 1 label "(on the Lesson 1 illustrative graph)" is outside the CSV resolution and was not added. | none | no |
| C6 | C6 | chem_1_5 | APPLIED: sodium in water now "reacts violently" in place of "explodes", "exploded" and "explosively" throughout, including the UNIT phenomenon, L1, L2, L5, L15, L22, L25, L32-L34 and the FE. The L1 observations read "sometimes with a yellow-orange flame". L1 safety: a pea-sized piece becomes a piece no bigger than a grain of rice, as in Lesson 4. Kept: the unit title "The Exploding Metals of Lake Victoria" (the draft keeps the story); Group I + acid "explosive" (L6, video only); halogen + hydrogen "explosive". | UNIT.phenomenon; UNIT.storylineThread; L1.slo.purposeInStoryline; L1.slo.safetyNotes; L1.fw[1].LE; L1.fw[1].FA; L1.fw[4].LE; L1.stp.observed; ST.L1.observed; L2.slo.purposeInStoryline; L2.fw[4].TM; L5.fw[0].TM; L15.fw[0].TM; L22.fw[0].FA; L22.fw[2].TM; L22.fw[2].FA; L22.fw[3].TM; L25.slo.purpose; L25.slo.purposeInStoryline; L25.overview; L25.fw[3].TM; L25.stp.explained; ST.L25.explained; L32.stp.explained; ST.L32.explained; L33.fw[0].LE; L33.fw[4].LE; L34.slo.purposeInStoryline; L34.fw[0].TM; L34.fw[2].TM; L34.fw[4].LE; L34.fw[4].TM; L34.stp.observed; ST.L34.observed; L34.stp.explained; ST.L34.explained; FE.sections[0].prompt; FE.sections[0].exemplar; FE.sections[4].exemplar | yes: Periodicity UNIT phenomenon (anchor), L1 (Observe, model title, safety), L2, L5, L15, L22, L25, L33, L34, FE prompt |
| phys_1_2-J07 | P2 Part B | phys_1_2 | APPLIED (see P2) | as P2 | yes: Mechanical Properties L5, L6 |
| phys_1_3-J07 | own text | phys_1_3 | ALREADY PRESENT: META.substrand_id "1.4" and subtitleDoc "Sub-Strand 1.4" (KICD renumbering, commit 133c1191) | none | no |
| phys_1_4-J09 | own text | phys_1_4 | APPLIED: the L7 purpose says MA and VR are measured in Lesson 8 and efficiency is calculated in Lesson 10; the L10 purpose says Lesson 8 measured MA and VR | L7.slo.purposeInStoryline; L10.slo.purposeInStoryline | no |
| phys_1_5-J07 | P6 | phys_1_5 | APPLIED (see P6) | as P6 | yes: Moments L6 |
| phys_2_1-J08 | P1 | phys_2_1 | APPLIED (see P1) | as P1 | yes: Properties of Waves (see P1) |
| phys_2_1-J09 | P7 | phys_2_1 | APPLIED (see P7) | as P7 | yes: Properties of Waves L8 |
| phys_3_2-J02 | P5 | phys_3_2 | ALREADY PRESENT (see P5) | none | no |
| phys_3_2-C02 | P5 | phys_3_2 | ALREADY PRESENT (see P5) | none | no |
| phys_3_4-C02 | P3 | phys_3_4 | APPLIED (see P3) | as P3 | yes: Electrostatics L6, L8 |
| phys_3_4-C03 | P3 | phys_3_4 | APPLIED (see P3) | as P3 | yes: Electrostatics L6, L8 |
| phys_4_1-J09 | own text | phys_4_1 | APPLIED: L3 "7-lesson" becomes "6-lesson"; "Lessons 4–4" becomes "Lessons 4–6"; L5 "the sixth in a six-lesson evidence-gathering sequence" becomes "the fifth of the six lessons and the last evidence-gathering lesson". The standard values are kept. | L3.overview; L3.fw[3].FA; L5.overview | no |
| phys_4_1-C01 | P8 | phys_4_1 | ALREADY PRESENT (see P8) + 1 leftover clause APPLIED | L1.fw[1].SS | no |
| phys_4_2-J08 | P9 | phys_4_2 | ALREADY PRESENT (see P9) | none | no |
| phys_4_2-C01 | P9 | phys_4_2 | ALREADY PRESENT (see P9) | none | no |
| phys_4_2-C02 | P4 (part b) | phys_4_2 | APPLIED (see P4) | as P4 | yes: Space Physics UNIT phenomenon + CMB phenomenon (L1 launch), L2 Predict |
| P1 | P1 | phys_2_1 | APPLIED: site D now gives "only a very faint echo, hard to hear" (was "no echo"). The grass 10% figure is no longer used to explain site D; spreading and the 600 m round trip explain it. The surface-table rows "grass or foam 10%" are kept (material property). | UNIT.phenomenon; L1.slo.knowledge; L1.overview; L1.fw[1].LE; L1.fw[1].FA; L1.fw[2].LE; L1.fw[3].LE; L1.fw[4].TM; L1.stp.observed/explained + ST.L1; L2.fw[3].LE; L3.fw[3].LE; L3.fw[4].LE; L4.fw[2].LE; L4.fw[2].TM; L4.fw[3].LE; L4.stp.explained + ST.L4; L6.fw[4].LE; L6.stp.explained + ST.L6; L7.overview; L8.fw[0].LE; L10.fw[4].LE; L10.stp.explained + ST.L10; L11.fw[4].LE; L12.fw[3].LE; L12.fw[4].LE; L12.stp.observed/explained + ST.L12; FE.instructions (Echo Table row D); FE.sections[2].prompt/exemplar; FE.sections[4].exemplar | yes: Properties of Waves UNIT phenomenon, L1 (Echo Table, prompts, DQB), L2, L3, L4 Explain, L6 model, L7, L8, L10, L11, L12 model, FE |
| P2 | P2 | phys_1_2 | Part B APPLIED: g = 10 N/kg everywhere (matches the test). 800 N (was 784 N); 0.94 m (was 0.92 m); 3.81 m (was 3.73 m); 376 J (was 360 J); 800/441 = 1.81; 44 kg (was 45 kg); L5 lifting cable 20 000 N, 250 mm²; FE hoist 10 000 N, 125 mm², about 13 mm; L6 worked examples 327 J and 13 000 J, giving 10.1 m with k = 255 kept. Part A NOT APPLIED: it would merge the limit of proportionality into the elastic limit, which conflicts with the later teacher reply PHYS-N-05 ("proportional limit and elastic limit distinct", commit e3ba9930). | UNIT.storylineThread; L5.fw[4].LE; L6.fw[0].LE; L6.fw[1].LE; L6.fw[1].TM; L6.fw[2].TM; L6.fw[2].FA; L6.stp.observed/learned/explained + ST.L6; FE.instructions; FE.sections[2].prompt/exemplar; FE.sections[3].prompt/exemplar; FE.sections[4].exemplar; FE.rubric[1].excellent | yes: Mechanical Properties L5 model, L6 data card and tasks, FE |
| P3 | P3 | phys_3_4 | APPLIED: a rise on a charged electroscope shows the same sign; a fall only suggests the opposite sign (a neutral object also lowers it); the rise is the sure test (L6, L8, L8 exit check, summary, FE exemplar) | L6.fw[1].LE; L6.fw[1].FA; L8.slo.knowledge; L8.fw[2].TM; L8.fw[2].FA; L8.stp.learned; ST.L8.learned; FE.sections[3].exemplar | yes: Electrostatics L6 Observe, L8 knowledge and exit check |
| P4 | P4 | phys_4_2 | APPLIED: the anchoring phenomenon says the universe began "as an extremely hot, extremely dense state, and space itself has been expanding ever since" (was "erupted from ... a point" and "begun from nothing"); the CMB says "began in the same hot, dense state" (was "a single origin point"); L2 Predict says "from a very hot, dense state". The optional "singularity" rewording (marked CONFIRM in the draft) was not done. | UNIT.supportingPhenomena; UNIT.phenomenon; L2.fw[0].LE | yes: Space Physics UNIT phenomenon (L1), L2 Predict |
| P5 | P5 | phys_3_2 | ALREADY PRESENT in the teachers' own wording: 30 Ω is the bulb's nominal (hot) resistance; the L3 teacher move gives about 0.19 A from the Lesson 5 lamp data; the any-identical-bulbs line (PHYS-N-16, PHYS-16, PHYS-17: commits 98d99ff2, c7dbe9ff and the 15 Dec review). The teacher reply replaces our draft note. | none | no |
| P6 | P6 | phys_1_5 | APPLIED: the L4/FE Jiko stool set is now used in L2 and L6 (jerrycan 0.10 m beyond the leg, 20 N·m; stool 5 kg, 50 N at 0.15 m, 7.5 N·m) | L2.fw[2].FA; L6.fw[4].LE; L6.fw[4].FA | yes: Moments L6 (explanation strip, Question 5) |
| P7 | P7 | phys_2_1 | APPLIED: in the Kisumu hall the muddiness comes mainly from reverberation; interference is a second effect (louder in some places, quieter in others) (L8 SLO, overview, Explain, CER example, summary, FE section 4) | L8.slo.knowledge; L8.overview; L8.fw[2].LE; L8.fw[2].SS; L8.stp.explained; ST.L8.explained; FE.sections[4].exemplar | yes: Properties of Waves L8 Explain |
| P8 | P8 | phys_4_1 | ALREADY PRESENT, settled by the teacher replies: placeholders removed, image comparison, no disappearance estimate, Lake Victoria without 1.2 m, and an emissions sheet with sourced 2022 figures (PHYS-11, PHYS-12, PHYS-N-22, commit 63df90d8). The draft's L2 "size of the bar" column was NOT APPLIED: the teachers asked for the sourced percentages. APPLIED now: the leftover L1 sensemaking clause "once the teacher has inserted the cited area figures" | L1.fw[1].SS | no |
| P9 | P9 | phys_4_2 | ALREADY PRESENT: Sputnik "about 58 cm across" without "(teacher to confirm)"; the CME speed labelled illustrative; no "1-2 days" or NOAA check; L4 tides qualitative (PHYS-13, PHYS-14, commit 63df90d8) | none | no |

**PHYS-N-14** (it duplicates PHYS-21): CONFIRMED. Our recommendation was to keep test line 1a ii ("after 11 460 years none of the carbon-14 is left", False), line 6a i (irradiated crops) and question 7. That recommendation stands, and the Radioactivity v2 booklet still has both lines.
The teachers' reply under N-14 is PHYS-21's text (online resources). It was treated as a copy-paste slip, and PHYS-21 was applied under its own id (preview notes in phys_4_2 L3, L5, L7).
Both decisions are logged: `ITEMS_physics_r2_15dec.md` (row PHYS-N-14, "KEPT (recommendation)") and `CHANGES_physics_r2_15dec.md` (reviewer note "decision stands").
Nothing more to apply.

## Quick Check items that still say the old thing (not edited; quiz files are out of scope)
- Plant Nutrition: L7 Q2 says sugar is made "mainly in the daytime"; L8 Q8 says the graphs explain "pallor and slow growth".
- Animal Gaseous Exchange: L12 Q9 says "to replenish ATP stores".
- The Atom: L5 Q6 asks why Cl-35 and Cl-37 give the same colour in a flame test.
- Periodicity: these items still say "explodes"/"explosion", or give the old "orange flame" for sodium: L1 Q1 (the option "burns with an orange flame"), L1 Q4, L11 Q1 and Q5 (options), L22 Q6, L26 Q1 (option), L34 Q4 (placement).
- Properties of Waves: these items say "no echo" at the open grounds, or use grass absorption to explain it: L1 Q4 (option), L1 Q5, L4 Q6, L7 Q7, L12 Q5. L4 Q5 and L4 Q8 use "no echo" for other cases and are fine.
- Mechanical Properties: L6 Q1, Q2, Q3, Q5 and Q9 use 784 N, 0.92 m or 3.73 m; L6 Q7 uses g = 9.8 N/kg.
- Electrostatics: L8 Q5 rationale says "A decrease in divergence means the opposite sign".
- Space Physics: L2 Q1 placement says "from a single point".
- Moments: L6 Q6 (0.15 m, 30 N·m) and L6 Q7 (stool 30 N at 0.1 m, 3 N·m).

## Checks (after all edits)
- `node scripts/validate_corpus.js`: `Validated 97 data files / 1031 lessons` / `PASS — no contract violations.`
- `node scripts/ids.js check`: `checked 97 module(s): 0 error(s)`

## Still to do (not done here)
- Re-render the changed modules with `generate.js` and rebuild their PDFs: bio_2_2, bio_2_1, bio_3_3, bio_3_1, chem_2_1, chem_1_2, chem_1_5, phys_1_2, phys_1_4, phys_1_5, phys_2_1, phys_3_4, phys_4_1, phys_4_2.
- Fill in the commit ids in RESOLUTION_LOG.csv.
