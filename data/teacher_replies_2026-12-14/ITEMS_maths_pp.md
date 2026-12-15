# ITEMS: Maths pre/post (teacher-reply pass 2026-12-14, worker maths_pp)

Sources: r3 = "Priority 2_ Check CFU and Pre_Post Assessments.docx" (_extracted/priority2_cfu_prepost.txt); triage_P0.md section 2 item 10.
All files are in data/pre_post_assessments/Mathematics_<Unit>_v3/ (Core + Essential QuestionBooklet, TeacherGuide, TeacherGuide_Core, BuildLog) and the builder sources in data/cfu_pilot_2026-12-06/source/.
Keys, answer letters, item codes, item counts, points and the AnswerSheet files are UNCHANGED for every unit (AnswerSheet docx byte-identical to HEAD).

## Item decisions

| id | source | teacher answer (short) | decision | status | files |
|---|---|---|---|---|---|
| r3 #7 | r3 | [[Accept]]: A3 becomes a 5, 5, 6 triangle (area 12) | Accept | APPLIED: Area of Polygons A3 stem "sides 5 cm, 5 cm and 6 cm", options 12 / 144 / 16 / 8 cm² (key A unchanged, codes M4/M9/M4 unchanged), arithmetic asserted in the builder; Teacher Guide key "A (12 cm²)", Build Log rows updated. Both papers. | prepost_v3_math_2_5.py; _2_5_codes.json; Mathematics_Area_of_Polygons_v3/* |
| r3 #8 | r3 | [[Change]] "Use simple clear sketches / diagrams. Use the correct format for writing column vectors" (Mark approved 2026-12-14) | Change | APPLIED: 61 sketch placements (59 drawings) in 11 units, Core and Essential booklets wherever the item is printed; column vectors printed stacked in the Vectors set | see table below; prepost_math_figures.py; 4 engines |
| r3 #1 | r3 | no reply = accepted (lead's brief) | Accept | APPLIED to all 14 Maths sets: "Timing (one 40-minute lesson)"; table 3 min hand out / About 35 min (Core) / 30 min (Essential) silent work / 2 min collect = 40; note paragraph after the table (lead's wording); Core booklet "Time: 35 minutes." (Essential stays 30); Core guide "about 35 minutes"; codes JSON core minutes 40 -> 35 | 5 engines + 14 unit builders; prepost_check_maths.py; make_core_guides.py; all 14 sets |

## r3 #8: one row per question touched

