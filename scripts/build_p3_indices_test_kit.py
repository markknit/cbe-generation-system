#!/usr/bin/env python3
"""Build or verify P3's teacher-only Indices test releases."""

import argparse
import csv
import hashlib
import json
import os
import posixpath
import re
import subprocess
from collections import Counter
from copy import deepcopy
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from office_pdf import export
from pdfstamp import stamp

ROOT = Path(__file__).resolve().parents[1]
P1 = "c365029f1ea055398d8cff1e978c3d5d76ad1313"
P2 = "bfc3e388ca0cbc8c8709765320cb997be953b007"
MODULE = "essmath_1_2"
UNIT_ID = "ARES-U-C1DF7840"
BUILD_DATE = "2026-12-15"
R3_BUILD_DATE = "2026-12-17"
UNIT_DOCUMENT_BUILD_DATE = "2026-12-18"
INDICES_UNIT = "Essential_Mathematics/SS1.2_Indices"
UNIT_DOCUMENT_ROLES = (
    ("lessonSequence", "_CBE_LessonSequence"),
    ("compactTeacherGuide", "_CompactTeacherGuide"),
    ("finalAssessment", "_FinalExplanation"),
    ("finalAssessmentTeacherKey", "_FinalExplanation_TeacherKey"),
    ("summaryTable", "_SummaryTable"),
    ("studentSummaryTable", "_StudentSummaryTable"),
    ("studentMaterials", "_StudentMaterials"),
    ("materialsTeacherKey", "_MaterialsTeacherKey"),
    ("assessmentMaterials", "_AssessmentMaterials"),
)
PINNED_ZIPS = {
    "r1": "03109272dfa4968b1204df208a0cddf071f6be11ded54f5380cb02dc8fd9efc9",
    "r2": "a71b339e70bfe7cec207dd8dfb0e5b05bdae7f45dd9a2e65a7048929ca66286f",
}
SOURCE_ARCHIVE = ROOT / "data/outputs/presentations_grade10_c365029f_teacher_package.zip"
SOURCE_PREFIX = "Teacher_package/Essential Mathematics/SS1.2_Indices/Presentations/"
DEFAULT_OUTPUT = ROOT / "data/outputs/presentations_p3_test_kit"
REFERENCES = ROOT / "docs/presentations/p3_test_kit"
REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
TEXT_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
PART_LABELS = ("PART 1 OF 2: ANSWER", "PART 2 OF 2: REASON")
MARKER = b"<w:p><w:r><w:t>Release r2 test</w:t></w:r></w:p>"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git_blob(path):
    return subprocess.check_output(["git", "show", f"{P1}:{path}"], cwd=ROOT)


def read_sources(module=MODULE, unit_id=UNIT_ID):
    unit = json.loads(git_blob(f"data/cfu_pilot_2026-12-06/substrands/{module}.json"))
    plan = csv.DictReader(StringIO(git_blob(
        "data/p1_to_p2_2026-12-07/CFU_PLACEMENT_PLAN_2026-12-09.csv"
    ).decode("utf-8")))
    placements = {
        (row["lessonId"], int(row["cfuOrderInLesson"])): row
        for row in plan if row["module"] == module and row["deckStatus"] == "BUILD"
    }
    require(unit["module"] == module and unit["unitId"] == unit_id, "Unexpected P1 unit identity")
    require(len(placements) == len(unit["cfus"]), "P1 CFU and placement counts differ")
    return unit, placements


def file_record(path, contents):
    return {"path": path, "sha256": hashlib.sha256(contents).hexdigest(), "sizeBytes": len(contents)}


