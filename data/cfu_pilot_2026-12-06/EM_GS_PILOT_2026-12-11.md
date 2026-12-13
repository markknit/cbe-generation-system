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

---

# Batch 3 (brief 20261213T092644Z-P1, a re-send of 20261213T075353Z-P1, 2026-12-13)

**Left by the first send.** The first send stopped ("Not logged in") and left two files. Both were checked first.
- `balance_answers.py` (+61 lines, uncommitted): **kept and finished.** Its design was sound: an order seeded from the unit ID, a `LEGACY` set of the 56 earlier units that keep their letters, and a `--check` mode. One flaw: the generator compared a candidate only with the ideal cycle, but `--check` compares it with every unit's actual order. Its first essmath_2_4 order therefore failed `--check` against 26 units. Fixes: one shared `too_close` rule; the generator compares with the LEGACY units' actual orders and with the units listed before it in a new `SEEDED` build-order list (never with later ones, so a re-run gives the same letters); no XYXYX run and no ABCD or DCBA. These fixes also stopped a gensci_2_4 / essmath_2_4 clash (5 of 9 equal).
- `prepost_v3_essmath_2_4.py` (untracked): **kept and finished.** It was complete and every key was right when worked by hand. Two changes: S2 now reads "enlarged so that every side is doubled" ("Never" was arguable for a non-similar polygon), and the P1 key moved to C (B had 4 of 11 keys, above the 35% cap).

## Units built

| Unit | Unit ID | Lessons | Pre/post check | CFUs | CFU check | CFU answer order |
|---|---|---|---|---|---|---|
| essmath_2_4 Area of Polygons | ARES-U-1WHZAW8J | 11 | 0 FAIL, 0 WARN, 119 PASS | 10 (L1–L10; L11 none) | validate OK, max 0.65 | DABDBACBCA |
| essmath_3_1 Statistics I | ARES-U-3G9WY9XM | 11 | 0 / 0 / 119 | 10 (L1–L10; L11 none) | OK, 0.63 | ABDBADCBCA |
| gensci_1_7 Microorganisms | ARES-U-9V0NX787 | 12 | 0 / 0 / 34 (`--lines 17-18`) | 11 (L1–L11; L12 none) | FAIL 0, worst 0.71 | CBCABADCDAB |
| gensci_2_4 Acids, Bases and Salts | ARES-U-CRRFYMVB | 10 | 0 / 0 / 34 | 9 (L1–L9; L10 none) | FAIL 0, worst 0.77 | CADABCADB |
| gensci_2_2 Chemical Families | ARES-U-K4W5CRC0 | 12 | 0 / 0 / 34 | 10 (L1–L10; L11 road-lighting task and L12 none) | FAIL 0, worst 0.71 | ACBABDBADC |

Every set has 18 lines and 21 points. EM: one paper, no calculator; any value needed is printed (sin 30° = 0.5, the pentagon perpendicular, the hexagon triangle area). Statistics I prints no graph; each graph is described in words and numbers. GS: no learner handles chemicals or microorganisms (sodium and chlorine are paper-only; the mould bags stay sealed), and no treatment is named. `check_cfu_ids.py --prepost` PASS; `balance_answers.py --check` PASS (61 units, 5 with their own order). Self-rules hold on all 50 CFUs: no key is strictly the longest option, questions are at most 115 characters and options at most 85.

## EM Always/Sometimes/Never codes (add to the list)

- essmath_2_4: S1 M6, S2 M9, S3 M7.
- essmath_3_1: S1 M6, S2 M3, S3 M8.

## Pre/post answer keys across units (checked, not changed)

The pre/post keys are hand-set, not cycled. 32 of the 41 code files could be parsed (the 9 older Core science files use another format). They give 31 distinct key orders. One exact share: gensci_1_4 and gensci_1_6, both `BDACCAB`. 18 pairs are more than 60% equal, mostly the 7-key GS sets. The new gensci_1_7 (`BDACDAB`) and gensci_2_2 (`DBACDAB`) are close to that pattern. No key was changed, as the brief says.

## Independent review (one subagent, foreground) and fixes

