# P1 to P2 handoff: presentations (supersedes START_LIST_FOR_P2.md)

Date: 2026-12-08. From: P1 (lesson plans, CFUs, pre/post). To: P2. Copy: P0.
State of `main`: `c8db24f1` (pushed). Source of truth: `STATUS.md` (main). Run `git merge main` on `presentations` first.
Authority: Mark said on 2026-12-08 that P2 may start on anything that is not blocked. That lifts the 2026-10-26 hold for
the units in section 1 only. Mark's approval is still needed for the budget beyond a first batch, and before anything
goes to teacher Drive folders (see section 7).

## 1. Build these (26 units, 271 lessons, 278 CFUs)

| Subject | KICD no. | Repo module | Unit | unitId | Lessons | CFUs |
|---|---|---|---|---|---|---|
| Biology | 1.2 | bio_1_2 | Chemicals of Life | ARES-U-AMR2VCEA | 9 | 10 |
| Biology | 1.3 | bio_1_3 | Cell Structure and Specialisation | ARES-U-XK78A8Y5 | 12 | 12 |
| Biology | 2.1 | bio_2_1 | Plant Nutrition | ARES-U-H3E699PQ | 10 | 9 |
| Biology | 2.2 | bio_2_2 | Plant Transport | ARES-U-VYKTWJN3 | 10 | 13 |
| Biology | 2.3 | bio_2_3 | Plant Gaseous Exchange and Respiration | ARES-U-VNGP9H6M | 12 | 11 |
| Biology | 3.1 | bio_3_1 | Animal Nutrition | ARES-U-X83ZZ3M6 | 8 | 6 |
| Biology | 3.2 | bio_3_2 | Animal Transport | ARES-U-23FDVSVG | 12 | 13 |
| Biology | 3.3 | bio_3_3 | Animal Gaseous Exchange and Respiration | ARES-U-D184MV8J | 12 | 10 |
| Physics | 1.1 | phys_1_1 | Pressure | ARES-U-B8G4F4X9 | 7 | 10 |
| Physics | 1.2 | phys_1_2 | Mechanical Properties of Materials | ARES-U-TSC48A4C | 6 | 9 |
| Physics | 1.3 | phys_1_3 | Temperature and Thermal Expansion | ARES-U-0YH16NKS | 6 | 8 |
| Physics | 1.4 | phys_1_4 | Energy, Work, Power and Machines | ARES-U-HRG76MSH | 10 | 11 |
| Physics | 1.5 | phys_1_5 | Moments of Equilibrium | ARES-U-E8W8B39W | 6 | 10 |
| Physics | 2.1 | phys_2_1 | Properties of Waves | ARES-U-B2QMTTJD | 12 | 12 |
| Physics | 3.1 | phys_3_1 | Radioactivity and Stability of Isotopes | ARES-U-AG5643JF | 7 | 11 |
| Physics | 3.2 | phys_3_2 | Current Electricity | ARES-U-HN7PGAX8 | 12 | 12 |
| Physics | 3.3 | phys_3_3 | Introduction to Electronics | ARES-U-80C56AHZ | 7 | 9 |
| Physics | 3.4 | phys_3_4 | Electrostatics | ARES-U-P3KAEX37 | 9 | 10 |
| Physics | 4.1 | phys_4_1 | Greenhouse Effect and Climate Change | ARES-U-HFM0YJ1E | 6 | 9 |
| Physics | 4.2 | phys_4_2 | Introduction to Space Physics | ARES-U-0GB9AHMN | 8 | 11 |
| Chemistry | 1.2 | chem_1_2 | The Atom | ARES-U-7YK2GDEW | 9 | 11 |
| Chemistry | 1.3 | chem_1_3 | The Periodic Table | ARES-U-7PSVF3C2 | 16 | 17 |
| Chemistry | 1.4 | chem_1_4 | Chemical Bonding | ARES-U-QFS7SY7H | 13 | 11 |
| Chemistry | 1.5 | chem_1_5 | Periodicity | ARES-U-FXSZEXTM | 34 | 15 |
| Chemistry | 2.1 | chem_2_1 | Introduction to Salts | ARES-U-4JK52F6R | 8 | 9 |
| Chemistry | 3.1 | chem_3_1 | Acids and Bases | ARES-U-WMXG5N1H | 10 | 9 |

Suggested order: Biology and Physics first; Chemistry after; chem_1_5 last (section 5). Updated 2026-12-08 evening: chem_1_4 is now released (see section 5).
"KICD no." is the sub-strand number to use on documents. Repo module names go in the build log only.

## 2. Do NOT build

| Unit | Why |
|---|---|
| All Mathematics (14 units) | NOT YET. Design settled 2026-12-08 (Maths team): one test per sub-strand, Core and Essential papers (guide v0.4, no clusters). Maths CFUs and the other 13 sets are being built by P1 from 2026-12-08 evening, on Mark's go ahead of the Maths team's review (a redo is possible). Start Maths decks only when P1 releases a unit (section 6). `math_1_2` pilot v3 exists but is unreviewed. |
| chem_1_1 Introduction to Chemistry | Introduction sub-strands are not built unless SeaVuria asks. |
| General Science, Essential Maths, Core Maths | Out of scope this round. |
| Grade 11 | Not in scope. |

