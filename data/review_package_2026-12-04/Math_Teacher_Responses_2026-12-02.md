# Mathematics Grade 10: teacher responses (Mwatate Secondary, 2 Dec 2026)

Source: `Grade10_Mathematics_Teacher_Review_List.docx` (repo root; reviewers Esther Shete and Matilda Mwangasha). 24 items over the 14 current Mathematics modules (53 lessons; unit and lesson counts match `generators/data/math_*_data.js`).
This is a different list from the open items M1 to M4 and A1 (those were sent separately and are NOT answered here).

## Outcome: no unit is rejected; 4 edits (A to D) APPLIED 2026-12-05 on Mark's go-ahead

| # | Unit | Teacher answer | Action |
|---|---|---|---|
| 1,3,5,8,9,10,12,14,15,19,21,23 | all Strength items | Agree / no change | none |
| 2,6,17,20,22 | Extension items (number line, negative scale factor, vector subtraction, area under v-t graph, range/cumulative frequency/density) | Keep | none, stays in the lessons |
| 4 | math_1_3 time (8 vs 14-15) | More factorising practice needed; "can be done within the remaining lessons" | none to the module; spare KICD lessons used for practice |
| 3, 9 | math_1_2, math_2_3 | Spare KICD lessons usable for assessment and remedial work | none (note for pre/post: Maths pre/post is on hold) |
| 7 | math_2_2 digital devices for reflection | Not all schools have devices; share, project; a free geometry app if available | EDIT A: optional line (shared device / projection / app) |
| 11 | math_2_5 regular polygons to decagon | "Yes, add examples" | EDIT B: nonagon and decagon examples in Lesson 5 (real content change; cascades to quiz, FE check, summary table, decks) |
| 13 | math_2_6 dartboard / necklace projects | Run outside timetabled lessons | EDIT C: Lesson 10/11 wording: project is out-of-class work |
| 16 | math_2_8 vector games/videos | Agree, worth adding | EDIT D: optional line pointing to a video or game |
| 18 | Vectors I in Grade 10 | Yes, taught in all Grade 10 classes in Kenya | keep math_2_8; KICD summary table omits it, detailed design has it |
| 24 | Angle Properties of a Circle | Not taught in Grade 10 | no unit; closed (no build) |

## Status of the Essential Maths flag
`Grade10_reviews2/Grade10_Essential_Mathematics_Teacher_Review_List.docx` (dated 3 Dec) lists 13 Essential Maths units (e.g. 2.8 Commercial Arithmetic 1, 2.7 Volume and Capacity), which do not exist in Mathematics. It is a genuine Essential Maths review, not mislabeled. The `essmath_2_3` edits stay.

## Edits applied (2026-12-05, in `generators/data/`)
- A `math_2_2` L3, Model phase teacherMoves: optional shared-device / projector / geometry-app line (no extra lesson time).
- B `math_2_5` L5 Explain Part F: pairs get a regular heptagon, nonagon or decagon (side 4 m, apothem on the card): heptagon 58.1 m2, nonagon 5.49 m apothem 98.8 m2, decagon 6.16 m apothem 123.2 m2 (exact 98.9 and 123.1; accepted ranges given). Also overview, teacherMoves, formativeAssessment and UNIT.content. L5 quiz regenerated (live, 1 call, validator 0 failures). Numbers re-computed by script.
- C `math_2_6` L10: project is done outside timetabled lessons, not in place of the Lesson 11 test.
- D `math_2_8` L7, Model phase teacherMoves: optional video / vector game line, no extra time.
Rebuilt the four modules (link and consistency checks PASS), `validate_corpus.js` PASS, PDFs of the lesson sequence, summary table and final explanation rebuilt. Not committed. Lesson IDs unchanged. Quizzes for A, C, D lessons NOT regenerated (existing quizzes still valid; the changes add optional lines only).
