#!/usr/bin/env python3
"""carry_teacher_checks.py - copy P1's open teacher checks for each CFU into the lesson's build log (never onto a slide).

  python3 scripts/carry_teacher_checks.py SPEC_ROOT [--check]

Source: data/p1_to_p2_2026-12-07/CFU_OPEN_QUESTIONS_2026-12-09.csv (P1; 184 rows, one question each, with who answers).
Rows are joined on lessonId to each lesson's `L<n>.buildlog.json` (lessonId is read from the spec's top level), stored under
`p1_teacher_checks`. Idempotent: the key is replaced every run. Rows whose lesson has no deck yet are counted and left in P1's file;
they are picked up automatically when that unit is built (run again, or deck_batch.finish does it).
"""
import csv, glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data", "p1_to_p2_2026-12-07", "CFU_OPEN_QUESTIONS_2026-12-09.csv")
NOTE = "From P1's open-questions register. None of the CFUs has been teacher-reviewed. Build log only: never on a slide or in learner-facing text."


def by_lesson():
    out = {}
    for r in csv.DictReader(open(SRC, encoding="utf-8")):
        out.setdefault(r["lessonId"], []).append({"cfu_code": r["code"], "who_answers": r["whoAnswers"], "question": r["question"]})
    return out


def add(buildlog_path, lesson_id, table=None):
    table = table if table is not None else by_lesson()
    log = json.load(open(buildlog_path, encoding="utf8"))
    log["p1_teacher_checks"] = {"source": os.path.basename(SRC), "note": NOTE, "items": table.get(lesson_id, [])}
    json.dump(log, open(buildlog_path, "w", encoding="utf8"), indent=1, ensure_ascii=False)
    return len(table.get(lesson_id, []))


def main():
    root = os.path.abspath(sys.argv[1]); table = by_lesson()
    total = sum(len(v) for v in table.values()); used, seen = 0, set()
    for sp in sorted(glob.glob(os.path.join(root, "*", "*", "L*.spec.json"))):
        lid = json.load(open(sp, encoding="utf8")).get("lessonId")
        bl = sp.replace(".spec.json", ".buildlog.json")
        if not lid or not os.path.exists(bl): print(f"  skipped {sp}: no lessonId or no build log"); continue
        used += add(bl, lid, table) if "--check" not in sys.argv else len(table.get(lid, [])); seen.add(lid)
    print(f"{total} checks in P1's register; {used} belong to the {len(seen)} built lessons and are in their build logs; {total - used} are for units not built yet")


if __name__ == "__main__":
    main()