| unit | item id | figure added / vector notation | files |
|---|---|---|---|
| Quadratic Expressions and Equations (math_1_3) | E5 | sketch `m1_3_E5` (Core) | Mathematics_Quadratic_Expressions_and_Equations_v3/ booklets |
| Similarity and Enlargement (math_2_1) | I2 | sketch `m2_1_I2` (Core+Essential) | Mathematics_Similarity_and_Enlargement_v3/ booklets |
| Reflection and Congruence (math_2_2) | I6 | sketch `m2_2_I6` (Core+Essential) | Mathematics_Reflection_and_Congruence_v3/ booklets |
| Trigonometry 1 (math_2_4) | R1 | sketch `m2_4_R1` (Core+Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | R2 | sketch `m2_4_R1` (Core+Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | R3 | sketch `m2_4_R3` (Core+Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | E1 | sketch `m2_4_E1` (Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | E2 | sketch `m2_4_E2` (Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | A1 | sketch `m2_4_A1` (Core+Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | A2 | sketch `m2_4_A2` (Core+Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | A3 | sketch `m2_4_A3` (Core+Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | A4 | sketch `m2_4_A4` (Core) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | A5 | sketch `m2_4_A5` (Core) | Mathematics_Trigonometry_1_v3/ booklets |
| Trigonometry 1 (math_2_4) | W1 | sketch `m2_4_W1` (Core+Essential) | Mathematics_Trigonometry_1_v3/ booklets |
| Area of Polygons (math_2_5) | A1 | sketch `m2_5_A1` (Core+Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | A2 | sketch `m2_5_A2` (Core+Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | A3 | sketch `m2_5_A3` (Core+Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | D2 | sketch `m2_5_D2` (Core+Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | B1 | sketch `m2_5_B1` (Core) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | B2 | sketch `m2_5_B2` (Core+Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | E1 | sketch `m2_5_E1` (Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | E3 | sketch `m2_5_E3` (Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | C2 | sketch `m2_5_C2` (Core) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | C3 | sketch `m2_5_C3` (Core) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | E2 | sketch `m2_5_E2` (Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | C4 | sketch `m2_5_C4` (Core) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of Polygons (math_2_5) | W1 | sketch `m2_5_W1` (Core+Essential) | Mathematics_Area_of_Polygons_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | D1 | sketch `m2_6_D1` (Core+Essential) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | D2 | sketch `m2_6_D2` (Core+Essential) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | D4 | sketch `m2_6_D4` (Core+Essential) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | N1 | sketch `m2_6_N1` (Core) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | N3 | sketch `m2_6_N3` (Core) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | G1 | sketch `m2_6_G1` (Core+Essential) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | G3 | sketch `m2_6_G3` (Core+Essential) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | L1 | sketch `m2_6_L1` (Core) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | E2 | sketch `m2_6_E2` (Essential) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Area of a Part of a Circle (math_2_6) | W1 | sketch `m2_6_W1` (Core+Essential) | Mathematics_Area_of_a_Part_of_a_Circle_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | SA1 | sketch `m2_7_SA1` (Core) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | SA2 | sketch `m2_7_SA2` (Core) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | SA3 | sketch `m2_7_SA3` (Core) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | SA4 | sketch `m2_7_SA4` (Core) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | SA5 | sketch `m2_7_SA5` (Core) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | V1 | sketch `m2_7_V1` (Core+Essential) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | V2 | sketch `m2_7_V2` (Core+Essential) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | V4 | sketch `m2_7_V4` (Core+Essential) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | V5 | sketch `m2_7_V5` (Core+Essential) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | SV1 | sketch `m2_7_SV1` (Core) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | CV1 | sketch `m2_7_CV1` (Core) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | E3 | sketch `m2_7_E3` (Essential) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Surface Area and Volume of Solids (math_2_7) | W1 | sketch `m2_7_W1` (Core+Essential) | Mathematics_Surface_Area_and_Volume_of_Solids_v3/ booklets |
| Vectors (math_2_8) | V6 | sketch `m2_8_V6` (Core+Essential) | Mathematics_Vectors_v3/ booklets |
| Vectors (math_2_8) | V11 | sketch `m2_8_V11` (Core) | Mathematics_Vectors_v3/ booklets |
| Linear Motion (math_2_9) | I9 | sketch `m2_9_I9` (Core+Essential) | Mathematics_Linear_Motion_v3/ booklets |
| Linear Motion (math_2_9) | I10 | sketch `m2_9_I10` (Core) | Mathematics_Linear_Motion_v3/ booklets |
| Linear Motion (math_2_9) | I12 | sketch `m2_9_I12` (Core) | Mathematics_Linear_Motion_v3/ booklets |
| Statistics I (math_3_1) | I2 | sketch `m3_1_I2` (Core+Essential) | Mathematics_Statistics_I_v3/ booklets |
| Statistics I (math_3_1) | I10 | sketch `m3_1_I10` (Core) | Mathematics_Statistics_I_v3/ booklets |
| Statistics I (math_3_1) | I13 | sketch `m3_1_I13` (Core) | Mathematics_Statistics_I_v3/ booklets |
| Statistics I (math_3_1) | W1 | sketch `m3_1_W1` (Core+Essential) | Mathematics_Statistics_I_v3/ booklets |
| Probability I (math_3_2) | T1 | sketch `m3_2_T1` (Core) | Mathematics_Probability_I_v3/ booklets |
| Probability I (math_3_2) | T2 | sketch `m3_2_T1` (Core) | Mathematics_Probability_I_v3/ booklets |
| Vectors (math_2_8) | V4, V5, V6, V7, V8, V9, V10, V13, V14 (Core), E1 (Essential T/F), W1 working table, booklet notation note | column vectors printed as a stacked 2 x 1 column (Word equation); the old "(x over y)" text stays as a hidden run so checks / re-letter tools read the same text | Mathematics_Vectors_v3/ booklets, Teacher Guide (+Core), Build Log |

Sketches show only what the stem gives (the asked quantity is blank, "?", h or x); stems/options unchanged. Each sketched booklet gets one title-box line: "The diagrams are sketches and are not drawn to scale. Use the measurements given in the question."
Not sketched (checked): conceptual items (S statements, "which statement" items with no specific figure) and coordinate-only items (Reflection, Rotation, Vectors V9/V12-V14); Real Numbers, Indices and Logarithms, Rotation have no sketch.

## Page counts (Core / Essential booklets, LibreOffice PDF; HEAD was 3 / 3 for all)
Area of a Part of a Circle 5/4; Area of Polygons 5/5; Linear Motion 4/3; Probability I 4/3; Statistics I 4/3; Surface Area and Volume 6/4; Trigonometry 1 5/5; Vectors 5/4; the other six units 3/3.

## Checks (2026-12-14, after the final rebuild)
- scripts/prepost_check_maths.py --unit-id <id> (on a copy without the Core-only guide, as in STATUS): all 14 units 0 FAIL, 0 WARN (172 to 182 PASS).
- prepost_check_maths.py on the essmath_1_2 scan-prototype source set (Essential_Mathematics_Indices_v3, --papers essential): 0 FAIL, 0 WARN, 119 PASS (unchanged).
- python3 scripts/check_cfu_ids.py --prepost: PASS 0 (73 CFU files, 761 CFUs).
- python3 scripts/check_attribution.py data/pre_post_assessments/Mathematics_*_v3: FAIL files: 0.
- make_core_guides.py scan: 13 OK, Linear Motion's 2 known false positives ("20 points" is the real Core total).
- Builders deterministic: rebuilt twice (and once with venv/bin/python -I, as run_pass.sh does): identical sha256.
- Visual: all 59 drawings checked against their stems (contact sheets), booklet pages rendered (Trigonometry 1, Linear Motion, Statistics I, Probability I, Vectors, Surface Area).
