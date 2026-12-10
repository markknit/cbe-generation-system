#!/usr/bin/env python3
"""Build Chemistry_Acids_and_Bases_v2 (chem_3_1) from v1 by in-place text edits (template: prepost_v2_phys_3_4.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_chem_3_1.py   (from repo root; needs python-docx from venv)
Two swaps: 5a ii (pH scale is logarithmic, new code M9) and 4a iv (base against alkali, widens M3). 31 lines, 34 points unchanged.
v1 is never touched."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, os, sys
import docx
R = "data/pre_post_assessments/"
SRC, DST = R + "Chemistry_Acids_and_Bases_v1/", R + "Chemistry_Acids_and_Bases_v2/"
EDITS = {
 "QuestionBooklet": [
  ("iv.  When an acid and a base react, the acid just disappears and nothing new forms.",
   "iv.  Copper(II) oxide is a base, so it dissolves in water and gives OH\u2212 ions, as sodium hydroxide does."),
  ("ii.  Ammonia solution (pH 11) is a weaker base than sodium hydroxide (pH 13).",
   "ii.  Hydrochloric acid (pH 1) has 2 times as many H+ ions as ethanoic acid (pH 3)."),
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
    body = _find(d, "\u2022  Pretest and posttest are identical")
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
    # answer key rows (Part | Correct | If wrong)
    for t in d.tables:
        if t.rows[0].cells[0].text != "Part": continue
        for r in t.rows:
            if r.cells[0].text == "5a":
                p = r.cells[1].paragraphs[0]; assert p.text == "i T   ii T   iii F", p.text; settext(p, "i T   ii F   iii F")
    key_cell(d, "4a", "iv: M5", "iv: M3")
    key_cell(d, "5a", "ii: M2", "ii: M9")
    sub(d, "In Question 5a, lines i and ii carry M2 because a learner who marks them False has usually turned the pH scale round.",
        "In Question 5a, line i carries M2 because a learner who marks it False has usually turned the pH scale round; line ii (False) carries M9 because a learner who marks it True thinks two pH units mean only twice as many H\u207a ions. In Question 4a, line iv (False) carries M3: a learner who marks it True thinks every base dissolves and gives OH\u207b ions.")
    code_cell(d, "what", "M3", "or says oil or sugar is the cause.", "or says oil or sugar is the cause, or thinks every base dissolves in water and gives OH\u207b ions (base and alkali mixed up).")
    code_cell(d, "where", "M3", "bases give OH\u207b ions in water (L4, L5).", "bases give OH\u207b ions in water (L4, L5); an alkali is a base that dissolves, and not every base does (L5).")
    code_cell(d, "what", "M5", "the acid just disappears, nothing new forms,", "the acid and the base do not react, nothing new forms,")
    code_cell(d, "tally", "M5", "(soaks up, disappears, pH falls)", "(soaks up, no reaction, pH falls)")
    add_code_row(d, ["M9", "Treats the pH scale as if every unit were the same size: thinks a difference of 2 pH units means only twice as many H\u207a ions, or that pH 2 is twice as acidic as pH 4.", "Each pH unit is a 10-fold change in H\u207a: pH 1 against pH 3 is 100 times; lemon juice about 6 times vinegar (L8); the pH graph (L10)."])
    add_code_row(d, ["M9", "pH scale: each unit is 10 times", ""])
    # not-tested paragraph
    sub(d, "The unit also teaches concentrations of H\u207a and OH\u207b in mol/L, the rule that each pH unit is a 10-fold change, the difference between a base and an alkali, and other indicators such as phenolphthalein. KICD does not list these, so they are not tested.",
        "The unit also teaches concentrations of H\u207a and OH\u207b in mol/L and other indicators such as phenolphthalein. KICD does not list these, so they are not tested. Two ideas that the lessons stress are tested only by one plain-words True/False line each: that each pH unit is a 10-fold change in H\u207a (line 5a ii, Lesson 8) and that not every base dissolves in water to give OH\u207b ions (line 4a iv, Lesson 5). Neither needs a calculation or the words 'logarithm' or 'alkali'.")
    sub(d, "Learners do not need a calculator. The test has no calculation: KICD does not ask learners to calculate in this sub-strand.", "Learners do not need a calculator. The test has no calculation: KICD does not ask learners to calculate in this sub-strand, and line 5a ii asks only for the idea of a 10-fold change.")
    row_sub(d, "4  Antacid, Lime and Copper Oxide", "L7 (L9)", "L5, L7 (L9)")
    # Q-by-Q notes
    sub(d, "and the uses of an antacid and of lime. The antacid is part", "and the uses of an antacid and of lime; and that a base such as copper(II) oxide need not dissolve in water (line 4a iv). The antacid is part")
    sub(d, "Learners may think the base soaks up the acid, the acid disappears, or the pH falls after a base is added (M5).", "Learners may think the base soaks up the acid, the acid and base do not react, or the pH falls after a base is added (M5). Some think every base dissolves in water and gives OH\u207b ions, copper(II) oxide included (M3).")
    sub(d, "Lesson 7 (neutralisation, antacids and the copper(II) oxide demonstration) and Lesson 9 (uses and safety). Ask:", "Lesson 7 (neutralisation, antacids and the copper(II) oxide demonstration), Lesson 5 (the card sort: alkalis dissolve in water, but copper(II) oxide and magnesium hydroxide hardly do) and Lesson 9 (uses and safety). Ask:")
    sub(d, "so the pH and the brightness of the conductivity tester differ.", "so the pH and the brightness of the conductivity tester differ. It also checks that learners know each pH unit is a 10-fold change in H\u207a (line 5a ii).")
    sub(d, "or that a higher pH means more H\u207a ions (M2).", "or that a higher pH means more H\u207a ions (M2), or that two pH units mean only twice as many H\u207a ions (M9).")
    sub(d, "ask: 'Which solution has more ions? How can the bulb show it?'", "ask: 'Which solution has more ions? How can the bulb show it? If one pH unit is 10 times, how many times more H\u207a is there at pH 1 than at pH 3?'")

def extra_buildlog(d):
    sub(d, "Build Log: Acids and Bases Pre/Post Assessment (v1)", "Build Log: Acids and Bases Pre/Post Assessment (v2)")
    sub(d, "Eight misconception codes (M1 to M8) plus SF. No 'calc' code is used because there is no calculation.", "Nine misconception codes (M1 to M9) plus SF (v2 added M9 and widened M3; see Sections 11 and 12). No 'calc' code is used because there is no calculation.")
    sub(d, "the unit's only calculations, the 10-fold rule and the 'about 6 times' ratio, are beyond KICD)", "the unit's only calculations, the 10-fold rule and the 'about 6 times' ratio, are beyond KICD; v2 tests the 10-fold idea only as one True/False line, 5a ii, with no calculation)")
    row_sub(d, "Beyond KICD: the Arrhenius name; H\u207a and OH\u207b concentrations in mol/L (1 \u00d7 10\u207b\u00b2, 1.6 \u00d7 10\u207b\u00b3, 1 \u00d7 10\u207b\u2074, 1 \u00d7 10\u207b\u2077); pOH; each pH unit a 10-fold change; 'about 6 times more H\u207a' (10^0.8)", "Beyond KICD: not tested. See Section 4.", "Beyond KICD. The Arrhenius name, mol/L concentrations and pOH are not tested. v2: the 10-fold idea (not the calculation) is tested by line 5a ii (M9). See Section 4.")
    row_sub(d, "Beyond KICD: base against alkali ('all alkalis are bases but not all bases are alkalis'); H\u2083O\u207a note; soap made from fats and sodium hydroxide", "Beyond KICD: not tested.", "Beyond KICD. v2: tested by line 4a iv (copper(II) oxide is a base that does not dissolve; M3). The word 'alkali' is not used in the test. The H\u2083O\u207a note and soap making are not tested.")
    sub(d, "None of this is tested.", "In v1 none of this was tested. v2 tests only the 10-fold idea, as one True/False line (5a ii: pH 1 has 100 times, not 2 times, the H\u207a of pH 3), with no calculation and no mol/L figures.")
    sub(d, "The words 'Arrhenius', 'alkali', 'concentration in mol/L' and 'pOH' are not used.", "The words 'Arrhenius', 'alkali', 'concentration in mol/L' and 'pOH' are not used (v2 line 5a ii says 'times as many H+ ions').")
    sub(d, "Q5a lines i and ii carry M2 because a learner who marks them False has usually turned the pH scale round; no better code existed and no new code was invented.", "Q5a line i carries M2 because a learner who marks it False has usually turned the pH scale round. In v2, line ii (formerly the ammonia and sodium hydroxide line, coded M2) is the M9 line.")
    sub(d, "Done. Map in Section 2 and the Teacher Guide. The Arrhenius name, concentrations in mol/L, the 10-fold rule, base against alkali, phenolphthalein, and the stomach and soil pH figures are not tested.", "Done (v1 wording; v2 changes: Section 11). The Arrhenius name, concentrations in mol/L, phenolphthalein, and the stomach and soil pH figures are not tested; the 10-fold idea and base against alkali are now tested by one plain-words line each (5a ii, 4a iv).")
    add_para_judge(d)
    cov = [
     ("1", "ARES-L-ND8TY85N", "Q1 1a i, 1b A and C, 1c B, Q4 4b D, Q6 6a i, 6b A (sort by evidence, not taste, look or danger; M1)."),
     ("2", "ARES-L-253H8AED", "Q1 1a iii, 1b D, 1c A (litmus colours; M2)."),
     ("3", "ARES-L-980N51VS", "Q1 1a ii, 1b, Q6 6a ii, 6b B (pH below 7, 7 neutral, above 7; M1, M2)."),
     ("4", "ARES-L-7YDH6TYY", "Q2 2a i and 2a iii, 2c D (acids give H+; lower pH, more H+; M3, M2)."),
     ("5", "ARES-L-A59BZJFS", "Q2 2a ii, 2b, 2c (bases give OH-, not oil; M3) and Q4 4a iv (v2: copper(II) oxide is a base that does not dissolve, so it gives no OH- ions; M3)."),
     ("6", "ARES-L-PMN3WY2T", "Q3 (acid with metals and carbonates, the gas tests; M4)."),
     ("7", "ARES-L-2P4KXCTG", "Q4 4a i, 4a iii, 4b, 4c (neutralisation, salt and water, pH rises, metal oxide; M5)."),
     ("8", "ARES-L-RV5TMQW3", "Q5 5a i, 5a iii, 5b, 5c (strength is not concentration; ions and the bulb; M6, M7) and 5a ii (v2: each pH unit is a 10-fold change; M9). The weak base ammonia (pH 11 against sodium hydroxide pH 13) is now only in the Q5 stem."),
     ("9", "ARES-L-G1TCDE3V", "Q4 4a ii, 4b B, 4c D (lime on acid soil, antacid, sodium hydroxide not an antacid; M8). Pickling, cleaning, baking and handling safety are not tested."),
     ("10", "ARES-L-V7G47VC9", "Only SF option 1c C. No line of its own: consolidation repeats ideas tested in Lessons 1 to 9."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "Built on the CURRENT 10 lessons (chem_3_1_data.js as edited on 6 December 2026 from the teacher responses; wording and timing changes only, lesson ideas and lessonIds unchanged), cited by permanent lessonId. Two lines were swapped; nothing was added.",
      "5a ii (was: ammonia solution (pH 11) is a weaker base than sodium hydroxide (pH 13), true, coded M2) is now 'Hydrochloric acid (pH 1) has 2 times as many H+ ions as ethanoic acid (pH 3)' (false; M9; Lesson 8, ARES-L-RV5TMQW3, where learners work out that 2 pH units are 100 times). The ammonia and sodium hydroxide pair stays in the Q5 stem.",
      "4a iv (was: when an acid and a base react, the acid just disappears and nothing new forms, false, M5) is now 'Copper(II) oxide is a base, so it dissolves in water and gives OH\u2212 ions, as sodium hydroxide does' (false; M3; Lesson 5, ARES-L-A59BZJFS). The dropped idea is still tested in 4b A and 4c B (M5).",
      "Answer key: 5a is now T F F (was T T F); 4a is unchanged (F T T F). Lettered answers and the A to D spread are unchanged. Tests that were already marked with v1 are not comparable on lines 5a ii and 4a iv."]),
     ("Code changes (nine codes plus SF)", [
      "M9 added: the pH scale is treated as if every unit were the same size (5a ii only). It is a new code, so v1 and v2 tallies are not comparable for it. M3 widened: also 'every base dissolves and gives OH- ions' (4a iv); the audit's proposed M10 (base against alkali) was merged into M3 to stay within nine codes. M5 narrowed in wording: 'the acid just disappears' became 'the acid and the base do not react' (4b A and 4c B), because the disappears line was dropped. No code was renumbered. M9 has one line only, so a high M9 tally rests on a single item: read it with care."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Weakest links: Lesson 10 has no line of its own (consolidation; one SF option). Lesson 9 tests only the antacid and lime; pickling, cleaning and safety are not tested. M7 (weak acid has ions) rests on two options (5b C, 5c C) and has no True/False line."]),
    ]
    append_sections(d, secs)
def add_para_judge(d):
    ps = [p for p in d.paragraphs if p.text.startswith("\u2022  Q2 and Q5 use H")]
    if len(ps) != 1: sys.exit("judge anchor")
    new = copy.deepcopy(ps[0]._p); ps[0]._p.addnext(new)
    from docx.text.paragraph import Paragraph
    p = Paragraph(new, ps[0]._parent)
    settext(p, "\u2022  v2, line 5a ii: the lessons teach that each pH unit is a 10-fold change, and the unit goes beyond KICD here. Is it fair to test the idea in one line, in plain words, with no calculation? v2, line 4a iv: copper(II) oxide as a base that does not dissolve relies on the Lesson 5 card sort and the Lesson 7 demonstration. Do learners meet it in both?")
    new2 = copy.deepcopy(ps[0]._p); p._p.addnext(new2)
    settext(Paragraph(new2, ps[0]._parent), "\u2022  Lesson 10 (consolidation) has no question of its own, and Lesson 9 is tested only through the antacid and lime. Is that enough?")

if __name__ == "__main__": main()
