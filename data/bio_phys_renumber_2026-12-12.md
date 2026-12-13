# Biology and Physics renumbered to KICD (2026-12-12)

P0 brief 20261213T000229Z-P1, Part A. Mark's decision 2026-12-12. Same method as Chemistry
(`data/chem_renumber_plan_2026-12-11.md`, option A; commits `110b04fd`, `a75c94d0`). No model calls.

Source of the new numbers: KICD Grade 10 curricula, "Summary of Strands and Sub Strands", printed p. xii (Biology PDF p. 16; Physics PDF p. 16; heading on PDF p. 15):
- Biology (`data/raw/curriculum_pdfs/Grade10_Biology_CBE_Curriculum.pdf`): 1.1 Introduction to Biology (6), 1.2 Specimen
  Collection and Preservation (14), 1.3 Cell Structure and Specialisation (20), 1.4 Chemicals of life (24), 2.1 Nutrition (12),
  2.2 Transport (22), 2.3 Gaseous Exchange and Respiration (22), 3.1 Nutrition (12), 3.2 Transport (24), 3.3 Gaseous Exchange and Respiration (24).
- Physics (`data/raw/curriculum_pdfs/Grade10_Physics_CBE_Curriculum.pdf`): 1.1 Introduction to Physics (7), 1.2 Pressure (19),
  1.3 Mechanical Properties of Materials (12), 1.4 Temperature and Thermal Expansion (12), 1.5 Moments and Equilibrium (18),
  1.6 Energy, Work, Power and Machines (20), 2.1 Properties of Waves (19), 2.2 Radioactivity and Stability of Isotopes (19),
  3.1 Electrostatics (12), 3.2 Current Electricity (22), 3.3 Introduction to Electronics (7), 4.1 Greenhouse Effect and Climate Change (6),
  4.2 Introduction to Space Physics (7).

## 1. Mapping (every Biology and Physics sub-strand)

| Module key (unchanged) | unitId (unchanged) | Sub-strand | Old | **New (KICD)** | Changed? |
|---|---|---|---|---|---|
| — (not built) | — | Biology: Introduction to Biology | — | 1.1 | to build |
| — (not built) | — | Biology: Specimen Collection and Preservation | — | 1.2 | to build |
| `bio_1_2` | ARES-U-AMR2VCEA | Biology: Chemicals of Life | 1.2 | **1.4** | yes |
| `bio_1_3` | ARES-U-XK78A8Y5 | Biology: Cell Structure and Specialisation | 1.3 | 1.3 | no |
| `bio_2_1` | ARES-U-H3E699PQ | Biology: Plant Nutrition | 2.1 | 2.1 | no |
| `bio_2_2` | ARES-U-VYKTWJN3 | Biology: Plant Transport | 2.2 | 2.2 | no |
| `bio_2_3` | ARES-U-VNGP9H6M | Biology: Plant Gaseous Exchange and Respiration | 2.3 | 2.3 | no |
| `bio_3_1` | ARES-U-X83ZZ3M6 | Biology: Animal Nutrition | 3.1 | 3.1 | no |
| `bio_3_2` | ARES-U-23FDVSVG | Biology: Animal Transport | 3.2 | 3.2 | no |
| `bio_3_3` | ARES-U-D184MV8J | Biology: Animal Gaseous Exchange and Respiration | 3.3 | 3.3 | no |
| — (not built) | — | Physics: Introduction to Physics | — | 1.1 | to build |
| `phys_1_1` | ARES-U-B8G4F4X9 | Physics: Pressure | 1.1 | **1.2** | yes |
| `phys_1_2` | ARES-U-TSC48A4C | Physics: Mechanical Properties of Materials | 1.2 | **1.3** | yes |
| `phys_1_3` | ARES-U-0YH16NKS | Physics: Temperature and Thermal Expansion | 1.3 | **1.4** | yes |
| `phys_1_5` | ARES-U-E8W8B39W | Physics: Moments of Equilibrium (KICD: "Moments and Equilibrium") | 1.5 | 1.5 | no |
| `phys_1_4` | ARES-U-HRG76MSH | Physics: Energy, Work, Power and Machines | 1.4 | **1.6** | yes |
| `phys_2_1` | ARES-U-B2QMTTJD | Physics: Properties of Waves | 2.1 | 2.1 | no |
| `phys_3_1` | ARES-U-AG5643JF | Physics: Radioactivity and Stability of Isotopes | 3.1 | **2.2** | yes |
| `phys_3_4` | ARES-U-P3KAEX37 | Physics: Electrostatics | 3.4 | **3.1** | yes |
| `phys_3_2` | ARES-U-HN7PGAX8 | Physics: Current Electricity | 3.2 | 3.2 | no |
| `phys_3_3` | ARES-U-80C56AHZ | Physics: Introduction to Electronics | 3.3 | 3.3 | no |
| `phys_4_1` | ARES-U-HFM0YJ1E | Physics: Greenhouse Effect and Climate Change | 4.1 | 4.1 | no |
| `phys_4_2` | ARES-U-0GB9AHMN | Physics: Introduction to Space Physics | 4.2 | 4.2 | no |

Grade 11 Biology (`g11_bio_*`) is not touched.

## 2. What changed (7 units)

- `generators/data/<module>_data.js`: `META.substrand_id`, `META.outputDir`. Printed labels: **Pressure** `subtitleDoc`,
  `UNIT.substrand`, 7 lesson `substrand` fields and FE `subStrand` "Sub-Strand 1.1" → "1.2"; **Temperature** `subtitleDoc` 1.3 → 1.4.
  The other five already printed the KICD number.
