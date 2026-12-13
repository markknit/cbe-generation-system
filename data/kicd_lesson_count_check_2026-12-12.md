# KICD suggested lessons vs our Grade 10 lesson plans (2026-12-12)

P0 brief 20261212T234734Z-P1, part A (Mark, 2026-12-12: "have P1 compare lesson counts against KICD"). Read and report only. No lesson content was changed, and nothing here is new content.

## 1. Sources

| Subject | KICD summary table (suggested lessons per sub-strand) | Period length |
|---|---|---|
| Biology | `data/raw/curriculum_pdfs/Grade10_Biology_CBE_Curriculum.pdf`, PDF page 16 (printed xii), "Summary of Strands and Sub Strands"; total 180 on PDF p.17 | 40 min: "No of Lessons Per Week (40 minutes per lesson)", PDF p.11, Lesson Distribution table (elective 6 a week) |
| Chemistry | `Grade10_Chemistry_CBE_Curriculum.pdf`, PDF p.15-16 (printed xi-xii); total 180 | same, PDF p.11 |
| Physics | `Grade10_Physics_CBE_Curriculum.pdf`, PDF p.15-16 (printed xi-xii); total 180 | same, PDF p.11 |
| Maths (`v2/Maths`, `math_*`) and Core Maths (`v2/Core_Mathematics`) | `Grade10_Mathematics_Curriculum.pdf` (KICD March 2025), PDF p.15-16 (printed xi-xii); total 180. The July 2025 Core Mathematics design (`CBE_Curriculums/Grade 10/STEM/Core Mathematics Grade 10 - July 2025.pdf`; OCR `data/raw/curriculum_text/core_mathematics.raw.txt`) has no lessons column in its summary. It prints counts only inside the 3.1 and 3.2 rows: "(16 lessons)" at raw lines 1557-1558 and "(12 lessons)" at line 1643, also recorded in `HANDOFF_new_stem_subjects_2026-07-28.md` line 93. Both match the March PDF, so the March numbers are used for Core as well. That is an assumption. | 40 min, same table |
| Essential Maths | **None.** The summary (`essential_mathematics.txt` lines 353-366; checked against the page image of the July 2025 PDF) has only Strand and Sub-strand columns. The OCR text has no per-sub-strand lesson notes. | 40 min (`essential_mathematics.txt` line 272); 5 lessons a week (raw lines 255-275) |
| General Science | **None.** The summary (`general_science.txt` lines 348-367; checked against the page image) has only Strand and Sub-strand columns. | 40 min (`general_science.txt` line 280); elective 5 a week (OCR raw lines 264-281) |

Every KICD summary carries the same note: "The suggested number of lessons per Sub-Strand may be less or more depending on the context."

Our figures come from `data/outputs/v2/<Subject>/<SS>/*_data.json`, `LESSONS[]`: the lesson count, and minutes taken from the first "N min" in each lesson's `duration` (every lesson has 40 or 80). KICD minutes = suggested lessons × 40. Sub-strands are matched by **name**, not folder number: our Physics and Biology folder numbers differ from KICD.

## 2. Table

### Biology

| KICD | Sub-strand | KICD lessons | KICD min | Our folder | Our lessons (of which 80-min) | Our min | Ours / KICD (min) |
|---|---|---|---|---|---|---|---|
| 1.1 | Introduction to Biology | 6 | 240 | **not built** | — | — | — |
| 1.2 | Specimen Collection and Preservation | 14 | 560 | **not built** | — | — | — |
| 1.3 | Cell Structure and Specialisation | 20 | 800 | `SS1.3_Cell_Structure_and_Specialisation` | 12 (9) | 840 | 105% |
| 1.4 | Chemicals of Life | 24 | 960 | `SS1.2_Chemicals_of_Life` | 9 (8) | 680 | 71% |
| 2.1 | Nutrition (plants) | 12 | 480 | `SS2.1_Plant_Nutrition` | 10 (4) | 560 | 117% |
| 2.2 | Transport (plants) | 22 | 880 | `SS2.2_Plant_Transport` | 10 (9) | 760 | 86% |
| 2.3 | Gaseous Exchange and Respiration (plants) | 22 | 880 | `SS2.3_Plant_Gaseous_Exchange_and_Respiration` | 12 (8) | 800 | 91% |
| 3.1 | Nutrition (animals) | 12 | 480 | `SS3.1_Animal_Nutrition` | 8 (7) | 600 | 125% |
| 3.2 | Transport (animals) | 24 | 960 | `SS3.2_Animal_Transport` | 12 (9) | 840 | 88% |
| 3.3 | Gaseous Exchange and Respiration (animals) | 24 | 960 | `SS3.3_Animal_Gaseous_Exchange_and_Respiration` | 12 (11) | 920 | 96% |
| | **Total** | **180** | **7200** | | **85** | **6000** | 83% |

