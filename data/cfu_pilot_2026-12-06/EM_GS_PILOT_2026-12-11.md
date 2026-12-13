# Essential Maths + General Science pilot: pre/post + CFUs (P0 brief 20261211T220723Z-P1)

Built 2026-12-11 by P1 on local `main`. Pilot units only: `essmath_1_2` (Indices, ARES-U-C1DF7840) and `gensci_1_2` (The Cell, ARES-U-F70TQH4K).

## What was built

| Unit | Pre/post folder | Paper | CFUs |
|---|---|---|---|
| essmath_1_2 | `data/pre_post_assessments/Essential_Mathematics_Indices_v3/` (TeacherGuide, Essential QuestionBooklet + AnswerSheet, BuildLog) | one Essential paper, 30 min, no calculator, no tables; 18 circled lines + W2 = 21 points | `substrands/essmath_1_2.json`: 7 (L1 to L7; L8 independent audit has none) |
| gensci_1_2 | `data/pre_post_assessments/General_Science_The_Cell_v2/` (QuestionBooklet, AnswerSheet, TeacherGuide, BuildLog) | 30 min; 18 circled lines + 4c = 21 points; codes M1 to M8, SF | `substrands/gensci_1_2.json`: 9 (L1 to L9; L10 digital sources, L11 claim audit, L12 independent audit have none) |

Builders (all in `source/`): `prepost_v3_essmath_1_2.py` + one-paper wrapper `prepost_v3_ess_single.py` (shared engine unchanged); `prepost_v2_gensci_1_2.py` (new, from scratch, Core science v2 layout, docx helpers from the maths engine); `cfu_essmath_1_2.py`; `cfu_gensci_1_2.py` (has its own rule-7 / shape / length check). Codes: `prepost_v3_essmath_1_2_codes.json`, `prepost_v2_gensci_1_2_codes.json`. One CFU per 40-minute lesson (Mark's rule, 2026-12-09). `MANIFEST.json` and the P2 placement plan CSV were NOT touched.

## Checks (final run)

- `prepost_check_maths.py … --papers essential --unit-id ARES-U-C1DF7840`: 0 FAIL, 0 WARN, 119 PASS.
- `prepost_check.py … --version v2 --lines 17-18 --unit-id ARES-U-F70TQH4K`: 0 FAIL, 0 WARN, 34 PASS (answer sheet 1 page, booklet 2 pages).
- `cfu_math_validate.py essmath_1_2`: OK (max similarity to a pre/post text 0.45). gensci CFU check: 0 FAIL (max 0.67).
- `check_cfu_ids.py --prepost`: PASS (42 CFU files, 449 CFUs).
- Correct option is never the strictly longest in the 16 new CFUs (stricter than the existing set, where 144 of 396 break it).

## Codex_ files

The `Codex_` prefix is in `META.filePrefix` of the data files, so it is current by design. The exported `*_data.json` in `data/outputs/v2/` matches `generators/data/<module>_data.js` for both units except `resourceLinks` (added at render), so the Codex_ outputs reflect the current lesson data. The docx were built 2026-11-13; lesson content has not changed since (only the IDs added 2026-12-04, which are in the json).

## Independent review (subagent, read-only) and fixes

No wrong key, no wrong science, no defensible second answer in either unit. Fixes applied:

1. EM P3 option D (10⁶): code M1 → M4 (changes the base), build-log line updated.
2. EM A3 stem: "(an invented count)" removed from the learner paper (stays in the build log).
3. GS Q3 stem: the leaf-cell micrograph now lists "a few mitochondria" (it had accidentally supported the M4 distractors 3b D and 3c A). Source: plant cells contain mitochondria (KLB/KICD cell structure; Lesson 7 "plants respire too").
4. GS 2b key: "The root grows in the dark soil…" → "Root cells grow away from light and do not make food…" (school onion roots are often grown over water in light).
5. GS Q4 table: "Many millions" → "Millions or more" (a mouse has billions of cells).
6. GS question map: outcome e) marked "partly" (a written chain, not a drawn concept map).
7. GS CFU L6 option C (cell wall makes proteins): code M4 → M5.

