#!/usr/bin/env python3
"""Shared engine for the Maths pre/post v3 sets (Core about 35 min + Essential 30 min, one 40-minute lesson papers, one test per sub-strand).
Generalised from prepost_v3_math_1_2.py (the pilot builder, untouched). A unit file (prepost_v3_<module>.py) holds the unit data
(items, codes, notes) and calls engine.main(sys.modules[__name__]). Writes six docx and a codes JSON, deterministically.
Run a unit builder from the repo root:  venv/bin/python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_<module>.py"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import os, sys, json, math
from datetime import date
import docx
from docx.shared import Pt, Emu, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import prepost_math_figures as FIG   # sketches (teacher reply r3 #8); modules without figures are unchanged
T_NOTE = "Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test if most learners cannot finish."   # teacher reply r3 #1

ROOT = "/home/markk/ares/cbe-generation-system/"
PINK = "CF128C"; BOXFILL = "E8F7FB"; GREY = "F2F2F2"
import attribution_ooxml as _ATTR   # Level 3 footer from config/attribution.yaml (2026-12-16; was hard-coded)
FOOTER_TXT = _ATTR.load()["footer"] + " · Page "
BUILD_DATE = "8 December 2026"
LET = "ABCD"
S = None   # the unit spec module, set by main()

def mcq(code, paper, stem, opts, outcome, lessons, note=""):
    key = [i for i, o in enumerate(opts) if o[1] is None]
    assert len(opts) == 4 and len(key) == 1, code
    return dict(code=code, kind="mcq", paper=paper, stem=stem, opts=opts, key=key[0], outcome=outcome, lessons=lessons, note=note)
def tf(code, paper, stem, lines, outcome, lessons):
    return dict(code=code, kind="tf", paper=paper, stem=stem, lines=lines, outcome=outcome, lessons=lessons)
def asn(code, paper, stem, ans, wrong, outcome, lessons):
    return dict(code=code, kind="asn", paper=paper, stem=stem, ans=ans, wrong=wrong, outcome=outcome, lessons=lessons)
def w2(outcome, lessons):
    return dict(code="W2", kind="w2", paper="both", outcome=outcome, lessons=lessons)

def in_paper(it, p): return it["paper"] == "both" or it["paper"] == p
def paper_label(it): return {"both": "Both", "core": "Core only", "ess": "Essential only"}[it["paper"]]
def nlines(it): return {"tf": len(it.get("lines", []))}.get(it["kind"], 0 if it["kind"] == "w2" else 1)
def paper_codes(p): return [c for _, cs in S.PAPERS[p]["sections"] for c in cs]
def lines(p): return sum(nlines(S.BY[c]) for c in paper_codes(p))
def points(p): return lines(p) + 3
ROM = "i ii iii iv v vi".split()

def verify():
    errs = []; BY = S.BY; CODE_IDS = [c[0] for c in S.CODES]
    for p in S.PAPERS:
        codes = paper_codes(p); L, P = lines(p), points(p)
        if L * 100 < 85 * P: errs.append(f"{p}: circled lines {L} < 85% of {P}")
        if not all(in_paper(BY[c], p) for c in codes): errs.append(f"{p}: item not in paper")
        allp = [it["code"] for it in S.ITEMS if in_paper(it, p)]
        if sorted(allp) != sorted(codes): errs.append(f"{p}: section lists differ from items {set(allp) ^ set(codes)}")
        letters = [LET[BY[c]["key"]] for c in codes if BY[c]["kind"] == "mcq"]
        for l in LET:
            if letters.count(l) * 100 > 35 * len(letters): errs.append(f"{p}: letter {l} {letters.count(l)}/{len(letters)} > 35%")
        a = [BY[c]["ans"] for c in codes if BY[c]["kind"] == "asn"]
        if len(a) < 3 or "Sometimes" not in a or not ({"Always", "Never"} & set(a)): errs.append(f"{p}: ASN set {a}")
    seen = set()
    for it in S.ITEMS:
        if it["code"] in seen: errs.append("dup code " + it["code"])
        seen.add(it["code"])
        if it["kind"] == "mcq":
            for t, c in it["opts"]:
                if c is not None and c not in CODE_IDS: errs.append(f"{it['code']}: bad code {c}")
            if it["code"] == "W1": continue
            texts = [t for t, _ in it["opts"]]
            if len(set(texts)) != 4: errs.append(f"{it['code']}: duplicate options")
            ls_ = sorted(len(t) for t in texts)
            if len(texts[it["key"]]) == ls_[-1] and ls_[-1] > ls_[-2]:
                errs.append(f"{it['code']}: correct option is the longest")
            low = " ".join(texts + [it["stem"]]).lower()
            if "all of the above" in low or "none of the above" in low or " NOT " in it["stem"]: errs.append(f"{it['code']}: banned wording")
            if "calculator" in low and "no calculator" not in low: errs.append(f"{it['code']}: calculator word")
        if it["kind"] == "tf":
            for t, a, c in it["lines"]:
                if c not in CODE_IDS: errs.append(f"{it['code']}: bad code {c}")
        if it["kind"] == "asn" and it["wrong"] not in CODE_IDS: errs.append(f"{it['code']}: bad code")
    ranks = {}
    for c, vals in S.NUM.items():
        k = BY[c]["key"]; r = sorted(vals).index(vals[k]); ranks[c] = r
        if len(set(vals)) != 4: errs.append(f"{c}: numeric options not distinct")
        if r in (0, 3): errs.append(f"{c}: correct value is extreme by rank")
    nm = set(c for c, _, _ in [(x[0], 0, 0) for x in S.CODES if x[0].startswith("M")])
    if len(nm) > 9: errs.append("more than 9 M codes")
    S.check()
    return errs, ranks

# ------------------------------------------------------------------ docx primitives
def _fonts(rpr_parent, name="Calibri"):
    rpr = rpr_parent
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), name)

def new_doc(header_text=None):
    header_text = header_text or S.HEADER_TXT
    d = docx.Document()
    s = d.sections[0]
    s.page_width, s.page_height = Emu(11906 * 635), Emu(16838 * 635)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Emu(1134 * 635)
    s.header_distance = s.footer_distance = Emu(708 * 635)
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11); _fonts(st.element.get_or_add_rPr())
    st.paragraph_format.space_after = Pt(4); st.paragraph_format.line_spacing = 1.1
    for name, sz in (("Title", 20), ("Heading 1", 15), ("Heading 2", 13), ("Heading 3", 11.5)):
        h = d.styles[name]; h.font.name = "Calibri"; h.font.size = Pt(sz); h.font.bold = True
        h.font.color.rgb = RGBColor.from_string(PINK if name != "Title" else "000000"); _fonts(h.element.get_or_add_rPr())
        h.paragraph_format.space_before = Pt(10); h.paragraph_format.space_after = Pt(4); h.paragraph_format.keep_with_next = True
    for name in ("List Bullet", "List Paragraph"):
        h = d.styles[name]; h.font.name = "Calibri"; _fonts(h.element.get_or_add_rPr())
    hp = s.header.paragraphs[0]; hp.text = ""; r = hp.add_run(header_text); r.font.size = Pt(9); r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
    fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _ATTR.append_python_docx_runs(fp, _ATTR.footer_segments() + [(" · Page ", None)], font="Calibri", size_pt=9)
    r2 = fp.add_run(); r2.font.size = Pt(9)
    for t, txt in (("begin", None), (None, " PAGE "), ("end", None)):
        if t:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t); r2._r.append(e)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; r2._r.append(e)
    return d

def run(p, text, bold=False, italic=False, size=None, color=None):
    r = p.add_run(text); r.bold = bold or None; r.italic = italic or None
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return r

def para(d, text="", bold=False, italic=False, size=None, color=None, style=None, after=None, before=None, align=None, keep=False, indent=None):
    p = d.add_paragraph(style=style)
    if text: run(p, text, bold, italic, size, color)
    pf = p.paragraph_format
    if after is not None: pf.space_after = Pt(after)
    if before is not None: pf.space_before = Pt(before)
    if align == "center": p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if keep: pf.keep_with_next = True
    if indent is not None: pf.left_indent = Emu(indent * 635)
    return p

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), fill); tcPr.append(sh)

def borders(tbl, color="000000", sz=4):
    tblPr = tbl._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:val"), "single"); x.set(qn("w:sz"), str(sz)); x.set(qn("w:space"), "0"); x.set(qn("w:color"), color); b.append(x)
    tblPr.append(b)

def cell_margins(tbl, top=50, left=90, bottom=50, right=90):
    tblPr = tbl._tbl.tblPr; m = OxmlElement("w:tblCellMar")
    for e, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:w"), str(v)); x.set(qn("w:type"), "dxa"); m.append(x)
    tblPr.append(m)

def set_cols(t, widths):
    for col, w in zip(t.columns, widths): col.width = Emu(w * 635)
    for r in t.rows:
        for c, w in zip(r.cells, widths): c.width = Emu(w * 635)

def no_split(row):
    trPr = row._tr.get_or_add_trPr(); x = OxmlElement("w:cantSplit"); trPr.append(x)

def table(d, header, rows, widths, size=9.5, hdr_fill=GREY, bold_first_col=False):
    t = d.add_table(rows=1 + len(rows) if header else len(rows), cols=len(widths))
    t.alignment = WD_TABLE_ALIGNMENT.LEFT; t.autofit = False
    borders(t, "7F7F7F"); cell_margins(t)
    allrows = ([header] if header else []) + rows
    for ri, vals in enumerate(allrows):
        row = t.rows[ri]; no_split(row)
        for ci, v in enumerate(vals):
            c = row.cells[ci]; c.width = Emu(widths[ci] * 635)
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
            hdr = header and ri == 0
            run(p, str(v), bold=bool(hdr or (bold_first_col and ci == 0)), size=size)
            if hdr: shade(c, hdr_fill)
    set_cols(t, widths)
    if header:
        trPr = t.rows[0]._tr.get_or_add_trPr(); x = OxmlElement("w:tblHeader"); trPr.append(x)
    para(d, "", after=2)
    return t

def title_box(d, title, lines_, mins_line=None):
    t = d.add_table(rows=1, cols=1); t.autofit = False; borders(t, "BFBFBF"); cell_margins(t, 80, 120, 80, 120)
    c = t.rows[0].cells[0]; c.width = Emu(9638 * 635); shade(c, BOXFILL)
    p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; run(p, title, bold=True, size=15)
    for i, (txt, kw) in enumerate(lines_):
        q = c.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER; q.paragraph_format.space_after = Pt(2)
        run(q, txt, **kw)
    para(d, "", after=0)

def heading(d, text, kind=1): return d.add_paragraph(text, style=f"Heading {kind}")

def section_head(d, text):
    p = para(d, text, bold=True, size=13, color=PINK, before=11, after=4, keep=True)
    return p

def stem(d, code, text):
    p = para(d, "", before=5, after=3, keep=True)
    run(p, code + "  ", bold=True); run(p, text); return p

def optline(d, letter, text, keep=True):
    p = para(d, "", after=2, keep=keep, indent=500)
    run(p, f"{letter}.  ", bold=True); run(p, text); return p


# ------------------------------------------------------------------ question booklets
INSTR = "DO NOT WRITE IN THIS BOOKLET. Mark all your answers on the answer sheet."
def booklet(pk):
    P = S.PAPERS[pk]; d = new_doc(); BY = S.BY
    title_box(d, f"{S.TITLE_SUB}: Unit Test ({P['long']})", [
        (INSTR, dict(bold=True, color=PINK)),
        (f"Time: {P['mins']} minutes.  No calculators or mathematical tables are needed.  You may use the back of the answer sheet for working.  Answer every question; if you are not sure, make your best guess.", {}),
        *([(FIG.note(S.MODULE, [c for _, cs in P["sections"] for c in cs]), dict(size=10))] if FIG.note(S.MODULE, [c for _, cs in P["sections"] for c in cs]) else []),
        ("Question numbers are fixed codes. Some numbers are skipped on purpose.", dict(italic=True, size=10))])
    for si, (sname, codes) in enumerate(P["sections"], 1):
        section_head(d, f"Section {si}: {sname}")
        if sname.startswith("Always"):
            para(d, "For each statement, decide whether it is ALWAYS true, SOMETIMES true, or NEVER true.", after=3, keep=True)
            para(d, "ALWAYS means true for every case. SOMETIMES means true for some cases and false for others. NEVER means false for every case.", after=3, keep=True)  # meaning line (Mark via P0, 2026-12-10)
        for c in codes:
            it = BY[c]
            if c == "W1":
                W = S.W1
                para(d, W["intro"], after=3, keep=True); FIG.add(d, S.MODULE, "W1")
                t = d.add_table(rows=2, cols=2); t.autofit = False; borders(t, "000000"); cell_margins(t)
                for ci, (h, ls) in enumerate(W["cols"]):
                    c0 = t.rows[0].cells[ci]; c0.width = Emu(4819 * 635); shade(c0, GREY); run(c0.paragraphs[0], h, bold=True)
                    c1 = t.rows[1].cells[ci]; c1.width = Emu(4819 * 635)
                    c1.paragraphs[0].text = ""; run(c1.paragraphs[0], ls[0]); c1.paragraphs[0].paragraph_format.space_after = Pt(1)
                    for ln in ls[1:]:
                        q = c1.add_paragraph(); q.paragraph_format.space_after = Pt(1); run(q, ln)
                for r in t.rows: no_split(r)
                set_cols(t, (4819, 4819)); para(d, "", after=2, keep=True)
                stem(d, "W1", "Who is right?")
                for i, (tx, _) in enumerate(it["opts"]): optline(d, LET[i], tx, keep=i < 3)
            elif it["kind"] == "mcq":
                stem(d, c, it["stem"]); FIG.add(d, S.MODULE, c)
                for i, (tx, _) in enumerate(it["opts"]): optline(d, LET[i], tx, keep=i < 3)
            elif it["kind"] == "tf":
                stem(d, c, it["stem"]); FIG.add(d, S.MODULE, c)
                for i, (tx, _, _) in enumerate(it["lines"]):
                    p = para(d, "", after=2, keep=i < len(it["lines"]) - 1, indent=500); run(p, f"{ROM[i]}.  ", bold=True); run(p, tx)
            elif it["kind"] == "asn":
                stem(d, c, it["stem"])
            elif it["kind"] == "w2":
                p = para(d, "", before=6, after=3); run(p, "W2  ", bold=True)
                run(p, "On your answer sheet: (i) Explain the mistake the other learner made. (ii) Show how you could check that your answer is correct.")
    para(d, "")
    para(d, "End of test. Check that your assessment ID is on your answer sheet.", italic=True)
    return d

# ------------------------------------------------------------------ answer sheets
def answer_sheet(pk):
    P = S.PAPERS[pk]; d = new_doc(); BY = S.BY
    para(d, f"ANSWER SHEET  ·  {S.TITLE_SUB}  ·  {P['long']}", bold=True, size=13, after=6)
    t = d.add_table(rows=1, cols=4); t.autofit = False; borders(t, "7F7F7F"); cell_margins(t, 90, 90, 90, 90)
    for c, w, txt in zip(t.rows[0].cells, (3000, 2900, 1700, 2038), ("Name: ________________", "Assessment ID: _______", "Class: ________", "☐ PRE    ☐ POST")):
        c.width = Emu(w * 635); run(c.paragraphs[0], txt)
    set_cols(t, (3300, 2700, 1700, 1938))
    para(d, "", after=2)
    para(d, "Circle ONE answer for each line. Use the back of this sheet for working.", size=10, after=4)
    ents = []
    for _, codes in P["sections"]:
        for c in codes:
            it = BY[c]
            if it["kind"] == "w2": continue
            if it["kind"] == "tf": ents.append((c, "    ".join(f"{ROM[i]}. T F" for i in range(len(it["lines"])))))
            elif it["kind"] == "asn": ents.append((c, "Always   Sometimes   Never"))
            else: ents.append((c, "A     B     C     D"))
    rows = [ents[i:i + 2] for i in range(0, len(ents), 2)]
    t = d.add_table(rows=len(rows), cols=4); t.autofit = False; borders(t, "7F7F7F"); cell_margins(t, 120, 90, 120, 90)
    for r, pair in zip(t.rows, rows):
        no_split(r)
        for k in range(2):
            ci = 2 * k; wc, wa = (700, 4119)
            r.cells[ci].width = Emu(wc * 635); r.cells[ci + 1].width = Emu(wa * 635)
            if k < len(pair):
                run(r.cells[ci].paragraphs[0], pair[k][0], bold=True)
                run(r.cells[ci + 1].paragraphs[0], pair[k][1], size=11 if "T F" not in pair[k][1] else 9.5)
    set_cols(t, (700, 4119, 700, 4119))
    para(d, "", after=6)
    para(d, f"For the teacher:  Score (out of {points(pk)}) ________     Marked by ________", size=10)
    pb = d.add_paragraph(); pb.add_run().add_break(WD_BREAK.PAGE)
    para(d, f"{S.TITLE_SUB}  ·  {P['long']}  ·  Page 2 (W2)", bold=True, size=12, after=2)
    para(d, "Name: ______________________    Assessment ID: _________", size=10, after=6)
    p = para(d, "", after=4); run(p, "W2  ", bold=True)
    run(p, "(i) What mistake did the other learner make?   (ii) How could you check your answer?")
    t = d.add_table(rows=2, cols=1); t.autofit = False; borders(t, "000000"); cell_margins(t, 80, 120, 80, 120)
    for r, lab in zip(t.rows, ("(i)", "(ii)")):
        r.cells[0].width = Emu(9638 * 635); run(r.cells[0].paragraphs[0], lab, bold=True)
        trPr = r._tr.get_or_add_trPr(); h = OxmlElement("w:trHeight"); h.set(qn("w:val"), str(4200)); h.set(qn("w:hRule"), "atLeast"); trPr.append(h)
        no_split(r)
    set_cols(t, (9638,))
    return d

# ------------------------------------------------------------------ teacher guide
def cut(n):
    ex = -(-n * 80 // 100); me = -(-n * 60 // 100); ap = -(-n * 40 // 100)
    return (f"{ex}–{n}", f"{me}–{ex-1}", f"{ap}–{me-1}", f"0–{ap-1}")

def key_cells(it):
    k = it["kind"]
    if k == "mcq":
        wrong = "   ".join(f"{LET[i]}: {c}" for i, (_, c) in enumerate(it["opts"]) if c is not None)
        return f"{LET[it['key']]}  ({it['opts'][it['key']][0]})", wrong
    if k == "tf":
        corr = "   ".join(f"{ROM[i]} {a}" for i, (_, a, _) in enumerate(it["lines"]))
        wrong = "   ".join(f"{ROM[i]}: {c}" for i, (_, _, c) in enumerate(it["lines"]))
        return corr, wrong
    if k == "asn":
        others = {"Always": "Sometimes or Never", "Sometimes": "Always or Never", "Never": "Always or Sometimes"}[it["ans"]]
        return it["ans"], f"{others}: {it['wrong']}"
    return "Written: rubric in Section 6", "—"

def sec_lines(pk, prefix):
    for sname, codes in S.PAPERS[pk]["sections"]:
        if sname.startswith(prefix): return sum(nlines(S.BY[c]) for c in codes)
    raise KeyError(prefix)

def teacher_guide():
    d = new_doc(); BY = S.BY
    para(d, "PILOT v3 DRAFT FOR REVIEW. Not approved. Not yet timed with learners.", bold=True, size=10, color=PINK, after=2)
    d.add_paragraph(f"Teacher Guide: {S.TITLE_SUB} Pre/Post Assessment", style="Title")
    para(d, f"Grade 10 Mathematics  ·  Core and Essential  ·  KICD Sub-Strand {S.KICD_ID} {S.TITLE_SUB}  ·  Unit ID {S.UNIT_ID}", after=6)
    cl, el = lines("core"), lines("ess")
    heading(d, "1  Before you start")
    para(d, f"The pretest and posttest are the SAME test. Learners take it before the first lesson of {S.TITLE_SUB} and again after the last lesson ({len(S.LESSONS)} lessons). One test covers this one sub-strand.")
    heading(d, "Two papers: Core and Essential", 2)
    for t in (f"Core Mathematics learners sit the Core paper: {cl} lines to circle plus one short written answer, about 35 minutes.",
              f"Essential Mathematics learners sit the Essential paper: {el} lines to circle plus the same written answer, 30 minutes.",
              "Most questions appear on BOTH papers with the same code. Those shared questions let SeaVuria compare growth in Core and Essential classes on the same skills. " + S.PAPER_NOTE):
        para(d, t, style="List Paragraph")
    heading(d, "Timing (one 40-minute lesson)", 2)   # teacher reply r3 #1
    table(d, ["Time", "What happens"], [
        ["3 minutes", "Hand out booklets and answer sheets. Learners write name, assessment ID and class, and tick PRE or POST."],
        ["About 35 min (Core) / 30 min (Essential)", "Silent work. No calculators or tables are needed; every question can be done with pen and paper. Keep it the same for every class, both times."],
        ["2 minutes", "Collect answer sheets and booklets separately. Keep the booklets."]], [2600, 7038])
    para(d, T_NOTE, after=4)   # teacher reply r3 #1: one 40-minute lesson, record the minutes
    for t in ("Say before the pretest: “This is not for marks. It shows what you know now. Answer honestly, even if you are guessing. You will take it again at the end to see how much you have grown.”",
              S.NOT_TESTED,
              "The timings are not yet tested with learners (estimate: Core about 25 to 30 minutes, Essential about 20 to 25 minutes of work)."):
        para(d, t, style="List Paragraph")
    heading(d, "How the questions work", 2)
    for t in S.HOW_BULLETS: para(d, t, style="List Paragraph")
    heading(d, "Question map", 2)
    rows = [[it["code"], paper_label(it), it["outcome"], it["lessons"]] for it in S.ITEMS]
    table(d, ["Code", "Paper", "KICD / unit outcome", f"Lessons ({S.MODULE})"], rows, [900, 1900, 3600, 3238])
    para(d, S.MAP_NOTE, size=9.5)
    heading(d, "2  Question-by-question notes")
    for h, a, b, c in S.NOTES:
        heading(d, h, 3)
        table(d, None, [["What it checks", a], ["Watch for", b], ["If many miss it", c]], [2200, 7438], bold_first_col=True)
    heading(d, "3  Answer key")
    para(d, "The code shows the misconception each wrong answer suggests (Section 4).")
    rows = []
    for it in S.ITEMS:
        a, b = key_cells(it); rows.append([it["code"], paper_label(it), a, b])
    table(d, ["Code", "Paper", "Correct answer", "If wrong, it suggests…"], rows, [800, 1500, 3500, 3838], size=9)
    heading(d, "4  Using the pretest (do not grade it)")
    para(d, "Most learners will get many questions wrong on the pretest; that is expected. Count the misconception codes to decide where to slow down.")
    rows = [[c, txt, area, ""] for c, txt, area in S.CODES]
    table(d, ["Code", "What the learner thinks", "Area", "Number of learners"], rows, [800, 5700, 1700, 1438], size=9)
    heading(d, "5  Levels (KICD rubric language)")
    para(d, S.LEVEL_INTRO)
    table(d, ["KICD level", "Share correct"], [["Exceeds Expectations", "80% or more"], ["Meets Expectations", "60–79%"],
                                                ["Approaches Expectations", "40–59%"], ["Below Expectations", "Below 40%"]], [4000, 5638])
    para(d, "Number of points for each level on this test:", bold=True, after=2, keep=True)
    secs = [(lab, sec_lines(pk, pre)) for lab, pk, pre in S.LEVEL_SECS]
    secs += [(f"Whole paper, Core ({points('core')} points)", points("core")), (f"Whole paper, Essential ({points('ess')} points)", points("ess"))]
    table(d, ["Section", "Exceeds", "Meets", "Approaches", "Below"], [[n] + list(cut(x)) for n, x in secs], [3600, 1500, 1500, 1500, 1538])
    para(d, "These cut-offs are SeaVuria suggestions, not official KICD figures.")
    heading(d, "6  Grading the posttest")
    para(d, f"One point per line circled correctly. W2 is out of 3. Core paper: {points('core')} points ({cl} circled). Essential paper: {points('ess')} points ({el} circled).")
    heading(d, "W2 rubric (3 points)", 3)
    for t in S.W2_RUBRIC: para(d, t, style="List Paragraph")
    para(d, "A learner who chose the wrong learner in W1 can still earn the check point.")
    return d

# ------------------------------------------------------------------ build log
def build_log(ranks):
    d = new_doc("For SeaVuria only. Not for teachers or schools."); BY = S.BY
    para(d, "For SeaVuria only. Not for teachers or schools.", bold=True, color=PINK, size=10, after=2)
    para(d, f"Build Log: {S.TITLE_SUB} Pre/Post Assessment (v3, Mathematics, Core / Essential format)", bold=True, size=15, after=2)
    para(d, f"Mathematics Grade 10  ·  KICD Sub-Strand {S.KICD_ID} {S.TITLE_SUB} (repo module {S.MODULE}, folder {S.FOLDER})  ·  Unit ID {S.UNIT_ID}  ·  Built by Claude (P1), {BUILD_DATE}", after=6)
    cl, el = lines("core"), lines("ess")
    heading(d, "1  Files used")
    table(d, ["Input", "File and notes"], [
        ["Unit ID", f"{S.UNIT_ID} (META.unitId in generators/data/{S.MODULE}_data.js). Printed in the Teacher Guide header and here (permanent-ID rule)."],
        ["Build Guide", "PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4.docx (NOT APPROVED, 8 December 2026): one test per sub-strand, Core and Essential papers, the sample’s question types."],
        ["Model", "The math_1_2 pilot (data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v3/) for layout and checker conventions. Every question here is new, written for this sub-strand."],
        ["Unit", f"generators/data/{S.MODULE}_data.js ({len(S.LESSONS)} lessons). Read only. data/outputs/ was not read."]] + S.FILES_ROWS + [
        ["Builder", f"data/cfu_pilot_2026-12-06/source/prepost_v3_{S.MODULE}.py with the shared prepost_v3_math_engine.py (writes all six files; codes in prepost_v3_{S.MODULE}_codes.json). It runs the rule checks of Section 7 on every build and stops on any failure."]], [1900, 7738])
    heading(d, "2  KICD coverage")
    para(d, S.KICD_PARA)
    table(d, ["KICD item", "Unit lessons", "Tested?", "Questions"], S.KICD_ROWS, [3400, 1200, 3300, 1738], size=9)
    heading(d, "3  Questions and misconceptions")
    shared = ", ".join(it["code"] for it in S.ITEMS if it["paper"] == "both")
    for t in [f"Core paper: {cl} circled lines + W2 (3 points) = {points('core')} points. Essential paper: {el} circled lines + W2 = {points('ess')} points. Both are at least 85% circled ({cl}/{points('core')} = {100*cl/points('core'):.1f}%, {el}/{points('ess')} = {100*el/points('ess'):.1f}%).",
              "Sections in order: " + "; ".join(n for n, _ in S.PAPERS["core"]["sections"]) + ". W2 is the one written item, 3 points.",
              "Shared by both papers (same code, same stem and options): " + shared + ".",
              "Core only: " + ", ".join(it["code"] for it in S.ITEMS if it["paper"] == "core") + ". Essential only: " + ", ".join(it["code"] for it in S.ITEMS if it["paper"] == "ess") + ".",
              S.CODE_ORIGIN,
              "Question types follow the guide: diagnostic multiple choice, a “Which working…?” item, True/False where a set of statements fits, Always / Sometimes / Never (key set has Sometimes AND Always or Never on both papers), Who Is Right? (W1 and W2).",
              S.REAL_LIFE,
              FIG.buildlog_line(S.MODULE, "Diagrams: none. Every figure is described in words or by coordinates. Black and white only; no colour-dependent item."),
              "Rank rule: the correct numeric value is never the largest or smallest option (rank among the four, 1 = smallest): " + ", ".join(f"{c} {r+1}" for c, r in sorted(ranks.items())) + ". No option is “all/none of the above”; no capital NOT in a stem; British spelling."] + S.MISC_BULLETS:
        para(d, t, style="List Bullet")
    heading(d, "Answer letters", 3)
    for pk in ("core", "ess"):
        codes = [c for c in paper_codes(pk) if BY[c]["kind"] == "mcq"]
        seq = "".join(LET[BY[c]["key"]] for c in codes); n = len(codes)
        sh = ", ".join(f"{l} {seq.count(l)}/{n} = {100*seq.count(l)/n:.0f}%" for l in LET)
        asnk = ", ".join(c + " " + BY[c]["ans"] for c in paper_codes(pk) if BY[c]["kind"] == "asn")
        tfk = "; ".join(f"{it['code']} keys " + ", ".join(f"{ROM[i]} {a}" for i, (_, a, _) in enumerate(it["lines"])) for it in S.ITEMS if it["kind"] == "tf" and in_paper(it, pk))
        para(d, f"{S.PAPERS[pk]['name']} ({n} lettered lines: {', '.join(codes)}): {seq}. Shares: {sh}. No letter is above 35%. Always / Sometimes / Never keys ({asnk})." + (" " + tfk + "." if tfk else ""), style="List Bullet")
    heading(d, "4  Unit problems found (recorded, not corrected; the unit is not changed)")
    for t in S.PROBS: para(d, t, style="List Bullet")
    heading(d, "5  Assumptions and cautious choices")
    size_txt = (f"ASSUMPTION: size. Guide v0.4 resolves the size rule in the pilot: circled lines at least 85% of points, so with a 3-point written item at least 17 circled lines. This build has Core {cl} lines ({points('core')} points, about 35 minutes) and Essential {el} lines ({points('ess')} points, 30 minutes). The leads have not set the size; the builder takes the item list as data, so lines can be dropped, but then the 85% rule cannot hold.")
    for t in S.ASSUMPTIONS + [size_txt,
        "ASSUMPTION: timing has NOT been tested with learners. Claude’s estimate is about 25 to 30 minutes for Core and 20 to 25 minutes for Essential (about 1 minute per multiple-choice line, a little more for word problems, W1 and the Always/Sometimes/Never lines, and 3 to 4 minutes for W2). Teachers should take each paper and record the time before any set goes to schools.",
        "Pretest and posttest are identical, taken before Lesson 1 and after the last lesson.",
        "No calculators or tables (Mark, 7 December 2026). Every key can be found by hand.",
        "Exactly ONE written item (W2, 3 points): 1 for naming the other learner’s mistake, 1 for the reason, 1 for a check (the guide’s rubric). A learner who chose the wrong learner in W1 can still earn the check point.",
        "Notation: Unicode superscripts and subscripts; fractions on one line (3/4); the minus sign is the true minus; thousands with a space; no bar notation.",
        "Levels: for the sections named in the Teacher Guide and the whole paper. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
        "Answer sheet: name, assessment ID, class, PRE/POST tick, one circle line per answer, the W2 box on a second page.",
        "Formatting follows the pilot: Calibri, the pale header box, headings in the SeaVuria magenta, A4 portrait. The magenta headings print as dark grey in black and white; no question or option depends on colour."]:
        para(d, t, style="List Bullet")
    heading(d, "6  Invented numbers and data")
    para(d, "All numbers in the questions are invented for this test (no real statistics, no printed tables). Every key was worked by hand and re-checked in python at build time (the builder asserts each one).")
    table(d, ["Where", "Value (invented)", "Hand check and distractors"], S.INVENTED, [900, 2600, 6138], size=9)
    heading(d, "7  Self-check (run by the builder at every build)")
    table(d, ["Check", "Result"], [
        ["Circled lines at least 85% of points; points = circled lines + 3", f"Core {cl}/{points('core')} ({100*cl/points('core'):.1f}%); Essential {el}/{points('ess')} ({100*el/points('ess'):.1f}%). Done."],
        ["Essential questions are a subset of the Core questions plus the Essential-only items; shared stems and options are the same object in both booklets", "Done (one item list builds both papers)."],
        ["One code per wrong option; all codes in the code table; at most 9 M codes", "Done."],
        ["Correct letters spread A to D; none above 35%; correct option not the longest; numeric correct value not the largest or smallest; numeric options distinct", "Done (Section 3)."],
        ["No “all/none of the above”; no capital NOT in a stem; British spelling; Unicode notation; no calculator or table needed; black and white", "Done."],
        ["One written item only, 3 points (1 + 1 + 1)", "Done (W2)."],
        ["Sometimes key AND an Always or Never key in the Always / Sometimes / Never set, on each paper", "Done."],
        ["Every number re-worked by hand and by python", "Done (Section 6)."]], [5200, 4438], size=9)
    heading(d, "8  For the teacher to judge")
    for t in S.JUDGE: para(d, t, style="List Bullet")
    heading(d, "9  Lesson IDs (permanent IDs; the test is linked to these lessons)")
    para(d, "Each lesson number below is the number in the current sequence on the date of this build. The lessonId is permanent: if lessons are later renumbered, the ID stays with the lesson, and this table is how the test finds it. The Teacher Guide question map cites the lesson NUMBERS; map them through this table if the lessons are renumbered.")
    cover = {}
    for it in S.ITEMS:
        for part in it["lessons"].replace("–", "-").replace(" ", "").split(","):
            part = part.replace("L", "")
            if "-" in part: a, b = part.split("-"); ns = range(int(a), int(b) + 1)
            else: ns = [int(part)]
            for n in ns: cover.setdefault(n, []).append(it["code"])
    rows = []
    for n, lid, title in S.LESSONS:
        cs = cover.get(n); rows.append([str(n), lid, title, ", ".join(cs) if cs else "NOT reached"])
    table(d, ["Lesson no.", "lessonId", "Title", "Questions that reach it"], rows, [800, 1900, 4838, 2100], size=9)
    para(d, S.NOT_REACHED, style="List Bullet")
    heading(d, "10  Guide issues (so guide v0.4 can be corrected before the remaining sets)")
    for t in S.GUIDE_ISSUES: para(d, t, style="List Bullet")
    return d

# ------------------------------------------------------------------ main
def main(spec):
    global S
    S = spec
    S.BY = {it["code"]: it for it in S.ITEMS}
    errs, ranks = verify()
    if errs:
        print("VERIFY FAILED:"); [print(" -", e) for e in errs]; sys.exit(1)
    import re
    src = open(ROOT + f"generators/data/{S.MODULE}_data.js", encoding="utf-8").read()
    assert S.UNIT_ID in src
    for n, lid, title in S.LESSONS: assert lid in src, (n, lid)
    out = ROOT + "data/pre_post_assessments/" + S.OUT_NAME + "/"
    os.makedirs(out, exist_ok=True)
    P = S.PFX
    files = {f"{P}PrePost_TeacherGuide_v3.docx": teacher_guide(), f"{P}PrePost_Core_QuestionBooklet_v3.docx": booklet("core"),
             f"{P}PrePost_Core_AnswerSheet_v3.docx": answer_sheet("core"), f"{P}PrePost_Essential_QuestionBooklet_v3.docx": booklet("ess"),
             f"{P}PrePost_Essential_AnswerSheet_v3.docx": answer_sheet("ess"), f"{P}PrePost_BuildLog_v3.docx": build_log(ranks)}
    import datetime
    for name, d in files.items():
        d.core_properties.author = "SeaVuria"; d.core_properties.title = name[:-5]
        d.core_properties.created = d.core_properties.modified = datetime.datetime(2026, 12, 8)
        d.save(out + name)
    BY = S.BY
    meta = dict(unitId=S.UNIT_ID, module=S.MODULE, version="v3", core=dict(lines=lines("core"), points=points("core"), minutes=35),
                essential=dict(lines=lines("ess"), points=points("ess"), minutes=30), codes={c: t for c, t, _ in S.CODES},
                items={it["code"]: dict(paper=it["paper"], kind=it["kind"],
                       key=(LET[it["key"]] if it["kind"] == "mcq" else it.get("ans") or [a for _, a, _ in it.get("lines", [])] or None),
                       wrong=({LET[i]: c for i, (_, c) in enumerate(it["opts"]) if c} if it["kind"] == "mcq" else
                              {ROM[i]: c for i, (_, _, c) in enumerate(it.get("lines", []))} if it["kind"] == "tf" else it.get("wrong")),
                       lessons=it["lessons"], outcome=it["outcome"],
                       **({"stem": it["stem"], "options": [t for t, _ in it["opts"]]} if it["kind"] == "mcq" else
                          {"stem": it["stem"]} if it["kind"] in ("tf", "asn") else {})) for it in S.ITEMS})
    with open(ROOT + f"data/cfu_pilot_2026-12-06/source/prepost_v3_{S.MODULE}_codes.json", "w", encoding="utf8") as f: json.dump(meta, f, ensure_ascii=False, indent=1)
    print("written", len(files), "files to", out)
    print("core lines", lines("core"), "points", points("core"), "| ess lines", lines("ess"), "points", points("ess"))
    for pk in ("core", "ess"):
        print(pk, "letters", "".join(LET[BY[c]["key"]] for c in paper_codes(pk) if BY[c]["kind"] == "mcq"))
