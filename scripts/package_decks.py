#!/usr/bin/env python3
"""package_decks.py - build the teacher-facing package (presentations branch). No model call.

  python3 scripts/package_decks.py --tag grade10 [--out DIR] [--no-pdf] [--also-tag TAG ...]
  (--also-tag adds another tag's pipeline folders, each with its own spec root. Grade 10 does not need it: the four pilot
   units were moved into the grade10 folders on 2026-12-12 (P0 brief 20261212T171805Z), so the Grade 10 package is --tag grade10 alone.)

Semi-final review layout (--semi-final, Mark 2026-12-15):
  <Subject>/Credits.{docx,pdf}
  <Subject>/<SubStrand>/{Pre_Post_Tests,Quick_Checks,CFU,Lesson_plans,Presentations}
  Teacher keys, pre/post teacher guides and CFU sheets (which contain keys) are in Teacher_only/
  within their respective folders. The existing per-lesson Teacher_aids/ stays teacher-facing.
  --dry-run uses this layout and records unresolved P1 paths in PENDING_P1.txt files.

Legacy layout (Mark, 2026-12-09):
  <Subject>/<SubStrand>/PrePost_Exam/                      P1's pre/post set for the sub-strand (question booklet(s), answer sheet(s), teacher guide)
  <Subject>/<SubStrand>/Lesson_plans/                      the sub-strand's lesson plans kept together as ONE unit (Mark, 2026-12-09): P1's lesson sequence, summary table, final explanation (+ teacher key), docx and pdf
  <Subject>/<SubStrand>/Presentations/Lesson_NN_<title>/   <deck>.pptx, <deck>.pdf, Teacher_aids/ (teacher notes, handouts, reference figures)
  (Quick Checks are no longer used (Mark, 2026-12-09): only the CFUs in the decks and the pre/post exams. P1's files stay in data/outputs/v2/<Subject>/<SubStrand>/quiz/.)
  _json_for_lesson_editor/<Subject>/<SubStrand>/L01.spec.json, .aids.json, .buildlog.json, .layout.json, .ids.json   (all json, for the lesson-plan editor only)
  _json_for_lesson_editor/<Subject>/<SubStrand>/art/<art_id>.png   every picture the sub-strand's specs name (hero.art_id and illustration blocks),
      copied from the final folder the build resolves against (DECK_ART_DIR or data/presentations_art_v5, /final/); micrograph ids
      (micro_*) are the build's data/micrographs/final/<id>.jpg. A named id with no final file stops the packaging (issue 23, Mark 2026-12-11).
Grade 10 teacher notes are supplied as Word and PDF files in Teacher_aids.
The pipeline's own folders (data/outputs/presentations_<tag>, data/presentations_specs_<tag>) are left untouched.
Pre/post: the highest version folder of data/pre_post_assessments/<Subject>_<Sub_strand_name>_v<N> (or the PREPOST_ALIASES stem); the build log is left out (P1's working document); Maths: Core papers only.
"""
import argparse
import glob
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import stamp_ids  # noqa: E402
import pdfstamp  # noqa: E402
from archive_semi_final import normalise_package_names  # noqa: E402
from office_pdf import NOTES_PROFILE, export  # noqa: E402


ART_DIR = os.environ.get("DECK_ART_DIR") or os.path.join(ROOT, "data", "presentations_art_v5")   # same rule as generators/presentations/lib/art.js
MICRO_DIR = os.path.join(ROOT, "data", "micrographs")


def spec_art_ids(spec):
    """The art ids a deck spec names: hero.art_id and the first item of every illustration block."""
    ids = []
    hero = (spec.get("hero") or {}).get("art_id")
    if hero: ids.append(hero)
    for sl in spec.get("slides") or []:
        for b in sl.get("blocks") or []:
            if b.get("type") == "illustration" and b.get("items"): ids.append(b["items"][0])
    return ids


