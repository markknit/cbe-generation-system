# Content fixes: new units (2026-12-13)

P0 brief 20261213T070127Z-P1. Mark's standing rule: fix content findings from a source and record each fix here. No model calls.

## Sources

- **Eye (phys_intro L5):** OpenStax, *University Physics Volume 3*, section 2.5 "The Eye", https://openstax.org/books/university-physics-volume-3/pages/2-5-the-eye: the cornea and the lens focus light to form an image on the retina. The eye has no mirror. The KICD Phys 1.1 text (`data/new_units_2026-12-13/kicd/phys_intro_kicd.txt`) does not mention the eye, so it does not decide the wording.
- **Tullgren funnel (bio_specimen L9):** Massey University soil invertebrates guide, Berlese/Tullgren funnel, https://soilbugs.massey.ac.nz/collection_berlese.php: a low-power bulb (10-40 W) above the sample, with a collecting vessel of 70% alcohol below it. Mississippi Entomological Museum, Berlese funnel, https://mississippientomologicalmuseum.org.msstate.edu/collecting.preparation.methods/Berlesefunnel.htm: a 25 W bulb for small funnels, with an alcohol collecting jar below the funnel. Lesson 3 safety rule 2 (keep methylated spirit capped and away from the Tullgren funnel lamp) is unchanged. Lesson 9 now agrees with it.

## Lesson data (source of truth) and the phys_intro quiz

`count` = the number of places in the file where the replacement was made. The rendered `_data.json` files were regenerated from the data files below.

### 1. `generators/data/phys_intro_data.js` (x2)

