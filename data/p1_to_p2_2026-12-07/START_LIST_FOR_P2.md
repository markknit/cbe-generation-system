> SUPERSEDED 2026-12-08 by `HANDOFF_P1_TO_P2_2026-12-08.md`. Use that file.

# P1 to P2 (copy to P0): units that can start for presentation generation

Date: 2026-12-07. From: P1 (lesson plans, CFUs, pre/post). To: P2. Copy: P0.
Source of truth for the state below: `STATUS.md` (main), `data/cfu_pilot_2026-12-06/MANIFEST.json`,
`data/review_package_2026-12-04/LEDGER_2026-12-05.md`, `CHEM_RESPONSES_REGISTER_2026-12-06.md`.
Nothing in this list has been posted to the coordination repo. Mark decides whether to post it.

## 0. Decision needed from Mark first

`STATUS.md` records Mark's hold (2026-10-26): do not scale presentations beyond the Biology pilot
until the Grade 10 revision is signed off. This list assumes Mark lifts the hold for the units in
section 1 only. If he does not, P2 should not start.

## 1. Units that can start now (25 units, 259 lessons, 267 CFUs drafted)

No open structural question touches these units. Contract 1.2.0 is unchanged; `unitId` and `lessonId`
are permanent and none of these will be renumbered by anything now open.

| Subject | Modules (repo names) | Lessons |
|---|---|---|
| Biology (8) | bio_1_2, bio_1_3, bio_2_1, bio_2_2, bio_2_3, bio_3_1, bio_3_2, bio_3_3 | 85 |
| Physics (12) | phys_1_1, 1_2, 1_3, 1_4, 1_5, 2_1, 3_1, 3_2, 3_3, 3_4, 4_1, 4_2 | 97 |
| Chemistry (5) | chem_1_2, chem_1_3, chem_1_5, chem_2_1, chem_3_1 | 77 |

Suggested order: Biology and Physics first. Build Chemistry 1.5 last (see caveats).
Pilot mapping to confirm: the 12 pilot decks are "Biology 1.1 Cell Structure" in the KICD numbering.
P1 believes this is repo `bio_1_3` (12 lessons). P2 to confirm before building bio_1_3 again.

## 2. Do not start yet

| Unit | Why | Expected release |
|---|---|---|
| chem_1_4 Chemical Bonding (13 lessons) | Teachers gave conflicting answers (Q6: no new lesson, Q8: add one after L9). Mark is asking them again. No pre/post set or CFUs exist yet. | Chemistry teacher answer, expected 2026-12-07 |
| All Mathematics (14 units) | The Maths pre/post guide and pilot are with teachers. No CFUs. Mark has not lifted the hold on Maths decks. | After Maths review |
| chem_1_1 Introduction to Chemistry | Removed from the pre/post and CFU sets (Introduction sub-strands are not built unless SeaVuria asks). Lesson plans still exist. | Not scheduled |
| General Science, Essential Maths, Core Maths | Out of scope for this round. | Not scheduled |

Correction to what P1 said in chat earlier: chem_1_5 is NOT on the structural hold. Chemistry teachers
released the 1.3 and 1.5 holds (Q1, Q3 to Q5, kept the 34-lesson split). Its caveats are below.

## 3. Caveats to attach to every unit

1. **Provisional wording.** About 127 non-structural teacher items are still out for review. Expect
   further wording, timing and data edits. Build from `_data.json` and rebuild in place when a batch
   lands. P1 will post each batch on the coordination repo as a content-only change.
2. **Provisional time plans.** All 72 Biology phase-minute plans and many Physics lessons (PHYS-09: 59
   lessons with no stated phase plan) are provisional. Do not hard-code minutes beyond what the lesson
   data states.
3. **Invented teaching data.** Illustrative numbers and "typical" readings are labelled as assumed or
   illustrative in the lessons. Keep the labels on the slides. Do not present them as measurements.
4. **CFUs are drafts.** All 255 are `drafted_v2` and none is teacher-checked. Flags are in each
   `data/cfu_pilot_2026-12-06/substrands/<module>.json` under `teacherCheck`. Two slides per CFU, one
   MCQ per CFU, speaker notes about 100 words. Pre/post sets are not teacher-reviewed either.
5. **No lesson-plan edits on the presentations branch.** Lesson data is read-only there. Any problem
   found goes back to P1 as an issue.
6. **Numbering.** Use KICD numbering on documents and file names, and carry `unitId` and `lessonId`
   in each file (coordination issues 15 and 23). Repo folder names go in the build log.
7. **Do not use** `data/cfu_pilot_2026-12-06.zip`. It still holds removed chem_1_1 files. Read the
   folders directly.

## 4. Unit-specific caveats

**Biology**
- bio_3_1 L3: the aphid claim is unconfirmed by the Biology lead. The CFU is marked "do not release
  until confirmed". Skip or hold that slide until confirmed.
- bio_2_3 L4 and bio_3_3 L2 (BIO-14): the limewater recipe is conditional on slaked lime being
  available. Teacher choice still open.
- bio_2_2 L8: sample class data card has specific numbers. Teachers may ask to show direction only.
  bio_2_2 L10: provisional 8/17/19/10/26 minute plan; teachers still to decide.
