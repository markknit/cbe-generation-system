# Chemistry teacher-reply items (run 20261214, P1)

Sources: r1 = "Chemistry round 2_Grade10_Teacher_Review_Recommended_Fixes.docx" (teachers' own copy of the 4 Dec list); r2 = "Priority 1_ Grade10_Teacher_Questions_Round2.docx" (all 27 Chemistry items unanswered = ACCEPTED); r3 = "Priority 2_ Check CFU and Pre_Post Assessments.docx"; Mark #1-#6 = triage_P0.md section 2.
Part 1 (commit 8bbb916e, 57 log lines) did Mark #1-#5, CHEM-REAGENT-03/10/11, CHEM-N-01/02, r3 #4. This pass (28 more log lines, 85 in total) did CHEM-01, CHEM-N-06, CHEM-N-19 and verified everything else.
Log: `changes_chem.jsonl`. Quotes are from `generators/data/chem_*_data.js`.

## Mark decisions

| id | source | teacher answer (short) | decision | status | files |
|---|---|---|---|---|---|
| Mark #1 | r1 REAGENT-05 / CHEM-10 | use lead(II) nitrate instead of silver nitrate | keep silver nitrate (L20) + note that lead nitrate is not used | ALREADY IN TEXT (part 1): chem_1_5 L20 "REAGENT NOTE FOR THE TEACHER: ... Lead(II) nitrate is not used" | chem_1_5 |
| Mark #2 | r1 CHEM-08 | keep Mg in chlorine in L13 and L18 | live, teacher demo, both lessons | ALREADY IN TEXT (part 1): L18 "lowers a 2 cm strip of burning magnesium ribbon into a second jar of chlorine (a teacher demonstration only)" | chem_1_5 |
| Mark #3 | r1 CHEM-04 | live bleaching in L16 and L18 | live in both, teacher-prepared, non-acidified Jik | ALREADY IN TEXT (part 1): L16 safety "before the lesson, in the open air (never indoors)"; "Jik with NO acid added" | chem_1_5 |
| Mark #4 | r1 CHEM-05 | "Keep both" | sodium live teacher demo in L2 and L4 | ALREADY IN TEXT (part 1): L2 "In Lesson 4 I will repeat the sodium demonstration closer up" | chem_1_5 |
| Mark #5 | r1 REAGENT-09 | BaCl2 group practical OK | dilute BaCl2 group practical, teacher dispenses | ALREADY IN TEXT (part 1): chem_2_1 L5 "GROUP TEST-TUBE PRACTICAL (barium sulphate" | chem_2_1 |
| Mark #6 | r1/r2 TIMING-06 | KICD 2.1 Acids and Bases, 2.2 Salts | titles/labels only | ALREADY IN TEXT (verified): chem_2_1 subtitle "Sub-Strand 2.2", UNIT "Sub-Strand 2.2: Introduction to Salts"; chem_3_1 "Sub-Strand 2.1: Acids and Bases"; folders SS2.1_/SS2.2_ | none |

## r1 (30 items)

| id | source | teacher answer (short) | decision | status | files |
|---|---|---|---|---|---|
| CHEM-01 | r1 | Change: no new lesson; build each structure inside its bond-type lesson, before predicting properties | teacher | APPLIED (21 edits): L3 Explain "Build the structure (10 min, before any property is predicted)" maize/bean NaCl lattice, then the property table (plan Explain 30 / Model 7 = 80); L4 Explain "BUILD THE STRUCTURES (5 minutes, before Part B ...)" diamond + graphite ball-and-stick (inside existing 30 min); L5 Part B 12->15 min, "simple molecular model of solid iodine" bean pairs (Explain 28 unchanged: 13+15); L6 Step 3 "Build the structure, then draw it" bottle tops (Al3+) + sand (electrons) before Step 4; L10 overview names the four structures and the lessons they were built in. 13 lessons, no renumbering. Uses the teachers' Q7/Q9 choices (iodine, aluminium). | chem_1_4 |
| CHEM-02 | r1 | Change: keep repeated Mg in cold water | keep | KEPT AS IS: L11 "INVESTIGATION B, magnesium in cold water (3 min)"; L9 and L26 still run it | none |
| CHEM-03 | r1 | Change: keep foil + rebuild circuit L28 | keep | KEPT AS IS: L28 Station 2 "simple circuit (battery, bulb or LED, two crocodile clips) with aluminium foil" | none |
| CHEM-04 | r1 | Change: live bleaching in both | Mark #3 | ALREADY IN TEXT (see Mark #3) | chem_1_5 |
| CHEM-05 | r1 | Agree + "Keep both" | Mark #4 | ALREADY IN TEXT (see Mark #4) | chem_1_5 |
| CHEM-06 | r1 | Change: keep MgO/CaO water test L14 + L30 | keep | KEPT AS IS: L30 Station 1 "(MgO, CaO as substitute for Na2O, Al2O3, sand)"; L14 "STATION 1, Oxides and water" | none |
| CHEM-07 | r1 | Agree | L30 oxide only | ALREADY IN TEXT: L30 "The aluminium hydroxide result comes from your Lesson 27 table" | chem_1_5 |
| CHEM-08 | r1 | Change: keep both | Mark #2 | ALREADY IN TEXT (see Mark #2) | chem_1_5 |
| CHEM-09 | r1 | Agree | L14 new ions only | ALREADY IN TEXT: L14 "read them from your Lesson 7 table" | chem_1_5 |
| CHEM-10 | r1 | Agree | L20 the one practical | ALREADY IN TEXT: L5 "photograph card ... learners carry out the silver nitrate test themselves in Lesson 20"; L21 "optional teacher demonstration" | chem_1_5 |
| CHEM-11 | r1 | Agree | L25 leaves Al + HCl to L27 | ALREADY IN TEXT: L25 "the reaction of Al with dilute HCl is left as a question mark to be tested in Lesson 27" | chem_1_5 |
| CHEM-REAGENT-01 | r1 | Agree, teacher demo | teacher demo outdoors | ALREADY IN TEXT: L17 "in the open air (never indoors) ... watch from at least 3 metres" | chem_1_5 |
| CHEM-REAGENT-02 | r1 | Agree, teacher demo | teacher demo (Mg per Mark #2) | ALREADY IN TEXT: L18 "heated iron wool in chlorine (a teacher demonstration only)"; "trained learner" removed (0 hits) | chem_1_5 |
| CHEM-REAGENT-03 | r1 | Agree; no cyclohexane; bromine water + Jik available | as recommended | ALREADY IN TEXT: L19 "No cyclohexane or hexane is used"; "teacher-dispensed in portions of about 1 cm³" | chem_1_5 |
| CHEM-REAGENT-04 | r1 | Agree; lithium rare; sodium teacher demo | teacher demo + video default for Li | ALREADY IN TEXT: L3/L4 "behind a safety screen with the class seated 1.5 to 3 metres away" | chem_1_5 |
| CHEM-REAGENT-05 | r1 | Change: use lead(II) nitrate | Mark #1 (not applied as asked) | NOT APPLIED as asked (Mark #1: keep silver nitrate; note added) | chem_1_5 |
| CHEM-REAGENT-06 | r1 | Agree; calcium available | fallback text | ALREADY IN TEXT: L11/L12 "If calcium is not available, groups use magnesium" | chem_1_5 |
| CHEM-REAGENT-07 | r1 | Agree | P video, S outdoor demo | ALREADY IN TEXT: L29 "no phosphorus is burned in school; the class watches a video" | chem_1_5 |
| CHEM-REAGENT-08 | r1 | Agree | qualitative Si card | ALREADY IN TEXT: L28 "the qualitative silicon card ... Learners do not test silicon themselves" | chem_1_5 |
| CHEM-REAGENT-09 | r1 | Agree + BaCl2 group practical OK | Mark #5 | ALREADY IN TEXT (see Mark #5) | chem_2_1 |
| CHEM-REAGENT-10 | r1 | Agree + group class experiment | teacher | ALREADY IN TEXT (part 1): chem_1_3 L10 "Part B (group experiment, run during the 10-minute browning wait" | chem_1_3 |
| CHEM-REAGENT-11 | r1 (+r2) | Agree (label illustrative) | label | ALREADY IN TEXT: chem_1_1 L3 "illustrative (approximate) values for this lesson, not measured results"; chem_3_1 L1 "typical pH values for such products"; chem_1_5 L32/L33 "approximate values from standard chemistry data tables (rounded)". No data book named (none supplied). | chem_1_1, chem_3_1, chem_1_5 |
| CHEM-REAGENT-12 | r1 | Agree; sourced locally | diamond-tipped tool | ALREADY IN TEXT: chem_1_4 L1 "diamond-tipped glass-cutter wheel or tile-cutting blade"; "a glass or plastic 'replica' will NOT scratch the tile" | chem_1_4 |
| CHEM-REAGENT-13 | r1 | Agree | no-balance fallback | ALREADY IN TEXT: chem_2_1 L6 "Without a balance, learners record appearance only" | chem_2_1 |
| CHEM-TIMING-01 | r1 | Agree | 10 + 12 | ALREADY IN TEXT: chem_1_1 L8 "Part A (about 10 minutes" / "Part B (about 12 minutes" | chem_1_1 |
| CHEM-TIMING-02 | r1 | Agree | retime in 15 | ALREADY IN TEXT: chem_1_3 L13 "Observe Phase 15 min (Part A 10 min, Part B 3 min, table completion 2 min)" | chem_1_3 |
| CHEM-TIMING-03 | r1 | Agree | B during wait | ALREADY IN TEXT: chem_1_3 L10 "Part B runs during the browning wait" | chem_1_3 |
| CHEM-TIMING-04 | r1 | Agree | 960 min | ALREADY IN TEXT: chem_1_4 UNIT "= 960 minutes total (about 24 single 40-minute periods)" | chem_1_4 |
| CHEM-TIMING-05 | r1 (+r2) | Agree | time plans | ALREADY IN TEXT: every lesson of chem_1_1, 1_2, 1_4, 2_1, 3_1 has a time plan/timing guide that sums to its length (script check; chem_1_2 L9 "Suggested timing for the 80 minutes"). chem_1_3 L5/L7 and chem_1_5 L1/L16 have no one-line plan (r2: "leave 1_3/1_5 with their sets"). | none |
| CHEM-TIMING-06 | r1 (+r2) | Change: KICD numbering | Mark #6 | ALREADY IN TEXT (see Mark #6) | none |

## r2 (27 items, no answer = accepted)

| id | source | teacher answer | decision | status | files |
|---|---|---|---|---|---|
| CHEM-REAGENT-11 | r2 | none | accepted | ALREADY IN TEXT (see r1 row) | - |
| CHEM-N-01 | r2 | none | accepted | ALREADY IN TEXT (part 1): chem_3_1 L9 "a weak acid (0.1 M ethanoic acid, pH about 3; ethanoic acid is the acid in vinegar)" | chem_3_1 |
| CHEM-N-02 | r2 | none | accepted | ALREADY IN TEXT (part 1): chem_3_1 L8 "soap has the higher pH (more OH- ions) in this comparison"; quiz L8 Q7 | chem_3_1 |
| CHEM-N-03 | r2 | none | accepted: PbSO4 teacher-only | ALREADY IN TEXT: chem_2_1 L2 "the teacher demonstrates the seventh, lead sulphate (lead compounds are teacher-only)"; "If you have no lead(II) sulphate, show a video of the test" | chem_2_1 |
| CHEM-N-06 | r2 | none | accepted: one label for CAN | APPLIED (6 edits): CAN = "deliquescent" everywhere (the label L1-L7 already used); removed "(or strongly hygroscopic)" and "deliquescent or hygroscopic" in chem_2_1 L7 SLO, L8 Predict/Explain checks, L8 summary; L8 summary now "the ammonium nitrate in it absorbs water vapour from humid air until it dissolves in that water". Test and CFU unchanged (test avoids the word; L6 CFU uses CaCl2). | chem_2_1 |
| CHEM-N-19 | r2 | none | accepted | APPLIED (1 edit): chem_1_2 L3 overview "electron capacities 2, 8, 8 for the first 20 elements (... shell 3 can hold up to 18, but in the first 20 elements it takes only 8 before shell 4 starts, as in potassium 2, 8, 8, 1)" | chem_1_2 |
| CHEM-TIMING-05 | r2 | none | accepted | ALREADY IN TEXT (see r1 row) | - |
| CHEM-N-04 | r2 | none | keep AgCl CFU | KEPT AS IS: CFU chem_2_1 L2 "Silver chloride does not dissolve in water"; reading card lists silver chloride | none |
| CHEM-N-05 | r2 | none | keep Mg + HCl CFU | KEPT AS IS: CFU chem_2_1 L3 "Mg + HCl → MgCl₂ + H₂ is not balanced" | none |
| CHEM-N-07 | r2 | none | keep test (29 lines) + CFUs | KEPT AS IS | none |
| CHEM-N-11 | r2 | none | keep line + both L8 CFUs | KEPT AS IS; chem_3_1 L8 teaches "each pH unit is a 10-fold change" (10^0.8 = 6.3, "about 6 times", checked) | none |
| CHEM-N-12 | r2 | none | keep 4 solutions | KEPT AS IS | none |
| CHEM-N-13 | r2 | none | keep CuO line | KEPT AS IS; CuO in chem_3_1 L5 card sort "copper(II) oxide (base, insoluble)" and L7 demo | none |
| CHEM-N-15 | r2 | none | keep | KEPT AS IS | none |
| CHEM-N-17 | r2 | none | keep | KEPT AS IS | none |
| CHEM-N-18 | r2 | none | keep plain words | KEPT AS IS | none |
| CHEM-N-21 | r2 | none | keep | KEPT AS IS; checked: B 0.2x10 + 0.8x11 = 10.8; Cu 0.7x63 + 0.3x65 = 63.6 | none |
| CHEM-N-22 | r2 | none | keep two CFUs | KEPT AS IS | none |
| CHEM-N-23 | r2 | none | keep | KEPT AS IS | none |
| CHEM-TIMING-06 | r2 | none | Mark #6 | ALREADY IN TEXT | none |
| CHEM-N-08 | r2 | none | keep | KEPT AS IS | none |
| CHEM-N-09 | r2 | none | keep, if L2 teaches sulphate exceptions | ALREADY IN TEXT: chem_2_1 L2 card "most sulphates are soluble except lead(II) sulphate and barium sulphate (calcium sulphate is only slightly soluble)" | none |
| CHEM-N-10 | r2 | none | keep Q4 | KEPT AS IS; limestone = CaCO3 (chem_2_1 L4 "marble chips (CaCO₃, labelled 'limestone"), hard water Ca/Mg (L7) | none |
| CHEM-N-14 | r2 | none | keep options | KEPT AS IS | none |
| CHEM-N-16 | r2 | none | keep wording | KEPT AS IS | none |
| CHEM-N-20 | r2 | none | keep avoiding flame colour for isotopes in test/CFU | KEPT AS IS (test/CFU). chem_1_2 L4 still asks the Cl-35/Cl-37 flame question, with the teacher note "chlorine gives no characteristic flame colour ... use Na-23 and Na-24 or K-39 and K-41". See open question. | none |
| CHEM-N-24 | r2 | none | keep | KEPT AS IS | none |

## r3

| id | source | teacher answer | decision | status | files |
|---|---|---|---|---|---|
| r3 #4 | r3 | Accept | keep checks + fallbacks | ALREADY IN TEXT (part 1): chem_3_1 L7 safety "show a short video of black copper(II) oxide dissolving in warm dilute sulphuric (VI) acid"; CFU guide fallbacks chem_1_3, chem_1_4 | chem_3_1, CFU chem_1_3/1_4 |

## Checks (after this pass)

```
node scripts/validate_corpus.js        -> Validated 97 data files / 1031 lessons; PASS — no contract violations.
node scripts/ids.js check              -> checked 97 module(s): 0 error(s)
python3 scripts/check_cfu_ids.py --prepost -> checked 73 CFU files, 761 CFUs; pre/post sets checked; check_cfu_ids: PASS 0
python3 scripts/check_attribution.py SS1.4_Chemical_Bonding SS1.2_The_Atom SS2.2_Introduction_to_Salts -> FAIL files: 0
generate.js chem_1_4 / chem_1_2 / chem_2_1 -> Link check PASS, Consistency check PASS (each)
validate_quiz.py (quizzes unchanged, run for the touched units):
  SS1.4 -> 1 failure (answer-letter share A=16%, outside 18-32%), 7 warnings  [pre-existing; quiz file identical to HEAD]
  SS1.2 -> 0 failures, 5 warnings;  SS2.2 -> 0 failures, 3 warnings
```