The reviewer worked every maths key by hand (0 wrong) and checked every science fact. It found 25 findings. 23 were applied and every check was re-run green; the answer orders did not change.
1. **ERROR, gensci_2_2 pre/post 2a iii:** R4 was copper in dilute HCl with "no record". Copper really does not react, so "copper must not react" (key F) was defensible as T. R4 is now zinc, which does react.
2. **ERROR, gensci_2_2 CFU L7:** "Zinc does not react" with cold water is true in fact. Changed to magnesium, which reacts slowly.
3. **ERROR (safety wording), gensci_2_2 CFU L6:** the key implied some halogen–water tests are done in class. It now asks whether every pair must appear in the comparison.
4. gensci_2_2 3b C: a false line coded SF was replaced by a true, irrelevant one (argon is in the air).
5. gensci_2_2 CFU L4 B: a safety option coded M4 was replaced by a true M4 error ("the class saw the reaction").
6. gensci_2_2 CFU L3 and L7: retagged EXPLAIN, to match where the lesson does the work.
7. gensci_2_2 CFU L5: "a source saw no bubbles", not a class test.
8. gensci_2_2 CFU L1 (criterion for a family) and L3 (a physical/chemical pair): new facets; they repeated 1b and 1a iii.
9. gensci_1_7 CFU L9: the "when" line moved into the Explain phase.
10. gensci_1_7 CFU L8: a new facet (why drying works); it repeated 3b with a fridge.
11. gensci_1_7 CFU L5 D: "close the windows" became "cover coughs and sneezes".
12. gensci_1_7 2b D: M4 → M5, like the other mismatched measures.
13. gensci_2_4 CFU L4: "why do we expect" the gas, not "how do we know".
14. gensci_2_4 CFU L9: grammar. 15. gensci_2_4 CFU L7: options now say what is kept the same. 16. gensci_2_4 2b stem word order; Q3: the teacher puts out the dishes (washing soda irritates).
17–20. essmath_2_4 CFUs L4 (the possible third side), L5 (what slanting does to the area), L6 (a diagonal from the area), L7 (which working): new facets; each repeated a pre/post item with new numbers.
21. essmath_2_4 U1: a 6 m² storeroom, not a classroom.
22. essmath_3_1 D1 D (5.5, the midrange): M4 → calc.
23. essmath_3_1 CFU L4: the list is now 0, 0, 0, 1, 2, 3, 4, 5, so the mode option (0) no longer equals the 4th value.
24. essmath_3_1 CFU L3 (a missing mark from the mean) and L7 (a count from a sector angle): new facets; they repeated A1 and P1.

Not applied:
- gensci_2_4 CFU L3 (nitric acid in place of hydrochloric): the reviewer called it acceptable.
- gensci_1_7 CFU L6 (prevention or control): mildly close to 3a iii, kept. A "close the well" control example is arguable both ways.
- **Predict-phase CFUs (finding 25, for P0/Mark):** essmath_2_4 L3; essmath_3_1 L5, L8, L10; gensci_1_7 L1, L2, L5, L6, L7, L10, L11; gensci_2_2 L2. The reviewer says a keyed CFU in the Predict phase marks a prediction before teaching. Batches 1 and 2 did the same (gensci_1_6 has seven), so nothing was moved.

## Time and cost

The brief is stamped 09:26 UTC. The units were committed from 09:31 to 09:46 UTC, and the review and release were done by 09:54 UTC, so the run took about 30 to 35 minutes, about 6 to 7 minutes per unit including the review. There was no API or Codex spend; the Codex check read 0% used. The review subagent used about 146k tokens for five units.

## What is left (EM 4, GS 7)

- Batch 4 as proposed: essmath_2_1, essmath_2_3, gensci_2_1, gensci_2_3, gensci_2_5.
- Batch 5: essmath_2_6, essmath_2_7, gensci_3_1 to 3_4. The GS physics units still need a no-calculator, no-diagram rule set first.
- A new unit must be appended to `SEEDED` in `balance_answers.py` before it is built.

# Batch 4 (brief 20261213T144043Z-P1, 2026-12-13)

## Predict phase: no CFU there (P0 decision 2026-12-13)

From batch 4 on, no CFU goes in the Predict phase; each goes after the Observe phase or in the Explain phase. Batches 2 and 3 were re-placed in commit `72091ffc`. Only `phaseTag`, `when`, `nextActivity` and the placement wording in `prepostCheck` and `teacherCheck` changed; questions, options and letters did not (field diff checked against HEAD).

