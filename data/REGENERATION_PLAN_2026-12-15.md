# Regeneration plan for the final attribution/licence pass (survey, 2026-12-15)

P0 brief 20261215T174942Z-P1, part 3. **Read-only survey: nothing was rebuilt for it.** For the final regeneration that rolls
the new attribution and licence wording into every document together with all other pending changes (Mark, 2026-12-15).
"Runs cleanly now" = last known clean run, with the evidence. "Not run" = not exercised in this survey.

## 1. Where the attribution/licence text comes from

| Source | Used by | Notes |
|---|---|---|
| `config/attribution.yaml` (single source; full block, `lesson_footer`, `slide_footer`) | `generators/lib/attribution.js` (generate.js / build_docs.js, build_quiz.js); `scripts/attribution_ooxml.py` (scripts/curriculum/compiler.py, scripts/codex_pilot/build.py, check_attribution.py, patch_attribution_2026_12.py) | Change the yaml, re-render, run `check_attribution.py`. |
| **Hard-coded** `"© 2026 SeaVuria & ARES Education · CC BY-NC 4.0 · Page "` (`FOOTER_TXT`) | `data/cfu_pilot_2026-12-06/source/prepost_v3_maths_engine.py`, `prepost_v3_maths_lib.py`, `prepost_v3_math_engine.py`, `prepost_v3_math_lib.py`, `prepost_v3_math_1_2.py`; `prepost_v2_gensci_engine.py` and `prepost_v3_ess_single.py` import from `prepost_v3_maths_engine` | Not read from the yaml. **Not covered by check_attribution.py** (it passed 0 FAIL with these footers in place). |
| **Hard-coded** `footer()` `"© 2026 SeaVuria and ARES Education · CC BY-NC 4.0 · <subject> G10 · <unit> · DRAFT SAMPLE L<n>"` | `data/cfu_pilot_2026-12-06/source/build_cfu_outputs.py` (CFU .pptx slides; the CFU .docx carries no licence text) | Not read from the yaml; not checked. |

Outputs with **no** attribution/licence text (nothing to regenerate for the wording itself): science pre/post sets
(Biology/Chemistry/Physics v1/v2: footer "SeaVuria Science Pre/Post Assessment · ... · For SeaVuria only"), CFU .docx,
scan bundles (`dc:creator` SeaVuria only), all JSON (`*_data.json`, `*_quiz.json`, `substrands/*.json`, bundle `key.json`),
the teacher index html. Presentations (P2 decks) are P2's and not surveyed here.

## 2. Builders, commands, state

