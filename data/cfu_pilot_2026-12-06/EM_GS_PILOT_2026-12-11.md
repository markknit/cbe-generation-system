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
  6. File names in `data/outputs/v2` keep the `Codex_` prefix and the subtitle "OpenAI-only evaluation". Whether teacher-facing files keep that prefix is still open (STATUS).
  7. EM S1-type coding: see "Not applied" above.
- **Count check:** the brief says 11 EM units remain. There are 13 EM units on disk, so 12 remain after essmath_1_2. GS: 16 on disk, minus gensci_1_1 (skipped) and gensci_1_2, leaves 14.
- **Build order (suggested; KICD order within strand, smaller units first where it helps):**
  - EM (12): essmath_1_1 Real Numbers (8), 1_3 Quadratic Equations I (9), 2_8 Commercial Arithmetic 1 (9), 2_5 Area of a Part of a Circle (10), 3_2 Probability I (10), 2_2 Reflection (11), 2_4 Area of Polygons (11), 3_1 Statistics I (11), 2_1 Similarity and Enlargement (12), 2_3 Trigonometry (12), 2_6 Surface Area of Solids (12), 2_7 Volume and Capacity (12).
  - GS (14): gensci_1_3 Nutrition in Animals (13), 1_4 Transport in Plants (12), 1_5 Respiration (12), 1_6 Plant Growth and Development (12), 1_7 Microorganisms (12), 2_1 The Periodic Table (15), 2_2 Chemical Families (12), 2_3 Chemical Bonding (14), 2_4 Acids Bases and Salts (10), 2_5 Rates of Reactions (13), 3_1 Turning Effect of Force (12), 3_2 Linear Motion (13), 3_3 Waves (13), 3_4 Magnetism and Electromagnetic Induction (15).
  - Units with diagrams or calculations (EM 2_x geometry, GS 3_x physics) need the no-calculator and no-diagram rules worked out first: an EM geometry unit should be the next pilot.
