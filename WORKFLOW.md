# Operational Workflow Guide

---

## Step 0 — Verify live state before any task touching git, paths, or sync

Run this block in the working folder you're about to use, and compare the
output with the **Environment Reference** table at the bottom of this file.
If anything doesn't match, fix the table (or the code) **now**, before doing
the task, and log it in STATUS.md's Known Issues. Don't defer it.

```bash
pwd                                             # which worktree am I in?
git branch --show-current                       # main folder: must be `main`; P2 worktree: per-run P2 branch (see `git worktree list`)
git log --oneline -3
git status
git fetch --quiet && git status -sb             # ahead/behind origin
git rev-list --count HEAD..main                 # P2 worktree only: main commits not yet merged
grep -h "outputDir" generators/data/*.js | sort -u
ls data/ares_index/ares_content.db              # resource DB present (a symlink in the worktree)
which soffice                                   # LibreOffice for PDF builds
```

Other documents point here rather than restating these values. The /restart
skill runs this block automatically.

---

## Standard Workflow: Generating a New Subject/Sub-Strand

### Codex weekly usage and clean handoff (Mark, 2026-11-12)

The machine-readable policy is `config/codex_usage_guard.json`. Run
`python3 scripts/check_codex_usage.py` before each module and reviewer batch,
after each completed unit, and at least every five minutes during active long
work (also between lesson writes when practical). Read the actual weekly
window by duration, including accounts where it is the primary window.
These are explicit active-work checks, not an installed background watcher.

- Exit 0: a fresh reading is above the configured threshold, with no pending
  pause. Continue the already authorized work.
- Exit 10: the weekly allowance is at/below the threshold or an earlier pause
  is still pending. Start no new lessons, modules, reviewer batches or optional
  work. Reach the next small clean boundary: save the current atomic edit or
  checkpoint unfinished work; do not finish a large module merely to call it
  clean. Ask running reviewers to save their work and stop at a clean boundary.
- Then apply `.claude/skills/update/SKILL.md` directly (the `/update` workflow;
  a literal UI slash-command submission is unnecessary). Reconcile the active
  status row; record completed/pending work, filenames, reviewer states,
  validation results and blockers; write the exact next action and reproducible
  commands in the active handoff. Commit locally, report paused, and end the
  turn. No push/publication is added by this policy.
- Exit 20: the meter is unavailable or invalid; do not treat missing telemetry
  as unlimited quota. Save work and obtain a verified reading before launching
  more authoring/reviewers.

The account-specific snapshot and pause latch are gitignored under
`data/codex_usage_guard/`. No credentials are read or printed by the helper;
the normal Codex account interface supplies percentages and reset times.
The helper performs no model turn and no paid API generation. The agent is
responsible for the semantic clean boundary and `/update`, rather than a
background script committing concurrently edited files.

**Takeover:** the next user opens this same checkout (or an explicitly shared
copy of its checkpoint), uses their own authorized sign-in, and runs `/restart`.
Use `python3 scripts/check_codex_usage.py --read-only` during that verification.
`/restart` alone never starts generation. After an explicit resume instruction,
run the usage helper with `--resume`; it clears an earlier latch only if a fresh
weekly reading is above the threshold. Do not share credentials or switch
accounts automatically. Save incrementally because interruptions can occur
between checks. If the next user uses another machine, the local commit and
handoff must first be transferred through a separately authorized sync.

### Step 1 — Environment setup

**Isolated OpenAI-only expansion (2026-11-12):** General Science, Essential
Mathematics and Core Mathematics use the canonical-JSON workflow in
`data/curriculum_expansion_2026-11/README.md`, with policy in
`config/curriculum_expansion_plan.json`. Its preparation report and root
`HANDOFF_remaining_curricula_2026-11-12.md` define the next three-unit trial
and source blockers. Do not send this route through the separately billed
API submission steps below. Content review precedes standard rendering;
the reviewed pilot and production modules remain separate. Complete the
trial checkpoint before scaling. The weekly usage policy above applies.

```bash
cd /home/markk/ares/cbe-generation-system
source venv/bin/activate
```

