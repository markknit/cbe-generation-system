#!/usr/bin/env python3
"""Build 'Recommended fixes for teacher review' (P1, 2026-12-10) from reviewed row files.

Reads  data/pre_post_assessments/recommended_fixes_2026-12-10/fixes_{bio,chem,phys,math}.json  (rows drafted
       from the lesson text, then read by P1) and the KICD rows below.
Writes data/pre_post_assessments/Recommended_Fixes_for_Teacher_Review_2026-12-10.docx
Nothing in the lesson plans or papers is changed. Run with the project venv:
    venv/bin/python3 scripts/build_recommended_fixes_doc.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import normalise_office  # noqa: E402

normalise_office.install()  # fixed build date, issue #30

from docx import Document  # noqa: E402
from docx.enum.section import WD_ORIENT  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.shared import Cm, Pt, RGBColor  # noqa: E402

SRC = ROOT / "data" / "pre_post_assessments" / "recommended_fixes_2026-12-10"
OUT = ROOT / "data" / "pre_post_assessments" / "Recommended_Fixes_for_Teacher_Review_2026-12-10.docx"
SUBJECTS = [("Biology", "bio"), ("Chemistry", "chem"), ("Physics", "phys"), ("Mathematics", "math")]
SEV_ORDER = {"SERIOUS": 0, "MODERATE": 1, "MINOR": 2}

# KICD variations: handling by type (written by P1 from the Build Logs; checked against the unit counts on disk).
KICD_ROWS = [
    {
        "id": "K1", "where": "Lesson counts below KICD: chem_1_2 (9 lessons, KICD 20), chem_1_3 (16, 30), chem_2_1 (8, 30), chem_3_1 (10, 30), bio_3_1 (8, 12), bio_3_2 (12, 24), bio_3_3 (12, 24), phys_1_1 (7, 19), phys_3_4 (9, 12). Above KICD: phys_4_2 (8, KICD 7). phys_3_3: 7 lessons but 520 minutes.",
        "found": "The units are shorter or longer than the KICD lesson count. The paper tests the unit as it is written.",
        "fix": "No change to the lesson plans. Add one sentence to each Teacher Guide: 'This unit has N lessons; KICD allows M. The test covers the unit as written.' For phys_3_3, ask the lesson owner whether 520 minutes for 7 lessons is intended.",
        "question": "Is the shorter (or longer) unit intended for each unit above, or should lessons be added before the test is used?",
        "label": "CONFIRM",
    },
    {
        "id": "K2", "where": "Numbering that differs inside the unit: chem_3_1 (unit title says 2.1, module and folder 3.1), chem_2_1 (unit says 2.2, module 2.1), phys_1_3 (unit says 1.4, module 1.3), phys_1_1 (unit says 1.1, KICD 1.2).",
        "found": "The printed sub-strand number in the unit text differs from the module number and folder.",
        "fix": "Change only the printed title and subtitle text to the KICD number (a label change, as in Round 2). Do not rename modules, folders or IDs. This waits for the Chemistry numbering decision (coordination issue 28); P1 will not act before that.",
        "question": "Can you confirm the KICD numbers: Acids and Bases 2.1, Introduction to Salts 2.2, Temperature and Thermal Expansion 1.4, Pressure 1.2?",
        "label": "CONFIRM",
    },
    {
        "id": "K3", "where": "Content taught beyond the KICD list: flame colours and Hund's rule (chem_1_2), diode (phys_3_3), ATP, NADPH, thylakoid (bio_2_1), elastic potential energy (phys_1_2, phys_1_4), domestic wiring and kWh (phys_3_2), CFC chemistry and the Montreal Protocol (phys_4_1).",
        "found": "The lesson plans teach these; KICD does not list them. Mark decided on 6 December that the paper may test an idea the lesson plans teach and assess, with one line each.",
        "fix": "Keep the teaching. Label each as 'Extension (not in KICD)' in the lesson text where it is not already labelled. Keep one paper line each only where the lesson plan assesses it.",
        "question": "For each, keep as a labelled extension, or remove from the lesson?",
        "label": "CONFIRM",
    },
    {
        "id": "K4", "where": "KICD content little taught or not tested: packaging labels (bio_1_2), amphibians and birds (bio_3_3), pressure-flow mechanism (bio_2_2), the three stomatal theories (bio_2_3), modulation (phys_2_1), balanced equations for Groups I, II, VII (chem_1_5), sulphuric (VI) acid and sodium carbonate in the strength comparison (chem_3_1 L8), net ionic equations (chem_2_1).",
        "found": "The unit gives these little or no teaching time, or the paper has no room for a line.",
        "fix": "No lesson change in this round. List them as candidates for a second paper form. If teachers want any taught first, add one short teaching line to the named lesson.",
        "question": "Which of these must a paper show, and which can wait for a second form?",
        "label": "CONFIRM",
    },
    {
        "id": "K5", "where": "KICD wording against the unit: saprophyte 'in plants' but the unit uses a mushroom (bio_2_1); the aphid for piercing and sucking but KICD names the mosquito and tsetse fly (bio_3_1); 'dissociation' but the unit says 'break up into ions' (chem_3_1); 'lightning arrestor' against 'lightning conductor' (phys_3_4); qualitative treatment only but the unit uses numbers (phys_2_1); KICD lists organelles as the lowest level but the unit hierarchy starts at the cell (bio_1_3 L10).",
        "found": "Small differences between KICD words and the unit's words.",
        "fix": "Add the KICD word beside the unit's word where it is cheap: 'dissociate (break up into ions)'; 'lightning conductor (also called a lightning arrestor)'; add 'organelles' as the first level in bio_1_3 L10; add one line in bio_2_1 saying fungi are not plants but KICD includes saprophytic nutrition. For phys_2_1 label the numerical examples 'extension'. Keep the aphid example and add the mosquito in bio_3_1.",
        "question": "Do you agree with each wording change?",
        "label": "CONFIRM",
    },
]


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_cell(cell, text, bold=False, size=8.5, color=None):
    cell.text = ""
    paras = str(text).split("\n")
    for i, t in enumerate(paras):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(t)
        r.font.name = "Arial"
        r.font.size = Pt(size)
        r.bold = bold
        if color:
            r.font.color.rgb = RGBColor.from_string(color)


def heading(doc, text, size=12, bold=True, color="1F3864", before=10):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(size)
    r.bold = bold
    r.font.color.rgb = RGBColor.from_string(color)
    return p


def para(doc, text, size=9, bold=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(size)
    r.bold = bold
    return p


WIDTHS = [1.2, 3.6, 6.2, 6.6, 4.2, 3.4]  # cm, landscape A4 (usable about 25 cm)


def table(doc, rows):
    hdr = ["#", "Where", "What we found", "Recommended fix", "Question for you", "Your response (Agree / Change / Comment)"]
    t = doc.add_table(rows=1, cols=6)
    t.style = "Table Grid"
    t.autofit = False
    for i, h in enumerate(hdr):
        set_cell(t.rows[0].cells[i], h, bold=True, size=8.5)
        shade(t.rows[0].cells[i], "D9E2F3")
    tr = t.rows[0]._tr
    trPr = tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)
    for r in rows:
        cells = t.add_row().cells
        found = f"[{r['label']}] {r['found']}"
        vals = [r["id"], r["where"], found, r["fix"], r["question"], ""]
        for i, v in enumerate(vals):
            set_cell(cells[i], v, bold=(i == 0))
    for row in t.rows:
        for i, w in enumerate(WIDTHS):
            row.cells[i].width = Cm(w)
    return t


def load():
    out = {}
    for name, key in SUBJECTS:
        f = SRC / f"fixes_{key}.json"
        out[name] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []
    return out


def main():
    data = load()
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Cm(1.9))
    st = doc.styles["Normal"]
    st.font.name = "Arial"
    st.font.size = Pt(9)

    heading(doc, "Grade 10: critical items found while building the pre/post tests, with recommended fixes", 15, before=0)
    para(doc, "Biology, Chemistry, Physics and Mathematics. Prepared by Claude (AI), proposed for teacher review. 10 December 2026. DRAFT: not yet sent.", 9)

    heading(doc, "How to use this document", 11)
    for t in [
        "Each row is one item that needs a decision before a pre/post test or lesson plan is used. We read the lesson text, found the problem and wrote a recommended fix.",
        "In the last column mark Agree (use our fix), Change (type what you want) or Comment. If you have no change, 'Agree' is enough.",
        "Nothing here has been changed in the lesson plans or the tests yet. We change them only after your answer.",
        "Items marked CONFIRM depend on your knowledge of your school, lab or learners; we could not settle them from the documents. Items marked CHECKED were verified against the lesson text, for example by recomputing the numbers.",
        "Most items are problems in the lesson plans, not in the tests. The tests were built to avoid them. Where an item is about a test answer key, it says so.",
        "SERIOUS: a safety risk, a science error, or an invented fact stated as true. Please answer these first. MODERATE: two lessons disagree, or a lesson is hard to teach as written. MINOR: wording or labels.",
    ]:
        para(doc, "• " + t)

    # counts
    heading(doc, "Counts", 11)
    sev = ["SERIOUS", "MODERATE", "MINOR"]
    ct = doc.add_table(rows=1, cols=5)
    ct.style = "Table Grid"
    for i, h in enumerate(["Subject", "Serious", "Moderate", "Minor", "Total"]):
        set_cell(ct.rows[0].cells[i], h, bold=True)
        shade(ct.rows[0].cells[i], "D9E2F3")
    tot = Counter()
    for name, _ in SUBJECTS:
        rows = [r for r in data[name] if r.get("verdict", "").startswith(("CONFIRMED", "PARTLY"))]
        c = Counter(r["severity"] for r in rows)
        cells = ct.add_row().cells
        for i, v in enumerate([name, c["SERIOUS"], c["MODERATE"], c["MINOR"], len(rows)]):
            set_cell(cells[i], v)
        tot.update(c)
        tot["n"] += len(rows)
    cells = ct.add_row().cells
    for i, v in enumerate(["KICD variations (section 5)", "", "", "", len(KICD_ROWS)]):
        set_cell(cells[i], v)
    cells = ct.add_row().cells
    for i, v in enumerate(["Total", tot["SERIOUS"], tot["MODERATE"], tot["MINOR"], tot["n"] + len(KICD_ROWS)]):
        set_cell(cells[i], v, bold=True)

    for n, (name, _) in enumerate(SUBJECTS, 1):
        rows = [r for r in data[name] if r.get("verdict", "").startswith(("CONFIRMED", "PARTLY"))]
        rows.sort(key=lambda r: (SEV_ORDER[r["severity"]], r["id"]))
        heading(doc, f"{n}. {name}", 13)
        if not rows:
            para(doc, "No rows.")
            continue
        for s in sev:
            sr = [r for r in rows if r["severity"] == s]
            if sr:
                heading(doc, f"{name}: {s.capitalize()} ({len(sr)})", 10.5, color="404040", before=6)
                table(doc, sr)
        nf = [r for r in data[name] if not r.get("verdict", "").startswith(("CONFIRMED", "PARTLY"))]
        if nf:
            heading(doc, f"{name}: reported but not confirmed", 10.5, color="404040", before=6)
            for r in nf:
                para(doc, f"{r['id']} ({r['module']}): {r['found']}", 8.5)

    heading(doc, "5. KICD variations (handled by type)", 13)
    para(doc, "These are differences between KICD and the units. They are not errors in the tests. We propose how to record or handle each type.")
    table(doc, KICD_ROWS)

    heading(doc, "6. Not covered here", 11)
    para(doc, "General review questions in the full pre/post register (fairness of wording, 'should learners recall the formula', 'is exact data acceptable') are not repeated here; they are in the register and carry no recommended fix because they are your judgement. Maths Essential-paper questions are on hold while the Maths pilot is Core only.")

    doc.save(OUT)
    print("wrote", OUT, "rows:", tot["n"], "+", len(KICD_ROWS), "KICD")


if __name__ == "__main__":
    main()
