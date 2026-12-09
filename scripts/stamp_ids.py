#!/usr/bin/env python3
"""stamp_ids.py - put unitId and lessonId at the TOP LEVEL of every L<n>.spec.json and L<n>.aids.json (coordination issue 23; Lesson3 reads them there).

  python3 scripts/stamp_ids.py SPEC_ROOT [--check]

IDs are copied from the lesson data (`META.unitId`, `LESSONS[].lessonId`), spelled as there, and checked against data/id_ledger.json
(active; the lesson belongs to the unit). A spec that already carries a different lessonId is an ERROR (it was authored for another lesson).
The data file is chosen by subject (`META.subject` equals the spec folder name), never by glob order. Exit 1 on any problem; --check writes nothing.
"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def data_for(subject, substrand_folder):
    c = sorted(glob.glob(os.path.join(ROOT, "data/outputs/v2", "*", substrand_folder, "*_data.json")))
    for p in c:
        if json.load(open(p, encoding="utf8"))["META"]["subject"] == subject: return p
    return c[0] if len(c) == 1 else None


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
    root = os.path.abspath(sys.argv[1]); write = "--check" not in sys.argv
    errs, n = [], 0
    for sp in sorted(glob.glob(os.path.join(root, "*", "*", "L*.spec.json"))):
        subj, sub, fn = sp.split(os.sep)[-3:]
        no = int(re.match(r"L(\d+)", fn).group(1))
        dp = data_for("Mathematics" if subj in ("Maths", "Mathematics") else subj, sub)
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
