# ITEMS_bio.md: Biology teacher-reply items (r2 + r3 #3), status 14 Dec 2026

Sources: r2 = "Priority 1_ Grade10_Teacher_Questions_Round2.docx" (40 Biology items); r3 = "Priority 2_ Check CFU and Pre_Post Assessments.docx" (#3). Decisions: teacher answer, or Mark (14 Dec 2026) for NEEDS MARK #11-#13 and BIO-N-14.
Lesson-plan edits: `changes_bio.jsonl` (wording_edit log; 29 edits in commit e10543d7 plus 6 in this pass). Other edits: `CHANGES_bio.md`.
"Verified" = checked against the current generators/data/*.js, substrands/*.json and the v2 pre/post docx text.

| id | source | teacher answer | decision | status | files |
|---|---|---|---|---|---|
| BIO-07 | r2 | Accept | recommendation | ALREADY IN TEXT: "a sample teaching graph showing the typical shape" (bio_1_2 L1 Observe); no "real data" left | - |
| BIO-08 | r2 | Accept | recommendation | ALREADY IN TEXT (e10543d7): "ILLUSTRATIVE RESULTS - not measured data" (bio_1_2 L5/L7/L8); FE "In the illustrative results" | bio_1_2_data.js |
| BIO-12 | r2 | Accept | recommendation | APPLIED (this pass): L2 leftovers "Kipchoge curve" -> "the illustrative elite-runner curve from Lesson 1 (not Kipchoge's actual data)" (teacherMoves, sensemakingStrategy, summary prompt + SUMMARY_TABLE). L1 already had "not measured from a real athlete". Other Kipchoge mentions in L3-L7 left (outside the recommendation's L1/L2 scope) | bio_3_2_data.js, SS3.2 docx/_data.json |
| BIO-N-01 | r2 | Accept | keep aphid CFU out of release until confirmed | ALREADY IN TEXT: bio_3_1 L3 aphid CFU is in reserveCfus, "HELD 2026-12-09 (issue #31)" | - |
| BIO-N-02 | r2 | Accept + "Reword it to ask which mosquitoes bite and why" | CHANGE | APPLIED: bio_3_1 L3 CFU now "At night, a mosquito bites a learner's arm and takes blood. Which mosquito was it, and why?"; sugar-water trap dropped; answer letter unchanged (D); test 3a iii kept | cfu_bio_3_1.py, substrands/bio_3_1.json, outputs/Biology_Animal_Nutrition_CFUs.docx/.pptx |
| BIO-N-06 | r2 | Accept | recommendation | ALREADY IN TEXT (e10543d7): "Enzymes are proteins (Lessons 4 and 6)" (bio_1_2 L7, L8 SLO) | bio_1_2_data.js |
| BIO-N-09 | r2 | Accept | recommendation | ALREADY IN TEXT: test 4a ii "The dark stage happens only at night" (False); L7 "Dark does not mean night" | - |
| BIO-N-10 | r2 | Accept | keep Q2; keep L4 chlorophyll CFU, teachers may drop it | ALREADY IN TEXT (Q2 holds soil, manure and water equal). The L4 chlorophyll CFU sits in reserveCfus under Mark's 40-minute rule (2026-12-09; r3 #2 one CFU per 40-minute lesson, accepted), so it is not built: consistent with "drop if short". See NEEDS DECISION | - |
| BIO-N-12 | r2 | Accept | recommendation | ALREADY IN TEXT (e10543d7) | bio_2_2_data.js |
| BIO-N-13 | r2 | Accept + "both directions, from sources to sinks" | CHANGE | ALREADY IN TEXT (e10543d7): "both directions, from sources to sinks" (bio_2_2 L3 SLO/Observe, L5 Model); test 5a i stays False. Lesson 2 still has a "downward arrow ... SUGAR PATHWAY" (outside L3/L5; not changed) | bio_2_2_data.js, quiz |
| BIO-N-16 | r2 | Comment "correct as written" | Mark #11: keep our correction, reword clearly | APPLIED: bio_2_3 L4 CFU now "Soaked bean seeds sit in a flask with all the oxygen removed. The limewater turns milky. What does this show?"; options, answer (B) and code unchanged | cfu_bio_2_3.py, substrands/bio_2_3.json, outputs/Biology_Plant_Gaseous_Exchange_and_Respiration_CFUs.* |
| BIO-N-17 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_2_3 L6 CFU "use the example numbers as a given"; L6 "these numbers are an example" | - |
| BIO-N-21 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_3_2 test 2a iii "frog keeps ... completely apart", 2a iv "some mixing" | - |
| BIO-N-24 | r2 | Accept + "test should print the fuel RQ values, plain 0.7 acceptable for fat" | Mark #13: print the values | APPLIED: bio_3_3 test Q5 stem adds "The RQ of each fuel: carbohydrate 1.0, protein about 0.9, fat 0.7."; key unchanged (5a A 0.7, 5b C fat); guide and build log updated. Lesson part (L8 weeding) done in e10543d7 | prepost_v2_bio_3_3.py, Biology_Animal_Gaseous_Exchange_and_Respiration_v2/* |
| BIO-01 | r2 | Accept | recommendation | ALREADY IN TEXT: "We only name what each is made of; we do not draw its chemical structure" (bio_1_2 L4 Explain) | - |
| BIO-02 | r2 | Accept + "keep monosaccharide" | CHANGE | ALREADY IN TEXT (e10543d7): "glucose is a monosaccharide (a single sugar unit)" (bio_1_2 L3) | bio_1_2_data.js |
| BIO-03 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_1_3 L3 "(About 7 minutes: 3 writing, 1 pair share, 2 class share, 1 callback.)" | - |
| BIO-04 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_1_3 L7 "Time warnings at minutes 20 (end of Part A)" | - |
| BIO-06 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_2_3 L6 "(these numbers are an example of how to write the sentence, not expected results)" | - |
| BIO-10 | r2 | Accept | recommendation | APPLIED (this pass): bio_3_3 L10 summary prompt + SUMMARY_TABLE "(~70 m²)" -> "(about 70 square metres; textbook estimate)". Rest already in text ("Illustrative data for teaching - not measured") | bio_3_3_data.js, SS3.3 docx/_data.json |
| BIO-13 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_3_2 L2 "cut potato or yam cubes" | - |
| BIO-N-03 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_3_1 test 4a iii "A lion tears flesh with flat, grinding teeth"; L7 molar CFU | - |
| BIO-N-04 | r2 | Accept | recommendation | ALREADY IN TEXT: seed-eating beak only in the last test question; no weaver CFU | - |
| BIO-N-05 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_1_2 test 1a iii, 2a iv, 4a iii present; L1 no CFU | - |
| BIO-N-07 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_1_2 3a iii/iv; L6 calcium CFU "Check you teach it before using this CFU" | - |
| BIO-N-08 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_2_1 Q6 starch-test data question; L5 no CFU | - |
| BIO-N-11 | r2 | Comment "remove the extended content and should not be tested" | Mark #12: remove from test + CFUs incl. vocabulary; lesson plans keep it as optional extension | APPLIED: CFUs bio_2_1 L3, L8, L9 removed (lessons set cfu=false with reason); L6 and L7 CFUs reworded without ATP/NADPH/thylakoid/stroma. Test: 2a ii and 4a iii back to v1 lines; 5a i replaced by "Chlorophyll traps light energy and is not used up when the plant makes food." (True, M8); Q3 and 4a iv reworded without the extension words. Lesson-plan part in e10543d7 (L3/L8/L9 "OPTIONAL EXTENSION") | cfu_bio_2_1.py, substrands/bio_2_1.json, outputs/Biology_Plant_Nutrition_CFUs.*, prepost_v2_bio_2_1.py, Biology_Plant_Nutrition_v2/* |
| BIO-N-14 | r2 | Comment "replace sorghum with maize or sugarcane and include both stem and root" | apply (Mark) | APPLIED: lesson part (bio_2_2 L4 root comparison) in e10543d7; L5 CFU now "Thin slices of a sugarcane stem and root (a monocot like maize) are stained. What do the bundles look like?" (answer D unchanged); test 3a iv adds "in a bean root the xylem forms a star in the centre" (same line, key T, code M4; no item added) | cfu_bio_2_2.py, substrands/bio_2_2.json, outputs/Biology_Plant_Transport_CFUs.*, prepost_v2_bio_2_2.py, Biology_Plant_Transport_v2/* |
| BIO-N-15 | r2 | Accept | recommendation | ALREADY IN TEXT: no pressure-flow line in the bio_2_2 test | - |
| BIO-N-18 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_2_3 L7 water-lily CFU note "check, or drop this CFU"; lesson teaches upper-surface stomata | - |
| BIO-N-19 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_3_2 Q1 yam cubes; L2 flatworm CFU | - |
| BIO-N-20 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_3_2 1a ii, 4a ii; L7 pulse CFU | - |
| BIO-N-22 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_3_2 Q6 "Anti-D serum (the Rhesus test)... clumps" | - |
| BIO-N-23 | r2 | Accept | keep all; teachers drop second CFUs if short | ALREADY IN TEXT in effect: 12 CFUs built, L6 septum CFU in reserve under the 40-minute rule (2026-12-09); second L9 CFU marked optional. See NEEDS DECISION | - |
| BIO-N-25 | r2 | Accept | recommendation | ALREADY IN TEXT: no amphibian, bird or L10-factor line in bio_3_3 test; L10 no CFU | - |
| BIO-05 | r2 | Accept | recommendation | ALREADY IN TEXT: 73 "Provisional time plan" tags, each sums to the lesson length | - |
| BIO-09 | r2 | Accept ("Most schools have all reagents") | recommendation | ALREADY IN TEXT: "Materials check: DCPIP is not needed..." (bio_1_2 L5); peroxide, iodine fallbacks | - |
| BIO-11 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_1_3 L8 "A red blood cell lives for about 120 days"; no "170,000" | - |
| BIO-14 | r2 | Accept | recommendation | ALREADY IN TEXT (e10543d7): bio_3_3 L2 "Low-cost alternative: if limewater is not available" | bio_3_3_data.js |
| BIO-15 | r2 | Accept | recommendation | ALREADY IN TEXT: bio_2_2 L8 "illustrative values (made up for teaching; not measured)" | - |
| r3 #3 | r3 | Accept | Plant Transport L7 leaf-tip CFU optional; Chemicals of Life pre/post Q3 DCPIP as written | APPLIED / ALREADY IN TEXT: L7 guttation CFU teacherCheck "This one is optional ... Skip it if the guttation station was not run" (already); bio_1_2 teacher guide Q3 now adds "The question explains the DCPIP method itself ..., so it stays fair where the class used the iodine-and-starch alternative in Lesson 5." | prepost_v2_bio_1_2.py, Biology_Chemicals_of_Life_v2/* |

## Checks (14 Dec 2026, after all edits)
- node scripts/validate_corpus.js: `Validated 97 data files / 1031 lessons` / `PASS — no contract violations.`
- node scripts/ids.js check: `checked 97 module(s): 0 error(s)`
- python3 scripts/check_cfu_ids.py --prepost: `checked 73 CFU files, 758 CFUs` / `pre/post sets checked` / `check_cfu_ids: PASS 0`
- python3 scripts/check_attribution.py (SS3.2, SS3.3, the four changed pre/post v2 sets, cfu outputs): `FAIL files: 0`
- prepost_check.py --version v2: Plant Nutrition (ARES-U-H3E699PQ) 0 FAIL 0 WARN; Plant Transport (ARES-U-VYKTWJN3) `0 FAIL, 0 WARN, 40 PASS`; Animal Gaseous Exchange `0 FAIL, 0 WARN, 42 PASS`; Chemicals of Life `0 FAIL, 0 WARN, 40 PASS`
- generate.js bio_3_2, bio_3_3: link check PASS, consistency check PASS
- No Quick Check quiz changed (no quiz item referred to the changed CFU/test text).

## NEEDS DECISION
- BIO-N-10 / BIO-N-23: teachers accepted "keep" for the bio_2_1 L4 chlorophyll CFU and the bio_3_2 L6 septum CFU; both sit in reserve under the 40-minute rule (9 Dec; r3 #2 accepted). Recommendation: leave them in reserve (the rule is the later decision, and "teachers may drop it" amounts to the same thing).