### Step 2 — Submit batch (required beyond pilot-scale)

**Rule, not a preference (added 2026-07-30):** `--batch` is the default for
anything past a 1-3 sub-strand pilot/spot-check. `--run` (live/sync mode) is
2x the per-token price of batch mode and is reserved for those small pilot
runs only. A session resuming or extending prior generation work should not
silently continue in `--run` mode for bulk work just because that's how the
interrupted session happened to be running — check which mode is appropriate
for the actual remaining scope before continuing.

```bash
# Single sub-strand
python3 src/generate_substrand.py \
  --subject chemistry \
  --substrand 1.4 \
  --output chem_1_4 \
  --lessons 8 \
  --batch

# Multiple sub-strands — submit all, then collect later
for ss in 1.2 1.3 1.4 1.5 2.1 2.2; do
  python3 src/generate_substrand.py \
    --subject chemistry \
    --substrand $ss \
    --output chem_${ss//./_} \
    --lessons 8 \
    --batch
done
```

Each submission takes ~30 seconds (UNIT generation only). Batch results arrive within 24 hours, typically under 1 hour.

### Step 3 — Collect results
```bash
# Wait for first batch, then collect remainder (likely already done)
python3 src/generate_substrand.py --collect chem_1_2 --wait --run
python3 src/generate_substrand.py --collect chem_1_3 --run
python3 src/generate_substrand.py --collect chem_1_4 --run
# ... etc.
```

### Step 4 — Check for stubs
```bash
# Create the check script (if not in /tmp/)
cat > /tmp/check_data.js << 'EOF'
var names = ['chem_1_2','chem_1_3','chem_1_4','chem_1_5','chem_2_1','chem_2_2'];
names.forEach(function(name) {
  try {
    var d = require('/home/markk/ares/cbe-generation-system/generators/data/' + name + '_data.js');
    var stubs = d.LESSONS.filter(function(l) { return !l.overview || l.overview.length < 50; });
    var hasFE = d.FINAL_EXPLANATION && d.FINAL_EXPLANATION.sections && d.FINAL_EXPLANATION.sections.length > 0;
    var hasST = d.SUMMARY_TABLE && d.SUMMARY_TABLE.lessons && d.SUMMARY_TABLE.lessons.length > 0;
    var stubNums = stubs.map(function(l){ return l.number; }).join(',');
    console.log(name + ': ' + (d.LESSONS.length - stubs.length) + '/' + d.LESSONS.length + ' lessons OK' +
      (stubs.length ? ' | STUBS: ' + stubNums : '') +
      (hasFE ? '' : ' | NO FE') +
      (hasST ? '' : ' | NO ST'));
  } catch(e) { console.log(name + ': ERROR - ' + e.message); }
});
EOF

node /tmp/check_data.js
```

### Step 5 — Repair stubs (if any)

**For stub lessons:**
```bash
# The JSON was saved to /tmp/ during collect
node scripts/patch_lesson.js chem_1_4 3 /tmp/chem_1_4_lesson3.json

# If /tmp/ file was lost, regenerate it via repair_stubs.py
# Edit the REPAIRS dict in scripts/repair_stubs.py first, then:
python3 scripts/repair_stubs.py
```

**For missing Final Explanation:**
```bash
node scripts/patch_fe.js chem_1_4 /tmp/chem_1_4_fe.json
```

**If /tmp/ files are lost and you need to regenerate:**
- Edit `REPAIRS` in `scripts/repair_stubs.py` with the correct stubs
- Run `python3 scripts/repair_stubs.py` — it regenerates and saves to /tmp/
- Then apply with `patch_lesson.js` / `patch_fe.js`

### Step 6 — Regenerate docx

> **`ARES_HOST` — read before running either command.** `generate.js` shells out
> to `src/ares_recommender.py` to build every resource link. That module's
> default is now `ares.local`, so the plain commands below are correct. It used
> to default to `ares.edu`, and because nothing errors when the wrong host is
> baked in, a `--all` run on 2026-07-30 silently reverted the entire
> `ares.local` migration and shipped ~160 dead hyperlinks per Lesson Sequence
> until it was caught on 2026-08-02. **After any regeneration, verify the host
> before distributing** (Step 6c). Only set `ARES_HOST` explicitly when you
> deliberately want a different host, e.g. `ARES_HOST=10.42.0.1` for one box.

