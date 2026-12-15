# Production run progress (P0 brief 20261213T002501Z-P2)

$ = engine list price (unverified), summed from per-call usage logs by `logs/production_20261212/spend.py`.

| UTC | Stage | Lessons done | $ so far | Commit |
|---|---|---|---|---|
| 2026-12-13 | 1 EM/GS code fixes (free); 67 tests pass, stamp_ids 445/0, manifest unchanged | 0 | 0.00 | 41258ffe |
| 2026-12-13 02:00 | 2 Teacher_aids, 363 lessons (17-fail list: 17 included, see fail17_included.txt); stage $22.92; 0 existing files changed; check_aids 234/363 lessons with a FAIL line (review list) | 363 | 50.472 | 9474c775 |
| 02:00 | 3+4 deck batches g10_chem11 (8) and g10_emgs1 (72) still running (PIDs 1507649, 1521525) | - | 50.472 | - |
| 2026-12-13 02:06 | 3 Chem 1.1: 8 decks $5.37 (8/8 checks pass, 3 residual majors), aids 8 lessons $0.48 | 8 | 52.612 | d64b8608 |
| 2026-12-13 14:09 | 4 EM/GS 7 units: 72 decks (44 rebuilt with P1 batch-1 CFUs, 11 repaired, 1 hand fix), grade10_checks 70/72 (2 = C7 vs P1 PREDICT CFUs), 5 residual majors recorded; aids 72 lessons; stage $73.13 | 72 | 101.895 | (this commit) |
| 2026-12-13 14:37 | 5 package (no model call): 484 lessons + 22 EM/GS plans-only units, 7,642 files (0 removed, 1 changed = README); full zip 4,244,719,667 B sha256 86dd7320…; teacher zip 3,274,013,545 B sha256 78973f03…; testzip clean; Teacher_aids 484/484 | 484 | 101.895 | (this commit) |

## EM/GS batches 2-4 (P0 brief 20261213T165110Z-P2; run cap $200 above the $101.895 baseline)

