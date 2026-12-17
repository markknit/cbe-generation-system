# P3 offline test kit | Essential Mathematics 1.2

Use these teacher-side fixtures to test importing, switching and rolling back
the Grade 10 Indices unit in the offline workspace. The ZIPs and their detached
manifests are on the P2 host under `data/outputs/presentations_p3_test_kit/`.
The manifests in this directory match those copies byte for byte.

| ZIP | SHA-256 |
| --- | --- |
| `essmath_1_2-r1.zip` | `03109272dfa4968b1204df208a0cddf071f6be11ded54f5380cb02dc8fd9efc9` |
| `essmath_1_2-r2.zip` | `a71b339e70bfe7cec207dd8dfb0e5b05bdae7f45dd9a2e65a7048929ca66286f` |
| `essmath_1_2-r3.zip` | `bee78adde497c4113cf8f5b7bafcad51ccfef0d34f32891d0fce121297e53b68` |

Each ZIP has a root `manifest.json`, then eight `lessons/Lesson_NN_…/`
directories. Each has a PPTX and a PDF. Its `Teacher_aids/` directory holds
the Word teacher notes and the existing print aids and reference figures.
r1 and r2 contain 42 payload files each. r3 uses the original r1 payloads
and adds eight PDF copies next to the Word teacher notes for 50 payload
files. Some aids and both formats of the teacher notes contain teacher keys.
The r3 ZIP is 35,470,703 bytes. Its detached manifest is 17,815 bytes with
SHA-256 `523cb9d46a326b38437bd6f284ab8c1879ec8ec250b800f2f399253f746f0ef1`.

## Manifest version 1

| Field | Meaning |
| --- | --- |
| `schemaVersion` | Integer version of this testing fixture's manifest layout. |
| `releaseId`, `version` | Immutable fixture identifier and revision, e.g. `essmath_1_2-r1` and `r1`. Use the same `module` across revisions when switching active releases. |
| `buildDate`, `sourceCommits` | UTC date (YYYY-MM-DD) and full P1/P2 Git commit hashes for the source content and Grade 10 packaging checkpoint. |
| `module`, `unitId`, `unitTitle`, `subject`, `grade` | P1 unit identity and workspace labels. |
| `prePostUnitId` | `ARES-U-C1DF7840`, the join to the separately supplied P1 PRE/POST bundle. |
| `lessons[]` | P1 `lessonId`, `lessonNumber`, `title`, file records in `files` (`deck`, `pdf`, `teacherNotes`, and optional `teacherNotesPdf`), and `aids[]` file records. |
| Each file record | ZIP-root-relative POSIX `path`, lowercase hex `sha256`, and integer `sizeBytes` of the uncompressed file. The records cover every ZIP member except `manifest.json`. |
| `cfus[]` | Lesson-scoped `cfuId` and P1 `lessonId`, the `deck` path, ordered one-based `slideNumbers` (question then reasoning), corresponding one-based `pdfPageNumbers`, and the P1 `phase` tag. The two slides repeat the original prompt. |

Use the pair `(lessonId, cfuId)` to identify a CFU within a release. P1's
placement order supplies the existing deck IDs (`C1` in each of Lessons
1–7). Lesson 8 is an independent assessment with zero CFUs. PPTX numbering
includes hidden slides. The packaged PDF omits those slides.

For the rollback test, activate r1, then r2. Lesson 1's Word notes start with
“Release r2 test” in r2. Roll back to r1 and confirm the line is gone. Both
releases use the same paths. Apart from the manifest revision and the changed
notes record, the Lesson 1 notes are the only changed ZIP member.

With importer support for `teacherNotesPdf`, activate r3 and check that
each lesson offers an inline PDF view and downloads in Word and PDF.
Roll back to r1 and check that only the Word download is offered.

## Verification

Run `python3 scripts/build_p3_indices_test_kit.py --verify` from the P2
worktree. The verifier uses the pinned P1 inputs from Git and the existing
Grade 10 teacher archive. It checks ZIP CRC, member lists, exact byte counts
and SHA-256 values, and the CFU text and positions in the PPTX and PDF.
It checks the pinned r1 and r2 ZIP hashes, then checks the r3 reference
manifest, page counts and opening text in each notes PDF. Run the same
command without `--verify` to add r3 to a verified r1/r2 output directory.
The detached manifests also provide exact digests for offline import
without access to the P2 checkout.
