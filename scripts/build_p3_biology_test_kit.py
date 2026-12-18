#!/usr/bin/env python3
"""Build or verify P3's Grade 10 Introduction to Biology test releases."""

import argparse
import re
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from build_p3_indices_test_kit import (
    DEFAULT_OUTPUT, P1, P2, ROOT, SOURCE_ARCHIVE, add_notes_pdfs,
    build_notes_pdfs, find_cfus, git_blob, publish_release, read_sources,
    read_unit_documents, release_present, require, source_payload,
    unit_document_release, verify_release, write_release,
)

MODULE = "bio_1_1"
UNIT_ID = "ARES-U-2JW95QHF"
RELEASE_ID = f"{MODULE}-r1"
BUILD_DATE = "2026-12-18"
UNIT_PATH = "Biology/SS1.1_Introduction_to_Biology"
UNIT_PREFIX = f"Teacher_package/{UNIT_PATH}/"
REFERENCE = ROOT / f"docs/presentations/p3_test_kit/{RELEASE_ID}.manifest.json"


def read_prepost_join(source_archive, unit):
    prepost = unit["prepost"]
    title, version = prepost.rsplit("_", 1)
    guide = f"{title}_PrePost_TeacherGuide_{version}.docx"
    source = git_blob(f"data/pre_post_assessments/{prepost}/{guide}")
    with ZipFile(source_archive) as archive:
        require(archive.read(f"{UNIT_PREFIX}PrePost_Exam/{guide}") == source,
                "Archived Biology pre/post guide differs from the pinned P1 guide")
    with ZipFile(BytesIO(source)) as docx:
        unit_ids = set(re.findall(rb"ARES-U-[A-Z0-9]{8}\b", docx.read("word/document.xml")))
    require(unit_ids == {unit["unitId"].encode("ascii")}, "Unexpected P1 pre/post guide unit ID")
    return unit["unitId"]


def run(source_archive, output, verify_only):
    unit, placements = read_sources(MODULE, UNIT_ID)
    require(unit["subject"] == "Biology" and len(unit["lessons"]) == len(unit["cfus"]) == 6,
            "Unexpected Introduction to Biology lesson or CFU inventory")
    payload, lessons = source_payload(source_archive, unit, f"{UNIT_PREFIX}Presentations/", source_count=42)
    manifest = {
        "schemaVersion": 1, "releaseId": RELEASE_ID, "version": "r1",
        "buildDate": BUILD_DATE, "sourceCommits": {"p1": P1, "p2": P2},
        "module": MODULE, "unitId": unit["unitId"], "unitTitle": unit["unit"],
        "subject": unit["subject"], "grade": 10,
        "prePostUnitId": read_prepost_join(source_archive, unit),
        "lessons": lessons, "cfus": find_cfus(payload.__getitem__, lessons, unit, placements),
    }
    archive_path = output / f"{RELEASE_ID}.zip"
    has_r2 = release_present(output, f"{MODULE}-r2")
    if verify_only or has_r2 or release_present(output, RELEASE_ID):
        with ZipFile(archive_path) as archive:
            add_notes_pdfs(lessons, payload, archive.read)
        digest = verify_release(output, manifest, unit, placements, reference=REFERENCE)
    else:
        output.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=output.parent, prefix=".p3-biology-") as temporary:
            scratch = Path(temporary).resolve()
            staged = scratch / "release"
            staged.mkdir()
            generated = build_notes_pdfs(lessons, payload, scratch)
            pdfs = add_notes_pdfs(lessons, payload, lambda path: generated[Path(path).name])
            write_release(staged, manifest, {**payload, **pdfs})
            digest = verify_release(staged, manifest, unit, placements, reference=REFERENCE)
            publish_release(staged, output, RELEASE_ID)
    print(f"{digest}  {archive_path.name}")

    if not verify_only or has_r2:
        with ZipFile(source_archive) as archive:
            documents, files = read_unit_documents(
                UNIT_PATH, 4, archive=archive, archive_prefix=f"{UNIT_PREFIX}Lesson_plans/",
            )
        unit_document_release(output, manifest, "r2", unit, placements, documents, files, verify_only)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-archive", type=Path, default=SOURCE_ARCHIVE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--verify", action="store_true", help="Verify the existing kit in place.")
    args = parser.parse_args()
    run(args.source_archive, args.output, args.verify)
