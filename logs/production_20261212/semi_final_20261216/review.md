# Grade 10 semi-final review, 16 December 2026

P0 run `20261216T082656Z-P2`. Source P1 `d9952a229ed60429e8108d4acace2794c530d80e`. The stage-1 Indices proof and the local P2 review set built against P1 `c365029f` supplied the rendering baseline. P1 inputs came directly from the clean, pinned sibling checkout. A merge rehearsal found binary conflicts in the previous P1 CFU exports on the P2 branch, so the package and checks read the pinned P1 files directly.

## Local handoff

The package root is `/home/markk/ares/cbe-presentations/data/outputs/presentations_semi_final_d9952a22`. Its `package_with_credits/` contains the two plain trees `ARES_Grade10_Presentations/` and `ARES_Grade10_Presentations_staff_json/`. The matching ZIPs and detached `teacher_manifest.json` and `staff_manifest.json` are beside that directory. Each manifest records the path relative to its tree, bytes and SHA-256. [Archive sizes, counts and hashes](archives.json)

The teacher ZIP has 8,446 files and the staff ZIP has 12,801. Both passed `ZipFile.testzip()` and matched the respective tree inventory. The staff tree adds lesson-editor specs, aids JSON, layout reports, IDs and art. Both package variants exclude build logs, P1 lesson data JSON and scan-bundle internals. Keys, pre/post guides and standalone CFUs sit in the corresponding `Teacher_only/` folders. Each lesson keeps its notes and print aids in `Teacher_aids/`.

P0 run `20261216T091209Z-P2` refreshed the credits from P1 `527d4697` using the verified `50eba62d9` package. Each manifest changed only the 12 Credits entries (one Word file and one PDF for each of six subjects). The other 8,434 teacher files and 12,789 staff files matched their original SHA-256 digests. Both refreshed ZIPs passed CRC and every archived file matched its manifest SHA-256. P1’s draft attribution checker passed all 12 Credits files in each tree. [Manifest diffs and attribution results](credits_refresh.json)

P0 run `20261216T164448Z-P2` refreshed both local packages from `2f6209831`. The packager removed the leading `Codex_` from 522 filenames in each tree. All file counts, directory paths and payload SHA-256 values matched the baseline after accounting for exactly those renames. Both ZIPs passed `testzip()`, every ZIP member matched its manifest SHA-256, and the filename check found zero failures. [Rename proof and baseline hashes](filename_cleanup.json)

## Source reconciliation

| Subject | Units | Decks and PDFs each | Lesson-plan files | Pre/post sets | Quick Checks | Standalone CFU sets |
|---|---:|---:|---:|---:|---:|---:|
| Biology | 10 | 105 | 80 | 10 | 105 | 10 |
| Chemistry | 7 | 98 | 56 | 7 | 98 | 7 |
| Essential Mathematics | 13 | 135 | 234 | 13 | 0 | 0 |
| General Science | 16 | 197 | 288 | 16 | 0 | 0 |
| Mathematics | 14 | 133 | 112 | 14 | 133 | 14 |
| Physics | 13 | 103 | 104 | 13 | 103 | 13 |
| **Total** | **73** | **771** | **874** | **73** | **439** | **44** |

There are 12 Credits files, including one Word and one PDF per subject. Each Quick Check has five files. Each standalone CFU set has one Word file and one PowerPoint. Each pre/post set has a booklet, answer sheet and private guide. The Mathematics package uses P1's Core paper and Core-only teacher guide, as before. The six subjects collectively account for 73 of P1's 97 units. The other 24 are the alternate Core Mathematics track (14) and Grade 11 Biology (10). Grade 11 accounts for the other 78 of P1's 517 Quick Checks. The lesson-plan, credits, standalone CFU and Quick Check copies matched the eligible P1 files byte for byte.

Every unit has pre/post files and embedded CFUs in its lesson decks. P1 supplied neither separate Quick Checks nor standalone CFU documents for the 13 Essential Mathematics and 16 General Science units. [Exact unit paths and file counts](coverage.json)

P1's lesson-data comparison identified 14 changed Grade 10 units. Local edits changed 50 lesson specs or companion specs. The Plant Nutrition capstone follows the revised five-station evidence harvest and core assessment scope. Earlier material from the optional lessons can be displayed as an unmarked extension. The format change to the Rotation Lesson 5 aid follows the current spec's early-finisher or take-home title. The older duplicate file accounts for the one fewer Word aid than the previous review set. Quick Checks came from P1's revised source files. [Before-and-after source edits](source_edits.jsonl)

## Verification

- Checked 16,319 slides in 771 lesson decks. The exact linked draft footer passed on all slides, including hidden slides. LibreOffice exported 14,341 deck pages, 10,307 pages from 2,778 Word aids and 2,622 pages in 737 reference-figure PDFs. The footer and both link targets passed on those exports. The package retains editable Word aids.
- P1's attribution checker passed all 16,890 document instances across the two trees. The 824 slides in P1's 44 standalone CFU decks carry the linked draft text and P1's subject, unit and lesson suffixes. Credits and Lesson Sequence use their prescribed attribution text.
- Zero mismatches for 703 CFUs in PowerPoints, native notes, Word notes and 1,406 CFU PDF pages. All 219 pre/post files matched P1's Git blobs. P1 key-integrity recheck against `7e76df7b` returned zero mismatches. P1 corpus validation, P1 unit/lesson ID checks, P1 CFU/pre-post ID checks and all 1,542 P2 spec and aid ID checks passed.
- 755 decks passed the full automated checks. Sixteen decks reproduced baseline CFU placement or overlap findings. Seventeen layout diagnostics across eleven builds matched their baseline layout reports. The rebuilt decks introduced no new automated findings. [Counts and individual findings](verification.json)
- Inspected the CUDA contact sheets for nine decks across all six subjects. Included the rebuilt Biology capstone, the Chemistry Periodicity and Atom changes, and the Physics mechanics, moments and echo changes. An NVIDIA GB10 executed thumbnail resampling. Node and Python assembly, LibreOffice conversion, Poppler rasterisation, XML checks, hashing and ZIP verification ran on CPU. No paid model requests. The recorded production total remains $276.564.

The package is a local teacher-review draft. Native PowerPoint, Presenter View and teacher sign-off remain open. The package has not been pushed or uploaded.
