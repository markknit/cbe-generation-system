# CHANGES: Maths pre/post (teacher-reply pass 2026-12-14, worker maths_pp)

No model/API calls. No git operations. Builders run with PYTHONPATH=/tmp/p1cfu/pylib (also verified with venv/bin/python -I, same bytes).

## New file
- `data/cfu_pilot_2026-12-06/source/prepost_math_figures.py` (r3 #8; started by an earlier cut-off run, reviewed and finished here).
  - Pillow drawings at 600 dpi, pure black on white, labels Carlito 11 pt (10/9.5 pt for axis text) at the printed width; deterministic PNG bytes (Pillow 12.2 venv and 13.0 pylib give identical files).
  - `FIGS` maps module -> item code -> drawing. `add(d, module, code)` inserts the picture as its own paragraph after the stem (keep with next). `note()` adds the title-box line "The diagrams are sketches and are not drawn to scale..." only to booklets that print a sketch. `buildlog_line()` replaces the Build Log "No diagrams" bullet for units with sketches.
  - Column vectors: `has_vector()` / `write_with_vectors()` turn each "(x over y)" into a hidden text run (same text as before, so checkers and scripts/reletter read it unchanged) plus a stacked 2 x 1 OMML matrix in round brackets.
  - This run: removed the "Frequency density" axis label from Statistics I13 (the stem does not name it; it would cue the answer); added `m3_1_W1` (the W1 goals table, its intro says "The table shows...").
  - Kept out of the unit builder files on purpose (scripts/reletter parses those). Essential Mathematics (essmath_*) units have no entries, so their outputs are unchanged.
  - Review copies: `python3 data/cfu_pilot_2026-12-06/source/prepost_math_figures.py --out DIR`.

## Engines (shared Maths pre/post code)
- `prepost_v3_math_engine.py` (1_1, 1_3, 2_1, 2_2), `prepost_v3_maths_engine.py` (2_3, 2_4, 2_5, 2_7; also imported by prepost_v3_ess_single.py for the essmath sets: its changes there are no-ops because the essmath guide/log are built by ess_single itself and essmath has no FIGS entries, read from the code, essmath sets not rebuilt), `prepost_v3_maths_lib.py` (2_6, 2_8, 3_2), `prepost_v3_math_lib.py` (2_9, 3_1), `prepost_v3_math_1_2.py` (1_2, self-contained):
  - r3 #8: `FIG.add` after each mcq / tf / asn stem and after the W1 intro; `FIG.note` in the booklet title box; `FIG.buildlog_line` for the diagrams bullet. maths_lib `run()` prints column vectors stacked (all its documents).
  - r3 #1: heading "Timing (one 40-minute lesson)"; rows "3 minutes" hand out / "About 35 min (Core) / 30 min (Essential)" silent work / "2 minutes" collect (adds to 40); new paragraph after the table (`T_NOTE`, the lead's wording); "Core paper ... about 35 minutes"; the old "tell SeaVuria if 40 minutes..." bullet became the work estimate ("Core about 25 to 30 minutes, Essential about 20 to 25 minutes of work"); Core `mins` 40 -> 35 (booklet "Time: 35 minutes."); codes-JSON `core.minutes` 40 -> 35; Build Log size questions now "about 35 minutes (Core) ... in one 40-minute lesson".
  - math_lib: the W1 working table's heading row is kept with its body row (it split across a page after the Statistics W1 sketch was added).
- `make_core_guides.py`: rebuilds paragraphs that hold stacked vectors (earlier run); new replacements "About 35 min (Core) / 30 min (Essential)" -> "About 35 minutes" and the two-paper estimate -> "(estimate: about 25 to 30 minutes of work)"; its leftover scan ignores "25 to 30 min" (the Core estimate).
- `scripts/prepost_check_maths.py`: Core time 35 (booklet "Time: 35 minutes", guide "Core ... 35 min"); the settle-line rule accepts 3 or 5 minutes. Essential (30) and the one-paper essmath rules unchanged (essmath_1_2 source set still 119 PASS).

## Unit builders (text only; item codes, options order, keys unchanged)
- `prepost_v3_math_2_5.py` (r3 #7): A3 13-14-15 -> 5-5-6, options 12 / 144 / 16 / 8 cm² (key A, codes M4, M9, M4 as before; rank rule holds: 12 is 2nd of 4), `extra()` asserts s = 8, area 12, 144, 16 and the ½ × 6 × 4 check; NUM, coverage row and invented-data row updated. Also "The paper has no diagrams" -> sketch sentence.
- `prepost_v3_math_2_8.py` (r3 #8): NOT_TESTED, coverage b/c, DIAGRAMS, PROBLEMS 1-2, JUDGE, GUIDE_ISSUES now describe stacked columns and the V6/V11 sketches.
- Stale "no diagrams / described in words" text fixed where a unit now has sketches: 2_1 (NOT_TESTED, real-life note, judge question), 2_2 (NOT_TESTED, real-life note, KICD paragraph, judge question), 2_4 (NOT_TESTED, assumption, judge question), 2_5, 2_7 (NOT_TESTED), 2_6 (booklet note "The shapes are described in words; no diagram is needed" removed; DIAGRAMS), 3_2 (booklet note "...no diagram is needed" removed; NOT_TESTED, coverage f, DIAGRAMS, judge), 3_1 (judge I13), 2_9 (section heading "Graphs (Described in Words)" -> "Graphs"; HOW, coverage d/f, assumption, judge, cover intro, section line).
- All 14 unit builders: r3 #1 Build Log size-question wording / docstrings (40 -> about 35 min).

## Outputs rebuilt
All 14 `data/pre_post_assessments/Mathematics_*_v3/` sets (builders), the 13 Core-only guides (`make_core_guides.py`) and Indices' (`prepost_v3_math_1_2.py --core-guide`); 14 `prepost_v3_math_*_codes.json`. AnswerSheet docx: byte-identical to HEAD (not in git status). Essential_Mathematics_* sets and the capture bundle: not rebuilt, not changed.

## Lead follow-up (r3 #7)
| r3 #7 | r3, "Priority 2_ Check CFU and Pre_Post Assessments.docx" | `cfu_math_2_5.py` L75 + `substrands/math_2_5.json` `prepostCheck` | "sides 13, 14 and 15 ... with 21 and 7 056 as wrong options" -> "sides 5, 5 and 6 ... with 8 (s alone) and 144 as wrong options". Field is not printed in the CFU docx/pptx (rebuild gave identical files). |
