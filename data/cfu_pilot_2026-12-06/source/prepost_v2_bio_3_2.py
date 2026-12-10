#!/usr/bin/env python3
"""Build Biology_Animal_Transport_v2 (bio_3_2) from v1 by in-place text edits (template: prepost_v2_phys_3_4.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_3_2.py   (from repo root; needs python-docx from venv)
Two swaps (1a ii and 4a ii) for the heart's response to exercise (L1 anchor, L7 pulse work); M6 widened, no new code (nine codes stay);
31 lines stay 31, 34 points. v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Biology_Animal_Transport_v1/", R + "Biology_Animal_Transport_v2/"
EDITS = {
 "QuestionBooklet": [
  ("ii.  A bigger cube has more surface for its volume than a smaller cube.",
   "ii.  After a race, a fit runner's heart rate stays high for longer than an untrained person's."),
  ("ii.  The atria and the ventricles squeeze at exactly the same moment.",
   "ii.  Njeri's heart pounds after the run because it is tired, not because her muscles need more oxygen."),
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
    key_cell(d, "1a", "ii: M1", "ii: M6")
    row_sub(d, "1  Yam Cubes in Food Colouring", "a) explain the importance of transport in animals", "a) explain the importance of transport in animals; unit lesson 1: heart-rate recovery of a fit runner (line 1a ii)")
    row_sub(d, "4  The Pounding Heart", "c) describe the pumping mechanism of the mammalian heart", "c) describe the pumping mechanism of the mammalian heart; unit lessons 1 and 7: heart rate rises with exercise because muscles need more oxygen (line 4a ii)")
    row_sub(d, "4  The Pounding Heart", "L7", "L1, L7")
    code_cell(d, "what", "M6", "or 'lub-dub' is blood hitting the walls.", "'lub-dub' is blood hitting the walls, a pounding heart after exercise is a tired heart (not a response to the muscles' need for oxygen), or a fit runner's heart recovers more slowly.")
    code_cell(d, "where", "M6", "(L7). The unit names 'the heart sucks blood in'.", "(L7); heart rate after exercise and recovery in a fit runner (L1, L7). The unit names 'the heart sucks blood in'.")
    code_cell(d, "tally", "M6", "How the heart pumps and why it sounds: wrong idea", "How the heart pumps, why it sounds and how it responds to exercise: wrong idea")
    sub(d, "The cube model is the unit's Lesson 2 evidence (here with yam cubes, one of the unit's options).", "The cube model is the unit's Lesson 2 evidence (here with yam cubes, one of the unit's options). Line 1a ii also checks the unit's anchor idea: a fit runner's heart rate falls back faster after a race (Lesson 1).")
    sub(d, "Weak ideas unrelated to the cubes (SF) show the learner is not using the model.", "Some think a fit runner's heart rate stays high for longer (M6). Weak ideas unrelated to the cubes (SF) show the learner is not using the model.")
    sub(d, "Ask: 'How far did the colour travel in each cube? What is still missing in the middle of the big one?'", "Ask: 'How far did the colour travel in each cube? What is still missing in the middle of the big one?' For line 1a ii, return to the two recovery curves of Lesson 1 (runner and average teenager).")
    sub(d, "and the valves close so blood goes only forward, which makes the 'lub-dub' sound.", "and the valves close so blood goes only forward, which makes the 'lub-dub' sound. Line 4a ii checks that a pounding heart after exercise answers the muscles' need for oxygen (Lessons 1 and 7).")
    sub(d, "or that 'lub-dub' is blood hitting the walls (M6). Some give the thick walls", "or that 'lub-dub' is blood hitting the walls, or that a pounding heart is a tired heart (M6). Some give the thick walls")
    sub(d, "Ask: 'Which valves close for the first sound? What would happen to the blood if they did not close?'", "Ask: 'Which valves close for the first sound? What would happen to the blood if they did not close?' Use the class pulse data (at rest, after star jumps, in recovery): 'Why did every pulse go up?'")
    sub(d, "the stages of the immune response and malaria). They are not tested.", "the stages of the immune response and malaria). They are not tested. The heart's response to exercise (lines 1a ii and 4a ii, Lessons 1 and 7) is tested in words only; the pulse-rate numbers are not.")
def extra_buildlog(d):
    sub(d, "Build Log: Transport in Animals Pre/Post Assessment (v1)", "Build Log: Transport in Animals Pre/Post Assessment (v2)")
    sub(d, "Nine misconception codes (M1 to M9) plus SF. They are listed", "Nine misconception codes (M1 to M9) plus SF (v2 widened M6; no code was added; see Section 11). They are listed")
    row_sub(d, "a) explain the importance of transport in animals", "The other jobs are not tested (line limit).", "The other jobs are not tested (line limit). v2: line 1a ii tests the unit's anchor, the fit runner's fast heart-rate recovery (L1).")
    row_sub(d, "c) describe the pumping mechanism of the mammalian heart", "SAN and cardiac output are beyond KICD wording: not tested.", "SAN and cardiac output are beyond KICD wording: not tested. v2: line 4a ii tests that heart rate rises with exercise because muscles need more oxygen (L1, L7 pulse investigation).")
    row_sub(d, "Every question tests a KICD outcome; nothing beyond KICD is tested.", "The cube model is the one idea (see Section 4) a teacher may judge to be beyond KICD.", "The cube model was one idea (see Section 4) a teacher may judge to be beyond KICD; v2 removes its True/False line (1a ii; the cube idea stays in 1b A and 1c C). v2 lines 1a ii and 4a ii test heart rate after exercise, the unit's anchor idea (L1, L7); KICD says only 'pumping mechanism', so that is a scope decision for the teacher.")
    cov = [
     ("1", "ARES-L-5F1EE75R", "Q1 1a ii (v2: a fit runner's heart rate stays high for longer; M6) and the Q1 context (the runner's muscle cells); Q1 1a to 1c carry the need for transport (M1)."),
     ("2", "ARES-L-FBYVN9B9", "Q1 1a i, 1a iii, 1b, 1c (diffusion too slow, more than oxygen; M1). The surface-to-volume True/False line was removed in v2; 1b A and 1c C still test it."),
     ("3", "ARES-L-42QXZGXK", "Q2 2a i and 2c B (haemolymph and oxygen; M2). Thin: two options."),
     ("4", "ARES-L-J0R7H5S5", "Q2 2a ii, 2b, 2c (single circuit; M3, M4)."),
     ("5", "ARES-L-VPAD30A4", "Q2 2a iii, 2a iv (frog, lizard; M4), Q3 3a i."),
     ("6", "ARES-L-838MRNF8", "Q3 (septum, circuits, thick left wall; M4, M5)."),
     ("7", "ARES-L-HE3CA623", "Q4 4a i, 4a iii, 4b, 4c (cardiac cycle, valves, sounds; M5, M6) and 4a ii (v2: a pounding heart after exercise answers the muscles' need for oxygen; M6). Cardiac output and the SAN are not tested."),
     ("8", "ARES-L-WK3ARWZ2", "Q5 5a ii, 5a iii, 5b B (lymph; M7)."),
     ("9", "ARES-L-ERAP9JWD", "Q5 5a i, 5a iv, 5b, 5c (clotting, phagocytes and antibodies; M8). Immunity is thin: one line (5a iv)."),
     ("10", "ARES-L-F23G0E0E", "Q6 (antigens, antibodies, Rhesus; M9)."),
     ("11", "ARES-L-62HA4KTW", "Q2 as a whole (comparison of insect, fish, frog, lizard; M2, M3, M4)."),
     ("12", "ARES-L-9J6D777R", "No line of its own (capstone); the whole test."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "Two lines were swapped; nothing was added. 1a ii (was: a bigger cube has more surface for its volume than a smaller cube, false, M1) is now 'after a race, a fit runner's heart rate stays high for longer than an untrained person's' (false; M6; Lesson 1, ARES-L-5F1EE75R, the Kipchoge recovery curve). 4a ii (was: the atria and the ventricles squeeze at exactly the same moment, false, M6) is now 'Njeri's heart pounds after the run because it is tired, not because her muscles need more oxygen' (false; M6; Lesson 7, ARES-L-HE3CA623, the pulse-rate investigation, and Lesson 1).",
      "Nothing was lost: 'all chambers squeeze together' stays in 4b C (M6), and the surface-to-volume idea stays in 1b A and 1c C (M1), so the unit's own explanation of KICD's importance of transport is still tested, and the 'beyond KICD' cube line named in Section 4 is gone. The answer-key letters and the True/False pattern (1a: T F F; 4a: T F F) are unchanged."]),
     ("Code changes (nine codes plus SF)", [
      "No code added. M6 widened: also 'a pounding heart after exercise is a tired heart, not a response to the muscles' need for oxygen' and 'a fit runner's heart recovers more slowly' (1a ii, 4a ii). M1 loses one line (1a ii) and keeps its meaning. v1 and v2 tallies are comparable for M1 to M9 except that M6 now includes the two exercise lines (and no longer the squeeze-together line 4a ii)."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Weakest links: Lesson 3 (two options on M2) and Lesson 9 (immunity through one line only). Lesson 12 is the capstone and has no line."]),
     ("For the teacher to judge (v2)", [
      "Is the heart's response to exercise (1a ii, 4a ii) fair to test? The unit's anchor phenomenon and Lesson 7 teach it, but KICD lists only the 'pumping mechanism'. The teachers decide whether to keep these lines or return to the v1 lines.",
      "Line 1a ii sits in the diffusion question (Q1) because the runner is its context and the line limit leaves no room for a new question. Is that acceptable?"]),
    ]
    append_sections(d, secs)

if __name__ == "__main__": main()
