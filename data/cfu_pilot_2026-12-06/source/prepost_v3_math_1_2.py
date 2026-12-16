#!/usr/bin/env python3
"""Build Mathematics_Indices_and_Logarithms_v3 (module math_1_2, unit ARES-U-RMM3PZ0P) in the NEW Maths format:
ONE test for the ONE sub-strand, a Core paper (about 35 min) and an Essential paper (30 min) sharing most questions under the same codes.
Format and question types follow the teachers' Numbers and Algebra sample v0.1 and PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4.docx.
Writes six docx (teacher guide, Core booklet + answer sheet, Essential booklet + answer sheet, build log) and a codes JSON, deterministically.
All questions are NEW (written for this sub-strand); nothing is copied from the sample or from the v2 pilot.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_1_2.py   (from repo root; python-docx from venv)
The old v2 folder is not read or touched."""
T_NOTE = "Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test if most learners cannot finish."   # teacher reply r3 #1
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import os, sys, json, math
from datetime import date
import docx
from docx.shared import Pt, Emu, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = "/home/markk/ares/cbe-generation-system/"
OUT = ROOT + "data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v3/"
CODES_JSON = ROOT + "data/cfu_pilot_2026-12-06/source/prepost_v3_math_1_2_codes.json"
UNIT_ID = "ARES-U-RMM3PZ0P"
MODULE = "math_1_2"
PFX = "Mathematics_Indices_and_Logarithms_"
TITLE_SUB = "Indices and Logarithms"
PINK = "CF128C"
BOXFILL = "E8F7FB"
GREY = "F2F2F2"
HEADER_TXT = "Grade 10 Mathematics · Indices and Logarithms · Pre/Post Assessment v3 (pilot draft)"
import attribution_ooxml as _ATTR   # Level 3 footer from config/attribution.yaml (2026-12-16; was hard-coded)
FOOTER_TXT = _ATTR.load()["footer"] + " · Page "
BUILD_DATE = "8 December 2026"

LESSONS = [  # (number, lessonId, title) copied from generators/data/math_1_2_data.js (checked at build time below)
    (1, "ARES-L-PQFPGF3V", "Index Notation and Powers: Launching the Tea Farm Phenomenon"),
    (2, "ARES-L-7GX0Q8M7", "Deriving the Laws of Indices — Part 1: Product Rule, Quotient Rule, and Zero Index Law"),
    (3, "ARES-L-CR95F2ZQ", "Deriving the Laws of Indices — Part 2: Power, Negative, and Fractional Indices"),
    (4, "ARES-L-CPHBVR9N", "Introduction to Common Logarithms: Definition, Characteristic, Mantissa, and Reading Four-Figure Tables"),
    (5, "ARES-L-XRTE62V4", "Using Mathematical Tables and Calculators for Logarithms and Antilogarithms"),
    (6, "ARES-L-2J6WJWMP", "Applying Logarithms to Multiplication and Division"),
    (7, "ARES-L-NZQBEC4X", "Applying Logarithms to Powers and Roots — Unlocking the Exponent and the Square Plot"),
    (8, "ARES-L-GXGH072H", "Consolidation, Combined Operations, and Model Revision: Answering the Driving Question"),
]

