#!/usr/bin/env python3
"""Build Physics_Greenhouse_Effect_and_Climate_Change_v2 from v1 by in-place text edits (same method as prepost_v2_phys_2_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_4_1.py   (from repo root; needs python-docx from venv)
One line swapped: 4a iii (water cycle, SF) -> rise in CO2 (M6, widened). No code added."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Greenhouse_Effect_and_Climate_Change_v1/", R + "Physics_Greenhouse_Effect_and_Climate_Change_v2/"
EDITS = {
 "QuestionBooklet": [
  ("iii.  A warmer climate makes the water cycle more active, with more evaporation.",
   "iii.  Measurements show the carbon dioxide in the air going up year after year, as people burn more fuel and clear more forest."),
 ],
 "TeacherGuide": [
  ("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW"),
  ("i: M7   ii: M6   iii: SF", "i: M7   ii: M6   iii: M6"),  # 4a iii: key stays T; wrong answer (F) now M6
  ("Mixes up weather and climate, or causes: one late rainy season or one flood proves climate change, or natural cycles are the only cause (or greenhouse gases the only cause).",
   "Mixes up weather and climate, or causes and evidence: one late rainy season or one flood proves climate change, or natural cycles are the only cause (or greenhouse gases the only cause), or the measured rise in carbon dioxide is natural or not real."),
  ("Lake Victoria point and natural cycles such as El Niño (L4 Observe C, Explain; L6 rubric).",
   "Lake Victoria point and natural cycles such as El Niño (L4 Observe C, Explain; L6 rubric); the Keeling Curve of carbon dioxide (L4 Observe A)."),
  ("One event proves climate change; one cause only", "One event proves climate change; one cause only; CO2 rise not real"),
  ("a) explain the greenhouse effect and climate change; e) appreciate the impact of climate change on the environment",
   "a) explain the greenhouse effect and climate change; e) appreciate the impact of climate change on the environment; the rise in carbon dioxide (Keeling Curve, unit extension, line 4a iii)"),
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
def extra_guide(d):
    sub(d, "and can explain that warming intensifies the water cycle (flood in one place, drought in another) while natural cycles such as El Niño also affect Kenya's rains.",
        "and can explain that warming intensifies the water cycle (flood in one place, drought in another) while natural cycles such as El Niño also affect Kenya's rains. It also checks that learners accept the measured rise in carbon dioxide, and that people's burning of fuel and clearing of forest lie behind it (line 4a iii, Lesson 4).")
    sub(d, "or that natural cycles are the only cause (M6). Some blame the Sun (M9).",
        "or that natural cycles are the only cause (M6). Some think the rise in carbon dioxide is natural or not real (M6). Some blame the Sun (M9).")
    sub(d, "Lesson 4 (Observe, Part C): the Lake Victoria point that the flooding was not proof of climate change by itself.",
        "Lesson 4 (Observe, Part C): the Lake Victoria point that the flooding was not proof of climate change by itself. Lesson 4 (Observe, Part A): the Keeling Curve of carbon dioxide and its human milestones (burning fuel, clearing forest).")
    sub(d, "reading the Keeling Curve and the temperature graph and the difference between correlation and cause (Lesson 4)",
        "reading the temperature graph and the difference between correlation and cause (Lesson 4; the rise in carbon dioxide itself is tested only in words, line 4a iii)")
def extra_buildlog(d):
    sub(d, "Build Log: Greenhouse Effect and Climate Change Pre/Post Assessment (v1)", "Build Log: Greenhouse Effect and Climate Change Pre/Post Assessment (v2)")
    sub(d, "Nine misconception codes (M1 to M9) plus SF.",
        "Nine misconception codes (M1 to M9) plus SF. v2: M6 is widened to also cover the measured rise in carbon dioxide being natural or not real (L4, Keeling Curve); no code was added.")
    sub(d, "Exactly one argument item (Q6, Pattern B). Q1 to Q5 are Pattern A bundles. No Pattern C: KICD has no calculation.",
        "Exactly one argument item (Q6, Pattern B). Q1 to Q5 are Pattern A bundles. No Pattern C: KICD has no calculation. "
        "v2 changes (one line swapped; the count stays 29 lines and 32 points): 4a iii (was: a warmer climate makes the water cycle more active, True, coded SF) is now 'measurements show the carbon dioxide in the air going up year after year, as people burn more fuel and clear more forest' (True; a wrong answer is coded M6; L4, Keeling Curve). The water-cycle idea is still tested by 4b D and 4c B. "
        "Code changes: M6 widened (see Section 3); M1 to M9 and SF are otherwise as in v1; no SF line remains in Q4. "
        "Lesson coverage in v2 (every lesson has at least one coded line): L1 M1, M2, M9 (1a ii, 1a iii, 1b A, 1b D, 1c B, 1c C); L2 M4 (2a i, 2a ii, 2b A, 2c A); L3 M5, M1 (1b B, 1c D, 6a, 6b); L4 M6, M7 (4a to 4c, now with the rise in carbon dioxide) and M5 through Q6 (more gas, warmer bottle); L5 M3 (3a to 3c, 5b C, 5c D); L6 M8 (5a, 5b A, 5c C). "
        "Not covered: the CFC cause of ozone loss (L5), which is not the lesson's central idea (the separate shield is) and has no room. The rise in carbon dioxide is unit extension content (beyond the KICD list); the lesson plans teach it (Mark: lesson plans are the reference).")
    replace(d, "Beyond KICD: not tested", "Beyond KICD: not tested, except the rise in carbon dioxide, which appears in words in line 4a iii")
    sub(d, "Is that the message the teachers want learners to take away?",
        "Is that the message the teachers want learners to take away? v2: line 4a iii now tests the rise in carbon dioxide (a Lesson 4 idea outside the KICD list) in place of the water-cycle line. Do teachers want it kept?")
if __name__ == "__main__": main()
