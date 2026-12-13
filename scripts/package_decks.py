#!/usr/bin/env python3
"""package_decks.py - build the teacher-facing package (presentations branch). No model call.

  python3 scripts/package_decks.py --tag grade10 [--out DIR] [--no-pdf] [--also-tag TAG ...]
  (--also-tag adds another tag's pipeline folders, each with its own spec root. Grade 10 does not need it: the four pilot
   units were moved into the grade10 folders on 2026-12-12 (P0 brief 20261212T171805Z), so the Grade 10 package is --tag grade10 alone.)

Layout (Mark, 2026-12-09):
  <Subject>/<SubStrand>/PrePost_Exam/                      P1's pre/post set for the sub-strand (question booklet(s), answer sheet(s), teacher guide)
  <Subject>/<SubStrand>/Lesson_plans/                      the sub-strand's lesson plans kept together as ONE unit (Mark, 2026-12-09): P1's lesson sequence, summary table, final explanation (+ teacher key), docx and pdf
  <Subject>/<SubStrand>/Presentations/Lesson_NN_<title>/   <deck>.pptx, <deck>.pdf, Teacher_aids/ (teacher notes, handouts, reference figures)
  (Quick Checks are no longer used (Mark, 2026-12-09): only the CFUs in the decks and the pre/post exams. P1's files stay in data/outputs/v2/<Subject>/<SubStrand>/quiz/.)
  _json_for_lesson_editor/<Subject>/<SubStrand>/L01.spec.json, .aids.json, .buildlog.json, .layout.json, .ids.json   (all json, for the lesson-plan editor only)
  _json_for_lesson_editor/<Subject>/<SubStrand>/art/<art_id>.png   every picture the sub-strand's specs name (hero.art_id and illustration blocks),
      copied from the final folder the build resolves against (DECK_ART_DIR or data/presentations_art_v5, /final/); micrograph ids
      (micro_*) are the build's data/micrographs/final/<id>.jpg. A named id with no final file stops the packaging (issue 23, Mark 2026-12-11).
The pipeline's own folders (data/outputs/presentations_<tag>, data/presentations_specs_<tag>) are left untouched.
Pre/post: the highest version folder of data/pre_post_assessments/<Subject>_<Sub_strand_name>_v<N> (or the PREPOST_ALIASES stem); the build log is left out (P1's working document); Maths: Core papers only.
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
import pdfstamp  # noqa: E402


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


def latest_prepost(subject, name, root=None):
    # P1's folders spell a subject with spaces with underscores ("Essential Mathematics" -> Essential_Mathematics_Indices_v3)
    key = PREPOST_ALIASES.get((subject, name)) or f"{re.sub(r'[^A-Za-z0-9]+', '_', subject).strip('_')}_{re.sub(r'[^A-Za-z0-9]+', '_', name).strip('_')}"
    c = [d for d in glob.glob(os.path.join(root or os.path.join(ROOT, "data", "pre_post_assessments"), key + "_v*")) if os.path.isdir(d)]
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
    pdf = os.path.join(dest_dir, os.path.basename(pptx)[:-5] + ".pdf")
    if os.path.exists(pdf): pdfstamp.stamp(pdf)   # fixed date and fixed trailer ID: same deck, same bytes; the IDs are already in Keywords (copied from the pptx)
    return os.path.exists(pdf)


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


def plans_only_units(subjects, grade=10, packaged=()):
    """(subject, folder, data path, data) for every lesson data file of the given subjects (META.subject or folder name) whose
    sub-strand has no deck folder in the package: these units are packaged with PrePost_Exam and Lesson_plans only."""
    want = {stamp_ids.subject_of(x) for x in subjects}
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "data", "outputs", "v2", "*", "*", "*_data.json"))):
        if os.sep + "PDF" + os.sep in p: continue
        d = json.load(open(p, encoding="utf8"))
        m = d["META"]
        if m.get("subject") not in want or str(m.get("grade")) != str(grade): continue
        sub = os.path.basename(os.path.dirname(p))
        if (m["subject"], sub) in packaged: continue
        out.append((m["subject"], sub, p, d))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--no-pdf", action="store_true", help="skip the PDF export of each deck")
    ap.add_argument("--also-tag", action="append", default=[],
                    help="also package the sub-strands of another tag's pipeline folders; a sub-strand found under two tags stops the packaging")
    ap.add_argument("--plans-only", action="append", default=[], metavar="SUBJECT",
                    help="also package every Grade 10 sub-strand of SUBJECT (META.subject or folder name) that has no decks, "
                         "with PrePost_Exam and Lesson_plans only (driven by the lesson data); repeatable")
    a = ap.parse_args()
    roots = [(os.path.join(ROOT, "data", "outputs", f"presentations_{t}"), os.path.join(ROOT, "data", f"presentations_specs_{t}")) for t in [a.tag] + a.also_tag]
    clash = duplicate_substrands(roots)
    if clash: sys.exit("package_decks: sub-strand under more than one tag: " + ", ".join(clash))
    out = os.path.abspath(a.out or os.path.join(ROOT, "data", "outputs", f"presentations_{a.tag}_package"))
    if os.path.exists(out):
        shutil.rmtree(out)   # the package is rebuilt from the pipeline folders every time
    jroot = os.path.join(out, "_json_for_lesson_editor")
    n, gaps, art_counts, packaged = 0, [], [], set()
    for deck_root, spec_root in roots:
        for grade_dir in sorted(glob.glob(os.path.join(deck_root, "Grade*"))):
            for subj_dir in sorted(glob.glob(os.path.join(grade_dir, "*"))):
                subj = os.path.basename(subj_dir)
                for sub_dir in sorted(glob.glob(os.path.join(subj_dir, "*"))):
                    sub = os.path.basename(sub_dir)
                    data_path = stamp_ids.data_for(subj, sub)
                    data = json.load(open(data_path, encoding="utf8")) if data_path else None
                    sdir = os.path.join(out, subj, sub)
                    unit_docs(sdir, subj, sub, data_path, data, gaps)
                    packaged.add((stamp_ids.subject_of(subj), sub))
                    sub_specs = []
                    for deck in sorted(glob.glob(os.path.join(sub_dir, "*.pptx"))):
                        base = os.path.basename(deck)[:-5]
                        m = re.search(r"_L(\d+)_(.+)$", base)
                        ln, title = int(m.group(1)), m.group(2)
                        pdir = os.path.join(sdir, "Presentations", f"Lesson_{ln:02d}_{title}")
                        os.makedirs(pdir)
                        shutil.copy2(deck, pdir)
                        if not a.no_pdf and not to_pdf(deck, pdir): gaps.append(f"{subj}/{sub} L{ln}: PDF export failed")
                        aids = deck[:-5] + "_aids"
                        if os.path.isdir(aids):
                            shutil.copytree(aids, os.path.join(pdir, "Teacher_aids"))
                        jdir = os.path.join(jroot, subj, sub)
                        os.makedirs(jdir, exist_ok=True)
                        sp = os.path.join(spec_root, subj, sub, f"L{ln}.spec.json")
                        if os.path.exists(sp): sub_specs.append(sp)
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
                    if sub_specs:   # pictures for the lesson editor: exactly the art ids this sub-strand's specs name
                        ids = copy_art(sub_specs, os.path.join(jroot, subj, sub, "art"))
                        art_counts.append((f"{subj}/{sub}", len(ids)))
    plans_only = plans_only_units(a.plans_only, packaged=packaged) if a.plans_only else []
    plans_notes = []   # a plans-only unit with no pre/post yet is expected (waiting on P1), so it is listed, not a GAP
    for subj, sub, p, d in plans_only:
        unit_docs(os.path.join(out, subj, sub), subj, sub, p, d, plans_notes)
    open(os.path.join(out, "README.txt"), "w").write(
        "Teacher package. Subject / sub-strand / (PrePost_Exam, Lesson_plans, Presentations).\n"
        "Lesson_plans: the sub-strand's lesson sequence, summary table and final explanation (Word and PDF), kept together as one unit.\n"
        "Presentations: one folder per lesson with the presentation (.pptx and .pdf) and a Teacher_aids folder.\n"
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
