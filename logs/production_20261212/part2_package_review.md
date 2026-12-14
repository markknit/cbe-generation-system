# Grade 10 package verification

Both local Grade 10 review archives contain 771 distinct lesson PowerPoints across 73 units, each with a PDF and a teacher-notes document. All 73 units contain pre/post assessment documents. The editor archive also includes 771 each of the spec, aid, build-log and ID JSON files. The teacher archive excludes the editor directory. The stage 5 packager reported zero gaps.

| Archive | Bytes | Entries | SHA-256 |
|---|---:|---:|---|
| `presentations_grade10_package.zip` | 6,065,629,015 | 11,277 | `3ff9ac8441c0120b0894c02e849b11b15df86370ff084ed772b2c25b8b6ca1da` |
| `presentations_grade10_teacher_package.zip` | 4,631,383,748 | 6,151 | `d51bd539e1fd70cdd0dc4ef962d1dd315a29884594378f0180efae0c19cdc47f` |

Both archives passed Python ZipFile.testzip. The same SHA-256 values were independently read from the final archive paths after promotion. Each archive excludes the seven obsolete KICD unit paths and has the expected lesson count for each new path. All 56 screened DOCX and PDF source documents for the moved units matched the staged copies byte-for-byte and contained no exact obsolete numbered headings.

The package reused 484 PDFs whose source PPTX SHA-256 matched the previous package and converted 287 with LibreOffice. ZIP creation, CRC and SHA-256 verification ran on CPU. The previous archives are preserved under `data/outputs/_superseded_zips/grade10_095127_previous`. The current archives are under `data/outputs/`.

The deck, aid, rendering and review receipts are indexed in [progress.md](progress.md). Native PowerPoint and teacher approval remain open. Both ZIPs are local review artifacts.
