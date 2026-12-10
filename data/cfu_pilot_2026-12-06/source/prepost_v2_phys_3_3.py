#!/usr/bin/env python3
"""Build Physics_Introduction_to_Electronics_v2 (phys_3_3) from v1 by in-place text edits (template: prepost_v2_phys_2_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_3_3.py   (from repo root; needs python-docx from venv)
One swap (30 lines stay 30, 33 points): 1a i. M3 widened to cover the diode; no new code. v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Introduction_to_Electronics_v1/", R + "Physics_Introduction_to_Electronics_v2/"
EDITS = {
 "QuestionBooklet": [
  ("i.  Copper lets current flow easily, so it is used inside the cable.",
   "i.  A diode lights a bulb when it is connected one way round but not when it is reversed, so it is not an ordinary conductor."),
 ],
 "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")],
}
# ---- helpers (from the phys_2_1 pilot, tightened: every edit must hit exactly one paragraph or cell) ----
def paras(d):
    """unique paragraph objects (body + table cells), merged cells counted once"""
    seen, out = set(), []
    def add(p):
        if p._p not in seen: seen.add(p._p); out.append(p)
    for p in d.paragraphs: add(p)
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: add(p)
    return out
def settext(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)
def replace(d, old, new):
    """whole-paragraph text replacement; must match exactly one paragraph"""
    hits = [p for p in paras(d) if p.text == old]
    if len(hits) != 1: sys.exit(f"replace: {len(hits)} hits for: {old[:80]}")
    settext(hits[0], new)
def sub(d, old, new):
    """substring replacement; must match exactly one paragraph"""
    hits = [p for p in paras(d) if old in p.text]
    if len(hits) != 1: sys.exit(f"sub: {len(hits)} hits for: {old[:80]}")
    settext(hits[0], hits[0].text.replace(old, new))
def key_cell(d, part, old, new):
    """answer-key table: row whose first cell is `part`; replace substring in its 'If wrong' cell"""
    n = 0
    for t in d.tables:
        if t.rows[0].cells[0].text != "Part": continue
        for r in t.rows:
            if r.cells[0].text == part:
                p = r.cells[2].paragraphs[0]
                if old not in p.text: sys.exit(f"key {part}: {old} not in {p.text}")
                settext(p, p.text.replace(old, new)); n += 1
    if n != 1: sys.exit(f"key_cell {part}: {n} rows")
def code_cell(d, kind, code, old, new):
    """kind: 'what' / 'where' (misconception code table) or 'tally' (class tally sheet)"""
    col = {"what": 1, "where": 2, "tally": 1}[kind]
    hdr = "Short description" if kind == "tally" else "What the learner thinks"
    n = 0
    for t in d.tables:
        if t.rows[0].cells[0].text == "Code" and t.rows[0].cells[1].text.startswith(hdr[:5]):
            for r in t.rows:
                if r.cells[0].text == code:
                    p = r.cells[col].paragraphs[0]
                    if old not in p.text: sys.exit(f"code {code} {kind}: {old[:50]} not in {p.text[:80]}")
                    settext(p, p.text.replace(old, new)); n += 1
    if n != 1: sys.exit(f"code_cell {code} {kind}: {n}")
def add_code_row(d, newcells):
    from docx.table import _Row
    done = 0
    for t in d.tables:
        if t.rows[0].cells[0].text == "Code" and len(t.columns) == 3 and len(t.rows) > 9:
            if t.rows[0].cells[1].text.startswith("What") != (newcells[2] != ""): continue
            sf = [r for r in t.rows if r.cells[0].text == "SF"][0]
            new = copy.deepcopy(sf._tr); sf._tr.addprevious(new); nr = _Row(new, t)
            for c, txt in zip(nr.cells, newcells):
                ps = c.paragraphs[0]
                if ps.runs: ps.runs[0].text = txt
                else: ps.add_run(txt)
                for rr in ps.runs[1:]: rr.text = ""
            done += 1
    if done != 1: sys.exit(f"code row not added once ({done})")
def footers(d):
    for s in d.sections:
        for p in s.footer.paragraphs:
            for r in p.runs:
                if "v1" in r.text: r.text = r.text.replace("v1", "v2")
def _heading_no(d):
    import re
    ns = [int(m.group(1)) for p in d.paragraphs for m in [re.match(r"^(\d+)  \S", p.text)] if m]
    return max(ns)
def _find(d, start):
    h = [p for p in d.paragraphs if p.text.startswith(start)]
    if not h: sys.exit("template not found: " + start)
    return h[0]
class Tail:
    """append paragraphs / a table at the end of a document, copying the formatting of existing ones"""
    def __init__(s, d):
        s.d = d; b = d.element.body
        s.anchor = b[-2] if b[-1].tag.endswith("sectPr") else b[-1]
    def par(s, template, text):
        from docx.text.paragraph import Paragraph
        new = copy.deepcopy(template._p); s.anchor.addnext(new); s.anchor = new
        p = Paragraph(new, template._parent); settext(p, text); return p
    def table(s, template, rows):
        from docx.table import Table, _Row
        new = copy.deepcopy(template._tbl); s.anchor.addnext(new); s.anchor = new
        t = Table(new, template._parent)
        proto = copy.deepcopy(t.rows[1]._tr)
        for r in list(t.rows)[1:]: new.remove(r._tr)
        hc = t.rows[0].cells[2].paragraphs[0]; settext(hc, "Tested in v2 by")
        for i, row in enumerate(rows):
            tr = proto if i == 0 else copy.deepcopy(proto)
            new.append(tr); nr = _Row(tr, t)
            for c, txt in zip(nr.cells, row):
                ps = c.paragraphs[0]
                if ps.runs: ps.runs[0].text = txt
                else: ps.add_run(txt)
                for rr in ps.runs[1:]: rr.text = ""
        return t
def append_sections(d, secs, lesson_rows=None):
    """secs: list of (heading_text_without_number, [body paragraphs]); lesson_rows -> a table after the last section's text"""
    n = _heading_no(d)
    head = [p for p in d.paragraphs if p.text.startswith(f"{n}  ")][0]
    body = _find(d, "Pretest and posttest are identical")
    tl = [t for t in d.tables if t.rows[0].cells[0].text.startswith("Lesson") and t.rows[0].cells[1].text == "lessonId"][0]
    tail = Tail(d)
    for i, (h, paras_) in enumerate(secs):
        n += 1
        tail.par(head, f"{n}  {h}")
        for t in paras_:
            if isinstance(t, tuple) and t[0] == "TABLE":
                tail.table(tl, t[1])
            else: tail.par(body, t)
