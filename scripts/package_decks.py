#!/usr/bin/env python3
"""package_decks.py - build the teacher-facing package (presentations branch). No model call.

  python3 scripts/package_decks.py --tag pilot_2026-12 [--out DIR] [--no-pdf]

Layout (Mark, 2026-12-09):
  <Subject>/<SubStrand>/PrePost_Exam/                      P1's pre/post set for the sub-strand (question booklet(s), answer sheet(s), teacher guide)
  <Subject>/<SubStrand>/_Whole_substrand_lesson_plan_documents/   P1's sequence, summary table, final explanation (+ teacher key), docx and pdf
  <Subject>/<SubStrand>/Lesson_NN_<title>/Lesson_plan/     that lesson's pages cut from P1's lesson-sequence PDF, plus its Quick Check and Answer Key
  <Subject>/<SubStrand>/Lesson_NN_<title>/Presentation/    <deck>.pptx, <deck>.pdf, Teacher_aids/ (teacher notes, handouts, reference figures)
  _json_for_lesson_editor/<Subject>/<SubStrand>/L01.spec.json, .aids.json, .buildlog.json, .layout.json, .ids.json   (all json, for the lesson-plan editor only)
The pipeline's own folders (data/outputs/presentations_<tag>, data/presentations_specs_<tag>) are left untouched.
Pre/post: the highest version folder of data/pre_post_assessments/<Subject>_<Sub_strand_name>_v<N>; the build log is left out (P1's working document).
"""
import argparse
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import stamp_ids  # noqa: E402