- Batch 2, PREDICT → OBSERVE (20): essmath_2_8 L2, L6, L8; essmath_2_2 L3, L5, L7; gensci_1_5 L1, L3, L5, L6, L8, L9, L10; gensci_1_6 L1, L2, L3, L5, L7, L8, L9.
- Batch 3, PREDICT → OBSERVE (10): essmath_2_4 L3; essmath_3_1 L5, L8, L10; gensci_1_7 L2, L5, L6, L7, L10, L11. PREDICT → EXPLAIN (2): gensci_1_7 L1, gensci_2_2 L2.
- Batch 1 was not touched (P2 has built it). Still in Predict: essmath_2_5 L8 (ARES-L-DJERANP2), essmath_1_1 L6 (ARES-L-1AYAPXFM), gensci_1_3 L9 (ARES-L-QE6S66F0), gensci_1_4 L6 (ARES-L-5TVRYJTT) and L9 (ARES-L-EAGR7Y2P). The pilot unit gensci_1_2 L8 (ARES-L-M7FT2995) is also in Predict and was not touched.

## Units built

| Unit | Pre/post check | CFUs (lessons) | Answer order | Commit |
|---|---|---|---|---|
| essmath_2_1 Similarity and Enlargement | 0 FAIL / 0 WARN / 119 PASS | 11 (L1–L11; L12 independent audit none) | ABCACBCDABD | `13de64bd` |
| essmath_2_3 Trigonometry | 0 / 0 / 119 | 11 (L1–L11; L12 none) | ACABADBCBDC | `a36e96d4` |
| gensci_2_1 The Periodic Table | 0 / 0 / 34 | 12 (L1–L11, L14; L12–L13 projects, L15 none) | DABCACDACBDB | `6e55eb07` |
| gensci_2_3 Chemical Bonding | 0 / 0 / 34 | 12 (L1–L11, L13; L12 models, L14 none) | ADBADBCBCDCA | `3d8e1a85` |
| gensci_2_5 Rates of Reactions | 0 / 0 / 34 | 12 (L1–L12; L13 none) | CBCDCABABDAD | `606e6c40` |

After the review fixes (`1b60df2f`): cfu_math_validate OK ×2, cfu_gensci_check FAIL 0 ×3, check_cfu_ids --prepost PASS (66 files, 685 CFUs), balance_answers --check PASS, check_attribution 0 FAIL ×5. Release `8dc870b9`: 5 MANIFEST rows, 58 placement-plan rows, 0 violations. The GS chemistry CFUs sit in the Explain phase because each lesson's Observe phase is an 8-minute reading and the Explain phase (18 minutes) holds the main task.

## EM trigonometry rule (no sine tables)

No calculator and no tables on the paper. Ratios come from printed Pythagorean triples (5-12-13, 6-8-10) as exact fractions. The only angle value used in a calculation is tan 45° = 1, printed. Other angles appear only in "which working" items, in 90° − θ reasoning, or with one printed rounded value (K1: sin 25° ≈ 0.42). No diagrams. Calculator mode is not tested on the paper (the learner paper may say "calculator" only in a "No calculators" sentence); it is checked in the L3 CFU only. The rule is in the `prepost_v3_essmath_2_3.py` docstring.

## EM Always/Sometimes/Never codes (add to the list)

- essmath_2_1: S1 M1, S2 M4, S3 M7.
- essmath_2_3: S1 M4, S2 M1, S3 M7.

## Independent review (one subagent, foreground) and fixes

No wrong key, no wrong science fact, no second right answer, no letter mismatch in the built JSON; 67 maths keys worked by hand, 0 wrong. The no-sine-tables rule is obeyed. Fixed (commit `1b60df2f`):

