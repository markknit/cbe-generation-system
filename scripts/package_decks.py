#!/usr/bin/env python3
"""package_decks.py - copy finished decks into a teacher-facing package (presentations branch). No model call.

  python3 scripts/package_decks.py --tag pilot_2026-12 [--out data/outputs/presentations_pilot_2026-12_package]

Teacher side, one folder per lesson:
  <Subject>/<SubStrand>/Lesson_01_<title>/<deck>.pptx
  <Subject>/<SubStrand>/Lesson_01_<title>/Teacher_aids/   (TeacherNotes.docx, handouts, ReferenceFigures.pdf)
Lesson-plan-editor side, all json in ONE separate folder (never mixed with the teacher files):
  _json_for_lesson_editor/<Subject>/<SubStrand>/L01.spec.json, L01.aids.json, L01.buildlog.json, L01.layout.json, L01.ids.json
  (L01.ids.json carries unitId, lessonId, substrand_id and the folder name so the editor can bind by id.)
The pipeline's own folders (data/outputs/presentations_<tag>, data/presentations_specs_<tag>) are left untouched.
"""
import argparse
import glob
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    deck_root = os.path.join(ROOT, "data", "outputs", f"presentations_{a.tag}")
    spec_root = os.path.join(ROOT, "data", f"presentations_specs_{a.tag}")
    out = os.path.abspath(a.out or os.path.join(ROOT, "data", "outputs", f"presentations_{a.tag}_package"))
    if os.path.exists(out):
        shutil.rmtree(out)   # the package is rebuilt from the pipeline folders every time
    jroot = os.path.join(out, "_json_for_lesson_editor")
    n = 0
    for grade_dir in sorted(glob.glob(os.path.join(deck_root, "Grade*"))):
        for subj_dir in sorted(glob.glob(os.path.join(grade_dir, "*"))):
            subj = os.path.basename(subj_dir)
            for sub_dir in sorted(glob.glob(os.path.join(subj_dir, "*"))):
                sub = os.path.basename(sub_dir)
                data_path = next(iter(glob.glob(os.path.join(ROOT, "data", "outputs", "v2", "*", sub, "*_data.json"))), None)
                data = json.load(open(data_path, encoding="utf8")) if data_path else None
                for deck in sorted(glob.glob(os.path.join(sub_dir, "*.pptx"))):
                    base = os.path.basename(deck)[:-5]
                    m = re.search(r"_L(\d+)_(.+)$", base)
                    ln, title = int(m.group(1)), m.group(2)
                    ldir = os.path.join(out, subj, sub, f"Lesson_{ln:02d}_{title}")
                    os.makedirs(ldir)
                    shutil.copy2(deck, ldir)
                    aids = deck[:-5] + "_aids"
                    if os.path.isdir(aids):
                        shutil.copytree(aids, os.path.join(ldir, "Teacher_aids"))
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
        "Teacher package. One folder per lesson: the presentation (.pptx) and Teacher_aids (teacher notes, handouts, reference figures).\n"
        "_json_for_lesson_editor holds every json file (deck specs, aids, build logs, layout reports, ids). It is for the lesson-plan editor only.\n"
        "Built by scripts/package_decks.py from the pipeline folders; do not edit by hand.\n")
    print(f"packaged {n} lesson(s) -> {out}")


if __name__ == "__main__":
    main()