Not applied: EM S1 codes both "Always" and "Never" as M4 (reviewer: "Never" is closer to M3). The shared Maths engine stores one code per Always/Sometimes/Never item for all 14 Maths sets; splitting it is an engine change outside this brief. GS CFU L3 option B gloss (M2) kept: the reviewer called it acceptable.

## Scaling note

- **Cost:** no API spend (authored in the Claude Code session; no Anthropic API or Codex calls; Codex usage 0%). The review subagent used about 106k tokens for two units.
- **Time:** gensci_1_2 pre/post + CFUs + review + fixes took about 15 minutes of session time after reading the lesson data. essmath_1_2 was mostly done in the interrupted run, so its time is not measurable. Estimate: 20 to 30 minutes per unit including the review, with most of the time spent reading the lessons. That means about 9 to 12 hours for the 26 units left, in batches of 3 or 4 units per run, with one review subagent per batch.
- **Differences from Core that may need Mark:**
  1. GS has no v1 science set to edit. `prepost_v2_gensci_1_2.py` is a fresh generator, reusable for every GS unit by changing only its content tables. The science checker needs `--lines 17-18`.
  2. EM papers are one paper (no Core paper), so they use `prepost_v3_ess_single.py`. The two-paper guide does not describe this case.
  3. GS and EM lessons depend on companion cards (CL1 to CL14, IX1 to IX8) that are not in `generators/data`, so items can be checked only against the lesson text.
  4. Every EM and GS lesson is 40 minutes, so each unit has at most one CFU per lesson. Final, audit and digital-only lessons get none.
  5. GS lessons stress the limits of evidence ("not resolved is not absent"). The test follows the KICD outcomes and keeps one evidence line per question.
  6. File names in `data/outputs/v2` keep the `Codex_` prefix. (The subtitle "OpenAI-only evaluation" was removed on 2026-12-11, Mark via P0 brief 20261211T230913Z-P1.) Whether teacher-facing files keep that prefix is still open (STATUS).
  7. EM S1-type coding: see "Not applied" above.
- **Count check:** the brief says 11 EM units remain. There are 13 EM units on disk, so 12 remain after essmath_1_2. GS: 16 on disk, minus gensci_1_1 (skipped) and gensci_1_2, leaves 14.
- **Build order (suggested; KICD order within strand, smaller units first where it helps):**
  - EM (12): essmath_1_1 Real Numbers (8), 1_3 Quadratic Equations I (9), 2_8 Commercial Arithmetic 1 (9), 2_5 Area of a Part of a Circle (10), 3_2 Probability I (10), 2_2 Reflection (11), 2_4 Area of Polygons (11), 3_1 Statistics I (11), 2_1 Similarity and Enlargement (12), 2_3 Trigonometry (12), 2_6 Surface Area of Solids (12), 2_7 Volume and Capacity (12).
  - GS (14): gensci_1_3 Nutrition in Animals (13), 1_4 Transport in Plants (12), 1_5 Respiration (12), 1_6 Plant Growth and Development (12), 1_7 Microorganisms (12), 2_1 The Periodic Table (15), 2_2 Chemical Families (12), 2_3 Chemical Bonding (14), 2_4 Acids Bases and Salts (10), 2_5 Rates of Reactions (13), 3_1 Turning Effect of Force (12), 3_2 Linear Motion (13), 3_3 Waves (13), 3_4 Magnetism and Electromagnetic Induction (15).
  - Units with diagrams or calculations (EM 2_x geometry, GS 3_x physics) need the no-calculator and no-diagram rules worked out first: an EM geometry unit should be the next pilot.

---

# Batch 1 (brief 20261211T222126Z-P1, 2026-12-11)

Pilot release first: essmath_1_2 (7 CFUs) and gensci_1_2 (9 CFUs) were added to `MANIFEST.json` and the placement plan (commit 905708b0; 16 rows, 0 violations). The batch-1 units below are **not** in MANIFEST or the plan yet. Note: `regen_placement_plan.py` reads every `substrands/*.json`, so the next regen will pick them up unless they are excluded.

## Units built

