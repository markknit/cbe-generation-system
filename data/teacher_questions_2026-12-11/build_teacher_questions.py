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
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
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
    "Each question shows our recommendation, which is what we will do. In the "
    "right-hand column, tick Accept if you agree, or tick Change and write what "
    "should change. If we do not hear from you, we will use our recommendation. "
    "Everything else in the earlier question lists has been settled by us from "
    "the lesson plans and the KICD curriculum, so you do not need to answer it."
)

REC_HEAD = "Our recommendation (used if you don't reply)"
RESP_HEAD = "Your response"
RESP_MD = "\u2610 Accept \u2610 Change: ____"

# One answer per question: what we recommend AND what we do if there is no
# reply (P0 brief 20261211T045502Z-P1, Mark 2026-12-11). Replaces the old
# 'recommended' + 'default' pair still kept in GLOBAL_CRIT / inputs/*.json as
# the reviewers' record.
RECOMMENDATION = {
    "ALL-C1": "Give the test in one lesson; it is written to take well under 40 "
    "minutes. On first use, the teacher writes down how many minutes the class "
    "needed, and we shorten a test if most learners cannot finish.",
    "ALL-C2": "Keep one check in each 40-minute lesson. When time is short, or "
    "when about 8 in 10 learners got the first question right, the teacher gives "
    "only the first question (about 1.5 minutes) and skips the second.",
    "BIO-C1": "The leaf-tip check (Plant Transport, Lesson 7) is optional: the "
    "teacher skips it if the class did not run the station. The pre/post question "
    "on the blue dye stays as written, because it explains the method in the "
    "question itself and so stays fair where the iodine alternative was used.",
    "CHEM-C1": "Keep the check questions and the pre/post lines as they are; all "
    "three use common school-lab materials. The teacher guide tells teachers who "
    "cannot run one of them to show a video or the supplied results first; the "
    "check wording already states the result.",
    "PHYS-C1": "Keep all three checks as written, and add one line to the teacher "
    "guide for each: if the PhET simulation was not used, ask the Electronics "
    "check from the Lesson 3 thermistor table instead; if Stellarium was not used, "
    "show the printed star and planet descriptions; if your emissions chart does "
    "not show farming larger than industry, skip the Lesson 2 check.",
    "MATH-C1": "Natural numbers are 1, 2, 3, ... without 0, as Lesson 2 teaches, "
    "so the check question and its answer stay. A guide note tells teachers to "
    "accept 'yes' with a correct reason if their textbook counts 0.",
    "MATH-C2": "Keep I3, V2, V10 and V11: primes and these square and cube roots "
    "come from primary and junior school. Change A3 to a triangle with sides 5, 5 "
    "and 6 (area 12), because finding \u221a7056 by hand is too heavy without a "
    "calculator.",
    "MATH-C3": "Words only (the pilot is text-only). The teacher may sketch the "
    "figure on the board when the test begins.",
}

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


def attach_recommendation(groups):
    """Every critical question gets exactly one recommendation; fail otherwise."""
    seen = set()
    for _, qs in groups:
        for q in qs:
            if q["cid"] not in RECOMMENDATION:
                raise SystemExit(f"no recommendation for {q['cid']}")
            q["recommendation"] = RECOMMENDATION[q["cid"]]
            seen.add(q["cid"])
    extra = set(RECOMMENDATION) - seen
    if extra:
        raise SystemExit(f"recommendation for unknown ids {sorted(extra)}")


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
                  f"| # | Reference | Question | {REC_HEAD} | {RESP_HEAD} |",
                  "|---|---|---|---|---|"]
        for q in qs:
            cells = [str(q["num"]), q["reference"], q["question"],
                     q["recommendation"], RESP_MD]
            cells = [c.replace("|", "/").replace("\n", " ") for c in cells]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    (OUT / "CRITICAL_QUESTIONS.md").write_text("\n".join(lines))


def write_csv(groups):
    with open(OUT / "CRITICAL_QUESTIONS.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["#", "id", "subject", "reference", "question",
                    REC_HEAD, "why critical", "response",
                    "change_requested"])
        for name, qs in groups:
            for q in qs:
                w.writerow([q["num"], q["cid"], name, q["reference"], q["question"],
                            q["recommendation"], q.get("why_critical", ""),
                            "", ""])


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
    widths = [Inches(0.35), Inches(1.35), Inches(2.6), Inches(2.4), Inches(2.8)]
    for name, qs in groups:
        if not qs:
            continue
        doc.add_heading(name, level=2)
        t = doc.add_table(rows=1, cols=5)
        t.style = "Table Grid"
        t.autofit = False
        for i, h in enumerate(["#", "Reference", "Question", REC_HEAD, RESP_HEAD]):
            c = t.rows[0].cells[i]
            c.text = ""
            c.paragraphs[0].add_run(h).bold = True
        for q in qs:
            row = t.add_row().cells
            for i, v in enumerate([str(q["num"]), q["reference"], q["question"],
                                   q["recommendation"]]):
                row[i].text = v
            resp = row[4]
            resp.text = ""
            resp.paragraphs[0].add_run("\u2610 Accept").font.size = Pt(11)
            p = resp.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.add_run("\u2610 Change").font.size = Pt(11)
            p.add_run(" (write what should change):")
            for _ in range(6):
                resp.add_paragraph("")
        # Word reads cell widths, LibreOffice reads the grid: set both.
        for i, g in enumerate(t._tbl.tblGrid.findall(qn("w:gridCol"))):
            g.set(qn("w:w"), str(int(widths[i].inches * 1440)))
        for r in t.rows:
            r._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for i, c in enumerate(r.cells):
                c.width = widths[i]
        t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    doc.add_paragraph("")
    doc.add_paragraph("How to reply: for each question, tick Accept or Change in "
                      "the right-hand column. If you tick Change, write what "
                      "should change. If you do not reply, we will use our "
                      "recommendation.")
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
    attach_recommendation(groups)
    cmap = number(groups)
    write_md(groups)
    write_csv(groups)
    write_docx(groups)
    rows = write_log(data, cmap)
    print(f"critical: {len(cmap)}; log rows: {len(rows)}")


if __name__ == "__main__":
    main()