### Chemistry

| KICD | Sub-strand | KICD lessons | KICD min | Our folder | Our lessons (of which 80-min) | Our min | Ours / KICD (min) |
|---|---|---|---|---|---|---|---|
| 1.1 | Introduction to Chemistry | 10 | 400 | `SS1.1_Introduction_to_Chemistry` | 8 (3) | 440 | 110% |
| 1.2 | The Atom | 20 | 800 | `SS1.2_The_Atom` | 9 (8) | 680 | 85% |
| 1.3 | The Periodic Table | 30 | 1200 | `SS1.3_The_Periodic_Table` | 16 (2) | 720 | 60% |
| 1.4 | Chemical Bonding | 26 | 1040 | `SS1.4_Chemical_Bonding` | 13 (11) | 960 | 92% |
| 1.5 | Periodicity | 34 | 1360 | `SS1.5_Periodicity` | 34 (25) | 2360 | 174% |
| 2.1 | Acids and Bases | 30 | 1200 | `SS2.1_Acids_and_Bases` | 10 (8) | 720 | 60% |
| 2.2 | Introduction to Salts | 30 | 1200 | `SS2.2_Introduction_to_Salts` | 8 (7) | 600 | 50% |
| | **Total** | **180** | **7200** | | **98** | **6480** | 90% |

### Physics

| KICD | Sub-strand | KICD lessons | KICD min | Our folder | Our lessons (of which 80-min) | Our min | Ours / KICD (min) |
|---|---|---|---|---|---|---|---|
| 1.1 | Introduction to Physics | 7 | 280 | **not built** | — | — | — |
| 1.2 | Pressure | 19 | 760 | `SS1.1_Pressure` | 7 (3) | 400 | 53% |
| 1.3 | Mechanical Properties of Materials | 12 | 480 | `SS1.2_Mechanical_Properties_of_Materials` | 6 (4) | 400 | 83% |
| 1.4 | Temperature and Thermal Expansion | 12 | 480 | `SS1.3_Temperature_and_Thermal_Expansion` | 6 (5) | 440 | 92% |
| 1.5 | Moments and Equilibrium | 18 | 720 | `SS1.5_Moments_of_Equilibrium` | 6 (5) | 440 | 61% |
| 1.6 | Energy, Work, Power and Machines | 20 | 800 | `SS1.4_Energy,_Work,_Power_and_Machines` | 10 (9) | 760 | 95% |
| 2.1 | Properties of Waves | 19 | 760 | `SS2.1_Properties_of_Waves` | 12 (7) | 760 | 100% |
| 2.2 | Radioactivity and Stability of Isotopes | 19 | 760 | `SS3.1_Radioactivity_and_Stability_of_Isotopes` | 7 (7) | 560 | 74% |
| 3.1 | Electrostatics | 12 | 480 | `SS3.4_Electrostatics` | 9 (8) | 680 | 142% |
| 3.2 | Current Electricity | 22 | 880 | `SS3.2_Current_Electricity` | 12 (10) | 880 | 100% |
| 3.3 | Introduction to Electronics | 7 | 280 | `SS3.3_Introduction_to_Electronics` | 7 (6) | 520 | 186% |
| 4.1 | Greenhouse Effect and Climate Change | 6 | 240 | `SS4.1_Greenhouse_Effect_and_Climate_Change` | 6 (4) | 400 | 167% |
| 4.2 | Introduction to Space Physics | 7 | 280 | `SS4.2_Introduction_to_Space_Physics` | 8 (7) | 600 | 214% |
| | **Total** | **180** | **7200** | | **96** | **6840** | 95% |

### Maths

