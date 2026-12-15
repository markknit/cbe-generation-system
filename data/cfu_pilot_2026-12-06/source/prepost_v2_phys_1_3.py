#!/usr/bin/env python3
"""Build Physics_Temperature_and_Thermal_Expansion_v2 from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_1_3.py   (from repo root; venv for python-docx)"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
EDITS = {"QuestionBooklet": [
  ("iii.  The freezing water pushed outward on the glass walls.",
   "iii.  Water is densest at about 4 °C, so as it cools from 4 °C to 0 °C it expands slightly."),
], "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")]}
def fix_footer(d):  # the v1 template footers name Moments and Equilibrium (patched in place on 2026-12-09; done at build time since 2026-12-15, as prepost_v2_phys_1_2.py)
    for sec in d.sections:
        for part in (sec.footer, sec.first_page_footer, sec.even_page_footer, sec.header, sec.first_page_header, sec.even_page_header):
            if part.is_linked_to_previous: continue  # reading .paragraphs on an undefined part would create one
            for para in part.paragraphs:
                for r in para.runs:
                    r.text = r.text.replace("Moments and Equilibrium", "Temperature and Thermal Expansion").replace("ARES-U-E8W8B39W", "ARES-U-0YH16NKS")
def extra_guide(d):
    fix_footer(d)
    edit_key(d, "1a", 2, "i: M1   ii: M1   iii: SF", "i: M1   ii: M1   iii: M8")
    sub(d, "the 4 °C point of maximum density of water (Lesson 4), superficial and volumetric", "superficial and volumetric")
    sub(d, "A teacher may want a second form for these.", "A teacher may want a second form for these. The 4 °C point of maximum density of water (Lesson 4) is tested only in words, in line 1a iii.", count=1)
    sub(d, "and that a sealed glass jar cannot stretch, so pressure builds up.", "that a sealed glass jar cannot stretch, so pressure builds up, and that water is densest at about 4 °C, so it expands slightly as it cools from 4 °C to 0 °C (line 1a iii).")
    sub(d, "Some think the particles themselves swell (M2).", "Some think the particles themselves swell (M2). Some think water keeps getting smaller until it freezes, with no turning point at 4 °C (M8).")
    sub(d, "Then Lesson 4 (the flask-and-capillary experiment and the Claim-Evidence-Reasoning frame)", "Then Lesson 4 (the flask-and-capillary experiment, the graph with its lowest point at 4 °C, and the Claim-Evidence-Reasoning frame)")
    add_code_row(d, ["M8", "Water keeps getting smaller as it cools until it freezes: its smallest volume is thought to be at 0 °C, with no turning point at 4 °C.", "Water is densest at about 4 °C and expands slightly as it cools to 0 °C, then about 9% on freezing (L4, L6)."])
    add_code_row(d, ["M8", "Water has no 4 °C turning point", ""])
def extra_log(d):
    fix_footer(d)
    sub(d, "Build Log: Temperature and Thermal Expansion Pre/Post Assessment (v1)", "Build Log: Temperature and Thermal Expansion Pre/Post Assessment (v2)")
    sub(d, "Built by Claude (P1), 5 December 2026", "Built by Claude (P1), 5 December 2026; v2 edit 6 December 2026", count=1)
    sub(d, "The 4 °C maximum density is NOT tested (line limit).", "v2: the 4 °C maximum density is tested in words only, line 1a iii.")
    sub(d, "Seven misconception codes (M1 to M7) plus SF and calc.", "Eight misconception codes (M1 to M8) plus SF and calc. v2: new M8 covers water's turning point at 4 °C (water thought to keep shrinking until it freezes; L4, L6).")
    add_para_after(d, "Exactly one argument item",
        "v2 changes (one line swapped; the count stays 31 lines and 34 points): 1a iii (was: the freezing water pushed outward on the glass walls, SF) is now 'water is densest at about 4 °C, so as it cools from 4 °C to 0 °C it expands slightly' (True; a wrong answer is M8; Lesson 4, KICD 'unusual expansion of water'). The key for 1a is unchanged (i T, ii F, iii T). The outward push of the freezing water is still carried by 1b D and 1c A. The 4 °C idea is in the unit's Lesson 4 graph; the unit separates it from the roughly 9% expansion on freezing, which Q1 tests with the other lines.")
    add_para_after(d, "v2 changes",
        "Lesson coverage in v2: L1 Q1 (M1, M2); L2 Q2, Q3, Q6 (M3, M4, M6); L3 Q4 and Q7 (M5, calc); L4 line 1a iii (M8) and Q5 (M7); L5 Q5 and Q6 (M5, M6, M7); L6 Q1. Not tested: expansion gaps in bridges and rails (L5), superficial and volumetric expansion (L4, beyond KICD), and the devices other than the clinical, infrared and bimetallic ones (L2).")
    sub(d, "Q1 follows the unit and tests the freezing expansion only.", "Q1 follows the unit and tests the freezing expansion, and in v2 one line on the 4 °C turning point (1a iii).")
    sub(d, "It tests the freezing expansion only (Section 4, problem 4).", "It tests the freezing expansion, and in v2 one line on the 4 °C turning point (Section 4, problem 4).")
    sub(d, "Q1 tests the freezing expansion only. Should the 4 °C maximum density", "v2: Q1 also tests the 4 °C turning point in one line (1a iii). Should the 4 °C maximum density")
build("Physics_Temperature_and_Thermal_Expansion_v1", "Physics_Temperature_and_Thermal_Expansion_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log})
# r3 #1 timing (one 40-minute lesson + the note; the v1 template still says 45 minutes): same edit as scripts/prepost_timing_r3.py
import os, glob; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts")); import prepost_timing_r3
_dst = os.path.join(os.environ.get("PREPOST_OUT") or R, "Physics_Temperature_and_Thermal_Expansion_v2")
for _r in (prepost_timing_r3.guide(glob.glob(_dst + "/*TeacherGuide_v2.docx")[0], True), prepost_timing_r3.booklet(glob.glob(_dst + "/*QuestionBooklet_v2.docx")[0], True)):
    print(_r); assert not _r.startswith("FAIL"), _r
