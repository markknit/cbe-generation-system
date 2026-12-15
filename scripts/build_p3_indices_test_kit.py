#!/usr/bin/env python3
"""Build or verify P3's two pinned, teacher-only Indices test releases."""

import argparse
import csv
import hashlib
import json
import posixpath
import subprocess
from collections import Counter
from copy import deepcopy
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
P1 = "c365029f1ea055398d8cff1e978c3d5d76ad1313"
P2 = "bfc3e388ca0cbc8c8709765320cb997be953b007"
MODULE = "essmath_1_2"
UNIT_ID = "ARES-U-C1DF7840"
BUILD_DATE = "2026-12-15"
SOURCE_ARCHIVE = ROOT / "data/outputs/presentations_grade10_c365029f_teacher_package.zip"
SOURCE_PREFIX = "Teacher_package/Essential Mathematics/SS1.2_Indices/Presentations/"
DEFAULT_OUTPUT = ROOT / "data/outputs/presentations_p3_test_kit"
REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
TEXT_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
PART_LABELS = ("PART 1 OF 2: ANSWER", "PART 2 OF 2: REASON")
MARKER = b"<w:p><w:r><w:t>Release r2 test</w:t></w:r></w:p>"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git_blob(path):
    return subprocess.check_output(["git", "show", f"{P1}:{path}"], cwd=ROOT)


def read_sources():
    unit = json.loads(git_blob(f"data/cfu_pilot_2026-12-06/substrands/{MODULE}.json"))
    plan = csv.DictReader(StringIO(git_blob(
        "data/p1_to_p2_2026-12-07/CFU_PLACEMENT_PLAN_2026-12-09.csv"
    ).decode("utf-8")))
    placements = {
        (row["lessonId"], int(row["cfuOrderInLesson"])): row
        for row in plan if row["module"] == MODULE and row["deckStatus"] == "BUILD"
    }
    require(unit["unitId"] == UNIT_ID, "Unexpected P1 unit ID")
    require(len(placements) == len(unit["cfus"]), "P1 CFU and placement counts differ")
    return unit, placements


def file_record(path, contents):
    return {"path": path, "sha256": hashlib.sha256(contents).hexdigest(), "sizeBytes": len(contents)}


def source_payload(source_archive, unit):
    files = {}
    lessons = []
    with ZipFile(source_archive) as archive:
        members = [name.removeprefix(SOURCE_PREFIX) for name in archive.namelist()
                   if name.startswith(SOURCE_PREFIX) and not name.endswith("/")]
        for lesson in unit["lessons"]:
            number = lesson["lesson"]
            prefix = f"Lesson_{number:02d}_"
            selected = [name for name in members if name.startswith(prefix)]
            notes_name = f"Lesson{number}_TeacherNotes.docx"
            manifest_lesson = {
                "lessonId": lesson["lessonId"], "lessonNumber": number,
                "title": lesson["title"], "files": {}, "aids": [],
            }
            for name in sorted(selected):
                is_aid_folder = "/Teacher_aids/" in name
                if is_aid_folder:
                    role = "teacherNotes" if name.endswith(f"/{notes_name}") else "aid"
                else:
                    role = {".pptx": "deck", ".pdf": "pdf"}[Path(name).suffix]
                path = f"lessons/{name}"
                require(path not in files, f"Duplicate source member {name}")
                files[path] = archive.read(SOURCE_PREFIX + name)
                record = file_record(path, files[path])
                if role == "aid":
                    manifest_lesson["aids"].append(record)
                else:
                    require(role not in manifest_lesson["files"], f"Duplicate {role} in lesson {number}")
                    manifest_lesson["files"][role] = record
            require(set(manifest_lesson["files"]) == {"deck", "pdf", "teacherNotes"},
                    f"Incomplete source lesson {number}")
            lessons.append(manifest_lesson)
    require(len(files) == len(members) == 42, "Unexpected Indices payload inventory")
    return files, lessons


def presentation_slides(deck):
    """Yield the PowerPoint slide position and root in presentation order."""
    with ZipFile(BytesIO(deck)) as archive:
        relationships = ET.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
        targets = {rel.attrib["Id"]: rel.attrib["Target"] for rel in relationships}
        presentation = ET.fromstring(archive.read("ppt/presentation.xml"))
        for number, slide in enumerate(presentation.findall("{*}sldIdLst/{*}sldId"), 1):
            part = targets[slide.attrib[REL_NS + "id"]]
            path = posixpath.normpath(posixpath.join("ppt", part)).lstrip("/")
            yield number, ET.fromstring(archive.read(path))