def main():
    for k in ("QuestionBooklet", "AnswerSheet", "TeacherGuide", "BuildLog"):
        src = glob.glob(SRC + f"*{k}_v1.docx")[0]
        d = docx.Document(src)
        for old, new in EDITS.get(k, []): replace(d, old, new)
        if k == "TeacherGuide": extra_guide(d)
        if k == "BuildLog": extra_buildlog(d)
        footers(d)
        out = DST + os.path.basename(src).replace("_v1.docx", "_v2.docx")
        os.makedirs(DST, exist_ok=True)
        d.save(out); print("wrote", out)
def row_sub(d, first, old, new):
    """table row whose first cell is exactly `first`: substring replace in the one cell that holds `old`"""
    n = 0
    for t in d.tables:
        for r in t.rows:
            if r.cells[0].text == first:
                for c in r.cells[1:]:
                    p = c.paragraphs[0]
                    if old in p.text: settext(p, p.text.replace(old, new)); n += 1
    if n != 1: sys.exit(f"row_sub {first}: {n}")
def extra_guide(d):
    key_cell(d, "1a", "i: SF", "i: M3")
    code_cell(d, "what", "M3", "or says semiconductor and superconductor are the same.", "or says semiconductor and superconductor are the same, or treats a diode as an ordinary conductor that passes current both ways.")
    code_cell(d, "where", "M3", "Classifying by resistivity (L2);", "The diode's one-way result in the five-material test (L1, L4); classifying by resistivity (L2);")
    code_cell(d, "tally", "M3", "Mixes up conductor, semiconductor, insulator, superconductor", "Mixes up conductor, semiconductor, insulator, superconductor; diode seen as an ordinary conductor")
    sub(d, "so it lets almost no current through (not none).", "so it lets almost no current through (not none). It also checks that a diode, the unit's fifth test material, lets current through one way only, so it is not an ordinary conductor (line 1a i, Lessons 1 and 4).")
    sub(d, "or read a high resistivity as a good conductor (M3).", "or read a high resistivity as a good conductor (M3). Some think a diode passes current both ways, like copper (M3).")
    sub(d, "and the words 'almost no current'.", "and the words 'almost no current'. Then Lesson 4: re-run the diode forward and reversed and ask 'Is that how copper behaves?'")
    replace(d, "L1, L2 (L7 for wiring)", "L1, L2, L4 (L7 for wiring)")
    sub(d, "b) distinguish between them; f) describe applications (household wiring)", "b) distinguish between them; f) describe applications (household wiring); the diode's one-way result (beyond the KICD list, taught in Lessons 1 and 4)")
    sub(d, "the diode and its symbol (Lessons 1, 4, 7)", "the diode symbol and the p-n junction (Lessons 4, 7; the diode's one-way result is tested by line 1a i)")
