# P3 test kit: Essential Maths 1.2 Indices PRE/POST capture (SYNTHETIC TEST DATA)

**Everything in this folder is synthetic test data.** No real learner, teacher, class or school. Every printed page and
every data file is marked SYNTHETIC TEST DATA. Built by P1 on 2026-12-15 for P0 brief 20261215T195715Z-P1, for P3's
testing mode (target Wed 23 Dec).

**Rebuilt 2026-12-16** (P0 brief 20261216T065048Z-P1): key.json now carries `comparison_scale_id` = `cs-C1DF7840-ess-f1-k2`
on PRE and POST (approved by Mark 2026-12-15), so the key.json SHA-256s changed and the kit was rebuilt against them.
The rebuild issued **33 new booklet codes** (`booklet-codes.json`; the 15 Dec codes are retired, do not mix sheets from the
two builds). The question booklet's last line now reads "Check that your assessment ID is on your answer sheet." (was
"admission number"), matching the answer sheet. Items, keys, marks, cases and all expected scores are unchanged.

## The assessment bundle (referenced, not copied)

`data/pre_post_assessments/ARES-U-C1DF7840/capture/essential/{PRE,POST}/1/`: answer-sheet.pdf/.docx, key.json,
layout.json, SHA256SUMS. key_revision **2** (the 15 Dec re-lettering), `comparison_scale_id` **`cs-C1DF7840-ess-f1-k2`** on both
stages (see `FORM_COMPARABILITY.md`). `check_bundle.py`: 0 FAIL. The SHA-256 of each
key.json the kit was built against is in `expected_results.json` → `bundle.key_sha256`; if those change, the kit's
expected answers are stale and must be rebuilt.

## Files