| KICD | Sub-strand | KICD lessons | KICD min | Our folder | Our lessons (of which 80-min) | Our min | Ours / KICD (min) |
|---|---|---|---|---|---|---|---|
| 1.1 | Real Numbers | 8 | 320 | `SS1.1_Real_Numbers` | 8 (0) | 320 | 100% |
| 1.2 | Indices and Logarithms | 8 | 320 | `SS1.2_Indices_and_Logarithms` | 8 (0) | 320 | 100% |
| 1.3 | Quadratic Expressions and Equations | 16 | 640 | `SS1.3_Quadratic_Expressions_and_Equations` | 8 (1) | 360 | 56% |
| 2.1 | Similarity and Enlargement | 12 | 480 | `SS2.1_Similarity_and_Enlargement` | 8 (0) | 320 | 67% |
| 2.2 | Reflection and Congruence | 12 | 480 | `SS2.2_Reflection_and_Congruence` | 8 (0) | 320 | 67% |
| 2.3 | Rotation | 10 | 400 | `SS2.3_Rotation` | 8 (0) | 320 | 80% |
| 2.4 | Trigonometry 1 | 15 | 600 | `SS2.4_Trigonometry_1` | 8 (0) | 320 | 53% |
| 2.5 | Area of Polygons | 14 | 560 | `SS2.5_Area_of_Polygons` | 8 (0) | 320 | 57% |
| 2.6 | Area of a Part of a Circle | 12 | 480 | `SS2.6_Area_of_a_Part_of_a_Circle` | 12 (0) | 480 | 100% |
| 2.7 | Surface Area and Volume of Solids | 15 | 600 | `SS2.7_Surface_Area_and_Volume_of_Solids` | 8 (0) | 320 | 53% |
| 2.8 | Vectors 1 | 15 | 600 | `SS2.8_Vectors` | 8 (0) | 320 | 53% |
| 2.9 | Linear Motion | 15 | 600 | `SS2.9_Linear_Motion` | 13 (0) | 520 | 87% |
| 3.1 | Statistics I | 16 | 640 | `SS3.1_Statistics_I` | 16 (0) | 640 | 100% |
| 3.2 | Probability I | 12 | 480 | `SS3.2_Probability_I` | 12 (0) | 480 | 100% |
| | **Total** | **180** | **7200** | | **133** | **5360** | 74% |

### Core Mathematics

| KICD | Sub-strand | KICD lessons | KICD min | Our folder | Our lessons (of which 80-min) | Our min | Ours / KICD (min) |
|---|---|---|---|---|---|---|---|
| 1.1 | Real Numbers | 8 | 320 | `SS1.1_Real_Numbers` | 10 (0) | 400 | 125% |
| 1.2 | Indices and Logarithms | 8 | 320 | `SS1.2_Indices_and_Logarithms` | 14 (0) | 560 | 175% |
| 1.3 | Quadratic Expressions and Equations | 16 | 640 | `SS1.3_Quadratic_Expressions_and_Equations` | 14 (0) | 560 | 88% |
| 2.1 | Similarity and Enlargement | 12 | 480 | `SS2.1_Similarity_and_Enlargement` | 13 (0) | 520 | 108% |
| 2.2 | Reflection and Congruence | 12 | 480 | `SS2.2_Reflection_and_Congruence` | 13 (0) | 520 | 108% |
| 2.3 | Rotation | 10 | 400 | `SS2.3_Rotation` | 12 (0) | 480 | 120% |
| 2.4 | Trigonometry 1 | 15 | 600 | `SS2.4_Trigonometry_1` | 15 (0) | 600 | 100% |
| 2.5 | Area of Polygons | 14 | 560 | `SS2.5_Area_of_Polygons` | 12 (0) | 480 | 86% |
| 2.6 | Area of a Part of a Circle | 12 | 480 | `SS2.6_Area_of_a_Part_of_a_Circle` | 12 (0) | 480 | 100% |
| 2.7 | Surface Area and Volume of Solids | 15 | 600 | `SS2.7_Surface_Area_and_Volume_of_Solids` | 14 (0) | 560 | 93% |
| 2.8 | Vectors 1 | 15 | 600 | `SS2.8_Vectors_I` | 13 (0) | 520 | 87% |
| 2.9 | Linear Motion | 15 | 600 | `SS2.9_Linear_Motion` | 12 (0) | 480 | 80% |
| 3.1 | Statistics I | 16 | 640 | `SS3.1_Statistics_I` | 16 (0) | 640 | 100% |
| 3.2 | Probability I | 12 | 480 | `SS3.2_Probability_I` | 12 (0) | 480 | 100% |
| | **Total** | **180** | **7200** | | **182** | **7280** | 101% |

### Essential Mathematics