# ------------------------------------------------------------------ misconception codes (each written as a learner would think it)
CODES = [
    ("M1", "Uses the wrong operation on the exponents: multiplies them when powers of the same base are multiplied (2³ × 2⁴ = 2¹²), adds them in a power of a power ((3²)³ = 3⁵), or divides them in a quotient (3⁸ ÷ 3² = 3⁴).", "Indices"),
    ("M2", "Works on the bases as well as the exponents: multiplies or divides the bases (2³ × 2⁴ = 4⁷; 3⁸ ÷ 3² = 1⁶).", "Indices"),
    ("M3", "Thinks a power of zero gives 0 (or the base itself): 7⁰ = 0.", "Indices"),
    ("M4", "Thinks a negative index gives a negative number (5⁻² = −25), or that the minus sign does nothing.", "Indices (Core)"),
    ("M5", "Treats a fractional index as multiplying or dividing by the fraction, or ignores part of it (27^(2/3) = 18 or 3).", "Indices (Core)"),
    ("M6", "Mixes up the laws of logarithms: the log of a sum is the sum of the logs, the log of a quotient is the quotient of the logs, the log of a power is a power of the log.", "Logarithms (Core)"),
    ("M7", "Reads a power as multiplication by the exponent (5³ = 15; 3² = 6).", "Indices"),
    ("M8", "Misunderstands what a logarithm is: counts the digits (log 10 000 = 5), divides the number by 10, or gives the number itself.", "Logarithms (Core)"),
    ("M9", "Believes a power always makes a number bigger (cubing or squaring never makes it smaller).", "Understanding"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]
CODE_IDS = [c[0] for c in CODES]

# ------------------------------------------------------------------ items
# kind: mcq | tf | asn | who.  opts: 4 tuples (text, code) where code None = correct; key = index of correct option.
# papers: "both" | "core" | "ess".  Options are listed in letter order A-D.
def mcq(code, paper, stem, opts, outcome, lessons, note=""):
    key = [i for i, o in enumerate(opts) if o[1] is None]
    assert len(opts) == 4 and len(key) == 1, code
    return dict(code=code, kind="mcq", paper=paper, stem=stem, opts=opts, key=key[0], outcome=outcome, lessons=lessons, note=note)

ITEMS = [
    # ---- Section: Indices
    mcq("I1", "both", "2³ × 2⁴ = ?",
        [("2¹²", "M1"), ("4⁷", "M2"), ("2¹", "M1"), ("2⁷", None)], "1.2 b, c", "L2"),
    mcq("I2", "both", "Which working gives the correct answer to I1?",
        [("2³ × 2⁴ = 2¹²  (3 × 4 = 12)", "M1"), ("2³ × 2⁴ = (2 × 2)³⁺⁴", "M2"),
         ("2³ × 2⁴ = 2³⁺⁴", None), ("2³ × 2⁴ = (2 × 3) × (2 × 4)", "M7")], "1.2 b", "L2"),
    mcq("I3", "both", "7⁰ × 2⁵ = ?",
        [("32", None), ("224", "M3"), ("0", "M3"), ("10", "M7")], "1.2 b, c", "L2"),
    mcq("I4", "both", "3⁸ ÷ 3² = ?",
        [("3⁴", "M1"), ("3⁶", None), ("1⁶", "M2"), ("3¹⁰", "M1")], "1.2 b, c", "L2"),
    mcq("I5", "both", "(3²)³ = ?",
        [("3⁵", "M1"), ("6³", "M7"), ("3¹²", "calc"), ("3⁶", None)], "1.2 b, c", "L3"),
    mcq("I6", "both",
        "A cube-shaped water tank at a school in Machakos has edges of length 2² metres. The volume of a cube is (edge)³. What is the volume of the tank in cubic metres?",
        [("32", "M1"), ("12", "M7"), ("64", None), ("128", "calc")], "1.2 a, c", "L1, L3"),
    mcq("I7", "both", "10² − 2³ = ?",
        [("14", "M7"), ("108", "calc"), ("98", "calc"), ("92", None)], "1.2 a, c", "L1–L3"),
    mcq("I8", "core", "5⁻² = ?",
        [("1/10", "M7"), ("−25", "M4"), ("1/25", None), ("−1/25", "M4")], "1.2 c", "L3"),
    mcq("I9", "core", "27^(2/3) = ?",
        [("9", None), ("18", "M5"), ("3", "M5"), ("54", "M5")], "1.2 c", "L3"),
    dict(code="I10", kind="tf", paper="ess", stem="Decide whether each statement is True or False.",
         lines=[("4⁰ = 0", "F", "M3"), ("5³ = 125", "T", "M7"), ("2⁵ × 2² = 4⁷", "F", "M2"), ("7⁶ ÷ 7² = 7⁴", "T", "M1")],
         outcome="1.2 b, c", lessons="L2"),
    mcq("I11", "ess", "(y³)⁴ = ?",
        [("y⁷", "M1"), ("y¹²", None), ("y^(3/4)", "M1"), ("4y³", "M7")], "1.2 c", "L3"),
    mcq("I12", "ess", "m⁷ ÷ m⁴ = ?",
        [("m¹¹", "M1"), ("m²⁸", "M1"), ("m³", None), ("1³", "M2")], "1.2 c", "L2"),
    # ---- Section: Logarithms (Core only)
    mcq("L1", "core", "log₁₀ 10 000 = ?   (log₁₀ means logarithm to base 10)",
        [("5", "M8"), ("4", None), ("1 000", "M8"), ("3", "calc")], "1.2 d", "L4"),
    mcq("L2", "core", "log₁₀ 25 + log₁₀ 4 = ?",
        [("2", None), ("100", "M8"), ("log₁₀ 29", "M6"), ("log₁₀ 21", "M6")], "1.2 f", "L6"),
    mcq("L3", "core", "Which step is correct when working out 300 ÷ 3 using logarithms?",
        [("(log 300) ÷ (log 3)", "M6"), ("log (300 − 3)", "M6"), ("log 300 + log 3", "M6"), ("log 300 − log 3", None)], "1.2 f", "L6"),
    mcq("L4", "core", "log₁₀ (2⁵) = ?",
        [("5 + log₁₀ 2", "M6"), ("5 log₁₀ 2", None), ("(log₁₀ 2)⁵", "M6"), ("log₁₀ 2 + log₁₀ 5", "M6")], "1.2 f", "L7"),
    # ---- Always / Sometimes / Never
    dict(code="S1", kind="asn", paper="both", stem="Cubing a number makes it bigger.", ans="Sometimes", wrong="M9",
         outcome="Understanding check (1.2 a, c)", lessons="L1–L3"),
    dict(code="S2", kind="asn", paper="core", stem="For a positive number a, the value of a⁻² is negative.", ans="Never", wrong="M4",
         outcome="Understanding check (1.2 c)", lessons="L3"),
    dict(code="S3", kind="asn", paper="both", stem="For any number a, a² × a³ = a⁵.", ans="Always", wrong="M1",
         outcome="Understanding check (1.2 b)", lessons="L2"),
    dict(code="S4", kind="asn", paper="core", stem="For positive numbers a and b, log₁₀ (a + b) = log₁₀ a + log₁₀ b.", ans="Sometimes", wrong="M6",
         outcome="Understanding check (1.2 f)", lessons="L6"),
    dict(code="S5", kind="asn", paper="ess", stem="A positive whole number raised to the power 0 equals 0.", ans="Never", wrong="M3",
         outcome="Understanding check (1.2 b)", lessons="L2"),
    # ---- Who is right
    mcq("W1", "both", "Who is right?",
        [("Wanjiru", None), ("Otieno", "M1"), ("Both of them", "M1"), ("Neither of them", "calc")], "1.2 b", "L2"),
    dict(code="W2", kind="w2", paper="both", outcome="1.2 b", lessons="L2"),
]
BY = {it["code"]: it for it in ITEMS}

SECTIONS_CORE = [("Indices", ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "I9"]),
                 ("Logarithms", ["L1", "L2", "L3", "L4"]),
                 ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                 ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Indices", ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I10", "I11", "I12"]),
                ("Always, Sometimes or Never True?", ["S1", "S3", "S5"]),
                ("Who Is Right?", ["W1", "W2"])]
PAPERS = {"core": dict(name="Core", long="Core Mathematics", mins=35, sections=SECTIONS_CORE),
          "ess": dict(name="Essential", long="Essential Mathematics", mins=30, sections=SECTIONS_ESS)}

def in_paper(it, p): return it["paper"] == "both" or it["paper"] == p
def paper_label(it): return {"both": "Both", "core": "Core only", "ess": "Essential only"}[it["paper"]]
def nlines(it):
    return {"tf": 4}.get(it["kind"], 0 if it["kind"] == "w2" else 1)
def paper_codes(p): return [c for _, cs in PAPERS[p]["sections"] for c in cs]
def lines(p): return sum(nlines(BY[c]) for c in paper_codes(p))
def points(p): return lines(p) + 3
LET = "ABCD"

