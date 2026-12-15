# Common rules for the teacher-reply workers (P1 run 20261214T175153Z-P1)

Repo: /home/markk/ares/cbe-generation-system (branch main). Read CLAUDE.md first (docx rules, data modules = source of truth).

## Inputs (read-only, outside git)
~/ares/deliveries/pilot_2026-12/teacher_questions/replies/
- _extracted/triage_P0.md: P0's item-by-item triage. "r2" = _extracted/priority1_round2.txt (source docx "Priority 1_ Grade10_Teacher_Questions_Round2.docx"); "r1" = _extracted/chemistry_own_copy_4dec.txt (docx "Chemistry round 2_Grade10_Teacher_Review_Recommended_Fixes.docx"); "r3" = _extracted/priority2_cfu_prepost.txt (docx "Priority 2_ Check CFU and Pre_Post Assessments.docx"). Teacher choices are in [[...]] (r1: ☑/✅); written text overrides a tick.
- Mark's rule (2026-12-14): every item with no teacher answer is ACCEPTED: our recommendation must be in the text.
- Item background (full finding / recommended fix / evidence): data/review_package_2026-12-04/source/review_*.json, review2_new_*.json, review2_math_lessons.json; ledgers data/review_package_2026-12-04/ledger/*_final.json and LEDGER_2026-12-05.md; Chemistry history data/review_package_2026-12-04/CHEM_RESPONSES_REGISTER_2026-12-06.md; earlier change logs data/wording_fixes_2026-12-05/*.jsonl.

## Where content lives
- Lesson plans: generators/data/<module>_data.js (source of truth). Edit with `python3 scripts/wording_edit.py EDITS.json [--apply] --log data/teacher_replies_2026-12-14/changes_<subject>.jsonl` (exact-text edits, every edit carries "item"). Put the item id AND the source in "item", e.g. "BIO-N-13 (r2)". Then `node generators/generate.js <module>` re-renders the docx and _data.json (link gate + consistency gate run inside; do not bypass them).
- Quick Check quizzes: data/outputs/v2/<Subject>/<SS>/<..>_quiz.json. If a lesson edit makes a quiz item wrong, hand-edit the quiz JSON (NO model calls), then `python3 scripts/validate_quiz.py <file>` and `node generators/build_quiz.js <file>`.
- CFUs: data/cfu_pilot_2026-12-06/source/cfu_<module>.py -> JSON/docx/pptx (build_cfu_outputs.py; python-pptx is at PYTHONPATH=/tmp/p1cfu/pylib). Check how the last builds ran in STATUS.md / git log -- data/cfu_pilot_2026-12-06 before rebuilding.
- Pre/post: data/cfu_pilot_2026-12-06/source/prepost_v2_<module>.py (science), prepost_v3_math_*.py + engine/lib files (Maths); sets in data/pre_post_assessments/.

## Hard rules
- NO model/API calls. NO git commit, push, reset, checkout or stash (P1's lead commits). Do not run scripts/reletter/run_pass.sh or any re-letter step, regen_placement_plan.py, generate_teacher_index.js or generate_pdfs.js. Do not edit MANIFEST.json, the CFU placement plan CSV, STATUS.md, CLAUDE.md, WORKFLOW.md, CONTRACT_CHANGELOG.md: list needed changes in your report instead.
- Touch only your own subject's files (other workers are editing other subjects in the same tree at the same time). Shared code (engines, common libs, generators/) only if your brief says so.
- LibreOffice: other workers run in parallel. Prefix any command that may start soffice (prepost_check.py, build_quiz.js, CFU/prepost builders that export PDF) with `HOME=/tmp/lohome_<yourname>` so profiles do not collide. PDFs for lesson-plan docx are converted by the lead at the end: list the docx files you changed.
- No teacher names anywhere (files, logs, comments). No student data.
- Keep lessonIds/unitIds/lesson numbers unchanged. Keep KICD verbatim fields verbatim.
- Science/maths accuracy: when you write new content, check it (compute numbers; cite a source for science claims in the change log).

## What to deliver
1. Edits applied, outputs re-rendered for every module you touched (docx/_data.json via generate.js; quiz/CFU/prepost rebuilt where their source changed).
2. data/teacher_replies_2026-12-14/changes_<subject>.jsonl (wording_edit log) plus, for edits not made through wording_edit (quiz JSON, CFU/prepost sources), entries in data/teacher_replies_2026-12-14/CHANGES_<subject>.md: item id, source (r1/r2/r3 + docx name), file, old -> new (short).
3. data/teacher_replies_2026-12-14/ITEMS_<subject>.md: one row per item: id | source | teacher answer (short) | decision | status = APPLIED / ALREADY IN TEXT (verified, quote 1 short phrase + where) / KEPT AS IS / NOT APPLIED (why) | files.
4. Run the checks for every unit you touched and paste the result lines in ITEMS_<subject>.md: node scripts/validate_corpus.js; node scripts/ids.js check; python3 scripts/check_cfu_ids.py --prepost; python3 scripts/check_attribution.py <changed output folders>; and as relevant cfu_math_validate.py / cfu_gensci_check.py / scripts/prepost_check.py --version v2 --unit-id <id> / scripts/prepost_check_maths.py --unit-id <id>; validate_quiz.py on changed quizzes.
5. Final message (under 700 words): items applied / already in text / kept as is / not applied (ids); files changed (lists); outputs rebuilt; docx needing PDF conversion; quiz/CFU/pre-post changes; needed MANIFEST/placement-plan changes; anything that changes CFU counts, pre/post item letters or keys (the re-letter pass reads them); check results; open questions.