- bio_1_3 L3 and L7: timing questions open (wet mount in 12 min; split Part B).
- bio_1_3 pre/post is a new build. It is not the teacher-reviewed Cell Structure exemplar (v0.3), which
  is held in Drive. P1 asked Mark for it. Its CFUs follow the new set and may change if the exemplar is swapped in.
- bio_1_2: blood glucose data have no source in the repository. Keep them labelled illustrative.

**Physics**
- phys_4_1 and phys_4_2: facts flagged NEEDS_SOURCE (Lewis Glacier areas, Lake Victoria rise, Kenya
  sector percentages, KSA founding and launch years, Sputnik size, CME speed). Do not put these on
  slides as facts until a teacher gives a source. phys_4_2 L3 video choice is also open (PHYS-05).
- phys_3_2 (13 lessons, from 2026-12-08, issue #27): new L9 Combined Circuits and new L10 Cells and Internal Resistance (both 40 min); old L10 to L12 are now L11 to L13, with the same `lessonId`s. The change is on `main` (`c68c4af9`, pushed 2026-12-08); merge `main` into `presentations` first. Internal-resistance readings are illustrative (PHYS-17). The V = E - Ir equation is stated in L10 Model Building; the teacher should say it before the CFU.
- phys_3_1: the internal numbering differs from KICD numbering. Check before naming files.
- phys_1_4 L8, phys_4_2 L3/L4/L6: retimed on 2026-12-05. Use the current data.
- PHYS-N-16 awaits the Physics lead.
- phys_3_3, phys_3_4 and others: PHYS-17 (invented readings) is a teacher-choice item. Keep labels.

**Chemistry**
- chem_1_5 (34 lessons): P1 has decided but not yet applied wording changes in L3, L4 (lithium and
  sodium as teacher demonstration), L17, L18 (chlorine demonstrations), L28 (silicon qualitative card),
  L29 (sulphur outdoors demo, phosphorus video) and L30 (aluminium oxide). Build these lessons last, or
  wait for P1's notice. 12 of 34 lessons have no pre/post line; only 15 CFUs cover 34 lessons.
  Silver nitrate stays (REAGENT-05 declined by Mark).
- chem_1_3: L13 retime pending (TIMING-02). Property tables are labelled "illustrative values"; the
  data-book source is still needed. The pre/post line 4a ii uses strontium, beyond KICD's first 20
  elements. It does not affect decks.
- Chemistry titles and subtitles may change (TIMING-06). Ids and paths will not.
- chem_2_1 and chem_3_1: no unit-specific holds beyond the general caveats.

## 4a. CFUs and coordination issue #25 (`markknit/cbe-coordination-system`)

#25 proposes an optional `checksForUnderstanding` field in each lesson (schema 1.2.0 to 1.3.0), so
decks copy CFUs from the lesson data. Status as of 2026-12-07:
- **Not agreed.** `needs:p2` and `needs:p3` are still set. P2 has not replied. P1 will not change the
  contract or the lesson data until P2 and P3 reply. P2: can decks read this shape (two-slide layout,
  notes order from the guide)? Please answer on #25.
- **Until then, read CFUs from the draft files** (`data/cfu_pilot_2026-12-06/substrands/<module>.json`),
  not from `_data.json`. They will not appear in `_data.json` before 1.3.0 is agreed.
- **Lesson3 (David) is now a reader of `*_data.json`.** It rejects unknown fields, so a 1.3.0 file
  sent before Lesson3 accepts it would be refused. P1 will name Lesson3 in the 1.3.0 change issue and
  attach one sample file (Biology 3.1). No work for P2.
- #25's rollout order: Biology 3.1 L3 pilot, teacher check, then Biology and Physics; Chemistry after
  its structural answers; Maths after its pre/post. The 255 CFUs in section 1 cover more than #25's
  first step; that is drafting only, not release.

## 5. P2's own open items (carried from `STATUS.md`, Presentations row)

- Teacher check of the 12 pilot decks, and a PowerPoint Presenter View check.
- A Drive destination for decks is not set. Nothing goes to teacher Drive folders until Mark approves.
  Drive sync from this server is also not set up (the Drive connector failed; rclone is the likely route).
- Output size: a full grade is about 2 GB, above the 1 GB the outputs policy assumed.
- Cost: use the current figures in `STATUS_PRESENTATIONS.md` on the presentations branch, not the
  older $1.5 per lesson (October pilot, Sonnet authoring, live API). Latest: about $0.37 to $0.39 per
  lesson with Sol authoring (approved by Mark 2026-11-21) plus Sonnet 5.5 review, so about $270 plus
  repairs for 728 lessons. These are estimates: the Sol list price and batch discount are unverified.
  Mark's approval is needed for the budget, and for any run beyond the first batch.
- Guidance for Maths and other subjects.

## 6. What P1 will send P2 when answers come back

- Physics 3.2: decided 2026-12-08 (issue #27). P1 will tell P2 when the change is on `main`; do not build `phys_3_2` before that.
- Chemistry 1.4 decision: released with a count of lessons, or a new lesson with an issue first.
- Each non-structural batch of edits, as a content-only change note with the modules touched.
- Maths: guide outcome, then pre/post sets, then CFUs, then a go for Maths decks.
