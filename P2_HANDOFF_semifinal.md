# P1 -> P2 handoff: semi-final set (P0 brief 20261216T072236Z-P1, 2026-12-16)

Everything below is on P1's `main` (local commits, pushed by P0). Merge `main` before rebuilding.

## 1. Attribution (every deck)

`config/attribution.yaml` changed shape (MaryMargaret Welch, "Attribution: Final Text for Each Level", 2026-12-15).
**`lesson_footer` and `slide_footer` are gone** (your `generators/presentations/lib/attr.js` throws until it is changed). Read:

- `mode` (`draft` now; P0 switches to `final` after teacher sign-off; no code change should be needed for that),
- `file_footer[mode]` = Level 3 line for **every slide** (or at least first and last):
  draft: `DRAFT for teacher review: not for distribution · © 2026 SeaVuria and ARES Education`
  final: `© 2026 SeaVuria and ARES Education · CC BY-NC-SA 4.0 · Free for teaching, not for sale`
- `{YEAR}` -> the year (`year: auto`). Licence is now **CC BY-NC-SA 4.0** (no "CC BY-NC 4.0" anywhere).
- Names are the links: first mention of "SeaVuria" -> https://www.seavuria.org/, "ARES Education" -> https://areseducation.org/,
  "CC BY-NC-SA 4.0" -> https://creativecommons.org/licenses/by-nc-sa/4.0/. No printed URLs.
- The old full block must not appear on any slide. The Level 2 header (`substrand_header[mode]`) is for the Lesson Sequence
  only; the Level 1 credits text (`credits`) is only on the credits pages.
- Helpers you get with the merge: `generators/lib/attribution.js` (`attribution().footer`, `footerSegments()`) and
  `scripts/attribution_ooxml.py` (`load()['footer']`, `footer_segments()`, `pptx_set_text_frame()`).
- `python3 scripts/check_attribution.py <deck dir>` checks pptx (footer on first and last slide, links as relationship
  targets, no licence grant / old licence / old block in draft mode, no "DRAFT" in final mode).

## 2. Paths for the packages

| What | Path | Count |
|---|---|---|
| Credits pages (Level 1, front of each subject package) | `data/outputs/credits/<Subject>_Credits.docx` + `.pdf` (Biology, Chemistry, Physics, Mathematics, Essential_Mathematics, General_Science) | 6 + 6 |
| Lesson plans + companions | `data/outputs/v2/<Subject>/<SubStrand>/` (PDFs: `data/outputs/v2/PDF/...`) | 97 modules |
| Quick Checks + Answer Keys | `data/outputs/v2/<Subject>/<SubStrand>/quiz/` (PDF copies under `v2/PDF/.../quiz/`) | 517 decks, 517 keys (.docx/.html) |
| CFU docx/pptx | `data/cfu_pilot_2026-12-06/outputs/` | 44 + 44 |
| Pre/post sets | `data/pre_post_assessments/<Set>_v1|v2|v3/` (booklet, answer sheet, teacher guide; Build Log is internal) | 97 set folders |
| Scan bundle (Essential Maths 1.2) | `data/pre_post_assessments/ARES-U-C1DF7840/capture/essential/` | PRE/1, POST/1 |

## 3. Lesson-plan changes that reach slides (rebuild these lessons)

Held teacher-question fixes, commit `2e530705` (log `data/teacher_replies_2026-12-14/CHANGES_semifinal_held.md`):

- Biology 2.2 Plant Transport: L6 (guard-cell sentence, Explain), L7 (Explain question, model "stomata open in bright light")
- Biology 2.1 Plant Nutrition: L7 (dark stage runs in the daytime; Explain script, SLO); shade = less chlorophyll (L4 text)
- Biology 3.3 Animal Gaseous Exchange and Respiration: L12 (writing prompt "breaking down the lactic acid"; no ATP/CP stores)
- Biology 3.1 Animal Nutrition: L4 (seed-eater sentence, Explain), L6 (beak list, Predict)
- Chemistry 1.2 The Atom: L3 (Part C label "first 20 elements"), L4 (flame-colour question becomes a thought experiment)
- Chemistry 1.5 Periodicity: unit phenomenon, L1, L2, L5, L15, L22, L25, L33, L34, FE (rice-grain sodium; "reacts violently", not "explodes")
- Physics 2.1 Properties of Waves: unit phenomenon, L1-L4, L6-L8, L10-L12, FE ("only a very faint echo" at 300 m; reverberation is the main cause of the muddy hall)
- Physics 1.3 Mechanical Properties of Materials: L5, L6, FE (g = 10 N/kg everywhere; recomputed figures, e.g. 800 N, 0.94 m)
- Physics 3.1 Electrostatics: L6, L8 (a fall in divergence does not prove opposite sign)
- Physics 4.2 Introduction to Space Physics: unit and CMB phenomena, L2 (no "single origin point")
- Physics 1.5 Moments and Equilibrium: L6 (Jiko stool numbers as L4/FE)

Quick Check items changed (only if a deck embeds Quick Check items), commit `f4ac83c5`, log `CHANGES_semifinal_quiz.md`:
Plant Nutrition L7 Q2, L8 Q8; Animal Gaseous Exchange L12 Q9; The Atom L5 Q6; Periodicity L1 Q1, Q4, L11 Q1, Q5, L22 Q6,
L26 Q1, L34 Q4; Properties of Waves L1 Q4, Q5, L4 Q6, L7 Q7, L12 Q5; Mechanical Properties L6 Q1, Q2, Q3, Q5, Q7, Q9;
Electrostatics L8 Q5; Space Physics L2 Q1; Moments L6 Q6, Q7. Correct letters unchanged.

No CFU question, CFU letter, pre/post item or key changed in this pass (CFU outputs: footer only).