- `<prefix>_data.json` re-exported (rendered to a temp root; only these fields differ). Lesson-plan docx/PDF: moved only, except
  Pressure LessonSequence + SummaryTable and Temperature LessonSequence (re-rendered; text diff = the label lines only; PDFs re-converted).
- `<prefix>_quiz.json` (and `_quiz_opus.json` where present): `meta.substrandId`.
- Quick Check pptx / Answer Key docx + html and their PDFs: renamed to `_G10_SS<new>_` and rebuilt (54 lessons, 108 PDFs);
  the printed label now carries the KICD number.
- Folders `git mv`'d under `data/outputs/v2/`, `data/outputs/v2/PDF/`, `logs/link_matching/v2/`.
- `data/id_ledger.json`: `substrand_id` of the 7 unit records. `data/outputs/v2/PDF/index.html` regenerated.
- `src/generate_substrand.py` `SUBSTRAND_NAMES[10]` biology and physics tables set to KICD (adds Bio 1.1/1.2 and Phys 1.1 names
  for the coming builds). `CONTRACT_CHANGELOG.md` data note.

Not changed (historical, left as is, like Chemistry): logs (`logs/pdfs_*`, `logs/regen_all_*`, `logs/quiz_generation/batches.json`),
`dashboards/run_state.json`, `scripts/repair_stubs.py` (one-off record), revised/review-package/backup trees,
`data/outputs/v2/PDF/Biology.zip`, dated reports (`data/cfu_fixes_2026-12-11.md`, `data/kicd_lesson_count_check_2026-12-12.md`),
and the internal pre/post **BuildLog** docx, which cite the old `SS` source path. Pre/post papers and Teacher Guides and the
CFU docx/pptx already print the KICD number (checked: e.g. Pressure Teacher Guide "Sub-Strand 1.2", Radioactivity CFUs "Sub-Strand 2.2").
Pre/post and CFU folders/files carry no number, so they do not move.

## 3. Module keys kept — and a catch for the new builds

Keys stay (`bio_1_2` = Chemicals of Life, `phys_1_1` = Pressure, etc.) for the same reason as Chemistry: dozens of records
(placement plan, teacher-question log, ledgers, STATUS) use them. **Catch:** the new KICD 1.2 Specimen Collection and 1.1 Introduction
to Physics cannot take the keys `bio_1_2` / `phys_1_1`, which are already used. `bio_1_1` is free. Suggested new keys:
`bio_1_1` (Introduction to Biology), `bio_specimen` (Specimen Collection and Preservation), `phys_intro` (Introduction to Physics) —
needs P0's choice before the builds.

## 4. Note for P2 (decks and package)

Exactly these 7 units changed number and folder; `unitId`, `lessonId`, module key, file prefix and lesson content are unchanged:

| unitId | Old folder | New folder | Quick Check stem |
|---|---|---|---|
| ARES-U-AMR2VCEA | `v2/Biology/SS1.2_Chemicals_of_Life` | `v2/Biology/SS1.4_Chemicals_of_Life` | `Biology_G10_SS1.4_Chemicals_of_Life_L<n>` |
| ARES-U-B8G4F4X9 | `v2/Physics/SS1.1_Pressure` | `v2/Physics/SS1.2_Pressure` | `Physics_G10_SS1.2_Pressure_L<n>` |
| ARES-U-TSC48A4C | `v2/Physics/SS1.2_Mechanical_Properties_of_Materials` | `…/SS1.3_Mechanical_Properties_of_Materials` | `Physics_G10_SS1.3_Mechanical_Properties_of_Materials_L<n>` |
| ARES-U-0YH16NKS | `v2/Physics/SS1.3_Temperature_and_Thermal_Expansion` | `…/SS1.4_Temperature_and_Thermal_Expansion` | `Physics_G10_SS1.4_Temperature_and_Thermal_Expansion_L<n>` |
| ARES-U-HRG76MSH | `v2/Physics/SS1.4_Energy,_Work,_Power_and_Machines` | `…/SS1.6_Energy,_Work,_Power_and_Machines` | `Physics_G10_SS1.6_Energy_Work_Power_and_Machines_L<n>` |
| ARES-U-AG5643JF | `v2/Physics/SS3.1_Radioactivity_and_Stability_of_Isotopes` | `…/SS2.2_Radioactivity_and_Stability_of_Isotopes` | `Physics_G10_SS2.2_Radioactivity_and_Stability_of_Isotopes_L<n>` |
| ARES-U-P3KAEX37 | `v2/Physics/SS3.4_Electrostatics` | `v2/Physics/SS3.1_Electrostatics` | `Physics_G10_SS3.1_Electrostatics_L<n>` |

Same moves under `v2/PDF/`. For P2:
- Deck folders and file names that copy the `SS<n>` folder or number should follow the new folder. Read `META.substrand_id`
  from `_data.json`; do not hard-code.
- Any slide that prints the sub-strand number: Pressure is now 1.2 (it printed 1.1 in `_data.json` labels before); the other six
  already printed the KICD number in their lesson labels, but any number taken from `substrand_id` or the folder was the old one.
- Pressure lesson labels (`lesson.substrand`) changed text: "Sub-Strand 1.1: Pressure" → "Sub-Strand 1.2: Pressure".
- CFU and pre/post files: no path change, no content change.
- Physics strand order is now 1.1 Intro (unbuilt), 1.2 Pressure, 1.3 Mechanical, 1.4 Temperature, 1.5 Moments, 1.6 Energy,
  2.1 Waves, 2.2 Radioactivity, 3.1 Electrostatics, 3.2 Current, 3.3 Electronics; package ordering by number changes accordingly.