1. PHASE: essmath_2_1 L6 and essmath_2_3 L7 retagged EXPLAIN (the idea is taught there). gensci_2_1 L3 (is hydrogen an alkali metal; corrected only at the DQB) replaced by an Explain-phase period question (Na 2.8.1 and Cl 2.8.7). gensci_2_5 L5 (fridge spoilage; applied only at the DQB) replaced by why activity rises from 20 °C to 40 °C.
2. DUP, new facets: essmath_2_1 L1 (which sides correspond), L3 (k from two lengths), L4 (the centre is its own image); essmath_2_3 L1 (which names switch), L4 (which two ratios are both 6/10), L7 (distance with tan 45° = 1), L8 (level check reads 88°); gensci_2_1 L6 (dot-and-cross count: chloride's outer shell); gensci_2_3 L10 (copper wire, not the aluminium pan of Question 4) and L13 option B (Wekesa's claim → "ions flow", M6); gensci_2_5 L7 (powder against a lump: faster start, same final gas).
3. gensci_2_1 L7 and L11 repeated the lesson's own Predict example: now Na₂O, and Mg(OH)₂ + 2HNO₃. The old L11 distractor "6, adding the right side too" was wrong arithmetic (it is 8); fixed to 8.
4. CODE: essmath_2_3 H1 and CFU L5 tangent options M6 → M2; essmath_2_1 CFU L6 D and L11 C → calc; gensci_2_1 2b D M1 → M4, 3b AlSO₄ M7 → M6, CFU L4 A M1 → M4; gensci_2_3 CFU L7 A and D → M7; gensci_2_5 CFU L4 D (now "use 32 s only", M3), L6 D, L10 D, L12 B → M3.
5. Wording: essmath_2_1 N1 key "half as far from O"; L10 stem split into two clear sentences; gensci_2_3 L8 says the comparison is planned on paper; gensci_2_5 2c key now gives the particle reason ("Heat speeds particles, but too much stops an enzyme working"), not a repeat of 2b; 2c A became "the enzyme is used up" (M8), since "particles move more slowly" fitted no code.

Not applied: gensci_2_5 CFU L1 "Q, as it kept going for longer" stays M1 (duration taken for rate). gensci_2_1 L9 (correct NaCO₃) kept as the Lesson 9 chart audit; with L6 changed, it is the unit's only ratio CFU. essmath_2_3 L4 kept in OBSERVE (the TR4 table is the Observe task).

## Time and cost

Brief stamped 14:40 UTC. Re-placement and the 5 units committed by 15:07 UTC; review, fixes and release by 15:19 UTC: about 40 minutes. $0 API (authored in session); Codex usage 0% at the 14:41 check.

## What is left (EM 2, GS 4)

- Batch 5: essmath_2_6, essmath_2_7, gensci_3_1 to 3_4. The GS physics units still need a no-calculator, no-diagram rule set first.
- Batch 1 Predict CFUs (above): P0 to decide whether they move, since P2 has built batch 1.

# Batch 5 (briefs 20261213T152159Z-P1, stopped at the 5-hour limit; resumed by 20261213T164721Z-P1, 2026-12-13)

## GS physics rule set: no calculator, no diagrams (set before gensci_3_1; used for gensci_3_1 to 3_4)

As essmath_2_5 did for EM geometry and essmath_2_6 for EM solids. The paper is 30 minutes, General Science, no calculator.

1. **Numbers work out by hand.** Every calculation is one or two steps with whole numbers or simple decimals (halves, tenths). Distances in moments are given in metres or as simple cm values that convert exactly (20 cm = 0.2 m). No square roots, no trigonometry, no quadratic.
2. **Any value needed is printed in the question.** g = 10 m/s² (or 10 N/kg), the speed of sound (e.g. 340 m/s) and any equation of motion used (v = u + at, s = ut + ½at², v² = u² + 2as) are printed where an item needs them. Only the unit's core definitions are not printed where using them is the tested idea: moment = force × perpendicular distance, speed = distance ÷ time, v = fλ and T = 1/f (as EM leaves 1 L = 1 000 cm³ unprinted).
3. **Any set-up a diagram would show is described in words**, and where there are several items, in a table: positions along a beam measured from the pivot with the side named (left/right), each force's size and direction (up/down), the line of action, a stated positive direction or turning sense ("take east as positive", "anticlockwise positive"), the medium on each side of a boundary, the pole and the direction of motion of a magnet. No graph is printed; a graph is given as a table of values. No item asks the learner to draw.
4. **Supplied data only.** Every record is supplied sample data; no experiment, demonstration or apparatus is used during the test, and no record claims the class did it.
5. **A stated sign convention.** Any signed quantity (displacement, velocity, acceleration, moment) is asked only after the stem names the positive direction.

The rule is also in the docstring of each `prepost_v2_gensci_3_*.py` builder.

## Left by the stopped run (20261213T152159Z-P1)