```bash
# Single sub-strand
node generators/generate.js chem_1_4

# All sub-strands at once
node generators/generate.js --all
```

Every sub-strand renders the attribution from `config/attribution.yaml` (never
edit the text in code) and passes through the **link gate**
(`scripts/check_resource_links.py`). The run exits non-zero on an answer key,
a wrong-subject resource, a dead Kolibri ID or a contract-shape failure. Each
sub-strand prints `Link check: PASS ... T1=0 T2=0 DEAD=0 SHAPE=0`. **Anything
else means do not distribute.** Why each link was chosen is logged in
`logs/link_matching/v2/`.

#### Cross-document consistency gate (added 2026-10-03)

`generate.js` also runs `scripts/validate_consistency.py` on every sub-strand
(`CONSISTENCY_CHECK=warn` reports without failing; diagnosis only). It fails if
the Summary Table differs from the lessons, the Final Explanation has leaked
scratch work / a malformed table / a character no lesson mentions, the student
Final Explanation contains exemplar text, a document is missing, or
`logs/final_explanation_issues/<module>.json` exists (an unresolved reviewer
finding). **Any failure means do not distribute.**

How the three documents are now made (cause: they used to be independent calls,
and the Final Explanation was requested in the same batch as the lessons so it
never saw them; see STATUS.md 2026-10-03):
* **Summary Table** is *derived* from each lesson's own title + `summaryTablePrompt`
  (no API call). After editing a lesson run
  `python3 scripts/rebuild_consistency.py --summary-tables --only <module>`
  (`patch_lesson.js` does it for the lesson it patches).
* **Final Explanation** is generated *after* the lessons, from their content, then
  reviewed by a second call (`generate_final_explanation`). Existing sub-strands:
  `python3 scripts/rebuild_consistency.py --final-explanations [--only a,b] [--dry-run]`
  (costs API money, about $0.2-0.5 per sub-strand).
  Contradictions *between lessons* are logged separately to
  `logs/lesson_conflicts/<module>.json` and do not block the Final Explanation.
* Two Final Explanation files are rendered: `*_FinalExplanation.docx` (student:
  blank answer space) and `*_FinalExplanation_TeacherKey.docx` (exemplars).
* The link gate has a new hard check, **T3**: a sub-topic qualifier in a title
  (centripetal, projectile, "speed of sound", integral...) that the lesson never
  mentions (`conflict_qualifiers` in `config/link_matching.yaml`).

#### Lesson consistency during generation (added 2026-10-04)

`generate_substrand.py` now (src/lesson_consistency.py):
1. after the UNIT, generates a **fact sheet**: the phenomenon's exact data, characters,
   outcome, conventions, and a **lesson map** (what each lesson teaches and builds on).
   Every lesson prompt carries it (batch and live). Logged to `logs/fact_sheets/<output>.json`;
   never in the partner JSON.
2. after the lessons (live run, or `--collect`), **reviews** them for contradictions with each
   other and with the fact sheet, **repairs** majors with exact find/replace edits (<= 2 rounds,
   keeps the best version), then writes the Final Explanation with the fact sheet as authority.
   Logged to `logs/lesson_drift/` and `logs/lesson_repairs/`.
Cost: about $0.12 for the fact sheet plus ~$0.2-0.6 for the check per sub-strand.
**Before bulk generation of a new grade/subject, pilot one sub-strand and have a human and the
partner's validator look at it** (Level 3 checkpoint).

Repairs done by hand / in Claude Code use `scripts/apply_edits.py MODULE edits.json`
(same exact-once rule; audit trail `logs/lesson_repairs/<module>.cc.json`).

### Step 6a — Verify resource links before distributing

(Labelled "Step 6c" before 2026-09-30, the same as the index-page step. Older
session-log entries that say "Step 6c verification grep" mean this step.)

Cheap, and it catches a whole-corpus regression that is otherwise invisible:

```bash
# Expect: many hits for ares.local, ZERO for ares.edu
grep -rlc 'ares\.local' data/outputs/v2 --include=*_data.json | wc -l
grep -rl  'ares\.edu'   data/outputs/v2 --include=*_data.json | wc -l   # must be 0

# Contract check across all data modules (94 modules / 1,004 lessons as of 2026-12-11)
node scripts/validate_corpus.js

# Partner-schema check (strict; needs jsonschema, installed in the venv)
python3 -c "import json,glob,jsonschema;s=json.load(open('ares-contract.schema.json'));b=[f for f in glob.glob('data/outputs/v2/**/*_data.json',recursive=True) if '/PDF/' not in f and list(jsonschema.Draft202012Validator(s).iter_errors(json.load(open(f))))];print(len(b),'invalid')"
```

Optional, for a fuller picture: `python3 scripts/audit_resource_links.py
--all-phases` (the handoff's audit). Its Tier 1 count is inflated by a bare
`exam` pattern that matches "worked example" titles. On 2026-09-30, all 127
Tier 1 hits were such titles, with 0 real answer keys. The link gate above is
the authoritative check.

### Step 6q — Quick Check quizzes (optional; needs API budget)

Quizzes are generated from the finished `_data.json`, so run this only after
the lesson content is final. Settings: `config/quiz_generation.yaml`. Data
format: `docs/SCHEMA.md`. **Status 2026-09-30:** 27 of 728 Grade 10 lessons
have quizzes. The remaining 701 (~$21 batch) are on hold until Mark and the
partner have reviewed those 27.

```bash
# Generate (batch = half price). Paths, or --all with --grade
python3 src/generate_quiz.py --batch --all --grade 10
python3 src/generate_quiz.py --collect --wait   # re-submit to retry failures;
                                               # lessons with a valid quiz are skipped

# Validate (also runs inside generation and rendering)
python3 scripts/validate_quiz.py

# Render every *_quiz.json -> quiz/ QuickCheck.pptx + AnswerKey.html/.docx
node generators/build_quiz.js
```

Then run Step 6b: its PDFs include the decks and answer keys.

### Step 6d — Partner (Lesson3) checks — after EVERY regeneration or renderer change

`scripts/run_lesson3_checks.sh` runs the DB-free checks from the partner's editor repo against our
output (contract drift, resourceLinks round-trip, all four documents rendered through his vendored
generator with raw-table detection, and docx fidelity vs ours for Physics 4.1, Essential Maths Indices
and Trigonometry I). Setup once: clone https://github.com/james-beep-boop/Lesson3 to `~/ares/Lesson3`,
`cd app && npm ci` (his repo pins Node 24.21.0). Details and why the DB/Docker tiers are not part of this:
`lesson3-tests.md`. If fidelity fails after a *renderer* change, the partner must re-vendor our generator
(`app/src/generator/vendor/PROVENANCE.md`): tell him the commit. Log: `logs/lesson3_checks.log`.

### Step 6b — Generate PDFs (teacher distribution copies)

`.docx` is the working/master format: it's what the partner's contract
checker validates, and it's the editable source of record. Teachers
accessing lesson plans — via the web or as a download — need a
fixed-layout, offline-friendly, annotatable format instead, which is why
this step produces PDFs as a separate distribution artifact rather than
serving `.docx` directly. Full rationale in `docs/PDF_GENERATION.md`.

```bash
node generators/generate_pdfs.js
```

This scans `data/outputs/v2/` for every `.docx` and `.pptx`: the three
sub-strand documents, plus the quiz Answer Key `.docx` and Quick Check `.pptx`
under `quiz/`. It converts each via
headless LibreOffice, and writes the PDFs into a parallel `v2/PDF/` tree
that mirrors the `Subject/SubStrand/` folder structure exactly:

```
data/outputs/v2/Biology/SS2.1_Plant_Nutrition/Biology_Plant_Nutrition_CBE_LessonSequence.docx
data/outputs/v2/PDF/Biology/SS2.1_Plant_Nutrition/Biology_Plant_Nutrition_CBE_LessonSequence.pdf
```

**Behaviour to know before running at scale:**
- Conversions run in batches (150 files per LibreOffice invocation), not
  one process per file — LibreOffice's headless startup cost is real, and
  batching avoids paying it hundreds or thousands of times over.
- A dedicated LibreOffice profile is used (`-env:UserInstallation=...`) so
  this script can never collide with a LibreOffice window opened manually
  on jhm-spark for visual QA of layout.
- **Failures are logged, not fatal.** If a file fails to convert, it's
  added to a `Failed conversions` list printed at the end and the run
  continues — a single bad `.docx` should never block the rest of a
  2,000-lesson batch. Review the failed list and re-run individually.
- Filename collisions across different sub-strand folders (same basename,
  different folder) are converted one-at-a-time as a safety fallback,
  since batch conversion assumes unique basenames within a batch.

**If you hit a syntax error immediately on the first line when creating a
new script by pasting into a heredoc** (`cat > file.js << 'EOF' ...`),
check for stray bytes before assuming the code is wrong:
```bash
head -c 20 <file> | xxd
```
Long pastes over SSH can corrupt or truncate mid-transfer. If this
happens, use the `python3` stdin method instead, which doesn't depend on
the shell recognizing a terminator line:
```bash
python3 -c "import sys; open('/tmp/out.js','w').write(sys.stdin.read())"
# paste the file body, then press Ctrl-D
```
Always verify with `node -c <file>` (syntax-check only, doesn't execute)
before running a freshly-pasted script for real.

### Step 6c — Generate the teacher-facing index page
```bash
node generators/generate_teacher_index.js
```
Scans `data/outputs/v2/PDF/` and writes `data/outputs/v2/PDF/index.html`. It
lists the three sub-strand documents only. **Quiz decks and answer keys are
not linked from the index yet**, although they are in the PDF tree and sync
to Drive. That decision is deferred until the quiz review. The page is
a single self-contained static page (no external fonts/scripts/CDN calls)
listing every subject and sub-strand with links to its PDFs. Safe to
re-run any time; it fully regenerates from whatever is currently on disk,
with no incremental state to get out of sync. Full design rationale in
`docs/PDF_GENERATION.md`. Always run this **after** Step 6b, since it
indexes whatever PDFs already exist — running it first just produces an
empty or stale page.

### Step 7 — Commit and sync
```bash
# jhm-spark
git add -A
git commit -m "Chemistry sub-strands 1.2–2.2 generated (8 lessons each)"
git push origin main

# Windows
git pull
```

### Step 8 — Sync to Google Drive (Windows)

Two separate robocopy jobs mirror `.docx` and PDF outputs to Google Drive
independently, since they serve different audiences: the `.docx` job
targets `G:\My Drive\CBE Outputs` (partner/editable master); the PDF job
targets `G:\My Drive\CBE Outputs\PDF` (teacher-facing distribution copy,
including `index.html` — note the PDF job's file mask must include
`*.html`, not just `*.pdf`, or the index page silently never syncs). Full
`.bat` listing and rationale in `docs/PDF_GENERATION.md`.

**Note (2026-07-04): Drive is confirmed as the current sync destination,
not yet the end of the chain.** How content reaches each school's offline
mesh-network appliance from here — Drive, `git pull` directly, or
something else — is still an open question; see `docs/PDF_GENERATION.md`.

---

## Repairing a Specific Lesson

When `check_data.js` shows a stub:

```bash
# Check what lesson numbers are stubs
node /tmp/check_data.js

# If the JSON file exists in /tmp/:
node scripts/patch_lesson.js <output_name> <lesson_num> /tmp/<output_name>_lesson<num>.json

# Example:
node scripts/patch_lesson.js bio_2_3 3 /tmp/bio_2_3_lesson3.json

# Then regenerate docx:
node generators/generate.js bio_2_3
```

---

## Repairing a Missing Final Explanation

```bash
# If JSON is in /tmp/:
node scripts/patch_fe.js <output_name> /tmp/<output_name>_fe.json
node generators/generate.js <output_name>
```

If the file needs to be regenerated (see `scripts/gen_bio33_fe.py` as a template):
- Keep the prompt short — pre-fill section titles, only ask Claude to fill content
- Use `max_tokens=3000` (not 5000) to avoid truncation
- Use `node scripts/patch_fe.js` to apply — never use Python regex to patch FE

---

## Permanent unit / lesson IDs (contract R2, issue 23)

Every module has `META.unitId` and every lesson `lessonId`, minted once by `scripts/ids.js` and recorded in
`data/id_ledger.json`. They are written into the `generators/data/*_data.js` source and never changed or reused.
- **New module or new lesson:** after the data file is written, run `node scripts/ids.js mint <stem> --write`
  (mints missing IDs only), then `node scripts/validate_corpus.js` and, for the output JSON, a normal `generate.js` run.
- **Regenerating a module (e.g. 7 lessons to 34):** `unitId` is kept automatically. For each new lesson that continues an
  old one, carry the ID forward explicitly: `node scripts/ids.js assign <stem> <n>=<lessonId>`. Old lessons that go away:
  `node scripts/ids.js retire <lessonId> --reason "..." [--into <survivor>]`. `validate_corpus.js` fails while a known
  lesson is missing or a lesson has no ID. Name the IDs in the change-notice.
- **Never** edit an ID by hand or re-mint one to make a check pass. `node scripts/ids.js check` is the whole check.

## Adding a New Sub-Strand Manually

For cases where the pipeline needs custom handling:

1. Copy the nearest data file as a template:
```bash
cp generators/data/bio_1_4_data.js generators/data/chem_1_4_data.js
```

2. Edit META, UNIT, LESSONS in the new file
   (a copied template carries the OLD `META.unitId` and `lessonId` values: delete them, then mint new ones with `node scripts/ids.js mint <stem> --write`; `validate_corpus.js` fails on a duplicate)

3. Run the generator:
```bash
node generators/generate.js chem_1_4
```

---

## Checking Output Quality

After generating, spot-check the docx:
1. Open `*_CBE_LessonSequence.docx` — verify Lesson 1 has non-empty content in all 5 phases
2. Check the Resource column — should contain ARES hyperlinks (not placeholder text)
3. Check the Sub-Strand Overview table — phenomenon, driving question, and storyline should be filled
4. Open `*_FinalExplanation.docx` — should have 4-5 sections with exemplar text
5. Open `*_SummaryTable.docx` — should have one row per lesson with observed/learned/explained

**Red flags:**
- Section C rows with empty Learner Experience cells
- "FILL" placeholder text anywhere
- Lesson titles like "Lesson 3" with no subtitle (indicates stub)
- Sub-strand overview rows that are blank

---

## Git Sync Reference

| Action | Command |
|---|---|
| Push from jhm-spark | `git add -A && git commit -m "..." && git push origin main` |
| Pull to Windows | `git pull` |
| First-time pull after force push | `git fetch origin && git reset --hard origin/main` |
| Check for large files before push | `find . -size +50M -not -path './.git/*' -not -path './venv/*'` |

---

## Model and Cost Reference

| Model | Input | Output | Use case |
|---|---|---|---|
| `claude-sonnet-5-5` (sync) | $2/MTok | $10/MTok | Testing, single lessons, repairs |
| `claude-sonnet-5-5` (batch) | $1/MTok | $5/MTok | **Bulk generation — use this** |
| `claude-opus-5-5` | $4/MTok | $20/MTok | Quality comparison only |

**Minimum model (Mark, 2026-09-30): Sonnet 5.5 for every API call** — lessons,
repairs, quizzes. Nothing in the repo may default to an older model. Sonnet 5.5
rejects forced `tool_choice` and always thinks (adaptive, counted against
`max_tokens`), so every schema-bound call uses structured outputs
(`output_config.format`) with a 16000-token budget.

**Typical cost per sub-strand (8 lessons, batch mode):** ~$0.35 — measured on
`claude-sonnet-4-6` *without thinking*. Not yet re-measured on Sonnet 5.5
(cheaper per token, but thinking tokens are billed as output); check
`logs/api_cost_log.md` after the first lesson run.
**Full 2,000-lesson target (batch mode):** ~$114 for clean, zero-defect generation.

**Repair-pass contingency (added 2026-07-30):** the estimate above assumes
every lesson generates cleanly on the first try. It doesn't. This project's
own Known Issues section documents JSON-truncation stub lessons as a
recurring failure mode, and the 2026-07-30 General Science run hit it at
scale — 34 stub lessons + 1 missing Final Explanation across 344 lessons
(~10%), each repaired via an individual **live** API call (2x batch pricing,
since a 1-2 lesson repair isn't worth batch overhead). Budget a **15-20%
contingency on top of the clean-generation estimate** for any run of
comparable scale, and treat that contingency as expected cost, not overrun —
the "$114 for 2,000 lessons" figure should be quoted alongside "+15-20% likely
repair cost," not alone.

**Track actual spend, don't just estimate it.** `generate_substrand.py` logs
cumulative token usage and estimated cost for every run to
`logs/api_cost_log.md` (see the script's `--collect`/`--run`/`--batch` output
for the per-run summary). Check that log against the estimate above
periodically — if actual spend is consistently running higher than the
15-20% contingency accounts for, the estimate itself needs revising, not
just the contingency margin.

---

## Environment Reference

| Item | Value |
|---|---|
| Server | jhm-spark |
| User | markk |
| Project root | `/home/markk/ares/cbe-generation-system` |
| Python venv | `source venv/bin/activate` |
| Node version | v22.x |
| API model | `claude-sonnet-5-5` — every call (lessons: `src/generate_substrand.py` `MODEL`; quizzes: `config/quiz_generation.yaml`) |
| Git branch — lesson plans | `main`, in `/home/markk/ares/cbe-generation-system` |
| Git branch — presentations | P2's git worktree `/home/markk/ares/cbe-presentations`; branch set per P2 run (2026-12-11: `p2/grade10-run`), check with `git worktree list`; P2's status file on its current branch is the source for its state (see CLAUDE.md "Branch Policy"). Historically the long-running `presentations` branch (still exists locally) with `STATUS_PRESENTATIONS.md` |
| Presentation outputs | `data/outputs/presentations/<Grade>/<Subject>/<SubStrand>/` (on the branch; gitignored, shared via Drive; only `_samples/` committed, see CLAUDE.md) |
| GitHub remote | `https://github.com/markknit/cbe-generation-system.git` |
| ARES content DB | `data/ares_index/ares_content.db` (630MB, jhm-spark only, gitignored) |
| Curriculum PDFs | `data/raw/curriculum_pdfs/` |
| Teacher templates | `data/raw/CBE LESSON TEMPLATES/` |
| Output documents (docx, master) | `data/outputs/v2/<Subject>/<SubStrand>/` |
| Output documents (PDF, teacher distribution) | `data/outputs/v2/PDF/<Subject>/<SubStrand>/` |
| Drive sync script (Windows) | `scripts/sync_to_drive.bat` — run after `git pull`; `sync_to_drive.bat preview` for a dry run |
| Drive destination (docx + json + quiz pptx, editable master) | `G:\My Drive\CBE Outputs` — copied with `/E`, **no** purge |
| Drive destination (PDF + index.html, teachers) | `G:\My Drive\CBE Outputs\PDF` — **true mirror** (`/MIR`); hand-placed files there get deleted |
| Drive destination (revised lesson plans, changes accepted; `.docx` only) | `G:\My Drive\CBE Revised 2026-10\Final Documents` — from `data/revised_2026-10_full/outputs/v2`, `/E`, **no** purge (sync_to_drive.bat job 3, added 2026-10-15; not yet teacher-approved) |
| Drive destination (revision journals, Flagged_Items summaries, master index) | `G:\My Drive\CBE Revised 2026-10\Journals` — from `data/revised_2026-10_full/journal`; job 4 publishes the **latest** versions (new/changed files overwrite the Drive copies; teachers must return marked-up copies to Mark, not edit in place); the `keep-journals` argument copies new files only and never overwrites |
| ARES resource hostname | `ares.local` (default in `src/ares_recommender.py`; override per box with `ARES_HOST`) |