| Unit | Unit ID | Lessons | Pre/post folder | Pre/post check | CFUs | CFU check |
|---|---|---|---|---|---|---|
| essmath_2_5 Area of a Part of a Circle | ARES-U-NBGMVY5B | 10 | Essential_Mathematics_Area_of_a_Part_of_a_Circle_v3 | 0 FAIL, 0 WARN, 119 PASS | 9 (L1–L9; L10 none) | validate OK, max ratio 0.62 |
| essmath_1_1 Real Numbers | ARES-U-K9X64NKT | 8 | Essential_Mathematics_Real_Numbers_v3 | 0 / 0 / 119 | 7 (L1–L7; L8 none) | OK, 0.67 |
| essmath_1_3 Quadratic Equations I | ARES-U-BRYNC4W6 | 9 | Essential_Mathematics_Quadratic_Equations_I_v3 | 0 / 0 / 119 | 8 (L1–L8; L9 none) | OK, 0.75 |
| gensci_1_3 Nutrition in Animals | ARES-U-QC2PHNRP | 13 | General_Science_Nutrition_in_Animals_v2 | 0 / 0 / 34 (`--lines 17-18`) | 10 (L1–L10; L11–L13 none) | FAIL 0, worst 0.74 |
| gensci_1_4 Transport in Plants | ARES-U-XNSQEQEH | 12 | General_Science_Transport_in_Plants_v2 | 0 / 0 / 34 | 10 (L1–L10; L11–L12 none) | FAIL 0, worst 0.65 |

Every pre/post set has 18 lines and 21 points. EM papers are one paper with no calculator and printed tables. `check_cfu_ids.py --prepost`: PASS (47 files, 493 CFUs). Self-rule also checked: no CFU key is the strictly longest option; questions are at most 115 characters and options at most 85.

## EM geometry rules (worked out on essmath_2_5; apply to every EM 2_x unit)

1. No calculator. Where a value is needed, use π = 22/7, printed in the stem, with radii that are multiples of 7 (7, 14, 21, 1.4). Otherwise the answer stays in terms of π.
2. Angles are simple fractions of 360°: 45°, 72°, 90°, 120°, 135°.
3. A segment's triangle is used only when the central angle is 90° (area ½ × r × r). No sine values.
4. No diagrams. Every shape is described in words (centre O, radius, angle, chord AB). Learners may sketch on the back of the answer sheet.
5. "Which working" items set up a formula without evaluating it, so they test method rather than arithmetic.
6. A given chord is "about 14.1 cm", so that using it as the radius can be coded (M9).
7. Checking: the builder's EXTRA_VERIFY re-works every key and numeric distractor in exact Fraction arithmetic. `prepost_check_maths.py` checks structure, codes, letters, the no-calculator wording and colour language.

## Engine changes (pilot files unchanged)

- `prepost_v3_ess_single.py`: the spec may now override the build-log tables (`BL_QTYPES`, `BL_DIAGRAMS`, `BL_NOCALC`, `BL_NOTATION`, `BL_LEVELS`) and the build dates (`BUILD_DATE`, `BUILD_DT`). The defaults are unchanged; rebuilding essmath_1_2 gives byte-identical files.
- New `prepost_v2_gensci_engine.py`: the GS builder generalised from `prepost_v2_gensci_1_2.py` (left as is). Each unit is now a content spec (`prepost_v2_gensci_<m>.py`).
- New `cfu_gensci_check.py`: the GS CFU check (the pilot logic) as a shared module.

## EM Always/Sometimes/Never: engine-change list (decision deferred to the end of EM)

Each ASN item stores one code for both wrong answers.
- Pilot essmath_1_2 S1: Always and Never are both M4 (the reviewer said Never is closer to M3).
- essmath_2_5: S1 M4, S2 M2, S3 M6.
- essmath_1_1: S1 M1, S2 M7, S3 M4.
- essmath_1_3: S1 M7, S2 M5, S3 M8.

Batch-1 items each store one code, chosen for the main wrong answer; whether the other wrong answer deserves its own code has not been checked item by item. Check this list when EM is finished. Only the pilot S1 has been flagged by a reviewer so far.

## Independent review (one subagent, foreground) and fixes

The reviewer found 0 wrong maths keys and 1 science error. Every other finding was a code mismatch or misfit. All 13 findings were applied, and every check was re-run green.