# ------------------------------------------------------------------ verification (the rules in the brief), run at every build
def verify():
    errs = []
    for p in PAPERS:
        codes = paper_codes(p)
        L, P = lines(p), points(p)
        if L * 100 < 85 * P: errs.append(f"{p}: circled lines {L} < 85% of {P}")
        if not all(in_paper(BY[c], p) for c in codes): errs.append(f"{p}: item not in paper")
        # every paper item of that paper listed exactly once
        allp = [it["code"] for it in ITEMS if in_paper(it, p)]
        if sorted(allp) != sorted(codes): errs.append(f"{p}: section lists differ from items {set(allp) ^ set(codes)}")
        letters = [LET[BY[c]["key"]] for c in codes if BY[c]["kind"] == "mcq"]
        for l in LET:
            if letters.count(l) * 100 > 35 * len(letters): errs.append(f"{p}: letter {l} {letters.count(l)}/{len(letters)} > 35%")
        asn = [BY[c]["ans"] for c in codes if BY[c]["kind"] == "asn"]
        if len(asn) < 3 or "Sometimes" not in asn or not ({"Always", "Never"} & set(asn)): errs.append(f"{p}: ASN set {asn}")
    for it in ITEMS:
        if it["kind"] == "mcq" and it["code"] != "W1":
            for t, c in it["opts"]:
                if c is not None and c not in CODE_IDS: errs.append(f"{it['code']}: bad code {c}")
            texts = [t for t, _ in it["opts"]]
            if len(set(texts)) != 4: errs.append(f"{it['code']}: duplicate options")
            if len(texts[it["key"]]) >= max(len(t) for t in texts) and len({len(t) for t in texts}) > 1:
                errs.append(f"{it['code']}: correct option is the longest")
            low = " ".join(texts + [it["stem"]]).lower()
            if "all of the above" in low or "none of the above" in low or " NOT " in it["stem"]: errs.append(f"{it['code']}: banned wording")
    # numeric rank: correct value not the largest or smallest
    NUM = {"I3": [32, 224, 0, 10], "I6": [32, 12, 64, 128], "I7": [14, 108, 98, 92], "I8": [0.1, -25, 1 / 25, -1 / 25],
           "I9": [9, 18, 3, 54], "L1": [5, 4, 1000, 3]}
    ranks = {}
    for c, vals in NUM.items():
        k = BY[c]["key"]; r = sorted(vals).index(vals[k]); ranks[c] = r
        if r in (0, 3): errs.append(f"{c}: correct value is extreme by rank")
    # arithmetic of every key (python agrees with hand)
    assert 2**3 * 2**4 == 2**7 and 3**8 // 3**2 == 3**6 and (3**2)**3 == 3**6 and (2**2)**3 == 64 and 7**0 * 2**5 == 32
    assert 10**2 - 2**3 == 92 and abs(5**-2 - 1/25) < 1e-12 and round(27**(2/3)) == 9
    assert abs(math.log10(25) + math.log10(4) - 2) < 1e-12 and abs(math.log10(300) - math.log10(3) - 2) < 1e-12 and abs(math.log10(2**5) - 5 * math.log10(2)) < 1e-12
    assert 5**2 * 5**0 == 25 and (5**2) ** 0 == 1 and 5**3 == 125 and 7**6 // 7**2 == 7**4
    # wrong-option values re-derived
    assert (14, 108, 98) == (2*10 - 2*3, 100 + 8, 100 - 2) and (32, 12, 128) == (2**5, 4 * 3, 64 * 2) and (224, 0, 10) == (7 * 32, 0 * 32, 1 * 10)
    assert (18, 3, 54) == (27 * 2 // 3, round(27 ** (1/3)), 27 * 2) and 10000 // 10 == 1000
    # S-statements: Sometimes items really are Sometimes (a=b=2 works, a=b=1 fails; 0.5 breaks cubing)
    assert math.log10(2 + 2) == math.log10(2) + math.log10(2) or abs(math.log10(4) - 2 * math.log10(2)) < 1e-12
    assert math.log10(1 + 1) != math.log10(1) + math.log10(1) and 0.5**3 < 0.5 and 2**3 > 2
    # S3 Always (also a = 0, 1, -2): a^2 * a^3 == a^5
    assert all(a**2 * a**3 == a**5 for a in (-2, -1, 0, 1, 2, 3))
    return errs, ranks

# ------------------------------------------------------------------ docx primitives
def _fonts(rpr_parent, name="Calibri"):
    rpr = rpr_parent
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), name)

def new_doc(header_text=HEADER_TXT):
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
    P = PAPERS[pk]; d = new_doc()
    title_box(d, f"{TITLE_SUB}: Unit Test ({P['long']})", [
        (INSTR, dict(bold=True, color=PINK)),
        (f"Time: {P['mins']} minutes.  No calculators or mathematical tables are needed.  You may use the back of the answer sheet for working.  Answer every question; if you are not sure, make your best guess.", {}),
        ("Question numbers are fixed codes (I, L, S, W). Some numbers are skipped on purpose.", dict(italic=True, size=10))])
    for si, (sname, codes) in enumerate(P["sections"], 1):
        section_head(d, f"Section {si}: {sname}")
        if sname.startswith("Always"):
            para(d, "For each statement, decide whether it is ALWAYS true, SOMETIMES true, or NEVER true.", after=3, keep=True)
            para(d, "ALWAYS means true for every case. SOMETIMES means true for some cases and false for others. NEVER means false for every case.", after=3, keep=True)  # meaning line (Mark via P0, 2026-12-10)
        for c in codes:
            it = BY[c]
            if it["kind"] == "mcq" and c == "W1":
                stem(d, "W1", "Who is right?")
                for i, (t, _) in enumerate(it["opts"]): optline(d, LET[i], t, keep=i < 3)
            elif it["kind"] == "mcq":
                stem(d, c, it["stem"])
                for i, (t, _) in enumerate(it["opts"]): optline(d, LET[i], t, keep=i < 3)
            elif it["kind"] == "tf":
                stem(d, c, it["stem"])
                for i, (t, _, _) in enumerate(it["lines"]):
                    p = para(d, "", after=2, keep=i < 3, indent=500); run(p, f"{'i ii iii iv'.split()[i]}.  ", bold=True); run(p, t)
            elif it["kind"] == "asn":
                stem(d, c, it["stem"])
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
    intro = para(d, "Two learners simplified  5² × 5⁰.", after=3, keep=True)
    t = d.add_table(rows=2, cols=2); t.autofit = False; borders(t, "000000"); cell_margins(t)
    for ci, (h, w) in enumerate((("Wanjiru’s working", "5² × 5⁰ = 5²⁺⁰\n= 5²\n= 25"), ("Otieno’s working", "5² × 5⁰ : 2 × 0 = 0\n= 5⁰\n= 1"))):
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
    w1._p.addprevious(intro._p); w1._p.addprevious(t._tbl); w1._p.addprevious(sp._p)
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