| KICD | Sub-strand | KICD lessons | KICD min | Our folder | Our lessons (of which 80-min) | Our min | Ours / KICD (min) |
|---|---|---|---|---|---|---|---|
| 1.1 | Real Numbers | not stated | — | `SS1.1_Real_Numbers` | 8 (0) | 320 | — |
| 1.2 | Indices | not stated | — | `SS1.2_Indices` | 8 (0) | 320 | — |
| 1.3 | Quadratic Equations | not stated | — | `SS1.3_Quadratic_Equations_I` | 9 (0) | 360 | — |
| 2.1 | Similarity and Enlargement | not stated | — | `SS2.1_Similarity_and_Enlargement` | 12 (0) | 480 | — |
| 2.2 | Reflection | not stated | — | `SS2.2_Reflection` | 11 (0) | 440 | — |
| 2.3 | Trigonometry | not stated | — | `SS2.3_Trigonometry` | 12 (0) | 480 | — |
| 2.4 | Area of Polygons | not stated | — | `SS2.4_Area_of_Polygons` | 11 (0) | 440 | — |
| 2.5 | Area of part of a circle | not stated | — | `SS2.5_Area_of_a_Part_of_a_Circle` | 10 (0) | 400 | — |
| 2.6 | Surface area of solids | not stated | — | `SS2.6_Surface_Area_of_Solids` | 12 (0) | 480 | — |
| 2.7 | Volume and Capacity | not stated | — | `SS2.7_Volume_and_Capacity` | 12 (0) | 480 | — |
| 2.8 | Commercial Arithmetic 1 | not stated | — | `SS2.8_Commercial_Arithmetic_1` | 9 (0) | 360 | — |
| 3.1 | Statistics 1 | not stated | — | `SS3.1_Statistics_I` | 11 (0) | 440 | — |
| 3.2 | Probability I | not stated | — | `SS3.2_Probability_I` | 10 (0) | 400 | — |
| | **Total** | **n/s** | **—** | | **135** | **5400** | — |

### General Science

| KICD | Sub-strand | KICD lessons | KICD min | Our folder | Our lessons (of which 80-min) | Our min | Ours / KICD (min) |
|---|---|---|---|---|---|---|---|
| 1.1 | Introduction to General Science | not stated | — | `SS1.1_Introduction_to_General_Science` | 7 (0) | 280 | — |
| 1.2 | The Cell | not stated | — | `SS1.2_The_Cell` | 12 (0) | 480 | — |
| 1.3 | Nutrition in Animals | not stated | — | `SS1.3_Nutrition_in_Animals` | 13 (0) | 520 | — |
| 1.4 | Transport in Plants | not stated | — | `SS1.4_Transport_in_Plants` | 12 (0) | 480 | — |
| 1.5 | Respiration | not stated | — | `SS1.5_Respiration` | 12 (0) | 480 | — |
| 1.6 | Plant Growth and Development | not stated | — | `SS1.6_Plant_Growth_and_Development` | 12 (0) | 480 | — |
| 1.7 | Microorganisms | not stated | — | `SS1.7_Microorganisms` | 12 (0) | 480 | — |
| 2.1 | The Periodic Table | not stated | — | `SS2.1_The_Periodic_Table` | 15 (0) | 600 | — |
| 2.2 | Chemical Families | not stated | — | `SS2.2_Chemical_Families` | 12 (0) | 480 | — |
| 2.3 | Chemical Bonding | not stated | — | `SS2.3_Chemical_Bonding` | 14 (0) | 560 | — |
| 2.4 | Acids, Bases and Salts | not stated | — | `SS2.4_Acids_Bases_and_Salts` | 10 (0) | 400 | — |
| 2.5 | Rates of Reactions | not stated | — | `SS2.5_Rates_of_Reactions` | 13 (0) | 520 | — |
| 3.1 | Turning Effect of Force | not stated | — | `SS3.1_Turning_Effect_of_Force` | 12 (0) | 480 | — |
| 3.2 | Linear Motion | not stated | — | `SS3.2_Linear_Motion` | 13 (0) | 520 | — |
| 3.3 | Waves | not stated | — | `SS3.3_Waves` | 13 (0) | 520 | — |
| 3.4 | Magnetism and Electromagnetic Induction | not stated | — | `SS3.4_Magnetism_and_Electromagnetic_Induction` | 15 (0) | 600 | — |
| | **Total** | **n/s** | **—** | | **197** | **7880** | — |

Totals by minutes against KICD's 7,200-minute year (180 × 40): Biology 83% (94% leaving out the two sub-strands we never built), Chemistry 90%, Physics 95% (99% leaving out Introduction to Physics), Maths (`math_*`) 74%, Core Maths 101%. For Essential Maths and General Science there is no KICD per-sub-strand number. If a year is 30 weeks (180 ÷ 6 for the March 2025 electives, an inference), 5 lessons a week gives about 150 lessons (6,000 min). Our Essential Maths has 135 lessons (5,400 min) and General Science 197 (7,880 min). This year figure is derived, not stated by KICD.

