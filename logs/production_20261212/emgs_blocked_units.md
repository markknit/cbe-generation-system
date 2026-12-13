# EM/GS units blocked on P1 inputs (stage 6)

First written 2026-12-13 (P0 brief 20261213T015810Z-P2); **updated 2026-12-13 (P0 brief 20261213T074943Z-P2)** against P1 `origin/main` `9a86c623`.
Lesson data (`data/outputs/v2/<Subject>/<unit>/*_data.json`) exists for all 29 EM/GS units, so every unit without decks is packaged plans-only.

A unit needs, before decks can be made:
1. **CFU file** `data/cfu_pilot_2026-12-06/substrands/<essmath|gensci>_<s>_<n>.json`, **and** its rows in P1's `MANIFEST.json` and
   `data/p1_to_p2_2026-12-07/CFU_PLACEMENT_PLAN_2026-12-09.csv` (released). `src/cfu_data.py` holds back every CFU the plan does not list.
2. **pre/post set** `data/pre_post_assessments/<Essential_Mathematics|General_Science>_<Unit_name>_v<N>/` (EM: Core papers as for Maths; P1 uses `_v3` for EM, `_v2` for GS).
   Matched by `package_decks.latest_prepost` (subject and unit name, non-alphanumerics to `_`, highest `_v<N>`).
After both land: diagram survey (~$0.004/lesson), deck batch (~$0.5-0.9/lesson), aids (~$0.03/lesson).

## Batch 1: released, built in this run
`essmath_1_1`, `essmath_1_3`, `essmath_2_5`, `gensci_1_3`, `gensci_1_4`: MANIFEST + 44 plan rows on P1 `9a86c623`, taken into this branch in `9ea5262e`.
Their 44 lessons with BUILD CFUs were rebuilt (run `g10_emgs1cfu`); the 8 lessons with no planned CFU were unchanged. No longer blocked.
Also built (released earlier): EM 1.2 Indices, GS 1.2 The Cell. Built EM/GS total: 7 units, 72 lessons.

## Batch 2: CFUs and pre/post committed by P1, NOT released (not built, per the brief)
| Subject | Unit | Lessons | Needs |
|---|---|---|---|
| Essential Mathematics | SS2.2 Reflection | 11 | **Release only:** MANIFEST row + placement-plan rows for `essmath_2_2` (10 CFUs in `substrands/essmath_2_2.json`); pre/post `Essential_Mathematics_Reflection_v3` is on P1 main, merge it into this branch |
| Essential Mathematics | SS2.8 Commercial Arithmetic 1 | 9 | **Release only:** MANIFEST row + placement-plan rows for `essmath_2_8` (8 CFUs in `substrands/essmath_2_8.json`); pre/post `Essential_Mathematics_Commercial_Arithmetic_1_v3` is on P1 main, merge it into this branch |
| Essential Mathematics | SS3.2 Probability I | 10 | **Release only:** MANIFEST row + placement-plan rows for `essmath_3_2` (9 CFUs in `substrands/essmath_3_2.json`); pre/post `Essential_Mathematics_Probability_I_v3` is on P1 main, merge it into this branch |
| General Science | SS1.5 Respiration | 12 | **Release only:** MANIFEST row + placement-plan rows for `gensci_1_5` (10 CFUs in `substrands/gensci_1_5.json`); pre/post `General_Science_Respiration_v2` is on P1 main, merge it into this branch |
| General Science | SS1.6 Plant Growth and Development | 12 | **Release only:** MANIFEST row + placement-plan rows for `gensci_1_6` (10 CFUs in `substrands/gensci_1_6.json`); pre/post `General_Science_Plant_Growth_and_Development_v2` is on P1 main, merge it into this branch |

Totals batch 2: EM 3 units, GS 2 units; 5 units / 54 lessons.

## Blocked on both CFUs and pre/post (nothing from P1 yet)
| Subject | Unit | Lessons | Needs |
|---|---|---|---|
| Essential Mathematics | SS2.1 Similarity and Enlargement | 12 | CFUs `essmath_2_1.json`; pre/post `Essential_Mathematics_Similarity_and_Enlargement_v<N>` |
| Essential Mathematics | SS2.3 Trigonometry | 12 | CFUs `essmath_2_3.json`; pre/post `Essential_Mathematics_Trigonometry_v<N>` |
| Essential Mathematics | SS2.4 Area of Polygons | 11 | CFUs `essmath_2_4.json`; pre/post `Essential_Mathematics_Area_of_Polygons_v<N>` |
| Essential Mathematics | SS2.6 Surface Area of Solids | 12 | CFUs `essmath_2_6.json`; pre/post `Essential_Mathematics_Surface_Area_of_Solids_v<N>` |
| Essential Mathematics | SS2.7 Volume and Capacity | 12 | CFUs `essmath_2_7.json`; pre/post `Essential_Mathematics_Volume_and_Capacity_v<N>` |
| Essential Mathematics | SS3.1 Statistics I | 11 | CFUs `essmath_3_1.json`; pre/post `Essential_Mathematics_Statistics_I_v<N>` |
| General Science | SS1.1 Introduction to General Science | 7 | CFUs `gensci_1_1.json`; pre/post `General_Science_Introduction_to_General_Science_v<N>` |
| General Science | SS1.7 Microorganisms | 12 | CFUs `gensci_1_7.json`; pre/post `General_Science_Microorganisms_v<N>` |
| General Science | SS2.1 The Periodic Table | 15 | CFUs `gensci_2_1.json`; pre/post `General_Science_The_Periodic_Table_v<N>` |
| General Science | SS2.2 Chemical Families | 12 | CFUs `gensci_2_2.json`; pre/post `General_Science_Chemical_Families_v<N>` |
| General Science | SS2.3 Chemical Bonding | 14 | CFUs `gensci_2_3.json`; pre/post `General_Science_Chemical_Bonding_v<N>` |
| General Science | SS2.4 Acids, Bases and Salts | 10 | CFUs `gensci_2_4.json`; pre/post `General_Science_Acids_Bases_and_Salts_v<N>` |
| General Science | SS2.5 Rates of Reactions | 13 | CFUs `gensci_2_5.json`; pre/post `General_Science_Rates_of_Reactions_v<N>` |
| General Science | SS3.1 Turning Effect of Force | 12 | CFUs `gensci_3_1.json`; pre/post `General_Science_Turning_Effect_of_Force_v<N>` |
| General Science | SS3.2 Linear Motion | 13 | CFUs `gensci_3_2.json`; pre/post `General_Science_Linear_Motion_v<N>` |
| General Science | SS3.3 Waves | 13 | CFUs `gensci_3_3.json`; pre/post `General_Science_Waves_v<N>` |
| General Science | SS3.4 Magnetism and Electromagnetic Induction | 15 | CFUs `gensci_3_4.json`; pre/post `General_Science_Magnetism_and_Electromagnetic_Induction_v<N>` |

Totals: EM 6 units, GS 11 units; 17 units / 206 lessons.

Overall: 22 EM/GS units / 260 lessons still without decks.
