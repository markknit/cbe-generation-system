# Pre/post builders fixed: prepost_v2_chem_1_5.py and prepost_v2_phys_1_3.py (P0 brief 20261215T174942Z-P1, part 2)

## What was wrong
- `prepost_v2_chem_1_5.py` (Periodicity) copies the finished Chemistry_The_Atom_v2 set and swaps text by body-element index.
  `scripts/prepost_timing_r3.py` (r3 #1, 2026-12-14) had inserted one note paragraph after the timing table in The Atom's
  Teacher Guide, so every later index moved by one: AssertionError `(24, '...}p')` (table expected). Also The Atom's own
  "Re-lettered 2026-12-15 ..." Build Log paragraph (answer-letter pass) would have been copied into Periodicity's Build Log.
- `prepost_v2_phys_1_3.py` (Temperature) builds from the v1 set, whose Teacher Guide and Build Log footers name Moments and
  Equilibrium / ARES-U-E8W8B39W (fixed in place on 2026-12-09, never in the builder). It also did not apply r3 #1 timing.

## Fix
- chem_1_5: on load, drop the r3 note paragraph and The Atom's "Re-lettered 2026-12-15" paragraph from the template, then at
  the end of main() apply `prepost_timing_r3.guide()` / `.booklet()` to the output (same code as the script).
  The Periodicity Q3 stem (teacher dips the kanga, d30aa27e) and its key letters were already in the source; this set was not
  re-lettered by the 2026-12-15 pass (its KEY in the source = the committed key).
- phys_1_3: `fix_footer()` (as in prepost_v2_phys_1_2.py: Temperature and Thermal Expansion / ARES-U-0YH16NKS) in the Teacher
  Guide and Build Log extras, then `prepost_timing_r3` on the output.
- `prepost_v2_common.build()` and chem_1_5: optional env `PREPOST_OUT=<dir>` writes the set to `<dir>/<set>/` instead of
  `data/pre_post_assessments/` (templates are still read from the repo). Default behaviour unchanged.

## Proof (scratch rebuild; committed sets NOT overwritten)
    PREPOST_OUT=/tmp/p1_prepost/out3 python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_5.py
    PREPOST_OUT=/tmp/p1_prepost/t2   python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_1_3.py
Text comparison (`docx_text_dump.py`: body paragraphs, table rows, every header/footer part) against the committed files:
all 8 files SAME (QuestionBooklet, AnswerSheet, TeacherGuide, BuildLog x 2 sets).
`prepost_check.py --version v2 --unit-id ...`: scratch and committed both 0 FAIL, 0 WARN, 42 PASS (ARES-U-FXSZEXTM, ARES-U-0YH16NKS).
`key_integrity.py --before <git archive b6d84061> --after <HEAD tree with the two scratch sets copied in>`: 1,299 pre/post rows,
38 bundle items, 108 citations, MISMATCHES: 0. `prepost_v2_chem_1_5_codes.json` (also written by the builder) unchanged.
Byte-level: not compared (docx zips differ by build; the fixed build date applies).