| Output (count on `main`) | Rebuild command | Attribution source | Runs cleanly now? |
|---|---|---|---|
| Lesson plans Bio/Chem/Phys/Maths(`math_*`)/G11 Bio: LessonSequence, FinalExplanation, FE TeacherKey, SummaryTable .docx + `_data.json` (44 G10 + 10 G11 modules) | `node generators/generate.js <module>` (or `--all`) | yaml | Yes: `generate.js bio_2_1` 2026-12-15 (link + consistency PASS). `--all` not run. **Risk: re-render re-runs the ARES link matcher, so `resourceLinks` can drift**; diff `resourceLinks` before/after (bio_2_1 today: only L10 text changed). |
| GS / Essential / Core Maths (43 modules): the same 4 docs + CompactTeacherGuide, StudentMaterials, MaterialsTeacherKey, StudentSummaryTable, AssessmentMaterials + `_data.json` | `python3 scripts/curriculum_pipeline.py build/render <modules>` (40, workspace `data/curriculum_expansion_2026-11`); `python3 scripts/codex_pilot/build.py` (3 pilot modules) | yaml (compiler/build.py `attribution_footer`, `attribution_ooxml`) | Not run. Last full re-render of the 43 `_data.json` 2026-12-11. **`patch_attribution_2026_12.py` header: a pipeline re-render re-runs the link matcher (links drift), drops the "Related topic" captions in these units and changes Office metadata.** Treat as NOT cleanly rebuildable until that is fixed; use the in-place patch (section 3). |
| Lesson PDFs (1,638 under `v2/PDF`) + `index.html` | `node generators/generate_pdfs.js` then `node generators/generate_teacher_index.js` | from the docx/pptx | Yes (soffice); last full run 2026-12-12 (1,571 PDFs, 0 failed). 6 PDFs gained a page then. |
| Quick Check decks + Answer Keys (517 each .pptx / .html / .docx) | `node generators/build_quiz.js [quiz.json ...] [--pdf]` | yaml | Yes: validate gate 0 failures over 54 files / 3,897 questions today; L10 bio_2_1 built today. |
| CFU .docx/.pptx (44 + 44, `data/cfu_pilot_2026-12-06/outputs/`) | `PYTHONPATH=$PPTX_LIB python build_cfu_outputs.py <units>` (units from `scripts/reletter/released_cfu_units.py`) | **hard-coded** footer (pptx) | Yes, run_pass step 8 on 2026-12-15. Needs python-pptx from `/tmp/p1cfu/pylib` (present now; /tmp is not durable). Builds from `substrands/*.json`, which hold the current letters. |
| CFU JSON (`substrands/*.json`) | `source/cfu_<unit>.py` | none | **Do NOT run for released units:** these sources still cite old pre/post letters (e.g. `cfu_bio_2_1.py`); the remap exists only in the JSON. The JSON is the source of truth now. |
| Mathematics v3 (14 sets, Core + Essential papers) and Essential Mathematics v3 (13 sets), GS pre/post v2 (16 sets) | `source/prepost_v3_<m>.py` / `prepost_v2_gensci_<m>.py`; `make_core_guides.py`; `prepost_v3_math_1_2.py --core-guide` | **hard-coded** `FOOTER_TXT` | Yes: all 43 builders ran in run_pass step 5 on 2026-12-15 with the new letters in their sources. |
| Science pre/post v2 (30 sets) | builders for some (`prepost_v2_<m>.py`); 13 sets were re-lettered by direct docx edits | none | See section 3. `prepost_v2_chem_1_5.py` and `prepost_v2_phys_1_3.py` fixed today (`17122c1a`): text-identical to the committed sets. |
| Scan bundle prototype essmath_1_2 (PRE/POST answer-sheet .pdf/.docx, key/layout json) | `/usr/bin/python3 -I scripts/prepost_capture/build_bundle.py --replace-unissued` | none | Yes, run_pass step 10 on 2026-12-15 (check_bundle 0 FAIL). |

## 3. Outputs that cannot be rebuilt from source today (flag)

1. **13 science pre/post sets re-lettered in place** by `scripts/reletter/prepost_science.py` (2026-12-15): bio_2_1, bio_specimen,
   chem_1_2, chem_2_1, phys_1_2, phys_1_4, phys_1_5, phys_2_1, phys_3_1, phys_3_2, phys_3_3, phys_4_1, phys_4_2. Any builder
   for these still has the old letters (and some teacher-reply edits of 14-15 Dec were also made in the docx). Re-running one would
   revert letters. They carry no licence text, so the attribution pass does not need them; if the new wording adds a footer to
   them, patch in place. Before that, `key_integrity.py` must stay at 0 mismatches.
2. **Science sets built from a finished set by element index** (`prepost_v2_chem_1_5.py` style) break whenever the template set
   is edited in place (r3 timing, re-letter notes). Fixed for chem_1_5 today; other builders that copy a finished v2 set were
   not exercised.
3. **GS/EM/Core lesson outputs** (43 modules): see section 2; the 2026-12 attribution changes were applied with
   `scripts/patch_attribution_2026_12.py --write data/outputs/v2` and that is the safe route for the final wording too
   (extend its OLD_* patterns to the then-current text, then re-convert PDFs).
4. **`source/cfu_<unit>.py`**: stale pre/post letters (see table).
5. Year "2026" is hard-coded in the FOOTER_TXT and CFU `footer()` strings (the yaml has `{YEAR}`).

## 3a. Learner ID wording: "admission number" -> "assessment ID" (added 2026-12-16, P0 brief 20261216T065048Z-P1)

