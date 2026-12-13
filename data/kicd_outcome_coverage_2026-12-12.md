# KICD outcome coverage check, Grade 10 Biology, Chemistry, Physics, Maths (2026-12-12)

P0 brief 20261213T002501Z-P1, Part B. Read and report only: no lesson content changed, no lessons added, no model calls.
Follows `data/kicd_lesson_count_check_2026-12-12.md` (minutes) and uses the KICD numbers from `data/bio_phys_renumber_2026-12-12.md`.

## Method and sources

- **KICD side.** Text: `data/raw/curriculum_text/g10_{biology,chemistry,physics,mathematics}_kicd_layout.txt`, which are `pdftotext -layout` of
  `data/raw/curriculum_pdfs/Grade10_*.pdf` with `=== PDF PAGE N ===` markers (committed together with this file). Cites are "p.N L123":
  PDF page (not the printed page; Maths PDF page = printed + 17) and line in that layout file. Columns run together in the layout text, so
  an outcome's line is where its letter appears. A cite near a page break may be one page off (the marker sits a few lines after the page footer).
- **Core Mathematics** uses the July 2025 design (`data/raw/curriculum_text/core_mathematics.txt`, OCR, cited "L123"). That OCR file has no
  outcome tables for 1.1, 1.2, 1.3, 2.5, 2.6, 2.7 (and repeats the 2.4 e/f block); those rows were read by OCR of
  `CBE_Curriculums/Grade 10/STEM/Grade10_CoreMath.pdf` (screen capture of the same design, no file written) and cite "PDF sN" (image strip N).
  The March outcomes and the July outcomes have the same letters and wording in every sub-strand checked.
- **Our side.** `data/outputs/v2/<Subject>/<SS>/*_data.json` (= `generators/data/<key>_data.js`): lesson titles, `slo`, `overview`, and `framework`
  where needed. `UNIT.learningOutcomes` is copied from KICD and was not taken as evidence.
- **Status.** Covered = a lesson teaches it (lesson numbers given); Partly = part missing or only a mention/demo/homework; Not covered = no lesson.
  "Appreciate" outcomes count as covered when a lesson addresses real-life use explicitly. Judgements rest on keyword search of the lesson JSON
  plus reading the relevant lessons; they were not a full read of every phase of every lesson, so a "not taught" item mentioned only in passing
  could have been missed.
- Done by five read-only subagents (one per subject), spot-checked by P1 (e.g. Phys 1.5 regular-shape C.O.G.; Bio 1.4 packaging labels).

## Short-list conclusions

| Sub-strand (KICD) | Module | Minutes ours / KICD | Conclusion |
|---|---|---|---|
| Chem 2.2 Introduction to Salts | `chem_2_1` | 600 / 1200 | Same outcomes, fewer minutes. Thin: fertiliser environmental effects and mitigation (one poster prompt, L7); direct synthesis only a demo (L5). |
| Chem 2.1 Acids and Bases | `chem_3_1` | 720 / 1200 | Same outcomes, fewer minutes. Minor: acid + metal oxide is a demo only; L8 strength comparison omits sulphuric(VI) acid and sodium carbonate. |
| Chem 1.3 The Periodic Table | `chem_1_3` | 720 / 1200 | Same outcomes, fewer minutes. No content missing found. |
| Phys 1.2 Pressure | `phys_1_1` | 400 / 760 | Same outcomes, fewer minutes. Thin: atmospheric pressure is one 40-min lesson (L5); g not discussed as a factor (KIQ partly). |
| Phys 1.5 Moments and Equilibrium | `phys_1_5` | 440 / 720 | **Content missing:** centre of gravity of regular shapes and finding it by calculation (outcome a partly); vehicle load/stability walk; torque-and-couple media search. |
| Phys 2.2 Radioactivity | `phys_3_1` | 560 / 760 | Same outcomes, fewer minutes. Gap: tracer use in chemistry; half-life burette demo and U-238 series are homework. |
| Bio 1.4 Chemicals of Life | `bio_1_2` | 680 / 960 | **Content missing:** packaging-label activity (preservatives, colourings, expiry). Thin: properties of carbohydrates/lipids/proteins (outcome a partly), functions of water and mineral salts (one segment, L6). |
| Maths 1.3 Quadratics | `math_1_3` | 360 / 640 | Same outcomes, fewer minutes (KICD asks factorisation only). Forming an equation from given roots is an extension task (L7). |
| Maths 2.1 Similarity and Enlargement | `math_2_1` | 320 / 480 | Same outcomes, fewer minutes. |
| Maths 2.2 Reflection and Congruence | `math_2_2` | 320 / 480 | Same outcomes, fewer minutes. |
| Maths 2.4 Trigonometry 1 | `math_2_4` | 320 / 600 | **Content missing:** hands-on measuring of elevation/depression with a clinometer (made as homework, L5; L7 has no outdoor measurement). Outcomes otherwise covered. |
| Maths 2.5 Area of Polygons | `math_2_5` | 320 / 560 | Same outcomes, fewer minutes. Thin: regular heptagon (short task L5), Heron's formula (part of L6). Note: L5 text says KICD asks up to decagons; KICD says heptagon (p.43 L1032). |
| Maths 2.7 Surface Area and Volume | `math_2_7` | 320 / 600 | Same outcomes, fewer minutes. |
| Maths 2.8 Vectors | `math_2_8` | 320 / 600 | Same outcomes, fewer minutes; all 12 outcomes compressed into 8 lessons. |
| Maths 2.3 Rotation (80%) | `math_2_3` | 320 / 400 | Same outcomes, fewer minutes. |

Not built (all outcomes not covered): Bio 1.1 Introduction to Biology, Bio 1.2 Specimen Collection and Preservation, Phys 1.1 Introduction to Physics (outcomes listed below).

## Other gaps found (not short units)

- Bio: 1.3 no physical cell model; 2.1 outcome d (significance in nature) partly, no animations; 2.2 outcome b partly (no monocot/dicot root comparison); 2.3 outcome e partly (economic significance only); 3.1 wood-chipper and multipurpose beaks not taught; 3.2/3.3 no small-mammal dissection (butchery organ or video instead).
- Chem: 1.4 properties practical omits thermal conductivity and boiling point; 1.5 no lesson on chlorine with alkalis.
- Phys: 1.4 expansion of gases and of other liquids not investigated; 1.6 building simple machines from local materials not done; 3.2 resistivity and Wheatstone/metre bridge only a worked example and demo; 4.1 mitigation a short card sort.
- Maths (`math_*`): 2.6 dartboard/necklace project optional only; 2.9 all outcomes in 13 of 15 lessons; 1.1, 1.2, 3.1, 3.2 match KICD outcomes and minutes.
- Core Mathematics: all 98 outcomes and 21 KIQs covered. Learning-experience items not used: 1.3 digital research; 2.1 project solids (cuboids, cylinders, spheres); 2.2 planes of symmetry, driving mirrors (only in L13); 2.6 dartboard/necklace project; 2.8 road arrows/signs (only L13); 2.9 race activity does not compute acceleration (L3); 3.1/3.2 pedestrian-crossing examples.

## Per sub-strand tables

## Chemistry

### Chemistry 2.2 Introduction to Salts (KICD p.42–44; ours `generators/data/chem_2_1_data.js`, 8 lessons / 600 min vs 30 / 1200)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | classify different salts based on their properties | p.42 L905 | Covered | L1 (normal/acidic/basic/double salts, sorting samples), L2 (solubility experiment, soluble/insoluble rules for chlorides, carbonates, nitrates, sulphates) |
| b | prepare salts using appropriate methods in the laboratory | p.42 L909 | Covered | L3 (acid+metal Zn/H2SO4, acid+metal oxide CuO), L4 (acid+base NaOH/HCl, acid+carbonate CaCO3/HCl, CO2 test), L5 (precipitation, full + ionic equations). Direct synthesis only as a 2-min teacher demo/reading card (Fe+S) in L5 |
| c | describe the behaviour of salts when exposed to air | p.42 L912–915 | Covered | L6 (Experiment 3: CaCl2, Na2CO3·10H2O, NaCl, mass change; hygroscopic/deliquescent/efflorescent), L8 |
| d | outline applications of salts in day-to-day life | p.42 L915–916 | Covered | L7 (six expert groups: agriculture, food, medicine, paper/paint, glass, laundry) |
| e | appreciate the applications of salts in day-to-day life | p.42 L918 | Covered | L7 slo.attitudes explicit; also L3, L4, L6, L8 attitudes |
| KIQ1 | How do salts behave when exposed to air? | p.42 L901–905 | Covered | L1 (anchoring phenomenon: CAN clumps, washing soda crusts), L6, L8 |
| KIQ2 | How can salts be prepared in the laboratory? | p.42 L906–909 | Covered | L3, L4, L5, L8 |
| exp | search effects of inorganic fertilisers on environment (eutrophication, soil/air pollution) | p.43 L944–p.44 L956 | Partly | Only one poster prompt to Group 1 in L7 ("one effect on the environment and one way to reduce it"); no eutrophication/soil/air pollution content |
| exp | discuss mitigation of challenges of inorganic fertilisers | p.44 L961–966 | Partly | Same single L7 prompt |
| exp | brainstorm learner's rights and responsibilities to a safe learning environment when preparing salts | p.42 L920–p.43 L930 | Partly | Safety notes and waste disposal in L3–L5; no rights/responsibilities brainstorm |
| exp | write balanced equations (ionic limited to precipitation) | p.43 L931–937 | Covered | L3, L4, L5 |
Content not taught: environmental effects of fertilisers (eutrophication, soil and air pollution) and mitigation are reduced to one poster prompt in L7; direct synthesis is a teacher demo/reading card only (L5), not a learner preparation; no rights-and-responsibilities brainstorm.
**Conclusion:** same outcomes, fewer minutes (fertiliser environmental-sustainability experiences thin).

### Chemistry 2.1 Acids and Bases (KICD p.39–40; ours `generators/data/chem_3_1_data.js`, 10 lessons / 720 min vs 30 / 1200)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the characteristics of acids and bases in aqueous solutions | p.39 L845–849 | Covered | L2, L3 (indicators, sour/slippery), L4 (acids release H+(aq), Arrhenius), L5 (alkalis release OH-(aq), base vs alkali) |
| b | describe the chemical properties of acids and bases | p.39 L850–852 | Covered | L6 (acids + Mg, carbonates, hydrogencarbonates; H2 and CO2 tests), L7 (neutralisation, Mg(OH)2 antacid; CuO + H2SO4 teacher demo) |
| c | investigate the strength of acids and bases using the acid-base indicator | p.39 L853–856 | Covered | L8 (universal indicator on 0.1 M HCl, ethanoic acid, NaOH, ammonia; conductivity tester; strength vs concentration) |
| d | outline the uses of acids and bases in day to day life | p.39 L858–860 | Covered | L9 (pickling, cleaning, baking, liming soil, antacids), L10 |
| e | appreciate the uses of acids and bases in day to day activities | p.40 L867–869 | Covered | L9, L10 slo.attitudes explicit |
| KIQ | What common household substances are acidic and/or basic in nature? | p.39 L842–848 | Covered | L1–L3 (lemon, vinegar, baking soda, soap); cited as KIQ in every lesson |
| exp | experiments to demonstrate dissociation of acids and bases in water | p.39 L843–847 | Partly | L4, L5 use particle models/simulation, not an experiment; L8 conductivity gives experimental evidence |
| exp | reactions of acids with metal oxides and hydroxides | p.39 L851–856 | Covered | L7 (Mg(OH)2 learner investigation; metal oxide only as 5-min teacher demo) |
| exp | compare electrical conductivity of strong and weak acids and bases | p.40 L867–872 | Covered | L8 Part B (bulb/LED tester) |
| content | use H2SO4, HCl, ethanoic acid, NaOH, Na2CO3, ammonia of same concentration | p.39 L857–p.40 L875 | Partly | L8 uses HCl, ethanoic acid, NaOH, ammonia; sulphuric(VI) acid and sodium carbonate not in the strength set |
Content not taught: sulphuric(VI) acid and sodium carbonate missing from the strength/conductivity comparison (L8); dissociation shown by model/simulation, not by experiment; reaction of acids with metal oxides is a teacher demo only.
**Conclusion:** same outcomes, fewer minutes.