| Path | What |
|---|---|
| `roster.csv`, `roster.json` | 1 school (`SYN`), 2 classes: `SYN-10P` (TEST 10P, presentation) and `SYN-10C` (TEST 10C, control), 8 learners each; coaches `syn_coach_p`, `syn_coach_c`; admin `syn_admin`. Four-digit IDs = 3-digit sequence + Damm check digit. Plus 2 invalid test IDs: `2305` (P-05's `2304` with a bad check digit) and `9990` (valid check digit, on no roster). No passwords: P3 sets credentials in its test instance. |
| `sheets/<STAGE>_<learner>_<case>.pdf` | One file per handed-in booklet (35 files). The real PRE/POST answer sheet, filled digitally. File name = sitting, learner, case. |
| `print/PRE_batch_class-P.pdf` etc. | The same sheets joined per sitting and class in hand-in order: print one file, scan it as one batch. `RESCAN_batch_page-2s.pdf` = the two late page-2 rescans. |
| `expected_results.json` | The answers. Per booklet: identity, exceptions, machine read per item, resolved response, item points, W2 components, total, disposition. Then per learner/sitting results, PRE→POST pairs, class sums and means, and the scoring rules. |
| `booklet-codes.json` | Issuance record of the 33 synthetic booklet codes (random 96-bit; none reused from the bundle fixtures; reissued 2026-12-16). |
| `w2_rubric_and_samples.pdf` / `.md` | The W2 rubric as the teacher uses it (Teacher Guide text, 3 components 0/1) and the 6 sample answers plus the empty box, each with its expected score and the reason. |
| `FORM_COMPARABILITY.md` | PRE and POST are the same items; what a comparable paired change needs; the `comparison_scale_id` and its scheme. |

## Cases (sheets/)

| Case | Booklets | Expected |
|---|---|---|
| all correct | PRE C-01, POST P-01, POST C-01 | 18/18 + W2 3 = 21 |
| all wrong | PRE P-01, POST C-07 | 0 + empty W2 (0,0,0) = 0 |
| mixed | most others | see `expected_results.json` |
| blank item | PRE P-03 (P3, S2), POST C-03 (W1) | state `blank`, 0 points |
| double mark | PRE P-04 (A1: A+C), POST C-05 (T1-ii: T+F) | teacher review, then `multiple`, 0 points |
| faint mark | POST P-04 (N1: light grey full fill on A) | `selected` (low confidence) or teacher review; resolved `A` (correct, 1 point). Must not be read as blank without review |
| partial mark | PRE C-03 (P1: small off-centre mark in D) | teacher review; resolved `D` (correct, 1 point) |
| wrong stage | PRE P-07 (POST form handed in at the PRE sitting) | `WRONG_STAGE`, quarantined; P-07 has no PRE, so is unpaired |
| missing page | PRE C-06, POST P-06 (page 2 absent) | `MISSING_PAGE`: choice lines read, W2 pending, no total, until the `*_rescan-page-2-only.pdf` page is matched by booklet code; then accepted |
| page order shuffled | PRE C-05, POST P-08 (page 2 before page 1) | no exception; pages joined by booklet code and page index |
| invalid ID, bad check digit | PRE P-05 (writes and bubbles `2305`) | `ID_CHECK_DIGIT_INVALID`; teacher assigns it from the name crop to P-05; then accepted |
| invalid ID, not on roster | POST X-01 "Synthetic Visitor X01", `9990`, in class C's POST batch | `ID_NOT_ON_ROSTER`; quarantined, admin escalation, no result |

Leading-zero IDs: P-01 `0125`, P-02 `0278`, C-01 `0092`, C-02 `0646`.

Expected class results (paired learners only): presentation n=7 (P-07 unpaired), PRE sum 42, POST sum 121, mean change
+11.2857 points; control n=8, PRE 84, POST 83, mean change −0.125 (C-07 drops 14 → 0, C-01 stays 21 → 21).
These numbers are made up to exercise the report.

## How to print

- A4 paper, portrait, **single-sided**, grayscale, **Actual size / 100%** (turn off "fit to page", "shrink" and
  duplex). The registration squares and bubbles must land at the layout.json millimetres.
- Print each `print/*_batch_*.pdf` as one job and keep the page order; that order is the scan order the cases assume
  (the shuffled and missing-page cases are already built into the files).
- The faint (light grey) and partial marks are meant to be hard. Check them on paper before scanning: if a printer
  drops the light grey entirely, record it; that sheet then tests "blank" instead of "faint".
- 64 sheets in the four class batches (PRE P 16, PRE C 15, POST P 15, POST C 18) + 2 rescan pages. The Canon feeder holds 35 sheets: feed each class batch
  (15-18 sheets) as one load.

## Checks P3 should run

1. Bundle: `/usr/bin/python3 -I scripts/prepost_capture/check_bundle.py data/pre_post_assessments/ARES-U-C1DF7840/capture/essential` → 0 FAIL; `sha256sum -c SHA256SUMS` in each `{PRE,POST}/1/`.
2. Kit: `/usr/bin/python3 -I scripts/prepost_capture/verify_test_kit.py` → 0 FAIL. It re-reads every PDF (QR codes,
   ID bubbles, every choice bubble, W2 text, SYNTHETIC marks) and recomputes all scores, pairs and class figures from
   key.json, independently of the builder.
3. Roster: every learner ID passes the Damm check with P3's own `prepost_assessment_id.py`; `2305` fails it; `9990`
   passes it but matches no learner.
4. Known-answer scoring (teacher item entry route): enter `resolved` responses and W2 components from
   `expected_results.json`; P3's per-booklet totals, results, pairs and class sums must equal the file exactly.
5. Scan route: print, scan at 300 dpi grayscale, and compare P3's machine read with `machine_read` per item, and its
   exceptions and dispositions with `exceptions` / `disposition`; after teacher review the totals must equal `total`.
   Scanned sheets need a production QR decoder (P1's decoder only reads clean digital renders).

Rebuild (issues new booklet codes): `/usr/bin/python3 -I scripts/prepost_capture/build_test_kit.py --replace`, then the verifier.
