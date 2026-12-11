# CFU design handoff: P1 to P2 (2026-12-09)

Why: Mark reviewed the first presentation pilots. CFU placement and quantity did not follow the instructions Mark gave. This document restates those instructions, says how P1's CFU files map onto them, and says which CFUs to build. **It overrides section 3 "Rules for decks" of `HANDOFF_P1_TO_P2_2026-12-08.md`, which said a lesson can have two CFUs. That was wrong for 40-minute lessons.**

## 1. The instructions (originals are in `cfu_design_sources/`; read them, do not rely on this summary alone)

| File | What it is | Priority |
|---|---|---|
| `Lesson_Sequence_Package_Guide_for_Mark.docx` (4 Dec) | The lesson sequence is the master; a CFU not in the lesson sequence does not appear in the deck. Rules, the check block format, and the **two-slide design** (section 6). | Newest. Wins on slide design. |
| `CFU-updates.docx` (Mark, earlier) | Steps 1-7: big ideas, how many, where, exit ticket, notes, "Lesson at a glance" stops. Worked example: Biology Animal Nutrition Lesson 7. | Wins on how many and where. Its single-slide "two-tier" layout (Step 5) is superseded by the two-part template. |
| `SeaVuria_CFU_TwoPart_Mockup_v3.pptx` | The approved slide template. Copy it exactly; change only the question, options and notes. Layout example only; its butterfly question must not be used (it repeats a pre/post item). | Template. |

## 2. Rules, in one list

