# Overrides to the SeaVuria Build Manual

`BUILD_MANUAL.md` (v1.0, Oct 2026) is the teachers' design spec. Where it
conflicts with the repo's binding rules (CLAUDE.md "Branch Policy —
presentations"), **these overrides win**. Decisions recorded 2026-10-21 (Mark); still subject to the
teacher review.

| Manual says | Override |
|---|---|
| Footer text and title/closing credits (Sections 4, 13) | **Mark, 2026-12-15.** Read P1’s `config/attribution.yaml` and use the `file_footer` for its `mode` on every slide, including hidden slides, and every page of P2’s teacher aids and worksheets. Link the first mention of each organisation. Retain both deck logos. The full attribution goes in P1’s Credits page at the front of each subject package. |
| ARES links only on the hidden "Lesson at a glance" slide, never on student slides (Section 10) | **DECIDED: links go on the slides**, clickable in Slide Show, as an **icon** (e.g. a projector or resource image) carrying the hyperlink, so no long URL clutters the screen. Only ares.local links, taken from `_data.json`. Each icon needs alt text and a visible label, and the plain URL goes in the speaker notes so printed copies keep it. Icon artwork and exact placement are for the teacher review. |
| Placeholder `http://ares.local/REPLACE-WITH-REAL-ARES-LINK` (Section 10) | Use the real links in `_data.json`. Links go through `scripts/check_resource_links.py`; a failing link blocks the build. No placeholders. |
| Builder corrects clear science errors and outdated terms in the deck (Section 12) | **DECIDED: flag, do not fix in the deck.** Do not diverge from the lesson plan. List each suspected error in the build log; lesson-plan content is changed only on `main` and the deck is then rebuilt from it. Reason: prevents drift between decks and lesson plans. |
| Builder inserts "Formative check to be added" placeholder slides (Section 8) | Allowed, but list in the build log. Do not invent assessment content. |
| Grade 10 science only; file names `Subject_G10_…` (Section 4) | Scope beyond Grade 10 science is undecided. **Maths is processed last**; Mark expects it will not need a separate process once teacher review is done (undecided). Do not extend the rules to other grades or subjects without a decision. |
| AI builds one deck at a time with a teacher check (Section 2) | **Superseded 2026-10-21 (Mark): teacher review of the 4 example decks no longer gates the generator build** (HANDOFF decision 10). Decks are still built one at a time and every deck is checked by a teacher before release. |