1. **ERROR, gensci_1_3 Q3:** cooked mashed sweet potato was shown with a negative Benedict's test. Cooking forms reducing sugars (maltose), so a real test would be positive. Changed to raw maize flour (unga) in water, which is mostly starch with very little reducing sugar. The stem, table, 3b/3c options and the build-log assumption were updated.
2. essmath_2_5 G2: the distractor 1 480.5 had no M5 path, so it became 1 165.5 (1 386 − 220.5, the triangle taken from the whole circle, M5).
3. essmath_2_5 CFU L3: "81 cm, the radius is always squared" (M8) became "36 cm, double the distance across" (M1).
4. essmath_2_5 CFU L9: 38.5 cm² recoded M2 → M8 (ignores the radius).
5. essmath_1_1 M5 widened to "uses a fixed order for × and ÷" (always × first, or always × last), matching the CFU L4 option.
6. essmath_1_1 CFU L7: "1/4 ÷ 2" recoded M6 → M8 (a modelling error).
7. essmath_1_3 A1: −5 m recoded M4 → M9 (a negative width).
8. essmath_1_3 A1: 12.5 m (no M1 path) became 8⅓ m (2(x + 2x) = 50, M1). The build log was updated.
9. essmath_1_3 M4 widened to include a sign error when moving a term across (CFU L2).
10. gensci_1_3 2c option C ("absorbed in the stomach"): M1 → M6, and M6 was widened to "role or features misread".
11. gensci_1_3 CFU L1: the route distractor now passes through the liver (true M1).
12. gensci_1_3 CFU L7: the pre/post note now says sucrose is the case Lesson 7's teacher moves name.
13. gensci_1_4 Q4 table: "water and minerals reaching the leaves" was removed from the "What they saw" column, because it is an inference, not an observation.

## Time and cost

The run took about 35 minutes of session time: 14:22 PST (the release commit) to about 14:57, including the review. That is about 6 to 7 minutes per unit. This is much faster than the pilot estimate (20 to 30 minutes), because the engines are now reusable. The review subagent used about 162k tokens for five units. No API or Codex spend (Codex 0%).

## Not done

`build_cfu_outputs.py` (CFU docx/pptx) cannot run: `python-pptx` is not installed in any Python on jhm-spark. It is not part of this brief.

---

# Batch 2 (brief 20261213T070804Z-P1, 2026-12-13)

Batch 1 was released first: its five units were added to `MANIFEST.json` and the placement plan (commit 71d86b3e; 44 rows, 0 violations; plan 475 BUILD / 55 RESERVE). P2's `NO CFU` for gensci_1_4 is explained by this: P2's `src/cfu_data.py` holds back any CFU whose lessonId has no BUILD row in the placement plan. gensci_1_4 had no rows until 71d86b3e, even though `substrands/gensci_1_4.json` held its 10 CFUs.

## Units built

| Unit | Unit ID | Lessons | Pre/post folder | Pre/post check | CFUs | CFU check |
|---|---|---|---|---|---|---|
| essmath_2_8 Commercial Arithmetic 1 | ARES-U-R7M0R665 | 9 | Essential_Mathematics_Commercial_Arithmetic_1_v3 | 0 FAIL, 0 WARN, 119 PASS | 8 (L1–L8; L9 none) | validate OK, max ratio 0.69 |
| essmath_3_2 Probability I | ARES-U-X474VD19 | 10 | Essential_Mathematics_Probability_I_v3 | 0 / 0 / 119 | 9 (L1–L9; L10 none) | OK, 0.74 |
| essmath_2_2 Reflection | ARES-U-Y2QY5Q9C | 11 | Essential_Mathematics_Reflection_v3 | 0 / 0 / 119 | 10 (L1–L10; L11 none) | OK, 0.73 |
| gensci_1_5 Respiration | ARES-U-421W4A98 | 12 | General_Science_Respiration_v2 | 0 / 0 / 34 (`--lines 17-18`) | 10 (L1–L10; L11–L12 none) | FAIL 0, worst 0.65 |
| gensci_1_6 Plant Growth and Development | ARES-U-1NH66YKF | 12 | General_Science_Plant_Growth_and_Development_v2 | 0 / 0 / 34 | 10 (L1–L10; L11–L12 none) | FAIL 0, worst 0.75 |