### Chemistry 1.3 The Periodic Table (KICD p.24–25; ours `generators/data/chem_1_3_data.js`, 16 lessons / 720 min vs 30 / 1200)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | relate the position of an element in the periodic table to its electron arrangement | p.24 L507–511 | Covered | L2 (Mendeleev/Moseley, first 20 into groups and periods), L3 (s and p notation, read group/period), L4 (families), L16 |
| b | illustrate ion formation of elements | p.24 L512–514 | Covered | L5 (stability, lose/gain electrons), L6 (cations/anions, dot-and-cross, ion s/p notation) |
| c | derive the formulae of compounds | p.24 L515–516 | Covered | L7 (valency, oxidation numbers), L8 (criss-cross), L9 (oxidation numbers, Roman numerals), L10 (variable Fe/Cu experiment), L11 (radicals), L12 (graded practice) |
| d | write balanced equations for chemical reactions | p.24 L517–519 | Covered | L13 (word to symbol equations, state symbols), L14 (balancing; group 1 + water), L15 (graded practice) |
| e | appreciate the role of electron arrangement in the development of the periodic table | p.24 L520–523 | Covered | L3, L16 slo.attitudes explicit; L2 (Mendeleev, Moseley) |
| KIQ | Why is the study of the periodic table important? | p.24 L504–508 | Covered | Asked and answered in L16 (predict strontium; chlorine, fertilisers); flagged in L1, L4 |
| exp | discuss relationship between valency and oxidation number; elements with variable oxidation numbers | p.24 L523–p.25 L540 | Covered | L7, L9, L10 |
| exp | write electron arrangement of ions using s and p notation | p.25 L533–534 | Covered | L6 |
Content not taught: none found (chemical families named in L4; radicals in L11).
**Conclusion:** same outcomes, fewer minutes.

### Chemistry 1.1 Introduction to Chemistry (KICD p.17–18; ours `generators/data/chem_1_1_data.js`, 8 lessons / 440 min vs 10 / 400)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the meaning of Chemistry as a field of science | p.17 L363–366 | Covered | L2 (definition from tray evidence), L3 (five branches) |
| b | explore the role of Chemistry in day-to-day life | p.17 L367–370 | Covered | L4 (agriculture, pharma, medicine, manufacturing, entertainment, nuclear, food, sports, energy), L5 (careers, gender stereotyping) |
| c | examine the effects of drug and substance use in day-to-day life | p.17 L371–373 | Covered | L7 (drug, prescription, dosage, substance abuse; alcohol, bhang, miraa), L6 (labels, dosage) |
| d | advocate for a safe and healthy learning environment | p.17 L374–376 | Covered | L8 (rights and responsibilities), L7 posters |
| KIQ | How is the study of Chemistry important in our society? | p.17 L360–364 | Covered | All lessons; final answer L8 |
| exp | careers and how gender stereotyping influences choices | p.17 L371–380 | Covered | L5 |
| exp | Project: posters on risks of drug and substance use | p.18 L397–402 | Covered | L7 |
| PCI | consumer protection: product labels | p.19 L427–429 | Covered | L6 |
Content not taught: none found.

### Chemistry 1.2 The Atom (KICD p.21–22; ours `generators/data/chem_1_2_data.js`, 9 lessons / 680 min vs 20 / 800)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | describe the structure of the atom | p.21 L440–442 | Covered | L2 (atomic/mass number, Dalton and Rutherford, gold foil simulation), L3 (Bohr), L6 (energy levels and orbitals) |
| b | determine the relative atomic mass of elements | p.21 L443–445 | Covered | L4 (isotopes, meaning), L5 (calculation from abundances) |
| c | write the electron arrangement of elements using s and p notation | p.21 L446–450 | Covered | L7 (Aufbau, Pauli, Hund; elements 1–10), L8 (elements 1–20) |
| d | develop interest in the study of structure of the atom | p.21 L451–454 | Covered | L3, L6, L7, L8, L9 slo.attitudes explicit |
| KIQ | How are electrons arranged in an atom? | p.21 L436–439 | Covered | All lessons; answered L9 |
| exp | activities to illustrate order of filling orbitals | p.22 L462–464 | Covered | L7 |
| exp | watch simulation on Rutherford Gold Foil experiment | p.22 L469–472 | Covered | L2 |
Content not taught: none found (modelling with local materials: bottle tops/maize seeds in L2).

### Chemistry 1.4 Chemical Bonding (KICD p.27–29; ours `generators/data/chem_1_4_data.js`, 13 lessons / 960 min vs 26 / 1040)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | illustrate bond types in elements, molecules and compounds | p.27 L580–581 | Covered | L2 (valence electrons, octet/duplet, Lewis), L3 (ionic), L4 (covalent, dative), L5 (hydrogen bond, Van der Waals), L6 (metallic) |
| b | investigate the relationship between bond types and physical properties | p.27 L582–589 | Covered | L7–L9 (solubility, electrical conductivity, melting point of four structure types) |
| c | relate bond types and resultant structures to uses | p.27 L590–595 | Covered | L10 |
| d | appreciate the uses of different substances based on bond types and structures | p.27 L596–p.28 L603 | Covered | L10 slo.attitudes explicit; L13 |
| KIQ | How do chemical bonds influence the properties of substances? | p.27 L577–580 | Covered | All lessons (Carbon Paradox: diamond vs graphite), answered L13 |
| exp | investigate solubility, thermal and electrical conductivity, melting and boiling point | p.28 L605–613 | Partly | L7–L9 cover solubility, electrical conductivity, melting point; thermal conductivity only for metals (L6), boiling point only in L5 |
| exp | watch animations/simulations on bonding | p.29 L629–637 | Covered | L11 |
| exp | Project: model NaCl, SiO2, graphite, diamond with local materials | p.29 L638–643 | Covered | L12, presentations L13 |
Content not taught: thermal conductivity and boiling point not part of the structure-comparison investigation (minor).

### Chemistry 1.5 Periodicity (KICD p.31–35; ours `generators/data/chem_1_5_data.js`, 34 lessons / 2360 min vs 34 / 1360)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | describe the trends in physical properties of elements | p.31 L678–680 | Covered | L2, L8 (Group I), L9 (Group II), L16 (halogens), L22–L23 (noble gases, Period 3 metals), L33 |
| b | investigate the chemical properties of elements in groups | p.31 L683–687 | Covered | L3–L6 (Group I: oxygen, water, chlorine demo/video, acids video), L10–L13 (Group II), L17–L20 (chlorine, displacement, hydrogen) |
| c | describe the trends in properties across a period | p.31 L688–689 | Covered | L25–L33 (Period 3 elements, oxides, chlorides, radius, IE, EA, electronegativity) |
| d | outline applications of elements of the periodic table | p.31 L691–p.32 L696 | Covered | L8, L15, L21, L24, L28, L34 |
| e | appreciate applications of various elements | p.32 L697, p.33 L707–708 | Covered | L15, L34 slo.attitudes explicit |
| KIQ1 | Why is the study of chemical families important? | p.31 L675–680 | Covered | Cited in most lessons; answered L24, L34 |
| KIQ2 | How does the position of an element in the periodic table influence its properties? | p.31 L680–689 | Covered | All lessons; L24, L34 |
| exp | prepare chlorine; physical properties of Cl2, Br2, I2 | p.32 L698–p.33 L711 | Covered | L16, L17 (teacher small-scale preparation) |
| exp | chemical properties of chlorine incl. reaction with alkalis, bleaching | p.33 L714–726 | Partly | L18 (metals, water, bleaching), L19 (displacement), L20 (hydrogen); reaction of chlorine with alkalis not found |
| PCI | elements in street lights for road safety | p.36 L780–781 | Covered | L7, L8 (sodium lamps), L34 |
Content not taught: reaction of chlorine with alkalis (KICD learning experience) not found; Group I + chlorine and + acids by demo/video only.

## Physics

### Physics 1.2 Pressure (KICD p.21–24; ours `generators/data/phys_1_1_data.js`, 7 lessons / 400 min vs 19 / 760)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | describe atmospheric pressure as used in Physics | p.21 L423 | Covered | L5 (air has weight, 101 kPa, falls with altitude) |
| b | demonstrate the existence of atmospheric pressure in nature | p.21 L427 | Covered | L5 (card-and-glass, collapsing can, straw, ears popping). Only one 40-min lesson on atmospheric pressure |
| c | investigate factors affecting pressure in fluids | p.21 L431 | Covered | L2 (depth, can with holes), L3 (density, shape, direction, U-tube) |
| d | apply P = ρgh to determine pressure in fluids | p.21 L434 | Covered | L4 (derivation + Lake Victoria/dam calcs), L7 |
| e | demonstrate transmission of pressure in fluids | p.21 L437 | Covered | L6 (syringe system, Pascal, F1/A1 = F2/A2) |
| f | appreciate applications of atmospheric pressure and transmission in day-to-day life | p.21 L440, p.23 L448 | Covered | L6 (jack, brakes, tyres), L7 (siphon, dam, bicycle pump, lift/force pump) |
| KIQ | How do density, g and depth below the free surface affect pressure in fluid? | p.21 L420–427 | Partly | L2 (depth), L3 (density), L4 (ρgh). g only used as a constant (10 N/kg), never discussed as a factor |
Content / experiences: atmospheric pressure p.21 L424 (L5); factors p.21 L427 (L2, L3); ρgh p.21 L430 (L4); transmission p.21 L436 (L6); applications straw/syringe/syphon/hydraulics/bicycle pump p.21 L439–p.23 L452 (L5, L6, L7); water pumping p.23 L453 (L7 lift + force pump); garage visit, braking p.23 L450 (L6, follow-up visit or mechanic talk outside lesson time); tyre pressure and vehicle load p.23 L457 (L6); print/non-print search p.23 L469 (L7, brief).
Content not taught: none found. Thin: g as a factor; the garage visit happens outside lesson time; the media search is brief.
**Conclusion:** same outcomes, fewer minutes (400 vs 760; atmospheric pressure has one 40-min lesson). We add pressure in solids (L1, P = F/A), which the KICD rubric expects (p.44 L932).

### Physics 1.5 Moments and Equilibrium (KICD p.35–37; ours `generators/data/phys_1_5_data.js`, 6 lessons / 440 min vs 18 / 720)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | determine the centre of gravity of regularly and irregularly shaped objects | p.35 L722 | Partly | L3 (plumb line, irregular cardboard only). Regular shapes (geometric centre/symmetry) appear only as a misconception note; no use of moments to find the C.O.G. |
| b | identify the states of equilibrium in bodies | p.35 L728 | Covered | L3 (stable, unstable, neutral), L5, L6 |
| c | determine moment of force about a point | p.35 L731 | Covered | L1, L2 (M = F × d, metre rule) |
| d | verify the principle of moments in turning of objects | p.35 L733 | Covered | L4 (metre-rule balance, bao see-saw; two supports with spring balances) |
| e | describe torque and couple in turning objects | p.35 L737 | Covered | L2 Step 6 (door, tap, spanner, steering wheel), L6 Q6. One step in L2, so thin |
| f | appreciate applications of moments and stability in day-to-day life | p.35 L740 | Covered | L5 (crane case study, double-decker bus, silos), L6 |
| KIQ | How does the stability of bodies affect the designs of their structures? | p.35 L720–725 | Covered | L1–L6 (Jiko stool phenomenon), L5 engineering designs |
Content / experiences: C.O.G and stability p.35 L726 (L3, L5); moment of a force / principle p.35 L728–733 (L1, L2, L4); one point of support p.35 L734 (L4); torque and couple p.35 L736 (L2); two points of support p.35 L738 (L4); resolution of forces p.35 L740 (L5, spring balances, inclined plane); applications p.36 L747 (L5); factors affecting stability p.36 L759 (L5 tipping-angle investigation).
Content not taught: C.O.G of regularly shaped objects and "use mathematical relationships to determine centre of gravity" (p.36 L754–757); walk to a shopping centre to relate vehicle stability to load-carrying capacity (p.36 L769–p.37 L776; only a double-decker bus poster in L5/L6 Q4, and no road-safety PCI, p.37 L795); print/non-print search on the applications of torque and couples (p.36 L763–768).
**Conclusion:** content missing: centre of gravity of regular shapes, and finding it by calculation; the vehicle load and stability activity. Otherwise same outcomes, fewer minutes (440 vs 720).

