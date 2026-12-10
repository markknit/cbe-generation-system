#!/usr/bin/env python3
"""Build Chemistry_Introduction_to_Salts_v2 (chem_2_1) from v1 by in-place text edits (template: prepost_v2_bio_3_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_2_1.py   (from repo root; needs python-docx from venv)
Three swaps (2a iii, 3a i, 3c C), one recode (3b C: M3 -> M9), new code M9 (route follows solubility), M3 and M4 widened.
29 lines stay 29, 32 points. v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Chemistry_Introduction_to_Salts_v1/", R + "Chemistry_Introduction_to_Salts_v2/"
EDITS = {
 "QuestionBooklet": [
  ("iii.  Copper sulphate is blue, so it cannot dissolve in water.",
   "iii.  Every sulphate dissolves in water, as copper sulphate does."),
  ("i.  A salt, calcium chloride, is made in this reaction.",
   "i.  In another test, zinc and dilute hydrochloric acid make zinc chloride and hydrogen gas, which burns with a pop."),
  ("C.  More limestone makes the acid stronger, so the reaction goes faster.",
   "C.  Any salt is made this way, even an insoluble one."),
 ],
 "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")],
}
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
    h = [p for p in d.paragraphs if start in p.text[:6 + len(start)]]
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
    key_cell(d, "3b", "C: M3", "C: M9")
    key_cell(d, "3c", "C: M4", "C: M9")
    code_cell(d, "what", "M3", "or that a salt that does not dissolve behaves like one that does.", "or that a salt that does not dissolve behaves like one that does, or that every sulphate dissolves.")
    code_cell(d, "where", "M3", "Lesson 2 (solubility rules;", "Lesson 2 (solubility rules, including that most sulphates dissolve but barium, lead and calcium sulphates do not;")
    code_cell(d, "tally", "M3", "Guesses solubility from look or taste; carbonates dissolve", "Guesses solubility from look or taste; carbonates or all sulphates dissolve")
    code_cell(d, "what", "M4", "Muddles the products of an acid reaction (which gas, whether a salt is made)", "Muddles the products of an acid reaction (which gas: hydrogen from a metal, carbon dioxide from a carbonate; whether a salt is made)")
    add_code_row(d, ["M9", "Does not choose the preparation route from solubility: thinks one method makes every salt (even an insoluble one), or that the soluble salt is collected on the filter paper instead of from the clear liquid.", "Lesson 4 (evaporate the clear liquid to get crystals; the extra solid is what stays on the filter); Lesson 5 (Salt Preparation Decision Tree and Method Comparison Chart: soluble salt, acid route; insoluble salt, mix two solutions)."])
    add_code_row(d, ["M9", "Wrong preparation route; salt taken from the filter paper", ""])
    sub(d, "the gas tests, the teacher's", "the gas tests (line 3a i asks only which gas zinc and acid give), the teacher's")
    sub(d, "Several things the unit teaches are not tested:", "Several things the unit teaches are not tested (v2 adds three small checks: that not every sulphate dissolves, line 2a iii; the hydrogen from zinc and acid, line 3a i; and that the salt is taken from the clear liquid, not the filter paper, and that one method does not suit every salt, lines 3b C and 3c C):")
    row_sub(d, "2  Githeri Water and Kettle Scale", "(solubility of chlorides, carbonates, nitrates and sulphates)", "(solubility of chlorides, carbonates, nitrates and sulphates; line 2a iii: not every sulphate dissolves)")
    row_sub(d, "3  Making Calcium Chloride from Limestone", "(acid and carbonate; writing balanced equations)", "(acid and carbonate; acid and metal, line 3a i; choosing the method; writing balanced equations)")
    sub(d, "and an equation is balanced with numbers in front. Situation:", "and an equation is balanced with numbers in front. For contrast, zinc and acid give hydrogen (line 3a i, Lesson 3), and the salt is taken from the clear liquid, not the filter paper (3b C, 3c C, Lesson 4). Situation:")
    sub(d, "(the unit's first supporting phenomenon).", "(the unit's first supporting phenomenon). Line 2a iii checks that not every sulphate dissolves (Lesson 2).")
    sub(d, "only salty-tasting salts dissolve (M3, M1).", "only salty-tasting salts dissolve (M3, M1), or that every sulphate dissolves (M3).")
    sub(d, "Learners may think the gas is hydrogen, or that the salt turns into the gas (M4).", "Learners may think the gas from limestone is hydrogen, or that zinc and acid give carbon dioxide or no salt, or that the salt turns into the gas (M4). Some think one method makes every salt, or that the dissolved salt is collected on the filter paper (M9).")
    sub(d, "Some think the salt stays on the filter paper (M3).", "Some think calcium chloride is insoluble and stays on the filter paper (M3).")
    sub(d, "Lesson 4 (calcium chloride from marble chips and the limewater test) and Lesson 3 (the hydrogen pop test, for contrast).", "Lesson 4 (calcium chloride from marble chips and the limewater test; the clear liquid is heated to get crystals) and Lesson 3 (the hydrogen pop test, for contrast). Lesson 5 (the Salt Preparation Decision Tree): ask 'Soluble or insoluble salt: which route?'")

def extra_buildlog(d):
    sub(d, "Build Log: Introduction to Salts Pre/Post Assessment (v1)", "Build Log: Introduction to Salts Pre/Post Assessment (v2)")
    sub(d, "Eight misconception codes (M1 to M8) plus SF.", "Nine misconception codes (M1 to M9) plus SF (v2: M9 added for the preparation route; M3 and M4 widened; see Section 12).")
    row_sub(d, "b) prepare salts using appropriate methods in the laboratory", "Acid + metal, metal oxide and base are not tested directly; the preparation itself is practical.", "v2 adds line 3a i (zinc and acid make hydrogen, Lesson 3) and M9 on 3b C and 3c C (the route and where the salt is collected). Metal oxide and base are not tested directly; the preparation itself is practical.")
    row_sub(d, "Content: solubility of salts (chlorides, carbonates, nitrates and sulphates)", "Sulphates are used only in Q6 (barium sulphate).", "Sulphates: Q6 (barium sulphate) and, in v2, line 2a iii (not every sulphate dissolves). Nitrates are used in the Q4 data only.")
    row_sub(d, "Content: methods of preparation (direct synthesis, acids and metals, acids and bases, acids and carbonates/hydrogen carbonates, precipitation)", "Direct synthesis, metals and bases: not tested.", "v2: acid and metal by line 3a i (hydrogen); route choice by M9 (3b C, 3c C). Direct synthesis and bases: not tested.")
    sub(d, "Balancing in Q3 (the idea that small numbers in a formula are not changed). Ionic equations are not tested (see Section 8).", "Balancing in Q3 (the idea that small numbers in a formula are not changed). Ionic equations are not tested (see Sections 8 and 12).")
    sec = [
     ("1", "ARES-L-QZMWX9CB", "Q1 (salt is not only table salt; normal and acidic; M1, M2). Basic and double salts are only distractor ideas, not tested."),
     ("2", "ARES-L-F77T2SCM", "Q2 2a to 2c (solubility by type, not look; M3, M1), v2: 2a iii (not every sulphate dissolves; M3)."),
     ("3", "ARES-L-W3SPK5TW", "Q3 3a i (v2: zinc and acid make hydrogen, burns with a pop; M4), 3a ii (balancing; M5)."),
     ("4", "ARES-L-E5D5ZQ5G", "Q3 3a iii, 3b, 3c (carbon dioxide, excess limestone filtered; M3, M4), v2: 3b C and 3c C (salt taken from the filter paper, one method for every salt; M9). Acid + base to an endpoint is not tested."),
     ("5", "ARES-L-XJVD6M5X", "Q4 4a, 4b, 4c (a solid forms only if a new insoluble salt can form; M6, M3); 3c C (v2, M9). Net ionic equations and spectator ions are not tested."),
     ("6", "ARES-L-KR8EHKHG", "Q5 (take in water vapour, lose water, no change; M7, M2)."),
     ("7", "ARES-L-BG2Z1C5X", "Q6 (use follows property: pigment, water softening, preserving, run-off; M8, M3, M6)."),
     ("8", "ARES-L-P3XXQWFT", "No line of its own (capstone); carried by the whole test and by SF options."),
    ]
    secs = [
     ("v2 changes (from v1; 29 lines and 32 points unchanged)", [
      "Three lines or options were swapped; nothing was added. (1) 2a iii (was: copper sulphate is blue, so it cannot dissolve, F, M3) is now 'Every sulphate dissolves in water, as copper sulphate does' (F, M3; Lesson 2). The look-based idea is still carried by 2a ii, 2b C and 2c A. (2) 3a i (was: a salt, calcium chloride, is made in this reaction, T, M4) is now 'In another test, zinc and dilute hydrochloric acid make zinc chloride and hydrogen gas, which burns with a pop' (T, M4; Lesson 3). (3) 3c C (was: more limestone makes the acid stronger, M4) is now 'Any salt is made this way, even an insoluble one' (M9; Lesson 4/5). One recode: 3b C ('so that the calcium chloride stays on the filter paper as a solid') changed from M3 to M9. The answer-key letters and the True/False pattern (3a: T F T) are unchanged; no wrong option was left without a code."]),
     ("Code changes (nine codes plus SF)", [
      "M9 added (does not choose the preparation route from solubility; the soluble salt is taken from the filter paper). It brings the set to the nine-code cap. M3 widened (every sulphate dissolves) and M4 widened (the hydrogen from a metal named beside the carbon dioxide from a carbonate). The audit also asked for a code for hydrogen: M4 already covers 'which gas', so no tenth code was added. M1, M2, M5, M6, M7 and M8 keep their meaning and numbers. v1 and v2 tallies stay comparable for M1, M2, M5, M6, M7 and M8; M3, M4 and M9 changed by one or two lines (3b C moved from M3 to M9; 3c C moved from M4 to M9), so compare those three with care."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov := sec),
      "Weakest links: Lessons 3 and 4 have one or two coded lines each; Lesson 5 is carried by Q4 only."]),
     ("For the teacher to judge (v2)", [
      "Lines not covered because of the nine-code cap and the swap-only rule: basic and double salts (Lesson 1), the net ionic equation and spectator ions (Lesson 5), and acid + base neutralised to an endpoint (Lesson 4). Which of these must a test show?",
      "Is 3a i (zinc and acid, hydrogen) enough for Lesson 3, which also teaches acid + metal oxide and the excess-solid method? Is a hydrogen line inside the limestone question Q3 acceptable?",
      "Do 3b C and 3c C (salt on the filter paper; one method for every salt) check the route idea well enough, or should Q4 carry a separate line on choosing between the acid route and mixing two solutions?",
      "Line 2a iii says every sulphate dissolves, which is false. Learners are taught that barium, lead and calcium sulphates do not dissolve; check that they met this rule in Lesson 2 before the posttest."]),
    ]
    append_sections(d, secs)

if __name__ == "__main__": main()