def find_cfus(read_file, lessons, unit, placements):
    by_lesson = {lesson["lessonId"]: lesson for lesson in lessons}
    order = Counter()
    entries = []
    for cfu in unit["cfus"]:
        lesson_id = cfu["lessonId"]
        lesson = by_lesson[lesson_id]
        order[lesson_id] += 1
        index = order[lesson_id]
        row = placements[lesson_id, index]
        phase = cfu["phaseTag"]
        require(row["phaseTag"] == phase and row["code"] == cfu["code"]
                and int(row["lesson"]) == cfu["lesson"] == lesson["lessonNumber"],
                f"P1 placement mismatch for {lesson_id}/C{index}")

        deck = lesson["files"]["deck"]["path"]
        slides = []
        for number, root in presentation_slides(read_file(deck)):
            strings = [node.text for node in root.iter(TEXT_NS + "t")]
            if cfu["question"] not in strings:
                continue
            part = PART_LABELS[len(slides)] if len(slides) < len(PART_LABELS) else None
            require(root.get("show") != "0" and phase in strings and part in strings,
                    f"Unexpected CFU content on {deck} slide {number}")
            if part == PART_LABELS[0]:
                options = [value for value in strings if value in cfu["options"]]
                require(options == cfu["options"], f"CFU options out of order on {deck} slide {number}")
            slides.append(number)
        require(len(slides) == 2 and slides[1] == slides[0] + 1,
                f"Missing adjacent CFU slides in {deck}")

        pdf = read_file(lesson["files"]["pdf"]["path"])
        pages = subprocess.check_output(["pdftotext", "-raw", "-", "-"], input=pdf).decode("utf-8")
        pdf_pages = [i for i, page in enumerate(pages.split("\f"), 1)
                     if cfu["question"] in " ".join(page.split())]
        require(len(pdf_pages) == 2 and pdf_pages[1] == pdf_pages[0] + 1,
                f"CFU question missing from the PDF for {deck}")
        entries.append({"cfuId": f"C{index}", "lessonId": lesson_id, "deck": deck,
                        "slideNumbers": slides, "pdfPageNumbers": pdf_pages, "phase": phase})
    return entries


def mark_notes(original):
    updated = BytesIO()
    with ZipFile(BytesIO(original)) as source, ZipFile(updated, "w") as revised:
        for member in source.infolist():
            data = source.read(member)
            if member.filename == "word/document.xml":
                require(data.count(b"<w:body>") == 1 and MARKER not in data, "Unexpected notes XML")
                data = data.replace(b"<w:body>", b"<w:body>" + MARKER, 1)
                ET.fromstring(data)
            revised.writestr(member, data)
    return updated.getvalue()


def manifest_bytes(manifest):
    return (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def records(manifest):
    return [item for lesson in manifest["lessons"]
            for item in [*lesson["files"].values(), *lesson["aids"]]]


def write_release(folder, manifest, payload):
    release_id = manifest["releaseId"]
    manifest_data = manifest_bytes(manifest)
    with ZipFile(folder / f"{release_id}.zip", "w") as archive:
        archive.writestr(ZipInfo("manifest.json"), manifest_data, compress_type=ZIP_DEFLATED)
        for path, data in sorted(payload.items()):
            archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)
    (folder / f"{release_id}.manifest.json").write_bytes(manifest_data)


def verify_release(folder, expected, unit, placements):
    release_id = expected["releaseId"]
    zip_path = folder / f"{release_id}.zip"
    with ZipFile(zip_path) as archive:
        require(archive.testzip() is None, f"ZIP CRC failure in {zip_path}")
        data = archive.read("manifest.json")
        require(data == (folder / f"{release_id}.manifest.json").read_bytes()
                == manifest_bytes(expected), f"Manifest mismatch for {release_id}")
        manifest = json.loads(data)
        listed = records(manifest)
        paths = ["manifest.json", *(record["path"] for record in listed)]
        require(sorted(paths) == sorted(archive.namelist()) and len(set(paths)) == len(paths),
                f"ZIP member list mismatch for {release_id}")
        for record in listed:
            path = record["path"]
            require(record == file_record(path, archive.read(path)), f"Checksum or size mismatch for {path}")
        require(find_cfus(archive.read, manifest["lessons"], unit, placements) == manifest["cfus"],
                f"Incorrect CFU slide mapping for {release_id}")
    with zip_path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def run(source_archive, output, verify_only):
    unit, placements = read_sources()
    payload, lessons = source_payload(source_archive, unit)
    r1 = {
        "schemaVersion": 1, "releaseId": f"{MODULE}-r1", "version": "r1",
        "buildDate": BUILD_DATE, "sourceCommits": {"p1": P1, "p2": P2},
        "module": MODULE, "unitId": UNIT_ID, "unitTitle": unit["unit"],
        "subject": unit["subject"], "grade": 10, "prePostUnitId": UNIT_ID,
        "lessons": lessons, "cfus": find_cfus(payload.__getitem__, lessons, unit, placements),
    }
    r2 = deepcopy(r1)
    r2.update(releaseId=f"{MODULE}-r2", version="r2")
    notes = r2["lessons"][0]["files"]["teacherNotes"]
    path = notes["path"]
    revised = {**payload, path: mark_notes(payload[path])}
    notes.update(file_record(path, revised[path]))
    r1_records = {item["path"]: item for item in records(r1)}
    r2_records = {item["path"]: item for item in records(r2)}
    require([key for key in r1_records if r1_records[key] != r2_records[key]] == [path],
            "Release payload difference must be confined to Lesson 1 teacher notes")

    if verify_only:
        for manifest in (r1, r2):
            print(f'{verify_release(output, manifest, unit, placements)}  {manifest["releaseId"]}.zip')
        return

    require(not output.exists(), f"{output} already exists. Use --verify or choose a new directory.")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent, prefix=".p3-indices-") as temporary:
        staged = Path(temporary) / "release"
        staged.mkdir()
        write_release(staged, r1, payload)
        write_release(staged, r2, revised)
        digests = [verify_release(staged, manifest, unit, placements) for manifest in (r1, r2)]
        staged.rename(output)
    for manifest, digest in zip((r1, r2), digests):
        print(f'{digest}  {manifest["releaseId"]}.zip')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-archive", type=Path, default=SOURCE_ARCHIVE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--verify", action="store_true", help="Verify the existing kit in place.")
    args = parser.parse_args()
    run(args.source_archive, args.output, args.verify)