Learners now write their four-digit **assessment ID** (ARES roster ID with a Damm check digit), as the scannable answer
sheet asks. Builders changed 2026-12-16 (booklet last line "End of test. Check that your assessment ID is on your answer
sheet.", Word answer-sheet field "Assessment ID:" on both pages, Teacher Guide settle line "Learners write name, assessment ID
and class", GS "Assessment IDs matter. ...", Build Log answer-sheet line): `prepost_v3_maths_engine.py`, `prepost_v3_maths_lib.py`,
`prepost_v3_math_engine.py`, `prepost_v3_math_lib.py`, `prepost_v3_math_1_2.py`, `prepost_v3_ess_single.py`,
`prepost_v2_gensci_engine.py`, `prepost_v2_gensci_1_2.py`. `prepost_check_maths.py` accepts either label.

**Rebuilt now: only the essmath_1_2 question booklet** (`Essential_Mathematics_Indices_v3/..._Essential_QuestionBooklet_v3.docx`,
last line only). Its Word answer sheet, Teacher Guide and Build Log were built and diffed (only the lines above change) but
**not kept**, per the brief; they get the wording in the final pass.

Still saying "admission number" and needing the final pass (96 set folders on disk carry it):
- **Builder-rebuilt (wording comes with the rebuild):** Mathematics v3 (14 sets: Core + Essential booklets, answer sheets,
  guides, build logs), Essential Mathematics v3 (13 sets; essmath_1_2 booklet already done), General Science v2 (16 sets).
- **Science v1/v2 (Biology, Chemistry, Physics; 30 v2 sets + v1 folders):** the booklet line ("End of test. Check that your
  admission number is on your answer sheet."), answer-sheet field ("Admission no.") and guide lines come from the template
  .docx or were edited in place; the 13 re-lettered sets cannot be rebuilt (section 3). Patch the docx in place
  (booklet last line, answer-sheet field, guide settle line / "Admission numbers matter"), keeping booklet, sheet and guide
  of a set consistent. Science builders were **not** changed (`prepost_v2_chem_1_3.py` line "End of test..." and the
  Build Log notes "name, admission number, class" in `prepost_v2_bio_1_1/1_3/specimen`, `chem_1_1/1_3`, `phys_intro`
  describe the template sheet; change them in the same patch).
- `prepost_v2_math_1_2.py` (superseded v2 Mathematics Indices set) not changed.

## 3b. comparison_scale_id for the other pre/post sets (added 2026-12-16)

Set for essmath_1_2 only (`cs-C1DF7840-ess-f1-k2`). Every one of the 96 pre/post set folders on disk is a same-test design
(Teacher Guide: "the pretest and the posttest are the SAME test"; one booklet per paper used at both sittings), so each
paper of each set qualifies for a scale ID under the same scheme (`cs-<unit hex>-<paper key>-f<form>-k<key revision>`;
two-paper Maths sets get one per paper, `core` and `ess`). They have no capture bundle (key.json) yet, so there is nothing
to set until their bundles are built; add each (form_version, key_revision) to `APPROVED_SCALES` when it is approved.

## 4. Recommended order for the final pass

1. Decide the new wording in `config/attribution.yaml`; make `FOOTER_TXT` (maths/GS pre/post engines) and the CFU `footer()` read
   from `attribution_ooxml` (or change them by hand in the same commit) so there is one source.
2. Extend `check_attribution.py` to the pre/post footer and CFU pptx footer forms before rebuilding (it does not see them now).
3. Rebuild: generate.js (44 G10 + 10 G11 modules; diff resourceLinks); patch_attribution for the 43 GS/EM/Core modules (or fix the
   pipeline first); build_quiz.js; build_cfu_outputs.py (released units); the 43 maths/GS pre/post builders + make_core_guides;
   scan bundle only if its sheet gains licence text; generate_pdfs.js + generate_teacher_index.js.
4. Checks: check_attribution (all trees), validate_corpus, `scripts/ids.js`, check_cfu_ids --prepost, prepost_check (+ maths),
   check_bundle, key_integrity against the commit before the pass (0 mismatches), validate_quiz.
