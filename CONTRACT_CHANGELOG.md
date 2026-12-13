# Contract changelog — `ares-contract.schema.json`

**This is the one place that lists every change to the partner data contract
(`*_data.json`).** Newest first. Every entry says what changed, exactly where
in this repo, what it looks like before and after, and what the partner (the
Lesson3 editor/ingest) has to change. If a change is not here, it was not made
to the contract. Add an entry here in the same commit as any schema change.

Each revision has an id (R0, R1, ...) and a `schemaVersion` (R0 = `1.0.0`, R1 = `1.1.0`). The schema's `enum` accepts
only the current version.

---

## Data note (no revision) — 2026-12-12 — Biology and Physics Grade 10 `substrand_id` values match KICD

No schema change; `schemaVersion` stays 1.2.0; every `unitId` and `lessonId` is unchanged; no lesson added,
removed or renumbered. Source: KICD Grade 10 Biology and Physics curricula, "Summary of Strands and Sub Strands" (printed p. xii).
P0 brief 20261213T000229Z-P1 (Mark's decision 2026-12-12).

| unitId | Sub-strand | `substrand_id` | Folder |
|---|---|---|---|
| ARES-U-AMR2VCEA | Biology: Chemicals of Life | 1.2 → 1.4 | `Biology/SS1.2_Chemicals_of_Life` → `Biology/SS1.4_Chemicals_of_Life` |
| ARES-U-B8G4F4X9 | Physics: Pressure | 1.1 → 1.2 | `SS1.1_Pressure` → `SS1.2_Pressure` |
| ARES-U-TSC48A4C | Physics: Mechanical Properties of Materials | 1.2 → 1.3 | `SS1.2_…` → `SS1.3_…` |
| ARES-U-0YH16NKS | Physics: Temperature and Thermal Expansion | 1.3 → 1.4 | `SS1.3_…` → `SS1.4_…` |
| ARES-U-HRG76MSH | Physics: Energy, Work, Power and Machines | 1.4 → 1.6 | `SS1.4_…` → `SS1.6_…` |
| ARES-U-AG5643JF | Physics: Radioactivity and Stability of Isotopes | 3.1 → 2.2 | `SS3.1_…` → `SS2.2_…` |
| ARES-U-P3KAEX37 | Physics: Electrostatics | 3.4 → 3.1 | `SS3.4_Electrostatics` → `SS3.1_Electrostatics` |

Also in `_data.json` for Pressure only: the printed labels `subtitleDoc`, `UNIT.substrand`, each lesson's `substrand`
and the FE `subStrand` change "Sub-Strand 1.1" → "Sub-Strand 1.2"; for Temperature only, `subtitleDoc` "Sub-Strand 1.3" → "1.4"
(all other units already printed the KICD number). Quick Check file stems follow (`_G10_SS<new>_`); file prefixes do not change.
**Partner:** key on `unitId`/`lessonId`, never on the number or path; a release with these files uploads as an update.

---

## No change (record only) — 2026-12-12 — teacher line + shorter Production & Layout (Mark)

No schema change; `schemaVersion` stays 1.2.0; no `*_data.json` touched. `config/attribution.yaml`: new
full-block item "Teacher Involvement: Designed with, reviewed, and validated by Kenyan teachers." directly
after "Content & Pedagogy"; "Production & Layout" now Mark's wording (the sentence "Lessons drafted and
compiled by ARES Education (with AI assistance)." removed; URL still printed); the short line
(`lesson_footer`) gains the teacher sentence. `slide_footer` and the pre/post / Teacher Guide footer
unchanged. Applied in place to the docx/pptx/html/PDF outputs only (`scripts/patch_attribution_2026_12.py`,
P0 brief 20261212T181530Z-P1). **Partner:** nothing to do.

---

## No change (record only) — 2026-12-12 — short attribution line: links inside the names (Mark)

No schema change; `schemaVersion` stays 1.2.0; no `*_data.json` touched. The short attribution line
(`lesson_footer` in `config/attribution.yaml`) no longer prints URLs: "SeaVuria", "ARES Education" and
"CC BY-NC 4.0" (first mention of each) are the hyperlinks. The full attribution block at the top of each
document still prints all three URLs. Applied in place to the docx/pptx/html/PDF outputs only
(`scripts/patch_attribution_2026_12.py`, P0 brief 20261212T180039Z-P1). **Partner:** nothing to do.

---

## Data note (no revision) — 2026-12-12 — resource `source` label "Seavuria" → "SeaVuria" (Mark: correct spelling)

No schema change; `schemaVersion` stays 1.2.0; no ID, lesson or link changed. In 18 `*_data.json` under
`data/outputs/v2` (Bio, Chem, Phys, GS 2.4, Grade 11 Bio), 202 `resourceLinks.*.source` values changed from
`"Seavuria"` to `"SeaVuria"`. `direct_url` / `search_url` keep the real ARES folder name
(`http://ares.local/modules/Seavuria/...`), so every link is unchanged. Code: `src/ares_recommender.py`
(`display_source`) and `generators/aresResources.js` (the "Source:" credit) now print "SeaVuria".
Attribution text is not part of the JSON (it comes from `config/attribution.yaml` at render time).
**Partner:** nothing to do, unless something matches on the exact source string `Seavuria`.

---

## Data note (no revision) — 2026-12-11 — Chemistry Grade 10 `substrand_id` values match KICD (issue #28)

No schema change; `schemaVersion` stays 1.2.0; every `unitId` and `lessonId` is unchanged; no lesson added,
removed or renumbered. Lesson3 confirmed on #28 (2026-12-11) that it places everything by `unitId`/`lessonId`.

| unitId | Sub-strand | `substrand_id` | Folder |
|---|---|---|---|
| ARES-U-WMXG5N1H | Acids and Bases | 3.1 → 2.1 | `SS3.1_Acids_and_Bases` → `SS2.1_Acids_and_Bases` |
| ARES-U-4JK52F6R | Introduction to Salts | 2.1 → 2.2 | `SS2.1_Introduction_to_Salts` → `SS2.2_Introduction_to_Salts` |

Quick Check file stems follow (`_G10_SS2.1_`, `_G10_SS2.2_`); file prefixes do not change. Commit `110b04fd`.
**Partner:** key on `unitId`/`lessonId`, never on the number or path; a release with these files uploads as an update.

---

## R2 — 2026-12-04 — permanent unit and lesson IDs; `schemaVersion` 1.2.0 (proposed by Lesson3, issue 23; agreed by Mark)

**Why:** identity was derived from `subject, grade, substrand id, lesson number`. Every renumbering (Maths 3.1,
Core Maths, Biology 1.1 to 1.3, the 514-lesson replacement) forced the projects to agree by hand what an old ID
meant. A permanent ID stored inside the lesson file survives renumbering, copying and offline use.

### What changed in the contract

**Two new required string fields; nothing renamed, removed or retyped.** `schemaVersion` is now `1.2.0`
(the schema's enum accepts only that).

| Where | Field | Format |
|---|---|---|
| `META` | `unitId` | `ARES-U-` + 8 characters from `0123456789ABCDEFGHJKMNPQRSTVWXYZ` |
| each `LESSONS[]` entry | `lessonId` | `ARES-L-` + 8 characters from the same set |

The characters are random and carry no meaning, so nobody ever has to change them. An ID is minted once, never
changed and never reused; a retired ID stays in the ledger.

Rules when lessons change (each change-notice also names the IDs):
- **Renumber / reorder:** the lesson keeps its `lessonId`.
- **Split:** the main part keeps the ID; the new parts get new IDs.
- **Merge:** the surviving lesson keeps its ID; the other is retired (`node scripts/ids.js retire <id> --reason ... --into <id>`).
- **Regeneration of a unit:** `unitId` carries over automatically; lesson IDs are carried over only by an explicit
  `node scripts/ids.js assign <module> <n>=<lessonId>`, never by matching numbers.

### Where it lives in this repo

| What | File | Place |
|---|---|---|
| The contract | `ares-contract.schema.json` | `schemaVersion` enum; `META.unitId`, `LESSONS[].lessonId` (required, pattern) |
| The ledger of every ID ever minted (and retired) | `data/id_ledger.json` | `units`, `lessons` (status active / retired) |
| ID library and checks | `generators/lib/lesson_ids.js` | format, ledger membership, non-reuse, "a known lesson is missing" |
| The tool | `scripts/ids.js` | `mint` (missing IDs only), `assign`, `retire`, `check`, `sync-outputs`, `sync-quizzes`, `set-version`, `report` |
| Our validators | `generators/lib/lesson_contract.js` (format, also gates rendering), `scripts/validate_corpus.js` (format + ledger + corpus-wide uniqueness) | skipped when `CBE_DATA_DIR` or `CBE_ALLOW_NO_IDS` is set (revised-corpus and legacy builds) |
| Source of truth | `generators/data/*_data.js` | `META.unitId`, `LESSONS[].lessonId` are written INTO the source, so regeneration cannot drop them |
| Output | `data/outputs/**/*_data.json` | same fields (`sync-outputs`; a normal `generate.js` run produces identical IDs) |
| Quizzes (per-lesson files carry the lesson ID) | `*_quiz.json`: `meta.unitId`, `lessons[].lessonId` | `src/generate_quiz.py`, `scripts/validate_quiz.py`, `ids.js sync-quizzes` |
| Repair / generation scripts | `scripts/patch_lesson.js` (a repaired lesson keeps its ID), `src/generate_substrand.py` (keeps `unitId`, prints the mint step, writes 1.2.0) | |

### What the partner must do

Accept `schemaVersion` `1.2.0` and the two required fields; store the IDs; refuse an upload that drops or changes a
known lesson's ID (Lesson3 proposed this itself). Nothing else changes. `ares-contract.schema.json` here is the
updated copy to adopt.

### Where the data stands (2026-12-04)

- Minted 2026-12-04: 94 unit IDs and 975 lesson IDs across all 94 data modules (Grade 10: 84, Grade 11 Biology: 10).
  All 94 `_data.json` outputs and all 51 existing `_quiz.json` files were stamped; no quiz needed a skip (titles all matched).
- Not yet carrying IDs: the 43 General Science / Essential / Core Maths modules have no `_quiz.json` yet; the docx and PDF
  files do not print the ID (they gain document properties the next time they are regenerated, not before).
- Not caused by R2, noted for the partner: the 10 Grade 11 Biology `_data.json` files still lack
  `FINAL_EXPLANATION.rubric[].belowExpectations` (R1; see "Where the data stands (2026-11-09)" below), so they fail the schema until regenerated.

---

## R1 — 2026-11-09 — fourth rubric level `belowExpectations`; `schemaVersion` 1.1.0 (decided by Mark)

**Why:** Kenya's CBE scale has four levels: Exceeds, Meets, Approaches and Below
Expectations. Teachers asked for all four in the Grade 10 journals. The contract
had three. Mark decided on 2026-11-09 that the contract changes now and the
partner conforms.

### What changed in the contract

Only `FINAL_EXPLANATION.rubric[]` rows. **One new required string field.**
Nothing was renamed, removed or retyped; every other part of the contract is
unchanged.

| CBE level | JSON key | Status |
|---|---|---|
| Exceeds Expectations (4) | `excellent` | unchanged (name kept) |
| Meets Expectations (3) | `proficient` | unchanged (name kept) |
| Approaches Expectations (2) | `developing` | unchanged (name kept) |
| Below Expectations (1) | `belowExpectations` | **NEW, required** |

Before (R0):
```json
{ "criterion": "…", "excellent": "…", "proficient": "…", "developing": "…" }
```
After (R1):
```json
{ "criterion": "…", "excellent": "…", "proficient": "…", "developing": "…", "belowExpectations": "…" }
```
`additionalProperties` is still `false` on the row, so a file with the field
missing OR any other extra key is invalid. `rubric` itself is still optional
on `FINAL_EXPLANATION`; when present, every row needs all five keys.

The old keys keep their names on purpose, so the partner's change is additive
(one more field), not a migration. If the partner would rather rename the keys
to `exceeds` / `meets` / `approaches` / `below`, that is a separate R2 and Mark
must approve it.

### Where it lives in this repo (everything that was touched)

| What | File | Place |
|---|---|---|
| The contract itself | `ares-contract.schema.json` | `FINAL_EXPLANATION.rubric.items` (`required` + `properties`); also a note in the top-level `description` |
| Our validator (partner-equivalent check) | `generators/lib/lesson_contract.js` | the `FE.rubric.forEach(... need(...))` line (~165) |
| Word/PDF renderer (4 columns) | `generators/lib/build_docs.js` | rubric table, `RW3`/`RW3r` widths and header cells (~108-190) |
| Generation schema + prompt (new modules get 4 levels) | `src/generate_substrand.py` | `FE_TOOL_SCHEMA` rubric items (~638) and the "rubric" instruction line (~1129) |
| Stub/FE repair prompts | `scripts/repair_stubs.py` (`FE_SCHEMA`), `scripts/patch_batch_mode.py` | the rubric JSON examples |
| Documentation | `docs/SCHEMA.md` ("Rubric row fields"), `docs/LESSON_PLAN_FORMAT.md` | |
| The data | every `*_data.js` / `*_data.json` `FINAL_EXPLANATION.rubric[]` | revised corpus: `data/revised_2026-10_full/modules/`; Grade 11 Biology: `generators/data/` |

Not touched (legacy, not part of the live pipeline): `generators/math_*_*.js`,
`generators/biology_*.js`, `scripts/write_builders.py` and `src/reformat_*.py`.
They still print three levels; do not run them.

### Internal tooling note (not part of the contract)

`CBE_LEGACY_RUBRIC=1` (env var) makes our validator accept rubric rows with only three levels and lets the renderer
print an empty fourth cell. It exists for ONE purpose: `scripts/revise_build.py` renders the pre-revision baseline
(three levels) to produce the tracked-change Word files. It is read in `generators/lib/lesson_contract.js` and
`generators/lib/build_docs.js` and set in `scripts/revise_build.py`. It must never be set for a real release build.
The partner's validator needs nothing like it.

### Where the data stands (2026-11-09)

- Revised Grade 10 corpus (`data/revised_2026-10_full/modules`, 85 modules): every rubric row (407) has
  `belowExpectations`; `validate_corpus.js` with `CBE_DATA_DIR` on that folder passes (85 files / 728 lessons).
  Each row has a change record `<module>-r2-rub-NNN` in `change_records/`.
- Grade 11 Biology (`generators/data/g11_bio_*`, 10 modules): all 50 rubric rows have `belowExpectations`; `validate_corpus.js g11_bio` passes. Their already-rendered docx/PDF/`_data.json` under `data/outputs/v2/Grade11/` still show three levels until regenerated (not done).
- Unrevised Grade 10 in `generators/data/`: four levels too (backfill, see above).

### What the partner has to do

1. Take `ares-contract.schema.json` from this repo (the `rubric.items` block).
2. Ingest/type definitions: add `belowExpectations: string` to the rubric-row type.
3. Editor UI / export: show and edit a fourth column "Below Expectations (1)";
   round-trip the field. Existing column titles: Exceeds (4), Meets (3),
   Approaches (2), Below (1).
4. Validators and fixtures (`contract-drift`, `contract-check`, `corpus-resource-check`):
   update golden fixtures; every Grade 10 and Grade 11 export in the new
   corpus carries the field in every rubric row.
5. Existing stored lesson plans that were imported under R0 have no
   `belowExpectations`; decide whether to migrate (backfill from a re-import)
   or to tolerate the missing field on old records.

### How to check a file against R1

```bash
# our validator (revised corpus):
CBE_DATA_DIR=data/revised_2026-10_full/modules node scripts/validate_corpus.js
# raw JSON-schema check of one export (jsonschema, draft 2020-12):
python3 -c "import json,jsonschema;jsonschema.validate(json.load(open('FILE_data.json')),json.load(open('ares-contract.schema.json')))"
```

### schemaVersion 1.0.0 -> 1.1.0 (Mark, 2026-11-09): where and why

Why: a required field was added, so old files are no longer valid; the version number lets the partner (and our
validators) tell the two shapes apart. Every place that carries or defines the version was changed together:

| What | Where | Change |
|---|---|---|
| Contract | `ares-contract.schema.json`, `schemaVersion.enum` (+ description) | `["1.0.0"]` -> `["1.1.0"]` |
| All data modules | `generators/data/*_data.js` (95 files: 85 Grade 10 + 10 Grade 11 Biology) and `data/revised_2026-10_full/modules/*_data.js` (85) | `const schemaVersion = '1.1.0';` |
| Generator | `src/generate_substrand.py`, `SCHEMA_VERSION` (written into every new data file) | `'1.1.0'` |
| Legacy backfill script | `scripts/backfill_contract.js`, `SCHEMA_VERSION` | `'1.1.0'` (it only stamps the version, it does not add rubric fields) |
| Docs | `docs/SCHEMA.md` (version line and field table) | 1.1.0 |
| NOT changed | `data/revised_2026-10_full/baseline/` (the pre-revision snapshot used for tracked changes: stays R0/1.0.0 on purpose) | |
| NOT changed | `quizSchemaVersion` (separate quiz file contract, unaffected) | |
| NOT regenerated | the already rendered `data/outputs/v2/**/_data.json`, `*.docx`, PDFs, index | still R0 (version 1.0.0, three rubric levels) until regenerated at promotion; the partner's `run_lesson3_checks.sh` reads these exports, so it will report R0 files until then |

`main` rubric backfill (also Mark, 2026-11-09 'update to 4 levels as needed'): the 85 unrevised Grade 10 modules in
`generators/data/` got `belowExpectations` too, so `node scripts/validate_corpus.js` passes on `main` (95 files / 806
lessons). 385 of the 408 rows reuse the descriptor written for the same criterion in the revised corpus (label
'Below Expectations:' removed because these modules' other levels carry no label); 23 rows whose criterion differs
were drafted. Script: `scripts/round2/backfill_main_rubric.py`. These texts disappear at promotion, when the revised
modules replace these files.

### Open items for R1

- Descriptors for the new level are model-drafted: teachers should review them like the other Round 2 changes.
- Promotion of the revised corpus, regeneration of outputs (Grade 10 and the held Grade 11 Biology) and the Drive sync are
  not done.

---

## R0 — 2026-09-29 — baseline

`schemaVersion` `1.0.0`, three rubric levels. `resourceLinks` map per lesson;
see `PARTNER_CONTRACT_NOTES.md` for what changed in the values (not the shape)
on 2026-09-29/30.