def art_file(art_id, art_dir=None, micro_dir=None):
    """(source path or None, file name in the package) for one art id, resolved as the build resolves it."""
    clean = re.sub(r"[^a-z0-9_]", "", str(art_id), flags=re.I)
    if clean.startswith("micro_"):
        p = os.path.join(micro_dir or MICRO_DIR, "final", clean + ".jpg")
        return (p if os.path.exists(p) else None), clean + ".jpg"
    p = os.path.join(art_dir or ART_DIR, "final", clean + ".png")
    return (p if os.path.exists(p) else None), clean + ".png"


def copy_art(spec_paths, dest, art_dir=None, micro_dir=None):
    """Copy every art id the given specs name into dest; return the sorted ids. Raise if any id has no final file."""
    ids = sorted({i for sp in spec_paths for i in spec_art_ids(json.load(open(sp, encoding="utf8")))})
    found = {i: art_file(i, art_dir, micro_dir) for i in ids}
    missing = [i for i, (src, _) in found.items() if not src]
    if missing:
        raise SystemExit(f"ART MISSING: {len(missing)} art id(s) named in the specs have no final file: {', '.join(missing)} (specs: {os.path.dirname(spec_paths[0])})")
    if ids: os.makedirs(dest, exist_ok=True)
    for i, (src, name) in found.items():
        shutil.copy2(src, os.path.join(dest, name))
    return ids


# P1 names a few pre/post folders differently from the lesson data's substrand_name: (subject, substrand_name) -> P1's folder stem
PREPOST_ALIASES = {
    ("Physics", "Moments of Equilibrium"): "Physics_Moments_and_Equilibrium",   # P1 folder Physics_Moments_and_Equilibrium_v<N> (P0 brief 20261212T042616Z)
}


def prepost_stem(subject, name):
    return PREPOST_ALIASES.get((subject, name)) or "_".join(
        re.sub(r"[^A-Za-z0-9]+", "_", part).strip("_") for part in (subject, name)
    )


def latest_prepost(subject, name, root=None):
    key = prepost_stem(subject, name)
    base = Path(root or Path(ROOT, "data", "pre_post_assessments"))
    candidates = [(int(p.name.rsplit("_v", 1)[1]), p) for p in base.glob(key + "_v*")
                  if p.is_dir() and re.fullmatch(re.escape(key) + r"_v\d+", p.name)]
    return str(max(candidates)[1]) if candidates else None


def lesson_pdf_pages(seq_pdf):
    """{lesson number: (first page, last page)} from the page where 'LESSON n' opens (every lesson starts on a fresh page)."""
    pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", seq_pdf], capture_output=True, text=True).stdout).group(1))
    starts = {}
    for p in range(1, pages + 1):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", seq_pdf, "-"], capture_output=True, text=True).stdout
        lines = [l.strip() for l in t.splitlines() if l.strip()]
        m = re.match(r"^LESSON\s*(\d+)\b", lines[0]) if lines else None   # upper case only: the overview paragraph writes 'Lesson 10 —' mid-page
        if m: starts.setdefault(int(m.group(1)), p)
    order = sorted(starts)
    assert all(starts[order[i]] < starts[order[i + 1]] for i in range(len(order) - 1)), f"lesson start pages not increasing in {seq_pdf}: {starts}"
    return {n: (starts[n], (starts[order[i + 1]] - 1) if i + 1 < len(order) else pages) for i, n in enumerate(order)}, pages


def cut_pdf(src, first, last, dest):
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdfseparate", "-f", str(first), "-l", str(last), src, os.path.join(tmp, "p%04d.pdf")], check=True)
    parts = sorted(glob.glob(os.path.join(tmp, "p*.pdf")))
    subprocess.run(["pdfunite", *parts, dest], check=True)
    shutil.rmtree(tmp)


def to_pdf(pptx, dest_dir):
    try:
        with tempfile.TemporaryDirectory(dir=dest_dir, prefix=".lo-profile-") as prof:
            pdf, = export([Path(pptx)], Path(dest_dir), Path(prof).resolve())
    except RuntimeError:
        return False
    pdfstamp.stamp(pdf)   # fixed date and trailer ID; lesson IDs are copied from the PPTX keywords
    return True