- Old: Biology (X-ray and the eye/mirror)
- New: Biology (X-ray and the eye's lens)
- Source: OpenStax (eye)

### 2. `generators/data/phys_intro_data.js` (x1)

- Old: and the human eye works like a mirror and lens system that sends light into the eye so Baraka can see the headlights.
- New: and the human eye works as a lens system: the cornea and the lens focus light from the headlights onto the retina so Baraka can see them.
- Source: OpenStax (eye)

### 3. `generators/data/phys_intro_data.js` (x1)

- Old: Biology (X-ray and eye/mirror)
- New: Biology (X-ray and the eye's lens)
- Source: OpenStax (eye)

### 4. `generators/data/phys_intro_data.js` (x1)

- Old: the Biology eye/mirror link
- New: the Biology eye-and-lens link
- Source: OpenStax (eye)

### 5. `generators/data/phys_intro_data.js` (x2)

- Old: X-ray and the eye/mirror (Biology)
- New: X-ray and the eye's lens (Biology)
- Source: OpenStax (eye)

### 6. `generators/data/phys_intro_data.js` (x1)

- Old: Biology uses the X-ray and the eye and mirror;
- New: Biology uses the X-ray and the eye's lens;
- Source: OpenStax (eye)

### 7. `data/outputs/v2/Physics/SS1.1_Introduction_to_Physics/Physics_Introduction_to_Physics_quiz.json` (x1)

- Old: The eye works like a mirror and lens system that lets light from the headlights enter the eye
- New: The cornea and lens of the eye focus light from the headlights onto the retina
- Source: OpenStax (eye)

### 8. `data/outputs/v2/Physics/SS1.1_Introduction_to_Physics/Physics_Introduction_to_Physics_quiz.json` (x1)

- Old: Light from the headlights enters the eye, which works like a mirror and lens system.
- New: Light from the headlights enters the eye, where the cornea and lens focus it onto the retina.
- Source: OpenStax (eye)

### 9. `data/outputs/v2/Physics/SS1.1_Introduction_to_Physics/Physics_Introduction_to_Physics_quiz.json` (x1)

- Old: (Biology link: X-ray and the eye/mirror)
- New: (Biology link: X-ray and the eye's lens)
- Source: OpenStax (eye)

### 10. `generators/data/bio_specimen_data.js` (x1)

- Old: set the lamp above it, and collect what falls into a container of ethanol-substitute (methylated spirit) after the lesson.
- New: set a low-wattage lamp (about 25 W) above it, and collect what falls into a covered collecting jar of 70% ethanol below the funnel, away from the lamp's heat; check the jar after the lesson. Methylated spirit is not used at this station.
- Source: Massey University; Mississippi Entomological Museum (Tullgren funnel)

### 11. `generators/data/bio_specimen_data.js` (x1)

- Old: Keep methylated spirit and any killing agents with the teacher.
- New: Keep methylated spirit and any killing agents with the teacher. Tullgren funnel (Station 4): use a low-wattage bulb (about 25 W); the 70% ethanol stays in a closed or covered collecting jar below the funnel, away from the lamp's heat; methylated spirit is kept away from the lamp (Lesson 3 safety rule 2).
- Source: Massey University; Mississippi Entomological Museum (Tullgren funnel)

### 12. `generators/data/bio_specimen_data.js` (x1)

- Old: Brief the class on safety first: 'Gloves on. Forceps, not fingers, for anything that bites or stings.
- New: Brief the class on safety first: 'Gloves on. Forceps, not fingers, for anything that bites or stings. At the Tullgren funnel, the ethanol jar stays covered and below the funnel, away from the lamp.
- Source: Massey University; Mississippi Entomological Museum (Tullgren funnel)

## Notes updated (no learner-facing text)

- `data/cfu_pilot_2026-12-06/source/cfu_phys_intro.py` and `substrands/phys_intro.json`, findings item: "Teacher to correct" changed to "Fixed 2026-12-13 ...". Shown in the CFU docx findings list.
- `data/cfu_pilot_2026-12-06/source/cfu_bio_specimen.py` and `substrands/bio_specimen.json`, findings item: "Teacher to decide" changed to "Fixed 2026-12-13 ...".
- `data/cfu_pilot_2026-12-06/source/prepost_v2_bio_specimen.py`, Build Log note "Methylated spirit and the Tullgren funnel lamp": "A teacher should decide ..." changed to "Fixed 2026-12-13 ...". No question, key or code text changed.
- `data/new_units_for_p2_2026-12-13.md` and `STATUS.md`: the issues are now marked fixed.

## Search for the same errors in all three units (item 3)

- Searched `generators/data/{bio_1_1,bio_specimen,phys_intro}_data.js`, the rendered `_data.json` and `_quiz.json` files, the CFU and pre/post sources and JSON, and the KICD coverage notes for: mirror near eye, lens, retina or vision; methylated spirit, ethanol or alcohol near the Tullgren funnel or a lamp.
- phys_intro: all 8 eye/mirror places in the lesson data (L5, the FE TeacherKey and the Summary Table) and 3 in the L5 quiz were fixed. The other uses of "mirror" (L2 station mirror, mirror safety) are correct and were kept. The pre/post set already says "the eye lets Baraka see the headlights" (no mirror), and no CFU mentions the eye.
- bio_specimen: L9 Station 4 was the only place where spirit is used under the lamp. L4 ("Lamp for Tullgren funnel: keep away from paper and water"), L10, L11 and L13 ("keep spirit away from flames and lamps") already agree with L3. The L13 project still wet-preserves animals in methylated spirit, but not under a lamp, so it was kept. The quiz, CFUs and pre/post never put spirit under the lamp.
- bio_1_1: no Tullgren funnel, methylated spirit or eye/mirror text.
- Not changed: `data/revised_2026-12_newunits/{baseline,modules}/` (a record of the model run, not distributed) and `data/outputs/docx/` (archived, stale tree).

## Rebuilt

- `node generators/generate.js phys_intro` and `bio_specimen`: changed files are the phys LessonSequence, FE TeacherKey, SummaryTable and _data.json, and the bio LessonSequence and _data.json. Link and consistency checks PASS.
- `node generators/build_quiz.js <phys_intro quiz> --lessons 5`: L5 QuickCheck.pptx, AnswerKey.docx/.html and the PDF-tree .html. validate_quiz 0 FAIL, with the same 3 warnings as before (L3-L5 have 8 questions).
- PDFs: the 6 changed docx/pptx files were converted with the same LibreOffice command as `generate_pdfs.js`, but only these files, not the whole tree.
- CFU docx for both units (`build_cfu_outputs.py`); the pptx files are byte-identical. bio_specimen pre/post set: only the BuildLog docx changed.

## Checks after the fixes

- `validate_corpus.js`: PASS (97 files / 1,031 lessons). `ids.js check`: 0 errors. `check_cfu_ids.py --prepost`: PASS. `check_attribution.py` on both unit folders, their PDF folders, both CFU docx and the bio_specimen pre/post set: 0 FAIL.
- `prepost_check.py --version v2 --unit-id ARES-U-YCRXKRAJ` (bio_specimen): 0 FAIL / 0 WARN / 42 PASS. The phys_intro pre/post set was not changed.
