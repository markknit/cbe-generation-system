#!/usr/bin/env python3
"""Build Physics_Mechanical_Properties_of_Materials_v2 from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_1_2.py   (from repo root; venv for python-docx)"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
EDITS = {"QuestionBooklet": [
  ("i.  With a force of 2 N, spring P stretches 4 cm.",
   "i.  The energy stored in spring P is shown by the area under its force-extension graph."),
  ("i.  When the wheel hits a bump, the compressed coil spring pushes back on the body of the matatu.",
   "i.  A matatu spring that is compressed twice as far stores twice as much energy."),
], "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")]}
def fix_footer(d):  # the v1 template footers name Moments and Equilibrium (fixed in place on 2026-12-09; now done at build time)
    for sec in d.sections:
        for part in (sec.footer, sec.first_page_footer, sec.even_page_footer, sec.header, sec.first_page_header, sec.even_page_header):
            if part.is_linked_to_previous: continue  # reading .paragraphs on an undefined part would create one
            for para in part.paragraphs:
                for r in para.runs:
                    r.text = r.text.replace("Moments and Equilibrium", "Mechanical Properties of Materials").replace("ARES-U-E8W8B39W", "ARES-U-TSC48A4C")
def extra_booklet(d):  # PHYS-N-05 (r2 15 Dec 2026)
    sub(d, "Both springs stay within their elastic limit up to 5 N.", "Both springs stay within their limit of proportionality (the straight-line part of the graph) up to 5 N.", count=1)
def extra_guide(d):
    fix_footer(d)
    edit_key(d, "5a", 1, "i T   ii F   iii T", "i F   ii F   iii T")
    edit_key(d, "5a", 2, "i: SF   ii: M6   iii: M3", "i: M8   ii: M6   iii: M3")
    edit_key(d, "2a", 2, "i: SF   ii: M3   iii: M2", "i: M8   ii: M3   iii: M2")
    t = find_table(d, "Question")
    q2 = [r for r in t.rows if r.cells[0].text.startswith("2  Two")][0].cells[1].text
    edit_row(d, "Question", "2  Two", 1, q2 + "; unit: elastic potential energy as the area under the graph (L3, line 2a i)")
    edit_row(d, "Question", "2  Two", 2, "L3, L4")
    q5 = [r for r in t.rows if r.cells[0].text.startswith("5  The Bouncing")][0].cells[1].text
    edit_row(d, "Question", "5  The Bouncing", 1, q5 + "; unit: Ep = ½kx² (L3, L6, line 5a i)")
    edit_row(d, "Question", "5  The Bouncing", 2, "L3, L4")
    sub(d, "elastic potential energy, Ep = ½kx², and the safe working load (Lessons 3 and 6; the unit itself says Ep is added by the sequence and is not in the KICD content list); numerical use of F = kx (Lesson 4);",
        "the safe working load (Lessons 3 and 6); numerical use of Ep = ½kx² (Lessons 3 and 6; the unit itself says Ep is added by the sequence and is not in the KICD content list, so the test touches it only in words, in lines 2a i and 5a i); numerical use of F = kx (Lesson 4);")
    sub(d, "extension is proportional to force up to the elastic limit", "extension is proportional to force up to the limit of proportionality (a different point from the elastic limit, at or just before it)")  # PHYS-N-05 (r2 15 Dec)
    sub(d, "(a stiffer spring has a larger k).", "(a stiffer spring has a larger k), and that the energy stored in a spring is the area under its graph (line 2a i).")
    sub(d, "Some think the proportional rule holds for any load (M2).", "Some think the proportional rule holds for any load (M2), or do not link stored energy to the area under the graph (M8).")
    sub(d, "recalculate F ÷ x at three points on the line.", "recalculate F ÷ x at three points on the line. Lesson 3: shade the triangle under the line and rebuild Ep = ½kx² from it.")
    sub(d, "the shock absorber resists the motion and turns the bouncing energy into heat.", "the shock absorber resists the motion and turns the bouncing energy into heat; and that the energy a spring stores grows with the square of the compression, not in proportion to it (line 5a i).", count=1)
    sub(d, "Some think a spring pushes back only when stretched (M3).", "Some think a spring pushes back only when stretched (M3), or that a spring compressed twice as far stores twice the energy (M8).")
    sub(d, "the sentence frame 'The spring ____, and the shock absorber ____.'", "the sentence frame 'The spring ____, and the shock absorber ____.' Lesson 3 (matatu spring example): recompute Ep for x and for 2x.")
    add_code_row(d, ["M8", "Elastic potential energy is misunderstood: it is taken as force × extension (the half is forgotten), as doubling when the extension doubles, or as unrelated to the area under the force-extension graph.", "Elastic potential energy, Ep = ½kx², and the area under the force-extension graph (L3, L6). Not a KICD content item: added by the unit."])
    add_code_row(d, ["M8", "Elastic potential energy misunderstood", ""])
def extra_log(d):
    fix_footer(d)
    sub(d, "Build Log: Mechanical Properties of Materials Pre/Post Assessment (v1)", "Build Log: Mechanical Properties of Materials Pre/Post Assessment (v2)")
    sub(d, "Built by Claude (P1), 5 December 2026", "Built by Claude (P1), 5 December 2026; v2 edit 6 December 2026", count=1)
    sub(d, "NOT tested. The Build Guide scope rule is 'in KICD AND taught'; Ep is taught but is not a KICD content item. See Section 4, problem 4.",
        "v2: Ep tested in words only (lines 2a i and 5a i); the safe working load is NOT tested. The v1 scope rule was 'in KICD AND taught'; v2 follows the lesson plans, which decide what must be tested. See Section 4, problem 4.")
    sub(d, "Seven misconception codes (M1 to M7) plus SF and calc.", "Eight misconception codes (M1 to M8) plus SF and calc. v2: new M8 covers elastic potential energy (the half forgotten, doubling when the extension doubles, or no link to the area under the graph; L3, L6).")
    add_para_after(d, "Exactly one argument item",
        "v2 changes (two lines swapped; the count stays 31 lines and 34 points): 2a i (was: with 2 N, spring P stretches 4 cm, SF) is now 'the energy stored in spring P is shown by the area under its force-extension graph' (True; a wrong answer is M8; Lesson 3). 5a i (was: the compressed coil spring pushes back on the body of the matatu, SF) is now 'a matatu spring compressed twice as far stores twice as much energy' (False, it stores four times as much; a wrong answer is M8; Lessons 3 and 6). The key for 5a is now i F, ii F, iii T; 2a is unchanged (i T, ii F, iii F). The spring's restoring force is still tested by 5a iii and 5c B (M3). Ep is not in the KICD content list; v1 left it out under the 'KICD AND taught' rule, v2 includes it in words because the lesson plans teach it (Lessons 3 and 6). The safe working load (Lessons 3 and 6) is still not tested. This is a scope decision for the teachers.")
    add_para_after(d, "v2 changes",
        "Lesson coverage in v2: L1 and L2 Q1 (M1, M2) and Q3 practicals in L5; L3 lines 2a i and 5a i (M8), safe working load not tested; L4 Q2 and Q5 (M3, M6); L5 Q3, Q4, Q6, Q7 (M4, M5, M7, calc); L6 line 5a i (Ep), Q1 (elastic limit) and Q7 (material choice).")
    sub(d, " so Q2a i (P stretches 4 cm with 2 N) is answerable from proportionality.", ". (v1 Q2a i, 'P stretches 4 cm with 2 N', was replaced in v2 by the energy line.)")
    sub(d, "Elastic potential energy and the safe working load are not tested because they are not in the KICD content list (Section 4, problem 4).",
        "v1: Elastic potential energy and the safe working load were not tested because they are not in the KICD content list (Section 4, problem 4). v2 tests Ep in two lines because the lesson plans teach it; the safe working load is still not tested.")
    sub(d, "Elastic potential energy (taught, not in KICD) is not tested.", "v2: Elastic potential energy (taught, not in KICD) is tested in words only, lines 2a i and 5a i.")
    sub(d, "Elastic potential energy is taught in Lessons 3 and 6 but is not in the KICD list, so it is not tested. Do the teachers want a second form for it, or should it count as assessed content?",
        "Elastic potential energy is taught in Lessons 3 and 6 but is not in the KICD list. v2 tests it in two lines (2a i, 5a i). Is that wanted, or should it move to a second form? Should the safe working load be tested too?")
    # PHYS-N-05 (r2 15 Dec 2026): the lessons now keep the two terms separate
    sub(d, "stay within their elastic limit up to 5 N", "stay within their limit of proportionality up to 5 N")
    sub(d, "both within the elastic limit up to 5 N", "both within the limit of proportionality up to 5 N")
    sub(d, "2. Hooke's Law range and the elastic limit.", "2. Hooke's Law range and the elastic limit (resolved 15 December 2026, teacher reply PHYS-N-05: the lessons now teach the limit of proportionality and the elastic limit as two separate terms; Q1 uses the elastic limit and the Q2 stem the limit of proportionality).")
    sub(d, "Should Q1 use the Lesson 2 meaning of the elastic limit only? Lesson 3 equates it with the end of the Hooke's Law range (Section 4, problem 2). The SoW owner may want one meaning.", "Resolved (teacher reply PHYS-N-05, 15 December 2026): the elastic limit and the limit of proportionality are taught as two separate terms; Q1 keeps the elastic limit (Lesson 2 meaning).")
build("Physics_Mechanical_Properties_of_Materials_v1", "Physics_Mechanical_Properties_of_Materials_v2", EDITS, {"QuestionBooklet": extra_booklet, "TeacherGuide": extra_guide, "BuildLog": extra_log})