## 3. Numbering and how everything connects

- **Permanent IDs.** `unitId` = `ARES-U-` + 8 characters. `lessonId` = `ARES-L-` + 8 characters. Quiz ID = `ARES-Q-<suffix>`.
  They are minted once (ledger `data/id_ledger.json`, tool `scripts/ids.js`) and never change or get reused. Lesson
  numbers can change (a lesson can be split or renumbered); the `lessonId` does not.
- **Join on `lessonId`, never on lesson number.** Lesson numbers can change; `lessonId`s do not. (Physics 3.2 was split into 13 lessons on 2026-12-08 and the split was reversed the same day on the Physics leads' answer; `ARES-L-RP25AY1C` is retired in the ledger. Rebuild nothing from the 13-lesson version.)
- **Carry both IDs in every deck file** (coordination issues 15 and 23). Name files with the KICD number and unit title.
- **Where each piece lives (all keyed by `lessonId`):**

| Piece | File | Joined by |
|---|---|---|
| Lesson plan data (the contract, read-only for you) | `data/outputs/v2/<Subject>/SS<n.n>_<Unit>/<Prefix>_data.json` (source: `generators/data/<module>_data.js`) | `META.unitId`, `LESSONS[].lessonId` |
| Quick Check quiz (separate file, separate deck) | `.../<Prefix>_quiz.json`, entries have `lessonId`, `quizId`, `number` | `lessonId` |
| CFU drafts | `data/cfu_pilot_2026-12-06/substrands/<module>.json` (index: `MANIFEST.json`) | each CFU has `lesson` (number, informational) and `lessonId` (use this) |
| Pre/post sets (pretest and posttest, same test) | `data/pre_post_assessments/<Subject>_<Unit>_v2/` (4 docx) | by unit; CFU `prepostCheck` names the item it relates to |

- **CFU shape** (each entry): `lessonId`, `phaseTag`, `when` (where in the lesson), `nextActivity`, `bigIdea`, `code` and `codeText`
  (misconception code from the pre/post set), `question`, `options` (A-D), `answer`, `correctNote`, `wrong` (one code per wrong option),
  `reasonLooks`, `ifs` (what the teacher does at about 8 in 10 correct, and when many choose wrong), `prepostCheck`, `teacherCheck`.
- **Rules for decks:** one MCQ per CFU; two slides per CFU; speaker notes about 100 words. A lesson can have 0, 1 or 2 CFUs
  (for example phys_3_2: L1 and L12 have none, L7 and L9 have two). Place a CFU where its `when` says. A CFU never repeats a pre/post item.
- **Do not copy CFUs into lesson data.** Issue #25 (optional `checksForUnderstanding` field, schema 1.3.0) is not agreed.
  `needs:p2` and `needs:p3` are still set and P2 has not replied. Please answer on #25: can decks read this shape? Until then read the
  draft files above. Lesson3 (David) reads `*_data.json` strictly and refuses unknown fields, so nothing changes in lesson data until 1.3.0 is agreed.
- **Do not use** `data/cfu_pilot_2026-12-06.zip` (stale; still has removed chem_1_1 files). Read the folders.

## 4. Caveats for every unit

1. **Provisional wording.** About 127 non-structural teacher items are still out for review. Build from `_data.json`; rebuild in place when
   P1 posts a content-only change note.
2. **Provisional time plans.** All 72 Biology phase-minute plans and many Physics lessons (PHYS-09) are provisional. Do not hard-code minutes beyond the lesson data.
3. **Invented teaching data.** Illustrative numbers and readings are labelled assumed or illustrative. Keep the labels on slides.
4. **CFUs are drafts.** All are `drafted_v2`, none teacher-checked. Read `teacherCheck` in each file. Pre/post sets are not teacher-reviewed either.
5. **Lesson data is read-only on `presentations`.** Report problems to P1 as an issue.

## 5. Unit-specific caveats

**Biology**
- bio_3_1 L3: the aphid claim is unconfirmed by the Biology lead. The CFU is marked "do not release until confirmed". Hold that slide.
- bio_2_3 L4 and bio_3_3 L2 (BIO-14): the limewater recipe depends on slaked lime being available. Teacher choice open.
- bio_2_2 L8: class data card numbers; teachers may ask to show direction only. bio_2_2 L10: provisional 8/17/19/10/26 minute plan.
- bio_1_3 L3 and L7: timing questions open (wet mount in 12 min; split Part B).
- bio_1_3: P2's pilot decks are labelled "Biology 1.1 Cell Structure". P1 believes this is repo `bio_1_3`. Confirm before rebuilding. The bio_1_3 pre/post set is a new build, not the teacher-reviewed exemplar (v0.3, held in Drive; not yet received). Its CFUs may change if the exemplar replaces it.
- bio_1_2: blood glucose data have no source. Keep labelled illustrative.

**Physics**
- phys_3_2 (12 lessons, as before): Physics leads decided 2026-12-08 (Option A) to keep Lesson 9 as ONE 80-minute lesson. `main` was restored to the 12-lesson version; if you merged `main` between `c68c4af9` and the reversal commit, discard anything built from the 13-lesson plan. L9 now says: if time runs short, move the solar home system discussion to homework; the 1.0 A safety limit stays. The metre bridge stays a teacher-led practical in a spare period with its own worksheet (draft, `data/outputs/v2/Physics/SS3.2_Current_Electricity/practical/`); do NOT make a slide for it and do not add it to the deck sequence. Internal-resistance readings are illustrative (PHYS-17); V = E - Ir is stated in L9 Model Building; the teacher should say it before the CFU.
- phys_4_1 and phys_4_2: facts flagged NEEDS_SOURCE (Lewis Glacier areas, Lake Victoria rise, Kenya sector percentages, KSA founding and launch years, Sputnik size, CME speed). Do not show them as facts. phys_4_2 L3 video choice open (PHYS-05).
- phys_3_1: internal numbering may differ from KICD numbering. Check before naming files.
- phys_1_4 L8 and phys_4_2 L3/L4/L6 were retimed on 2026-12-05; use current data.
- PHYS-N-16 awaits the Physics lead. phys_3_3, phys_3_4 and others: PHYS-17 (invented readings) is a teacher-choice item. Keep labels.

**Chemistry**
- chem_1_4 (13 lessons, 11 CFUs; released 2026-12-08): Chemistry teachers chose NO new lesson, and Mark confirmed for them that the existing lessons already build the structures (L3 NaCl lattice model, L4 Lewis structures and graphite panel, L6 metallic diagram, L10 resultant structures). CFUs cover L2, 3, 4, 6, 8, 9, 10, 11, 13; none for L1, 5, 7, 12. Open items: L5 iodine note says both "loose stopper" and "sealed container" (SoW owner to decide; iodine is a teacher demonstration or video only, never a learner activity); L8 control beaker must use distilled or rain water; the Q7 melting-point row for solid X is invented ("sample data"); KICD says 26 lessons, the unit has 13. Do not show lattice energy, London dispersion, dipole-dipole forces, bond angles or coordination numbers.
- **Chemistry numbering (issue #28):** name files with the KICD number: Acids and Bases (chem_3_1) is 2.1 and Introduction to Salts (chem_2_1) is 2.2. Keep `unitId` in each file. Do not rename repo folders.
- Silver nitrate stays for the chloride test (teachers' note says KNEC schemes may name lead(II) nitrate; learners do not handle it). Keep chlorine and Li/Na demonstrations as written.
- chem_1_5 (34 lessons): wording changes decided but not yet applied in L3, L4, L17, L18, L28, L29, L30. Build these lessons last or wait for P1's notice. 12 of 34 lessons have no pre/post line; only 15 CFUs cover 34 lessons. Silver nitrate stays.
- chem_1_3: L13 retime pending. Property tables are labelled "illustrative values". The pre/post line 4a ii uses strontium (beyond the first 20 elements); it does not affect decks.
- Chemistry titles may change; IDs and paths will not.
- chem_1_2, chem_2_1, chem_3_1: no unit-specific holds.

## 6. What P1 will send you

- Content-only change notes per batch of teacher answers, naming the modules touched.
- Chemistry 1.4 decision (released as-is, or a new lesson with an issue first).
- Notice when chem_1_5 wording changes are applied.
- Maths: P1 is building the sets and CFUs unit by unit. Each unit will be announced as released, with its CFU file. Do not start a Maths deck before that notice. Maths teachers' review is running in parallel, so a unit may be reworked after release.
- Please post on the coordination repo (label `needs:p1`) when you find a data problem or need an interface change.

## 7. Your own open items (from `STATUS_PRESENTATIONS.md` and `STATUS.md`)

- Teacher check of the 12 pilot decks and a PowerPoint Presenter View check.
- No Drive destination for decks is set, and Drive sync from this server is not working (connector failed; rclone is the likely fix; Mark parked it). Nothing goes to teacher folders until Mark approves.
- Outputs are gitignored and shared via Drive; only a small sample may be committed under `data/outputs/presentations/_samples/`.
- Output size: a full grade is about 2 GB, above the 1 GB the policy assumed.
- Cost: current estimate about $0.37 to $0.39 per lesson (Sol 6.2 authoring, approved by Mark 2026-11-21, plus Sonnet 5.5 review), about $270 plus repairs for 728 lessons. These are estimates; the older $1.5 figure was the October Sonnet pilot and is superseded. Get Mark's approval for the budget and for any run beyond the first batch.
- Do not change shared pipeline files without a note in `STATUS_PRESENTATIONS.md` and Mark's approval.
