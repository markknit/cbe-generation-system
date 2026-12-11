"""Build the consolidated critical teacher questions (CFUs + pre/post papers).

Input: per-subject classification JSON (bio, chem, phys, math) written by
read-only subject reviewers, plus the cross-subject rows defined here.
Output (this folder): CRITICAL_QUESTIONS.{md,docx,csv}, RESOLUTION_LOG.csv.

Run: venv/bin/python3 data/teacher_questions_2026-12-11/build_teacher_questions.py <dir with *.json>
"""
import csv
import json
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Pt, Inches

OUT = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/tq_2026-12-11")
REG = "data/pre_post_assessments/PREPOST_TEACHER_QUESTIONS_REGISTER_2026-12-10.csv"

INTRO = (
    "These are the only questions we need answered before the pilot. They are "
    "about the short checks for understanding inside lessons (two quick "
    "questions, about 4 minutes) and the unit test given before and after "
    "each unit. Each question needs a subject teacher's knowledge of your "
    "school: what learners have already been taught, what equipment and "
    "chemicals you really have, and how long things take in your classes. "
    "Each one has our recommended answer. If you agree, write \"agree\". If "
    "we hear nothing, we will use the default shown. Everything else in the "
    "earlier question lists has been settled by us from the lesson plans and "
    "the KICD curriculum, so you do not need to answer it."
)

GLOBAL_CRIT = [
    {
        "cid": "ALL-C1",
        "reference": "All subjects: the before-and-after unit test (every unit)",
        "question": "Each unit test is planned for one 40-minute lesson, including "
        "handing out and collecting the papers. Can a Grade 10 class in your "
        "school finish it in one lesson?",
        "recommended": "Yes. The tests are written to take well under 40 minutes; "
        "the slowest questions are the calculation and the written-argument ones.",
        "default": "Give the test in one lesson. On first use, the teacher writes "
        "down how many minutes the class needed, and we shorten a test if most "
        "learners cannot finish.",
        "why_critical": "(a) real classroom timing; (b) a test that does not fit the "
        "lesson cannot be used as planned and unfinished items score as wrong.",
    },
    {
        "cid": "ALL-C2",
        "reference": "All subjects: 40-minute lessons that carry one check for understanding",
        "question": "Some 40-minute lessons are already full. Is there really time "
        "for one check for understanding (about 4 minutes) in a 40-minute lesson?",
        "recommended": "Yes, one check per 40-minute lesson. If time is short, give "
        "only the first question (about 1.5 minutes) and skip the second.",
        "default": "Keep one check in each 40-minute lesson; the teacher may skip "
        "the second question when time is short or when about 8 in 10 learners "
        "got the first one right.",
        "why_critical": "(a) real classroom timing; (b) a check that does not fit "
        "is dropped in practice and the lesson has no check at all.",
    },
]

GLOBAL_ROWS = [
    ("ALL-G01", "MERGED-INTO-CRITICAL-ALL-C1", "R9",
     "Timing of the test in one lesson is asked once for all subjects.", "no", ""),
    ("PILOT-A1", "KEEP", "R3",
     "Keep the formula given: KICD says 'determine'/'calculate', not 'recall'.", "no", ""),
    ("PILOT-A2", "KEEP", "R5",
     "Keep points only for calculation and argument items; a level rule would be "
     "our own invention, and overall levels still use the 80/60/40 cut-offs.", "no", ""),
    ("PILOT-A3", "KEEP", "R2",
     "Keep: each test follows the unit's lessons as written.", "no", ""),
    ("PILOT-A4", "MERGED-INTO-CRITICAL-ALL-C1", "R9",
     "Same timing question as ALL-G01.", "no", ""),
    ("PILOT-A5", "KEEP", "R5",
     "Keep the answer-sheet layout already approved for Physics Pressure; "
     "question numbers stay stable for a later scanning sheet.", "no", ""),
]

SUBJECTS = [("bio", "Biology"), ("chem", "Chemistry"), ("phys", "Physics"),
            ("math", "Mathematics")]


def load():
    data = {}
    for key, name in SUBJECTS:
        data[key] = json.loads((SRC / f"{key}.json").read_text())
    return data


def all_crit(data):
    groups = [("All subjects", GLOBAL_CRIT)]
    for key, name in SUBJECTS:
        groups.append((name, data[key]["critical"]))
    return groups


def number(groups):
    """Number questions 1..n across the whole list; map cid -> number."""
    n, cmap = 0, {}
    for _, qs in groups:
        for q in qs:
            n += 1
            q["num"] = n
            cmap[q["cid"]] = n
    return cmap


