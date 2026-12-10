#!/usr/bin/env python3
"""Build Physics_Radioactivity_and_Stability_of_Isotopes_v2 from v1 by in-place text edits (same method as prepost_v2_phys_2_1.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_3_1.py   (from repo root; needs python-docx from venv)"""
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
R = "data/pre_post_assessments/"
SRC, DST = R + "Physics_Radioactivity_and_Stability_of_Isotopes_v1/", R + "Physics_Radioactivity_and_Stability_of_Isotopes_v2/"
EDITS = {
 "QuestionBooklet": [
  ("ii.  Carbon-14 is a different element from carbon-12, because its nucleus has more neutrons.",
   "ii.  Carbon-14 has a half-life of 5 730 years, so after 11 460 years none of the carbon-14 is left in a sample."),
  ("i.  The splitting of a uranium-235 nucleus is called nuclear fission.",
   "i.  Crops treated with gamma rays from a cobalt-60 source to kill pests become radioactive themselves."),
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
    # code tables: M6 (light) merged into M5; M9 (fission/fusion) merged into M8; new M6 = half-life meaning; M10 becomes M9
    desc, tally = code_tables(d)
    set_code_row(desc, "M5", "Detection: thinks radiation exists only near a source, so a counter reading with no source is a fault, or all the clicks come from the source; or pictures radiation as light or a glow, so a detector or a cloud chamber shows light given out by the radiation.",
                 "Background radiation, 'clicks with NO source' (L3); GM tube and cloud chamber work by ionisation, not light (L3).")
    set_code_row(desc, "M6", "Half-life meaning: thinks a radioactive sample has all decayed after two half-lives (half-life as half the time to vanish), instead of half of the nuclei that are left decaying in each half-life.",
                 "Half-life as the time for half the nuclei to decay; the decay curve and N = N₀ × (½)ⁿ (L4).")
    set_code_row(desc, "M8", "Treats a nuclear reaction like a chemical one (burning, no change in total mass, energy stored in the fuel), mixes up fission and fusion, or thinks control rods feed or speed up the chain reaction.",
                 "Mass defect and E = mc², 'nuclear reactions are different from chemical reactions'; the fission versus fusion table; chain reaction and control rods (L6).")
    set_code_row(desc, "M10", "Misjudges the safety rules and uses: only shielding matters, doubling the distance cuts the radiation only to half, or food, crops or patients treated with gamma rays become radioactive themselves.",
                 "Time, distance, shielding and the inverse square law; ALARA (L7); irradiation leaves no radioactivity behind (L7).")
    set_code_row(tally, "M5", "Radiation only near a source, or radiation is light")
    set_code_row(tally, "M6", "Half-life meaning: all gone after two half-lives")
    set_code_row(tally, "M8", "Nuclear reaction treated as chemical, fission and fusion mixed up, or control rods misread")
    set_code_row(tally, "M10", "Wrong safety rule (distance, shield, or irradiated things become radioactive)")
    del_code_row(desc, "M9"); del_code_row(tally, "M9")
    for p in _uniq(d):
        if "M10" in p.text: set_text(p, p.text.replace("M10", "M9"))
    # answer key
    set_key(d, "1a", None, "i: M1   ii: M6   iii: M2")
    set_key(d, "3a", None, "i: M5   ii: M5   iii: M5")
    set_key(d, "3b", None, "B: M5   C: SF   D: M5")
    set_key(d, "6a", "i F   ii F   iii T", "i: M9   ii: M8   iii: M8")
    # KICD / lesson table
    set_row_by_first(d, "1  Two Carbons", 1, get_row_cell(d, "1  Two Carbons", 1) + "; content: half-life and its significance (line ii)")
    set_row_by_first(d, "1  Two Carbons", 2, "L1, L4")
    set_row_by_first(d, "6  Splitting", 1, get_row_cell(d, "6  Splitting", 1) + "; f) applications: crop irradiation (line i)")
    set_row_by_first(d, "6  Splitting", 2, "L6, L7")
    # question notes
    sub(d, "and that a nucleus with too many neutrons for its protons is unstable, using the unit's carbon-12 and carbon-14 pair.",
        "and that a nucleus with too many neutrons for its protons is unstable, using the unit's carbon-12 and carbon-14 pair. Line ii also checks the meaning of half-life: after two half-lives a quarter of the carbon-14 is left, not none (Lesson 4).")
    sub(d, "or that any heavier atom is radioactive (M2).", "or that any heavier atom is radioactive (M2). Some think a sample has all decayed after two half-lives (M6).")
    sub(d, "Say aloud the limit of the runner analogy.", "Say aloud the limit of the runner analogy. Lesson 4 (Half-Life and Decay Curves): on the decay curve, read what is left after one, two and four half-lives (a half, a quarter, a sixteenth), never nothing.")
    sub(d, "Others picture radiation as light or glow (M6).", "Others picture radiation as light or glow (M5).")
    sub(d, "and know what control rods do in a chain reaction.", "and know what control rods do in a chain reaction. Line i is a Lesson 7 item: gamma irradiation of crops does not make them radioactive.")
    sub(d, "Learners mix up fission and fusion (M9), or treat the reaction as burning or say that the total mass is unchanged (M8).",
        "Learners mix up fission and fusion (line ii), treat the reaction as burning or say that the total mass is unchanged, or think control rods feed the chain reaction (all M8). Some think irradiated crops become radioactive (M9).")
    sub(d, "Repeat the point that nuclear reactions are different from chemical reactions.", "Repeat the point that nuclear reactions are different from chemical reactions. Lesson 7 (Applications): crop irradiation, and the correction 'gamma rays pass through and leave no radioactivity behind', which differs from food contaminated by radioactive dust.")
    # not-tested paragraph
    sub(d, "and the applications (cobalt-60 radiotherapy, crop irradiation, thickness gauging, carbon dating).",
        "and the applications (cobalt-60 radiotherapy, thickness gauging, carbon dating). Crop irradiation is touched in words only (line 6a i), and the meaning of half-life only in line 1a ii; no line now asks for the name 'fission' (the stem and 6b use it), and the alpha-decay equation is tested only by line 5a iii.")
    left = no_left(d, r"M10")
    if left: sys.exit("stale M10: " + str(left))
def extra_buildlog(d):
    sub(d, "Build Log: Radioactivity and Stability of Isotopes Pre/Post Assessment (v1)", "Build Log: Radioactivity and Stability of Isotopes Pre/Post Assessment (v2)")
    sub(d, "Ten misconception codes (M1 to M10) plus SF and calc.", "Nine misconception codes (M1 to M9) plus SF and calc (v1 had ten; see 'Code changes' below).")
    sub(d, "Yes: Q4 (technetium-99m)", "Yes: Q4 (technetium-99m); meaning of half-life: Q1 line ii (carbon-14), v2")
    sub(d, "Partly: Q6 (control rods). The fission equation is not tested.", "Partly: Q6 (control rods, line iii, coded M8 in v2). The fission equation is not tested.")
    sub(d, "Partly: technetium-99m (Q4), iodine-131 (Q5), a hospital gamma source (Q7).", "Partly: technetium-99m (Q4), iodine-131 (Q5), a hospital gamma source (Q7), crop irradiation by gamma rays (Q6 line i, v2).")
    sub(d, "Safety: Q7. Attitude not scored.", "Safety: Q7; irradiation versus contamination: Q6 line i (v2). Attitude not scored.")
    sub(d, "Carbon-13 is stable, as Lesson 1 says.", "Carbon-13 is stable, as Lesson 1 says. v2 line 1a ii: carbon-14 half-life 5 730 years (Lesson 4); 2 × 5 730 = 11 460 years, when a quarter of the carbon-14 is left, not none.")
    add_para_after(d, "Exactly one argument item (Q7, Pattern B)",
        "v2 changes (two lines swapped; the count stays 31 lines and 34 points): 1a ii (was: carbon-14 is a different element, M1; L1) is now 'after 11 460 years none of the carbon-14 is left' (False, M6; L4, the meaning of half-life: the unit's own carbon-14 half-life of 5 730 years). The idea in the old line is still tested by 1b B, 1c C and 5b B. 6a i (was: the splitting of uranium-235 is called fission, True, M9; L6) is now 'crops treated with gamma rays from a cobalt-60 source become radioactive themselves' (False, M9; L7, the unit's own correction that irradiated food does not become radioactive). Fission is still named in the Q6 stem and in 6b, and fusion is still tested by 6a ii. 6a iii (control rods, was SF only) is now coded M8, so the chain-reaction idea has a named code (L6). 1a iii, 5a iii and all the other lines are unchanged.")
    add_para_after(d, "v2 changes (two lines swapped",
        "Code changes (v1 had ten codes, v2 has nine): old M6 (radiation is light or glow) is merged into M5, now 'detection: radiation only near a source, or radiation is light' (3a i, ii, iii; 3b B, D). Old M9 (fission and fusion mixed up) is merged into M8, now 'nuclear reaction treated like a chemical one, fission and fusion mixed up, or control rods misread' (6a ii, iii; 6b A, D; 6c B). The number M6 is reused for the new code 'half-life meaning' (1a ii only). Old M10 (safety rules) is renumbered M9 and widened to include 'irradiated things become radioactive' (6a i; 7a i, ii, iii; 7b A, C). M1, M2, M3, M4 and M7 are unchanged. A v1 tally cannot be compared with a v2 tally for M5, M6, M8 and M9.")
    add_para_after(d, "Code changes (v1 had ten codes",
        "Lesson coverage after v2 (a code or line for each lesson's central idea): L1 isotopes and stability (Q1: M1, M2); L2 radiation types and fields (Q2: M3, M4); L3 detection and background (Q3: M5, M3); L4 half-life: use of N = N₀ (½)ⁿ (Q4: calc) and meaning (1a ii: M6); L5 nuclear equations (Q5: M7); L6 fission, fusion, mass defect, chain reaction (Q6: M8); L7 safety (Q7: M9) and irradiation (6a i: M9). Still weak: L5 alpha decay has one line (5a iii); L7 applications other than irradiation (radiotherapy, thickness gauging, dating) are not tested; the origin of radioactivity from the unit's film phenomenon is not tested.")
    add_para_after(d, "Q4 and Q7 are points only. Do teachers want KICD levels for them as well?",
        "v2: Line 1a ii asks for the meaning of half-life inside the carbon-14 question, and line 6a i asks about crop irradiation inside the fission and fusion question. Do teachers accept these two off-topic placements, or should the lines move to Q4 and Q7 on a second form? Is 'none is left after 11 460 years' clear enough to read as False for learners who have met half-life only in Lesson 4?")
    left = no_left(d, r"M10")
    if left: print("note: M10 remains in build log (history text):", left)
if __name__ == "__main__": main()
