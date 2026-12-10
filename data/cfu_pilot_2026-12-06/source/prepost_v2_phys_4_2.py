#!/usr/bin/env python3
"""Build Physics_Introduction_to_Space_Physics_v2 from v1 by in-place text edits (same method as prepost_v2_phys_2_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_4_2.py   (from repo root; needs python-docx from venv)
Four lines swapped: 1a iii, 3a iii, 4a ii, 4c D. New code M9 (space weather); M2 and M4 widened."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import glob, os, sys, copy
import docx
from docx.table import _Row
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Introduction_to_Space_Physics_v1/", R + "Physics_Introduction_to_Space_Physics_v2/"
EDITS = {
 "QuestionBooklet": [
  ("iii.  The faint microwave glow (the CMB) that reaches Earth from every direction is evidence for the Big Bang.",
   "iii.  Atoms formed in the young universe before the first stars lit up."),
  ("iii.  Each planet moves round the Sun in a perfect circle.",
   "iii.  The Moon's pull on the sea helps to cause the tides at Mombasa."),
  ("ii.  Sputnik 1 (1957) showed that people could put an object into orbit around the Earth.",
   "ii.  A storm from the Sun can disturb GPS and radio signals on Earth."),
  ("D.  Hubble was launched before Sputnik 1, so telescopes in space came before satellites.",
   "D.  Instruments only watch far stars, and the Sun's storms never reach Earth or its satellites."),
 ],
 "TeacherGuide": [
  ("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW"),
  ("i: M1   ii: M2   iii: SF", "i: M1   ii: M2   iii: M2"),
  ("i F   ii T   iii F", "i F   ii T   iii T"),  # 3a: iii is now True (tides)
  ("i: M4   ii: M4   iii: M5", "i: M4   ii: M4   iii: M4"),
  ("i: M6   ii: SF   iii: M8", "i: M6   ii: M9   iii: M8"),
  ("A: SF   C: M6   D: SF", "A: SF   C: M6   D: M9"),
  ("The universe has not changed: the sky has always looked the same, or stars and planets were all there from the start.",
   "The universe has not changed: the sky has always looked the same, or stars and planets were all there from the start, or the stages came in the wrong order (stars before atoms)."),
  ("Gravity is misunderstood: there is none in space, air or something solid holds the planets, or gravity alone holds a planet with no sideways motion.",
   "Gravity is misunderstood: there is none in space, air or something solid holds the planets, or gravity alone holds a planet with no sideways motion, or the Moon's pull has nothing to do with the tides."),
  ("Lesson 3 (Part B, why the planets stay); Lesson 4 (PhET Gravity and Orbits). The unit names 'no gravity in space'.",
   "Lesson 3 (Part B, why the planets stay); Lesson 4 (PhET Gravity and Orbits; the tides at Mombasa). The unit names 'no gravity in space'."),
  ("The universe has not changed", "The universe has not changed, or stages in the wrong order"),
  ("Gravity misunderstood (none in space, air, no sideways motion)", "Gravity misunderstood (none in space, air, no sideways motion, Moon and tides)"),
  ("c) outline the evolution of astrophysics and space exploration; e) appreciate the careers in space exploration",
   "c) outline the evolution of astrophysics and space exploration; e) appreciate the careers in space exploration; space weather (unit extension, line 4a ii, 4c D)"),
 ],
}
def para_texts(d):
    for p in d.paragraphs: yield p
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: yield p
def uniq(d):
    return {p._p: p for p in para_texts(d)}.values()
def setp(p, txt):
    rs = p.runs
    if len(rs) > 1 and any(r.bold for r in rs[1:]) != any(r.bold for r in rs[:1]): print("  note: mixed formatting in:", p.text[:50])
    rs[0].text = txt
    for r in rs[1:]: r.text = ""
def replace(d, old, new):
    hits = [p for p in uniq(d) if p.text == old]
    if len(hits) != 1: sys.exit(f"REPLACE expected 1, got {len(hits)}: {old[:70]}")
    setp(hits[0], new)
def sub(d, old, new):
    hits = [p for p in uniq(d) if old in p.text]
    if len(hits) != 1: sys.exit(f"SUB expected 1, got {len(hits)}: {old[:70]}")
    setp(hits[0], hits[0].text.replace(old, new))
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
def row_cell_sub(d, rowprefix, col, old, new):
    n = 0
    for t in d.tables:
        for r in t.rows:
            if r.cells[0].text.startswith(rowprefix):
                for p in {p._p: p for p in r.cells[col].paragraphs}.values():
                    if old in p.text: setp(p, p.text.replace(old, new)); n += 1
    if n != 1: sys.exit(f"ROW CELL expected 1, got {n}: {rowprefix} {old[:50]}")
def add_code_row(d, newcells):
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
    if done != 1: sys.exit(f"code row added {done} times: {newcells[0]}")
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
    add_code_row(d, ["M9", "Space weather is misread: it is ordinary Earth weather, or the Sun's storms cannot reach or disturb Earth's satellites, GPS and radio.", "Lesson 6 (space weather case study: a flare and a charged-particle cloud from the Sun; the five-step chain to disturbed GPS and radio)."])
    add_code_row(d, ["M9", "Space weather misread (not from the Sun, or no effect)", ""])
    row_cell_sub(d, "3  Why the Planets", 1, "d) explain the motion of planets around the sun", "d) explain the motion of planets around the sun; the tides (unit extension, line 3a iii)")
    sub(d, "in which stars formed later, and know that scientists use evidence", "in which atoms formed before the first stars, and know that scientists use evidence")
    sub(d, "Some think the sky has always looked the same (M2),", "Some think the sky has always looked the same, or that stars came before atoms (M2),")
    sub(d, "the timeline from quarks to the first stars", "the timeline from quarks to atoms to the first stars")
    sub(d, "together with sideways motion (the planet's own forward motion), using the Solar System scale model.",
        "together with sideways motion (the planet's own forward motion), using the Solar System scale model, and know that the Moon's pull on the sea helps to cause the tides (line 3a iii, Lesson 4).")
    sub(d, "Some think orbits are perfect circles (M5).", "Some think orbits are perfect circles (M5), or that the Moon has nothing to do with the tides (M4).")
    sub(d, "remove the sideways speed and watch the fall.", "remove the sideways speed and watch the fall. Lesson 4 (tides at Mombasa): the Moon's pull on the sea and the two high tides each day.")
    sub(d, "and know that space careers exist in Kenya.", "know that storms from the Sun (space weather) can disturb GPS and radio on Earth, and know that space careers exist in Kenya.")
    sub(d, "or that space careers are not for Kenyan students (M8, named in Lesson 7).",
        "or that space careers are not for Kenyan students (M8, named in Lesson 7). Some think space weather is ordinary rain and wind, or that the Sun's storms cannot reach satellites or radio (M9).")
    sub(d, "revisit the Kenyan profiles and the Kenya Space Agency, Kenya Meteorological Department and universities.",
        "revisit the Kenyan profiles and the Kenya Space Agency, Kenya Meteorological Department and universities. Lesson 6 (space weather case study): the five-step chain from the sunspot to disturbed GPS and radio, and why the two arrivals differ.")
    sub(d, "Newton's law and the inverse-square ratio, Kepler's laws, tides and eclipses, space weather (solar flares and geomagnetic storms), the Solar System scale in astronomical units, galaxy types and the stages of cosmic history. A teacher may want a second form for these.",
        "Newton's law and the inverse-square ratio, Kepler's laws, eclipses, the Solar System scale in astronomical units, galaxy types, the early stages of cosmic history before atoms, and comets and asteroids. The v2 test touches three unit extension ideas only in words: atoms formed before stars (line 1a iii, Lesson 2), the Moon's pull and the tides (3a iii, Lesson 4), and storms from the Sun disturbing GPS and radio (4a ii, 4c D, Lesson 6). These are not KICD list items; the lesson plans teach them (Mark: lesson plans are the reference). A teacher may want a second form for the rest.")
def extra_buildlog(d):
    sub(d, "Build Log: Introduction to Space Physics Pre/Post Assessment (v1)", "Build Log: Introduction to Space Physics Pre/Post Assessment (v2)")
    sub(d, "Eight misconception codes (M1 to M8) plus SF.",
        "Nine misconception codes (M1 to M9) plus SF. v2: new M9 (space weather misread, L6); M2 widened to include stages in the wrong order (atoms before stars, L2); M4 widened to include the Moon's pull and the tides (L4). Nine is the guide's cap.")
    sub(d, "Exactly one argument item (Q6, Pattern B). No Pattern C: KICD 4.2 asks for no calculation, and the unit's calculations (inverse-square ratio, T²/r³, AU to squares) are beyond KICD.",
        "Exactly one argument item (Q6, Pattern B). No Pattern C: KICD 4.2 asks for no calculation, and the unit's calculations (inverse-square ratio, T²/r³, AU to squares) are beyond KICD. "
        "v2 changes (four lines swapped; the count stays 29 lines and 32 points): 1a iii (was: the CMB glow is evidence for the Big Bang, True, SF) is now 'atoms formed in the young universe before the first stars lit up' (True; M2; L2 timeline). The CMB evidence stays in 1c D. "
        "3a iii (was: each planet moves in a perfect circle, False, M5) is now 'the Moon's pull on the sea helps to cause the tides at Mombasa' (True; M4; L4). Perfect circles stay in 3b D, 3c B and Q6 (M5). "
        "4a ii (was: Sputnik 1 showed that people could put an object into orbit, True, SF) is now 'a storm from the Sun can disturb GPS and radio signals on Earth' (True; M9; L6). Sputnik stays in 4b and 4c B. "
        "4c D (was: Hubble launched before Sputnik 1, SF) is now an option saying the Sun's storms never reach Earth or its satellites (M9; L6). "
        "Code changes: M9 added (two lines: 4a ii, 4c D), M2 widened (1a iii), M4 widened (3a iii). "
        "Lesson coverage in v2: L1 M1, M2, M6 (Q1); L2 M2 (1a ii, 1a iii, 1b A, 1c A); L3 M3 (Q2, every wrong option); L4 M4, M5 (Q3, Q6, with the tides in 3a iii); L5 M7, M6 (Q5); L6 M6 (Q4) and M9 (4a ii, 4c D); L7 M8 (4a iii only, one line); L8 is the consolidation lesson and has no line of its own (SF throughout). "
        "Still not tested: eclipses (taught briefly in L4), Newton's inverse-square ratio, Kepler's laws, comets and asteroids, the stages before atoms. L7 has one line only. "
        "Tides, space weather and the order of atoms and stars are unit extension content, not KICD list items; the lesson plans teach them (Mark: lesson plans are the reference). A scope decision for the teacher.")
    replace(d, "NOT tested (beyond KICD). See Section 4, problem 2.",
        "Mostly not tested (beyond KICD). v2 touches tides (3a iii), space weather (4a ii, 4c D) and atoms before stars (1a iii) in words. See Section 4, problem 2.")
    sub(d, "Outcome c: should 'evolution of astrophysics' mean the history of missions and telescopes (as tested), or the history of astronomy as a science, which the unit does not teach?",
        "Outcome c: should 'evolution of astrophysics' mean the history of missions and telescopes (as tested), or the history of astronomy as a science, which the unit does not teach? v2: lines 1a iii, 3a iii, 4a ii and 4c D now test unit extension ideas (atoms before stars, tides, space weather) in place of the CMB line, the perfect-circle line, the Sputnik line and the Hubble-before-Sputnik option. Should the paper test ideas beyond the KICD list because the lesson plans teach them? Is one line on careers (L7) enough?")
if __name__ == "__main__": main()