## 3. Why the gaps

**(a) Our lessons combine periods.** 205 of our Grade 10 lessons are 80 minutes (two periods): Physics 75, Biology 65, Chemistry 64, Maths 1 (`math_1_3`). Core, EM and GS are all 40 minutes. So in the sciences, counting lessons overstates the gap. Example: The Atom is 9 lessons against KICD's 20, but 680 of 800 minutes (85%). Bonding: 13 against 26, 92%. Biology 3.3: 12 against 24, 96%. Measured in minutes, most science sub-strands are 85-100% of KICD.

**(b) SeaVuria's schemes of work do not set a count.** None of the 35 templates in `data/raw/CBE LESSON TEMPLATES/` states a number of lessons or a lesson length. There is no "40/80 minutes", "double" or "period" anywhere (all paragraphs and table cells read, nested tables included). Ten give a count only through numbered "Lesson N" headings: Bio 2.1 12, Bio 2.3 about 5, Math 1.1 6, Math 1.2 5, Phys 1.3 12, Phys 1.6 20 (numbered in pairs, "Lesson 19-20", which suggests doubles but does not say so), Phys 2.2 5, Phys 3.3 7, Phys 4.1 6, Phys 4.2 7. The rest list topics only (4-10 topics) or leave the sequence cell empty. Where a template has numbers, they are about equal to or below ours and often far below KICD (Radioactivity 5 against KICD 19). Our science units were generated to the template form. STATUS 2026-12-04 records that the teachers' 3 December list gives 10/10/7 lessons for Chemistry 1.1/1.3/1.5. The Lesson Sequence Package Guide (repo root) says nothing about lesson counts or period length. It defines a deck as "one class period". In short, the plans follow SeaVuria's templates, which plan fewer lessons than KICD and never cite KICD's numbers.

**(c) Sub-strands never built.** Biology KICD 1.1 Introduction to Biology (6) and 1.2 Specimen Collection and Preservation (14), and Physics 1.1 Introduction to Physics (7). Chemistry 1.1 is now included (Mark, 2026-12-12), so the same question applies to these three.

**(d) Genuinely short (under 75% of KICD minutes):**
- Chemistry 2.2 Introduction to Salts 50%, 2.1 Acids and Bases 60%, 1.3 The Periodic Table 60%.
- Physics 1.2 Pressure 53%, 1.5 Moments and Equilibrium 61%, 2.2 Radioactivity 74%.
- Biology 1.4 Chemicals of Life 71%.
- Maths (`math_*`) 1.3 Quadratics 56%, 2.1 Similarity 67%, 2.2 Reflection 67%, 2.4 Trigonometry 53%, 2.5 Area of Polygons 57%, 2.7 Surface Area and Volume 53%, 2.8 Vectors 53%. These are 8 × 40-minute units. The Core_Mathematics set covers the same 14 sub-strands at 80-175% (101% overall).

**Over KICD by a lot:** Chemistry 1.5 Periodicity 174% (34 lessons, but many are 80 minutes, so the count matches while the time does not); Physics 4.2 214%, 3.3 186%, 4.1 167%, 3.1 Electrostatics 142%.

## 4. Recommendation (no content is invented here)

1. Compare by minutes, not by lesson count, in any report to Mark or SeaVuria. The lesson count understates the sciences.
2. Ask the subject leads, per sub-strand, about the short list in 3(d), starting with Chemistry 2.2, 2.1 and 1.3 and Physics 1.2 and 1.5: is the KICD content covered at this length, or should lessons be added? KICD allows "less or more depending on context". Any added lessons are a generation run that needs Mark's approval and would change the pre/post, CFU and deck work for that unit.
3. Maths: two sets cover the same 14 sub-strands. `Core_Mathematics` meets KICD time and `Maths` (`math_*`) is at 74%. Mark should confirm which set is the deliverable before any lessons are added to `math_*`.
4. Ask Mark whether Biology 1.1, Biology 1.2 and Physics 1.1 should be built, now that Chemistry 1.1 is included.
5. The over-length units (Chemistry 1.5, Physics 3.1, 3.3, 4.1, 4.2) need no action unless timetables are tight. Teachers may choose to shorten them.
6. Essential Maths and General Science: nothing to compare per sub-strand. If Mark wants a check, ask SeaVuria or KICD for suggested lessons.

Method: script over `*_data.json` (counts re-derived 2026-12-12); KICD pages read with `pdftotext -layout` and, for the July 2025 single-page PDFs, page images. SoW templates read by a P1 subagent with python-docx; two templates spot-checked by P1.
