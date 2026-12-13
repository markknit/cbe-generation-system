# Estimate: building Biology 1.1, Biology 1.2 and Physics 1.1 (2026-12-12)

P0 brief 20261213T002501Z-P1, Part C. Read only: nothing built, no model calls. KICD numbers as in `data/bio_phys_renumber_2026-12-12.md`.
The evidence (with file:line citations) is in the appendix below; it was gathered by a read-only subagent and the key points checked by P1.

## 1. How new sub-strand lesson plans are made today

Two routes exist; **no decision names one for these three units** (STATUS.md calls them "separate projects").

| | A. Claude API pipeline | B. Codex/ChatGPT authoring |
|---|---|---|
| Tool | `src/generate_substrand.py --batch` (fact sheet, lessons, consistency pass, FE loop, link gate), then `generators/generate.js`, `src/generate_quiz.py`, PDFs | Codex session writes the modules; `scripts/curriculum_pipeline.py` / `scripts/curriculum/` render and check (calls no model) |
| Model | `claude-sonnet-5-5` (Mark's minimum, 2026-09-30) | OpenAI Codex (ChatGPT subscription) |
| Paid how | **Paid API**, logged in `logs/api_cost_log.md` | **Subscription/session usage**, no billed API; money cost not measured; guard `config/codex_usage_guard.json` (stop at 2% weekly) |
| Used for | All Bio/Chem/Phys/Maths units (first 2026-06-29, last regenerated 2026-10-04/05) | 43 GS/EM/Core units, 2026-11-12 to 11-15, promoted 2026-11-29 (most recent new units) |
| Output format | Same as existing Bio/Phys units (40/80-min lessons, 3 docx + data.json + quizzes) | 40-min lessons, 9 document types (different from existing Bio/Phys) |

Pre/post assessments and CFUs are written by P1 in Claude Code sessions (session usage, no API), after the lesson plans exist
(Mark, 2026-12-04: skip units with no lesson sequence).

**Recommendation:** route A, so the three units match the rest of Biology and Physics — after the template fix in section 4.

## 2. Inputs

| Unit | KICD lessons | KICD text | SeaVuria SoW template |
|---|---|---|---|
| Bio 1.1 Introduction to Biology | 6 | `g10_biology_kicd_layout.txt` PDF pp.17–20, L373–440 | **None** |
| Bio 1.2 Specimen Collection and Preservation | 14 | same file, PDF pp.20–24, L441–533 | **None** |
| Phys 1.1 Introduction to Physics | 7 | `g10_physics_kicd_layout.txt` PDF pp.17–20, L359–418 | **None** |

None of the 35 SoW files in `data/raw/CBE LESSON TEMPLATES/` (nor `v2_owner_inventory/`, nor `data/CBE Grade10 Templates.zip`) covers these.
Precedent for curriculum-only builds: Bio 1.3 Cell Structure, all 43 GS/EM/Core units. `SUBSTRAND_NAMES[10]` already has the three names
(`133c1191`); `LESSON_COUNTS` has Bio 6 and 14, Physics none (would need `--lessons 7` or similar).

## 3. Cost and time per sub-strand (from real logs)

| Step | Basis (cited in appendix) | Per sub-strand | All three (27 KICD lessons) |
|---|---|---|---|
| Lesson plans, API batch generation | 10 science units 2026-10-04/05: $6.89 for 93 lessons = $0.074/lesson, $0.48–0.89/unit | $0.45–1.05 | ~$2 |
| Audit/fix to a clean module (Opus audit + FE check + repair) | API pilot 2026-11: $1.53–1.74 generation+audit; $2.5–3.0 to clean | $2.5–3.0 | ~$7.5–9 |
| Repair contingency | WORKFLOW.md: +15–20% (live calls, 2× price) | | ~+$1.5 |
| Quick Check quizzes | `logs/quiz_generation/usage.jsonl`: $0.026/lesson batch | ~$0.15–0.35 | ~$0.7 |
| **API total** | | | **~$10–12** (cap of $15 suggested) |
| API wall time | Batches of 6–13 units took 34–49 min (2026-06-29); collect 1–2 min/unit | under 1 h | under 1 h |
| P1 session: render, link gate, ids ledger minting, validate_corpus, PDFs, index, STATUS | gates run in ~1 s each; render/PDF not timed | ~20–30 min | ~1–1.5 h |
| Teacher-facing review read (P1, before pre/post) | INFERRED from earlier rounds | ~30 min | ~1.5 h |
| Pre/post + CFUs (P1 session, no API) | EM/GS pilot ~15–30 min/unit with new builders; 6–7 min/unit with reused engines; science sets 2026-12-05 hit the 5-hour limit with 18 in parallel | 20–30 min | ~1–1.5 h |
| P1-side checks for pre/post + CFUs (prepost_check, check_cfu_ids, attribution, placement plan) | ~1 s per checker | ~10 min | ~30 min |

Overall: about **$10–12 of API spend** and **one P1 working session (~4–6 hours of session time over 1–2 days)**, plus Mark/teacher review time,
not counted. Route B instead would cost $0 billed but uses the weekly Codex allowance (40 units took it to 2%), and gives a different format.
Not counted here: P2 decks and P3 work.

## 4. What must happen before a build (blockers)

1. **Template lookup would load the wrong units (checked by P1).** `find_v2_templates()` (`src/generate_substrand.py:1680`) globs
   `v2_owner_inventory/<Subject>/SS<id>_*`, and those folders still carry the old numbers: `Biology/SS1.1_Cell_Structure`,
   `Biology/SS1.2_Chemicals_of_Life`, `Physics/SS1.1_Pressure`. A run with `--substrand 1.1`/`1.2` would silently use Cell Structure,
   Chemicals of Life and Pressure templates (lesson, FE and Summary Table; `--template` replaces only the lesson one). Fix: rename the
   inventory folders to the KICD numbers (or key the lookup by name) before any API build.
2. **Module keys** — `bio_1_2` and `phys_1_1` are taken; P0 to choose (suggested `bio_1_1`, `bio_specimen`, `phys_intro`).
3. **Spending approval** — Mark's go-ahead and cap for the API spend (Sonnet 5.5 minimum).
4. **Route choice** (A or B) and lesson length (KICD 40-min lessons, or our usual mix of 80-min doubles).

---

## Appendix: evidence

Gathered read-only on 2026-12-12 in /home/markk/ares/cbe-generation-system. No edits, no model calls. The only commands run were read-only validators, to time them. Anything marked **INFERRED** was worked out, not read.

### 1. The two pipelines, which was used last, and whether a route has been chosen

**(a) Claude API pipeline (`src/generate_substrand.py`)**
- It defaults to `MODEL = os.environ.get('CLAUDE_MODEL', 'claude-sonnet-5-5')` (src/generate_substrand.py:46). Mark's minimum is Sonnet 5.5 for every API call (WORKFLOW.md:520-523; CLAUDE.md "Model").
- Steps: fact sheet, then lessons, then a consistency pass, then an FE check loop, then the link gate, logged per run (logs/regen15_2026-10-04.log). After that come `generate.js`, quizzes (`src/generate_quiz.py`) and PDFs (CLAUDE.md Quick Start).
- All Bio, Chem and Phys units were first generated by this route on 2026-06-29, as batch runs (dashboards/run_state.json).
- The science units were last regenerated by this route on 2026-10-04 and 2026-10-05 (logs/api_cost_log.md:23-49; STATUS.md:2143-2165; commits `e15b7762` and `f2a6c5de`).
- The last API generation of any kind was the GS/EM/Core pilot on 2026-11-12 (api_cost_log.md:50-52; data/pilot_2026-11/PILOT_STATUS.md).
- That API pilot is on hold. Mark chose the OpenAI-only evaluation as the next approach (PILOT_STATUS.md:3-5; STATUS.md:124).

**(b) Codex/ChatGPT "OpenAI-only" route (`scripts/curriculum_pipeline.py`, `scripts/curriculum/`)**
- The pipeline script itself calls no model: "No model endpoint is called" (scripts/curriculum_pipeline.py:2-5). The authoring is done in a Codex session.
- Each unit produces 9 document types: CompactTeacherGuide, StudentMaterials, MaterialsTeacherKey, AssessmentMaterials, and so on (curriculum_pipeline.py SUFFIXES; codex_pilot README:15).
- Every lesson in this route is 40 minutes (STATUS.md:2496; EM_GS_PILOT note line 48).
- This is the most recent route used for new units. The 3-unit pilot ran on 2026-11-12 (codex_pilot_2026-11/README.md:3-7). The expansion of 40 units / 483 lessons ran 2026-11-13 to 2026-11-15. All 43 units were promoted on 2026-11-29 (FINAL_CURRICULUM_STATUS.md:3; STATUS.md:123, 2826).
- Mark's authorisation was for the GS/EM/Core scope: "all remaining generation" on 2026-11-13 (BATCH_04_STATUS.md:3; STATUS.md:2567).
- Usage guard: stop at 2% of the weekly allowance (config/codex_usage_guard.json:2). Mark lowered it from 10% on 2026-11-14 (STATUS.md:2620).

**Has anyone chosen a route for new science units?** No decision found.
- STATUS.md:2940 lists "unwritten Bio 1.1, Bio Specimen Collection, Physics 1.1 (separate projects)".
- data/kicd_lesson_count_check_2026-12-12.md:159 leaves the question open.
- No STATUS, WORKFLOW or decision file names a route for them (searched STATUS.md for codex + route/science/decide).

### 2. Cost

**API route, measured, Sonnet 5.5**
- Per-run rows are in logs/api_cost_log.md.
- Some outputs appear twice: phys_2_1 (lines 23, 34), bio_1_2 (25, 36), math_2_1 (24, 35) and g11_bio_2_2 (13, 33).
- These are **not duplicate records**. They are two separate regeneration rounds on 2026-10-04 (STATUS.md:2143-2160). For a per-unit figure I used the latest row per output.

| Unit | $ (row) | Lessons at `f2a6c5de` | $/lesson |
|---|---|---|---|
| bio_1_2 | 0.5443 (36) | 6 | 0.091 |
| chem_1_1 | 0.8290 (30) | 10 | 0.083 |
| chem_1_3 | 0.7770 (31) | 10 | 0.078 |
| chem_3_1 | 0.7877 (32) | 10 | 0.079 |
| phys_1_1 | 0.5525 (47) | 9 | 0.061 |
| phys_1_4 | 0.4811 (28) | 8 | 0.060 |
| phys_2_1 | 0.8029 (34) | 12 | 0.067 |
| phys_3_2 | 0.8942 (48) | 12 | 0.075 |
| phys_3_3 | 0.5486 (29) | 7 | 0.078 |
| phys_3_4 | 0.6746 (49) | 9 | 0.075 |
| **Total** | **$6.89** | **93** | **mean $0.074** |

- Per unit this is $0.48 to $0.89, mean $0.69.
- Lesson counts come from `git show f2a6c5de:generators/data/<m>_data.js`. That they are the counts each run actually produced is **INFERRED**.
- STATUS gives round totals: a batch of 15 cost $10.75, a wave of 8 cost $6.05, and one round cost about $19 including FE, quizzes and judges (STATUS.md:2157, 2163).
- Older figure: about $0.35 per 8-lesson sub-strand on Sonnet 4.6 without thinking (WORKFLOW.md:525-528). The 2026-06-29 full run was 384 lessons for about $16.78 (dashboards/run.log).
- The audit/fix rounds roughly double to triple the cost:
  - Round 2 audits added $3.50-4 per module (PILOT_STATUS.md:8).
  - The pilot measured $1.53-1.74 per module for generation plus one Opus audit and an FE check, and estimated $2.5-3.0 per module to reach a clean module (PILOT_STATUS.md:24, 63).
- Repair contingency: plan for 15-20% on top, using live calls at 2x price (WORKFLOW.md:532-543).

**Quizzes, measured**
- From logs/quiz_generation/usage.jsonl (790 calls, all Sonnet 5.5 except 12 Opus):
  - Batch: 735 lessons, about $19.41, **about $0.026 per lesson**.
  - Live: 55 lessons, about $3.01, about $0.055 per lesson.
- I priced the tokens at WORKFLOW.md:517-519 rates (Opus calls priced at Sonnet sync rates, so the live total is slightly low).
- The earlier estimate was "701 lessons, est. ~$21" (STATUS.md:156, 1815).

**Codex route**
- No billed API spend. Subscription usage is unmeasured in money (codex_pilot README:7; REPORT.md:68-72).
- The 40-unit run drew the weekly allowance down to 2% (BATCH_07_STATUS.md:9).

**Pre/post and CFUs**
- No API spend. They are written in Claude Code sessions (EM_GS_PILOT_2026-12-11.md:42, 122; STATUS.md:2984).

### 3. Time

**API route**
- Batch submit to complete, 2026-06-29 (dashboards/run_state.json):

| Subject batch | Sub-strands | Minutes |
|---|---|---|
| Biology | 8 | 42 |
| Chemistry | 6 | 34 |
| Physics | 11 | 49 |
| Maths | 13 | 41 |
| Smoke test | 4 | 24 |

- On 2026-10-04 the batch of 15 collected between 20:39 and 20:58, about 1-2 minutes per unit after the batch ended (api_cost_log.md:27-41).
- The pilot's sync runs finished at 17:56, 18:12 and 18:21, so about 10-16 minutes per module in live mode (api_cost_log.md:50-52; **INFERRED** from the gaps between timestamps).

**Codex route**
- The 40 units / 483 lessons took about 2.5 days, 2026-11-13 to 2026-11-15, including independent reviews (BATCH_01..07_STATUS.md; FINAL_CURRICULUM_STATUS.md).
- One checkpoint gap shows 92 lessons written in 44 minutes with parallel agents: 171 lessons at 03:46 UTC, 263 at 04:30 (BATCH_05_STATUS.md).

**Quiz batches**
- logs/quiz_generation/batches.json records only submit times, not collect times, so wall time cannot be measured from it.

### 4. Pre/post assessments and CFUs

- **How they are made:** written by P1 in Claude Code sessions, using subagents, with per-unit builders such as `source/prepost_v2_<module>.py` and `source/cfu_<module>.py`.
- **Science pre/post:** the 2026-12-05 batch launched 18 agents and was stopped by the 5-hour usage limit. 14 sets passed the checker, 2 failed and 5 were not built (STATUS.md:3018-3026). Finished on the evening of 12-05 (STATUS.md:3029-3037, 3074-3080).
- **Chem 1.1 restore (2026-12-12):** rebuilt from existing sources, 7 BUILD + 2 RESERVE CFUs (STATUS.md:5-10).
- **EM/GS pilot:** about 15 minutes for gensci_1_2 pre/post + CFUs + review; the estimate was 20-30 minutes per unit (EM_GS_PILOT_2026-12-11.md:43).
- **EM/GS batch 1:** 5 units in about 35 minutes (14:22 to about 14:57 PST), about 6-7 minutes per unit, $0, review subagent used about 162k tokens (EM_GS_PILOT:122; STATUS.md:3394-3401). This speed relied on engines that can be reused.
- **Rules a new unit's set must follow:** each CFU must stay below 0.80 similarity to the pre/post booklet; one CFU per 40-minute lesson; no CFU after a scored CER (STATUS.md:3259-3262, 5-10).
- **Precedent for unbuilt units:** Mark said on 2026-12-04 to skip units that have no lesson sequence, naming Bio 1.2 Specimen Collection and Preservation (STATUS.md:2984). So pre/post and CFUs can only follow the lesson plans.

### 5. P1-side checks per unit (all exist)

| Check | Size | What I found |
|---|---|---|
| scripts/validate_corpus.js | 5,036 B | Timed today: 0.17 s, PASS |
| scripts/check_resource_links.py | 11,549 B | Timed today: 1.1 s. It fails 2 rows on the existing Grade 11 Bio 3.3 `belowExpectations` problem, which is not new |
| scripts/ids.js check | 16,661 B | Timed today: 0.17 s, 0 errors |
| data/id_ledger.json | 277 KB | Minting is done through ids.js; the `sync` subcommands are in STATUS.md:2954-2963 |
| scripts/check_cfu_ids.py --prepost | 2,106 B | Timed today: 0.19 s, PASS |
| scripts/prepost_check.py | 9,863 B | Science; GS uses `--lines 17-18` |
| scripts/prepost_check_maths.py | 28,851 B | Maths |
| scripts/check_attribution.py | 10,428 B | Run over 4,124 files, 0 FAIL (STATUS.md:17) |
| scripts/run_lesson3_checks.sh | 5,440 B | Partner checks; need the Lesson3 checkout and Node 24. Log at logs/lesson3_checks.log, last run 2026-11-23 |
| src/lesson_consistency.py | 14,136 B | Drift check inside the generator |
| scripts/review_lesson_consistency.py | 6,368 B | Running it on all 95 units cost $6.39 (STATUS.md:2127) |
| scripts/rebuild_consistency.py | 10,059 B | Clears `needs_review` FE flags |
| scripts/validate_quiz.py | 15,695 B | Quiz checks |

- No recorded runtimes were found for the slower checks (lesson3 suite, PDFs).

### 6. Inputs for the 3 new units

**KICD text** (`data/raw/curriculum_text/`, pdftotext layout with page markers)
- Biology summary table: PDF p.16, lines 338-340 (1.1 = 6 lessons, 1.2 = 14).
- **Bio 1.1:** PDF pp.17-20, lines 373-440. Table header at line 373, outcomes at 377, competencies/values on p.19, PCIs at lines 431-436.
- **Bio 1.2:** PDF pp.20-24, lines 441-533. Header at line 441, body at 447, PCIs on p.24 at lines 527-531.
- Physics summary table: PDF p.16, line 325 (1.1 = 7).
- **Phys 1.1:** PDF pp.17-20, lines 359-418. Outcomes a-f at lines 364-391, competencies, values and PCIs at lines 397-413.
- `SUBSTRAND_NAMES[10]` has all three names. They were added in commit `133c1191` (src/generate_substrand.py:1374-1375, 1395).
- `LESSON_COUNTS[10]['biology']` gives 1.1 = 6 and 1.2 = 14 (lines 1603-1606). Physics has no entry, so the count would be probed from the template or curriculum, or set with `--lessons`.
- Curriculum source: Bio and Phys use `CURRICULUM_PDF_MAP` PDFs (lines 1561-1566), not `CURRICULUM_TEXT_MAP`. They are sliced by `slice_curriculum_text`/`extract_curriculum_pdf` (lines 138-176).

**SeaVuria templates**
- None of the 35 top-level SoW files covers Introduction to Biology, Specimen Collection and Preservation, or Introduction to Physics (find + grep, and the same in `data/CBE Grade10 Templates.zip`).
- The closest siblings are Chemistry 1.1 Introduction to Chemistry (v2_owner_inventory/Chemistry/SS1.1_Introduction_to_Chemistry) and Phys 3.3/4.2 "Introduction to ..." templates (**INFERRED** to be usable as structural analogues only).
- Earlier units built from the curriculum alone:
  - Bio SS1.3 Cell Biology: its inventory folder holds only a pptx (memory note; directory listing).
  - All 43 GS/EM/Core units, authored from the KICD PDFs.

### 7. Blockers

- **Template lookup would pick the wrong unit's templates (high risk).**
  - `find_v2_templates()` globs `v2_owner_inventory/<Subject>/SS<id>_*` (src/generate_substrand.py:1680-1715).
  - The inventory folders still use the OLD numbers: Biology/SS1.1_Cell_Structure, SS1.2_Chemicals_of_Life; Physics/SS1.1_Pressure.
  - So `--substrand 1.1` / `1.2` for biology, and `1.1` for physics, would load Cell Structure, Chemicals of Life and Pressure as the lesson, FE and ST templates. The teacher phenomenon is authoritative (STATUS.md:2156).
  - `--template` overrides only the lesson template; FE and ST still come from the lookup (lines 2193-2196).
  - **INFERRED** from the code plus the directory listing; not run. This needs a code or inventory fix before any API build.
- **Module keys.** `bio_1_2` = Chemicals of Life and `phys_1_1` = Pressure are taken. `bio_1_1` is free; it was Cell Structure until it was renamed to bio_1_3 in `357123e7` (STATUS.md:2352). The suggested keys `bio_1_1`, `bio_specimen` and `phys_intro` need P0's choice (data/bio_phys_renumber_2026-12-12.md:68-74).
- **Output folders.** v2/Biology/SS1.2_* is now free because Chemicals of Life moved to SS1.4, and Physics SS1.1_* is free (renumber doc section 4). The Grade 10 outputDir is the flat `v2/<Subject>/SS<id>_<Name>` (generate_substrand.py `_v2_output_dir`).
- **Scaling hold.** This is for P2 decks: "can start if Mark lifts the scaling hold" (STATUS.md:114, 119). I found no hold on lesson-plan authoring itself.
- **Confirmations and budget.** Each API run needs Mark's cap and go-ahead:
  - The pilots ran under explicit caps ($10, $1.5) (PILOT_STATUS.md:3, 51).
  - CLAUDE.md requires confirmation before the first real API spend in a session.
  - The Sonnet 5.5 minimum applies.
- **Codex route checks.** Run `check_codex_usage.py` before authoring and stop at 2% (CLAUDE.md; codex_usage_guard.json).
- **Format difference (INFERRED).** The Codex route produces 40-minute lessons in 9 document types. Existing Bio and Phys units are API-format, with 75 Physics and 65 Biology lessons at 80 minutes (kicd_lesson_count_check:153). Mixing formats within one subject is a consistency question for Mark.
- **Partner contract.** Codex exports pass R1 but R0 partner ingestion fails (FINAL_CURRICULUM_STATUS.md:15). This is not specific to these units.

### Rough estimate (INFERRED, not measured)

- Lesson count: 27 KICD lessons if each is 40 minutes; fewer if 80-minute doubles are used.
- API generation: about 27 × $0.074 ≈ **$2**.
- With pilot-style audit/fix: about 3 × $2.5-3.0 ≈ **$7.5-9**.
- Quizzes: about 27 × $0.026 ≈ **$0.7**.
- Add 15-20% contingency.
- Batch wall time: under 1 hour.
- Pre/post + CFUs: about 20-30 minutes per unit of P1 session time with new builders (pilot rate), or 6-7 minutes with reusable engines.