def extra_buildlog(d):
    sub(d, "Build Log: Introduction to Electronics Pre/Post Assessment (v1)", "Build Log: Introduction to Electronics Pre/Post Assessment (v2)")
    sub(d, "Nine misconception codes (M1 to M9) plus SF. They are listed", "Nine misconception codes (M1 to M9) plus SF (v2 widened M3 to cover a diode taken as an ordinary conductor; no code was added; see Section 12). They are listed")
    row_sub(d, "Beyond KICD", "Beyond KICD: not tested.", "Beyond KICD, but the diode's one-way result (L1, L4) is tested by line 1a i because the lesson plans teach it. The diode symbol and the p-n junction are not tested.")
    sub(d, "Nothing about diodes is tested.", "v1 tested nothing about diodes; v2 tests only the one-way result (line 1a i), because the lesson plans, not KICD alone, decide what is tested (Mark, 6 December 2026).")
    replace(d, "Every question tests a KICD outcome; nothing beyond KICD is tested.", "Every question tests a KICD outcome; the one beyond-KICD item is the diode's one-way result (line 1a i), tested because the lesson plans teach it.")
    replace(d, "Done. Map in Section 2 and the Teacher Guide. Diode, resistivity numbers, Meissner effect, YBCO and mercury are beyond KICD or not tested.", "Done. Map in Section 2 and the Teacher Guide. Resistivity numbers, Meissner effect, YBCO, mercury, the diode symbol and the p-n junction are beyond KICD or not tested.")
    replace(d, "The diode (Lessons 1, 4, 7) is beyond KICD and not tested. Should the SoW owner shorten or keep it?", "v2 tests only the diode's one-way result (line 1a i, Lessons 1 and 4), although the diode is beyond KICD. Is that right? Should the SoW owner shorten or keep the diode?")
    sub(d, "scripts/prepost_check.py was run on this folder with --unit-id ARES-U-80C56AHZ.", "scripts/prepost_check.py was run on the v2 folder with --version v2 --unit-id ARES-U-80C56AHZ.")
    cov = [
     ("1", "ARES-L-4D1V4YZE", "1a i (v2: a diode lights a bulb one way round only; M3 widened), 1a ii, 1b A and 3b A (insulators have electrons; M1)."),
     ("2", "ARES-L-JQA7KY7T", "Q1 1b B, 1b C, 1c B, 1c D, 1a iii, 1c A (resistivity, almost no current; M2, M3); Q6 6a i."),
     ("3", "ARES-L-D04VZHH6", "Q2 (warming a semiconductor and a metal; M4, M5), Q3 (energy gap; M5), Q6."),
     ("4", "ARES-L-C5NFHZK3", "Q4 (n-type, p-type, holes, neutrality, doping raises conductivity; M6, M7, M8); the diode's one-way result by 1a i (M3)."),
     ("5", "ARES-L-V12CGXAZ", "Q3 (band model and energy gaps; M5)."),
     ("6", "ARES-L-G1Q4YY78", "Q5 (zero resistance below the critical temperature; M9, M3) and Q6."),
     ("7", "ARES-L-Y2PDSM63", "No line of its own: it integrates Lessons 1 to 6, and its case studies are the contexts of Q1 (house wiring), Q4 (Garissa solar plant) and Q5 (MRI). Microchips and car wiring are not tested."),
    ]
    secs = [
     ("v2 changes (from v1; 30 lines and 33 points unchanged)", [
      "Built on the CURRENT 7 lessons, cited by permanent lessonId. One line was swapped; nothing was added.",
      "1a i (was: copper lets current flow easily, so it is used inside the cable, SF) is now 'a diode lights a bulb when connected one way round but not when reversed, so it is not an ordinary conductor' (true; M3; Lesson 1, ARES-L-4D1V4YZE, and Lesson 4, ARES-L-C5NFHZK3). The copper idea is still tested by 1c D.",
      "Answer-key letters, T/F pattern (1a: T F F) and the A to D spread are unchanged."]),
     ("Code changes (nine codes plus SF)", [
      "No code added. M3 widened: also 'treats a diode as an ordinary conductor that passes current both ways' (1a i). The audit's M10 (diode) was merged into M3 and its optional M11 (holes in applications) was not added, to stay within nine codes. Lesson 7's solar and chip case studies are covered through Q4 and Q5, not separately."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", [r for r in cov]),
      "If lessons are added or split, re-check the lesson numbers in the Teacher Guide (KICD table, 'If many miss it', 'Where the unit addresses it', 'after Lesson 7') and the lessonIds table in Section 10. Lesson 7 (case studies) is the only lesson without a line of its own."]),
    ]
    append_sections(d, secs)

if __name__ == "__main__": main()