| UTC | Step | Lessons | $ so far | Commit |
|---|---|---|---|---|
| 2026-12-13 | P1 release taken (P1 4e6c555d): MANIFEST 66 units incl. all 15, plan, 15 CFU files, 15 pre/post sets (all found by latest_prepost); check_cfu_ids + --prepost PASS | 0 | 101.895 | 2f332984 |
| 2026-12-13 | diagram survey 176 lessons (15 units), 176 ok, $0.745; deck runs g10_emgs_b2 (54, PID 2051419) and g10_emgs_b3 (56, PID 2051420) launched; baseline deck_usage line 3680 | 0 | 102.640 | (this commit) |
| 2026-12-13 20:09 | deck run g10_emgs_b4a launched (batch 4 first 2 units: EM 2.1 Similarity, EM 2.3 Trigonometry, 24 lessons, PID 132847); other 3 batch-4 units wait for real b2/b3 cost (cap) | 0 | 102.640 | (this commit) |
| 2026-12-13 22:31 | EM 2.1 Similarity and Enlargement: 12 decks (g10_emgs_b4a), 1 hand fix (L1 N1 false positive), 0 MAJOR; unit map shared; aids 12; grade10_checks 12/12, stamp_ids 1016/0, check_cfu_ids PASS, 12 sheets, L1 + L4 viewed | 12 | 116.885 | (this commit) |
| 2026-12-13 22:31 | EM 2.3 Trigonometry: 12 decks (g10_emgs_b4a), 1 MAJOR (L5 timing) fixed by hand from SoW pacing, L5 S11 cleared by shared unit map; aids 12; grade10_checks 12/12, stamp_ids 1016/0, check_cfu_ids PASS, 12 sheets, L3 + L5 viewed | 12 | 116.885 | (this commit) |
| 2026-12-13 22:52 | b2/b3 author-A batches stuck 3 h on 5 requests (OpenAI server_is_overloaded); cancelled them, runners continued with 105 lessons; 5 re-run in g10_emgs_b23r (Reflection L1, Area of Polygons L6, Statistics I L6/L7, Acids L6; PID 1729586) | 24 | 128.197 | (this commit) |
| 2026-12-14 00:04 | Codex takeover 20261214T000006Z-P2. Rechecked EM 2.1 and EM 2.3 at 12/12 each, IDs PASS, 4 existing PNGs viewed and existing ZIPs verified. b2/b3/b23r still polling outside the sandbox. New work paused on usage telemetry and GPU access. Details in STATUS_PRESENTATIONS.md | 24 inherited | 128.197 | (this checkpoint) |
| 2026-12-14 00:12 | Host resume. PIDs 2051419/2051420/1729586 confirmed; P2 usage guard and CUDA probe pass. Submitted g10_emgs_b4b author-A (42 lessons, GS 2.1/2.3/2.5, PID 3392674) | 24 inherited | 128.197 + pending | (this checkpoint) |
| 2026-12-14 00:15 | Rechecked inherited EM 2.1 and EM 2.3 with CUDA contact sheets: 24/24 decks, 391 slides, 0 render failures, 1,016 IDs/0 problems, 657 CFUs/0 problems. Viewed EM 2.1 L1/L4 and EM 2.3 L3/L5. No new MAJOR finding. | 24 inherited | 128.197 + pending | (this commit) |
| 2026-12-14 06:00 | b3 author-B collected after 7h 8m upstream: 51 moved to art; Area of Polygons L1 returned server_is_overloaded. Retry `g10_emgs_b3_b1r` (PID 3661041) contains only that terminal failed author-B job and retains its authored A result | 24 inherited | 132.739 + pending | (this commit) |
| 2026-12-14 06:45 | Batch 3 partial: 30 reviewed deck/ID checks passed (2 Area, 5 Statistics, 7 Microorganisms, 6 Acids, 10 Chemical Families), 10 CUDA contact sheets inspected, and aids for 30 verified. Fixed Chemical Families L3 title art and removed a substitute Acids L10 worksheet that supplied an answer rule. Original b3 and Area L1 retry stopped at Anthropic 400 (insufficient credits). b3 queued 19 author-B repairs before exiting. | 24 inherited + 30 partial | 140.700 + pending | (this checkpoint) |
| 2026-12-14 07:50 | Credit blocker persisted across the retry, original b3 and inherited b23r. Collected and locally validated 19 b3 repairs; 26 decks now at independent review across three saved runs. Reflection L1 author-A repair saved at B. b2 and b4b still polling (PIDs 2051419/3392674). Old ZIPs reverified. | 24 inherited + 30 partial | 143.514 + pending | (this checkpoint) |
| 2026-12-14 08:12 | Reviewer credit probe passed. Resumed 26 saved reviews across 3 runs; original b2 collected 53 author-B results; resumed b4b from the existing API batch and requested recovery cancellation at 39/42 after 284 unchanged polls. Area L1 major repaired from PA1; hidden teacher slides restored to contact sheets. | 24 inherited plus b3 finishing | 154.971 + pending | (this checkpoint) |
| 2026-12-14 08:12 | GS 2.2 Chemical Families finished as review drafts. 12/12 deck checks and aid sets, 24 IDs/0 issues, 657 CFUs/0 issues, 12 CUDA sheets/194 slides, viewed L3 and L12, no residual reviewer major. | 12 | 155.075 + pending | (this unit commit) |
| 2026-12-14 08:21 | Batch 4 original author-A cancellation released 39 successful results and 3 terminal overload errors. The saved b4b run (PID 2562695) advanced the 39 to author-B. Retried only Chemical Bonding L7, L9 and L10 in g10_emgs_b4b_a1r (PID 2608727, batch_6b1fa6e8288081908ce99b9894ef2b47). Batch 2/3 retry g10_emgs_b23r finished 5/5. | 36 decks in 3 completed Part 1 units | 163.739 + pending | (this checkpoint) |
| 2026-12-14 08:29 | Essential Mathematics SS2.4 Area of Polygons: 11/11 deck checks and aid sets, 22 IDs/0 problems, 10 CFU phases match, 11 CUDA sheets/198 slides, two viewed. See b234_EM24_review.md. | 11 | 176.568 + pending | (this unit commit) |
| 2026-12-14 08:29 | General Science SS1.7 Microorganisms: 12/12 deck checks and aid sets, 24 IDs/0 problems, 11 CFU phases match, 12 CUDA sheets/194 slides, two viewed. See b234_GS17_review.md. | 12 | 176.568 + pending | (this unit commit) |
| 2026-12-14 08:29 | General Science SS2.4 Acids, Bases and Salts: 10/10 deck checks and aid sets, 20 IDs/0 problems, 9 CFU phases match, 10 CUDA sheets/182 slides, two viewed. See b234_GS24_review.md. | 10 | 176.568 + pending | (this unit commit) |
| 2026-12-14 08:30 | Essential Mathematics SS3.1 Statistics I: 11/11 deck checks and aid sets, 22 IDs/0 problems, 10 CFU phases match, 11 CUDA sheets/186 slides, two viewed. See b234_EM31_review.md. | 11 | 176.568 + pending | (this unit commit) |
| 2026-12-14 08:30 | Batch 3 finishing complete: 56/56 local review decks across five units, 56 aid sets, two final sheets inspected per unit. Statistics L10 C7 title false positive cleared with the approved CFU placement preserved. | 56 batch 3 | 176.951 + pending | (this stage commit) |
| 2026-12-14 08:38 | Re-rendered the 24 previously checked b4a decks with 455 hidden-inclusive CUDA slides and no failures. Inspected final Similarity L1/L4 and Trigonometry L3/L5 sheets in b234_b4a_full. | 24 inherited | No paid call | (this checkpoint) |
| 2026-12-14 08:46 | Essential Mathematics SS2.8 Commercial Arithmetic 1: 9/9 deck checks and aid sets, 18 IDs/0 problems, 8 CFU phases match, 9 CUDA sheets/151 slides, two viewed. See b234_EM28_review.md. | 9 | $187.848 + pending | (this unit commit) |
| 2026-12-14 08:47 | Essential Mathematics SS2.2 Reflection: 11/11 deck checks and aid sets, 22 IDs/0 problems, 10 CFU phases match, 11 CUDA sheets/202 slides, two viewed. See b234_EM22_review.md. | 11 | $187.896 + pending | (this unit commit) |
| 2026-12-14 08:58 | General Science SS1.5 Respiration: 12/12 deck checks and aid sets, 24 IDs/0 problems, 10 CFU phases match, 12 CUDA sheets/200 slides, two viewed. See b234_GS15_review.md. | 12 | $191.401 + pending | (this unit commit) |
| 2026-12-14 09:04 | Essential Mathematics SS3.2 Probability I: 10/10 deck checks and aid sets, 20 IDs/0 problems, 9 CFU phases match, 10 CUDA sheets/162 slides, two viewed. See b234_EM32_review.md. | 10 | $193.242 + pending | (this unit commit) |
| 2026-12-14 09:05 | General Science SS1.6 Plant Growth and Development: 12/12 deck checks and aid sets, 24 IDs/0 problems, 10 CFU phases match, 12 CUDA sheets/204 slides, two viewed. See b234_GS16_review.md. | 12 | $193.242 + pending | (this unit commit) |
| 2026-12-14 09:05 | Batch 2 review drafts and aids complete across five units. The original runner exited; Reflection L1 is supplied by the separately reviewed inherited retry. | 54 batch 2 | $193.242 + pending | (this unit commit) |
| 2026-12-14 09:27 | General Science SS2.3 Chemical Bonding: 14/14 deck checks and aid sets, 28 IDs/0 problems, 12 CFU phases match, 14 CUDA sheets/239 slides, two viewed. See b234_GS23_review.md. | 14 | $195.553 + pending | (this unit commit) |
| 2026-12-14 09:28 | General Science SS2.1 The Periodic Table: 15/15 deck checks and aid sets, 30 IDs/0 problems, 12 CFU phases match, 15 CUDA sheets/258 slides, two viewed. See b234_GS21_review.md. | 15 | $195.656 + pending | (this unit commit) |
| 2026-12-14 09:37 | General Science SS2.5 Rates of Reactions: 13/13 deck checks and aid sets, 26 IDs/0 problems, 12 CFU phases match, 13 CUDA sheets/223 slides, two viewed. See b234_GS25_review.md. | 13 | $196.123 + pending | (this unit commit) |
| 2026-12-14 09:38 | Part 1 complete. Batches 2–4: 54, 56 and 66 decks and aid sets. Local deck checks pass; two final sheets per unit inspected. Part 1 increment $94.228. All deck runners exited. | 176 | $196.123 | (this checkpoint) |

