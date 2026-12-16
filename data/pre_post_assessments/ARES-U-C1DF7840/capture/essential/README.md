# Scannable answer-sheet PROTOTYPE: Essential Mathematics 1.2 Indices (PRE and POST)

**Prototype only. NOT approved, NOT issued, NOT for schools.** This is P1's build of P3's frozen spec
`docs/PREPOST_ANSWER_SHEET_SPEC.md` (markknit/ares_audit, branch `p3/prepost-design-v2`, commit `9b4e9e0`, capture schema 1).
P0 brief 20261212T042619Z-P1, 2026-12-11. The 70 existing and 26 planned pre/post sets are unchanged until Mark approves this prototype.

- Source set: `data/pre_post_assessments/Essential_Mathematics_Indices_v3/` (module `essmath_1_2`, the pilot unit; one paper, 18 circled lines + W2 = 21 points).
  Same booklet PRE and POST. Items, option labels, keys, distractor codes, points and the W2 rubric are read from that booklet and Teacher Guide at build time.
- `unit_id` = `ARES-U-C1DF7840` (permanent unit ID), `paper_id` = `essential`, `form_version` = 1, `key_revision` = 2 (re-lettered 2026-12-15; was 1).
- `comparison_scale_id` = `cs-C1DF7840-ess-f1-k2` on PRE and POST (approved 2026-12-15, set 2026-12-16 with `--key-only`;
  scheme in `build_bundle.py` → `comparison_scale_id()`).

| Path | What |
|---|---|
| `PRE/1/`, `POST/1/` | the two bundles: `answer-sheet.pdf`, `answer-sheet.docx`, `key.json`, `layout.json`, `SHA256SUMS` |
| `<stage>/1/fixtures/blank-set.pdf` | two issued blank booklets (booklet codes applied, nothing filled) for hand-marking and scanning |
| `<stage>/1/fixtures/marked-set.pdf` | four synthetic marked booklets (leading-zero ID, blanks, multiple marks, one wrong-stage booklet) |
| `<stage>/1/fixtures/expected-results.{json,csv}` | the fixture sheet: identity, selected marks, states, points, W2 component scores, disposition |
| `<stage>/1/fixtures/booklet-codes.json` | issuance record of the synthetic booklet codes (random 96-bit, unique across both stages) |
| `_previews/` | 100 dpi PNG renders for visual review (not part of a bundle) |

All names, IDs, booklet codes and marks are synthetic. Assessment IDs are a three-digit sequence plus a Damm check digit
(P3 spec at ares_audit `654466da`; reference copied to `scripts/prepost_capture/assessment_id.py`): 0427, 1368, 5223, 0739.
Re-issued 2026-12-11 from the earlier digit-sum IDs (0424, 1360, 5221, 0730); sequences, booklet codes and marks unchanged.

Build and check (system python: it has reportlab's QR encoder; the venv does not):

```bash
/usr/bin/python3 -I scripts/prepost_capture/build_bundle.py            # refuses to overwrite; --replace-unissued while not issued
/usr/bin/python3 -I scripts/prepost_capture/build_bundle.py --fixtures-only   # rewrite marked set + expected results only, same booklet codes
/usr/bin/python3 -I scripts/prepost_capture/build_bundle.py --key-only        # rewrite key.json + SHA256SUMS only (e.g. scale ID); refuses if items changed
/usr/bin/python3 -I scripts/prepost_capture/check_bundle.py data/pre_post_assessments/ARES-U-C1DF7840/capture/essential
```

The checker runs the spec's Bundle checks (see its docstring) and reads the fixtures back from the rendered PDFs.
Its QR decoder is our own (no zbar/zxing/opencv on jhm-spark): it decodes clean digital renders and verifies the
Reed-Solomon syndromes. Scanned sheets must be decoded with a production decoder in P3's tests.

Choices made where the spec was open are listed in the P1 report and the STATUS session log (2026-12-11).