### Physics 2.2 Radioactivity and Stability of Isotopes (KICD p.51–54; ours `generators/data/phys_3_1_data.js`, 7 lessons / 560 min vs 19 / 760)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the terminologies used in radioactivity | p.51 L1113 | Covered | L1 (nuclide, radionuclide, isotope, belt of stability), L3 (background radiation), L4 (half-life) |
| b | identify the types and properties of radioactive emissions | p.51 L1116 | Covered | L2 (α, β, γ: charge, mass, ionising, penetration, deflection in E and B fields) |
| c | illustrate how radionuclides attain stability using nuclear equations | p.51 L1120 | Covered | L5 (balancing α/β/γ equations, moving toward the belt of stability) |
| d | demonstrate the detection of radioactive emissions in nature | p.51 L1124 | Covered | L3 (GM tube, cloud chamber, leaf electroscope demo/video, background). Photographic plate only as the L1 phenomenon (pitchblende on film) |
| e | determine the half-life of common radioactive elements | p.51 L1128 | Covered | L4 (dice simulation, decay curve, N = N0(½)^n) |
| f | appreciate the applications and safety precautions of radioactivity | p.51 L1131, p.52 L1137 | Covered | L7 (KNH Co-60, KALRO, thickness gauging, C-14 dating, ALARA, I-131 waste disposal) |
| KIQ1 | How is radioactivity important in day-to-day life? | p.51 L1110–1114 | Covered | L7, L4 (C-14) |
| KIQ2 | What are the risks of exposure to radiation? | p.51 L1115–1118 | Covered | L3, L6 (Chernobyl), L7 (safety) |
Content / experiences: stability of isotopes p.51 L1116 (L1); decay p.51 L1118 (L4, L5); types and properties p.51 L1120 (L2); charts of properties p.51 L1127 (L2); safety and disposal p.51 L1123, p.52 L1144 (L7); detection by photographic plate, cloud chamber, leaf electroscope, GM p.52 L1149–1155 (L3); half-life with a burette p.52 L1156 (L4, homework or the next lesson's opening only); half-life by formula and decay curve p.53 L1163–1176 (L4); fission/fusion, and nuclear vs chemical reactions p.53 L1177–1183 (L6); chain reaction p.51 L1132 (L6); U-238 decay-series chart p.52 L1138–1143 (L5, homework or the L6 opening); applications in chemistry, medicine, industry, carbon dating and agriculture p.53 L1184–1189 (L7, L4); dangers and Chernobyl p.54 L1191–1193 (L6, L7).
Content not taught: the chemistry application (e.g. tracers) from p.53 L1187 (no hits). Thin: the burette half-life and the U-238 series are set outside lesson time; the photographic plate is not used as a detection method.
**Conclusion:** same outcomes, fewer minutes (560 vs 760). The only content gap is the chemistry/tracer application.

### Physics 1.1 Introduction to Physics (KICD p.18–19; NOT BUILT, 0 lessons vs 7 / 280)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain Physics as a body of knowledge in science | p.18 L367 | Not built | — |
| b | describe the branches of Physics as a field of study | p.18 L370 | Not built | — |
| c | outline the importance of physics in day-to-day life | p.18 L374 | Not built | — |
| d | relate Physics to other fields of study | p.18 L378 | Not built | — |
| e | identify possible career opportunities in the field of Physics | p.18 L380 | Not built | — |
| f | appreciate the importance of Physics in day-to-day life | p.18 L384 | Not built | — |
| KIQ | How is Physics relevant in day-to-day life? | p.18 L364–367 | Not built | — |
Content not taught: all of it (meaning, branches p.18 L369–381, importance p.18 L382, relationship to other fields p.18 L384 to p.19 L392, careers p.19 L393, career charts p.19 L391).

### Physics 1.3 Mechanical Properties of Materials (KICD p.25–27; ours `generators/data/phys_1_2_data.js`, 6 lessons / 400 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the mechanical properties of materials | p.25 L508 | Covered | L1, L2 (elastic/plastic), L5 (ductile, malleable, brittle, hard, stiffness, strength) |
| b | demonstrate the mechanical properties of materials | p.25 L513 | Covered | L2 (stretching rubber, sisal, copper), L5 (bend/hammer/scratch/snap stations) |
| c | determine tensile stress and strain using formulae | p.25 L520 | Covered | L5 (σ = F/A, ε = ΔL/L₀, E = σ/ε) |
| d | describe applications of mechanical properties | p.25 L526 | Covered | L4 (shock absorbers), L5, L6 (safe working load, bridges) |
| e | appreciate the importance of knowledge on mechanical properties in day-to-day life | p.25 L531 | Covered | L5, L6 (material choice for safe structures) |
| KIQ1 | Why does a string snap easily as compared to a spring? | p.25 L505–509 | Covered | L1–L4 |
| KIQ2 | Why is it important to study mechanical properties? | p.25 L511–518 | Covered | L5, L6 |
Content / experiences: properties p.25 L511–525 (L5); Hooke's law p.25 L527 (L4); stress, strain, modulus p.25 L529 (L5); industrial applications p.25 L532–p.26 L537 (L5, L6); shock absorbers p.26 L545 (L4); print/non-print search p.26 L547 (not explicit).
Content not taught: none found (we add elastic PE as enrichment in L3, L6).

### Physics 1.4 Temperature and Thermal Expansion (KICD p.28–33; ours `generators/data/phys_1_3_data.js`, 6 lessons / 440 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the meaning of temperature as used in thermal physics | p.28 L594 | Covered | L1, L2 (particle KE, Celsius/Kelvin) |
| b | measure temperature using different technologies | p.28 L600 | Covered | L2 (liquid-in-glass, clinical, bimetallic stations; thermocouple, thermistor, IR, silicon diode, change-of-state) |
| c | investigate thermal expansion and contraction in solids and fluids | p.28 L605 | Partly | L3 (linear expansivity of iron, steel, copper, aluminium), L4 (unusual expansion of water). Expansion of gases/air and of other liquids not investigated |
| d | describe applications of thermal expansion in solids and fluids | p.28 L610 | Covered | L3 (bridge gap, power-line sag), L5 (expansion joints, bimetallic thermostat, cart tyres, rivets) |
| e | appreciate the applications of thermal expansion in day-to-day life | p.29 L617 | Covered | L5, L6 |
| KIQ1 | Why is the lid of a sufuria made wider? | p.28 L591–594 | Covered | L3, L5 |
| KIQ2 | Why does a glass bottle break when the water in it freezes? | p.28 L594–600 | Covered | L1, L4, L6 |
Content / experiences: temperature and units p.28 L597 (L2); linear expansivity and unusual expansion of water p.28 L601–605 (L3, L4); measurement technologies p.28 L609–p.30 L643 (L2); expansivity of metals p.31 L650–p.32 L658 (L3); fluids including water p.32 L659–664 (L4, water only); applications: thermostat, flasher, construction, power lines, bridges, metalwork p.32 L665–675 (L3, L5; flasher only in the L5 search task).
Content not taught: thermal expansion of gases/air and of liquids generally (p.32 L659–662); "motion sensors" (p.29 L618, no hits). We add superficial/volumetric expansivity as enrichment (L4).

### Physics 1.6 Energy, Work, Power and Machines (KICD p.38–42; ours `generators/data/phys_1_4_data.js`, 10 lessons / 760 min vs 20 / 800)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain energy, work and power in relation to machines | p.38 L806 | Covered | L1–L2 (KE/PE), L5–L6 (work), L7 (power) |
| b | demonstrate transformation of mechanical energy using simple apparatus | p.38 L810 | Covered | L2, L3 (pendulum, PhET, falling bucket), L4 |
| c | describe applications of simple machines in making work easier | p.38 L814 | Covered | L8, L9, L10 (MA, VR, efficiency) |
| d | appreciate the applications of machines in day-to-day life | p.38 L817 | Covered | L9 (treadmill, elevator, escalator, excavator), L10 |
| KIQ | How do machines make work easier? | p.38 L803–806 | Covered | L6, L8–L10 |
Content / experiences: KE, PE (elastic and gravitational), conservation p.38 L810–818 (L1–L4; elastic PE only a 3-min aside in L3); work and power p.38 L819 (L5–L7); machines: levers, inclined plane, pulleys, wheel and axle, gears, hydraulic lift, pulley belt, screw p.38 L820–p.40 L832 (L8, L9); applications treadmill, elevators, escalators, excavator p.40 L833–839 (L9); garage visit and vehicle energy transformations p.40 L836–854 (L9 option, engine/brakes/alternator); numericals on KE, PE, W, P, MA, VR, efficiency p.40 L855–p.41 L864 (L2–L10); conservation demos p.41 L864–p.42 L875 (pendulum only; no ball thrown upwards or catapult; bow only as a picture in L3); media search p.42 L876–891 (L9).
Content not taught: "use locally available materials to construct various simple machines" (p.42 L892–894); vehicle safety (loud sound, bright light, safety belts) (p.40 L841–844); ball-thrown-up and catapult demonstrations of conservation (p.42 L872–875).

### Physics 2.1 Properties of Waves (KICD p.48–49; ours `generators/data/phys_2_1_data.js`, 12 lessons / 760 min vs 19 / 760)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain wave properties in real-life situations | p.48 L1035 | Covered | L1–L8 (echo anchor) |
| b | demonstrate the properties of waves in nature | p.48 L1038 | Covered | L2 (rectilinear), L3–L4 (reflection), L5–L6 (refraction), L7 (diffraction), L8 (interference), ripple tank |
| c | demonstrate formation and properties of stationary waves | p.48 L1041 | Covered | L9 (strings: nyatiti; air columns: flute; nodes, antinodes, f = v/2L) |
| d | describe applications of stationary waves in day-to-day life | p.48 L1046 | Covered | L9 (instruments, resonance), L12 |
| e | describe the Doppler effect and its applications | p.48 L1049 | Covered | L10 (ambulance, radar/speed gun, medical) |
| f | appreciate formation and application of waves in real-life situations | p.48 L1052 | Covered | L11, L12 |
| KIQ1 | How do you relate waves to the basic properties of light? | p.48 L1032–1036 | Covered | L2, L5, L6, L7 |
| KIQ2 | Where is the Doppler effect applied in real life? | p.48 L1037–1040 | Covered | L10 |
Content / experiences: rectilinear propagation, reflection, refraction, diffraction, interference (qualitative) p.48 L1036–1043 (L2–L8); need for modulation and production/detection of FM p.48 L1046–1051, p.49 L1063 (L11, carrier and demodulation given only as a short teacher explanation); stationary waves and resonance p.49 L1060–1062 (L9); Doppler from an ambulance or moving vehicles p.49 L1065–1077 (L10).
Content not taught: production of an FM wave is not demonstrated, and the need for modulation is thin (p.48 L1046–1051). We add refraction through lenses (L6), ultrasound (L11) and noise (L12).

### Physics 3.1 Electrostatics (KICD p.57–60; ours `generators/data/phys_3_4_data.js`, 9 lessons / 680 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the origin of charges in a material | p.57 L1253 | Covered | L2 (atom, coulomb, like/unlike), L3 (friction) |
| b | describe methods of charging a conductor | p.57 L1256 | Covered | L3 (rubbing), L5 (contact), L6 (induction and earthing, separation) |
| c | illustrate charge distribution on conductors of various shapes | p.57 L1259 | Covered | L7 (outer surface, points, spherical/pear shapes, point discharge) |
| d | explain the functions of the parts of an electroscope | p.57 L1263 | Covered | L8 (cap, stem, leaf, case) |
| e | illustrate charging of an electroscope | p.57 L1266 | Covered | L5 (contact), L6 (induction), L8 |
| f | appreciate uses of an electroscope and applications of static charges | p.57 L1268 | Covered | L8 (presence, sign, quantity, conductors/insulators), L9 (lightning conductor, tanker, photocopier, precipitator, spray gun, fingerprinting) |
| KIQ1 | How do lightning arrestors work? | p.57 L1250–1253 | Covered | L7, L9 |
| KIQ2 | How do materials get charged? | p.57 L1254–1257 | Covered | L3, L5, L6 |
Content / experiences: field patterns, force between charges p.57 L1253–1257 (L2); generation by rubbing p.57 L1258 (L3); charging methods p.57 L1262–1267 (L3–L6); leaf electroscope p.57 L1269–1275 (L5, L6, L8); build an electroscope from local materials p.57 L1275–p.59 L1280 (L8, built before the lesson); uses of an electroscope p.59 L1281–1287 (L8, L4); distribution on shapes p.59 L1288–1295 (L7); applications p.59 L1296–p.60 L1308 (L9).
Content not taught: none found (field patterns: L7 draws field lines; force between charges: L2).

### Physics 3.2 Current Electricity (KICD p.61–64; ours `generators/data/phys_3_2_data.js`, 12 lessons / 880 min vs 22 / 880)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the terminologies used in current electricity | p.61 L1338 | Covered | L3 (current), L4 (p.d., e.m.f.), L9 (internal resistance) |
| b | verify V = IR and E = I(R + r); determine resistance and resistivity by different methods | p.61 L1341 | Partly | L5 (Ohm's law, colour code), L9 (E, r from a V–I graph). Resistivity is an 8-min worked example in L6; the Wheatstone/metre bridge is a 2-min demo plus homework in L8 |
| c | determine effective resistance of resistor networks | p.61 L1350 | Covered | L7 (series), L8 (parallel), L9 (mixed) |
| d | relate p.d. and current to power, as used in the heating effect of a current | p.61 L1354, p.63 L1365 | Covered | L10 (P = IV, kWh cost), L11 (heating, fuses), L6 |
| e | appreciate the applications of current electricity in day-to-day life | p.63 L1367 | Covered | L10, L11 (domestic wiring), L12 |
| KIQ1 | How is current electricity applicable in day-to-day life? | p.61 L1335–1340 | Covered | L10–L12 |
| KIQ2 | Why are resistors used in electrical circuits? | p.61 L1341–1344 | Covered | L7 (current limiting), L6 |
Content / experiences: measuring I, V, R p.61 L1340 (L3–L5); I–V–R for materials p.61 L1345 (L5); colour codes p.61 L1352 (L5, L8); laws of current and voltage p.61 L1355 (L7, L8); networks p.63 L1365 (L7–L9); ohmic vs non-ohmic p.63 L1371–1374 (L5); factors affecting resistance p.63 L1375–1382 (L6); methods incl. Wheatstone and metre bridge p.63 L1383–p.64 L1392 (L8, demo only); P = VI p.64 L1393–1400 (L10); heating-effect applications p.64 L1401–1408 (L11); importance of resistors p.64 L1409–1414 (L7).
Content not taught: none missing outright. Thin: the bridge methods have no practical, and resistivity has no measurement.

### Physics 3.3 Introduction to Electronics (KICD p.66–68; ours `generators/data/phys_3_3_data.js`, 7 lessons / 520 min vs 7 / 280)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain insulator, conductor, semiconductor, superconductor | p.66 L1443 | Covered | L2, L6 |
| b | distinguish between insulators, conductors, semiconductors and superconductors | p.66 L1447 | Covered | L2 (resistivity), L5 (band gaps), L6 |
| c | investigate electrical behaviour with varying temperature | p.66 L1451 | Covered | L3 (thermistor, heating), L5 (PhET) |
| d | explain intrinsic and extrinsic semiconductors | p.66 L1458 | Covered | L3 (intrinsic), L4 (doping) |
| e | explain the formation of n-type and p-type from intrinsic semiconductors | p.66 L1462 | Covered | L4, L5 |
| f | describe applications of conductors, semiconductors, insulators, superconductors | p.67 L1471 | Covered | L6 (MRI, Meissner), L7 (car wiring, case studies) |
| g | appreciate those applications | p.67 L1478 | Covered | L6, L7 |
| KIQ1 | How does temperature affect the resistance of conductors and semiconductors? | p.66 L1440–1444 | Covered | L3, L5 |
| KIQ2 | What is the significance of semiconductors in day-to-day life? | p.66 L1446–1450 | Covered | L1 (diode), L7 |
Content / experiences: energy band theory p.66 L1444 (L3, L5); classes of material p.66 L1446–1452 (L1, L2, L6); temperature experiment p.66 L1447–1452 (L3); p-/n-type research p.66 L1463–p.67 L1471 (L4); car wiring system p.67 L1479–1483 (L7).
Content not taught: none found.

### Physics 4.1 Greenhouse Effect and Climate Change (KICD p.71–72; ours `generators/data/phys_4_1_data.js`, 6 lessons / 400 min vs 6 / 240)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain the greenhouse effect and climate change in the environment | p.71 L1560 | Covered | L1, L3 |
| b | outline factors leading to the greenhouse effect | p.71 L1565 | Covered | L2, L4 (charcoal, livestock, deforestation, fossil fuels) |
| c | explain the effect of the ozone layer on climate change | p.71 L1569 | Covered | L5 |
| d | describe mitigating factors against climate change | p.71 L1572 | Partly | L6 only (a 3-min mitigation/adaptation card sort, and it is in the final model) |
| e | appreciate the impact of climate change on the environment | p.71 L1577 | Covered | L4 (Mount Kenya glacier, Embu farmers), L6 |
| KIQ1 | How do human actions impact climate change? | p.71 L1557–1560 | Covered | L2, L4 |
| KIQ2 | How does ozone layer depletion threaten our environment? | p.71 L1561–1564 | Covered | L5 |
Content / experiences: terms (GHGs, global warming, ozone) p.71 L1558–1564 (L1, L3, L5); examples: vehicle emissions, greenhouse, car with closed windows p.71 L1565–1573 (L1 car analogy; vehicles L4); effects in the immediate environment (lakes, rivers, vegetation, weather, land use) p.71 L1574–1581 (L4, L6, data and cases, not a local demonstration); human activities p.72 L1584–1586 (L2, L4); mitigating factors via resources/resource persons p.72 L1587–1592 (L6, thin).
Content not taught: no hands-on greenhouse model (the warming is shown with the PhET simulation in L1, L3, L4, and the car only as an analogy in L1); no observation of the local environment (p.71 L1574). Mitigation is thin.

### Physics 4.2 Introduction to Space Physics (KICD p.74; ours `generators/data/phys_4_2_data.js`, 8 lessons / 600 min vs 7 / 280)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | describe the Big Bang theory of the origin of the universe | p.74 L1633 | Covered | L1, L2 |
| b | classify celestial bodies in the universe | p.74 L1636 | Covered | L3 |
| c | outline the evolution of astrophysics and space exploration | p.74 L1637 | Covered | L5 (telescopes), L6 (Sputnik to JWST, KSA, SKA) |
| d | explain the motion of planets around the sun | p.74 L1642 | Covered | L4 (elliptical orbits, gravitation, torch-and-ball model) |
| e | appreciate the careers in space exploration | p.74 L1644 | Covered | L7 |
| KIQ1 | How was the universe/earth formed? | p.74 L1630–1632 | Covered | L1, L2, L8 |
| KIQ2 | How do we benefit from astrophysics? | p.74 L1633–1635 | Covered | L6, L7 |
Content / experiences: Big Bang p.74 L1631 (L1); digital observation of bodies p.74 L1634–1638 (L3); model planetary motion p.74 L1639 (L4); telescopes p.74 L1643 (L5); history of space exploration p.74 L1645 (L6); careers p.74 L1644–1649 (L7).
Content not taught: none found.

## Biology

Page = the most recent `=== PDF PAGE N ===` marker above the line in `data/raw/curriculum_text/g10_biology_kicd_layout.txt` (L = line in that file). Lesson evidence was checked in each module's `_data.json` (slo + framework, resourceLinks excluded).

### Biology 1.4 Chemicals of Life (KICD p.30–31; ours `generators/data/bio_1_2_data.js`, 9 lessons / 680 min vs 24 / 960)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "describe the composition, properties and functions of the chemicals of life in organisms" | p.30 L644 | Partly | Composition: L2 (elements; organic vs inorganic), L3 (starch = glucose units), L4 (amino acids; fatty acids + glycerol). Functions: L4 (carbohydrates for energy, proteins for growth and repair, lipids for storage and insulation), L5 (vitamins A/C/D/B, deficiency diseases), L9. **Properties are thin**: only reducing sugar and enzyme denaturation. Nothing on carbohydrate classes (mono/di/polysaccharides) or on the properties of lipids and proteins. Water and mineral salts get one discussion segment in L6 (solvent, temperature control, Ca, Fe). |
| b | "investigate the presence of carbohydrates, lipids, proteins and vitamin C in food substances" | p.30 L651 | Covered | L3 (iodine, Benedict's on Kenyan foods), L4 (biuret, grease-spot, emulsion), L5 (DCPIP vitamin C test, fresh vs cooked). There is no non-reducing sugar test, but KICD does not name one. |
| c | "investigate the presence of enzymes in living tissues" | p.30 L658 | Covered | L7 (catalase in potato and liver with H2O2, boiled-tissue control) |
| d | "determine factors affecting enzymatic reactions in cells" | p.30 L661 | Covered | L8 (temperature, pH, substrate concentration, amount of enzyme; class investigation), L6 (amylase at 37 °C / boiled / 0 °C) |
| e | "appreciate the importance of chemical components in cells" | p.30 L665–p.31 L673 | Covered | Attitudes are explicit in L2 (Kenyan foods as sources), L4 (roles of proteins and lipids), L9 (how the body uses food chemicals) |
| KIQ1 | "How are chemicals important in cells?" | p.30 L641–644 | Covered | L1, L2, L6, L9 |
| KIQ2 | "How is the presence of chemicals of life determined?" | p.30 L645–649 | Covered | L3–L8 |
| Content | Composition, properties, functions (carbohydrates, lipids, proteins, vitamins); enzymes (meaning, factors); functions of water and mineral salts | p.30 L644–665 | Partly | Enzymes: fully covered (L6–L8). Water and mineral salts: only a brief segment in L6. Properties: thin (see a). |
| Exp. | Search for information on composition, properties and functions (exclude chemical structure; no composition for enzymes, vitamins, minerals) | p.30 L641–656 | Covered | L2–L6 (structure excluded, as KICD says) |
| Exp. | Experiments testing food substances incl. locally available foods | p.30 L657–661 | Covered | L3–L5 (ugali, beans, sukuma wiki, nyama choma, mandazi, guava) |
| Exp. | Catalase experiments in living tissues | p.30 L663–666 | Covered | L7 |
| Exp. | Experiments on factors (pH, temperature, substrate and enzyme concentration) | p.30 L666–p.31 L673 | Covered | L8 |
| Exp. | Examine packaging labels of common food products (quality, quantity, safety; preservatives, colourings, expiry) | p.31 L674–681 | Not covered | L2 only has learners read one packet label for the nutrients listed. Nothing on preservatives, colourings or expiry. The KICD Life Skills PCI (p.31 L690–692) depends on this activity. |

Content not taught: the packaging-label activity (preservatives, colourings, expiry dates). Taught only thinly: the properties of carbohydrates, lipids and proteins (and their classes), and the functions of water and mineral salts (one segment in L6).
**Conclusion:** Same outcomes, fewer minutes (680 vs 960, 71%). Content missing: the packaging-label activity (preservatives, colourings, expiry). Content thin: properties of the chemicals of life, and functions of water and mineral salts.

### Biology 1.1 Introduction to Biology (KICD p.18–20; NOT BUILT, no module; KICD 6 lessons / 240 min)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "explain the application of Biology in everyday life" | p.18 L380 | Not built | none |
| b | "relate fields of study in Biology to career opportunities" | p.18 L384 | Not built | none |
| c | "illustrate the careers related to fields of study in Biology" | p.18 L387 | Not built | none |
| d | "appreciate the importance of Biology in everyday life" | p.18 L390 | Not built | none |
| KIQ | "Why is it important to study Biology?" | p.18 L377–379 | Not built | none |

Content not taught: all of it. That includes the applications of Biology, the fields of study (Botany, Zoology, Taxonomy, Anatomy, Physiology, Ecology, Biochemistry, Biotechnology, Genetics, Parasitology, Microbiology, Entomology; p.18 L382–392), the career wheel (L393–396), factors in career choice (L397–p.19 L407), the fishing game (p.19 L408) and resource persons (p.19 L413–420).

### Biology 1.2 Specimen Collection and Preservation (KICD p.21–23; NOT BUILT, no module; KICD 14 lessons / 560 min)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "identify apparatus and materials used for collecting, processing and preserving specimens" | p.21 L449 | Not built | none |
| b | "collect, process and preserve specimens for biological studies using improvised and conventional apparatus" | p.21 L457 | Not built | none |
| c | "appreciate the importance of collecting, processing and preserving specimens in Biology" | p.21 L464 | Not built | none |
| KIQ | "How are specimens collected and preserved?" | p.21 L447–451 | Not built | none |

Content not taught: all of it. That includes the apparatus (pooter, pitfall trap, sweep net, light trap, Tullgren funnel; p.21 L448–464), improvised apparatus (L465–469), road-crossing safety (L470–472), the herbarium (p.22 L478–484), collecting small animals (L485–490), preservatives (L490–494), animal specimen processing (L495–498), and the project with financial literacy and a portfolio (p.22 L499–p.23 L513).

### Biology 1.3 Cell Structure and Specialisation (KICD p.25–28; ours `generators/data/bio_1_3_data.js`, 12 lessons / 840 min vs 20 / 800)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "differentiate between light and electron microscope" | p.25 L542 | Covered | L3 (radiation, magnification vs resolving power, ultrastructure) |
| b | "prepare temporary slides for observation and estimation of cell size using a light microscope" | p.25 L548 | Covered | L6 (sectioning, fixation, staining, mounting; onion epidermis), L7 (leaf epidermis; field-of-view cell size; mm to µm) |
| c | "describe the structure and functions of plant and animal cells as observed in an electron microscope" | p.25 L554 | Covered | L4 (plant ultrastructure), L5 (animal ultrastructure, comparison) |
| d | "relate the structures of specialised cells in plants and animals to their functions" | p.25 L561 | Covered | L8 (RBC, nerve, muscle, sperm/egg), L9 (root hair, palisade, guard cells, pollen) |
| e | "appreciate the cell as the basic unit of life" | p.27 L570 | Covered | L2 (cell as basic unit of structure and function; cell theory) |
| KIQ1 | "Why do plant and animal cells differ?" | p.25 L539–542 | Covered | L2–L7 |
| KIQ2 | "How are cells specialised?" | p.25 L543–545 | Covered | L8–L10 |
| Exp. | Light vs EM search; slide procedures; temporary slides and cell size (no human specimens) | p.25 L540–564 | Covered | L3, L6, L7 |
| Exp. | Photomicrographs/charts compare and draw EM cells | p.27 L570–584 | Covered | L4, L5, L7 |
| Exp. | "model the structure of plant and animal cells as seen under electron microscope" | p.27 L585–588 | Not covered | The only "model" is a cumulative labelled diagram (L2, L5, L11). No physical model is made, although the KICD Safety and Waste Management PCIs assume one (p.29 L623–626). |
| Exp. | Photomicrographs/permanent slides of specialised cells; the listed cells | p.27 L589–p.28 L609 | Covered | L8, L9 (micrograph cards and diagrams, not permanent slides) |
| Exp. | Levels of organisation | p.28 L610–614 | Covered | L10 |

Content not taught: physical modelling of plant and animal cell ultrastructure.

### Biology 2.1 Nutrition in plants (KICD p.34; ours `generators/data/bio_2_1_data.js`, 10 lessons / 560 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "describe types of nutrition in plants" | p.34 L755 | Covered | L1, L2 (autotrophic; parasitic Striga/dodder, saprophytic, symbiotic, insectivorous) |
| b | "relate the structure of the chloroplast to its function" | p.34 L757 | Covered | L6 (labelled chloroplast: double membrane, grana/thylakoids = light stage), L7 (stroma = dark stage). There is no dedicated segment; it is embedded in these two lessons. |
| c | "illustrate the light and dark stages of photosynthesis" | p.34 L761 | Covered | L6 (light stage, photolysis, ATP/NADPH), L7 (Calvin cycle; flow diagram joining the stages) |
| d | "appreciate the significance of photosynthesis in nature" | p.34 L765 | Partly | L10 frames significance as Kenyan food security and agriculture. Significance in nature is only touched: L6 notes photolysis as the source of atmospheric O2, and food chains/ecosystems are not taught. |
| KIQ | "How do plants obtain food?" | p.34 L752–753 | Covered | L2–L10 |
| Exp. | Search on nutrition types; chloroplast structure discussion; light/dark reaction illustrations | p.34 L753–770 | Covered | L2, L6, L7 |
| Exp. | "watch animations/video clips on the process of photosynthesis" | p.34 L762–764 | Not covered | The only video is a bubble-counting fallback in L8. The KICD Digital literacy competency and the Environmental PCI (p.35 L775, L788) refer to this activity. |

Content not taught: animations/videos of the photosynthesis process. Extras beyond KICD: leaf structure, starch test, limiting factors and mineral nutrition (L3, L5, L8, L9).

### Biology 2.2 Transport in plants (KICD p.36–39; ours `generators/data/bio_2_2_data.js`, 10 lessons / 760 min vs 22 / 880)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "relate structures of the plant transport system to their functions" | p.36 L804 | Covered | L3 (xylem/phloem), L4 (root), L5 (stem), L6 (leaf) |
| b | "illustrate the arrangement of vascular tissues in monocotyledonous and dicotyledonous plants" | p.36 L807 | Partly | L5 compares stem cross-sections (maize = scattered bundles; bean/sunflower = ring). Roots: L4 has one root cross-section only, with no monocot vs dicot root comparison. |
| c | "demonstrate the uptake of water and mineral salts from the roots to the leaves" | p.36 L813 | Covered | L4 (osmosis, active transport; potato strips), L5/L6 (coloured water in celery), L7 (cohesion-tension, capillarity, root pressure, guttation, exudation, potometer) |
| d | "demonstrate factors that affect the rate of transpiration" | p.36 L818 | Covered | L8 (fair test: light, temperature, humidity, wind), L6 (stomatal density, structural features) |
| e | "describe the translocation of manufactured food" | p.36 L821 | Covered | L9 (bark ringing, pressure-flow, source to sink) |
| f | "appreciate the significance of transport in plants" | p.38 L828 | Covered | L2 (why plants need a transport system), L10 attitudes (relevance to farming/food security in Kibwezi) |
| KIQ | "How are materials transported in plants?" | p.36 L801–804 | Covered | L3–L10 |
| Exp. | External parts; microscope/hand lens cross-sections of monocot and dicot roots and stems | p.36 L802–813 | Partly | Stems are covered in L5. Monocot vs dicot roots are not compared. |
| Exp. | Uptake mechanisms (root pressure, capillarity, transpiration pull); uptake experiments; exudation/guttation; animations | p.36 L814–p.38 L841 | Covered | L4, L7 |
| Exp. | Structural/environmental factors; experiments with improvised fan, polythene bags, bulbs | p.38 L842–p.39 L858 | Covered | L6, L8 |
| Exp. | Bark ringing/girdling | p.39 L863–869 | Covered | L9 |

Content not taught: a cross-section comparison of monocot vs dicot roots.

### Biology 2.3 Gaseous exchange and respiration in plants (KICD p.41–42; ours `generators/data/bio_2_3_data.js`, 12 lessons / 800 min vs 22 / 880)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "relate the structure of gaseous exchange sites in plants to their function" | p.41 L897 | Covered | L2 (stomata, cuticle, lenticels, pneumatophores), L7 (xerophytes, hydrophytes such as water hyacinth, mesophytes) |
| b | "describe the mechanism of opening and closing of stomata" | p.41 L901 | Covered | L3 (photosynthetic, starch-sugar and K+ theories; animations) |
| c | "investigate aerobic and anaerobic respiration in living organisms" | p.41 L905 | Covered | L4 (experiment, equations), L6 (factors, yeast) |
| d | "explain the economic importance of anaerobic respiration" | p.41 L910 | Covered | L5 (busaa, baking, biogas, ethanol) |
| e | "appreciate the significance of gaseous exchange and respiration to plants and the environment" | p.41 L916–p.42 L922 | Partly | The explicit appreciation is economic only (L5 attitudes). Significance to plants is covered in L8 and L12. Significance to the environment is only implicit (habitat adaptations in L7). |
| KIQ1 | "Why is gaseous exchange important to plants?" | p.41 L894–898 | Covered | L2, L8, L12 |
| KIQ2 | "How is respiration useful to plants?" | p.41 L900–902 | Covered | L4, L8, L12 |
| Exp. | Collect leaves/stems/roots or photomicrographs of sites; adaptations (aquatic and terrestrial); stomata theories and animations | p.41 L895–p.42 L928 | Covered | L2, L3, L7 |
| Exp. | Experiments distinguishing aerobic/anaerobic; economic importance | p.42 L929–938 | Covered | L4, L5 |
| Exp. | Project: fermentation with local materials (biogas, porridge, silage, liquid manure, baking) | p.42 L938–943 | Covered | L9 (plan), L10 (carry out), L11 (present) |

Content not taught: none found.

### Biology 3.1 Nutrition in animals (KICD p.46–47; ours `generators/data/bio_3_1_data.js`, 8 lessons / 600 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "relate the structure of mouthparts of insects to their functions" | p.46 L1006 | Covered | L2 (chewing: grasshopper under hand lens), L3 (piercing-sucking: mosquito, aphid, tsetse; siphoning: butterfly/moth) |
| b | "illustrate mouthparts in different insects" | p.46 L1011 | Covered | L2, L3 (labelled drawings) |
| c | "relate the structure of beaks of birds to their functions" | p.46 L1014 | Covered | L4 (crushing/tearing: fish eagle, vulture, hornbill), L5 (probing/filtering: flamingo, sunbird, ibis), L6 (nature walk) |
| d | "appreciate diversity in feeding modes of insects and birds" | p.46 L1019 | Covered | Explicit attitudes in L3, L5, L8 |
| KIQ | "How do insects and birds feed?" | p.46 L1003–1005 | Covered | L1–L8 |
| Exp. | Collect locust/grasshopper/cockroach, observe mouthparts with hand lens, draw | p.46 L1004–1008 | Covered | L2 |
| Exp. | Search on mouthparts (locust, mosquito, tsetse, butterfly/moth); animations | p.46 L1009–1021 | Covered | L3 |
| Exp. | Beaks with different feeding modes (grains/seeds, nectar, fish, flesh, filter feeders, multipurpose, wood chippers, insect eaters, fruit eaters) | p.46 L1022–p.47 L1033 | Partly | Taught for flesh, fish, nectar, filter and probing (L4, L5). Grain/seed, fruit and insect eaters appear only on the L6 nature-walk sheet. Wood chippers (woodpecker) and multipurpose beaks are not taught. |
| Exp. | Nature walk, short report, PPE for road use | p.47 L1034–1041 | Covered | L6 |

Content not taught: wood-chipper and multipurpose beaks. Grain, fruit and insect-eater beaks appear only on the nature-walk sheet, not in a lesson. Extras beyond KICD: mammal dentition and an outline of digestion (L7).

### Biology 3.2 Transport in animals (KICD p.49–52; ours `generators/data/bio_3_2_data.js`, 12 lessons / 840 min vs 24 / 960)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "explain the importance of transport in animals" | p.49 L1067 | Covered | L2 (SA:V, limits of diffusion, functions of transport) |
| b | "illustrate the structure of the transport systems in insects, fish, amphibians, reptiles and mammals" | p.49 L1070 | Covered | L3 (insect, open), L4 (fish, single), L5 (amphibian/reptile), L6 (mammal heart), L11 (comparison) |
| c | "describe the pumping mechanism of the mammalian heart" | p.49 L1075 | Covered | L7 (cardiac cycle, heart sounds, SAN) |
| d | "describe the human lymphatic and immune systems, and blood clotting mechanism" | p.49 L1079 | Covered | L8 (lymphatic, oedema), L9 (immune responses; clotting cascade) |
| e | "explain the ABO and rhesus factor blood grouping systems" | p.49 L1083 | Covered | L10 (antigens/antibodies, transfusion compatibility, KNBTS) |
| f | "appreciate the diversity of transport systems in animals" | p.49 L1088–p.50 L1092 | Covered | L11 (diversity of transport systems), L12 |
| KIQ1 | "Why is transport important in animals?" | p.49 L1065–1068 | Covered | L1, L2 |
| KIQ2 | "How do transport systems in animals differ?" | p.49 L1069–1073 | Covered | L3–L6, L11 |
| Exp. | Search on importance and structures; open/closed, single/double; illustrate | p.49 L1066–1090 | Covered | L2–L5, L11 |
| Exp. | Illustrations/animations; drawings with peer assessment; animations of lymphatic system and heart pumping | p.51 L1092–1114 | Covered | L3–L8 |
| Exp. | "dissect a small mammal to observe and draw parts of the transport system" | p.51 L1115–1117 | Partly | Not done as written. L6 dissects a sheep/goat heart from a butchery and L3 a grasshopper. No whole small mammal is dissected (which also affects the Animal welfare PCI, p.52 L1143). |
| Exp. | Animations of blood clotting; donor-recipient charts | p.51 L1118–p.52 L1125 | Covered | L9, L10 |
| Exp. | Visit health facility / resource person on ABO and rhesus | p.52 L1126–1134 | Covered | L10 (a health worker visits as guest speaker; there is no trip to a facility) |

Content not taught: dissection of a whole small mammal's transport system (a heart dissection is used instead).

### Biology 3.3 Gaseous exchange and respiration in animals (KICD p.54–56; ours `generators/data/bio_3_3_data.js`, 12 lessons / 920 min vs 24 / 960)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | "explain the general characteristics of respiratory surfaces in animals" | p.54 L1160 | Covered | L2 |
| b | "describe the structure and adaptations of respiratory structures in animals" | p.54 L1165 | Covered | L3 covers insects (spiracles, siphons, tracheal gills), tilapia gills and mammal lung. Amphibians (lungs, buccal cavity, skin) and birds (lungs) get only a 3-minute "extension" in L3, so they are thin. |
| c | "describe the mechanism of gaseous exchange in humans" | p.54 L1170 | Covered | L4 (breathing mechanics, bell-jar model), L5 (alveolar/cellular exchange) |
| d | "describe the process of aerobic and anaerobic respiration" | p.54 L1174 | Covered | L6 (aerobic), L7 (anaerobic, yeast, oxygen debt) |
| e | "calculate the respiratory quotient for different foods" | p.54 L1178 | Covered | L8 (RQ calculations; energy requirement factors) |
| f | "appreciate the importance of gaseous exchange and respiration in animals" | p.54 L1182–p.55 L1190 | Covered | L10 (importance of gaseous exchange/respiration) |
| KIQ1 | "How does gaseous exchange occur in animals?" | p.54 L1157–1160 | Covered | L2–L5 |
| KIQ2 | "Why is respiration important to animals?" | p.54 L1162–1164 | Covered | L6, L7, L10 |
| Content | Oxygen debt; factors affecting energy requirement; RQ; factors affecting rate of respiration | p.54 L1168–1179, p.55 L1189 | Covered | L7, L8, L9, L10 |
| Exp. | Search/observe images of respiratory surfaces (insects, fish, amphibians, birds, mammals) | p.54 L1158–1173 | Covered | L2, L3 (amphibians and birds brief) |
| Exp. | Collect locusts/grasshoppers or use photos; observe spiracles and draw | p.54 L1174–1181 | Covered | L3 (diagram of the tracheal system; photos are a KICD-permitted alternative) |
| Exp. | Fresh/preserved bony fish gills, drawings | p.55 L1191–1196 | Covered | L3 (tilapia gill) |
| Exp. | "dissect a small mammal, observe and draw the gaseous exchange structures" | p.55 L1196–1199 | Partly | No dissection. L3 uses sheep/goat lung tissue from a butchery or an ARES lung-dissection video. |
| Exp. | Models of inhalation/exhalation; experiments on aerobic/anaerobic respiration; physical activity and breathing rate | p.55 L1200–1207 | Covered | L4, L7, L1 |
| Exp. | Factors affecting energy requirements; calculate RQ | p.55 L1208–p.56 L1214 | Covered | L8 |
| Project | Construction of models to demonstrate gaseous exchange | p.55 L1191–1197 | Covered | L11 |

Content not taught: dissection of a small mammal for its gaseous exchange structures (butchery lung tissue or a video is used instead).

## Maths

Note: KICD cites are PDF page + line in `data/raw/curriculum_text/g10_mathematics_kicd_layout.txt` (PDF page = printed page + 17). Our cites are lesson numbers in the source file named in each heading. Evidence was checked against `LESSONS[]` in the matching `_data.json`, with `resourceLinks` left out.

### Maths (`math_*`) 1.3 Quadratic Expressions and Equations (KICD p.22–23; ours `generators/data/math_1_3_data.js`, 8 lessons / 360 min vs 16 / 640)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | form quadratic expressions from situations | p.22 L486 | Covered | L1 (garden area x(x+3), expansion) |
| b | derive quadratic identities from area | p.22 L489 | Covered | L2 ((a±b)² from tile area models), L3 (a²−b²) |
| c | apply identities in numerical cases | p.22 L493 | Covered | L2 (12², 8² from 10²), L3 (52²−48²) |
| d | factorise quadratic expressions | p.22 L496 | Covered | L4 (x²+bx+c), L5 (ax²+bx+c, perfect squares, difference of two squares) |
| e | form quadratic equations in situations | p.22 L499 | Covered | L6, L7 (mandazi tray, path, ball), L8 |
| f | solve by factorisation | p.22 L505 | Covered | L6 (zero-product), L7, L8 |
| g | apply to real-life situations | p.23 L516 | Covered | L7, L8 (design a school garden plot) |
| h | explore use in real life | p.23 L519 | Covered | L8 (homework: find a real-life use from a device or other resource) |
| KIQ | How do we use equations in daily life? | p.22 L483–485 | Covered | stated in every lesson |
Content not taught: forming quadratic equations **from given roots** (p.22 L500–506) appears only as an extension challenge in L7 ("roots 2 and 5"). Not required by KICD here: completing the square, the quadratic formula, quadratic graphs. The content list (p.22 L486–504) covers solution by factorisation only.
**Conclusion:** same outcomes, fewer minutes (9 periods vs 16). Only gap: forming an equation from its roots, which is an extension task in L7 and not a core one.

### Maths (`math_*`) 2.1 Similarity and Enlargement (KICD p.28–31; ours `generators/data/math_2_1_data.js`, 8 lessons / 320 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | centre of enlargement and linear scale factor | p.28 L644 | Covered | L1 (properties of similar figures), L2 (centre, L.S.F) |
| b | construct image given centre and L.S.F | p.28 L648 | Covered | L3 (plane surface, +/− L.S.F), L4 (Cartesian plane) |
| c | area and volume scale factors | p.28 L654 | Covered | L5 (A.S.F), L6 (V.S.F) |
| d | relate L.S.F, A.S.F, V.S.F | p.28 L659 / p.29 L668 | Covered | L6 (k : k² : k³), L7 |
| e | apply to real-life situations | p.29 L670 | Covered | L7 (map, plan, water-tank problem sets) |
| f | appreciate use in real life | p.29 L674 | Covered | L7, L8 (plan and tanks phenomenon; attitudes in L1, L4, L6, L8) |
| KIQ | How are similarity and enlargement applied in day-to-day life? | p.28 L641 | Covered | |
Content not taught: none found. The Cartesian plane (p.28 L664) is in L4. The project to make model solids (p.30 L709–718) is launched in L7 and shown in L8.
**Conclusion:** same outcomes, fewer minutes.

### Maths (`math_*`) 2.2 Reflection and Congruence (KICD p.32–34; ours `generators/data/math_2_2_data.js`, 8 lessons / 320 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | lines of symmetry in plane figures | p.32 L748 | Covered | L1 (paper folding, plane mirror); planes of symmetry of solids in L2 |
| b | properties of reflection | p.32 L751 | Covered | L4 (plane mirror and tracing paper, four properties) |
| c | draw image on plane surface and Cartesian plane | p.32 L755 | Covered | L3 (Cartesian), L6 (plain-paper construction) |
| d | equation of mirror line from object and image | p.32 L759 | Covered | L5 |
| e | congruence tests for triangles | p.32 L764 / p.33 L771 | Covered | L7 (SSS, SAS, AAS/ASA, RHS); direct and opposite congruence in L2 |
| f | promote use in real life | p.33 L773 | Covered | L1–L8 (matatu rear-view mirror phenomenon, road safety), L8 |
| KIQ1 | How do we use reflection in day-to-day life? | p.32 L745 | Covered | |
| KIQ2 | Where do we use congruence in real life? | p.32 L750–753 | Covered | L7, L8 |
Content not taught: none found. Driving mirrors and road safety (p.33 L792–795) are the anchor. "Use digital devices to reflect objects" (p.34 L798) has no specific activity, which is minor.
**Conclusion:** same outcomes, fewer minutes.

### Maths (`math_*`) 2.4 Trigonometry 1 (KICD p.38–41; ours `generators/data/math_2_4_data.js`, 8 lessons / 320 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | trig ratios of acute angles from tables and calculators | p.38 L904 | Covered | L1 (constant ratios), L2 (sin/cos/tan, tables and calculators), L6 |
| b | relate sines and cosines of complementary angles | p.38 L911 | Covered | L3 (table of complements from tables) |
| c | relate sin, cos, tan | p.38 L915 | Covered | L4 (tan = sin/cos) |
| d | special angles 30°, 45°, 60°, 90° using triangles | p.38 L918–924 | Covered | L5 (isosceles right-angled and equilateral triangles) |
| e | angles of elevation and depression | p.39 L927 | Covered | L7, L8 (paper and digital problems only) |
| f | reflect on use of trig in real life | p.39 L932 | Covered | L7, L8 (Nakuru mast, Kenyan height and distance problems) |
| KIQ1 | What is trigonometry? | p.38 L900 | Covered | L1–L2 |
| KIQ2 | How do we use trigonometry in real life? | p.38 L901–906 | Covered | L7–L8 |
Content not taught: **using a clinometer to measure angles of elevation and depression** in the environment (p.39 L942–947). L7 states "No physical outdoor measurement is conducted". The clinometer-making project (p.40 L967–971) is set as homework in L5. Outdoor clinometer use is only an optional extension in L8. Right-angled triangles in the school environment are covered (L1).
**Conclusion:** mostly "same outcomes, fewer minutes". Content missing: hands-on clinometer measurement of elevation and depression. The project is homework only.

### Maths (`math_*`) 2.5 Area of Polygons (KICD p.42–44; ours `generators/data/math_2_5_data.js`, 8 lessons / 320 min vs 14 / 560)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | derive area = ½ab sin C | p.42 L1006 | Covered | L3 |
| b | area of triangle from two sides and included angle | p.42 L1009 | Covered | L3, L4–L8 |
| c | area of triangle by Heron's formula | p.42 L1016–1020 | Covered (thin) | L6 only, shared with irregular polygons; revisited in L8 |
| d | area of quadrilaterals | p.42 L1021 | Covered | L2 (parallelogram, rhombus, trapezium, kite) |
| e | area of regular heptagon and octagon | p.42 L1024 | Partly | Regular octagon fully in L5. The L4 heptagon is the irregular Kericho plot. A regular heptagon is only a short task in L5 and an assessment item in L8 |
| f | area of irregular polygons | p.42 L1027 / p.43 L1030 | Covered | L4, L6 (triangulation), L7 (composite) |
| g | explore area of polygons in real life | p.43 L1037 | Covered | L7, L8 (Kericho land division) |
| KIQ1 | How do we work out the area of polygons? | p.42 L1004 | Covered | |
| KIQ2 | How do we apply area of polygons in real life? | p.42 L1009–1018 | Covered | L7–L8 |
Content not taught: no regular heptagon lesson. KICD says "regular polygons up to heptagon" (p.43 L1030–1032). L5 says "KICD asks for regular polygons up to decagons", which misquotes KICD.
**Conclusion:** same outcomes, fewer minutes. Regular heptagon and Heron's formula are thin.

### Maths (`math_*`) 2.7 Surface Area and Volume of Solids (KICD p.48–50; ours `generators/data/math_2_7_data.js`, 8 lessons / 320 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | surface area of prisms, pyramids, cones, frustums, spheres | p.48 L1150 | Covered | L1 (prisms, nets), L2 (pyramids), L3 (cones, frustums), L4 (spheres) |
| b | surface area of composite solids | p.48 L1154 | Covered | L4, L7 |
| c | volume of prisms, pyramids, cones, frustums, spheres | p.48 L1158 | Covered | L5 (prisms, pyramids), L6 (cones, frustums, spheres) |
| d | volume of composite solids | p.48 L1162 | Covered | L7 |
| e | explore surface area and volume in real life | p.48 L1165 | Covered | L7 (tanks, silos, cost), L8 (project) |
| KIQ1 | How do we determine surface area and volume? | p.48 L1147 | Covered | |
| KIQ2 | Why do we determine surface area and volume? | p.48 L1150–1154 | Covered | drum and box phenomenon, L1–L8 |
Content not taught: none found. The cone and cylinder sand or water demonstration (p.48 L1160–1169) is in L6. Capacity of local containers (p.49 L1185–1192) is in L5–L7 (litres).
**Conclusion:** same outcomes, fewer minutes.

### Maths (`math_*`) 2.8 Vectors I (KICD p.51–54; ours `generators/data/math_2_8_data.js`, 8 lessons / 320 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | vector and scalar quantities | p.51 L1228 | Covered | L1 |
| b | vector notation | p.51 L1232 | Covered | L2 (notation table) |
| c | represent vectors geometrically | p.51 L1235 | Covered | L2 |
| d | equivalent vectors | p.51 L1240 | Covered | L2 |
| e | add vectors | p.51 L1245 | Covered | L3 (triangle and parallelogram law, column form) |
| f | multiply by scalars | p.51 L1246 | Covered | L4 (also subtraction) |
| g | column vectors | p.51 L1249 | Covered | L5 |
| h | position vectors | p.53 L1259 | Covered | L5 (AB = OB − OA) |
| i | magnitude | p.53 L1263 | Covered | L6 |
| j | midpoint | p.53 L1267 | Covered | L6 |
| k | translation vector as a transformation | p.53 L1272 | Covered | L7 |
| l | appreciate use in real life | p.53 L1275 | Covered | L1–L8 (matatu journeys; attitudes in L1, L4), L8 |
| KIQ1 | What are vectors? | p.51 L1225 | Covered | L1 |
| KIQ2 | Where are vectors used in real life? | p.51 L1227 | Covered | |
Content not taught: none found. Road arrows and signs (p.51 L1239–1245) appear in L1 and L7. Digital videos and games (p.53 L1283–1288) are only an optional after-lesson suggestion in L7.
**Conclusion:** same outcomes, fewer minutes. All 12 outcomes fit into 8 lessons, so each topic is compressed.

### Maths (`math_*`) 2.3 Rotation (KICD p.35–37; ours `generators/data/math_2_3_data.js`, 8 lessons / 320 min vs 10 / 400)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | properties of rotation | p.35 L831 | Covered | L1 (clock), L2 |
| b | rotate given centre and angle, plane surface and Cartesian plane | p.35 L836 | Covered | L3 (plane surface), L4 (Cartesian rules) |
| c | find centre and angle from object and image | p.35 L842 | Covered | L5 (perpendicular bisectors, plane and Cartesian) |
| d | order of rotational symmetry of plane figures | p.35 L847 / p.36 L849 | Covered | L6 |
| e | axis and order of rotational symmetry in solids | p.36 L856 | Covered | L6 (pyramids, prisms, cones, tetrahedrons), L8 |
| f | deduce congruence from rotation | p.36 L861 | Covered | L7 (direct and opposite) |
| g | appreciate rotation in real life | p.36 L864 | Covered | L1–L8 clock-tower phenomenon, L8 |
| KIQ | How is rotation applied in real-life situations? | p.35 L828 | Covered | |
Content not taught: none found. Plane figures and solids share one lesson (L6).
**Conclusion:** same outcomes, fewer minutes.

### Maths (`math_*`) 1.1 Real Numbers (KICD p.18–19; ours `generators/data/math_1_1_data.js`, 8 lessons / 320 min vs 8 / 320)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | classify whole numbers odd, even, prime, composite | p.18 L380 | Covered | L2 only |
| b | classify real numbers rational and irrational | p.18 L384 | Covered | L1–L4 |
| c | reciprocal by division | p.18 L388 | Covered | L5 |
| d | reciprocal from tables and calculators | p.18 L390 | Covered | L6 (tables), L7 (calculators) |
| e | apply reciprocals in computations | p.18 L394 | Covered | L8 |
| f | promote real numbers in day-to-day activities | p.19 L405 | Covered | L1, L8 (Ugali Pot problem) |
| KIQ | How do we use real numbers in day-to-day activities? | p.18 L378–381 | Covered | |
Content not taught: none found.
**Conclusion:** same outcomes, same minutes.

### Maths (`math_*`) 1.2 Indices and Logarithms (KICD p.20–21; ours `generators/data/math_1_2_data.js`, 8 lessons / 320 min vs 8 / 320)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | express numbers in index form | p.20 L435 | Covered | L1 |
| b | derive laws of indices using factors | p.20 L437 | Covered | L2, L3 (zero, negative, fractional) |
| c | apply laws of indices | p.20 L439 | Covered | L2, L3, L8 |
| d | relate index notation to log base 10 | p.20 L441 | Covered | L4 |
| e | common logs from tables and calculators | p.20 L443 | Covered | L4, L5 (incl. antilogs) |
| f | logs in multiplication, division, powers, roots | p.20 L448 | Covered | L6, L7, L8 |
| g | appreciate indices and logs | p.20 L451 | Covered | L1–L8 tea-farm phenomenon, L8 |
| KIQ | Why do we use indices and logarithms? | p.20 L433–436 | Covered | |
Content not taught: none found.
**Conclusion:** same outcomes, same minutes.

### Maths (`math_*`) 2.6 Area of a Part of a Circle (KICD p.45–47; ours `generators/data/math_2_6_data.js`, 12 lessons / 480 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | area of an annulus | p.45 L1075 | Covered | L1, L3 |
| b | area of a sector | p.45 L1078 | Covered | L2, L3 |
| c | area of an annular sector | p.45 L1081 | Covered | L4 |
| d | area of a segment | p.45 L1084 | Covered | L5, L6 |
| e | common region of two intersecting circles | p.45 L1086 | Covered | L7, L8 |
| f | apply in real-life situations | p.45 L1090 | Covered | L9, L10 |
| g | explore use in real life | p.46 L1099 | Covered | L10, L12 (farmer's question); L11 is a test |
| KIQ | How do we use the area of a part of a circle in real life? | p.45 L1072 | Covered | |
Content not taught: the dartboard and beaded-necklace projects (p.46 L1106–1117) are only suggested as optional club or free-period work in L10. The car-wiper example (p.45 L1083) is not used, which is minor.
**Conclusion:** same outcomes, same minutes. The project is optional only.

### Maths (`math_*`) 2.9 Linear Motion (KICD p.55–59; ours `generators/data/math_2_9_data.js`, 13 lessons / 520 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain distance, displacement, speed, velocity, acceleration | p.55 L1322 | Covered | L1, L2 (class race) |
| b | determine velocity and acceleration | p.55 L1329 | Covered | L3 |
| c | draw displacement-time graph | p.55 L1333 | Covered | L4, L5 |
| d | interpret displacement-time graph | p.55 L1337 | Covered | L6, L7 |
| e | draw velocity-time graph from tables | p.56 L1342 | Covered | L8, L9 |
| f | interpret velocity-time graph | p.57 L1351 | Covered | L9, L10 (area under the graph) |
| g | relative speed of two bodies | p.57 L1356 | Covered | L11 (overtaking) |
| h | appreciate linear motion in real life | p.57 L1360 | Covered | L12, L13 (careers) |
| KIQ1–3 | What is speed? Displacement-time and velocity-time graphs in real life | p.55 L1319–1329 | Covered | L1–L10 |
Content not taught: none found.
**Conclusion:** same outcomes, slightly fewer minutes.

### Maths (`math_*`) 3.1 Statistics I (KICD p.70–72; ours `generators/data/math_3_1_data.js`, 16 lessons / 640 min vs 16 / 640)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | collect data from real-life sources | p.70 L1689 | Covered | L1–L3 (pedestrian crossings on Thika Road) |
| b | frequency table, grouped and ungrouped | p.70 L1691 | Covered | L3, L4 (ungrouped), L7 (grouped) |
| c | mean, mode, median, grouped and ungrouped | p.70 L1695 | Covered | L5, L6, L7 (modal class), L8, L9 |
| d | histograms and frequency polygons | p.70 L1699 | Covered | L10, L11 (unequal widths), L12, L13 |
| e | interpret histograms and polygons | p.70 L1702 | Covered | L13, L14 |
| f | promote data use for informed decisions | p.70 L1706 / p.71 L1713 | Covered | L15 (community presentation), L16 |
| KIQ1–3 | What is statistics? How do we represent data? How do we use statistics? | p.70 L1686–1695 | Covered | L2, L10–L13, L15 |
Content not taught: none found. The project (p.71 L1722–1729) is in L14–L15.
**Conclusion:** same outcomes, same minutes.

### Maths (`math_*`) 3.2 Probability I (KICD p.73–75; ours `generators/data/math_3_2_data.js`, 12 lessons / 480 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | perform probability experiments | p.73 L1765 | Covered | L2 (coin tossing, pooled data) |
| b | range of probability | p.73 L1772 | Covered | L3 (0–1 scale) |
| c | probability space | p.73 L1778 | Covered | L4 |
| d | mutually exclusive and independent events | p.73 L1786 | Covered | L6, L7 |
| e | laws of probability | p.73 L1791 | Covered | L6 (addition), L8 (multiplication) |
| f | independent events by tree diagrams | p.74 L1795 | Covered | L9, L10 |
| g | appreciate probability in real life | p.74 L1803 | Covered | L11, L12 |
| KIQ | How is probability applied in real life? | p.73 L1762 | Covered | |
Content not taught: none found. The pedestrians at undesignated crossings example (p.73 L1778–1784) is in L10's road-safety tree. Probability games (p.74 L1801) are in L12.
**Conclusion:** same outcomes, same minutes.

## Core Mathematics

> **Source note (Core Maths).** The committed OCR `data/raw/curriculum_text/core_mathematics.txt` has **no SLO/KIQ tables for 1.1, 1.2, 1.3, 2.5, 2.6, 2.7**. For those it has only rubric pieces (L252–L325) and Appendix rows (L1466–L1512). It also lacks the 2.8 heading and KIQ 1, and repeats the 2.4 e/f block about 17 times (L641–L922). For those sub-strands the July outcomes were read by local OCR of `CBE_Curriculums/Grade 10/STEM/Grade10_CoreMath.pdf`, a 2026-11-14 FireShot capture of the same July 2025 design. These are cited as "PDF sN" = embedded image strip N (0-based, 2048 px at 218 dpi). The March text (`g10_mathematics_kicd_layout.txt`) has the same SLO letters and wording in every sub-strand. Spot-checked: 1.1, 1.2, 1.3, 2.4, 3.1. Only difference found: July drops the per-sub-strand lesson counts, except 2.6 "(12 lessons)", 3.1 "(16)" and 3.2 "(12)".

### Core Mathematics 1.1 Real Numbers (KICD July 2025 core_mathematics.txt: table absent, rubric L252–L256; PDF s7; March PDF p.17–19; ours `generators/data/coremath_1_1_data.js`, 10 lessons / 400 min vs 8 / 320)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | classify whole numbers as odd, even, prime, composite | PDF s7 | Covered | L1 (parity, divisors, 0 and 1) |
| b | classify real numbers as rational and irrational | PDF s7 | Covered | L2 (exact vs decimal display, π vs 22/7) |
| c | reciprocal of real numbers by division | PDF s7 | Covered | L3, L4 (1/x, fractions, mixed numbers, decimals) |
| d | reciprocal from mathematical tables and calculators | PDF s7 | Covered | L5 (reciprocal table), L6 (calculator vs table) |
| e | apply reciprocals in mathematical computations | PDF s7; rubric L252 | Covered | L7 (a÷b = a×1/b in context), L9 |
| f | promote use of real numbers in day-to-day activities | PDF s7 | Covered | L8 (evidence-based advice card), L10 |
| KIQ | How do we use real numbers in day-to-day activities? | PDF s7 | Covered | L7, L8, L10 |
Content not taught: none found

### Core Mathematics 1.2 Indices and Logarithms (KICD July 2025 core_mathematics.txt: table absent, rubric L262–L287; PDF s8; March p.19–21; ours `generators/data/coremath_1_2_data.js`, 14 lessons / 560 min vs 8 / 320)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | express numbers in index form | PDF s8 | Covered | L1 |
| b | derive the laws of indices using factors | PDF s8; rubric L264 | Covered | L2 (expansion/cancellation), L3 (zero/negative), L4 (fractional) |
| c | apply laws of indices in different situations | PDF s8 | Covered | L3–L5 |
| d | relate index notation to logarithm notation (base 10) | PDF s8 | Covered | L6 |
| e | common logarithms from tables and calculators | PDF s8; rubric L271–L277 | Covered | L7 (table, small numbers), L8 (calculator) |
| f | apply common logs in multiplication, division, powers, roots | PDF s8; rubric L281–L287 | Covered | L9 (×), L10 (÷), L11 (powers/roots), L12 (combined) |
| g | appreciate indices and common logs in computation | PDF s8 | Covered | L12 (evaluates usefulness and limits of the method), L14 (method choice) |
| KIQ | Why do we use indices and logarithms? | PDF s8 | Covered | L9, L12 |
Content not taught: none found

### Core Mathematics 1.3 Quadratic Expressions and Equations (KICD July 2025 core_mathematics.txt: table absent, rubric L289–L325; PDF s9; March p.21–23; ours `generators/data/coremath_1_3_data.js`, 14 lessons / 560 min vs 16 / 640)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | form quadratic expressions from different situations | PDF s9; rubric L289 | Covered | L1 (statements, area models) |
| b | derive quadratic identities from the concept of area | PDF s9; rubric L303–L307 | Covered | L2 ((a+b)²), L3 ((a−b)², a²−b²) |
| c | apply quadratic identities in numerical cases | PDF s9 | Covered | L4 |
| d | factorise quadratic expressions | PDF s9; rubric L311–L317 | Covered | L5 (common factor), L6 (monic), L7 (non-monic) |
| e | form quadratic equations in different situations | PDF s9; rubric L319 | Covered | L8 (from roots and a context) |
| f | solve quadratic equations by factorisation | PDF s9 | Covered | L9, L10 |
| g | apply quadratic equations to real-life situations | PDF s9; rubric L322 | Covered | L11 (dimensions, array counts), L13 |
| h | explore use of quadratic equations in real life | PDF s9 | Covered | L12 (explores and varies area models) |
| KIQ | How do we use quadratic equations in daily life? | PDF s9 | Covered | L11, L12 |
Content not taught: the "research on the use of quadratic equations using digital devices or other resources" activity is not taught. L12 explores supplied paper models only.

### Core Mathematics 2.1 Similarity and Enlargement (KICD July 2025 core_mathematics.txt L328–L420; March p.27–30; ours `generators/data/coremath_2_1_data.js`, 13 lessons / 520 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | centre of enlargement and linear scale factor of similar figures | L337 | Covered | L1 (similarity conditions), L2 |
| b | construct image given centre and LSF | L341 | Covered | L3 (rays + Cartesian), L4 (non-origin centre, fractional), L5 (negative factor) |
| c | area and volume scale factor of figures and solids | L346 | Covered | L6 (ASF), L7 (VSF) |
| d | relate LSF, ASF, VSF | L350 | Covered | L8, L10 |
| e | apply similarity and enlargement to real-life situations | L360 | Covered | L9 (model to actual area, units), L12 |
| f | appreciate use of similarity and enlargement in real life | L364 | Covered | L12 (explains a useful application and its limits), L13 |
| KIQ | How are similarity and enlargement applied in day-to-day life? | L334–L337 | Covered | L9, L12 |
Content not taught: the project (L394–L403) asks for models of cubes, cuboids, cylinders and spheres. Ours builds only a pair of similar cubes (L10, L11); cuboids appear only in L7 calculations, and cylinders and spheres are in no lesson. No lesson uses the digital-devices activity (L386).

### Core Mathematics 2.2 Reflection and Congruence (KICD July 2025 core_mathematics.txt L424–L508; March p.31–33; ours `generators/data/coremath_2_2_data.js`, 13 lessons / 520 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | identify lines of symmetry in plane figures | L434 | Covered | L1 |
| b | properties of reflection in different situations | L437 | Covered | L2 (plane mirror, virtual image), L3 (perpendicular bisector) |
| c | draw image given object and mirror line (plane and Cartesian) | L441 | Covered | L3, L4 (x = k, y = k), L5 (y = ±x) |
| d | equation of mirror line given object and image | L445–L451 | Covered | L6, L7 |
| e | carry out congruence tests for triangles | L452 | Covered | L8 (direct/opposite), L9 (SSS, SAS), L10 (ASA, AAS), L11 (RHS) |
| f | promote use of reflection and congruence in real life | L458 | Covered | L12 (evidence-based advice), L13 |
| KIQ1 | How do we use reflection in day-to-day life? | L430–L434 | Covered | L2, L12 |
| KIQ2 | Where do we use congruence in real life? | L435–L438 | Covered | L12, L13 |
Content not taught: planes of symmetry of objects (L432–L435) are not covered; L1 covers lines of symmetry of plane figures only. Driving mirrors and road safety (L480–L485) appear only in the L13 independent advice-card prompt, not as a taught activity.

### Core Mathematics 2.3 Rotation (KICD July 2025 core_mathematics.txt L510–L591; March p.34–36; ours `generators/data/coremath_2_3_data.js`, 12 lessons / 480 min vs 10 / 400)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | properties of rotation in different situations | L521 | Covered | L1 (clock pointer, traced shape) |
| b | rotate object given centre and angle (plane and Cartesian) | L527 | Covered | L2, L3, L4 (non-origin centre) |
| c | centre and angle of rotation from object and image | L535 | Covered | L5 (perpendicular bisectors), L6 (half-turn) |
| d | order of rotational symmetry of plane figures | L540 | Covered | L7 |
| e | axis and order of rotational symmetry in solids | L548–L554 (letter lost in OCR) | Covered | L8 (cube), L9 (pyramids, prisms, tetrahedra, cone) |
| f | deduce congruence from rotation | L555 | Covered | L10 |
| g | appreciate application of rotation in real life | L558–L564 | Covered | L11 (a specific use and its limits), L12 |
| KIQ | How is rotation applied in real-life situations? | L517–L523 | Covered | L1, L11 |
Content not taught: none found

### Core Mathematics 2.4 Trigonometry 1 (KICD July 2025 core_mathematics.txt L593–L922, e/f block repeated by OCR; PDF s16–s17 for the full LE/project; March p.37–40; ours `generators/data/coremath_2_4_data.js`, 15 lessons / 600 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | trig ratios of acute angles from tables and calculators | L602 | Covered | L1 (definitions), L2 (tables), L3 (calculator) |
| b | relate sines and cosines of complementary angles | L607 | Covered | L4 |
| c | relate sine, cosine and tangent of acute angles | L611 | Covered | L5 |
| d | ratios of special angles 30°, 45°, 60°, 90° using triangles | L616–L624 | Covered | L6 (45°), L7 (30°, 60°), L8 (90° as limit) |
| e | apply ratios to angles of elevation and depression | L641 | Covered | L9, L10 (elevation), L11 (depression), L12–L13 (clinometer) |
| f | reflect on use of trigonometry in real life | L662 | Covered | L14 (reflection on specific uses), L15 |
| KIQ1 | What is trigonometry? | L598–L599 | Covered | L1 |
| KIQ2 | How do we use trigonometry in real-life situations? | L600–L605 | Covered | L10–L14 |
Content not taught: none found. The clinometer project (PDF s17) is L12.

### Core Mathematics 2.5 Area of Polygons (KICD July 2025 core_mathematics.txt: table absent, appendix L1497, rubric L1170–L1176; PDF s18; March p.41–43; ours `generators/data/coremath_2_5_data.js`, 12 lessons / 480 min vs 14 / 560)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | derive area of triangle formula (two sides, included angle) | PDF s18 | Covered | L2 (derive sine area rule); L1 sets up height vs slant |
| b | area of triangle given two sides and included angle | PDF s18 | Covered | L2 |
| c | area of triangle by Heron's formula | PDF s18 | Covered | L3 |
| d | area of quadrilaterals | PDF s18; rubric L1170 | Covered | L5 (parallelograms, trapezia), L6 (diagonals) |
| e | area of regular heptagon and octagon | PDF s18; rubric L1172 | Covered | L7 (regular polygons as triangles), L8 (heptagon, octagon) |
| f | area of irregular polygons | PDF s18 | Covered | L9 (decomposition), L10 (coordinates) |
| g | explore area of polygons in real life | PDF s18 | Covered | L11 (defend a real-life estimate) |
| KIQ1 | How do we work out the area of polygons? | PDF s18 | Covered | L1–L10 |
| KIQ2 | How do we apply area of polygons in real life? | PDF s18 | Covered | L4, L11 |
Content not taught: none found. One KICD inconsistency: the SLO says heptagon and octagon, but the LE says "regular polygons up to heptagon". Ours does both.

### Core Mathematics 2.6 Area of a Part of a Circle (KICD July 2025 core_mathematics.txt: table absent, appendix L1503, rubric L1178–L1198; PDF s19–s20; March p.44–46; ours `generators/data/coremath_2_6_data.js`, 12 lessons / 480 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | area of an annulus | PDF s19 | Covered | L1, L2 |
| b | area of a sector | PDF s19 | Covered | L3, L4 |
| c | area of an annular sector | PDF s19 | Covered | L5 |
| d | area of a segment | PDF s19 | Covered | L6 (minor), L7 (major) |
| e | common region between two intersecting circles | PDF s19; rubric L1191 | Covered | L8 (equal radii), L9 (unequal) |
| f | apply area of part of a circle in real life | PDF s19 | Covered | L10, L11 |
| g | explore use of area of part of a circle in real life | PDF s19 | Covered | L10 (paper design project), L11 |
| KIQ | How do we use area of a part of a circle in real life? | PDF s19 | Covered | L10–L12 |
Content not taught: the project (PDF s19–s20) asks for a concentric-circle dartboard with game rules and scoring, and beaded annular-sector necklaces. Neither is in any lesson; L10 swaps in a paper ring-pieces model. The car-wiper example is not used.

### Core Mathematics 2.7 Surface Area and Volume of Solids (KICD July 2025 core_mathematics.txt: table absent, appendix L1509–L1510, rubric L1200–L1216; PDF s20–s21; March p.47–49; ours `generators/data/coremath_2_7_data.js`, 14 lessons / 560 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | surface area of prisms, pyramids, cones, frustums, spheres | PDF s20 | Covered | L1 (prisms), L2 (pyramid), L3 (cone, cylinder), L4 (frustum), L5 (sphere) |
| b | surface area of composite solids | PDF s20 | Covered | L6 |
| c | volume of prisms, pyramids, cones, frustums, spheres | PDF s20 | Covered | L7, L8 (one-third model), L9 (frustum), L10 (sphere) |
| d | volume of composite solids | PDF s20 | Covered | L11 |
| e | explore use of surface area and volume in real life | PDF s20 | Covered | L12 (area vs capacity decision), L13 |
| KIQ1 | How do we determine surface area and volume of solids? | PDF s20 | Covered | L1–L11 |
| KIQ2 | Why do we determine surface area and volume of solids? | PDF s20 | Covered | L12, L13 |
Content not taught: none found. The cone = ⅓ cylinder demonstration with sand or water is in L8.

### Core Mathematics 2.8 Vectors I (KICD July 2025 core_mathematics.txt L923–L1002, heading and KIQ1 absent; PDF s22; March p.50–53; ours `generators/data/coremath_2_8_data.js`, 13 lessons / 520 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain vector and scalar quantities with illustrations | L926 | Covered | L1 |
| b | use vector notation in different ways | L929 | Covered | L2 (arrow, bold, column) |
| c | represent vectors geometrically | L931 | Covered | L2, L3, L4 |
| d | identify equivalent vectors | L934 | Covered | L3 |
| e | add vectors | L937 | Covered | L4 (head-to-tail), L5 (column) |
| f | multiply vectors by scalars | L939 | Covered | L6 |
| g | determine column vectors | L941 | Covered | L2, L5 |
| h | determine position vectors | L945 | Covered | L7 |
| i | magnitude of a vector | L949 | Covered | L8 |
| j | midpoint of a vector | L952 | Covered | L9 |
| k | translation vector as a transformation | L956 | Covered | L10 |
| l | appreciate use of vectors in real life | L959 | Covered | L11 (scaled route model), L12 |
| KIQ1 | What are vectors? | PDF s22 (absent from txt) | Covered | L1, L2 |
| KIQ2 | Where are vectors used in real-life situations? | L923–L927 | Covered | L11 |
Content not taught: the LE "discuss arrows and lines on roads and road signs … road safety" (L933–L938) appears only as an L13 assessment prompt, not taught. No lesson uses the digital videos and games activity (L972–L976).

### Core Mathematics 2.9 Linear Motion (KICD July 2025 core_mathematics.txt L1004–L1091; March p.55–57; ours `generators/data/coremath_2_9_data.js`, 12 lessons / 480 min vs 15 / 600)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | explain distance, displacement, speed, velocity, acceleration | L1013 | Covered | L1, L6 (acceleration) |
| b | determine velocity and acceleration | L1019 | Covered | L2 (velocity), L6 (signed acceleration) |
| c | draw displacement-time graph | L1021 | Covered | L4 |
| d | interpret displacement-time graph | L1025 | Covered | L4, L5 |
| e | draw velocity-time graph | L1029 | Covered | L7 |
| f | interpret velocity-time graph | L1036 | Covered | L7, L8 (zero crossing) |
| g | relative speed of two moving bodies | L1039 | Covered | L9, L10 (overtaking geometry) |
| h | appreciate use of linear motion in real life | L1043 | Covered | L10 (limits of an ideal passing model), L11 |
| KIQ1 | What is speed? | L1009–L1010 | Covered | L1, L2 |
| KIQ2 | How do we use displacement-time graphs in real life? | L1011–L1016 | Covered | L4, L5 |
| KIQ3 | How do we use velocity-time graphs? | L1017–L1019 | Covered | L7, L8 |
Content not taught: the KICD race activity (L1020–L1025) records times and works out velocity and acceleration. L3 does a timed activity but explicitly does not compute acceleration from it, which is a partial match. Overtaking and its dangers are in L10.

### Core Mathematics 3.1 Statistics I (KICD July 2025 core_mathematics.txt L1258–L1341; March p.70–72; ours `generators/data/coremath_3_1_data.js`, 16 lessons / 640 min vs 16 / 640)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | collect data from real-life sources | L1268 | Covered | L1 (plan), L2 (real classroom data) |
| b | frequency distribution table, grouped and ungrouped | L1270 | Covered | L3 (ungrouped), L4 (grouped, cumulative) |
| c | mean, mode, median of grouped and ungrouped data | L1274 | Covered | L5, L6 (ungrouped), L7–L9 (grouped estimates) |
| d | represent data with histograms and frequency polygons | L1277 | Covered | L10 (equal width), L11 (unequal width), L12 (polygon), L13 (digital) |
| e | interpret data from histograms and frequency polygons | L1280 | Covered | L11, L12, L14 |
| f | promote data collection, organisation, use for decisions | L1284–L1291 | Covered | L14 (local recommendation and follow-up plan) |
| KIQ1 | What is statistics? | L1265–L1266 | Covered | L1 |
| KIQ2 | How do we represent data? | L1267–L1269 | Covered | L10–L13 |
| KIQ3 | How do we use statistics in day-to-day life? | L1270–L1273 | Covered | L14 |
Content not taught: the suggested pedestrian-crossing-points data (L1271–L1273) is not used; L1–L2 use a classroom inventory instead, which the LE allows ("or any other data"). The school or community project (L1304–L1312) is done within the school only (L13–L14).

### Core Mathematics 3.2 Probability I (KICD July 2025 core_mathematics.txt L1343–L1408; March p.72–74; ours `generators/data/coremath_3_2_data.js`, 12 lessons / 480 min vs 12 / 480)
| KICD | Outcome / KIQ (short) | KICD cite | Status | Our lessons / note |
|---|---|---|---|---|
| a | perform probability experiments | L1354 | Covered | L2 (coin), L3 (die) |
| b | identify the range of probability | L1357 | Covered | L1 |
| c | generate probability space of events | L1360 | Covered | L4 |
| d | probability of mutually exclusive and independent events | L1363 | Covered | L5 (exclusive/overlap), L6 (independence) |
| e | apply laws of probability | L1372 | Covered | L5 (addition), L7 (multiplication) |
| f | independent events using tree diagrams | L1375 | Covered | L8, L9 |
| g | appreciate application of probability in real life | L1381 | Covered | L10 (honest game), L11 (applications and limits) |
| KIQ | How is probability applied in real-life situations? | L1351–L1354 | Covered | L10, L11 |
Content not taught: the road-safety example of pedestrians crossing at undesignated areas (L1360–L1363, L1407) is not in any lesson.