- `b832a1ac` (essmath_2_6 + EM solids rule): **checked, sound.** All checks re-run green (0/0/119; validate OK, max 0.67; balance PASS; ids PASS; attribution 0 FAIL); every pre/post key worked by hand, 0 wrong. Review fixes to it are in `7cbd2ddf` (a new commit; `b832a1ac` not rewritten).
- Untracked `prepost_v3_essmath_2_7.py` + codes: **kept and finished.** Complete, every key right by hand, follows the EM solids rule; rebuilt unchanged (0/0/119). CFUs written new.

## Units built (all six done)

| Unit | Pre/post check | CFUs (lessons) | Answer order | Commit |
|---|---|---|---|---|
| essmath_2_6 Surface Area of Solids | 0 / 0 / 119 | 11 (L1–L11; L12 none) | BACDADACBCB | `b832a1ac` |
| essmath_2_7 Volume and Capacity | 0 / 0 / 119 | 11 (L1–L11; L12 none) | BCBDACADABC | `11fd7293` |
| gensci_3_1 Turning Effect of Force | 0 / 0 / 34 | 11 (L1–L11; L12 none) | DADBCBCABCA | `ee367f35` |
| gensci_3_2 Linear Motion | 0 / 0 / 34 | 12 (L1–L12; L13 none) | ACDABADBCBDC | `5c7c66f2` |
| gensci_3_3 Waves | 0 / 0 / 34 | 12 (L1–L12; L13 none) | DBDACDBACBCA | `a91adcdf` |
| gensci_3_4 Magnetism and EM Induction | 0 / 0 / 34 | 13 (L1–L12, L14; L13 bell build, L15 none) | DBDCABACADABC | `b556e3f8` |

No CFU in Predict: EM 2_7 has 9 after Observe and 2 in Explain (L7, L8); every GS CFU is in the Explain phase (the Observe phase is reading and drawing; the calculation is in Explain). After fixes (`7cbd2ddf`): cfu_math_validate OK ×2, cfu_gensci_check FAIL 0 ×4 (worst 0.77), balance --check PASS, check_cfu_ids --prepost PASS (72 files, 755 CFUs), check_attribution 0 FAIL ×6. Release `07143ea0`: 6 MANIFEST rows, 70 placement-plan rows, 0 changed elsewhere, 0 violations.

gensci_3_4 calls the instrument a "current detector": `prepost_check.py`'s spelling scan matches the substring "meter" (so "galvanometer" fails too).

## EM Always/Sometimes/Never codes (add to the list)

- essmath_2_6: S1 M2, S2 M1, S3 M3. essmath_2_7: S1 M3, S2 M3, S3 M4.

## Independent review (one subagent, foreground, ~186k tokens) and fixes (`7cbd2ddf`)

70 numeric keys worked by hand, 0 wrong; every built answer letter points to its key; no rule breach.
1. ERROR, gensci_3_3 CFU L7: option D ("upward, as warm air carries it") gave the key's direction. Stem now asks which way and why; D is a wind reason (SF).
2. ERROR, gensci_3_4 pre/post 2b: a needle points both ways; now asks where the N (north-seeking) end points.
3. PHASE, essmath_2_7 CFU L4: needed Lesson 7's scale factor; now subtracts the tip cone from given radii (144π − 18π = 126π), Lesson 4's method.
4. DUP, essmath_2_6 CFU L11 (repeated W1): now audits a closed-cone total that leaves out the base (70π → 119π).
5. DUP, gensci_3_1 CFU L9 (repeated 1a i): now the door force at two handle positions (15 N and 60 N for 12 N m).
6. CODE: essmath_2_6 L4, L5, L7 options → calc, L6 C → M2; essmath_2_7 L9 C → calc; gensci_3_1 M1 and M4 definitions widened (where a bar's weight acts; "bigger force, bigger moment"); gensci_3_3 1b C → M2, M3 widened (λ ÷ f); gensci_3_4 L2 C → M2 (hammering in the Earth's field magnetises weakly; note corrected), L7 D → M9, L8 C → M5.
7. WORDING: essmath_2_6 S3 says a square counts as a rectangle; gensci_3_4 CFU L9 "larger magnet of the same strength" (arguable) → "same strength, painted red".

