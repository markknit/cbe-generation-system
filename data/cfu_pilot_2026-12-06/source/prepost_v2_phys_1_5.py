#!/usr/bin/env python3
"""Build Physics_Moments_and_Equilibrium_v2 from v1 by in-place text edits (same method as prepost_v2_phys_2_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_1_5.py   (from repo root; needs python-docx from venv)"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import glob, os, sys, copy
import docx
def para_texts(d):
    for p in d.paragraphs: yield p
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: yield p
def _uniq(d):
    return list({id(p._p): p for p in para_texts(d)}.values())
def set_text(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)
def replace(d, old, new):
    hits = [p for p in _uniq(d) if p.text == old]
    if not hits: sys.exit(f"NOT FOUND: {old[:80]}")
    for p in hits: set_text(p, new)
def sub(d, old, new):
    n = 0
    for p in _uniq(d):
        if old in p.text:
            set_text(p, p.text.replace(old, new)); n += 1
    if n == 0: sys.exit(f"SUB NOT FOUND: {old[:80]}")
def add_para_after(d, anchor, newtext):
    hits = [p for p in _uniq(d) if p.text.startswith(anchor)]
    if len(hits) != 1: sys.exit(f"anchor {len(hits)} hits: {anchor[:60]}")
    p = hits[0]; new = copy.deepcopy(p._p); p._p.addnext(new)
    from docx.text.paragraph import Paragraph
    set_text(Paragraph(new, p._parent), newtext)
def key_table(d):
    return [t for t in d.tables if t.rows[0].cells[0].text.strip() == "Part"][0]
def set_key(d, part, correct=None, codes=None):
    for r in key_table(d).rows:
        if r.cells[0].text.strip() == part:
            if correct is not None: set_text(r.cells[1].paragraphs[0], correct)
            if codes is not None: set_text(r.cells[2].paragraphs[0], codes)
            return
    sys.exit("key row not found " + part)
def code_tables(d):
    ts = [t for t in d.tables if t.rows[0].cells[0].text.strip() == "Code"]
    return ts[0], ts[1]
def set_code_row(t, code, c1=None, c2=None):
    for r in t.rows:
        if r.cells[0].text.strip() == code:
            if c1 is not None: set_text(r.cells[1].paragraphs[0], c1)
            if c2 is not None: set_text(r.cells[2].paragraphs[0], c2)
            return r
    sys.exit("code row not found " + code)
def del_code_row(t, code):
    for r in t.rows:
        if r.cells[0].text.strip() == code:
            r._tr.getparent().remove(r._tr); return
    sys.exit("del row not found " + code)
def set_row_by_first(d, first_start, col, newtext):
    for t in d.tables:
        for r in t.rows:
            if r.cells[0].text.strip().startswith(first_start):
                set_text(r.cells[col].paragraphs[0], newtext); return
    sys.exit("row not found " + first_start)
def get_row_cell(d, first_start, col):
    for t in d.tables:
        for r in t.rows:
            if r.cells[0].text.strip().startswith(first_start):
                return r.cells[col].text
    sys.exit("row not found " + first_start)
def no_left(d, pat):
    import re
    return [p.text[:80] for p in _uniq(d) if re.search(pat, p.text)]

from docx.table import _Row
def add_code_row(d, newcells):
    """insert a row before SF, cloned from SF; newcells = [code, what, where] (what/where table) or [code, short, ""] (tally)"""
    done = False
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
            done = True
    if not done: sys.exit("code row not added")
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Moments_and_Equilibrium_v1/", R + "Physics_Moments_and_Equilibrium_v2/"
EDITS = {
 "QuestionBooklet": [
  ("i.  The plank can stay level only if both children weigh the same.",
   "i.  While the plank stays level, the log pushes up on it with a force equal to the total weight of the children and the plank."),
  ("iii.  If both children sit the same distance from the log, the plank stays level.",
   "iii.  A plank rests on two supports, and a heavy sack sits nearer the left support. The two supports carry equal loads."),
  ("iii.  The best way to turn the nut is to push the spanner along its length, towards the nut.",
   "iii.  The mechanic pulls the spanner handle at a slant. Only the part of his pull at right angles to the spanner helps to turn the nut."),
 ],
}
def main():
    os.makedirs(DST, exist_ok=True)
    for k in ("QuestionBooklet", "AnswerSheet", "TeacherGuide", "BuildLog"):
        src = glob.glob(SRC + f"*{k}_v1.docx")[0]
        d = docx.Document(src)
        for old, new in EDITS.get(k, []): replace(d, old, new)
        if k == "BuildLog": extra_buildlog(d)
        if k == "TeacherGuide": extra_guide(d)
        out = DST + os.path.basename(src).replace("_v1.docx", "_v2.docx")
        d.save(out); print("wrote", out)
def extra_guide(d):
    replace(d, "DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")
    set_key(d, "5a", "i T   ii T   iii F", "i: M8   ii: M6   iii: M8")
    set_key(d, "6a", "i T   ii F   iii T", "i: M1   ii: M7   iii: M9")
    add_code_row(d, ["M8", "Supports and the force condition: thinks a body balanced on moments needs no support force, or that two supports always share a load equally, wherever the load sits.", "Two points of support: the reactions add up to the load and the nearer support carries more (L4 Part B); the two conditions for equilibrium (L5)."])
    add_code_row(d, ["M9", "Resolving a force: thinks a slanted force acts with its full size along every direction (or only along the line it points), instead of in two perpendicular parts.", "Resolving a force into perpendicular components (L5, second half); the part at right angles to the spanner turns the nut (L2)."])
    add_code_row(d, ["M8", "Support force or equal sharing between two supports", ""])
    add_code_row(d, ["M9", "A slanted force is not resolved into parts", ""])
    set_row_by_first(d, "5  The Bao", 1, get_row_cell(d, "5  The Bao", 1) + "; content: moment about two points of support; equilibrium conditions (lines i and iii)")
    set_row_by_first(d, "5  The Bao", 2, "L4, L5")
    set_row_by_first(d, "6  Spanner", 1, get_row_cell(d, "6  Spanner", 1) + "; content: resolution of forces (line iii)")
    set_row_by_first(d, "6  Spanner", 2, "L2, L5")
    sub(d, "(here 400 N \u00d7 1 m = 200 N \u00d7 2 m).", "(here 400 N \u00d7 1 m = 200 N \u00d7 2 m). Lines i and iii check that a level plank still needs an upward support force equal to the total weight, and that two supports share a load by moments (the nearer support carries more).")
    sub(d, "Many learners think balance needs equal weights, or equal distances (M6), or that the heavier child always wins (M1).",
        "Many learners think balance needs equal weights, or equal distances (M6, in 5a ii, 5b and 5c), or that the heavier child always wins (M1). Some think a level plank needs no support force, or that two supports always carry equal loads (M8).")
    sub(d, "multiply weight by distance on each side of balanced rows.", "multiply weight by distance on each side of balanced rows. Lesson 4 Part B (two spring balances): the reading is bigger on the support nearer the load, and the two readings add up to the load. Lesson 5: the two conditions for equilibrium.")
    sub(d, "(two equal, parallel, opposite forces on different lines: turning only, no resultant force).", "(two equal, parallel, opposite forces on different lines: turning only, no resultant force). Line iii also checks that only the part of a slanted pull at right angles to the spanner turns the nut (resolving a force, Lesson 5).")
    sub(d, "Some think a push along the spanner, or through the pivot, turns the nut (M2).", "Some think a push through the pivot turns the nut (M2), or that a slanted pull acts with its full size along every direction (M9).")
    sub(d, "(one finger on the rim, then two balances pulling in opposite directions).", "(one finger on the rim, then two balances pulling in opposite directions). Lesson 5, second half: resolve a 40 N pull at 30 degrees into its two parts (about 35 N and 20 N).")
    sub(d, "the reaction at each of two supports (Lesson 4, Part B), resolving a force into components and the two conditions for equilibrium (Lesson 5, second half), and the crane and double-decker bus applications.",
        "calculating the reaction at each of two supports (Lesson 4, Part B), calculating the components of a force and a full equilibrium problem with both conditions (Lesson 5, second half), and the crane and double-decker bus applications. The v2 test touches supports, components and the force condition in words only (lines 5a i, 5a iii and 6a iii).")
def extra_buildlog(d):
    sub(d, "Build Log: Moments and Equilibrium Pre/Post Assessment (v1)", "Build Log: Moments and Equilibrium Pre/Post Assessment (v2)")
    sub(d, "Seven misconception codes (M1 to M7) plus SF and calc.", "Nine misconception codes (M1 to M9) plus SF and calc (v2 adds M8 and M9; see 'Code changes' below).")
    set_row_by_first(d, "Content: moment about two points of support", 3, "v2: one line (5a iii, M8) and one line on the support force (5a i, M8); no reaction calculation. v1: NOT tested (line limit).")
    set_row_by_first(d, "Content: resolution of forces", 3, "v2: one line (6a iii, M9); no component calculation. v1: NOT tested (line limit).")
    sub(d, "Two supports and resolution of forces are NOT tested, only because of the 28 to 32 line limit.", "Two supports and resolution of forces were NOT tested in v1, only because of the 28 to 32 line limit; v2 tests them with one line each (5a iii, 6a iii).")
    sub(d, "Two supports and resolution of forces not tested (line limit).", "Two supports and resolution of forces not tested in v1 (line limit); tested with one line each in v2.")
    add_para_after(d, "Exactly one argument item (Q7, Pattern B)",
        "v2 changes (three lines swapped; the count stays 31 lines and 34 points): 5a i (was: the plank can stay level only if both children weigh the same, M6; L4) is now 'the log pushes up with a force equal to the total weight' (True, M8; L4, L5: net force zero); 5a iii (was: both children at the same distance, the plank stays level, M6; L4) is now 'a plank on two supports with a heavy sack nearer the left support: the two supports carry equal loads' (False, M8; L4 Part B). 6a iii (was: push the spanner along its length, M2; L2) is now 'only the part of a slanted pull at right angles to the spanner helps to turn the nut' (True, M9; L5, resolving a force; the old idea survives inside the new line and in 6b C and 6c B). Equal weights and equal distances (M6) are still tested by 5a ii, 5b A and 5c B and C.")
    add_para_after(d, "v2 changes (three lines swapped",
        "Code changes (v1 had seven, v2 has nine): new M8 'supports and the force condition' (5a i, 5a iii) and new M9 'resolving a force' (6a iii). M1 to M7 keep their meaning; M6 now has four items (5a ii, 5b A, 5c B, 5c C) and M2 four (1b C, 1c B, 6b C, 6c B). Nine is the cap of the guide, so no further code can be added without merging.")
    add_para_after(d, "Code changes (v1 had seven",
        "Lesson coverage after v2: L1 moment (Q1: M1, M2; Q4: calc); L2 torque and couple (Q6: M7, M1, M2, M9); L3 centre of gravity and equilibrium states (Q2, Q3: M3, M5, M4); L4 principle of moments (Q5: M6, M1) and two supports (5a iii: M8); L5 stability (Q3, Q7: M4), resolving a force (6a iii: M9) and the two conditions for equilibrium (5a i: M8; moment condition Q5); L6 consolidation (calc, M1 to M7). Still weak: each new idea has one line only (a single wrong answer is a weak signal); no calculation of a reaction or of a component; the football (neutral equilibrium) is the only M5 line besides 3a ii and 3b C.")
    add_para_after(d, "Q4 and Q7 are points only. Do teachers want KICD levels for them as well?",
        "v2: two supports (5a iii), the support force (5a i) and resolving a force (6a iii) have one line each. Is one line each enough? Are the off-stem placements acceptable (a second plank in the bao plank question, a slanted pull in the spanner question)? Should the equal-weights idea (M6) lose its direct True/False line 5a i?")
    left = no_left(d, r"M10")
if __name__ == "__main__": main()