## Part 2

The production baseline is $196.123 with deck usage line 4444. The Part 2 ceiling is $346.123 production spend, subject also to the $400 production limit.

| UTC | Step | Lessons | $ so far | Commit |
|---|---|---:|---:|---|
| 2026-12-14 09:38 | Imported six P1 Batch 5 units at b8d91b4f. 73 MANIFEST rows, 70 BUILD CFUs, zero Predict placements and all six pre/post sets found. | 77 inputs | $196.123 | (this release commit) |
| 2026-12-14 09:42 | Batch 5 diagram survey 77/77, estimated $0.366. Six independent unit runners launched with per-submission budget and usage checks. | 77 surveyed | $196.488 + pending | (this checkpoint) |
| 2026-12-14 09:57 | Resumed the six saved Batch 5 runner states after the previous worker stopped. Original OpenAI author batch IDs reused. Verified and recorded all 77 cached survey results. | 77 surveyed | $196.488 + pending | (this checkpoint) |
| 2026-12-14 10:27 | Magnetism recovered 13 author A and B results, with two missing author requests retried. Surface Area and Waves cancellation pending. KICD rehearsal rebuilt 54 byte-identical decks with all checks passing. | 13 author passes, 54 renumber rehearsals | $199.581 + pending | (this checkpoint) |
| 2026-12-14 10:40 | Seven Magnetism source or layout repairs rebuilt with zero local check errors and returned to independent review. Surface Area and Waves collected their prior partial results. | 7 repairs | $205.181 + pending | (this checkpoint) |
| 2026-12-14 10:46 | Surface Area L1, L2, L4 and L7 source and layout repairs passed local checks and returned to review. Viewed L2 and L7 CUDA sheets. | 4 repairs | $209.470 + pending | (this checkpoint) |
| 2026-12-14 10:56 | Verified SF7 and GWV3 against the released companion data and private keys. Added lesson companions to author and review inputs. Waves L3 now has complete source values and worked notes. | 13 Magnetism decks reviewed, other units active | $220.518 + pending | (this checkpoint) |
| 2026-12-14 11:14 | General Science SS3.4 Magnetism and Electromagnetic Induction: 15/15 checks and aid sets, 30 IDs/0 problems, 13 CFU phases, 15 CUDA sheets/269 slides, two final PNGs viewed. Zero residual MAJOR. | 15 | $238.809 + pending | (this unit commit) |
| 2026-12-14 11:29 | Essential Mathematics SS2.7 Volume and Capacity: 12/12 checks and aid sets, 24 IDs/0 problems, 11 CFU phases, 12 CUDA sheets/217 slides, two final PNGs viewed. Zero residual MAJOR. | 12 | $243.828 + pending | (this unit commit) |
| 2026-12-14 11:36 | Four Batch 5 units remain active. Eleven source-repair scratch decks passed automated checks and CUDA rendering. Fourteen additional aid sets generated with matching deck SHA-256 sums. Three superseded deck names identified and guarded for exclusion from the final package. | 27 fully checked | $244.455 + pending | (this checkpoint) |
| 2026-12-14 11:47 | General Science SS3.3 Waves: 13/13 checks and aid sets, 26 IDs/0 problems, 12 CFU phases, 13 CUDA sheets/228 slides, two final PNGs viewed. Zero residual MAJOR. | 13 | $247.173 + pending | (this unit commit) |
| 2026-12-14 11:49 | General Science SS3.2 Linear Motion: 13/13 checks and aid sets, 26 IDs/0 problems, 12 CFU phases, 13 CUDA sheets/221 slides, two final PNGs viewed. Zero residual MAJOR. | 13 | $247.291 + pending | (this unit commit) |
| 2026-12-14 11:53 | General Science SS3.1 Turning Effect of Force: 12/12 checks and aid sets, 24 IDs/0 problems, 11 CFU phases, 12 CUDA sheets/206 slides, two final PNGs viewed. Zero residual MAJOR. | 12 | $247.777 + pending | (this unit commit) |
| 2026-12-14 11:56 | Essential Mathematics SS2.6 Surface Area of Solids: 12/12 checks and aid sets, 24 IDs/0 problems, 11 CFU phases, 12 CUDA sheets/225 slides, two final PNGs viewed. Batch 5 complete at 77/77 and zero residual MAJOR. | 12 | $248.049 | (this unit commit) |
| 2026-12-14 11:58 | Applied all seven KICD moves. All 54 rebuilt deck binaries and IDs match the rehearsal and pass the same checks. Zero obsolete names in active Git inputs; 1,474 ID files and corpus pre/post/CFU passed. | 54 moved | $248.049 | (this stage commit) |
| 2026-12-14 11:58 | Imported 210 release files for Biology SS1.1, Biology SS1.2 and Physics SS1.1. The 27-lesson survey submitted as msgbatch_01VbCdGGwYFusKUAjTWC3sHb. All 28 CFUs and matching pre/post sets verified. | 27 inputs | $248.049 + pending | (this source commit) |
| 2026-12-14 12:01 | Intro diagram survey 27/27 and three guarded author runs launched. Both released 120-minute Specimen lessons verified in Python and JavaScript. | 27 surveyed | $248.323 + pending | (this checkpoint) |
| 2026-12-14 12:21 | Intro author passes collected; Biology three and Physics six accepted, Specimen on GB10 art. Saved checks for Biology layout and sequence and Physics expert-group timing. | 9 received independent clearance | $258.980 + pending | (this checkpoint) |
| 2026-12-14 12:41 | Biology and Physics introductions: 23/27 independently cleared, two Biology and one Specimen repair in review, one Physics author request cancelling. Original assessment papers retained with the source documents. | 23 accepted | $267.441 + pending | (this checkpoint) |
| 2026-12-14 12:48 | Physics SS1.1 Introduction to Physics: 7/7 checks and aid sets, 14 IDs/0 problems, 7 CFU phases, seven CUDA sheets/138 slides, two final PNGs viewed. Zero residual MAJOR. | 7 | $268.977 + pending | (this unit commit) |
| 2026-12-14 13:07 | Biology SS1.1 Introduction to Biology: 6/6 production checks and aid sets, 12 IDs/0 problems, six CFU phases, six CUDA sheets/126 slides, two final PNGs viewed. Zero residual MAJOR. Specimen L5 cleared, leaving L9 timing. | 6 | $271.496 | (this unit commit) |
| 2026-12-14 13:18 | Specimen L9 has a validated 40-minute candidate with three minutes for the combined chart and source questions, two for the Box B explanation, and the unchanged released check. Independent review pending. Preflight found 764 distinct lesson IDs and 72 matching pre/post sets. | 26/27 independent approvals | $271.983 + pending | (this checkpoint) |
| 2026-12-14 13:23 | Biology SS1.2 Specimen Collection and Preservation: 14/14 checks and aid sets, 28 IDs/0 problems, 15 released CFU phases, 14 CUDA sheets/321 slides, and final L9/L14 viewed. Zero residual MAJOR. All 27 Biology and Physics introductions complete locally. | 14 | $272.391 | (this unit commit) |
| 2026-12-14 13:26 | Imported 25 exact Introduction to General Science release files. Verified six Explain CFUs, corpus pre/post PASS and 7/7 current diagram survey results. Author run active, PID 168137. | 7 surveyed | $272.415 + pending | (this checkpoint) |
| 2026-12-14 13:35 | General Science author passes collected and CUDA art verified. Four decks entered review. Local L1–L3 layout and L7 exact assessment timing candidates passed validation. Existing author and review IDs retained on checkpoint. | 7 authored | $274.107 + pending | (this checkpoint) |
| 2026-12-14 13:46 | Six General Science lessons cleared major findings. L7's exact assessment and hidden summary passed, and the released assessment papers are the only classroom copies. L3's single-strip diagram and dry demonstration passed local validation. The author-B retry is still pending, with its ID retained. | 6 independently cleared | $276.366 + pending | (this checkpoint) |
| 2026-12-14 13:52 | General Science SS1.1: 7/7 checks and aid sets, 14 IDs/0 problems, six Explain CFUs, 20 aid DOCX, seven CUDA sheets/122 slides and the final L3/L7 viewed. Zero residual MAJOR. Preflight verified 771 distinct decks across 73 units. | 7 | $276.564 + pending accounting | (this unit commit) |
| 2026-12-14 13:57 | Stage 5 completed locally. Both ZIPs contain 771 decks, 771 PDFs and 771 teacher notes across 73 units. CRC and independently rechecked SHA-256 passed. Verified all seven new KICD paths and absence of the seven old paths. Old archives retained. | 771 packaged | $276.564 + pending terminal accounting | (this package commit) |
| 2026-12-14 14:04 | Superseded L3 author batch cancelled with zero returned usage. All workers exited. The final package review indexes the 20 inspected Part 2 PNGs and links all ten unit receipts. | 771 verified | $276.564 final | (this accounting commit) |

