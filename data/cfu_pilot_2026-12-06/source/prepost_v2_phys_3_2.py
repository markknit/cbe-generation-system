#!/usr/bin/env python3
"""Build Physics_Current_Electricity_v2 (phys_3_2) from v1 by in-place text edits (template: prepost_v2_phys_2_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_3_2.py   (from repo root; needs python-docx from venv)
Four swaps (31 lines stay 31, 34 points): 1a i, 1c C, 2a ii, 5a ii. Codes: M9 added (fuse/overload); M1, M3, M7 widened. v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Current_Electricity_v1/", R + "Physics_Current_Electricity_v2/"
EDITS = {
 "QuestionBooklet": [
  ("i.  Each classroom tube is on its own branch, with its own path to the supply.",
   "i.  If too many appliances are plugged into one socket, the total current can rise above the fuse's rating and the fuse melts."),
  ("C.  A fluorescent tube does not need a complete loop to light, so a break makes no difference.",
   "C.  A tube needs only one wire from the supply to light, so a break in the loop makes no difference."),
  ("ii.  An ammeter\u00a0is connected in the loop, in series with the bulbs.",
   "ii.  A fourth identical bulb added in series would make the current smaller than 0.10 A."),
  ("ii.  The battery pack pushes harder in the parallel circuit, so the e.m.f. of the pack is bigger.",
   "ii.  Three bulbs in parallel have a larger total resistance than one bulb on its own, so the pack supplies less current."),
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
def extra_guide(d):
    key_cell(d, "1a", "i: SF", "i: M9")
    key_cell(d, "1c", "C: SF", "C: M3")
    key_cell(d, "2a", "ii: SF", "ii: M1")
    key_cell(d, "5a", "ii: M2", "ii: M7")
    # codes
    code_cell(d, "what", "M1", "or a battery gives the same current whatever the circuit.", "or a battery gives the same current whatever the circuit, so adding a bulb in series leaves the current unchanged.")
    code_cell(d, "what", "M3", "or a series circuit keeps working with a gap.", "or a series circuit keeps working with a gap, or a bulb needs only one wire to light (no complete loop).")
    code_cell(d, "what", "M7", "or thinks adding a parallel branch raises the resistance.", "or thinks adding a parallel branch (a bulb or an appliance) raises the total resistance and so lowers the current (line 5a ii).")
    code_cell(d, "tally", "M1", "Current is used up or passed on", "Current is used up, passed on or unchanged by extra series bulbs")
    code_cell(d, "tally", "M3", "Mixes up series and parallel", "Mixes up series and parallel; one wire is enough")
    code_cell(d, "tally", "M7", "Adds all resistors in series", "Adds all resistors in series, or a parallel branch raises R")
    add_code_row(d, ["M9", "Fuse and overload: a fuse blows because the voltage is too high, or has nothing to do with the total current, so many appliances on one socket are no danger.", "Domestic wiring: the branch currents add, and a fuse melts when the total passes its rating (L11); parallel branches and their currents (L8)."])
    add_code_row(d, ["M9", "Fuse blows because of voltage, not total current", ""])
    # Q notes
    sub(d, "parallel branches are separate loops, a series string has one loop.", "parallel branches are separate loops, a series string has one loop. It also checks that a bulb needs a complete loop (1c C, Lesson 2) and that too many appliances on one socket push the total current past the fuse's rating (1a i, Lesson 11).")
    sub(d, "Some give reasons that have nothing to do with the connection (SF).", "Some think a bulb needs only one wire, so a break changes nothing (M3), or that a fuse blows because of the voltage and not the total current (M9). Some give reasons that have nothing to do with the connection (SF).")
    sub(d, "Then Lesson 2 (trace the loop with a finger) and Lesson 8 (why one failed tube does not darken the others).", "Then Lesson 2 (trace the loop with a finger) and Lesson 8 (why one failed tube does not darken the others). For the fuse line, Lesson 11 (Domestic Wiring and Safety): add the 12.5 A and 8.33 A of the kettle and heater and compare with the 13 A fuse.")
    sub(d, "Whether learners can use current", "Whether learners know that adding a bulb in series lowers the current (2a ii, Lesson 7), and can use current")
    sub(d, "Some mix up the series loop with parallel branches (M3).", "Some think adding a bulb in series leaves the current unchanged (M1). Some mix up the series loop with parallel branches (M3).")
    sub(d, "Whether learners link the brightness of a bulb to its power, P = IV,", "Whether learners know that parallel branches together have a smaller total resistance, so the supply gives more current (5a ii, Lesson 8), and link the brightness of a bulb to its power, P = IV,")
    sub(d, "or that a battery gives the same current or the same p.d. whatever the circuit (M8, M1, M2).", "or that a battery gives the same current or the same p.d. whatever the circuit (M8, M1, M2), or that adding parallel bulbs raises the total resistance (M7).")
    sub(d, "Lesson 7 (Resistors in Series) gives the 3.0 V and 0.10 A.", "Lesson 7 (Resistors in Series) gives the 3.0 V and 0.10 A. Lesson 8 (Resistors in Parallel): 1/R = 3/30 gives 10 Ω, less than one bulb's 30 Ω, so the battery current is 0.90 A.")
    # KICD table
    replace(d, "L1, L2, L8", "L1, L2, L8, L11")
    sub(d, "(how series and parallel circuits behave); e) appreciate applications of current electricity in day-to-day life", "(how series and parallel circuits behave); e) appreciate applications of current electricity in day-to-day life (the fuse and an overloaded socket, domestic wiring, Lesson 11, are beyond the KICD content list but are taught in the unit)")
    # not-tested paragraph
    sub(d, "Circuit symbols (Lesson 2), kWh cost (Lesson 10) and domestic wiring and safety (Lesson 11) are not in the KICD content list, so they are left out on purpose. A teacher may want a second form for the KICD items that did not fit.",
        "Circuit symbols (Lesson 2) and kWh cost (Lesson 10) are not in the KICD content list and are not tested. The v2 test touches two ideas that are in the lesson plans but not in the KICD list, each with one line: the fuse and an overloaded socket (line 1a i, Lesson 11) and a bulb's need for a complete loop (option 1c C, Lesson 2). The I = P/V calculation of Lesson 11 is not tested. A teacher may want a second form for the KICD items that did not fit.")
def extra_buildlog(d):
    sub(d, "Build Log: Current Electricity Pre/Post Assessment (v1)", "Build Log: Current Electricity Pre/Post Assessment (v2)")
    sub(d, "Eight misconception codes (M1 to M8) plus SF and calc, listed", "Nine misconception codes (M1 to M9) plus SF and calc (v2 added M9 and widened M1, M3 and M7; see Section 11), listed")
    sub(d, "Symbols, cells in series and parallel, kWh cost, and domestic wiring and safety are not tested. An earlier idea for an overloaded-socket question (Lesson 11) was dropped for that reason.",
        "Symbols, cells in series and parallel, and kWh cost are not tested. v1 also left out the overloaded-socket idea (Lesson 11) for that reason; v2 brings it back as one line (1a i) because the lesson plans, not KICD alone, decide what is tested (Mark, 6 December 2026).")
    replace(d, "Every question tests a KICD outcome; nothing beyond KICD is tested.", "Every question tests a KICD outcome; the only content beyond the KICD list is line 1a i (fuse, Lesson 11) and option 1c C (a bulb needs a complete loop, Lesson 2), tested because the lesson plans teach them.")
    replace(d, "Done. Map in Section 2 and the Teacher Guide. Domestic wiring, symbols, kWh cost and cells in series and parallel (beyond KICD) are not tested.", "Done. Map in Section 2 and the Teacher Guide. Symbols, kWh cost and cells in series and parallel (beyond KICD) are not tested.")
    replace(d, "Domestic wiring and safety (L11) and kWh cost (L10) are taught but are not in the KICD content list. They were left out. Do teachers want them tested anyway?",
        "v2 tests domestic wiring (L11) with one line (1a i) and a bulb's need for a complete loop (L2) with one option (1c C), although neither is in the KICD content list. Is that right, or should they come out again? kWh cost (L10) is still not tested.")
    sub(d, "Beyond KICD: not tested.", "Beyond KICD. v2 tests the fuse idea (L11, line 1a i) and the complete loop (L2, option 1c C) because the lesson plans teach them. Symbols, cells in series and parallel, and kWh cost are not tested.")
    L = {1: "ARES-L-ED5NEF7V", 2: "ARES-L-7X9968CH", 3: "ARES-L-SXTYTMHN", 4: "ARES-L-4GSDYPWQ", 5: "ARES-L-AA0PSENP", 6: "ARES-L-4MM5WMAD", 7: "ARES-L-D5X6RQRW", 8: "ARES-L-HCW5ZXF6", 9: "ARES-L-8553PSCC", 10: "ARES-L-Z7QQSZZH", 11: "ARES-L-X8SJQWQD", 12: "ARES-L-QASQMAAB"}
    cov = [
     (1, "Q1 (1a ii, 1a iii, 1b, 1c): series string is one loop, parallel branches are separate loops (M3, M1)."),
     (2, "Q1 option 1c C (v2: a bulb needs a complete loop, one wire is not enough; M3 widened). Symbols are not tested."),
     (3, "Q2 (2a i, 2b, 2c): the same current at every point of a series loop (M1)."),
     (4, "Q2 2a iii, 2b C, 2c B and Q4 4a i, 4b A (p.d. shared in series; e.m.f. as energy per charge; M2)."),
     (5, "Q7 (V = IR, ohmic and non-ohmic, M5). The resistor colour code is not tested."),
     (6, "Q3 (length, thickness and resistance, M4) and 7a ii."),
     (7, "Q2 2a ii (v2: a fourth series bulb lowers the current; M1), 2a iii, 5c B; Q6 (calc)."),
     (8, "Q5 5a ii (v2: parallel bulbs together have a smaller total resistance, M7), Q1 1b and 1c, Q6 (M7). The metre bridge is not tested."),
     (9, "Q4 (internal resistance, V = E - Ir, M6) and Q6 (mixed network, M7, calc). Cells in series and parallel are not tested."),
     (10, "Q5 (P = IV, M8). kWh cost is not tested."),
     (11, "Q1 1a i (v2: the total current can pass the fuse's rating and the fuse melts; M9). The I = P/V calculation is not tested."),
     (12, "No line of its own: it integrates Lessons 1 to 11, and its anchoring phenomena (tubes, dim and bright bulbs) are the contexts of Q1, Q2 and Q5."),
    ]
    rows = [(str(n), L[n], t) for n, t in cov]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "Built on the CURRENT 12 lessons, cited by permanent lessonId. Four lines were swapped; nothing was added, so the line count stays 31.",
      "1a i (was: each classroom tube is on its own branch, SF) is now 'too many appliances on one socket can take the total current above the fuse's rating and melt the fuse' (true; M9; Lesson 11, ARES-L-X8SJQWQD). Parallel branches are still tested by 1b C and 1c A.",
      "1c C (was: a fluorescent tube does not need a complete loop to light, SF) is now 'a tube needs only one wire from the supply to light, so a break in the loop makes no difference' (M3; Lesson 2, ARES-L-7X9968CH). It is now the longest option in 1c, so the correct option 1c A is not the longest (checker rule).",
      "2a ii (was: an ammeter is connected in series with the bulbs, SF) is now 'a fourth identical bulb in series would make the current smaller than 0.10 A' (true; M1; Lesson 7, ARES-L-D5X6RQRW).",
      "5a ii (was: the battery pack pushes harder in parallel, M2) is now 'three bulbs in parallel have a larger total resistance than one bulb, so the pack supplies less current' (false; M7; Lesson 8, ARES-L-HCW5ZXF6). The 'pushes harder' idea (Lesson 1) stays in 5b A and 5c B (M2).",
      "Answer-key letters, T/F pattern and the A to D spread are unchanged. The correct option is still never the longest (1c C is the longest option in 1c)."]),
     ("Code changes (nine codes plus SF and calc)", [
      "New M9: fuse and overload (a fuse blows because of voltage, not the total current). Added by swapping a line, not a question.",
      "M1 widened: also 'adding a bulb in series leaves the current unchanged' (2a ii). M3 widened: also 'a bulb needs only one wire to light' (1c C). M7 already named 'a parallel branch raises the resistance'; it now has a line (5a ii).",
      "The audit's proposed M10 (kWh time ignored) was not added: kWh cost is beyond KICD and stays untested, which keeps the set at nine codes."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", rows),
      "If lessons are added to the unit (a metre-bridge lesson, a split of Lesson 9), re-check: (1) the lesson numbers in the Teacher Guide (the KICD table, the 'If many miss it' lines, the 'Where the unit addresses it' column, 'before Lesson 1 and after Lesson 12') and in this log; (2) the lessonIds table in Section 9 and the table above; (3) a metre-bridge lesson would bring a new central idea (the balance condition and an unknown resistance) that no line tests: it would need one swapped line or option and may need a code decision; (4) if Lesson 9 is split, mixed circuits (Q6, M7, calc) and cells with internal resistance (Q4, M6) go to different lessonIds, and Lessons 10 to 12 move up one number. Their lessonIds do not change."]),
    ]
    append_sections(d, secs)

if __name__ == "__main__": main()