Every set has 18 lines and 21 points. The EM papers are one paper, with no calculator and no tables; any value needed (the exchange rates in 2_8) is printed in the question. `check_cfu_ids.py --prepost` PASS. Self-rules were also checked on all 47 CFUs: no key is the strictly longest option, every question is at most 115 characters and every option at most 85.

**EM geometry rules on Reflection (essmath_2_2).** Rule 4 applies: there are no diagrams, every figure is described in words and every point is given by its coordinates. Rule 5 applies: C3 is a "which working" item. Rules 1–3 and 6 (π, angles, segments, chords) do not arise. KICD outcomes c–e say "draw", so drawing is flagged as not tested.

**Other judgement calls (in each Build Log, Section 8):**
- 2_8: the KICD outcome names "exchange rates tables", but the paper prints the bureau's two rates in the stem. The engine has no table for multiple-choice items.
- 3_2: I2 (a coin and a die) goes beyond KICD's "two outcomes".
- 3_2: the "perform experiments" outcomes cannot be tested on paper.
- gensci_1_5 Q4: the yoghurt batch is "not eaten" (the no-tasting rule).

## EM Always/Sometimes/Never codes (add to the batch-1 list)

- essmath_2_8: S1 M1, S2 M2, S3 M9.
- essmath_3_2: S1 M1, S2 M5, S3 M9.
- essmath_2_2: S1 M1, S2 M7, S3 M2.

## Independent review (one subagent, foreground) and fixes

The reviewer worked every key by hand and confirmed that the answer letters in the JSON are correct. It found 0 wrong keys and 0 wrong science facts. It found 4 items with a defensible second answer, 9 code mismatches, 3 duplicates and 3 wording issues. 18 of the 19 findings were applied and every check was re-run green.

1. **ERROR, essmath_2_8 K2:** "900 ÷ 36 000" is defensible as the rate written as a decimal. The stem now asks for her *percentage* commission (KICD c).
2. **ERROR, essmath_2_8 CFU L2:** a distractor named the cheaper offer, Offer B, with a wrong reason. It is now "Offer A, as a dearer shop gives better value" (calc).
3. **ERROR, gensci_1_5 CFU L10:** "Exactly KES 200" was defensible because no other costs were stated. The stem now says that fuel and cups are not counted.
4. **ERROR, gensci_1_6 Q2:** "Only temperature differs between A and C" was arguable, because a closed fridge is dark. The context now says all four trays are in the dark.
5. essmath_2_2 R3, A1 and CFU L9: the "on the mirror/fold line" options were recoded M9 → M2 (the distance changes).
6. essmath_2_2 C3 "(3, 5)": M6 → M7. CFU L6 "(−2, −5)": M5 → M7 (a sign changed instead of a swap for y = x).
7. essmath_2_2 L1: "y = 0" (M6) became "y = −x" (M7). "x = 0" was M5 and is now calc, because neither axis produces the pair.
8. essmath_2_2 R2: "Clockwise, but smaller" carried two errors. It is now "Anticlockwise, but smaller" (M2 only).
9. essmath_3_2 CFU L3: not replacing the token, M8 → M4.
10. gensci_1_5 CFU L5: "stays the same", M7 → SF.
11. gensci_1_5 CFU L3: "no oxygen means no respiration", M1 → M4.
12. gensci_1_6 CFU L2 and L3: the wrong options that answered "No" now answer "Yes" with an M2 reason, so only the key says "No".
13. gensci_1_6 CFU L4: the code is now M4, and the CFU uses a temperature pair; the light pair it had was not in Lessons 3–4.
14. essmath_3_2 CFU L2 duplicated pre/post E3. It now asks about leaving out an invalid toss (8/20, not 8/21).
15. essmath_2_2 CFU L9 duplicated pre/post A1. It now asks whether two given stars, 4 cm and 6 cm from the fold, match.
16. essmath_3_2 CFU L7: the stem was reworded ("exactly one of: a head, token A").
17. essmath_3_2 R1: the key is now "could be more or fewer".
18. essmath_2_2 CFU L10: the stem now reads "Which statement shows…".

