#!/usr/bin/env python3
"""Build Physics_Electrostatics_v2 (phys_3_4) from v1 by in-place text edits (template: prepost_v2_phys_2_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_3_4.py   (from repo root; needs python-docx from venv)
One swap (2a iv) and one recode (4a iii: SF -> M9); 31 lines stay 31, 34 points. M5 and M9 widened; no new code. v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Electrostatics_v1/", R + "Physics_Electrostatics_v2/"
EDITS = {
 "QuestionBooklet": [
  ("iv.  The paper pieces are pushed away from the rubbed balloon before they touch it.",
   "iv.  After a paper piece touches the rubbed balloon, it keeps being pulled towards the balloon, because paper is neutral."),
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
    key_cell(d, "2a", "iv: M4", "iv: M5")
    key_cell(d, "4a", "iii: SF", "iii: M9")
    code_cell(d, "what", "M5", "or induction and separation need no earthing or no second conductor.", "or induction and separation need no earthing or no second conductor; or a paper piece (or any object) that touches a charged one takes no charge and keeps being pulled.")
    code_cell(d, "where", "M5", "Contact gives the SAME sign (L5);", "Contact gives the SAME sign, so a paper piece that touches the balloon takes its sign and is pushed away (L5);")
    code_cell(d, "what", "M9", "instead of letting charge flow safely to the Earth.", "instead of letting charge flow safely to the Earth; or conductors and insulators are mixed up (a metal keeps its charge, an insulator lets it flow, the insulating stopper has no job).")
    code_cell(d, "where", "M9", "Lightning conductor and fuel tanker earthing:", "Free and bound electrons, conductors and insulators (L4); the insulating stopper (L8); lightning conductor and fuel tanker earthing:")
    code_cell(d, "tally", "M5", "Methods of charging mixed up (sign)", "Methods of charging mixed up (sign); touched paper stays neutral")
    code_cell(d, "tally", "M9", "Protective devices store or block charge", "Protective devices store or block charge; conductors and insulators mixed up")
    sub(d, "(the supporting phenomenon: paper pieces).", "(the supporting phenomenon: paper pieces), and that a paper piece that has touched the balloon takes its sign and is pushed away (line 2a iv, Lesson 5).")
    sub(d, "or think the paper must already be charged (M4).", "or think the paper must already be charged (M4), or that a paper piece that has touched the balloon stays neutral and keeps being pulled (M5).")
    sub(d, "Lesson 7 (field line drawing activity: arrows away from positive, towards negative).", "Lesson 7 (field line drawing activity: arrows away from positive, towards negative). Lesson 5 (Charging by Contact) for why the paper pieces touch the balloon and then fall off.")
    sub(d, "more divergence means the same sign.", "more divergence means the same sign. It also checks that the insulating stopper keeps the charge on the metal parts (line 4a iii, Lesson 4).")
    sub(d, "Some do not link the leaf to charge at all (SF).", "Some think the insulating stopper has no job, or that a metal holds charge as well as an insulator does (M9). Some do not link the leaf to charge at all (SF).")
    sub(d, "Lesson 5 for charge on the cap, stem and leaf.", "Lesson 5 for charge on the cap, stem and leaf. Lesson 4 (Conductors and Insulators) for why the stem needs an insulating stopper.")
    replace(d, "L2, L6, L7", "L2, L5, L6, L7")
    replace(d, "L8 (L5, L6)", "L8 (L4, L5, L6)")
    sub(d, "Content: force between charges (law of electrostatics) and electric field patterns; a) explain the origin of charges in a material", "Content: force between charges (law of electrostatics) and electric field patterns; a) explain the origin of charges in a material; b) describe methods of charging a conductor (contact, line 2a iv)")
    sub(d, "d) explain functions of the various parts of an electroscope; f) appreciate uses of an electroscope", "d) explain functions of the various parts of an electroscope; f) appreciate uses of an electroscope; Content: conductors and insulators (line 4a iii)")
    sub(d, "conductors and insulators (Lesson 4), the triboelectric order", "the conductor and insulator circuit test (Lesson 4; the idea is touched by line 4a iii and the Q5 options), the triboelectric order")
def extra_buildlog(d):
    sub(d, "Build Log: Electrostatics Pre/Post Assessment (v1)", "Build Log: Electrostatics Pre/Post Assessment (v2)")
    sub(d, "Nine misconception codes (M1 to M9) plus SF. They are listed", "Nine misconception codes (M1 to M9) plus SF (v2 widened M5 and M9; no code was added; see Section 11). They are listed")
    row_sub(d, "b) describe methods of charging a conductor", "Separation by one True/False line only.", "Separation by one True/False line only. v2: contact on a paper piece by line 2a iv (Lesson 5).")
    row_sub(d, "d) explain functions of the various parts of an electroscope", "The case is not tested.", "The case is not tested. v2: the insulating stopper (line 4a iii) is coded M9 (conductors and insulators).")
    row_sub(d, "Content: conductors and insulators (experience: conduction and insulation properties)", "NOT tested directly (line limit). Free electrons appear in Q5c.", "The nine-material circuit test is not tested. The idea is touched by line 4a iii (the insulating stopper) and by the Q5 options (5a iii, 5c A), which v2 codes M9 as 'conductors and insulators mixed up'. Free electrons appear in Q5c.")
    cov = [
     ("1", "ARES-L-XH5WF460", "Q1 1b D and Q2 2c B (the balloon as a magnet; M3)."),
     ("2", "ARES-L-1TZNKYZC", "Q1 1a ii (charges already in atoms; M1), Q2 2a i to 2a iii (the rule for like and unlike charges, field lines; M3)."),
     ("3", "ARES-L-N0E2Z6XM", "Q1 (electrons move, protons do not, charge is not made; M1, M2)."),
     ("4", "ARES-L-2MRVBSSF", "Q4 4a iii (v2: recoded SF to M9, the insulating stopper keeps charge on the metal), Q5 5a iii and 5c A (M9). No line of its own: the balloon-and-spoon idea is carried by M9 options."),
     ("5", "ARES-L-EQRQ9111", "Q3 3a i, 3b A, 3c C (contact gives the same sign; M5) and Q2 2a iv (v2: a paper piece that touched the balloon is pushed away; M5)."),
     ("6", "ARES-L-8R71KXDF", "Q3 (induction, earthing, separation; M5, M6), Q2 2b and 2c (neutral objects are attracted; M4)."),
     ("7", "ARES-L-CCXAYBQK", "Q5 5a i, 5b B, 5c B and Q6 (outer surface, points; M7), Q2 2a iii (field lines)."),
     ("8", "ARES-L-5T64YS09", "Q4 (why the leaf rises, the sign test; M8)."),
     ("9", "ARES-L-HANCQK2H", "Q5 (lightning conductor, tanker chain; M9). The photocopier and the precipitator are not tested."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "Built on the CURRENT 9 lessons, cited by permanent lessonId. One line was swapped and one line was recoded; nothing was added.",
      "2a iv (was: the paper pieces are pushed away from the rubbed balloon before they touch it, false, M4) is now 'after a paper piece touches the rubbed balloon, it keeps being pulled towards the balloon, because paper is neutral' (false; M5; Lesson 5, ARES-L-EQRQ9111). M4 (a neutral object cannot be attracted) stays in 2b A and 2c A.",
      "4a iii (text unchanged: the insulating stopper stops the charge from leaking away from the metal stem; true) is recoded from SF to M9, widened to 'conductors and insulators mixed up' (Lesson 4, ARES-L-2MRVBSSF, and Lesson 8, ARES-L-5T64YS09). 5a iii and 5c A already carried M9 in that sense.",
      "Answer-key letters, T/F pattern and the A to D spread are unchanged."]),
     ("Code changes (nine codes plus SF)", [
      "No code added. M5 widened: also 'a paper piece that touches a charged object takes no charge' (2a iv). M9 widened: also 'conductors and insulators mixed up' (4a iii, 5a iii, 5c A). The audit's proposed M10 (conductor and insulator charge retention) was merged into M9 to stay within nine codes."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Weakest link: Lesson 4 has no line of its own; its idea is carried by one recoded line and two options coded M9. Lesson 9's photocopier and precipitator are not tested. If lessons are added (KICD suggests 12), re-check the lesson numbers in the Teacher Guide (KICD table, 'If many miss it', 'Where the unit addresses it', 'after Lesson 9') and the lessonIds table in Section 9."]),
    ]
    append_sections(d, secs)

if __name__ == "__main__": main()
