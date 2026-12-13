# API spend, P0 dispatch 20261213T004013Z-P1 / 20261213T015810Z-P1 (cap $20 hard)

Logged = row in `logs/api_cost_log.md` or `logs/quiz_generation/usage.jsonl`; script = the converge script's printed
"estimated spend"; EST = not logged anywhere, conservative estimate.

| Unit | Step | $ | Source |
|---|---|---|---|
| bio_1_1 | batch submit: UNIT + fact sheet (sync calls; not logged before the 2026-12-13 fix) | 0.20 | EST |
| bio_1_1 | collect: 6 lessons + FE loop + summary table | 0.5058 | logged |
| bio_1_1 | lesson_converge round 1 (previous run, spend not captured) | 0.40 | EST |
| bio_1_1 | lesson_converge re-run that failed to save its fix (missing change_records file) | 0.36 | script |
| bio_1_1 | lesson_converge re-run | 0.05 | script |
| bio_1_1 | fe_converge (2 clean rounds) | 0.31 | script |
| bio_1_1 | Quick Check quizzes, batch, 6 lessons | 0.16 | usage.jsonl |
| **bio_1_1 total** | | **1.99** | |
| phys_intro | batch submit: UNIT + fact sheet | 0.0759 | logged |
| phys_intro | collect: 7 lessons + FE loop + summary table | 0.7760 | logged |
| phys_intro | lesson_converge (1 round, CONVERGED) | 0.25 | script |
| phys_intro | fe_converge (2 clean rounds) | 0.32 | script |
| phys_intro | Quick Check quizzes, batch, 7 lessons | 0.15 | usage.jsonl |
| **phys_intro total** | | **1.57** | |
| **Running total after phys_intro** | | **3.56** | |
| bio_specimen | batch submit: UNIT + fact sheet | 0.0892 | logged |
| bio_specimen | collect: 14 lessons + FE loop + summary table | 1.3034 | logged |
| bio_specimen | lesson_converge (1 round, CONVERGED) | 0.49 | script |
| bio_specimen | fe_converge (2 clean rounds) | 0.58 | script |
| bio_specimen | Quick Check quizzes: batch 14 + batch retry 1 + live retry L1 | 0.41 | usage.jsonl |
| **bio_specimen total** | | **2.87** | |
| **Running total (lesson plans, all three units)** | | **6.43** | |
| **This run (20261213T065303Z-P1)** | pre/post v2 sets + CFUs, all three units (in-session, no API) | 0.00 | none |
| **Running total, all work for the three units** | | **6.43** | |
