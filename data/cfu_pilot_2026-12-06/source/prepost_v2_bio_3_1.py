#!/usr/bin/env python3
"""Build Biology_Animal_Nutrition_v2 (bio_3_1) from v1 by in-place text edits (template: prepost_v2_phys_3_4.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_3_1.py   (from repo root; needs python-docx from venv)
One swap (4a iii: fish eagle with hornbill beak, M6 -> mammal teeth and diet, new M9); 31 lines stay 31, 34 points. v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Biology_Animal_Nutrition_v1/", R + "Biology_Animal_Nutrition_v2/"
EDITS = {
 "QuestionBooklet": [
  ("iii.  A fish eagle with a hornbill's beak would tear fish as well as it does now.",
   "iii.  A lion tears flesh with flat, grinding teeth, like the molars of a cow."),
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
    key_cell(d, "4a", "iii: M6", "iii: M9")
    row_sub(d, "4  The Fish Eagle and the Hornbill", "(fish, flesh, fruit eaters)", "(fish, flesh, fruit eaters); extension in the unit, lesson 7: mammal teeth match the diet (line 4a iii)")
    row_sub(d, "4  The Fish Eagle and the Hornbill", "L4", "L4, L7")
    add_code_row(d, ["M9", "Mammal teeth are all alike, or do not match the diet: a lion tears flesh with flat grinding molars like a cow, or a cow cuts grass with pointed canines.", "Four tooth types and the lion, cow and human compared (L7); synthesis (L8)."])
    add_code_row(d, ["M9", "Mammal teeth do not match the diet", ""])
    sub(d, "and the large wide-gape beak of a hornbill to handling fruit.", "and the large wide-gape beak of a hornbill to handling fruit. Line 4a iii checks that the same pattern holds for mammal teeth: a lion's pointed teeth tear flesh, and a cow's flat molars grind plants (Lesson 7).")
    sub(d, "or that a hooked beak suits seeds or a long thin beak suits flesh (M7).", "or that a hooked beak suits seeds or a long thin beak suits flesh (M7), or that a lion tears flesh with flat grinding teeth like a cow's (M9).")
    sub(d, "and the three-column beak table.", "and the three-column beak table. Lesson 7 (lion and cow skulls): ask 'Which teeth would a lion need to tear a wildebeest, and which would a cow need for grass?'")
    sub(d, "and some names of mouthparts). They are not tested.", "and some names of mouthparts). They are not tested, except one line: that mammal teeth match the diet (line 4a iii, Lesson 7).")
def extra_buildlog(d):
    sub(d, "Build Log: Animal Nutrition Pre/Post Assessment (v1)", "Build Log: Animal Nutrition Pre/Post Assessment (v2)")
    sub(d, "Eight misconception codes (M1 to M8) plus SF.", "Nine misconception codes (M1 to M9) plus SF (v2: M9 added for mammal teeth and diet, Lesson 7; see Section 11).")
    row_sub(d, "Beyond KICD: mammal teeth, dental formulae of lion, cow and human; path of food, enzymes, absorption, assimilation, malnutrition", "Beyond KICD: not tested. See Section 4.", "Beyond KICD. v2 tests the teeth-and-diet idea in one line (4a iii, M9). Dental formulae, the path of food, enzymes, absorption and malnutrition are not tested. See Section 4.")
    sub(d, "The cow and lion teeth and the ugali phenomena belong to Lesson 7, which is beyond KICD, and are not used.", "The lion and cow teeth (supporting phenomenon 3, Lesson 7, beyond KICD) are used in v2 in one line only (4a iii); the ugali phenomenon is not used.")
    sub(d, "None of it is tested. This also removes two of the four supporting phenomena (cow and lion teeth; chewing ugali) from the test.", "In v1 none of it was tested. v2 tests the teeth-and-diet idea in one line (4a iii); dental formulae, enzymes and the path of food are still not tested, and the ugali phenomenon is not used.")
    row_sub(d, "Every question tests a KICD outcome; nothing beyond KICD is tested.", "Done. Map in Section 2 and the Teacher Guide. Lesson 7 (teeth, digestion) and the part names are not tested.", "Done, with one scoped exception: line 4a iii tests the teeth-and-diet idea of Lesson 7 (beyond KICD; the lesson plans are the reference). Map in Section 2 and the Teacher Guide. Dental formulae, digestion and the part names are not tested.")
    sub(d, "Should they have their own pre/post items, or stay out of this test?", "Should they have their own pre/post items, or stay out of this test? v2 adds one teeth line (4a iii) inside the bird question Q4; is that enough, and is a mammal line inside a bird question acceptable? The digestion outline (enzymes, villi, absorption) is still untested.")
    cov = [
     ("1", "ARES-L-6CZ1223Z", "Q1 1a iii, 1b B, 1c C (size or structure; M1), Q4 4b A and 4c C (M1), Q6 6a ii and 6b B (M1)."),
     ("2", "ARES-L-8CD139P9", "Q1 (mandibles cut and grind; M1, M2)."),
     ("3", "ARES-L-6EGT7ZTW", "Q2 and Q3 (stylet, coiled tube, female mosquito; M2, M3, M4, M5)."),
     ("4", "ARES-L-RWCBXRMP", "Q4 (hooked beak tears flesh, hornbill beak; M1, M6, M7)."),
     ("5", "ARES-L-EP39Q0H1", "Q5 (flamingo lamellae, sunbird; M6, M7, M8)."),
     ("6", "ARES-L-445ZBGRK", "Q6 6a, 6b, 6c (bird log; M1, M6)."),
     ("7", "ARES-L-GNX6WYH3", "Q4 4a iii (v2: a lion tears flesh with flat grinding teeth, like a cow; M9). Only the teeth-and-diet idea; dental formulae and the digestive journey are not tested."),
     ("8", "ARES-L-3BJ1ZVNS", "No line of its own (capstone); carried by the whole test, which asks 'structure fits food' for insects, birds and now mammals (4a iii)."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "One line was swapped; nothing was added. 4a iii (was: a fish eagle with a hornbill's beak would tear fish as well as it does now, false, M6) is now 'a lion tears flesh with flat, grinding teeth, like the molars of a cow' (false; new M9; Lesson 7, ARES-L-GNX6WYH3). The idea of the old line (a beak that does not fit the food does not work) is still carried by 4b B, 4c A, 5a iv, 5b B, 5c C, 6a i and 6b A (M6). The answer-key letters and the True/False pattern (4a: F T F T) are unchanged."]),
     ("Code changes (nine codes plus SF)", [
      "M9 added: mammal teeth are all alike or do not match the diet (Lesson 7). It brings the set to the nine-code cap. M1 to M8 keep their meaning and numbers, so v1 and v2 tallies stay comparable except for M6 (one line fewer, 4a iii) and the new M9. Audit item not carried: the digestive journey (Lesson 7, second half) is not tested; there is no room for a tenth code."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Weakest link: Lesson 7 has one coded line, and it tests only the teeth idea. Lesson 7 content is beyond KICD (the unit says so)."]),
     ("For the teacher to judge (v2)", [
      "Is one teeth line (4a iii) enough for Lesson 7, given the lesson also teaches dental formulae and digestion? It sits in Q4 (birds) because the line limit leaves no room for a new question.",
      "Is it fair to test an idea that KICD does not list? The lesson plans teach it and the unit says it is extension content; the teachers decide whether to keep line 4a iii or return to the v1 line."]),
    ]
    append_sections(d, secs)

if __name__ == "__main__": main()
