# Pre/post teacher-question register (P1, 2026-12-10)

**Status:** built by script, **read by P1 only as a sample, not line by line**. Nothing has been sent. P1 does not contact leads; P0 sends, after reading. Wording is the Build Log's own, so it contains internal terms (v2, Section 4, codes such as M5) that P0 should rephrase for teachers.

**383 rows** from 40 sets (latest version per unit: science v2, Maths v3). Owner per row is in `whoAnswers` (same owners as the CFU register).

| Kind | Rows | Meaning |
|---|---|---|
| JUDGE | 295 | A line under the Build Log's own "For the teacher to judge" section. A real question. |
| CHECK | 71 | A line from Build Log Section 4 (unit problems) or 5 (assumptions) that carries an explicit ask (confirm, whether, should, a question mark, etc.). Some are statements; read before sending. |
| GLOBAL | 6 | Same wording in 4 or more sets, collapsed to one row (the `source` column lists the sets). |
| PILOT-DOC | 11 | Items of `PrePost_Pilot_Teacher_Questions.docx` (A1 to D6) that no Build Log row restates. 13 others were merged into the matching, current Build Log row (their proposal is in `ourProposal`). |

By subject: All 6, Biology 97, Chemistry 66, Mathematics 97, Physics 117. **26 rows are on HOLD** (Maths Essential-only; the Maths pilot is Core only, Mark 2026-12-10). Do not send them unless Mark says the Essential paper is back.

## Not in the register, and why
- **792 lines** of Build Log Sections 4 and 5 are statements with no ask (301 unit problems, 491 assumptions: layout, Kenyan places, codes, point totals). They stay in the Build Logs. The unit-problem lines are mostly lesson-plan defects for the lesson owners, not teacher questions.
- **The design question** (parts hinting at later parts, the STATUS row's third source) was **decided by Mark on 2026-12-06** ('keep the design') and removed from the covering note. Not a row.
- **The covering note** (2026-12-05) has no pre/post teacher question; its section 5 says no set has been teacher-reviewed.
- **Superseded sets:** the v1 sets and the Maths Indices v2 draft (replaced by v3).
- **Build Log sections 6 (invented numbers) and 7 (self-check)** are not read as questions. Section 10 and 'Guide issues' are for P1, not teachers.

## Rows per unit
| Module | Unit | JUDGE | CHECK | PILOT-DOC |
|---|---|---|---|---|
| bio_1_2 | Chemicals of Life | 12 | 0 | 0 |
| bio_1_3 | Cell Structure and Specialisation | 9 | 2 | 0 |
| bio_2_1 | Plant Nutrition | 12 | 3 | 0 |
| bio_2_2 | Plant Transport | 9 | 4 | 0 |
| bio_2_3 | Plant Gaseous Exchange and Respiration | 8 | 3 | 2 |
| bio_3_1 | Animal Nutrition | 10 | 0 | 0 |
| bio_3_2 | Transport in Animals | 9 | 1 | 0 |
| bio_3_3 | Animal Gaseous Exchange and Respiration | 11 | 2 | 0 |
| chem_1_2 | The Atom | 10 | 4 | 2 |
| chem_1_3 | The Periodic Table | 6 | 4 | 0 |
| chem_1_4 | Chemical Bonding | 7 | 0 | 0 |
| chem_1_5 | Periodicity | 6 | 0 | 0 |
| chem_2_1 | Introduction to Salts | 11 | 3 | 0 |
| chem_3_1 | Acids and Bases | 9 | 4 | 0 |
| math_1_1 | Real Numbers | 5 | 3 | 0 |
| math_1_2 | Indices and Logarithms | 6 | 2 | 0 |
| math_1_3 | Quadratic Expressions and Equations | 5 | 1 | 0 |
| math_2_1 | Similarity and Enlargement | 5 | 1 | 0 |
| math_2_2 | Reflection and Congruence | 6 | 3 | 0 |
| math_2_3 | Rotation | 5 | 1 | 0 |
| math_2_4 | Trigonometry 1 | 5 | 3 | 0 |
| math_2_5 | Area of Polygons | 5 | 1 | 0 |
| math_2_6 | Area of a Part of a Circle | 5 | 2 | 0 |
| math_2_7 | Surface Area and Volume of Solids | 5 | 2 | 0 |
| math_2_8 | Vectors | 5 | 1 | 0 |
| math_2_9 | Linear Motion | 4 | 2 | 0 |
| math_3_1 | Statistics I | 5 | 0 | 0 |
| math_3_2 | Probability I | 4 | 1 | 0 |
| phys_1_1 | Pressure | 5 | 2 | 0 |
| phys_1_2 | Mechanical Properties of Materials | 7 | 1 | 0 |
| phys_1_3 | Temperature and Thermal Expansion | 7 | 1 | 0 |
| phys_1_4 | Energy, Work, Power and Machines | 9 | 0 | 0 |
| phys_1_5 | Moments and Equilibrium | 8 | 1 | 2 |
| phys_2_1 | Properties of Waves | 9 | 1 | 0 |
| phys_3_1 | Radioactivity and Stability of Isotopes | 9 | 0 | 0 |
| phys_3_2 | Current Electricity | 8 | 3 | 0 |
| phys_3_3 | Introduction to Electronics | 9 | 1 | 0 |
| phys_3_4 | Electrostatics | 8 | 3 | 0 |
| phys_4_1 | Greenhouse Effect and Climate Change | 9 | 3 | 0 |
| phys_4_2 | Introduction to Space Physics | 8 | 2 | 0 |

## Columns
`id` (module-J/C/G number, in Build Log order; rebuilding from changed logs can renumber), `module`, `subject`, `unit`, `unitId` (permanent), `kind`, `source`, `refs` (question numbers found in the text), `whoAnswers`, `question`, `ourProposal` (only where the pilot docx had one), `note`, `status`, then blank `answer`, `answeredBy`, `answeredOn` for whoever records the reply.

Rebuild: `venv/bin/python3 scripts/build_prepost_question_register.py --write` (read-only on the Build Logs; overwrites this file and the CSV).