def read_unit_documents(unit_path, expected_count, *, archive=None, archive_prefix=""):
    by_role = {role: {} for role, _ in UNIT_DOCUMENT_ROLES}
    payload = {}
    for kind, directory in (("pdf", "PDF/"), ("docx", "")):
        prefix = f"data/outputs/v2/{directory}{unit_path}/"
        paths = subprocess.check_output(
            ["git", "ls-tree", "--name-only", "-z", P1, "--", prefix], cwd=ROOT,
        ).decode("utf-8").split("\0")
        for source in filter(None, paths):
            name = Path(source)
            if name.suffix != f".{kind}":
                continue
            for role, suffix in UNIT_DOCUMENT_ROLES:
                if name.stem.endswith(suffix):
                    require(kind not in by_role[role], f"Duplicate {role} {kind} in {prefix}")
                    data = git_blob(source)
                    if archive is not None:
                        archived = archive.read(archive_prefix + name.name)
                        if archived == data:
                            data = archived
                        else:
                            print(f"{name.name}: archive differs from P1; using pinned blob")
                    path = f"unit/{name.name}"
                    payload[path] = data
                    by_role[role][kind] = file_record(path, data)
                    break

    documents = [{"role": role, **files} for role, files in by_role.items() if files]
    require(len(documents) == expected_count and all("pdf" in doc for doc in documents),
            f"Unexpected P1 unit document inventory for {unit_path}")
    return documents, payload


def source_payload(source_archive, unit, source_prefix=SOURCE_PREFIX, source_count=42):
    files = {}
    lessons = []
    with ZipFile(source_archive) as archive:
        members = [name.removeprefix(source_prefix) for name in archive.namelist()
                   if name.startswith(source_prefix) and not name.endswith("/")]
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
                files[path] = archive.read(source_prefix + name)
                record = file_record(path, files[path])
                if role == "aid":
                    manifest_lesson["aids"].append(record)
                else:
                    require(role not in manifest_lesson["files"], f"Duplicate {role} in lesson {number}")
                    manifest_lesson["files"][role] = record
            require(set(manifest_lesson["files"]) == {"deck", "pdf", "teacherNotes"},
                    f"Incomplete source lesson {number}")
            lessons.append(manifest_lesson)
    require(len(files) == len(members) == source_count, "Unexpected source payload inventory")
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
        visible_pages = []
        visible_count = 0
        for number, root in presentation_slides(read_file(deck)):
            visible = root.get("show") != "0"
            visible_count += visible
            strings = [node.text for node in root.iter(TEXT_NS + "t")]
            if cfu["question"] not in strings:
                continue
            part = PART_LABELS[len(slides)] if len(slides) < len(PART_LABELS) else None
            require(visible and phase in strings and part in strings,
                    f"Unexpected CFU content on {deck} slide {number}")
            if part == PART_LABELS[0]:
                options = [value for value in strings if value in cfu["options"]]
                require(options == cfu["options"], f"CFU options out of order on {deck} slide {number}")
            slides.append(number)
            visible_pages.append(visible_count)
        require(len(slides) == 2 and slides[1] == slides[0] + 1,
                f"Missing adjacent CFU slides in {deck}")

        pdf = read_file(lesson["files"]["pdf"]["path"])
        text = subprocess.check_output(["pdftotext", "-raw", "-", "-"], input=pdf).decode("utf-8")
        pages = [" ".join(page.split()) for page in text.removesuffix("\f").split("\f")]
        question = " ".join(cfu["question"].split())
        pdf_pages = [i for i, page in enumerate(pages, 1) if question in page]
        require(len(pages) == visible_count and pdf_pages == visible_pages,
                f"CFU PDF page positions differ from the visible slide positions for {deck}")
        for number, part in zip(pdf_pages, PART_LABELS, strict=True):
            require(part in pages[number - 1] and phase in pages[number - 1],
                    f"CFU part label or phase missing from {deck} PDF page {number}")
        after_question = pages[pdf_pages[0] - 1].partition(question)[2]
        for option in cfu["options"]:
            _, match, after_question = after_question.partition(" ".join(option.split()))
            require(match, f"CFU PDF options missing or out of order for {deck}")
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


def build_notes_pdfs(lessons, payload, scratch):
    documents = []
    for lesson in lessons:
        path = lesson["files"]["teacherNotes"]["path"]
        document = scratch / Path(path).name
        document.write_bytes(payload[path])
        documents.append(document)
    pdfs = export(documents, scratch, scratch.resolve() / "lo_profile")
    for pdf in pdfs:
        stamp(pdf)
    return {pdf.name: pdf.read_bytes() for pdf in pdfs}


