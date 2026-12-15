# Form comparability: Essential Mathematics 1.2 Indices, PRE and POST (SYNTHETIC TEST DATA kit)

Unit `ARES-U-C1DF7840` (module `essmath_1_2`), paper `essential`, form_version 1, key_revision 2. P1, 2026-12-15.

## Same items, not parallel forms

PRE and POST are **the same test**. Both stages are built from one approved booklet
(`data/pre_post_assessments/Essential_Mathematics_Indices_v3/Essential_Mathematics_Indices_PrePost_Essential_QuestionBooklet_v3.docx`)
and one Teacher Guide. Checked on 2026-12-15 from the bundle files:

- `PRE/1/key.json` `items` and `POST/1/key.json` `items` are identical (all 19 scored parts: 18 choice lines + W2;
  same option order, correct options, misconception codes, objectives and points). `max_points` 21 on both.
- `key_revision` 2 on both (the answer letters re-lettered on 2026-12-15; revision 1 is the earlier lettering).
- `layout.json` pages are identical on both stages. The answer sheets differ only in the stage printed in the header and
  the stage field of the form QR (`ARES1|ARES-U-C1DF7840|essential|PRE|1|<page>|2` vs `...|POST|...`).
- Every item has `pair_item_id` = `pair-<item_id>`, the same on both stages, so each scored part pairs with itself.

There is no parallel-form equating to do: an item's difficulty is the same item on both sittings.

## What "comparable" means for the paired change

A PRE→POST change for one learner is reported only when **all** of these hold:

1. The learner has one accepted PRE result and one accepted POST result (wrong-stage and not-on-roster booklets give no
   result; a booklet missing page 2 is not accepted until its page 2 is matched).
2. Both results were scored with the same `unit_id`, `paper_id`, `form_version` and `key_revision`. If the key is
   revised between the sittings, rescore both sittings under the newer revision before pairing (never compare a
   revision-1 score with a revision-2 score).
3. Both results are complete: all 18 choice lines resolved (selected, blank or multiple) and all three W2 components
   entered (an empty W2 box is explicit zeros, not pending).

Then: change = POST total − PRE total (points out of 21); in percentage points, change / 21 × 100. Item-level change uses
`pair_item_id`; W2 can be compared by component (mistake, reason, check). Class figures use paired learners only, with
the number paired and the unpaired learners shown beside them (see `expected_results.json` → `classes`).

## What is still open

- **`comparison_scale_id` is `null`** in both key.json files. The spec says a shared, reviewed `comparison_scale_id`
  declares comparability for paper-level percentages and stays null until approved. Since the forms are identical, P1
  recommends approving one scale ID (for example `em-1-2-ess-v1`) for form_version 1 under key_revision 2. Until then,
  P3 can compute the change for testing, but the report should say the scale is not yet approved. Setting it changes
  key.json, so the bundle would need a rebuild and new checksums (no layout change). This is a decision for P0/Mark.
- **Limits of a same-test PRE/POST:** learners see the same questions twice (practice/recall effect), so a gain is
  not purely learning. Do not return the marked PRE sheets or go over the PRE items in class before the POST. A
  ceiling at 21/21 (synthetic learner C-01) can show no gain. Mixed capture routes (paper vs device vs teacher
  entry) should be confirmed equivalent before their results are compared (P3 design, Phase 3).
- The presentation-vs-control difference in this kit is made up to exercise the report. It is not an expected effect size.
