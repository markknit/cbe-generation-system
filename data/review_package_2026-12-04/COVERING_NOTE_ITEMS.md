# Covering note to teachers: running list of items (not yet drafted or sent)

Started 2026-12-05. Mark: "not yet" on drafting the note; this file only collects what it should say.
The 46-page letter (`Grade10_Teacher_Review_Recommended_Fixes.docx`) already contains the 14 retiming/trimming items; the note does not repeat them.

## 1. Lessons already revised (status line)
The recommended retimings are applied in six modules: bio_1_3 (L3, L7), phys_3_2 (L5, L8, L9), phys_1_4 (L8), phys_4_2 (L3, L4, L6), math_3_1 (L16), math_2_3 (L5 partly, L8). Teachers should answer the letter against the revised text. The earlier text is kept (git tag `backup/pre-wording-fixes-2026-12-05`), so any change can be reversed.

## 2. phys_3_2: metre-bridge practical (added by Mark, 2026-12-05)
- The letter asks: "Would you prefer the bridge as a separate practical lesson (the KICD sub-strand has 22 lessons, the module has 12)?" and "Do you have metre bridges/galvanometers for every pair?". It recommends "its own slot, e.g. a 40-minute practical or a lesson starter in a later lesson". It does NOT mention a spare period.
- Now in the lessons: L8 has a 2-minute teacher demonstration of ONE bridge reading (R = 10 ohm, l = 40 cm gives X = 6.7 ohm); the 50 cm and 60 cm readings are on the board; the homework stays.
- Checked 2026-12-05: L12 (Model Revision and Application) cannot carry the practical. It is exactly 80 min (8/17/20/10/25), teaches no new physics, and its Observe bench readings are the evidence for the Final Explanation. No other lesson has about 40 spare minutes.
- Default proposed: Option 1, a teacher-led practical in a spare period, with the L8 demonstration as the fallback. No change to the lesson plans.
- Option 2 only if teachers say there is no spare period: a new lesson after L8 (structural: L9-L12 become L10-L13, one new lessonId via `scripts/ids.js assign`, Summary Table and Final Explanation regenerated, one new Quick Check, pre/post lesson references, PDFs/index, a coordination issue because lesson numbers change).
- Open arithmetic: the letter says KICD 22 lessons vs 12 in the module; `UNIT.content` says "the same 22 periods". Not reconciled (12 double lessons would be 24 periods).

## 3. New items found while applying the retimings (not in the letter), now fixed 2026-12-05 (Mark: 'do the three fixes')
- math_2_3 L5: Explain was over-full and L6 has no slack. Fixed inside L5: Q1 and Q3 stay in class; Q2 (Wanjiku) and the Consolidation Check are now a printed take-home sheet (about 5 minutes), marked before Lesson 6. Explain is planned at about 9 minutes. Teachers can restore them in class if they prefer.
- phys_3_2 L6: now has a minute plan (13/28/22/6/11 = 80), including the 5-minute colour-code starter. Station time is tight (5 min per station, Stations A to D); the 8-minute KICD extension in Explain is the first thing to drop if time is short. Teachers to confirm it fits.
- phys_4_2 L4: the Quick Check question about Mars was replaced by one on what a constant T^2/r^3 tells us (uses Earth, taught in class). Mars/Jupiter stay optional homework. The question was edited by hand, not regenerated.

## 4. Pre/post assessments (design question, one question for all sets)
In the three-part design (T/F lines, a BEST item, a BEST-reason item), statements in one part hint at the answers to later parts of the same question. The teacher-approved Physics Pressure v1 has the same property, so it is the design, not the individual sets. Ask whether to keep the design or make the parts independent (about 20 wording edits across the five reviewed sets, two of which flip T/F keys, and Pressure would need the same).

## 5. Added 2026-12-05 (late night): second round of safe edits (retime3), applied
Also revised, beyond section 1: bio_1_2 (L9 minutes, iodine fallback in L3/L5), bio_2_3 (L6 retimed, one CER per group, collision explanation now a teacher prompt), phys_3_2 (KSh 25 labelled an assumed teaching figure in L10/L12; L7 safety fallback), math_3_2 (M4-3.2L5 seat value labelled an estimate; M5-2 retimed), math_2_6 (L11 retimed). Not applied, teacher choice: phase minutes in lessons that have none (BIO-05b/c, PHYS-09, M6-1), invented lamp readings (PHYS-17), limewater alternative (BIO-14). Full list: `LEDGER_2026-12-05.md`.

## 6. Biology provisional time plans (BIO-05b/c), applied 2026-12-05
Every Biology lesson that lacked per-phase minutes now ends its first phase's teacher moves with 'Provisional time plan (to be confirmed by teachers): ... = 40/80 minutes.' (73 lessons; 12 already had valid plans). Derived from the minutes already in each lesson; the rest is estimate. Ask teachers to confirm or correct them.
- OVERFULL by existing figures: bio_2_1 L8 (about 85 of 80), bio_2_2 L7 (82), bio_2_2 L8 (74, no room for unstated moves).
- Text conflicts: bio_2_2 L3 (Observe 25 min in learner text, 15 in teacher moves); bio_2_2 L5 (Predict 3 vs 5 min); bio_1_3 L11 (the same 12 construction minutes counted in Observe and Explain; plan puts them in Explain).
- bio_2_2 L10: teachers choose whether Model Building keeps 26 of 80 minutes (BIO-05b).
- Most estimated (least stated minutes): bio_1_2 L1/L3/L4; bio_2_1 L3/L6/L7; bio_3_1 all 8; bio_3_2 L2/L3/L7/L12; bio_3_3 L1/L4/L6/L7/L9/L11; bio_2_3 L1/L7.