def pdf_page_count(contents, path):
    info = subprocess.check_output(["pdfinfo", "-"], input=contents).decode("utf-8")
    count = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
    require(count and int(count[1]) > 0, f"No pages in {path}")
    return int(count[1])


def check_notes_pdf(contents, original, lesson, path):
    pdf_page_count(contents, path)
    with ZipFile(BytesIO(original)) as docx:
        root = ET.fromstring(docx.read("word/document.xml"))
    first = root.find("{*}body/{*}p")
    heading = "".join(node.text or "" for node in first.iterfind(".//{*}t")) if first is not None else ""
    text = subprocess.check_output(["pdftotext", "-raw", "-", "-"], input=contents).decode("utf-8")
    first_page = " ".join(text.split("\f", 1)[0].split())
    for candidate in (heading, lesson["title"]):
        require(candidate and " ".join(candidate.split()) in first_page,
                f"Lesson title or opening heading missing from the first page of {path}")


def revision_three(r1, payload, read_pdf):
    manifest = deepcopy(r1)
    manifest.update(releaseId=f"{MODULE}-r3", version="r3", buildDate=R3_BUILD_DATE)
    pdfs = add_notes_pdfs(manifest["lessons"], payload, read_pdf)
    return manifest, pdfs


def add_notes_pdfs(lessons, payload, read_pdf):
    pdfs = {}
    for lesson in lessons:
        notes_path = lesson["files"]["teacherNotes"]["path"]
        path = Path(notes_path).with_suffix(".pdf").as_posix()
        data = read_pdf(path)
        check_notes_pdf(data, payload[notes_path], lesson, path)
        lesson["files"]["teacherNotesPdf"] = file_record(path, data)
        pdfs[path] = data
    return pdfs


def manifest_bytes(manifest):
    return (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def records(manifest):
    lessons = [item for lesson in manifest["lessons"]
               for item in [*lesson["files"].values(), *lesson["aids"]]]
    documents = [doc[kind] for doc in manifest.get("unitDocuments", [])
                 for kind in ("pdf", "docx") if kind in doc]
    return lessons + documents


def write_release(folder, manifest, payload):
    release_id = manifest["releaseId"]
    manifest_data = manifest_bytes(manifest)
    with ZipFile(folder / f"{release_id}.zip", "w") as archive:
        archive.writestr(ZipInfo("manifest.json"), manifest_data, compress_type=ZIP_DEFLATED)
        for path, data in sorted(payload.items()):
            archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)
    (folder / f"{release_id}.manifest.json").write_bytes(manifest_data)


def verify_release(folder, expected, unit, placements, *, reference=None, pinned_sha256=None,
                   unit_payload=None):
    release_id = expected["releaseId"]
    zip_path = folder / f"{release_id}.zip"
    with ZipFile(zip_path) as archive:
        require(archive.testzip() is None, f"ZIP CRC failure in {zip_path}")
        data = archive.read("manifest.json")
        require(data == (folder / f"{release_id}.manifest.json").read_bytes()
                == manifest_bytes(expected), f"Manifest mismatch for {release_id}")
        if reference is not None and reference.exists():
            require(data == reference.read_bytes(), f"Reference manifest mismatch for {release_id}")
        manifest = json.loads(data)
        listed = records(manifest)
        paths = ["manifest.json", *(record["path"] for record in listed)]
        require(sorted(paths) == sorted(archive.namelist()) and len(set(paths)) == len(paths),
                f"ZIP member list mismatch for {release_id}")
        for record in listed:
            path = record["path"]
            contents = archive.read(path)
            require(record == file_record(path, contents), f"Checksum or size mismatch for {path}")
            if unit_payload is not None:
                if path in unit_payload:
                    require(contents == unit_payload[path], f"P1 bytes differ for {path}")
                if path.endswith(".pdf"):
                    pages = pdf_page_count(contents, path)
                    if path in unit_payload:
                        print(f"{release_id}: {path} (pages: {pages})")
        require(find_cfus(archive.read, manifest["lessons"], unit, placements) == manifest["cfus"],
                f"Incorrect CFU slide mapping for {release_id}")
    with zip_path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    require(pinned_sha256 is None or digest == pinned_sha256,
            f"Pinned ZIP checksum mismatch for {release_id}")
    return digest


