#!/usr/bin/env python3
"""stamp_ids.py - put unitId and lessonId at the TOP LEVEL of every L<n>.spec.json and L<n>.aids.json (coordination issue 23; Lesson3 reads them there).

  python3 scripts/stamp_ids.py SPEC_ROOT [--check] [--unit SUBJECT/SUBSTRAND ...]

IDs are copied from the lesson data (`META.unitId`, `LESSONS[].lessonId`), spelled as there, and checked against data/id_ledger.json
(active; the lesson belongs to the unit). A spec that already carries a different lessonId is an ERROR (it was authored for another lesson).
The data file is chosen by subject (`META.subject` equals the spec folder name), never by glob order. Exit 1 on any problem; --check writes nothing.
"""
import argparse, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


FOLDER_SUBJECT = {"Maths": "Mathematics"}   # spec/deck/v2 folder name -> META.subject where the two differ


def subject_of(folder):
    """META.subject for a subject folder name: 'Maths' -> 'Mathematics', 'Essential_Mathematics' or 'Essential Mathematics' -> 'Essential Mathematics'."""
    return FOLDER_SUBJECT.get(folder, folder.replace("_", " "))


def data_for(subject, substrand_folder, root=ROOT, strict=False):
    """The lesson data for (subject, sub-strand folder). Keyed by BOTH: four Essential Mathematics folders (SS1.1_Real_Numbers,
    SS2.1_Similarity_and_Enlargement, SS3.1_Statistics_I, SS3.2_Probability_I) and the Core Mathematics folders share their names
    with Mathematics. The subject may be given as a folder name ('Maths', 'Essential_Mathematics') or as META.subject."""
    subject = subject_of(subject)
    c = sorted(p for p in glob.glob(os.path.join(root, "data/outputs/v2", "*", substrand_folder, "*_data.json")) if os.sep + "PDF" + os.sep not in p)
    hits = [p for p in c if json.load(open(p, encoding="utf8"))["META"]["subject"] == subject]
    if len(hits) == 1: return hits[0]
    if hits: return None   # two data files for one subject + folder: never guess
    return c[0] if not strict and len(c) == 1 else None


def ids_for(data_path, lesson_no):
    d = json.load(open(data_path, encoding="utf8"))
    les = next((l for l in d["LESSONS"] if l["number"] == lesson_no), None)
    return d["META"].get("unitId"), (les or {}).get("lessonId")


def problems(unit_id, lesson_id):
    bad = []
    led = json.load(open(os.path.join(ROOT, "data/id_ledger.json")))
    u, l = led["units"].get(unit_id or ""), led["lessons"].get(lesson_id or "")
    if not u or u.get("status") != "active": bad.append(f"unit {unit_id} not active in the ledger")
    if not l or l.get("status") != "active": bad.append(f"lesson {lesson_id} not active in the ledger")
    elif l.get("unitId") != unit_id: bad.append(f"lesson {lesson_id} belongs to {l.get('unitId')}, not {unit_id}")
    return bad


def stamp(path, unit_id, lesson_id, write=True):
    j = json.load(open(path, encoding="utf8"))
    if j.get("lessonId") not in (None, lesson_id): return [f"{path}: carries lessonId {j['lessonId']}, lesson data says {lesson_id}"]
    if j.get("unitId") not in (None, unit_id): return [f"{path}: carries unitId {j['unitId']}, lesson data says {unit_id}"]
    if write and (j.get("unitId"), j.get("lessonId")) != (unit_id, lesson_id):
        j = {"unitId": unit_id, "lessonId": lesson_id, **{k: v for k, v in j.items() if k not in ("unitId", "lessonId")}}
        json.dump(j, open(path, "w", encoding="utf8"), indent=1, ensure_ascii=False)
    return [] if (write or (j.get("unitId"), j.get("lessonId")) == (unit_id, lesson_id)) else [f"{path}: no unitId/lessonId yet"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("spec_root")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--unit", action="append", default=[], metavar="SUBJECT/SUBSTRAND")
    args = parser.parse_args()
    root = os.path.abspath(args.spec_root)
    write = not args.check
    errs, n = [], 0
    specs = sorted(glob.glob(os.path.join(root, "*", "*", "L*.spec.json")))
    if args.unit:
        expected = set(args.unit)
        specs = [sp for sp in specs if os.path.relpath(os.path.dirname(sp), root) in expected]
        found = {os.path.relpath(os.path.dirname(sp), root) for sp in specs}
        errs.extend(f"{unit}: no lesson specs found" for unit in sorted(expected - found))
    for sp in specs:
        subj, sub, fn = sp.split(os.sep)[-3:]
        no = int(re.match(r"L(\d+)", fn).group(1))
        dp = data_for(subj, sub)
        if not dp: errs.append(f"{sp}: no unique lesson data for {subj}/{sub}"); continue
        uid, lid = ids_for(dp, no)
        bad = problems(uid, lid)
        if bad: errs += [f"{sp}: {b}" for b in bad]; continue
        for f in (sp, sp.replace(".spec.json", ".aids.json")):
            if os.path.exists(f): errs += stamp(f, uid, lid, write); n += 1
    print(f"{n} file(s) {'stamped/checked' if write else 'checked'}; {len(errs)} problem(s)")
    for e in errs: print("  " + e)
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
