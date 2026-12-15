# Resume note (P1 run 20261214T192001Z-P1, resend of 20261214T175153Z-P1)

The first run's workers were cut off by a usage limit at about 18:06 UTC. What they left (uncommitted, in the tree):
- Maths lesson plans: 51 edits in changes_math_lp.jsonl (math_1_3, 2_3, 2_4, 2_5, 2_6, 3_2), modules re-rendered; cfu_math_1_1.py r3 #6 note.
- Physics: 52 edits in changes_phys.jsonl (PHYS-09, PHYS-17, PHYS-N-16, PHYS-N-05 so far); phys CFU sources/JSON for 1_4, 3_1, 3_3, 4_1, 4_2 changed (r3 #5 likely).
- Maths pre/post: new untracked data/cfu_pilot_2026-12-06/source/prepost_math_figures.py (sketch helpers, unfinished); maths BuildLogs rebuilt as a baseline (only the header line changed).
- Biology: only a baseline rebuild of the 8 Biology pre/post sets (text identical to HEAD). No Biology edits.
- Chemistry: nothing.
- build_cfu_outputs.py: r3 #2 timing paragraph added (lead owns this file now).
No ITEMS_*.md or CHANGES_*.md were written. Each new worker verifies what its subject's partial work did (git diff) before continuing.

## Run 3 (20261214T200001Z-P1, resend of 20261214T192001Z-P1), started 20:00 UTC
Run 2 left no further edits beyond the above (changes_math_lp.jsonl last written 19:26 UTC). Run 3 lead re-dispatched five workers:
physics, maths_lp, maths_pp (sketches + column vectors), biology, chemistry (all chem modules, incl. KICD numbering check).
Lead owns: build_cfu_outputs.py, r3 #1/#2, PDF conversion, checks, review, commits, STATUS.md.
