#!/usr/bin/env python3
"""Build Chemistry_The_Atom_v2 (chem_1_2) from v1 by in-place text edits (template: prepost_v2_phys_3_4.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_1_2.py   (from repo root; needs python-docx from venv)
Three swaps (3a iii, 4a i, 6a ii); 31 lines stay 31, 34 points. New code M9 (nucleus or mass, not electrons, decides behaviour); M7 widened (Hund), M4 trimmed. v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Chemistry_The_Atom_v1/", R + "Chemistry_The_Atom_v2/"
EDITS = {
 "QuestionBooklet": [
  ("iii.  Electrons can stay in the space between two energy levels.",
   "iii.  A neon sign glows because the nucleus of each neon atom gives out the light."),
  ("i.  Each energy level is made up of one or more orbitals.",
   "i.  Sodium and potassium both have one electron in their outer energy level, so they behave alike."),
  ("ii.  Electrons fill the outer orbitals first, then the inner ones.",
   "ii.  In the 2p sub-shell, electrons pair up in one orbital before the other 2p orbitals get any electron."),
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
def row_sub(d, first, old, new, prefix=False):
    """table row whose first cell is exactly `first` (or starts with it if prefix): substring replace in the one cell that holds `old`"""
    n = 0
    for t in d.tables:
        for r in t.rows:
            if (r.cells[0].text.startswith(first) if prefix else r.cells[0].text == first):
                for c in r.cells[1:]:
                    p = c.paragraphs[0]
                    if old in p.text: settext(p, p.text.replace(old, new)); n += 1
    if n != 1: sys.exit(f"row_sub {first}: {n}")
def key_set(d, part, old, new):
    """answer-key row `part`: replace the WHOLE 'If wrong' cell (old must match exactly)"""
    n = 0
    for t in d.tables:
        if t.rows[0].cells[0].text != "Part": continue
        for r in t.rows:
            if r.cells[0].text == part:
                p = r.cells[2].paragraphs[0]
                if p.text != old: sys.exit(f"key {part}: {p.text!r} != {old!r}")
                settext(p, new); n += 1
    if n != 1: sys.exit(f"key_set {part}: {n}")
def extra_guide(d):
    key_set(d, "3a", "i: M4   ii: M4   iii: M4", "i: M4   ii: M4   iii: M9")
    key_set(d, "4a", "i: M6   ii: M6   iii: M6", "i: M9   ii: M6   iii: M6")
    sub(d, "Items test only ideas that are in the KICD design and were taught in a named lesson. The unit also teaches how electrons give out light in a flame (the explanation of the coloured flames) and the names of three filling rules. KICD does not list these, so they are not tested.",
        "Items test ideas that were taught in a named lesson; the lesson plans are the reference. Most are in the KICD design. Three lines go a little beyond it because the unit teaches the ideas: the light of a flame or a sign comes from the electrons, not the nucleus (line 3a iii, Lessons 1 and 3); sodium and potassium behave alike because each has one outer electron (line 4a i, Lesson 8); and electrons go one to each orbital of a sub-shell before pairing (Hund's rule, line 6a ii, Lesson 7). The rest of the flame explanation (photon, wavelength, excited state) and the names of the three filling rules are not tested.")
    sub(d, "Lesson 1 (the flame demonstration) and Lesson 9 (consolidation) have no questions of their own.", "Lesson 1 (the flame demonstration) has one line (3a iii, where the light of a flame comes from); Lesson 9 (consolidation) has no question of its own.")
    row_sub(d, "3  Neon Signs on Tom Mboya Street", "(Bohr model: energy levels)", "(Bohr model: energy levels); unit extension: the light comes from the electrons (line 3a iii)")
    row_sub(d, "3  Neon Signs on Tom Mboya Street", "L3", "L1, L3")
    row_sub(d, "4  Orbitals in Sodium", "c) write the electron arrangement using s and p notation", "c) write the electron arrangement using s and p notation; unit extension: same outer electrons, similar behaviour (line 4a i)")
    row_sub(d, "6  Filling the Orbitals in Potassium", "(order of filling, first 20 elements)", "(order of filling, first 20 elements); unit extension: Hund's rule (line 6a ii)")
    row_sub(d, "What it checks", "(the Tom Mboya Street signs, a supporting phenomenon of the unit).", "(the Tom Mboya Street signs, a supporting phenomenon of the unit). Line 3a iii checks that learners do not think the nucleus gives out the light of a flame or a sign: the light comes from electrons changing energy level (Lessons 1 and 3).")
    row_sub(d, "Watch for", "or reverse the 2 and 8 (M4).", "or reverse the 2 and 8 (M4). Some think the nucleus, or the burning substance, gives out the light (M9).")
    row_sub(d, "If many miss it", "Ask: 'How many electrons fit in Shell 1 before we need Shell 2?'", "Ask: 'How many electrons fit in Shell 1 before we need Shell 2?' For the light, use the Lesson 3 think-pair-share: the outer electron gains energy, then falls back and gives out light.")
    row_sub(d, "What it checks", "(the salt in the Lesson 1 flame) in s and p notation.", "(the salt in the Lesson 1 flame) in s and p notation. Line 4a i checks that sodium and potassium, with one outer electron each, behave alike (Lesson 8).")
    row_sub(d, "Watch for", "before 2p is full (M7).", "before 2p is full (M7). Some think atoms of different mass, or with a different number of energy levels, must behave differently, so sodium and potassium cannot behave alike (M9).")
    row_sub(d, "If many miss it", "Ask: 'How many orbitals are in 2p? How many electrons can each hold?'", "Ask: 'How many orbitals are in 2p? How many electrons can each hold?' Lesson 8 (lithium, sodium, potassium): ask 'How many electrons does each have in its outer level?'")
    row_sub(d, "What it checks", "and the reason that the lowest orbital with space fills first.", "and the reason that the lowest orbital with space fills first. Line 6a ii checks Hund's rule: the orbitals of a sub-shell each take one electron before any takes a second (Lesson 7; beyond KICD).")
    row_sub(d, "Watch for", "or think a level holds as many electrons as it needs (M7, M6, M4).", "or think a level holds as many electrons as it needs (M7, M6, M4). Some think electrons pair up in one orbital before the other orbitals of the sub-shell are used (M7, line 6a ii).")
    row_sub(d, "If many miss it", "Ask: 'Is 3p full? Where does the next electron go?'", "Ask: 'Is 3p full? Where does the next electron go?' For Hund's rule, return to the Lesson 7 box diagrams (carbon, nitrogen, oxygen): ask 'Where does the second 2p electron of carbon go?'")
    code_cell(d, "what", "M4", "any number, equal numbers, or electrons between levels", "any number, or equal numbers in every level")
    code_cell(d, "what", "M7", "all s before any p)", "all s before any p; or pairs electrons in one orbital before the other orbitals of the sub-shell have one)")
    code_cell(d, "where", "M7", "The unit names skipping from 2s to 3s.", "The unit names skipping from 2s to 3s. Hund's rule: one electron in each orbital of a sub-shell before pairing (L7).")
    code_cell(d, "tally", "M7", "Fills orbitals in the wrong order", "Fills orbitals in the wrong order (or pairs before singles)")
    add_code_row(d, ["M9", "Thinks the nucleus or the mass, not the electrons, decides how an atom behaves: the nucleus gives out the light of a flame, or sodium and potassium behave differently because they differ in mass or in energy levels.", "Flame colours and the electron explanation (L1, L3); isotopes behave alike because their electrons are arranged alike (L4); same outer electrons, similar behaviour (L8)."])
    add_code_row(d, ["M9", "Thinks nucleus or mass sets behaviour (flame light, sodium and potassium)", ""])
def extra_buildlog(d):
    sub(d, "Build Log: The Atom Pre/Post Assessment (v1)", "Build Log: The Atom Pre/Post Assessment (v2)")
    sub(d, "Built by Claude (P1), 4 December 2026", "Built by Claude (P1), 4 December 2026; v2 6 December 2026")
    row_sub(d, "Unit (lesson sequence)", "The Chemistry_The_Atom_quiz.json and the Final Explanation were not used.", "The Chemistry_The_Atom_quiz.json and the Final Explanation were not used. For v2, generators/data/chem_1_2_data.js was re-read on 6 December 2026 (after the teacher-response wording and timing edits of that day; the nine lessonIds and titles are unchanged), together with the coverage audit data/cfu_pilot_2026-12-06/audit/chem_1_2.md.")
    row_sub(d, "Beyond KICD: the explanation of the flame colours", "Beyond KICD: not tested. See Section 4.", "Beyond KICD. v2 tests only its first step, that the light comes from the electrons and not the nucleus (line 3a iii, M9). Excited state, photon, 589 nm and wavelength are not tested. See Section 4.", prefix=True)
    row_sub(d, "Beyond KICD: names Aufbau principle", "Names not tested. Hund's rule not tested.", "Names not tested. v2 tests Hund's rule in plain words (line 6a ii, M7: pairing before each orbital has one).", prefix=True)
    row_sub(d, "Beyond KICD: groups, halogens", "Beyond KICD: not tested.", "Beyond KICD. v2 tests only 'sodium and potassium, with one outer electron each, behave alike' (line 4a i, M9; Lesson 8). Valence electron, ionisation energy, halogens and 3d are not tested.", prefix=True)
    sub(d, "Eight misconception codes (M1 to M8) plus SF and calc.", "Nine misconception codes (M1 to M9) plus SF and calc (v2: M9 added, M7 widened, M4 trimmed; see Section 12).")
    sub(d, "The flame explanation itself is beyond KICD and is never asked.", "The flame explanation itself is beyond KICD; in v2 only its first step is asked (line 3a iii: the light comes from the electrons, not the nucleus). Photon, wavelength and excited state are never asked.")
    sub(d, " Not tested; the anchoring phenomenon is used only as a context.", " In v1 not tested. v2 asks only whether the light comes from the electrons (line 3a iii, M9), because the lesson plans (Lessons 1 and 3) make it the unit's own answer; the rest is still not tested, and the anchoring phenomenon is otherwise only a context.")
    sub(d, "are therefore beyond KICD and are not tested.", "are therefore beyond KICD. v2 tests Hund's idea in plain words (line 6a ii), because the lesson plans teach it in Lesson 7 and its Spot-the-Mistake task; the rule names and electron spin are still not tested.")
    sub(d, "None is tested or used.", "None is used, except that line 4a i uses the idea of one electron in the outer energy level (Lesson 8) without the words 'group' or 'valence'.")
    sub(d, "Hund's rule is not tested.", "Hund's rule is tested in plain words in v2 (line 6a ii).")
    row_sub(d, "Every question tests a KICD outcome", "Done. Map in Section 2 and the Teacher Guide. The flame-colour explanation, the three rule names, Hund's rule, groups and radioactivity are not tested.", "Done, with three scoped exceptions that the lesson plans justify: line 3a iii (the light of a flame comes from the electrons, Lessons 1 and 3), line 4a i (sodium and potassium behave alike, Lesson 8) and line 6a ii (Hund's rule, Lesson 7). Map in Section 2 and the Teacher Guide. The rest of the flame explanation, the three rule names, other group ideas and radioactivity are not tested.", prefix=True)
    sub(d, "SeaVuria may want a separate decision on whether the unit should teach it.", "SeaVuria may want a separate decision on whether the unit should teach it. v2 asks one line about it (3a iii).")
    sub(d, "Is that right for the class, since the unit teaches the names?", "Is that right for the class, since the unit teaches the names? Line 6a ii now also tests Hund's rule in plain words.")
    sub(d, "it has not been uploaded to Drive.", "it has not been uploaded to Drive. The v2 changes are in Sections 11 to 14.")
    cov = [
     ("1", "ARES-L-2WDK3N6K", "Q3 3a iii (v2: a neon sign glows because the nucleus gives out the light; M9). Partly: the puzzle itself (same fire, different colours) is not asked."),
     ("2", "ARES-L-2HE19Z9C", "Q1 (all lines; M1, M3), Q2 2a, 2b, 2c (M2, M3)."),
     ("3", "ARES-L-SFW6AN92", "Q3 3a i, 3a ii, 3b, 3c (levels, 2 and 8; M4) and 3a iii (v2: the light comes from electrons changing level, not the nucleus; M9). The v1 line on electrons between levels (3a iii, M4) was dropped."),
     ("4", "ARES-L-XE7BV9D6", "Q7 7a, 7b (M5), Q5 (context: two isotopes of copper). The half 'isotopes behave alike because their electrons are arranged alike' is not tested directly; line 4a i tests the same idea for sodium and potassium (M9)."),
     ("5", "ARES-L-RJ60N6QQ", "Q5 5a, 5b (M8, calc)."),
     ("6", "ARES-L-25VMP3KE", "Q4 4a ii, 4a iii, 4b A, 4c A, 6b A (M6). v1 line 4a i (an energy level is made of orbitals) was swapped out; 4b A and 4c A still carry the orbital-and-level idea."),
     ("7", "ARES-L-3BNHHM7X", "Q4 4b, 4c, Q6 6a i, 6a iii, 6b, 6c (M7), Q4 4c B (each orbital holds 2), and 6a ii (v2: electrons pair up in one 2p orbital before the others get any; Hund; M7)."),
     ("8", "ARES-L-T50DJHBH", "Q4 4b (sodium), Q6 6b (potassium) (M6, M7), and 4a i (v2: sodium and potassium both have one outer electron, so they behave alike; M9). Elements with a partly filled 2p are not tested."),
     ("9", "ARES-L-9WTVKN2M", "No line of its own (capstone). Carried by the whole test: Dalton to Rutherford (Q1), Bohr (Q3) and orbitals (Q4, Q6). Why the Bohr model was revised is not tested."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "Built on the CURRENT nine lessons, cited by permanent lessonId. Three lines were swapped; nothing was added. Answer-key letters, the True/False pattern (Q3 F T F, Q4 T F F, Q6 F F T) and the A to D spread are unchanged.",
      "3a iii (was: electrons can stay in the space between two energy levels, false, M4) is now 'a neon sign glows because the nucleus of each neon atom gives out the light' (false; M9; Lessons 1 and 3, ARES-L-2WDK3N6K and ARES-L-SFW6AN92). M4 still has 8 lines and options (3a i, 3a ii, 3b A, B, D, 3c B, C).",
      "4a i (was: each energy level is made up of one or more orbitals, true, M6) is now 'sodium and potassium both have one electron in their outer energy level, so they behave alike' (true; M9; Lesson 8, ARES-L-T50DJHBH). M6 keeps 4a ii, 4a iii, 4b A, 4c A and 6b A.",
      "6a ii (was: electrons fill the outer orbitals first, then the inner ones, false, M7) is now 'in the 2p sub-shell, electrons pair up in one orbital before the other 2p orbitals get any electron' (false; M7, widened to include Hund's rule; Lesson 7, ARES-L-3BNHHM7X). 'Outer first' is still carried by 6c A and 4c C (M7)."]),
     ("Code changes (nine codes plus SF and calc)", [
      "M9 added: thinks the nucleus or the mass, not the electrons, decides how an atom behaves (the nucleus gives out flame light; sodium and potassium behave differently). It takes the set to the nine-code cap, so the audit's three proposed codes (excitation and emission, Hund, same electrons same chemistry) were merged: Hund went into M7, the other two into M9. M9 therefore holds two lines (3a iii, 4a i) that share one idea: electrons, not the nucleus or the mass, set the light and the chemistry.",
      "M7 widened: also 'pairs electrons in one orbital before the other orbitals of the sub-shell have one' (6a ii). M4 trimmed: no longer 'electrons between levels'. Codes M1 to M8 keep their numbers. v1 and v2 tallies are comparable for M1, M2, M3, M5, M8, SF and calc; M4 and M6 each lose one line and M7 changes one line, so read their v1-to-v2 changes with care."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Weakest links: Lesson 1 and Lesson 9 have no line that tests their puzzle or their consolidation; Lesson 4's 'isotopes behave alike' is tested only through the sodium and potassium line. Lesson 3's flame explanation is tested only in its first step (electrons, not the nucleus). If lessons are added or renumbered, re-check the lesson numbers in the Teacher Guide and Section 10."]),
     ("For the teacher to judge (v2)", [
      "Lines 3a iii (the light of a flame comes from the electrons) and 6a ii (Hund's rule) test ideas that KICD does not list but the lesson plans teach and assess. Keep them, or return to the v1 lines?",
      "M9 joins two ideas (the nucleus gives out light; sodium and potassium behave differently) because the nine-code cap leaves no room for another code. Is one code acceptable, or should one idea be dropped?",
      "Line 4a i is a True line about sodium and potassium; a learner who answers False signals M9. Is the idea 'same outer electrons, similar behaviour' fair to ask before the Periodic Table sub-strand?",
      "Lesson 4's 'isotopes behave alike' (chlorine-35 and chlorine-37), Lesson 9's reasons for revising each model, and the dating context are still not tested directly."]),
    ]
    append_sections(d, secs)

if __name__ == "__main__": main()
