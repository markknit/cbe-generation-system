#!/usr/bin/env python3
"""Shared engine for the Maths pre/post v3 builders (module math_2_6, math_2_8, math_3_2; same design as prepost_v3_math_1_2.py,
which is NOT modified). A unit file defines a config dict CFG and calls  lib.main(CFG).  Writes six docx (teacher guide, Core booklet +
answer sheet, Essential booklet + answer sheet, build log) and a codes JSON, deterministically. Needs python-docx (venv)."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import os, sys, json, math, re
import docx
from docx.shared import Pt, Emu, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import prepost_math_figures as FIG   # sketches and stacked column vectors (teacher reply r3 #8)
T_NOTE = "Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test if most learners cannot finish."   # teacher reply r3 #1

ROOT = "/home/markk/ares/cbe-generation-system/"
PINK = "CF128C"
BOXFILL = "E8F7FB"
GREY = "F2F2F2"
import attribution_ooxml as _ATTR   # Level 3 footer from config/attribution.yaml (2026-12-16; was hard-coded)
FOOTER_TXT = _ATTR.load()["footer"] + " · Page "
BUILD_DATE = "8 December 2026"
LET = "ABCD"
CFG = {}
HEADER_TXT = ""

def mcq(code, paper, stem, opts, outcome, lessons, note=""):
    key = [i for i, o in enumerate(opts) if o[1] is None]
    assert len(opts) == 4 and len(key) == 1, code
    return dict(code=code, kind="mcq", paper=paper, stem=stem, opts=opts, key=key[0], outcome=outcome, lessons=lessons, note=note)

def configure(cfg):
    global CFG, ITEMS, BY, PAPERS, CODES, CODE_IDS, LESSONS, TITLE_SUB, UNIT_ID, MODULE, PFX, OUT, CODES_JSON, HEADER_TXT
    CFG = cfg; ITEMS = cfg["ITEMS"]; BY = {it["code"]: it for it in ITEMS}; CODES = cfg["CODES"]; CODE_IDS = [c[0] for c in CODES]
    LESSONS = cfg["LESSONS"]; TITLE_SUB = cfg["TITLE_SUB"]; UNIT_ID = cfg["UNIT_ID"]; MODULE = cfg["MODULE"]; PFX = cfg["PFX"]
    OUT = ROOT + "data/pre_post_assessments/" + cfg["OUTDIR"] + "/"
    CODES_JSON = ROOT + "data/cfu_pilot_2026-12-06/source/prepost_v3_%s_codes.json" % MODULE
    HEADER_TXT = "Grade 10 Mathematics · %s · Pre/Post Assessment v3 (pilot draft)" % TITLE_SUB
    PAPERS = {"core": dict(name="Core", long="Core Mathematics", mins=35, sections=cfg["SECTIONS_CORE"]),
              "ess": dict(name="Essential", long="Essential Mathematics", mins=30, sections=cfg["SECTIONS_ESS"])}

def in_paper(it, p): return it["paper"] == "both" or it["paper"] == p
def paper_label(it): return {"both": "Both", "core": "Core only", "ess": "Essential only"}[it["paper"]]
def nlines(it):
    return {"tf": 4}.get(it["kind"], 0 if it["kind"] == "w2" else 1)
def paper_codes(p): return [c for _, cs in PAPERS[p]["sections"] for c in cs]
def lines(p): return sum(nlines(BY[c]) for c in paper_codes(p))
def points(p): return lines(p) + 3

def verify():
    errs = []
    for p in PAPERS:
        codes = paper_codes(p)
        L, P = lines(p), points(p)
        if L * 100 < 85 * P: errs.append(f"{p}: circled lines {L} < 85% of {P}")
        if L < 17: errs.append(f"{p}: only {L} circled lines (need at least 17)")
        if not all(in_paper(BY[c], p) for c in codes): errs.append(f"{p}: item not in paper")
        allp = [it["code"] for it in ITEMS if in_paper(it, p)]
        if sorted(allp) != sorted(codes): errs.append(f"{p}: section lists differ from items {set(allp) ^ set(codes)}")
        letters = [LET[BY[c]["key"]] for c in codes if BY[c]["kind"] == "mcq"]
        for l in LET:
            if letters.count(l) * 100 > 35 * len(letters): errs.append(f"{p}: letter {l} {letters.count(l)}/{len(letters)} > 35%")
        asn = [BY[c]["ans"] for c in codes if BY[c]["kind"] == "asn"]
        if len(asn) < 3 or "Sometimes" not in asn or not ({"Always", "Never"} & set(asn)): errs.append(f"{p}: ASN set {asn}")
    used = set()
    for it in ITEMS:
        if it["kind"] == "mcq" and it["code"] != "W1":
            for t, c in it["opts"]:
                if c is not None and c not in CODE_IDS: errs.append(f"{it['code']}: bad code {c}")
                if c: used.add(c)
            texts = [t for t, _ in it["opts"]]
            if len(set(texts)) != 4: errs.append(f"{it['code']}: duplicate options")
            isnum = all(re.fullmatch(r"[\d\s.,/°−()-]+(over)?[\d\s.,/°−()-]*(cm²|m²|cm|m|km)?", t) for t in texts)
            if not isnum and len(texts[it["key"]]) >= max(len(t) for t in texts) and len({len(t) for t in texts}) > 1:
                errs.append(f"{it['code']}: correct option is the longest")
            low = " ".join(texts + [it["stem"]]).lower()
            if "all of the above" in low or "none of the above" in low or " NOT " in it["stem"]: errs.append(f"{it['code']}: banned wording")
        elif it["kind"] == "mcq":
            for t, c in it["opts"]:
                if c: used.add(c)
        elif it["kind"] == "tf":
            for _, _, c in it["lines"]: used.add(c)
        elif it["kind"] == "asn": used.add(it["wrong"])
    nm = [c for c in CODE_IDS if c.startswith("M")]
    if len(nm) > 9: errs.append("more than 9 M codes")
    for c in CODE_IDS:
        if c not in used: errs.append(f"code {c} defined but never used")
    ranks = {}
    for c, vals in CFG["NUM"].items():
        k = BY[c]["key"]; r = sorted(vals).index(vals[k]); ranks[c] = r
        if r in (0, 3): errs.append(f"{c}: correct value is extreme by rank")
    CFG["CHECKS"]()   # arithmetic of every key and distractor (asserts)
    return errs, ranks
# ------------------------------------------------------------------ docx primitives
def _fonts(rpr_parent, name="Calibri"):
    rpr = rpr_parent
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), name)

def new_doc(header_text=None):
    header_text = header_text or HEADER_TXT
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

def _run1(p, text, bold=False, italic=False, size=None, color=None):
    r = p.add_run(text); r.bold = bold or None; r.italic = italic or None
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    return r

def run(p, text, bold=False, italic=False, size=None, color=None):
    if FIG.has_vector(text):   # "(x over y)" is printed as a stacked column (teacher reply r3 #8)
        return FIG.write_with_vectors(p, text, lambda t: _run1(p, t, bold, italic, size, color), size or 11, bold)
    return _run1(p, text, bold, italic, size, color)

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
    P = PAPERS[pk]; d = new_doc()
    title_box(d, f"{TITLE_SUB}: Unit Test ({P['long']})", [
        (INSTR, dict(bold=True, color=PINK)),
        (f"Time: {P['mins']} minutes.  No calculators or mathematical tables are needed.  You may use the back of the answer sheet for working.  Answer every question; if you are not sure, make your best guess.", {}),
        *[(t, dict(size=10)) for t in CFG.get("BOOKLET_NOTES", [])],
        *([(FIG.note(MODULE, [c for _, cs in P["sections"] for c in cs]), dict(size=10))] if FIG.note(MODULE, [c for _, cs in P["sections"] for c in cs]) else []),
        ("Question numbers are fixed codes. Some numbers are skipped on purpose.", dict(italic=True, size=10))])
    for si, (sname, codes) in enumerate(P["sections"], 1):
        section_head(d, f"Section {si}: {sname}")
        if sname.startswith("Always"):
            para(d, "For each statement, decide whether it is ALWAYS true, SOMETIMES true, or NEVER true.", after=3, keep=True)
            para(d, "ALWAYS means true for every case. SOMETIMES means true for some cases and false for others. NEVER means false for every case.", after=3, keep=True)  # meaning line (Mark via P0, 2026-12-10)
        for c in codes:
            it = BY[c]
            if it["kind"] == "mcq" and c == "W1":
                stem(d, "W1", "Who is right?")   # (the W1 sketch goes after the intro, below)
                for i, (t, _) in enumerate(it["opts"]): optline(d, LET[i], t, keep=i < 3)
            elif it["kind"] == "mcq":
                stem(d, c, it["stem"]); FIG.add(d, MODULE, c)
                for i, (t, _) in enumerate(it["opts"]): optline(d, LET[i], t, keep=i < 3)
            elif it["kind"] == "tf":
                stem(d, c, it["stem"]); FIG.add(d, MODULE, c)
                for i, (t, _, _) in enumerate(it["lines"]):
                    p = para(d, "", after=2, keep=i < 3, indent=500); run(p, f"{'i ii iii iv'.split()[i]}.  ", bold=True); run(p, t)
            elif it["kind"] == "asn":
                stem(d, c, it["stem"]); FIG.add(d, MODULE, c)
            elif it["kind"] == "w2":
                p = para(d, "", before=6, after=3); run(p, "W2  ", bold=True)
                run(p, "On your answer sheet: (i) Explain the mistake the other learner made. (ii) Show how you could check that your answer is correct.")
            if c == "W1":   # the working table goes BEFORE W1: handled below by reordering
                pass
        if sname.startswith("Who"):
            pass
    # Who-is-right working table must come before W1: rebuild that part (insert table before the W1 stem)
    body = d.element.body
    paras = [p for p in d.paragraphs if p.text.startswith("W1  ")]
    w1 = paras[0]
    W = CFG["W1"]
    intro = para(d, W["intro"], after=3, keep=True)
    t = d.add_table(rows=2, cols=2); t.autofit = False; borders(t, "000000"); cell_margins(t)
    for ci, (h, w) in enumerate(((W["left_h"], W["left"]), (W["right_h"], W["right"]))):
        c0 = t.rows[0].cells[ci]; c0.width = Emu(4819 * 635); shade(c0, GREY); run(c0.paragraphs[0], h, bold=True)
        c1 = t.rows[1].cells[ci]; c1.width = Emu(4819 * 635)
        lines_w = w.split("\n"); c1.paragraphs[0].text = ""; run(c1.paragraphs[0], lines_w[0])
        for ln in lines_w[1:]:
            q = c1.add_paragraph(); q.paragraph_format.space_after = Pt(1); run(q, ln)
        c1.paragraphs[0].paragraph_format.space_after = Pt(1)
    for r in t.rows: no_split(r)
    set_cols(t, (4819, 4819))
    sp = para(d, "", after=2, keep=True)
    # move intro, table, spacer to just before W1
    w1._p.addprevious(intro._p)
    fw = FIG.add(d, MODULE, "W1")
    if fw is not None: w1._p.addprevious(fw._p)
    w1._p.addprevious(t._tbl); w1._p.addprevious(sp._p)
    para(d, "")
    para(d, "End of test. Check that your assessment ID is on your answer sheet.", italic=True)
    return d
# ------------------------------------------------------------------ answer sheets
def answer_sheet(pk):
    P = PAPERS[pk]; d = new_doc()
    para(d, f"ANSWER SHEET  ·  {TITLE_SUB}  ·  {P['long']}", bold=True, size=13, after=6)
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
            if it["kind"] == "tf": ents.append((c, "i. T F    ii. T F    iii. T F    iv. T F"))
            elif it["kind"] == "asn": ents.append((c, "Always   Sometimes   Never"))
            else: ents.append((c, "A     B     C     D"))
    rows = [ents[i:i + 2] for i in range(0, len(ents), 2)]
    t = d.add_table(rows=len(rows), cols=4); t.autofit = False; borders(t, "7F7F7F"); cell_margins(t, 120, 90, 120, 90)
    for r, pair in zip(t.rows, rows):
        no_split(r)
        for k in range(2):
            ci = 2 * k
            wc, wa = (700, 4119)
            r.cells[ci].width = Emu(wc * 635); r.cells[ci + 1].width = Emu(wa * 635)
            if k < len(pair):
                run(r.cells[ci].paragraphs[0], pair[k][0], bold=True)
                run(r.cells[ci + 1].paragraphs[0], pair[k][1], size=11 if "T F" not in pair[k][1] else 9.5)
    set_cols(t, (700, 4119, 700, 4119))
    para(d, "", after=6)
    para(d, f"For the teacher:  Score (out of {points(pk)}) ________     Marked by ________", size=10)
    # page 2: W2 box
    pb = d.add_paragraph(); pb.add_run().add_break(WD_BREAK.PAGE)
    para(d, f"{TITLE_SUB}  ·  {P['long']}  ·  Page 2 (W2)", bold=True, size=12, after=2)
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
        corr = "   ".join(f"{'i ii iii iv'.split()[i]} {a}" for i, (_, a, _) in enumerate(it["lines"]))
        wrong = "   ".join(f"{'i ii iii iv'.split()[i]}: {c}" for i, (_, _, c) in enumerate(it["lines"]))
        return corr, wrong
    if k == "asn":
        others = {"Always": "Sometimes or Never", "Sometimes": "Always or Never", "Never": "Always or Sometimes"}[it["ans"]]
        return it["ans"], f"{others}: {it['wrong']}"
    return "Written: rubric in Section 6", "—"

def key_cells(it):
    k = it["kind"]
    if k == "mcq":
        wrong = "   ".join(f"{LET[i]}: {c}" for i, (_, c) in enumerate(it["opts"]) if c is not None)
        return f"{LET[it['key']]}  ({it['opts'][it['key']][0]})", wrong
    if k == "tf":
        corr = "   ".join(f"{'i ii iii iv'.split()[i]} {a}" for i, (_, a, _) in enumerate(it["lines"]))
        wrong = "   ".join(f"{'i ii iii iv'.split()[i]}: {c}" for i, (_, _, c) in enumerate(it["lines"]))
        return corr, wrong
    if k == "asn":
        others = {"Always": "Sometimes or Never", "Sometimes": "Always or Never", "Never": "Always or Sometimes"}[it["ans"]]
        return it["ans"], f"{others}: {it['wrong']}"
    return "Written: rubric in Section 6", "—"

def sec_no(pk, prefix):
    for i, (n, _) in enumerate(PAPERS[pk]["sections"], 1):
        if n.startswith(prefix): return i

def teacher_guide():
    G = CFG
    d = new_doc()
    para(d, "PILOT v3 DRAFT FOR REVIEW. Not approved. Not yet timed with learners.", bold=True, size=10, color=PINK, after=2)
    d.add_paragraph(f"Teacher Guide: {TITLE_SUB} Pre/Post Assessment", style="Title")
    para(d, f"Grade 10 Mathematics  ·  Core and Essential  ·  KICD Sub-Strand {G['KICD_NO']} {TITLE_SUB}  ·  Unit ID {UNIT_ID}", after=6)
    cl, el = lines("core"), lines("ess")
    nl = len(LESSONS)
    heading(d, "1  Before you start")
    para(d, f"The pretest and posttest are the SAME test. Learners take it before the first lesson of {TITLE_SUB} and again after the last lesson ({nl} lessons). One test covers this one sub-strand.")
    heading(d, "Two papers: Core and Essential", 2)
    for t in (f"Core Mathematics learners sit the Core paper: {cl} lines to circle plus one short written answer, about 35 minutes.",
              f"Essential Mathematics learners sit the Essential paper: {el} lines to circle plus the same written answer, 30 minutes.",
              "Most questions appear on BOTH papers with the same code. Those shared questions let SeaVuria compare growth in Core and Essential classes on the same skills. " + G["ESS_NOTE"]):
        para(d, t, style="List Paragraph")
    heading(d, "Timing (one 40-minute lesson)", 2)   # teacher reply r3 #1
    table(d, ["Time", "What happens"], [
        ["3 minutes", "Hand out booklets and answer sheets. Learners write name, assessment ID and class, and tick PRE or POST."],
        ["About 35 min (Core) / 30 min (Essential)", "Silent work. No calculators or tables are needed; every question can be done with pen and paper. Keep it the same for every class, both times."],
        ["2 minutes", "Collect answer sheets and booklets separately. Keep the booklets."]], [2600, 7038])
    para(d, T_NOTE, after=4)   # teacher reply r3 #1: one 40-minute lesson, record the minutes
    for t in ("Say before the pretest: “This is not for marks. It shows what you know now. Answer honestly, even if you are guessing. You will take it again at the end to see how much you have grown.”",
              *G["NOT_TESTED"],
              "The timings are not yet tested with learners (estimate: Core about 25 to 30 minutes, Essential about 20 to 25 minutes of work)."):
        para(d, t, style="List Paragraph")
    heading(d, "How the questions work", 2)
    for t in G["HOW"]: para(d, t, style="List Paragraph")
    heading(d, "Question map", 2)
    rows = []
    for it in ITEMS:
        rows.append([it["code"], paper_label(it), it["outcome"], it["lessons"]])
    table(d, ["Code", "Paper", "KICD / unit outcome", f"Lessons ({MODULE})"], rows, [900, 1900, 3600, 3238])
    para(d, f"Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand {G['KICD_NO']}. Lesson numbers are the lessons of the {nl}-lesson unit. {G['MAP_NOTE']} Essential lesson numbers are not shown: the Maths leads will add them.", size=9.5)
    heading(d, "2  Question-by-question notes")
    for h, a, b, c in G["NOTES"]:
        heading(d, h, 3)
        table(d, None, [["What it checks", a], ["Watch for", b], ["If many miss it", c]], [2200, 7438], bold_first_col=True)
    heading(d, "3  Answer key")
    para(d, "The code shows the misconception each wrong answer suggests (Section 4).")
    rows = []
    for it in ITEMS:
        a, b = key_cells(it); rows.append([it["code"], paper_label(it), a, b])
    table(d, ["Code", "Paper", "Correct answer", "If wrong, it suggests…"], rows, [800, 1500, 3500, 3838], size=9)
    heading(d, "4  Using the pretest (do not grade it)")
    para(d, "Most learners will get many questions wrong on the pretest; that is expected. Count the misconception codes to decide where to slow down.")
    rows = [[c, txt, area, ""] for c, txt, area in CODES]
    table(d, ["Code", "What the learner thinks", "Area", "Number of learners"], rows, [800, 5700, 1700, 1438], size=9)
    heading(d, "5  Levels (KICD rubric language)")
    para(d, G["LEVEL_INTRO"])
    table(d, ["KICD level", "Share correct"], [["Exceeds Expectations", "80% or more"], ["Meets Expectations", "60–79%"],
                                                ["Approaches Expectations", "40–59%"], ["Below Expectations", "Below 40%"]], [4000, 5638])
    para(d, "Number of points for each level on this test:", bold=True, after=2, keep=True)
    secs = list(G["LEVEL_SECS"]) + [(f"Whole paper, Core ({points('core')} points)", points("core")), (f"Whole paper, Essential ({points('ess')} points)", points("ess"))]
    table(d, ["Section", "Exceeds", "Meets", "Approaches", "Below"], [[n] + list(cut(x)) for n, x in secs], [3600, 1500, 1500, 1500, 1538])
    para(d, "These cut-offs are SeaVuria suggestions, not official KICD figures.")
    heading(d, "6  Grading the posttest")
    para(d, f"One point per line circled correctly. W2 is out of 3. Core paper: {points('core')} points ({cl} circled). Essential paper: {points('ess')} points ({el} circled).")
    heading(d, "W2 rubric (3 points)", 3)
    for t in G["W2_RUBRIC"]: para(d, t, style="List Paragraph")
    para(d, "A learner who chose the wrong learner in W1 can still earn the check point.")
    return d

def build_log(ranks):
    G = CFG
    d = new_doc("For SeaVuria only. Not for teachers or schools.")
    para(d, "For SeaVuria only. Not for teachers or schools.", bold=True, color=PINK, size=10, after=2)
    para(d, f"Build Log: {TITLE_SUB} Pre/Post Assessment (v3, Mathematics pilot, new Core / Essential format)", bold=True, size=15, after=2)
    para(d, f"Mathematics Grade 10  ·  KICD Sub-Strand {G['KICD_NO']} {TITLE_SUB} (repo module {MODULE})  ·  Unit ID {UNIT_ID}  ·  Built by Claude (P1), {BUILD_DATE}", after=6)
    cl, el = lines("core"), lines("ess")
    nl = len(LESSONS)
    nM = len([c for c in CODE_IDS if c.startswith("M")])
    heading(d, "1  Files used")
    table(d, ["Input", "File and notes"], [
        ["Unit ID", f"{UNIT_ID} (META.unitId in generators/data/{MODULE}_data.js). Printed in the Teacher Guide header and here (permanent-ID rule)."],
        ["Build Guide", "PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4.docx (NOT APPROVED, 8 December 2026): one test per sub-strand, Core and Essential papers, the sample’s question types."],
        ["Model", "data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v3/ (the pilot built the same day) for layout, and the teachers’ Numbers and Algebra sample v0.1 for question types. Read only. Every question here is new."],
        ["Unit", f"generators/data/{MODULE}_data.js ({nl} lessons of 40 minutes). Read only. data/outputs/ was not read."],
        ["KICD", f"data/raw/curriculum_pdfs/Grade10_Mathematics_Curriculum.pdf is the source of the outcomes quoted in the unit data (UNIT.learningOutcomes in {MODULE}_data.js), Sub-Strand {G['KICD_NO']}, outcomes a) to {G['LAST_OUTCOME']})."],
        *G["FILES_EXTRA"],
        ["Builder", f"data/cfu_pilot_2026-12-06/source/prepost_v3_{MODULE}.py with the shared engine prepost_v3_maths_lib.py (writes all six files; codes in prepost_v3_{MODULE}_codes.json). It runs the rule checks of Section 7 on every build and stops on any failure."]], [1900, 7738])
    heading(d, "2  KICD coverage")
    para(d, G["COVERAGE_INTRO"])
    table(d, ["KICD item", "Unit lessons", "Tested?", "Questions"], G["COVERAGE"], [3400, 1200, 3300, 1738], size=9)
    heading(d, "3  Questions and misconceptions")
    for t in (f"Core paper: {cl} circled lines + W2 (3 points) = {points('core')} points. Essential paper: {el} circled lines + W2 = {points('ess')} points. Both are at least 85% circled ({cl}/{points('core')} = {100*cl/points('core'):.1f}%, {el}/{points('ess')} = {100*el/points('ess'):.1f}%).",
              "Sections in order: " + G["SECTION_SUMMARY"],
              "Shared by both papers (same code, same stem and options): " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "both") + ".",
              "Core only: " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "core") + ". Essential only: " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "ess") + ".",
              f"{nM} misconception codes (M1 to M{nM}) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. " + G["CODE_SOURCES"],
              G["TYPES"],
              G["REALLIFE"],
              G["DIAGRAMS"],
              "Rank rule: the correct numeric value is never the largest or smallest option (rank among the four, 1 = smallest): " + ", ".join(f"{c} {r+1}" for c, r in sorted(ranks.items())) + ". No option is “all/none of the above”; no capital NOT in a stem; British spelling (metres, cubic metres)."):
        para(d, t, style="List Bullet")
    heading(d, "Answer letters", 3)
    for pk in ("core", "ess"):
        codes = [c for c in paper_codes(pk) if BY[c]["kind"] == "mcq"]
        seq = "".join(LET[BY[c]["key"]] for c in codes); n = len(codes)
        sh = ", ".join(f"{l} {seq.count(l)}/{n} = {100*seq.count(l)/n:.0f}%" for l in LET)
        extra = "; ".join(f"{c} " + "".join(a for _, a, _ in BY[c]["lines"]) for c in paper_codes(pk) if BY[c]["kind"] == "tf")
        para(d, f"{PAPERS[pk]['name']} ({n} lettered lines: {', '.join(codes)}): {seq}. Shares: {sh}. No letter is above 35%. Always / Sometimes / Never keys ({', '.join(c+' '+BY[c]['ans'] for c in paper_codes(pk) if BY[c]['kind']=='asn')})." + (f" True/False keys: {extra} (T = True, F = False)." if extra else ""), style="List Bullet")
    heading(d, "4  Unit problems found (recorded, not corrected; the unit is not changed)")
    for t in G["PROBLEMS"]: para(d, t, style="List Bullet")
    heading(d, "5  Assumptions and cautious choices")
    for t in G["ASSUMPTIONS"] + [
        f"ASSUMPTION: size. Guide v0.4 asks for at least 85% of points on circled lines, and the written item is 3 points, so a test needs at least 17 circled lines. Core {cl} lines, Essential {el} lines. The 40 and 30 minute limits stay. The leads have not set the size.",
        f"ASSUMPTION: timing has NOT been tested with learners. Claude’s estimate is about 25 to 30 minutes for Core and 20 to 25 minutes for Essential (about 1 minute per multiple-choice line, a little more for the real-life, Who is right and Always/Sometimes/Never lines, and 3 to 4 minutes for W2). Teachers should take each paper and record the time before any set goes to schools.",
        f"Pretest and posttest are identical, taken before Lesson 1 and after Lesson {nl}.",
        "No calculators or tables (Mark, 7 December 2026). Every key can be found by hand.",
        "Exactly ONE written item (W2, 3 points): 1 for naming the other learner’s mistake, 1 for the reason, 1 for a check (the guide’s rubric). A learner who chose the wrong learner in W1 can still earn the check point.",
        "Names Wanjiru and Otieno are the sample’s. Places and objects are Kenyan (see Section 3).",
        "Levels: for the sections named in the Teacher Guide and for the whole paper; the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one point per circled line plus 3 for W2.",
        "Answer sheet: name, assessment ID, class, PRE/POST tick, one circle line per answer (the sample’s layout), the W2 box on a second page.",
        "Formatting: the booklets and the guide keep the sample’s look (Calibri, the pale header box, headings in the SeaVuria magenta, A4 portrait, the header and footer lines). The magenta headings print as dark grey in black and white; no question or option depends on colour."]:
        para(d, t, style="List Bullet")
    heading(d, "6  Invented numbers and data")
    para(d, "All numbers in the questions are invented for this test (no real statistics, no sample data table). Every key was worked by hand and re-checked in python at build time (the builder asserts each one).")
    table(d, ["Where", "Value (invented)", "Hand check and distractors"], G["INVENTED"], [900, 2600, 6138], size=9)
    heading(d, "7  Self-check (run by the builder at every build)")
    table(d, ["Check", "Result"], [
        ["Circled lines at least 85% of points; points = circled lines + 3", f"Core {cl}/{points('core')} ({100*cl/points('core'):.1f}%); Essential {el}/{points('ess')} ({100*el/points('ess'):.1f}%). Done."],
        ["Essential questions are a subset of the Core questions plus the Essential-only items; shared stems and options are the same object in both booklets (identical text)", "Done (one item list builds both papers)."],
        ["One code per wrong option; all codes in the code table; at most 9 M codes; key table “A: M1  B: M2 …”", "Done."],
        ["Correct letters spread A to D; none above 35%; correct option not the longest; numeric correct value not the largest or smallest", "Done (Section 3)."],
        ["No “all/none of the above”; no capital NOT in a stem; British spelling; Unicode notation; no calculator or table needed; black and white", "Done."],
        ["One written item only, 3 points (1 + 1 + 1)", "Done (W2)."],
        ["Sometimes key AND an Always or Never key in the Always / Sometimes / Never set, on each paper", "Done."],
        ["Every number re-worked by hand and by python", "Done (Section 6)."]], [5200, 4438], size=9)
    heading(d, "8  For the teacher to judge")
    for t in G["JUDGE"] + [
        f"Size: the papers have {cl} (Core) and {el} (Essential) circled lines because of the 85% rule. Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take each paper yourself; on first use record how long learners actually took. Claude has not timed any learner."]:
        para(d, t, style="List Bullet")
    heading(d, "9  Lesson IDs (permanent IDs; the test is linked to these lessons)")
    para(d, "Each lesson number below is the number in the current sequence on the date of this build. The lessonId is permanent: if lessons are later renumbered, the ID stays with the lesson, and this table is how the test finds it. The Teacher Guide question map cites the lesson NUMBERS; map them through this table if the lessons are renumbered.")
    cover = {}
    for it in ITEMS:
        for part in it["lessons"].replace("–", "-").replace(" ", "").split(","):
            part = part.replace("L", "")
            if "-" in part: a, b = part.split("-"); ns = range(int(a), int(b) + 1)
            else: ns = [int(part)]
            for n in ns: cover.setdefault(n, []).append(it["code"])
    rows = []
    for n, lid, title in LESSONS:
        cs = cover.get(n)
        rows.append([str(n), lid, title, ", ".join(cs) if cs else "NOT reached"])
    table(d, ["Lesson no.", "lessonId", "Title", "Questions that reach it"], rows, [800, 1900, 4838, 2100], size=9)
    para(d, G["LESSON_MAP"], style="List Bullet")
    heading(d, "10  Guide issues (so guide v0.4 can be corrected before the other sets)")
    for t in G["GUIDE_ISSUES"]: para(d, t, style="List Bullet")
    return d

def main(cfg):
    configure(cfg)
    errs, ranks = verify()
    if errs:
        print("VERIFY FAILED:"); [print(" -", e) for e in errs]; sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    files = {
        f"{PFX}PrePost_TeacherGuide_v3.docx": teacher_guide(),
        f"{PFX}PrePost_Core_QuestionBooklet_v3.docx": booklet("core"),
        f"{PFX}PrePost_Core_AnswerSheet_v3.docx": answer_sheet("core"),
        f"{PFX}PrePost_Essential_QuestionBooklet_v3.docx": booklet("ess"),
        f"{PFX}PrePost_Essential_AnswerSheet_v3.docx": answer_sheet("ess"),
        f"{PFX}PrePost_BuildLog_v3.docx": build_log(ranks)}
    for name, d in files.items():
        d.core_properties.author = "SeaVuria"; d.core_properties.title = name[:-5]
        d.core_properties.created = d.core_properties.modified = __import__("datetime").datetime(2026, 12, 8)
        d.save(OUT + name)
    meta = dict(unitId=UNIT_ID, module=MODULE, version="v3", core=dict(lines=lines("core"), points=points("core"), minutes=35),
                essential=dict(lines=lines("ess"), points=points("ess"), minutes=30),
                codes={c: t for c, t, _ in CODES},
                items={it["code"]: dict(paper=it["paper"], kind=it["kind"],
                                        key=(LET[it["key"]] if it["kind"] == "mcq" else it.get("ans") or [a for _, a, _ in it.get("lines", [])] or None),
                                        wrong=({LET[i]: c for i, (_, c) in enumerate(it["opts"]) if c} if it["kind"] == "mcq" else
                                               {"i ii iii iv".split()[i]: c for i, (_, _, c) in enumerate(it.get("lines", []))} if it["kind"] == "tf" else it.get("wrong")),
                                        lessons=it["lessons"], outcome=it["outcome"]) for it in ITEMS})
    with open(CODES_JSON, "w", encoding="utf8") as f: json.dump(meta, f, ensure_ascii=False, indent=1)
    print("written", len(files), "files to", OUT)
    print("core lines", lines("core"), "points", points("core"), "| ess lines", lines("ess"), "points", points("ess"))
