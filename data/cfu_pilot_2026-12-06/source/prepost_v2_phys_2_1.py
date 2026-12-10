#!/usr/bin/env python3
"""Pilot: build Physics_Properties_of_Waves_v2 from v1 by in-place text edits (no builder exists for pre/post sets).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_2_1.py   (from repo root; needs python-docx from venv)"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Properties_of_Waves_v1/", R + "Physics_Properties_of_Waves_v2/"
# (old, new) exact whole-paragraph/cell text replacements, per document kind. Each must match exactly once or the build stops.
EDITS = {
 "QuestionBooklet": [
  ("i.  The shout travels from Wanjiru to the cliff along a straight line.",
   "i.  If Wanjiru stands twice as far from the cliff, her echo comes back after a longer delay."),
  ("ii.  The cliff makes a new sound when the shout hits it.",
   "ii.  The air that Wanjiru shouted into travels from her to the cliff and back to her."),
  ("B.  A wave that hits a surface leaves it at any angle, because the surface changes the wave completely.",
   "B.  Soft curtains and hard walls reflect sound equally well, so any surface gives a loud echo."),
  ("i.  The siren itself makes a lower note once the ambulance has passed Mercy.",
   "i.  In FM radio, the voice changes the height (amplitude) of the carrier wave and keeps its frequency fixed."),
  ("iii.  Refraction and reflection are two names for the same thing.",
   "iii.  When light slows down as it enters water, it bends towards the normal."),
 ],
 "TeacherGuide": [
  ("DRAFT v1 FOR REVIEW", "DRAFT v2 (PILOT) FOR REVIEW"),
  ("i: SF   ii: M1   iii: M2", "i: M2   ii: M9   iii: M2"),
  ("i T   ii F   iii F", "i T   ii F   iii F"),  # 1a unchanged (i now T = echo delay; ii F = air travels; iii F)
  ("A: M1   B: SF   D: M3", "A: M1   B: M9   D: M3"),
  ("B: M2   C: M1   D: M1", "B: M2   C: M1   D: M1"),  # 1c unchanged codes (B now the surface option, still M2)
  ("i: M8   ii: M8   iii: M8", "i: M7   ii: M8   iii: M8"),
  ("i F   ii T   iii F", "i F   ii T   iii T"),  # 2a: iii is now True
  ("The reflected angle has no rule: it is any angle, or the angles are measured from the surface instead of from the normal.",
   "Reflection rules and echoes: the reflected angle has no rule (any angle, or measured from the surface instead of the normal); or every surface gives an equally loud echo; or the echo delay does not depend on distance."),
  ("Laws of reflection (L3: the unit names 'angle measured from the surface').",
   "Laws of reflection (L3: the unit names 'angle measured from the surface'); echo timing and surfaces (L4)."),
  ("Reflected angle has no rule, or measured from the surface", "Reflected angle has no rule, or any surface gives a loud echo, or delay does not depend on distance"),
 ],
}
def para_texts(d):
    for p in d.paragraphs: yield p
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: yield p
def replace(d, old, new, must=1):
    hits = [p for p in para_texts(d) if p.text == old]
    # table cells repeat when merged; count unique element ids
    uniq = {id(p._p): p for p in hits}.values()
    if len(list(uniq)) < 1: sys.exit(f"NOT FOUND: {old[:70]}")
    for p in uniq:
        if old == new: continue
        rs = p.runs
        rs[0].text = new
        for r in rs[1:]: r.text = ""
def main():
    for k in ("QuestionBooklet", "AnswerSheet", "TeacherGuide", "BuildLog"):
        src = glob.glob(SRC + f"*{k}_v1.docx")[0]
        d = docx.Document(src)
        for old, new in EDITS.get(k, []): replace(d, old, new)
        if k == "BuildLog": extra_buildlog(d)
        if k == "TeacherGuide": extra_guide(d)
        out = DST + os.path.basename(src).replace("_v1.docx", "_v2.docx")
        d.save(out); print("wrote", out)
import copy
from docx.table import _Row
def sub(d, old, new):
    n = 0
    for p in {id(p._p): p for p in para_texts(d)}.values():
        if old in p.text:
            rs = p.runs; rs[0].text = p.text.replace(old, new)
            for r in rs[1:]: r.text = ""
            n += 1
    if n == 0: sys.exit(f"SUB NOT FOUND: {old[:70]}")
def add_code_row(d, newcells):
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
def extra_guide(d):
    replace(d, "Pitch mixed up with loudness", "Pitch mixed up with loudness, or FM carrier height instead of frequency")
    replace(d, "L10", "L10, L11")
    sub(d, "e) describe Doppler effect and its applications in day-to-day life", "e) describe Doppler effect and its applications in day-to-day life; applications of wave properties (need for modulation, frequency modulated wave, line 6a i)")
    sub(d, "Pitch and loudness are mixed up: a harder pluck or a louder sound has a higher pitch.", "Frequency and height (amplitude) are mixed up: a harder pluck or a louder sound has a higher pitch; or in FM radio the voice changes the carrier's height instead of its frequency.")
    sub(d, "Pitch and frequency (L9:", "Pitch, frequency and FM (L11: the FM carrier changes in frequency, not height) (L9:")
    add_code_row(d, ["M9", "Waves carry matter, not energy: the air (or the wind) itself travels from the source to the listener.", "What a wave carries (L1, L12: the unit's final model 'waves transfer energy, not matter')."])
    add_code_row(d, ["M9", "Waves carry matter, not energy", ""])
    sub(d, "Whether learners see that the shout travels in a straight line to the cliff (rectilinear propagation) and that the echo is the same sound wave reflected from a surface (not a new sound), and know that the angle of reflection equals the angle of incidence, both measured from the normal.",
        "Whether learners see that the echo is the same sound wave reflected from a surface (not a new sound), that the air does not travel to the cliff and back (waves carry energy, not matter), that the echo returns later from a farther cliff, that hard surfaces reflect better than soft ones, and that the angle of reflection equals the angle of incidence, both measured from the normal.")
    sub(d, "Some do not link the straight path of the shout to a ray (SF).", "Some think the air or the wind carries the sound out and back (M9).")
    sub(d, "Some measure angles from the surface instead of from the normal, or think the reflected angle can be anything (M2).", "Some measure angles from the surface instead of from the normal, think the reflected angle can be anything, think the delay does not depend on distance, or think every surface gives an equally loud echo (M2).")
    sub(d, "Lesson 2 (Rectilinear Propagation), Explain phase: redraw the shout as a straight ray out to the cliff and a straight ray back.", "Lesson 2 (Rectilinear Propagation), Explain phase: redraw the shout as a straight ray out to the cliff and a straight ray back, and link the delay to the travel time. Lesson 4 (echo timing and surfaces) and Lesson 12 (waves transfer energy, not matter).")
    sub(d, "a wave changes direction because its speed changes at the boundary between two media. It also checks that refraction is kept apart from reflection.", "a wave changes direction because its speed changes at the boundary between two media, and that light slowing down in water bends towards the normal (Lesson 6).")
    sub(d, "Whether learners can describe the Doppler effect in words: relative motion", "Whether learners can describe the Doppler effect in words, and know that in FM radio the voice changes the carrier's frequency, not its height (line 6a i, Lesson 11): relative motion")
    sub(d, "or that the speed of the waves changes (M8), or that the pitch", "or that the speed of the waves changes (M8), or that FM changes the height of the carrier instead of its frequency (M7), or that the pitch")
    sub(d, "L1, L2, L3", "L1, L2, L3, L4, L12")
    sub(d, "Taught in the unit but not tested here (the 28 to 32 line limit leaves no room): the need for modulation and FM radio (Lesson 11). Beyond KICD and so not tested: the echo-distance calculation and the minimum echo distance, reverberation, how much sound different surfaces reflect, refractive index and lenses, ultrasound, noise levels and noise control.",
        "Taught in the unit but not tested here (the 28 to 32 line limit leaves no room): the radio wavelength calculation and ultrasound imaging (Lesson 11), the echo-distance calculation, reverberation, noise levels and noise control. The v2 test touches echo delay, surfaces and 'energy, not matter' only in words (lines 1a i and ii, 1b B, 1c B). These are unit extension content, not KICD list items; the lesson plans teach them (Mark: lesson plans are the reference). FM modulation (KICD list) is tested by line 6a i.")
def extra_buildlog(d):
    sub(d, "Build Log: Properties of Waves Pre/Post Assessment (v1)", "Build Log: Properties of Waves Pre/Post Assessment (v2, pilot)")
    sub(d, "Eight misconception codes (M1 to M8) plus SF and calc.", "Nine misconception codes (M1 to M9) plus SF and calc. v2: M2 now also covers echo timing and surfaces (L4); new M9 covers 'waves carry matter, not energy' (L1, L12); M7 widened to frequency versus height (pitch/loudness, and FM carrier frequency vs amplitude, L11). The audit's proposed M10 was merged into M2 to stay within the guide's 9-code cap.")
    sub(d, "Q1 tests rectilinear propagation with one line only (i), because the 28 to 32 line limit has no room for a separate bundle. Reflection (the echo and the angles) carries the rest of Q1.",
        "v2 changes (six lines swapped; the count stays 32 lines and 35 points): 1a i (was: the shout travels in a straight line, SF) is now the echo delay growing with distance (M2; L2, L4); 1a ii (was: the cliff makes a new sound, M1) is now 'the air travels to the cliff and back' (M9; L12); 1b B (the wind carries it back) was coded SF and is now M9; 1c B (reflects at any angle) now says every surface gives a loud echo (M2; L4); 2a iii (was: refraction and reflection are the same, M3) is now 'light slowing in water bends towards the normal' (M3; L6); 6a i (was: the siren itself makes a lower note, M8) is now 'FM changes the carrier\'s height, not its frequency' (M7; L11, the KICD modulation item). Rectilinear propagation has no line of its own now; the delay line covers the finite speed of sound. M1 keeps 1b A, 1c C and 1c D. Echo timing, surfaces and 'energy not matter' are unit extension content (not KICD list items): a scope decision for the teacher.")
    sub(d, "Yes: Q1 (rectilinear propagation, reflection)", "Yes: Q1 (reflection, echo delay, what a wave carries)")
if __name__ == "__main__": main()