Not applied: the reviewer called essmath_2_8 CFU L6 (the round trip in the Predict phase) a near-duplicate of pre/post X3 "with new numbers". The reviewer said this is acceptable, and it is kept because the CFU asks the lesson's own prediction before any calculation.

## Time and cost

The run took about 26 minutes of session time, from about 07:08 to 07:34 UTC, including the review. That is about 5 minutes per unit. There was no API or Codex spend; the Codex check read 0% used. The review subagent used about 136k tokens for the five units.

## Not done

CFU docx/pptx (`build_cfu_outputs.py`) were not built, as in batch 1. The brief did not ask for them.

## Follow-up (brief 20261213T074945Z-P1, 2026-12-13): release and answer-letter order

**Release.** The five batch-2 units were added to `MANIFEST.json` and the placement plan (commit e4e3712b). `regen_placement_plan.py` re-run gave output identical to the work tree: 47 rows added (essmath_2_8 8, essmath_3_2 9, essmath_2_2 10, gensci_1_5 10, gensci_1_6 10), all BUILD, 0 changed, 0 violations. Plan: 577 rows, 522 BUILD / 55 RESERVE. MANIFEST: 56 rows. `check_cfu_ids.py --prepost`: PASS (56 files, 577 CFUs).

**Answer-letter order.** P0 found that gensci_1_5 and gensci_1_6 had the same CFU answer order, `BDACBDCABD`. The cause is wider: `balance_answers.py` applied one fixed cycle (`BDACBDCA`) to every unit, so 43 of the 56 CFU units start with `BDACBDC` (the rest differ only where a unit was rebalanced differently or is short).
- Fix for this brief: `balance_answers.py` now has a per-unit `CYCLES` override. Only gensci_1_6 is listed, with `CADBDABCAC` (C 3, A 3, D 2, B 2; no letter twice in a row; no position matches gensci_1_5). Every other unit keeps the old cycle, so re-running the script moves no released letters.
- gensci_1_6 was rebuilt with `cfu_gensci_1_6.py`: FAIL 0, worst ratio 0.75 (unchanged). A before/after comparison showed 0 mismatches: each answer, wrong-option code and note, reasoning line and "show X / Many choose" letter still points to the same option text, and no other field changed. Placement plan and MANIFEST unchanged on re-run; `check_cfu_ids.py --prepost` PASS.
- Not done: the other 42 units still share the `BDACBDC…` start. Giving every unit its own order would change released letters P2 may already have built from. Pre/post answer orders were not checked for the same pattern.

## What is left (EM 6, GS 10; gensci_1_1 skipped since the pilot)

Suggested order (lesson counts in brackets):
- **Batch 3:** essmath_2_4 Area of Polygons (11), essmath_3_1 Statistics I (11), gensci_1_7 Microorganisms (12), gensci_2_4 Acids, Bases and Salts (10), gensci_2_2 Chemical Families (12). It finishes GS strand 1 and starts strand 2 with its shortest units. 2_4 uses the EM geometry rules already worked out.
- **Batch 4:** essmath_2_1 Similarity and Enlargement (12), essmath_2_3 Trigonometry (12), gensci_2_1 The Periodic Table (15), gensci_2_3 Chemical Bonding (14), gensci_2_5 Rates of Reactions (13).
- **Batch 5:** essmath_2_6 Surface Area of Solids (12), essmath_2_7 Volume and Capacity (12), gensci_3_1 Turning Effect of Force (12), gensci_3_2 Linear Motion (13), gensci_3_3 Waves (13), gensci_3_4 Magnetism and Electromagnetic Induction (15). The GS physics units need a no-calculator, no-diagram rule set first (as essmath_2_5 did for EM geometry). Trigonometry needs a no-sine-tables rule.

**Batch 3 estimate:** about 30 to 45 minutes of session time (batches 1 and 2 took 5 to 7 minutes per unit, plus the review and fixes), one review subagent of about 140k to 170k tokens, and $0 API or Codex spend (authored in the Claude Code session, as before). Release (MANIFEST and plan rows) adds about 5 minutes.
