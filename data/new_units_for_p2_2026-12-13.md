# New units for P2 (2026-12-13): Biology 1.1, Biology 1.2, Physics 1.1

P1, P0 briefs 20261213T015810Z-P1 / 20261213T065303Z-P1. Three new KICD sub-strands are built on `main`,
so P2 can build decks and teaching aids. Nothing has been teacher-reviewed yet (as with all CFUs and pre/post sets).

| Module key | Unit | unitId | Lessons | Lesson lengths | Output folder (under `data/outputs/`) |
|---|---|---|---|---|---|
| `bio_1_1` | Biology 1.1 Introduction to Biology | `ARES-U-2JW95QHF` | 6 | all 40 min | `v2/Biology/SS1.1_Introduction_to_Biology/` |
| `bio_specimen` | Biology 1.2 Specimen Collection and Preservation | `ARES-U-YCRXKRAJ` | 14 | 40 min, except L4, L7, L8, L11 80 min; L13, L14 3 x 40 min | `v2/Biology/SS1.2_Specimen_Collection_and_Preservation/` |
| `phys_intro` | Physics 1.1 Introduction to Physics | `ARES-U-VPKZA0JN` | 7 | all 40 min | `v2/Physics/SS1.1_Introduction_to_Physics/` |

lessonIds: in each `*_data.json` (`lessons[].lessonId`) and in `data/id_ledger.json`. Module keys are not the old
numbering: the old `bio_1_2` (Chemicals of Life) and `phys_1_1` (Pressure) are different units and keep their keys
(see `data/bio_phys_renumber_2026-12-12.md`).

## Where things are

- **Lesson data (source of truth):** `generators/data/<module>_data.js`; rendered `<prefix>_data.json` in the output folder.
- **Lesson plans:** `<prefix>_CBE_LessonSequence.docx`, `_FinalExplanation.docx`, `_FinalExplanation_TeacherKey.docx`,
  `_SummaryTable.docx` in the output folder; PDFs in `v2/PDF/<Subject>/<folder>/`.
- **Quick Check quizzes:** `<prefix>_quiz.json` and `quiz/` (QuickCheck.pptx, AnswerKey .docx/.html per lesson); PDFs in the PDF folder's `quiz/`.
- **CFUs:** `data/cfu_pilot_2026-12-06/substrands/<module>.json` (deck data; build only `cfus`, there are no `reserveCfus` in these
  three) and draft outputs `data/cfu_pilot_2026-12-06/outputs/<Subject>_<Unit>_CFUs.{docx,pptx}`. Rows are in
  `data/p1_to_p2_2026-12-07/CFU_PLACEMENT_PLAN_2026-12-09.csv` (all BUILD): bio_1_1 6, phys_intro 7, bio_specimen 15
  (L8 and L11 two each, L14 none). Every CFU sits at the end of an Observe step, before the Explain CER.
- **Pre/post (v2 format, as Chem 1.1):** `data/pre_post_assessments/Biology_Introduction_to_Biology_v2/`,
  `Biology_Specimen_Collection_and_Preservation_v2/`, `Physics_Introduction_to_Physics_v2/` (QuestionBooklet, AnswerSheet,
  TeacherGuide, BuildLog). Builders and code lists: `data/cfu_pilot_2026-12-06/source/prepost_v2_<module>.py` and `_codes.json`.
- **KICD coverage per unit:** `data/new_units_2026-12-13/kicd_coverage_<module>.md` (every outcome and key inquiry question covered).

## Checks passed (2026-12-13)

validate_corpus PASS; `ids.js check` 0 errors; link gate PASS; `check_attribution.py` 0 FAIL;
`prepost_check.py --version v2` 0 FAIL / 0 WARN / 42 PASS for each set; `check_cfu_ids.py --prepost` PASS;
science CFU rules (codes, lengths, banned words, correct option not the longest, similarity to the pre/post < 0.80) 0 FAIL.

## For P2 to know

- No SoW teacher template exists for any of the three units; lesson plans were built from the KICD text only.
- Teacher checks noted in the CFU drafts: bio_1_1 L2 (stem uses the tea card; switch to fish if that card was used),
  L6 (percentage rise; confirm learners have met percentage change); phys_intro L5 heights rounded (Nakuru ~1 850 m,
  Mau Summit ~2 600 m); named people in phys_intro L6/L7 are fictional.
- Lesson-plan points found while drafting CFUs, FIXED 2026-12-13 (P0 brief 20261213T070127Z; log
  `logs/new_units_2026-12-13/content_fixes.md`): phys_intro L5 Biology Link Card now says the cornea and lens focus light
  onto the retina (it said "mirror and lens system"; the L5 quiz item was fixed too); bio_specimen L9 Station 4 now collects
  into a covered jar of 70% ethanol below the funnel, away from the lamp's heat, with a ~25 W bulb (it said methylated spirit
  under the lamp). Build decks from the current data.