def print_verification(folder, manifest, unit, placements):
    version = manifest["version"]
    digest = verify_release(
        folder, manifest, unit, placements,
        reference=REFERENCES / f'{manifest["releaseId"]}.manifest.json',
        pinned_sha256=PINNED_ZIPS.get(version),
    )
    print(f'{digest}  {manifest["releaseId"]}.zip')


def publish_release(staged, output, release_id):
    # Publish both verified files without overwriting an existing fixture.
    manifest = output / f"{release_id}.manifest.json"
    zip_path = output / f"{release_id}.zip"
    os.link(staged / manifest.name, manifest)
    try:
        os.link(staged / zip_path.name, zip_path)
    except OSError:
        manifest.unlink()
        raise


def release_present(output, release_id):
    return any((output / f"{release_id}{suffix}").exists()
               for suffix in (".zip", ".manifest.json"))


def unit_document_release(output, base, version, unit, placements, documents, payload, verify_only):
    manifest = dict(base)
    release_id = f'{base["module"]}-{version}'
    manifest.update(releaseId=release_id, version=version, buildDate=UNIT_DOCUMENT_BUILD_DATE)
    cfus = manifest.pop("cfus")
    manifest["unitDocuments"] = documents
    manifest["cfus"] = cfus
    reference = REFERENCES / f"{release_id}.manifest.json"
    if verify_only:
        digest = verify_release(output, manifest, unit, placements, reference=reference,
                                unit_payload=payload)
    else:
        require(not release_present(output, release_id),
                f"{release_id} already exists in {output}. Use --verify or choose a new directory.")
        with ZipFile(output / f'{base["releaseId"]}.zip') as archive:
            previous = {item["path"]: archive.read(item["path"]) for item in records(base)}
        with TemporaryDirectory(dir=output.parent, prefix=".p3-unit-documents-") as temporary:
            staged = Path(temporary)
            write_release(staged, manifest, {**previous, **payload})
            digest = verify_release(staged, manifest, unit, placements, reference=reference,
                                    unit_payload=payload)
            publish_release(staged, output, release_id)
    print(f"{digest}  {release_id}.zip")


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

    r3_id = f"{MODULE}-r3"
    r3_zip = output / f"{r3_id}.zip"
    existing = output.exists()
    if verify_only or existing:
        for manifest in (r1, r2):
            print_verification(output, manifest, unit, placements)

    has_r4 = release_present(output, f"{MODULE}-r4")
    if release_present(output, r3_id) or has_r4:
        with ZipFile(r3_zip) as archive:
            r3, _ = revision_three(r1, payload, archive.read)
        print_verification(output, r3, unit, placements)
    elif verify_only:
        return
    else:
        output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=output.parent, prefix=".p3-indices-") as temporary:
            scratch = Path(temporary)
            staged = scratch / "release"
            staged.mkdir()
            if not existing:
                for manifest, contents in ((r1, payload), (r2, revised)):
                    write_release(staged, manifest, contents)
                    print_verification(staged, manifest, unit, placements)
            generated = build_notes_pdfs(lessons, payload, scratch)
            r3, pdfs = revision_three(r1, payload, lambda path: generated[Path(path).name])
            write_release(staged, r3, {**payload, **pdfs})
            print_verification(staged, r3, unit, placements)
            if existing:
                publish_release(staged, output, r3_id)
            else:
                staged.rename(output)

    if not verify_only or has_r4:
        documents, files = read_unit_documents(INDICES_UNIT, 9)
        unit_document_release(output, r3, "r4", unit, placements, documents, files, verify_only)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-archive", type=Path, default=SOURCE_ARCHIVE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--verify", action="store_true", help="Verify the existing kit in place.")
    args = parser.parse_args()
    run(args.source_archive, args.output, args.verify)