def stage_teacher_aids(source, dest, lesson, include_notes_pdf):
    if source.is_dir():
        shutil.copytree(source, dest)
    if not include_notes_pdf:
        return
    notes = dest / f"Lesson{lesson}_TeacherNotes.docx"
    if not notes.is_file():
        raise RuntimeError(f"Teacher notes missing: {notes}")
    pdf = notes.with_suffix(".pdf")
    if not pdf.is_file() or not pdf.stat().st_size:
        with tempfile.TemporaryDirectory(dir=dest, prefix=".notes-pdf-") as directory:
            converted, = export([notes], Path(directory), NOTES_PROFILE)
            pdfstamp.stamp(converted)
            converted.replace(pdf)


def duplicate_substrands(roots):
    """<Subject>/<SubStrand> names found under more than one deck root (the package has one folder per sub-strand)."""
    seen, dup = {}, []
    for deck_root, _ in roots:
        for d in sorted(glob.glob(os.path.join(deck_root, "Grade*", "*", "*"))):
            if not os.path.isdir(d): continue
            k = "/".join(d.split(os.sep)[-2:])
            if k in seen and seen[k] != deck_root: dup.append(k)
            seen.setdefault(k, deck_root)
    return sorted(set(dup))


def unit_docs(sdir, subj, sub, data_path, data, gaps):
    """PrePost_Exam/ and Lesson_plans/ of one sub-strand (the part of a package folder that needs no deck)."""
    os.makedirs(sdir, exist_ok=True)
    v2dir = os.path.dirname(data_path) if data_path else None
    pdfdir = v2dir.replace(os.sep + "v2" + os.sep, os.sep + "v2" + os.sep + "PDF" + os.sep) if v2dir else None
    # pre/post exam for the sub-strand
    pp = latest_prepost(data["META"]["subject"], data["META"]["substrand_name"]) if data else None
    if pp:
        os.makedirs(os.path.join(sdir, "PrePost_Exam"))
        for f in sorted(os.listdir(pp)):
            if "BuildLog" in f: continue
            if "_TeacherGuide_v" in f and any("_TeacherGuide_Core_" in g for g in os.listdir(pp)): continue   # Maths: P1's Core-only guide replaces the both-papers guide (Mark, 2026-12-10)
            if subj in ("Maths", "Mathematics") and "_Essential_" in f: continue   # Core papers only (Mark, 2026-12-09 evening: the Essential papers were an error; Core is the Mathematics set)
            shutil.copy2(os.path.join(pp, f), os.path.join(sdir, "PrePost_Exam", f))
    else: gaps.append(f"{subj}/{sub}: no pre/post folder found")
    # whole-sub-strand lesson plan documents
    if v2dir:
        wdir = os.path.join(sdir, "Lesson_plans"); os.makedirs(wdir)
        for f in sorted(glob.glob(os.path.join(v2dir, "*.docx"))): shutil.copy2(f, wdir)
        for f in sorted(glob.glob(os.path.join(pdfdir, "*.pdf"))):
            shutil.copy2(f, wdir)
    else: gaps.append(f"{subj}/{sub}: no lesson data found")


def plans_only_units(subjects, grade=10, packaged=(), root=ROOT):
    """(subject, folder, data path, data) for every lesson data file of the given subjects (META.subject or folder name) whose
    sub-strand has no deck folder in the package: these units are packaged with PrePost_Exam and Lesson_plans only."""
    want = {stamp_ids.subject_of(x) for x in subjects}
    out = []
    for p in sorted(glob.glob(os.path.join(root, "data", "outputs", "v2", "*", "*", "*_data.json"))):
        if os.sep + "PDF" + os.sep in p: continue
        d = json.load(open(p, encoding="utf8"))
        m = d["META"]
        if m.get("subject") not in want or str(m.get("grade")) != str(grade): continue
        sub = os.path.basename(os.path.dirname(p))
        if (m["subject"], sub) in packaged: continue
        out.append((m["subject"], sub, p, d))
    return out


def copy_document(source, dest, teacher_only=False, name=None):
    folder = dest / "Teacher_only" if teacher_only else dest
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, folder / (name or source.name))