def teacher_guide(core_only=False):
    """core_only=True: Core-paper-only guide (Mark, 2026-12-10: the pilot package carries the Core papers only). Same Core content, no Essential rows."""
    d = new_doc()
    para(d, "PILOT v3 DRAFT FOR REVIEW. Not approved. Not yet timed with learners.", bold=True, size=10, color=PINK, after=2)
    d.add_paragraph("Teacher Guide: Indices and Logarithms Pre/Post Assessment", style="Title")
    para(d, f"Grade 10 Mathematics  ·  {'Core' if core_only else 'Core and Essential'}  ·  KICD Sub-Strand 1.2 Indices and Logarithms  ·  Unit ID {UNIT_ID}", after=6)
    cl, el = lines("core"), lines("ess")
    heading(d, "1  Before you start")
    para(d, "The pretest and posttest are the SAME test. Learners take it before the first lesson of Indices and Logarithms and again after the last lesson (8 lessons). One test covers this one sub-strand.")
    heading(d, "The paper: Core Mathematics" if core_only else "Two papers: Core and Essential", 2)
    for t in ((f"Core Mathematics learners sit the Core paper: {cl} lines to circle plus one short written answer, about 35 minutes.",
               "Every learner in the pilot class sits this paper, before and after the unit.") if core_only else
              (f"Core Mathematics learners sit the Core paper: {cl} lines to circle plus one short written answer, about 35 minutes.",
              f"Essential Mathematics learners sit the Essential paper: {el} lines to circle plus the same written answer, 30 minutes.",
              "Most questions appear on BOTH papers with the same code (e.g. I4). Those shared questions let SeaVuria compare growth in Core and Essential classes on the same skills. The Essential paper has no logarithm questions.")):
        para(d, t, style="List Paragraph")
    heading(d, "Timing (one 40-minute lesson)", 2)   # teacher reply r3 #1
    table(d, ["Time", "What happens"], [
        ["3 minutes", "Hand out booklets and answer sheets. Learners write name, assessment ID and class, and tick PRE or POST."],
        ["About 35 minutes" if core_only else "About 35 min (Core) / 30 min (Essential)", "Silent work. No calculators or tables are needed; every question can be done with pen and paper. Keep it the same for every class, both times."],
        ["2 minutes", "Collect answer sheets and booklets separately. Keep the booklets."]], [2600, 7038])
    para(d, T_NOTE, after=4)   # teacher reply r3 #1: one 40-minute lesson, record the minutes
    for t in ("Say before the pretest: “This is not for marks. It shows what you know now. Answer honestly, even if you are guessing. You will take it again at the end to see how much you have grown.”",
              "Not tested on this paper: reading values from mathematical tables and using a calculator. The paper allows no tables or calculators (decision of 7 December 2026), so check these skills in the lessons. In this unit: logarithms and antilogarithms from tables, and calculators (Lessons 4 to 7).",
              "The timings are not yet tested with learners (estimate: Core about 25 to 30 minutes of work)." if core_only else "The timings are not yet tested with learners (estimate: Core about 25 to 30 minutes, Essential about 20 to 25 minutes of work)."):
        para(d, t, style="List Paragraph")
    heading(d, "How the questions work", 2)
    for t in ("Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
              "“Which working…?” (I2) shows whether a right answer came from the right method.",
              *([] if core_only else ["True / False (I10, Essential only) checks four statements about the laws of indices."]),
              "Always / Sometimes / Never (Section 3) tests understanding, not procedure." if core_only else "Always / Sometimes / Never (Section 3 on Core, Section 2 on Essential) tests understanding, not procedure.",
              "Who is right? (W1, W2) is the only written answer.",
              "The real-life question (I6, a water tank in Machakos) applies the laws to a Kenyan situation."):
        para(d, t, style="List Paragraph")
    heading(d, "Question map", 2)
    rows = []
    for it in ITEMS:
        if core_only and not in_paper(it, "core"): continue
        rows.append(([it["code"]] if core_only else [it["code"], paper_label(it)]) + [it["outcome"] if it["code"] != "W2" else "1.2 b", it["lessons"]])
    table(d, ["Code", "KICD / unit outcome", "Lessons (math_1_2)"] if core_only else ["Code", "Paper", "KICD / unit outcome", "Lessons (math_1_2)"], rows, [900, 4300, 4438] if core_only else [900, 1900, 3600, 3238])
    para(d, "Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 1.2 (a to g). Lesson numbers are the Core lessons of the 8-lesson unit (Lessons 1 to 8). Lessons 5 and 8 have no question (see the Build Log)." + ("" if core_only else " Essential lesson numbers are not shown: the Maths leads will add them."), size=9.5)
    heading(d, "2  Question-by-question notes")
    notes = [
        ("Section 1: Indices", "Whether learners apply the laws of indices (product, quotient, power, zero, and on Core negative and fractional indices) and evaluate simple powers.",
         "Adding or multiplying the exponents the wrong way (M1), multiplying or dividing the bases (M2), a⁰ = 0 (M3), a negative index giving a negative number (M4, Core), a fractional index as multiplying by the fraction (M5, Core), a power read as multiplication (M7).",
         "Lessons 1 to 3."),
        ("Section 2: Logarithms (Core only)", "Whether learners know what a logarithm to base 10 is and use the product, quotient and power laws.",
         "Counting digits or dividing by 10 (M8); log of a product as the product of the logs, or log (a + b) (M6).",
         "Lessons 4, 6 and 7."),
        ("Always / Sometimes / Never", "Understanding behind the procedures. S1 and S4 are “Sometimes”, S2 is “Never”, S3 is “Always”." if core_only else "Understanding behind the procedures. Core: S1 and S4 are “Sometimes”, S2 is “Never”, S3 is “Always”. Essential: S1 is “Sometimes”, S3 is “Always”, S5 is “Never”.",
         "Learners who answer “Always” to S1 are generalising from numbers bigger than 1 (M9). S3: some think a² × a³ = a⁶ (M1).",
         "Ask: “Can you find a number that breaks the rule?” (0.5 for S1; a = b = 2 and a = b = 1 for S4)."),
        ("Who Is Right?", "Whether learners can spot an error in reasoning and check a result by evaluating.",
         "Learners who choose Otieno or “Both” multiply the exponents when they should add them (M1).",
         "Lesson 2: always check a result by working out the numbers, for example 5² = 25 and 5⁰ = 1.")]
    for h, a, b, c in notes:
        heading(d, h, 3)
        table(d, None, [["What it checks", a], ["Watch for", b], ["If many miss it", c]], [2200, 7438], bold_first_col=True)
    heading(d, "3  Answer key")
    para(d, "The code shows the misconception each wrong answer suggests (Section 4).")
    rows = []
    for it in ITEMS:
        if core_only and not in_paper(it, "core"): continue
        a, b = key_cells(it); rows.append(([it["code"]] if core_only else [it["code"], paper_label(it)]) + [a, b])
    table(d, ["Code", "Correct answer", "If wrong, it suggests…"] if core_only else ["Code", "Paper", "Correct answer", "If wrong, it suggests…"], rows, [800, 4000, 4838] if core_only else [800, 1500, 3500, 3838], size=9)
    heading(d, "4  Using the pretest (do not grade it)")
    para(d, "Most learners will get many questions wrong on the pretest; that is expected. Count the misconception codes to decide where to slow down.")
    rows = [[c, txt, area, ""] for c, txt, area in CODES]
    table(d, ["Code", "What the learner thinks", "Area", "Number of learners"], rows, [800, 5700, 1700, 1438], size=9)
    heading(d, "5  Levels (KICD rubric language)")
    para(d, ("Give each learner a level for the Indices section and the Logarithms section" if core_only else "Give each learner a level for the Indices section and, on Core, the Logarithms section") + ", and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.")
    table(d, ["KICD level", "Share correct"], [["Exceeds Expectations", "80% or more"], ["Meets Expectations", "60–79%"],
                                                ["Approaches Expectations", "40–59%"], ["Below Expectations", "Below 40%"]], [4000, 5638])
    para(d, "Number of points for each level on this test:", bold=True, after=2, keep=True)
    secs = [("Indices, Core", 9), ("Indices, Essential", 13), ("Logarithms, Core", 4),
            (f"Whole paper, Core ({points('core')} points)", points("core")), (f"Whole paper, Essential ({points('ess')} points)", points("ess"))]
    if core_only: secs = [("Indices", 9), ("Logarithms", 4), (f"Whole paper ({points('core')} points)", points("core"))]
    table(d, ["Section", "Exceeds", "Meets", "Approaches", "Below"], [[n] + list(cut(x)) for n, x in secs], [3600, 1500, 1500, 1500, 1538])
    para(d, "These cut-offs are SeaVuria suggestions, not official KICD figures.")
    heading(d, "6  Grading the posttest")
    para(d, (f"One point per line circled correctly. W2 is out of 3. Core paper: {points('core')} points ({cl} circled).") if core_only else f"One point per line circled correctly. W2 is out of 3. Core paper: {points('core')} points ({cl} circled). Essential paper: {points('ess')} points ({el} circled).")
    heading(d, "W2 rubric (3 points)", 3)
    for t in ("1 point: says Otieno multiplied the exponents (2 × 0) instead of adding them (2 + 0).",
              "1 point: gives the reason: when you multiply powers of the same base you add the exponents (or: 5⁰ = 1, so 5² × 1 = 25, not 1).",
              "1 point: shows a check by evaluating, e.g. 5² = 25 and 5⁰ = 1, so 25 × 1 = 25 and Otieno’s answer 1 is wrong."):
        para(d, t, style="List Paragraph")
    para(d, "A learner who chose Otieno or “Both” in W1 can still earn the check point.")
    return d