1. **One CFU per big idea.** A big idea is something the rest of the lesson depends on. Facts, vocabulary and activity steps are not big ideas.
2. **Count: 40-minute lesson = 1 CFU. 80-minute lesson = at most 2.** A lesson may have none. Never two CFUs within 15 minutes of each other.
3. **Placement:** right after the activity that builds the big idea, before the next activity that depends on it. Test: "if half the class got this wrong, would the next activity fall apart?"
4. **Never a CFU (no slide, no label):** predictions; partner talk; Driving Question Board notes and votes; written work the teacher already collects and scores (Claim-Evidence-Reasoning). **No CFU right after a CER.** The CER is the check.
5. **Exit ticket (optional):** one question, 2 minutes, on paper, labelled "EXIT TICKET", never "CHECK FOR UNDERSTANDING". It does not count toward the CFU limit. P1 does not supply exit tickets; write one only if you want, from the lesson's last big idea, and never repeat a pre/post item.
6. **Two slides per CFU, same look in every deck** (copy the template):
   - Slide 1 "STOP - CHECK FOR UNDERSTANDING", label "PART 1 OF 2: ANSWER", question, options A-D, timer 1:30 "Think, then show", line "Think quietly. When I say 'show me', everyone shows at once." No reason row.
   - Slide 2 "STOP - WHY DID YOU CHOOSE THAT?", label "PART 2 OF 2: REASON", question repeated, timer 2:30, frame "I chose ___ because ___.", steps: tell your partner (1 min), share with the class (1 min), show me again (30 sec). **Total target 4 minutes (Mark, 2026-12-09, replacing the template's 2:00 + 3:00). Both parts stay.**
   - The banner colour is used for nothing else in the deck. Letter cards or 1-4 fingers; no devices.
7. **Speaker notes, in this order.** Slide 1: TIME, BIG IDEA BEING CHECKED, DO, LOOK FOR (correct answer), WHAT EACH WRONG ANSWER MEANS (with codes), NEXT. Slide 2: PURPOSE, DO, LOOK FOR (the reasoning behind each answer), IF... (about 8 in 10 correct: say why in one sentence and move on; many wrong: a specific 3-5 minute reteach, then one similar question; class split: pair a correct with an incorrect learner for 1 minute, then show again). The teacher does not reveal the answer until after slide 2. **Time lines in the notes: slide 1 "TIME: 1.5 min", slide 2 "TIME: 2.5 min".** **Skip allowance (accepted in principle by Mark, 2026-12-09):** if about 8 in 10 are correct on slide 1, the teacher may give the answer and the reason in one sentence and skip slide 2; say so in the slide 1 NEXT line.
8. **Hidden "Lesson at a glance" slide:** list the big idea(s) and mark each stop in the timeline, e.g. "STOP at minute 47 - CFU on digestion vs absorption". P1 files give where (`when`), not minutes; you work out the minute from the lesson timeline in the lesson plan, and check rule 2's 15-minute gap yourself. If two stops are under 15 minutes apart, build the first and report the second.
9. **Language:** Kenyan contexts, plain English, British spelling, only vocabulary taught so far.

## 3. How P1's CFU files map to the slides

Source: `data/cfu_pilot_2026-12-06/substrands/<module>.json`, joined on `lessonId` (never lesson number).

| P1 field | Goes where |
|---|---|
| `when` | Position of the two slides: immediately after that activity, before `nextActivity`. Also the "STOP at minute" line. |
| `bigIdea` | Notes BIG IDEA BEING CHECKED, and the "Lesson at a glance" big-idea list. |
| `question`, `options`, `answer` | Slide 1 and slide 2 (question repeated). Keep option order and wording. |
| `code`, `codeText`, `wrong` | Notes: LOOK FOR / WHAT EACH WRONG ANSWER MEANS ("Targets misconception M3: ..."). |
| `correctNote`, `reasonLooks` | Notes: LOOK FOR (slide 1 and slide 2). |
| `ifs` | Slide 2 notes IF... (the three cases above). |
| `prepostCheck`, `teacherCheck` | Not for learners. Keep in the build log; do not put on slides. |

Do not invent CFUs, change wording, or add CFUs the plan below does not list. Do not copy CFUs into lesson data (#25 is still open).

## 4. Which CFUs to build now: `CFU_PLACEMENT_PLAN_2026-12-09.csv` (UPDATED 2026-12-09 evening, P1 fixes applied)

One row per CFU (433 rows, 40 units).

- **`BUILD` (380 as of 2026-12-09 evening; the CSV is authoritative): build it.** These are exactly the `cfus` list in each `substrands/<module>.json`.
- **`RESERVE (do not build)` (50):** now in a separate `reserveCfus` list in the same JSON, with a `reserveReason`. They are second CFUs in 40-minute lessons (rule 2 allows 1). Do not build them. P1 chose which CFU to keep per lesson by reading the lesson (the one whose idea the next activity depends on). Mark can swap any pair.
- **After-CER CFUs: fixed.** The 12 that sat after a scored CER were moved to before the CER (`when`, `nextActivity`, `phaseTag` changed; question and options unchanged): bio_1_2 L6, bio_2_1 L8, chem_1_3 L2 and L4, chem_1_4 L10, chem_3_1 L4, phys_2_1 L3 and L11, phys_3_2 L6 and L10, phys_3_4 L7 and L9. The first-listed CFU-versus-CER duplications in chem_1_3 L4 and chem_3_1 L4 are flagged for Mark in `teacherCheck`.
- Machine check run: no 40-minute lesson has more than one BUILD CFU and no 80-minute lesson more than two; no BUILD `when` has CER before the "before" clause. P1 estimated the 15-minute gaps from the lesson phase times; they are approximate. If a BUILD CFU still looks misplaced when you read the lesson, build the deck without it and report it as a `needs:p1` item.
- Maths: 118 BUILD, 37 RESERVE.

## 5. Maths is released

**Update 2026-12-10 (Mark):** the Maths pilot pre/post is the Core paper only. The Maths CFUs follow the Core lesson plans, so none changes. A Core-only teacher guide for Indices and Logarithms is `data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v3/Mathematics_Indices_and_Logarithms_PrePost_TeacherGuide_Core_v3.docx`; the two-paper guide stays beside it.

All 14 Maths units are released for decks from the `KEEP` rows. Maths teachers have not reviewed the content yet (time zones); Mark accepts that a unit may be reworked and P1 will send a change notice. Known Maths cautions: `math_2_4` CFUs L2 and L4 use table values from the lesson; `math_2_6` lessons use a calculator; `math_2_8` column-vector notation differs between lessons (CFUs use "(x over y)"). Maths diagrams: black and white only.

## 6. What to send back

- Post on the coordination repo (label `needs:p1`) for any CFU you cannot place, any `KEEP` that looks wrong, and any lesson where the 15-minute gap fails.
- Send Mark, before rebuilding the other decks, the same thing CFU-updates asks for: for the first lesson you rebuild, the list of big ideas, where each CFU goes, and the slide layout. Suggested: Biology Animal Nutrition Lesson 7, the worked example.

## 7. Open questions and pending reviews

See `CFU_OPEN_QUESTIONS_2026-12-09.md` (summary) and `CFU_OPEN_QUESTIONS_2026-12-09.csv` (184 teacher checks, one row each, with who answers). Build now; carry the notes in your build log; do not put them on slides. All 380 BUILD CFUs are drafted by P1 and not teacher-reviewed.

## 8. IDs: what carries them, and how to enforce them

- **Lesson plans:** every `*_data.json` has `META.unitId` and every lesson a `lessonId` (all in the ledger; `node scripts/ids.js check` passes).
- **CFUs:** every `substrands/<module>.json` now has a top-level `unitId`, and every CFU (BUILD and RESERVE) has a `lessonId`. The placement CSV has a `unitId` and a `lessonId` column.
- **Pre/post sets:** the Teacher Guide and Build Log carry the `unitId` (and the lessonIds in the build log); the booklets carry it in footers. (On 2026-12-09 P1 fixed wrong footers in four sets that had copied the Moments and Equilibrium ID.)
- **Not yet:** the built Quick Check and Answer Key files do not carry IDs inside them (#23; ship `<prefix>_quiz.json` beside them and join on `lessonId`).
- **Enforce it:** run `python3 scripts/check_cfu_ids.py [--prepost]` from the repo root. It fails if a CFU file has no active `unitId`, or a CFU's `lessonId` is not an active lesson of that unit, or a pre/post set has no valid unit ID. P2: put `unitId` and `lessonId` at the top level of every `L<n>.spec.json` and `L<n>.aids.json` (Lesson3 reads them there) and fail your own build if a deck's `lessonId` is missing from its unit's lessons. Join on `lessonId`, never on lesson number.