class ReviewInputs:
    """Copies P1's semi-final review files without rebuilding or changing them."""

    def __init__(self, root, credits_dir, dry_run, gaps):
        self.root = root
        self.v2 = root / "data/outputs/v2"
        self.credits_dir = credits_dir or root / "data/outputs/credits"
        self.dry_run = dry_run
        self.gaps = gaps
        self.subjects = set()
        self.cfu_root = root / "data/cfu_pilot_2026-12-06"
        self.cfu_units = {}
        for file in sorted((self.cfu_root / "substrands").glob("*.json")):
            unit = json.loads(file.read_text())
            if unit.get("unitId"):
                if unit["unitId"] in self.cfu_units:
                    raise ValueError(f"Duplicate P1 CFU unit ID: {unit['unitId']}")
                self.cfu_units[unit["unitId"]] = unit

    def missing(self, dest, *paths, required=True):
        expected = "Expected from P1: " + " or ".join(str(path) for path in paths)
        if self.dry_run:
            dest.mkdir(parents=True, exist_ok=True)
            with (dest / "PENDING_P1.txt").open("a", encoding="utf8") as marker:
                marker.write(expected + "\n")
            print(f"  PLACEHOLDER {dest}: {expected}")
        elif required:
            self.gaps.append(f"{dest}: {expected}")
        else:
            print(f"  NO P1 SOURCE {dest}: {expected}")

    def credits(self, subject_dir):
        if subject_dir in self.subjects:
            return
        self.subjects.add(subject_dir)
        subject = stamp_ids.subject_of(subject_dir.name).replace(" ", "_")
        for suffix in ("docx", "pdf"):
            source = self.credits_dir / f"{subject}_Credits.{suffix}"
            if source.is_file():
                copy_document(source, subject_dir, name=f"Credits.{suffix}")
            else:
                self.missing(subject_dir, source)

    def prepost(self, dest, subject, name):
        root = self.root / "data/pre_post_assessments"
        target = latest_prepost(subject, name, root)
        if not target:
            self.missing(dest, root / (prepost_stem(subject, name) + "_v<N>"))
            return
        files = [f for f in sorted(Path(target).iterdir()) if f.is_file() and
                 re.search(r"_(?:QuestionBooklet|AnswerSheet|TeacherGuide(?:_Core)?)_v\d+\.(?:docx|pdf)$", f.name)]
        if subject == "Mathematics":
            files = [f for f in files if "_Essential_" not in f.name]
            if any("_TeacherGuide_Core_" in f.name for f in files):
                files = [f for f in files if "_TeacherGuide_v" not in f.name]
        for kind in ("QuestionBooklet", "AnswerSheet", "TeacherGuide"):
            if not any(f"_{kind}_" in f.name for f in files):
                self.missing(dest, Path(target) / f"*_{kind}_v<N>.docx")
        for f in files:
            copy_document(f, dest, "_TeacherGuide_" in f.name)

    def quick_checks(self, dest, plans, pdfs):
        quiz, pdf = plans / "quiz", pdfs / "quiz"
        decks = sorted(quiz.glob("*_QuickCheck.pptx"))
        quiz_specs = sorted(plans.glob("*_quiz.json"))
        if not decks:
            required = bool(quiz_specs)
            self.missing(dest, quiz / "*_QuickCheck.pptx", required=required)
            if self.dry_run or required:
                self.missing(dest / "Teacher_only", quiz / "*_AnswerKey.docx", quiz / "*_AnswerKey.html",
                             required=required)
            return
        for deck in decks:
            copy_document(deck, dest)
            base = deck.name.removesuffix("_QuickCheck.pptx")
            keys = [p for p in (quiz / f"{base}_AnswerKey.docx", quiz / f"{base}_AnswerKey.html",
                               pdf / f"{base}_AnswerKey.pdf") if p.is_file()]
            if not keys:
                self.missing(dest / "Teacher_only", quiz / f"{base}_AnswerKey.docx")
            for key in keys:
                copy_document(key, dest, teacher_only=True)
            deck_pdf = pdf / f"{base}_QuickCheck.pdf"
            if deck_pdf.is_file():
                copy_document(deck_pdf, dest)

    def cfu(self, dest, meta):
        unit = self.cfu_units.get(meta.get("unitId"))
        subject = unit["subject"] if unit else meta["subject"]
        name = unit["unit"] if unit else meta["substrand_name"]
        stem = f"{subject}_{name.replace(' ', '_')}_CFUs"
        docx = self.cfu_root / "outputs" / f"{stem}.docx"
        pptx = docx.with_suffix(".pptx")
        if not docx.is_file():
            # P1 releases standalone files for a subset of units with embedded CFUs.
            self.missing(dest / "Teacher_only", docx, required=pptx.is_file())
            return
        copy_document(docx, dest, teacher_only=True)
        for treatment in (".pptx", ".pdf"):
            companion = docx.with_suffix(treatment)
            if companion.is_file():
                copy_document(companion, dest, teacher_only=True)

    def unit(self, sdir, subj, sub, data_path, data):
        sdir = Path(sdir)
        self.credits(sdir.parent)
        prepost, quick, cfu, plans = (sdir / d for d in ("Pre_Post_Tests", "Quick_Checks", "CFU", "Lesson_plans"))
        for folder in (prepost, quick, cfu, plans):
            folder.mkdir(parents=True, exist_ok=True)
        if not data_path:
            self.missing(plans, self.v2 / "*" / sub / "*_data.json")
            return
        meta = data["META"]
        self.prepost(prepost, meta["subject"], meta["substrand_name"])
        source = Path(data_path).parent
        pdf = self.v2 / "PDF" / source.relative_to(self.v2)
        docs = sorted(source.glob("*.docx"))
        if not docs:
            self.missing(plans, source / "*.docx")
        for doc in docs:
            private = "TeacherKey" in doc.stem or "TeacherGuide" in doc.stem
            copy_document(doc, plans, private)
            pdf_file = pdf / doc.with_suffix(".pdf").name
            if pdf_file.is_file():
                copy_document(pdf_file, plans, private)
            else:
                self.missing(plans / "Teacher_only" if private else plans, pdf_file)
        self.quick_checks(quick, source, pdf)
        self.cfu(cfu, meta)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--semi-final", action="store_true", help="use the review layout and read P1's generated files")
    ap.add_argument("--dry-run", action="store_true", help="stage the semi-final layout in a fresh --out with placeholders for missing P1 files")
    ap.add_argument("--p1-root", type=Path, default=Path(ROOT).parent / "cbe-generation-system",
                    help="P1 output checkout for --semi-final")
    ap.add_argument("--credits-dir", type=Path, help="directory holding P1's <Subject>_Credits.docx and .pdf (default: P1 data/outputs/credits)")
    ap.add_argument("--unit", help="restrict packaging to this exact Subject/SubStrand directory")
    ap.add_argument("--deck-root", help="use an alternate Grade*/Subject/SubStrand deck tree for --tag")
    pdf_mode = ap.add_mutually_exclusive_group()
    pdf_mode.add_argument("--no-pdf", action="store_true", help="skip the PDF export of each deck")
    pdf_mode.add_argument("--reuse-deck-pdfs", action="store_true", help="copy the verified PDF next to each rebuilt deck")
    ap.add_argument("--also-tag", action="append", default=[],
                    help="also package the sub-strands of another tag's pipeline folders; a sub-strand found under two tags stops the packaging")
    ap.add_argument("--plans-only", action="append", default=[], metavar="SUBJECT",
                    help="also package every Grade 10 sub-strand of SUBJECT (META.subject or folder name) that has no decks, "
                         "with PrePost_Exam and Lesson_plans only (driven by the lesson data); repeatable")
    a = ap.parse_args()
    roots = [(os.path.join(ROOT, "data", "outputs", f"presentations_{t}"), os.path.join(ROOT, "data", f"presentations_specs_{t}")) for t in [a.tag] + a.also_tag]
    if a.deck_root:
        roots[0] = (os.path.abspath(a.deck_root), roots[0][1])
    semi_final = a.semi_final or a.dry_run
    if semi_final and not a.out:
        ap.error("--semi-final and --dry-run require an explicit --out")
    clash = duplicate_substrands(roots)
    if clash: sys.exit("package_decks: sub-strand under more than one tag: " + ", ".join(clash))
    out = os.path.abspath(a.out or os.path.join(ROOT, "data", "outputs", f"presentations_{a.tag}_package"))
    if semi_final and os.path.exists(out):
        ap.error("semi-final --out must be a fresh directory")
    if os.path.exists(out):
        shutil.rmtree(out)   # the package is rebuilt from the pipeline folders every time
    jroot = os.path.join(out, "_json_for_lesson_editor")
    n, gaps, art_counts, packaged = 0, [], [], set()
    review = ReviewInputs(a.p1_root.resolve(), a.credits_dir, a.dry_run, gaps) if semi_final else None
    source_root = str(review.root) if review else ROOT
    for deck_root, spec_root in roots:
        for grade_dir in sorted(glob.glob(os.path.join(deck_root, "Grade*"))):
            for subj_dir in sorted(glob.glob(os.path.join(grade_dir, "*"))):
                subj = os.path.basename(subj_dir)
                for sub_dir in sorted(glob.glob(os.path.join(subj_dir, "*"))):
                    sub = os.path.basename(sub_dir)
                    if a.unit and a.unit != f"{subj}/{sub}":
                        continue
                    data_path = stamp_ids.data_for(subj, sub, root=source_root, strict=semi_final)
                    data = json.load(open(data_path, encoding="utf8")) if data_path else None
                    sdir = os.path.join(out, subj, sub)
                    if review:
                        review.unit(sdir, subj, sub, data_path, data)
                    else:
                        unit_docs(sdir, subj, sub, data_path, data, gaps)
                    packaged.add((stamp_ids.subject_of(subj), sub))
                    sub_specs = []
                    unit_decks = sorted(glob.glob(os.path.join(sub_dir, "*.pptx")))
                    if review and not unit_decks:
                        gaps.append(f"{subj}/{sub}: no decks in {sub_dir}")
                    for deck in unit_decks:
                        base = os.path.basename(deck)[:-5]
                        m = re.search(r"_L(\d+)_(.+)$", base)
                        ln, title = int(m.group(1)), m.group(2)
                        pdir = os.path.join(sdir, "Presentations", f"Lesson_{ln:02d}_{title}")
                        os.makedirs(pdir)
                        shutil.copy2(deck, pdir)
                        if a.reuse_deck_pdfs:
                            pdf = Path(deck).with_suffix(".pdf")
                            if pdf.is_file():
                                shutil.copy2(pdf, pdir)
                            else:
                                gaps.append(f"{subj}/{sub} L{ln}: rebuilt PDF missing")
                        elif not a.no_pdf and not to_pdf(deck, pdir):
                            gaps.append(f"{subj}/{sub} L{ln}: PDF export failed")
                        try:
                            stage_teacher_aids(Path(deck[:-5] + "_aids"), Path(pdir, "Teacher_aids"),
                                               ln, os.path.basename(grade_dir) == "Grade10")
                        except RuntimeError as error:
                            gaps.append(f"{subj}/{sub} L{ln}: {error}")
                        jdir = os.path.join(jroot, subj, sub)
                        os.makedirs(jdir, exist_ok=True)
                        sp = os.path.join(spec_root, subj, sub, f"L{ln}.spec.json")
                        if os.path.exists(sp): sub_specs.append(sp)
                        for src, name in ((os.path.join(spec_root, subj, sub, f"L{ln}.spec.json"), f"L{ln:02d}.spec.json"),
                                          (os.path.join(spec_root, subj, sub, f"L{ln}.aids.json"), f"L{ln:02d}.aids.json"),
                                          (os.path.join(spec_root, subj, sub, f"L{ln}.buildlog.json"), f"L{ln:02d}.buildlog.json"),
                                          (deck[:-5] + ".layout.json", f"L{ln:02d}.layout.json")):
                            if os.path.exists(src) and not (review and name.endswith(".buildlog.json")):
                                shutil.copy2(src, os.path.join(jdir, name))
                        if data:
                            les = next((l for l in data["LESSONS"] if l["number"] == ln), {})
                            ids = {"unitId": data["META"].get("unitId"), "lessonId": les.get("lessonId"), "substrand_id": data["META"].get("substrand_id"),
                                   "substrand_name": data["META"].get("substrand_name"), "folder": sub, "lesson": ln, "deck": os.path.basename(deck)}
                            json.dump(ids, open(os.path.join(jdir, f"L{ln:02d}.ids.json"), "w"), indent=1)
                        n += 1
                    if sub_specs:   # pictures for the lesson editor: exactly the art ids this sub-strand's specs name
                        ids = copy_art(sub_specs, os.path.join(jroot, subj, sub, "art"))
                        art_counts.append((f"{subj}/{sub}", len(ids)))
    plans_only = plans_only_units(a.plans_only, packaged=packaged, root=source_root) if a.plans_only else []
    if a.unit:
        plans_only = [entry for entry in plans_only if a.unit == f"{entry[0]}/{entry[1]}"]
        if not packaged and not plans_only:
            sys.exit(f"No package inputs for {a.unit}")
    os.makedirs(out, exist_ok=True)
    plans_notes = []   # a plans-only unit with no pre/post yet is expected (waiting on P1), so it is listed, not a GAP
    for subj, sub, p, d in plans_only:
        if review:
            review.unit(os.path.join(out, subj, sub), subj, sub, p, d)
        else:
            unit_docs(os.path.join(out, subj, sub), subj, sub, p, d, plans_notes)
    if review:
        Path(out, "README.txt").write_text(
            ("DRY RUN. P1 files may predate the semi-final review. PENDING_P1.txt lists missing inputs.\n"
             if a.dry_run else "") +
            "Teacher review package. Credits.docx and Credits.pdf sit at the front of each subject.\n"
            "Sub-strands carry Pre_Post_Tests, Quick_Checks, CFU, Lesson_plans and Presentations.\n"
            "Keep Teacher_only and Teacher_aids with the teacher. Teacher notes (Word and PDF) and CFU worksheets contain answer keys.\n"
            "_json_for_lesson_editor is for the lesson editor.\n", encoding="utf8")
        normalise_package_names(Path(out))
    else:
        Path(out, "README.txt").write_text(
            "Teacher package. Subject / sub-strand / (PrePost_Exam, Lesson_plans, Presentations).\n"
            "Lesson_plans: the sub-strand's lesson sequence, summary table and final explanation (Word and PDF), kept together as one unit.\n"
            "Presentations: one folder per lesson with the presentation (.pptx and .pdf) and a Teacher_aids folder.\n"
            "Keep Teacher_aids with the teacher. The Word and PDF teacher notes contain answer keys.\n"
            "PrePost_Exam: P1's pre/post set (draft, not teacher-reviewed); the Maths set carries the Core papers only (with P1's Core-only teacher guide).\n"
            "_json_for_lesson_editor holds every json file (deck specs, aids, build logs, layout reports, ids) and, per sub-strand, art/ with every picture the specs name. It is for the lesson-plan editor only.\n"
            + ("Sub-strands with no Presentations folder have no decks yet: they carry PrePost_Exam (where P1 has made one) and Lesson_plans only.\n" if plans_only else "") +
            "Built by scripts/package_decks.py from the pipeline folders; do not edit by hand.\n")
    print(f"packaged {n} lesson(s) -> {out}")
    for subj, sub, _, _ in plans_only: print(f"  plans only: {subj}/{sub}")
    for g in plans_notes: print("  plans-only note: " + g)
    for k, c in art_counts: print(f"  art {k}: {c} picture(s)")
    print(f"  art total: {sum(c for _, c in art_counts)} picture(s)")
    for g in gaps: print("  GAP: " + g)
    sys.exit(1 if gaps else 0)


if __name__ == "__main__":
    main()