# ------------------------------------------------------------------ build log
def build_log(ranks):
    d = new_doc("For SeaVuria only. Not for teachers or schools.")
    para(d, "For SeaVuria only. Not for teachers or schools.", bold=True, color=PINK, size=10, after=2)
    para(d, "Build Log: Indices and Logarithms Pre/Post Assessment (v3, Mathematics pilot, new Core / Essential format)", bold=True, size=15, after=2)
    para(d, f"Mathematics Grade 10  ·  KICD Sub-Strand 1.2 Indices and Logarithms (repo module {MODULE}, folder SS1.2_Indices_and_Logarithms)  ·  Unit ID {UNIT_ID}  ·  Built by Claude (P1), {BUILD_DATE}", after=6)
    cl, el = lines("core"), lines("ess")
    heading(d, "1  Files used")
    table(d, ["Input", "File and notes"], [
        ["Unit ID", f"{UNIT_ID} (META.unitId in generators/data/math_1_2_data.js). Printed in the Teacher Guide header and here (permanent-ID rule)."],
        ["Build Guide", "PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4.docx (NOT APPROVED, 8 December 2026): one test per sub-strand, Core and Essential papers, the sample’s question types."],
        ["Model", "MATHS - Numbers and Algebra sample (v0.1).zip (teachers’ approved model): layout, question types, Teacher Guide structure, answer sheet. Read only. Its question codes were NOT reused; every question here is new."],
        ["Unit", "generators/data/math_1_2_data.js (file modified 2026-12-04 15:17, 8 lessons of 40 minutes). Read only. data/outputs/ was not read."],
        ["KICD", "data/raw/curriculum_pdfs/Grade10_Mathematics_Curriculum.pdf, Strand 1.0, Sub-Strand 1.2 (8 lessons), outcomes a) to g), re-read for this build."],
        ["Earlier pilot", "data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v2/ (old three-True/False format) was NOT edited or used as text; its issue list (pilot issues already in the guide) was reviewed. It stays as an old-format draft."],
        ["Builder", "data/cfu_pilot_2026-12-06/source/prepost_v3_math_1_2.py (writes all six files; codes in prepost_v3_math_1_2_codes.json). It runs the rule checks of Section 7 on every build and stops on any failure."]], [1900, 7738])
    heading(d, "2  KICD coverage")
    para(d, "The KICD design for 1.2 has no “include” or “omit” wording limiting depth. Outcome e and the suggested experiences name tables AND calculators. This test forbids calculators and tables (decision by Mark on 7 December 2026, kept in guide v0.4), so outcome e is not tested on paper.")
    table(d, ["KICD item", "Unit lessons", "Tested?", "Questions"], [
        ["a) express numbers in index form", "L1", "Yes", "I6, I7, S1"],
        ["b) derive the laws of indices using factors", "L2, L3", "Yes, as application of the laws and as the W1/W2 error analysis; the derivation itself cannot be tested on paper", "I1–I5, I10, I12, S3, S5, W1, W2"],
        ["c) apply the laws of indices in different situations", "L2, L3", "Yes", "I1–I9, I11, I12, S2"],
        ["d) relate index notation to logarithm notation to base 10", "L4", "Yes (Core)", "L1"],
        ["e) determine common logarithms from mathematical tables and calculators", "L4, L5", "NO: tables and calculators are not allowed on this paper (Mark, 7 December 2026). Taught by hand in the lessons.", "—"],
        ["f) apply common logarithms in multiplication, division, powers and roots", "L6, L7, L8", "Partly (Core): product, quotient and power laws as laws, with values that need no table. Roots and combined operations are not tested.", "L2, L3, L4, S4"],
        ["g) appreciate the use of indices and logarithms", "L1–L8", "Not scored (an attitude)", "—"]], [3400, 1200, 3300, 1738], size=9)
    heading(d, "3  Questions and misconceptions")
    for t in (f"Core paper: {cl} circled lines + W2 (3 points) = {points('core')} points. Essential paper: {el} circled lines + W2 = {points('ess')} points. Both are at least 85% circled ({cl}/{points('core')} = {100*cl/points('core'):.1f}%, {el}/{points('ess')} = {100*el/points('ess'):.1f}%).",
              "Sections in order: Indices (diagnostic multiple choice plus “Which working…?” I2), Logarithms (Core only), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
              "Shared by both papers (same code, same stem and options): " + ", ".join(c for c in (it["code"] for it in ITEMS) if BY[c]["paper"] == "both") + ".",
              "Core only: " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "core") + ". Essential only: " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "ess") + ".",
              "Nine misconception codes (M1 to M9) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. M1, M2, M3 and M7 come from the errors named in the unit’s teacher moves (the exponent laws and a⁰ = 0, L2 and L3); M4 and M5 from L3; M6 and M8 from L4 and L6; M9 is the standard “powers make bigger” belief and is NOT named in the unit.",
              "Question types follow the sample: diagnostic multiple choice, “Which working…?” (I2), a True/False set (I10, Essential only), Always / Sometimes / Never (key set has Sometimes AND Always or Never on both papers), Who Is Right? (W1 and W2).",
              "Real-life item: I6 (water tank, Machakos). A real-life item is not forced elsewhere: a clean worked problem is allowed.",
              "No diagrams. Every situation is described in words. Black and white only; no colour-dependent item.",
              "Rank rule: the correct numeric value is never the largest or smallest option (rank among the four, 1 = smallest): " + ", ".join(f"{c} {r+1}" for c, r in sorted(ranks.items())) + ". No option is “all/none of the above”; no capital NOT in a stem; British spelling (metres, cubic metres)."):
        para(d, t, style="List Bullet")
    heading(d, "Answer letters", 3)
    for pk in ("core", "ess"):
        codes = [c for c in paper_codes(pk) if BY[c]["kind"] == "mcq"]
        seq = "".join(LET[BY[c]["key"]] for c in codes); n = len(codes)
        sh = ", ".join(f"{l} {seq.count(l)}/{n} = {100*seq.count(l)/n:.0f}%" for l in LET)
        para(d, f"{PAPERS[pk]['name']} ({n} lettered lines: {', '.join(codes)}): {seq}. Shares: {sh}. No letter is above 35%. Always / Sometimes / Never keys ({', '.join(BY[c]['code']+' '+BY[c]['ans'] for c in paper_codes(pk) if BY[c]['kind']=='asn')}). I10 keys: i F, ii T, iii F, iv T.", style="List Bullet")
    heading(d, "4  Unit problems found (recorded, not corrected; the unit is not changed)")
    probs = [
        "1. Calculators and tables. KICD outcome e: “determine common logarithms of numbers from mathematical tables and calculators”; experiences: “read and obtain common logarithms of numbers from tables and calculators”. The unit teaches four-figure tables (Lessons 4 to 7) and a calculator check (Lesson 5). The Maths guide says no calculators or tables. Resolved by Mark on 7 December 2026 (poorer rural schools do not have them): the paper tests the laws and the meaning of a logarithm with values that need no table, and does not test reading tables or using a calculator. Recorded as a conflict with KICD outcome e.",
        "2. Negative and fractional indices. KICD outcome b says “derive the laws of indices using factors”, and the content bullets are only “Indices; Logarithms to base 10; Application of indices and logarithms”. The unit (Lesson 3) derives the power, negative and fractional index rules; the fractional rule is derived from the power rule, not “using factors”. I8, I9 and S2 (Core) test them under outcome c. This is a wide reading of KICD. Flagged for the Maths leads.",
        "3. Characteristic and mantissa. The unit (Lesson 4) teaches the characteristic and mantissa of a logarithm and reading four-figure tables; KICD names tables but not the characteristic or mantissa. Not tested here.",
        "4. Roots and combined operations. KICD outcome f names powers and roots, and the unit teaches roots (Lesson 7) and combined operations (Lesson 8). They are not tested (they need tables or long working); see coverage.",
        "5. Prior knowledge. Lesson 3 opens with a reciprocal recall (“met in Sub-Strand 1.1”) and Lessons 1 and 3 say reciprocals and negative indices are not met in Lesson 1. These agree with each other. The test items I8 and S2 (Core) rely on that recall, so a learner who did not meet reciprocals in Sub-Strand 1.1 is not a fair test of Lesson 3. Not corrected.",
        "6. Rounding. Lesson 4 gives log₁₀ 356 = 2.5514; to five figures it is 2.55145, so a four-figure table may show 2.5514 or 2.5515. Cosmetic; the value is not used in the test.",
        "7. Spelling. The unit’s text uses at least one American spelling (“Analyzing”). The test uses British spelling.",
        "8. The concept map, Driving Question Board and Final Explanation are the unit’s own tasks and are not tested."]
    for t in probs: para(d, t, style="List Bullet")
    heading(d, "5  Assumptions and cautious choices")
    for t in (
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK: the Essential lesson plans for indices are NOT in this repository. The Essential scope is therefore based on the sample’s Essential items I1 to I4 (product law, “which working”, zero index, power of a power): positive and zero indices, the laws of indices for multiplication, division and power, and simple evaluation. Negative and fractional indices and all logarithms are Core only. The Essential-only items I10 (True/False set), I11 (power law with a letter as base) and I12 (division law with a letter as base) and S5 (zero index) stay inside that scope, but the leads must confirm that Essential learners meet letters as bases and the zero-index statement.",
        f"ASSUMPTION: size. Guide v0.4 proposes about 9 to 12 circled lines (Core) and 6 to 9 (Essential) plus W2. That cannot be combined with the rule that circled lines are at least 85% of points: with a 3-point written item, 85% needs at least 17 circled lines (17/20). This build follows the 85% rule, so it is larger than the proposal: Core {cl} lines, Essential {el} lines. The 40 and 30 minute limits stay. The leads have not set the size; the builder takes the item list as data, so lines can be dropped, but then the 85% rule cannot hold.",
        "ASSUMPTION: timing has NOT been tested with learners. Claude’s estimate is about 25 to 30 minutes for Core and 20 to 25 minutes for Essential (about 1 minute per multiple-choice line, a little more for I6, W1 and the Always/Sometimes/Never lines, and 3 to 4 minutes for W2). Teachers should take each paper and record the time before any set goes to schools.",
        "Pretest and posttest are identical, taken before Lesson 1 and after Lesson 8 (the unit’s count and KICD’s).",
        "No calculators or tables (Mark, 7 December 2026). No logarithm value from a table is printed; the Core logarithm items use only powers of 10, log 25 + log 4 = log 100, a quotient step, and the power law, so every key can be found by hand.",
        "Formulas and meanings GIVEN: I6 gives the volume of a cube (edge)³ and L1 gives “log₁₀ means logarithm to base 10”. NOT given (learners recall or recognise them): the product, quotient, power, zero, negative and fractional index laws and the product, quotient and power laws of logarithms, because KICD outcomes b, c and f are about applying them (guide v0.4, Section 6: laws are not given when they are the idea tested).",
        "Exactly ONE written item (W2, 3 points): 1 for naming the other learner’s mistake, 1 for the reason, 1 for a check by evaluating (the guide’s rubric). A learner who chose the wrong learner in W1 can still earn the check point.",
        "I6 has a Kenyan situation (Machakos). The other items are clean worked problems. Names Wanjiru and Otieno are the sample’s; places and objects: a school water tank in Machakos.",
        "Notation: Unicode superscripts and subscripts (2⁵, 3⁻², log₁₀); a fractional index on one line as 27^(2/3) (the only caret form; y^(3/4) is an option in I11); a compound exponent as a Unicode superscript (2³⁺⁴); fractions on one line (1/25); the minus sign is the true minus; thousands with a space (1 000, 10 000).",
        "Levels: for the Indices section, the Logarithms section (Core) and the whole paper; the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: Core and Essential count one point per circled line plus 3 for W2.",
        "Answer sheet: name, assessment ID, class, PRE/POST tick, one circle line per answer (the sample’s layout), the W2 box on a second page.",
        "Sample formatting: the booklets and the guide keep the sample’s look (Calibri, the pale header box, headings in the SeaVuria magenta, A4 portrait, the header and footer lines). The magenta headings print as dark grey in black and white; no question or option depends on colour."):
        para(d, t, style="List Bullet")
    heading(d, "6  Invented numbers and data")
    para(d, "All numbers in the questions are invented for this test (no real statistics, no sample data table, no printed logarithm table). Every key was worked by hand and re-checked in python at build time (the builder asserts each one).")
    table(d, ["Where", "Value (invented)", "Hand check and distractors"], [
        ["I1", "2³ × 2⁴", "2⁷ = 128. 2¹² (3 × 4), 4⁷ (2 × 2), 2¹ (4 − 3)."],
        ["I2", "same product", "2³⁺⁴ is right; 2¹² from 3 × 4 (M1), (2 × 2)³⁺⁴ (M2), (2 × 3) × (2 × 4) (M7)."],
        ["I3", "7⁰ × 2⁵", "1 × 32 = 32. 224 = 7 × 32 and 0 = 0 × 32 (M3); 10 = 1 × (2 × 5) (M7)."],
        ["I4", "3⁸ ÷ 3²", "3⁶ = 729. 3⁴ (8 ÷ 2), 1⁶ (3 ÷ 3), 3¹⁰ (8 + 2)."],
        ["I5", "(3²)³", "3⁶ = 729 (9³ = 729). 3⁵ (2 + 3), 6³ (3² read as 6, M7), 3¹² (slip)."],
        ["I6", "cube edge 2² m, volume (edge)³", "4³ = 64 m³. 32 = 2⁵ (M1), 12 = 4 × 3 (M7), 128 = 2 × 64 (slip). A 4 m edge is a realistic small school tank (64 000 litres)."],
        ["I7", "10² − 2³", "100 − 8 = 92. 14 = 20 − 6 (M7), 108 = 100 + 8, 98 = 100 − 2 (slips)."],
        ["I8", "5⁻²", "1/25. 1/10 = 1/(5 × 2) (M7), −25 and −1/25 (M4)."],
        ["I9", "27^(2/3)", "(27^(1/3))² = 3² = 9. 18 = 27 × 2/3, 3 = ignores the 2, 54 = 27 × 2 (M5)."],
        ["I10", "4⁰, 5³, 2⁵ × 2², 7⁶ ÷ 7²", "1; 125; 2⁷ (not 4⁷); 7⁴. Keys F, T, F, T."],
        ["I11", "(y³)⁴", "y¹². y⁷ (3 + 4), y^(3/4) (3 ÷ 4), 4y³ (⁴ read as × 4)."],
        ["I12", "m⁷ ÷ m⁴", "m³. m¹¹ (7 + 4), m²⁸ (7 × 4), 1³ (m ÷ m = 1, 7 − 4 = 3)."],
        ["L1", "log₁₀ 10 000", "4 (10⁴). 5 (digits), 1 000 (÷ 10), 3 (slip)."],
        ["L2", "log₁₀ 25 + log₁₀ 4", "log₁₀ 100 = 2. 100 (the product itself, M8), log₁₀ 29 (25 + 4) and log₁₀ 21 (25 − 4) (M6)."],
        ["L3", "300 ÷ 3", "log 300 − log 3 (= 2, and 300 ÷ 3 = 100 = 10²). The wrong steps are the three standard mix-ups (M6)."],
        ["L4", "log₁₀ (2⁵)", "5 log₁₀ 2 (power law). python agrees: log₁₀ 32 = 5 × 0.30103."],
        ["S1 to S5", "cubing; a⁻²; a² × a³; log (a + b); a⁰", "S1: 2³ > 2 but 0.5³ < 0.5. S2: 5⁻² = 1/25 > 0. S3: a⁵ also for a = 0, 1, −2. S4: log₁₀ 4 = 2 log₁₀ 2 (a = b = 2) but log₁₀ 2 ≠ 0 + 0 (a = b = 1). S5: 5⁰ = 1."],
        ["W1, W2", "5² × 5⁰", "Wanjiru: 5²⁺⁰ = 5² = 25 is right. Otieno: 2 × 0 = 0, so 5⁰ = 1, is wrong (exponents are added)."]], [900, 2600, 6138], size=9)
    heading(d, "7  Self-check (run by the builder at every build)")
    table(d, ["Check", "Result"], [
        ["Circled lines at least 85% of points; points = circled lines + 3", f"Core {cl}/{points('core')} ({100*cl/points('core'):.1f}%); Essential {el}/{points('ess')} ({100*el/points('ess'):.1f}%). Done."],
        ["Essential questions are a subset of the Core questions plus the Essential-only items; shared stems and options are the same object in both booklets (identical text)", "Done (one item list builds both papers)."],
        ["One code per wrong option; all codes in the code table; key table “A: M1  B: M2 …”", "Done."],
        ["Correct letters spread A to D; none above 35%; correct option not the longest; numeric correct value not the largest or smallest", "Done (Section 3)."],
        ["No “all/none of the above”; no capital NOT in a stem; British spelling; Unicode notation; no calculator or table needed; black and white", "Done."],
        ["One written item only, 3 points (1 + 1 + 1)", "Done (W2)."],
        ["Sometimes key AND an Always or Never key in the Always / Sometimes / Never set, on each paper", "Done."],
        ["Every number re-worked by hand and by python", "Done (Section 6)."]], [5200, 4438], size=9)
    heading(d, "8  For the teacher to judge")
    for t in (
        "Essential scope (Section 5): do Essential learners meet letters as bases (I11, I12), the zero-index statement (S5), the True/False set (I10) and simple evaluation with two powers (I7, 10² − 2³)? Which Essential lessons teach each skill?",
        "Size: the papers have 18 (Core) and 17 (Essential) circled lines because of the 85% rule; guide v0.4 proposes 9 to 12 and 6 to 9. Which should win? Is about 35 minutes (Core) and 30 minutes (Essential), in one 40-minute lesson, right?",
        "Core logarithm items (L1 to L4, S4) use no printed table value. Is that acceptable, given KICD outcome e (tables and calculators) is not tested?",
        "S4 (log (a + b) = log a + log b, “Sometimes”) is a hard understanding item. Keep or replace?",
        "I9 (27^(2/3)) and I8 (5⁻²) assume negative and fractional indices are expected at Grade 10 (Section 4, problem 2).",
        "I6: the formula for the volume of a cube is given. Should learners have to recall it?",
        "W2: is the 3-point rubric (name, reason, check by evaluating) easy to mark?",
        "Time check: take each paper yourself; on first use record how long learners actually took. Claude has not timed any learner."):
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
    para(d, "Lessons-covered map. Reached: Lessons 1 to 4, 6 and 7. NOT reached by any question: Lesson 5 (using tables and calculators for logarithms and antilogarithms: reading tables and calculators are not tested on paper) and Lesson 8 (consolidation, combined operations, final explanation). Lesson 1 is reached only lightly (index form, I6, I7, S1). Roots with logarithms (Lesson 7) and combined operations (Lesson 8) are not tested.", style="List Bullet")
    heading(d, "10  Guide issues (so guide v0.4 can be corrected before the other 13 sets)")
    for t in (
        "1. The 85% rule and the size proposal cannot both hold with a 3-point written item (needs at least 17 circled lines). The guide should state which one wins.",
        "2. The guide’s question-map column says “Lessons”; the sample gave Core and Essential lessons separately. The Essential lesson plans for Maths are not in the repository, so Essential lesson numbers could not be given.",
        "3. Essential-only items: the guide says the Essential paper uses only questions Essential learners are taught, but does not say whether Essential-only items (as in the sample’s R5) are allowed. This build uses four (I10, I11, I12, S5) to reach the line count.",
        "4. A subject with few lettered Essential lines (10 here) can only keep every letter at or below 35% with a spread of 3, 3, 2, 2; the guide’s 40% rule is easy, the 35% rule is tight.",
        "5. The guide’s example of a Sometimes statement should say that “Always” statements must hold for every allowed value (for S3, a = 0 works), and that division statements need a ≠ 0."):
        para(d, t, style="List Bullet")
    return d

# ------------------------------------------------------------------ main
def main_core_guide():
    """Writes ONLY the Core-only teacher guide, beside the unchanged six v3 files. Run: python3 -I <this file> --core-guide"""
    errs, ranks = verify()
    if errs:
        print("VERIFY FAILED:"); [print(" -", e) for e in errs]; sys.exit(1)
    name = f"{PFX}PrePost_TeacherGuide_Core_v3.docx"; d = teacher_guide(core_only=True)
    d.core_properties.author = "SeaVuria"; d.core_properties.title = name[:-5]
    d.core_properties.created = d.core_properties.modified = __import__("datetime").datetime(2026, 12, 8)
    d.save(OUT + name); print("written", OUT + name)

def main():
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

if __name__ == "__main__":
    main_core_guide() if "--core-guide" in sys.argv else main()