## 2026-12-15 | P1 c365029f review revision

Staged in `data/outputs/presentations_grade10_c365029f/`. See each receipt for the deck and aid changes, P1 provenance, checks and visual samples. Flags are findings already present in the baseline. This run used $0 in paid model calls.

| Unit | CFU deck refreshes | Lesson edits | Automated checks | Baseline flags | Visual samples | P1 papers |
|---|---:|---:|---:|---:|---:|---:|
| [Biology/SS1.1_Introduction_to_Biology](reletter_20261215/units/01_Biology_SS1.1_Introduction_to_Biology.json) | 1 | 0 | 2 | 0 | 2 | 3 |
| [Biology/SS1.2_Specimen_Collection_and_Preservation](reletter_20261215/units/02_Biology_SS1.2_Specimen_Collection_and_Preservation.json) | 11 | 0 | 11 | 0 | 2 | 3 |
| [Biology/SS1.3_Cell_Structure_and_Specialisation](reletter_20261215/units/03_Biology_SS1.3_Cell_Structure_and_Specialisation.json) | 6 | 0 | 6 | 2 | 2 | 3 |
| [Biology/SS1.4_Chemicals_of_Life](reletter_20261215/units/04_Biology_SS1.4_Chemicals_of_Life.json) | 6 | 0 | 6 | 0 | 2 | 3 |
| [Biology/SS2.1_Plant_Nutrition](reletter_20261215/units/05_Biology_SS2.1_Plant_Nutrition.json) | 7 | 0 | 7 | 0 | 2 | 3 |
| [Biology/SS2.2_Plant_Transport](reletter_20261215/units/06_Biology_SS2.2_Plant_Transport.json) | 8 | 3 | 8 | 3 | 2 | 3 |
| [Biology/SS2.3_Plant_Gaseous_Exchange_and_Respiration](reletter_20261215/units/07_Biology_SS2.3_Plant_Gaseous_Exchange_and_Respiration.json) | 6 | 0 | 6 | 3 | 2 | 3 |
| [Biology/SS3.1_Animal_Nutrition](reletter_20261215/units/08_Biology_SS3.1_Animal_Nutrition.json) | 4 | 0 | 4 | 0 | 2 | 3 |
| [Biology/SS3.2_Animal_Transport](reletter_20261215/units/09_Biology_SS3.2_Animal_Transport.json) | 9 | 0 | 9 | 1 | 2 | 3 |
| [Biology/SS3.3_Animal_Gaseous_Exchange_and_Respiration](reletter_20261215/units/10_Biology_SS3.3_Animal_Gaseous_Exchange_and_Respiration.json) | 5 | 0 | 5 | 0 | 2 | 3 |
| [Chemistry/SS1.1_Introduction_to_Chemistry](reletter_20261215/units/11_Chemistry_SS1.1_Introduction_to_Chemistry.json) | 4 | 0 | 4 | 0 | 2 | 3 |
| [Chemistry/SS1.2_The_Atom](reletter_20261215/units/12_Chemistry_SS1.2_The_Atom.json) | 7 | 1 | 7 | 0 | 2 | 3 |
| [Chemistry/SS1.3_The_Periodic_Table](reletter_20261215/units/13_Chemistry_SS1.3_The_Periodic_Table.json) | 12 | 1 | 12 | 1 | 2 | 3 |
| [Chemistry/SS1.4_Chemical_Bonding](reletter_20261215/units/14_Chemistry_SS1.4_Chemical_Bonding.json) | 9 | 5 | 10 | 2 | 2 | 3 |
| [Chemistry/SS1.5_Periodicity](reletter_20261215/units/15_Chemistry_SS1.5_Periodicity.json) | 11 | 6 | 15 | 0 | 2 | 3 |
| [Chemistry/SS2.1_Acids_and_Bases](reletter_20261215/units/16_Chemistry_SS2.1_Acids_and_Bases.json) | 5 | 3 | 6 | 0 | 2 | 3 |
| [Chemistry/SS2.2_Introduction_to_Salts](reletter_20261215/units/17_Chemistry_SS2.2_Introduction_to_Salts.json) | 4 | 2 | 5 | 0 | 2 | 3 |
| [Essential Mathematics/SS1.1_Real_Numbers](reletter_20261215/units/18_Essential_Mathematics_SS1.1_Real_Numbers.json) | 6 | 1 | 6 | 0 | 2 | 3 |
| [Essential Mathematics/SS1.2_Indices](reletter_20261215/units/19_Essential_Mathematics_SS1.2_Indices.json) | 5 | 0 | 5 | 0 | 2 | 3 |
| [Essential Mathematics/SS1.3_Quadratic_Equations_I](reletter_20261215/units/20_Essential_Mathematics_SS1.3_Quadratic_Equations_I.json) | 6 | 0 | 6 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.1_Similarity_and_Enlargement](reletter_20261215/units/21_Essential_Mathematics_SS2.1_Similarity_and_Enlargement.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.2_Reflection](reletter_20261215/units/22_Essential_Mathematics_SS2.2_Reflection.json) | 10 | 0 | 10 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.3_Trigonometry](reletter_20261215/units/23_Essential_Mathematics_SS2.3_Trigonometry.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.4_Area_of_Polygons](reletter_20261215/units/24_Essential_Mathematics_SS2.4_Area_of_Polygons.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.5_Area_of_a_Part_of_a_Circle](reletter_20261215/units/25_Essential_Mathematics_SS2.5_Area_of_a_Part_of_a_Circle.json) | 8 | 0 | 8 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.6_Surface_Area_of_Solids](reletter_20261215/units/26_Essential_Mathematics_SS2.6_Surface_Area_of_Solids.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.7_Volume_and_Capacity](reletter_20261215/units/27_Essential_Mathematics_SS2.7_Volume_and_Capacity.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [Essential Mathematics/SS2.8_Commercial_Arithmetic_1](reletter_20261215/units/28_Essential_Mathematics_SS2.8_Commercial_Arithmetic_1.json) | 7 | 0 | 7 | 0 | 2 | 3 |
| [Essential Mathematics/SS3.1_Statistics_I](reletter_20261215/units/29_Essential_Mathematics_SS3.1_Statistics_I.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [Essential Mathematics/SS3.2_Probability_I](reletter_20261215/units/30_Essential_Mathematics_SS3.2_Probability_I.json) | 3 | 0 | 3 | 0 | 2 | 3 |
| [General Science/SS1.1_Introduction_to_General_Science](reletter_20261215/units/31_General_Science_SS1.1_Introduction_to_General_Science.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS1.2_The_Cell](reletter_20261215/units/32_General_Science_SS1.2_The_Cell.json) | 6 | 0 | 6 | 0 | 2 | 3 |
| [General Science/SS1.3_Nutrition_in_Animals](reletter_20261215/units/33_General_Science_SS1.3_Nutrition_in_Animals.json) | 10 | 0 | 10 | 0 | 2 | 3 |
| [General Science/SS1.4_Transport_in_Plants](reletter_20261215/units/34_General_Science_SS1.4_Transport_in_Plants.json) | 5 | 0 | 5 | 0 | 2 | 3 |
| [General Science/SS1.5_Respiration](reletter_20261215/units/35_General_Science_SS1.5_Respiration.json) | 9 | 0 | 9 | 0 | 2 | 3 |
| [General Science/SS1.6_Plant_Growth_and_Development](reletter_20261215/units/36_General_Science_SS1.6_Plant_Growth_and_Development.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS1.7_Microorganisms](reletter_20261215/units/37_General_Science_SS1.7_Microorganisms.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS2.1_The_Periodic_Table](reletter_20261215/units/38_General_Science_SS2.1_The_Periodic_Table.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS2.2_Chemical_Families](reletter_20261215/units/39_General_Science_SS2.2_Chemical_Families.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS2.3_Chemical_Bonding](reletter_20261215/units/40_General_Science_SS2.3_Chemical_Bonding.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS2.4_Acids_Bases_and_Salts](reletter_20261215/units/41_General_Science_SS2.4_Acids_Bases_and_Salts.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS2.5_Rates_of_Reactions](reletter_20261215/units/42_General_Science_SS2.5_Rates_of_Reactions.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS3.1_Turning_Effect_of_Force](reletter_20261215/units/43_General_Science_SS3.1_Turning_Effect_of_Force.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS3.2_Linear_Motion](reletter_20261215/units/44_General_Science_SS3.2_Linear_Motion.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS3.3_Waves](reletter_20261215/units/45_General_Science_SS3.3_Waves.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [General Science/SS3.4_Magnetism_and_Electromagnetic_Induction](reletter_20261215/units/46_General_Science_SS3.4_Magnetism_and_Electromagnetic_Induction.json) | 0 | 0 | 2 | 0 | 2 | 3 |
| [Mathematics/SS1.1_Real_Numbers](reletter_20261215/units/47_Mathematics_SS1.1_Real_Numbers.json) | 2 | 0 | 2 | 0 | 2 | 3 |
| [Mathematics/SS1.2_Indices_and_Logarithms](reletter_20261215/units/48_Mathematics_SS1.2_Indices_and_Logarithms.json) | 7 | 0 | 7 | 0 | 2 | 3 |
| [Mathematics/SS1.3_Quadratic_Expressions_and_Equations](reletter_20261215/units/49_Mathematics_SS1.3_Quadratic_Expressions_and_Equations.json) | 5 | 1 | 6 | 0 | 2 | 3 |
| [Mathematics/SS2.1_Similarity_and_Enlargement](reletter_20261215/units/50_Mathematics_SS2.1_Similarity_and_Enlargement.json) | 6 | 0 | 6 | 0 | 2 | 3 |
| [Mathematics/SS2.2_Reflection_and_Congruence](reletter_20261215/units/51_Mathematics_SS2.2_Reflection_and_Congruence.json) | 5 | 0 | 5 | 0 | 2 | 3 |
| [Mathematics/SS2.3_Rotation](reletter_20261215/units/52_Mathematics_SS2.3_Rotation.json) | 6 | 2 | 6 | 0 | 2 | 3 |
| [Mathematics/SS2.4_Trigonometry_1](reletter_20261215/units/53_Mathematics_SS2.4_Trigonometry_1.json) | 3 | 1 | 4 | 0 | 2 | 3 |
| [Mathematics/SS2.5_Area_of_Polygons](reletter_20261215/units/54_Mathematics_SS2.5_Area_of_Polygons.json) | 5 | 0 | 5 | 0 | 2 | 3 |
| [Mathematics/SS2.6_Area_of_a_Part_of_a_Circle](reletter_20261215/units/55_Mathematics_SS2.6_Area_of_a_Part_of_a_Circle.json) | 10 | 2 | 10 | 1 | 2 | 3 |
| [Mathematics/SS2.7_Surface_Area_and_Volume_of_Solids](reletter_20261215/units/56_Mathematics_SS2.7_Surface_Area_and_Volume_of_Solids.json) | 5 | 0 | 5 | 0 | 2 | 3 |
| [Mathematics/SS2.8_Vectors](reletter_20261215/units/57_Mathematics_SS2.8_Vectors.json) | 7 | 0 | 7 | 0 | 2 | 3 |
| [Mathematics/SS2.9_Linear_Motion](reletter_20261215/units/58_Mathematics_SS2.9_Linear_Motion.json) | 11 | 1 | 11 | 1 | 2 | 3 |
| [Mathematics/SS3.1_Statistics_I](reletter_20261215/units/59_Mathematics_SS3.1_Statistics_I.json) | 9 | 0 | 9 | 0 | 2 | 3 |
| [Mathematics/SS3.2_Probability_I](reletter_20261215/units/60_Mathematics_SS3.2_Probability_I.json) | 9 | 0 | 9 | 0 | 2 | 3 |
| [Physics/SS1.1_Introduction_to_Physics](reletter_20261215/units/61_Physics_SS1.1_Introduction_to_Physics.json) | 7 | 0 | 7 | 0 | 2 | 3 |
| [Physics/SS1.2_Pressure](reletter_20261215/units/62_Physics_SS1.2_Pressure.json) | 1 | 1 | 2 | 0 | 2 | 3 |
| [Physics/SS1.3_Mechanical_Properties_of_Materials](reletter_20261215/units/63_Physics_SS1.3_Mechanical_Properties_of_Materials.json) | 6 | 4 | 6 | 0 | 2 | 3 |
| [Physics/SS1.4_Temperature_and_Thermal_Expansion](reletter_20261215/units/64_Physics_SS1.4_Temperature_and_Thermal_Expansion.json) | 4 | 0 | 4 | 0 | 2 | 3 |
| [Physics/SS1.5_Moments_of_Equilibrium](reletter_20261215/units/65_Physics_SS1.5_Moments_of_Equilibrium.json) | 4 | 6 | 6 | 0 | 2 | 3 |
| [Physics/SS1.6_Energy,_Work,_Power_and_Machines](reletter_20261215/units/66_Physics_SS1.6_Energy,_Work,_Power_and_Machines.json) | 9 | 1 | 9 | 0 | 2 | 3 |
| [Physics/SS2.1_Properties_of_Waves](reletter_20261215/units/67_Physics_SS2.1_Properties_of_Waves.json) | 8 | 1 | 8 | 0 | 2 | 3 |
| [Physics/SS2.2_Radioactivity_and_Stability_of_Isotopes](reletter_20261215/units/68_Physics_SS2.2_Radioactivity_and_Stability_of_Isotopes.json) | 7 | 7 | 7 | 0 | 2 | 3 |
| [Physics/SS3.1_Electrostatics](reletter_20261215/units/69_Physics_SS3.1_Electrostatics.json) | 7 | 6 | 9 | 0 | 2 | 3 |
| [Physics/SS3.2_Current_Electricity](reletter_20261215/units/70_Physics_SS3.2_Current_Electricity.json) | 8 | 10 | 12 | 0 | 2 | 3 |
| [Physics/SS3.3_Introduction_to_Electronics](reletter_20261215/units/71_Physics_SS3.3_Introduction_to_Electronics.json) | 6 | 3 | 7 | 0 | 2 | 3 |
| [Physics/SS4.1_Greenhouse_Effect_and_Climate_Change](reletter_20261215/units/72_Physics_SS4.1_Greenhouse_Effect_and_Climate_Change.json) | 6 | 6 | 6 | 0 | 2 | 3 |
| [Physics/SS4.2_Introduction_to_Space_Physics](reletter_20261215/units/73_Physics_SS4.2_Introduction_to_Space_Physics.json) | 6 | 2 | 7 | 0 | 2 | 3 |

Both [c365029f review archives](reletter_20261215/package_verification.json) passed CRC, independently read SHA-256 and the seven KICD-path checks. Each contains 771 deck/PDF/teacher-note sets. The [letter and paper audit](reletter_20261215/letter_and_prepost_integrity.json) found zero mismatches, and the ten changed-letter package spots passed. See [open source and review gates](reletter_20261215/review.md).