def write_md(groups):
    lines = ["# Critical questions for subject leads: checks for understanding "
             "and unit tests", "", "*Prepared 2026-12-11. Grade 10 pilot "
             "(Biology, Chemistry, Physics, Mathematics Core).*", "", INTRO, ""]
    for name, qs in groups:
        if not qs:
            continue
        lines += [f"## {name}", "",
                  "| # | Reference | Question | Recommended answer | Default if no reply |",
                  "|---|---|---|---|---|"]
        for q in qs:
            cells = [str(q["num"]), q["reference"], q["question"],
                     q["recommended"], q["default"]]
            cells = [c.replace("|", "/").replace("\n", " ") for c in cells]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    (OUT / "CRITICAL_QUESTIONS.md").write_text("\n".join(lines))


def write_csv(groups):
    with open(OUT / "CRITICAL_QUESTIONS.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["#", "id", "subject", "reference", "question",
                    "recommended answer", "default if no reply",
                    "why critical", "teacher answer"])
        for name, qs in groups:
            for q in qs:
                w.writerow([q["num"], q["cid"], name, q["reference"], q["question"],
                            q["recommended"], q["default"],
                            q.get("why_critical", ""), ""])


def write_docx(groups):
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Inches(11), Inches(8.5)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(0.75))
    st = doc.styles["Normal"]
    st.font.name, st.font.size = "Arial", Pt(9)
    doc.add_heading("Critical questions for subject leads: checks for "
                    "understanding and unit tests", level=1)
    doc.add_paragraph("Prepared 2026-12-11. Grade 10 pilot (Biology, Chemistry, "
                      "Physics, Mathematics Core).")
    doc.add_paragraph(INTRO)
    widths = [Inches(0.35), Inches(1.6), Inches(3.0), Inches(2.4), Inches(2.15)]
    for name, qs in groups:
        if not qs:
            continue
        doc.add_heading(name, level=2)
        t = doc.add_table(rows=1, cols=5)
        t.style = "Table Grid"
        t.autofit = False
        for i, h in enumerate(["#", "Reference", "Question",
                               "Recommended answer", "Default if no reply"]):
            c = t.rows[0].cells[i]
            c.text = ""
            c.paragraphs[0].add_run(h).bold = True
        for q in qs:
            row = t.add_row().cells
            for i, v in enumerate([str(q["num"]), q["reference"], q["question"],
                                   q["recommended"], q["default"]]):
                row[i].text = v
        for r in t.rows:
            for i, c in enumerate(r.cells):
                c.width = widths[i]
    doc.add_paragraph("")
    doc.add_paragraph("Teacher answers: write next to each number, or fill in the "
                      "'teacher answer' column of CRITICAL_QUESTIONS.csv.")
    doc.save(OUT / "CRITICAL_QUESTIONS.docx")


def write_log(data, cmap):
    def dec(d):
        if d.startswith("MERGED-INTO-CRITICAL-"):
            cid = d[len("MERGED-INTO-CRITICAL-"):]
            if cid not in cmap:
                raise SystemExit(f"unknown critical id {cid}")
            return f"MERGED-INTO-CRITICAL-{cmap[cid]}", cid
        return d, ""

    rows = []
    for rid, d, rule, res, fc, files in GLOBAL_ROWS:
        dd, cid = dec(d)
        rows.append(["REG", REG, rid, "All", "All sets", dd, cid, rule, res, fc,
                     files, "no"])
    for key, name in SUBJECTS:
        for r in data[key]["rows"]:
            dd, cid = dec(r["decision"])
            if dd.split("-")[0] not in ("KEEP", "FIX", "DROP", "MERGED"):
                raise SystemExit(f"bad decision {r}")
            rows.append([r["source"], r["file"], r["row_id"], r["subject"],
                         r["unit"], dd, cid, r["rule"], r["resolution"],
                         r["file_change"], r.get("files", ""),
                         "yes" if r.get("needs_mark") else "no"])
    with open(OUT / "RESOLUTION_LOG.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "source file", "row id", "subject", "unit",
                    "decision", "critical id", "rule applied", "resolution",
                    "file change needed", "files affected", "needs Mark"])
        w.writerows(rows)
    return rows


def main():
    data = load()
    groups = all_crit(data)
    cmap = number(groups)
    write_md(groups)
    write_csv(groups)
    write_docx(groups)
    rows = write_log(data, cmap)
    print(f"critical: {len(cmap)}; log rows: {len(rows)}")


if __name__ == "__main__":
    main()