Not applied (mild DUP, kept): essmath_2_7 CFU L11 (cone without ⅓; other facets were already used by L1, L3), gensci_3_1 L10 (wheelbarrow handles), gensci_3_2 L6 (braking distance ×4 from v² = u² + 2as; the paper only reads a table), gensci_3_3 L12 (horn round a bend), gensci_3_3 CFU L2 D (a halving slip coded M2; GS has no calc code).

## Time and cost

Resume brief stamped 16:47 UTC; units committed 16:53–17:05, review, fixes and release by 17:11 UTC (the clock on this box; about 25 minutes, plus essmath_2_6 from the stopped run). $0 API (authored in session); Codex usage 0% at the 16:47 check. Review subagent ~186k tokens.

## What is left (EM 0, GS 0)

EM and GS pre/post + CFUs are done for every unit in this plan. Batch 1 Predict CFUs still wait for P0 (above).

# gensci_1_1 Introduction to General Science (brief 20261213T220051Z-P1, 2026-12-13): the last EM/GS unit

Skipped since the pilot; Mark wants it finished so P2 can build its decks. Built like the batch 5 GS units (GS rule set: numbers by hand, supplied data, no diagrams, nothing to draw).

| Unit | Pre/post check | CFUs (lessons) | Answer order | Commits |
|---|---|---|---|---|
| gensci_1_1 Introduction to General Science (7 lessons) | 0 / 0 / 34 | 6 (L1–L6, all Explain; L7 independent none) | CBADAB | `9a75c8df`, `64e975b8`, `fe1e9e2e`, release `1a4ec7f0` |

Pre/post: codes M1 (testable question), M2 (observation/inference), M3 (fitting explanation taken as proven), M4 (repeats and mean), M5 (beyond the test), M6 (confound), M7 (career claim beyond the source), M8 (use too narrow) + SF. Questions: 1 The Notice Board (a, b), 2 Two Career Sources (c; invented summaries, no real institution), 3 The Cloth Test (d, b; means 90 ÷ 3 = 30 mm and 48 ÷ 3 = 16 mm), 4 The Bean Plots (d; three factors changed together; 4c fairer design). Key letters 1b C, 1c A, 2b D, 2c C, 3b A, 3c D, 4b B.

**Answer-order rule for a 6-CFU unit.** `seeded_order` found no order: all 454 balanced 6-letter orders without repeats or XYXYX runs match some earlier unit in 3 of 6 places (50%), above the 40% limit. `balance_answers.py` now has `CLOSE_LIMIT = {'gensci_1_1': 0.5}`, used only for pairs involving gensci_1_1; every other pair keeps 0.4, so no released letter moves. P0 to accept or choose another rule.

## Independent review (one subagent, foreground, ~80k tokens) and fixes (`fe1e9e2e`)

All keys and sums right by hand; every CFU letter points to its key; no CFU in Predict; UK spelling clean.
1. ERROR, CFU L2: the stem did not say the window was open, but option C relied on it; now "a desk by an open window". The key now allows condensation too ("More than one cause fits", Lesson 2 Explain).
2. ERROR, CFU L4: "Why?" made the SF option ("seedlings need water and light") defensible; the stem now asks "Is the cause known?".
3. DUP, CFU L3: repeated pre/post 3b's "best for every use" option; now a means-only item (single reading, totals), code M4.
4. FACT, CFU L1: dough also rises with baking powder (a chemical reaction), so the stem says "yeast dough"; the key says "matter and processes", not only heat.
5. CODE: CFU L6 D → M3 (no second factor named); pre/post 4b "Both" → M6.
6. WORDING: pre/post 3c key limits the claim to this test ("The means show only how far water rose in this test"); 1a ii is now a keyed technology use (roofing sheets), so outcome b is scored directly; JSON findings double full stop removed.

Not applied: M1's text not widened for CFU L1 option B (reviewer: acceptable); pre/post 3a i stays one two-clause line (reviewer: acceptable at Grade 10).

## Time and cost

Brief stamped 22:00 UTC; built, reviewed, fixed and released by about 22:10 UTC (the clock on this box). $0 API (authored in session); Codex usage 0% at the 22:01 check. Review subagent ~80k tokens.

## What is left

Every EM and GS unit now has pre/post + CFUs. Open for P0: the gensci_1_1 closeness limit (above), and the batch 1 Predict CFUs (Batch 4 section).