def latest_prepost(subject, name):
    key = f"{subject}_{re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_')}"
    c = [d for d in glob.glob(os.path.join(ROOT, "data", "pre_post_assessments", key + "_v*")) if os.path.isdir(d)]
    return max(c, key=lambda d: int(re.search(r"_v(\d+)$", d).group(1))) if c else None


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
    prof = tempfile.mkdtemp()
    r = subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", "pdf", "--outdir", dest_dir, pptx],
                       capture_output=True, text=True, timeout=300)
    shutil.rmtree(prof, ignore_errors=True)
    return os.path.exists(os.path.join(dest_dir, os.path.basename(pptx)[:-5] + ".pdf"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--no-pdf", action="store_true", help="skip the PDF export of each deck")
    a = ap.parse_args()
    deck_root = os.path.join(ROOT, "data", "outputs", f"presentations_{a.tag}")
    spec_root = os.path.join(ROOT, "data", f"presentations_specs_{a.tag}")
    out = os.path.abspath(a.out or os.path.join(ROOT, "data", "outputs", f"presentations_{a.tag}_package"))
    if os.path.exists(out):
        shutil.rmtree(out)   # the package is rebuilt from the pipeline folders every time
    jroot = os.path.join(out, "_json_for_lesson_editor")
    n, gaps = 0, []
    for grade_dir in sorted(glob.glob(os.path.join(deck_root, "Grade*"))):
        for subj_dir in sorted(glob.glob(os.path.join(grade_dir, "*"))):
            subj = os.path.basename(subj_dir)
            for sub_dir in sorted(glob.glob(os.path.join(subj_dir, "*"))):
                sub = os.path.basename(sub_dir)
                data_path = stamp_ids.data_for("Mathematics" if subj in ("Maths", "Mathematics") else subj, sub)
                data = json.load(open(data_path, encoding="utf8")) if data_path else None
                sdir = os.path.join(out, subj, sub)
                os.makedirs(sdir, exist_ok=True)
                v2dir = os.path.dirname(data_path) if data_path else None
                pdfdir = v2dir.replace(os.sep + "v2" + os.sep, os.sep + "v2" + os.sep + "PDF" + os.sep) if v2dir else None
                # pre/post exam for the sub-strand
                pp = latest_prepost(data["META"]["subject"], data["META"]["substrand_name"]) if data else None
                if pp:
                    os.makedirs(os.path.join(sdir, "PrePost_Exam"))
                    for f in sorted(os.listdir(pp)):
                        if "BuildLog" not in f: shutil.copy2(os.path.join(pp, f), os.path.join(sdir, "PrePost_Exam", f))
                else: gaps.append(f"{subj}/{sub}: no pre/post folder found")
                # whole-sub-strand lesson plan documents
                seq_pdf = None
                if v2dir:
                    wdir = os.path.join(sdir, "_Whole_substrand_lesson_plan_documents"); os.makedirs(wdir)
                    for f in sorted(glob.glob(os.path.join(v2dir, "*.docx"))): shutil.copy2(f, wdir)
                    for f in sorted(glob.glob(os.path.join(pdfdir, "*.pdf"))):
                        shutil.copy2(f, wdir)
                        if f.endswith("_CBE_LessonSequence.pdf"): seq_pdf = f
                ranges = lesson_pdf_pages(seq_pdf)[0] if seq_pdf else {}
                for deck in sorted(glob.glob(os.path.join(sub_dir, "*.pptx"))):
                    base = os.path.basename(deck)[:-5]
                    m = re.search(r"_L(\d+)_(.+)$", base)
                    ln, title = int(m.group(1)), m.group(2)
                    ldir = os.path.join(sdir, f"Lesson_{ln:02d}_{title}")
                    pdir, plan = os.path.join(ldir, "Presentation"), os.path.join(ldir, "Lesson_plan")
                    os.makedirs(pdir); os.makedirs(plan)
                    shutil.copy2(deck, pdir)
                    if not a.no_pdf and not to_pdf(deck, pdir): gaps.append(f"{subj}/{sub} L{ln}: PDF export failed")
                    aids = deck[:-5] + "_aids"
                    if os.path.isdir(aids):
                        shutil.copytree(aids, os.path.join(pdir, "Teacher_aids"))
                    if ln in ranges:
                        cut_pdf(seq_pdf, *ranges[ln], os.path.join(plan, f"Lesson_{ln:02d}_lesson_plan.pdf"))
                    else: gaps.append(f"{subj}/{sub} L{ln}: lesson pages not found in the sequence PDF")
                    for f in sorted(glob.glob(os.path.join(v2dir or "", "quiz", f"*_L{ln}_*"))) if v2dir else []:
                        if f.endswith((".docx", ".pptx")): shutil.copy2(f, plan)
                    jdir = os.path.join(jroot, subj, sub)
                    os.makedirs(jdir, exist_ok=True)
                    for src, name in ((os.path.join(spec_root, subj, sub, f"L{ln}.spec.json"), f"L{ln:02d}.spec.json"),
                                      (os.path.join(spec_root, subj, sub, f"L{ln}.aids.json"), f"L{ln:02d}.aids.json"),
                                      (os.path.join(spec_root, subj, sub, f"L{ln}.buildlog.json"), f"L{ln:02d}.buildlog.json"),
                                      (deck[:-5] + ".layout.json", f"L{ln:02d}.layout.json")):
                        if os.path.exists(src):
                            shutil.copy2(src, os.path.join(jdir, name))
                    if data:
                        les = next((l for l in data["LESSONS"] if l["number"] == ln), {})
                        ids = {"unitId": data["META"].get("unitId"), "lessonId": les.get("lessonId"), "substrand_id": data["META"].get("substrand_id"),
                               "substrand_name": data["META"].get("substrand_name"), "folder": sub, "lesson": ln, "deck": os.path.basename(deck)}
                        json.dump(ids, open(os.path.join(jdir, f"L{ln:02d}.ids.json"), "w"), indent=1)
                    n += 1
    open(os.path.join(out, "README.txt"), "w").write(
        "Teacher package. Subject / sub-strand / (PrePost_Exam, one folder per lesson).\n"
        "Lesson folder: Lesson_plan (that lesson's pages of the lesson sequence, its Quick Check and Answer Key) and Presentation (.pptx, .pdf, Teacher_aids).\n"
        "_Whole_substrand_lesson_plan_documents: the full sequence, summary table and final explanation (Word and PDF) for the sub-strand.\n"
        "PrePost_Exam: P1's pre/post set (draft, not teacher-reviewed); the Maths set carries both the Core and Essential papers.\n"
        "_json_for_lesson_editor holds every json file (deck specs, aids, build logs, layout reports, ids). It is for the lesson-plan editor only.\n"
        "Built by scripts/package_decks.py from the pipeline folders; do not edit by hand.\n")
    print(f"packaged {n} lesson(s) -> {out}")
    for g in gaps: print("  GAP: " + g)
    sys.exit(1 if gaps else 0)


if __name__ == "__main__":
    main()
