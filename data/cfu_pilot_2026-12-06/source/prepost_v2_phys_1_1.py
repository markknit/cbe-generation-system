#!/usr/bin/env python3
"""Build Physics_Pressure_v2 from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_1_1.py   (from repo root; venv for python-docx)"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
UID, MOD = "ARES-U-B8G4F4X9", "phys_1_1"
# the v1 guide cites the older 9-lesson unit; the current unit has 7 lessons (old -> current)
LMAP = {1: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 9: 7}
EDITS = {"QuestionBooklet": [
  ("i.  The weight of the water pushes down on the cardboard.",
   "i.  The cardboard stays in place because suction in the cup pulls it upwards."),
  ("ii.  The cardboard stays in place because suction in the cup pulls it upwards.",
   "ii.  Water flows through a siphon because air pushes on the water, not because the tube pulls it."),
  ("iii.  The pressure is used up as it moves through the liquid, so less pressure reaches the large piston.",
   "iii.  A 50 N push on a small area gives a greater pressure than the same 50 N push on a large area."),
], "TeacherGuide": [
  ("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW"),
  ("Physics Grade 10  ·  KICD Sub-Strand 1.2 Pressure  ·  Use with the Question Booklet and Answer Sheet",
   f"Physics Grade 10  ·  KICD Sub-Strand 1.2 Pressure  ·  Unit ID {UID}  ·  Use with the Question Booklet and Answer Sheet"),
]}
def extra_guide(d):
    edit_key(d, "4a", 1, "i T   ii F   iii F", "i F   ii T   iii F")
    edit_key(d, "4a", 2, "i: SF   ii: M5   iii: M4", "i: M5   ii: M5   iii: M4")
    edit_key(d, "6a", 1, "i T   ii F   iii F", "i T   ii F   iii T")
    edit_key(d, "6a", 2, "i: M7   ii: M8   iii: M7", "i: M7   ii: M8   iii: M9")
    edit_row(d, "Question", "4  The Cup", 1, "a) describe atmospheric pressure; b) demonstrate the existence of atmospheric pressure in nature; content: applications of atmospheric pressure (siphon, line 4a ii)")
    edit_row(d, "Question", "4  The Cup", 2, "L5, L7")
    edit_row(d, "Question", "6  The Garage", 1, "e) demonstrate transmission of pressure in fluids; f) appreciate the applications of atmospheric pressure and transmission of pressure in fluids; unit lesson 1: force, area and P = F/A (line 6a iii)")
    edit_row(d, "Question", "6  The Garage", 2, "L1, L6")
    sub(d, "Whether learners accept that air has weight and pushes on surfaces in all directions, including upwards (existence of atmospheric pressure).",
        "Whether learners accept that air has weight and pushes on surfaces in all directions, including upwards (existence of atmospheric pressure), and that air pushing, not a tube pulling, moves water through a siphon (line 4a ii).")
    sub(d, "Two common ideas: suction pulls (M5) and air has no weight or pushes only down (M4).",
        "Two common ideas: suction pulls, in the cup or in a siphon tube (M5), and air has no weight or pushes only down (M4).")
    sub(d, "then ask 'What is pushing?' The unit says: suction does not pull.", "then ask 'What is pushing?' The unit says: suction does not pull. Lesson 7 (siphon station): ask what pushes the water through the tube.", count=1)
    sub(d, "Whether learners understand that pressure is transmitted equally in an enclosed fluid, and that area then sets the force (hydraulic machines).",
        "Whether learners understand that pressure is transmitted equally in an enclosed fluid, that area then sets the force (hydraulic machines), and that the same force on a smaller area gives a greater pressure (line 6a iii, Lesson 1).")
    sub(d, "Learners may think the force is the same on both pistons (M8) or that pressure is used up or is bigger at one piston (M7).",
        "Learners may think the force is the same on both pistons (M8), that pressure is used up or is bigger at one piston (M7), or that the area does not matter, so the same force always gives the same pressure (M9).")
    sub(d, "but the forces are not.", "but the forces are not. Lesson 1 (the knives and the brick on flour): the same force on a smaller area gives a greater pressure.")
    sub(d, "The paper items test the reasoning behind them.",
        "The paper items test the reasoning behind them. Taught in the unit but not tested here (the 28 to 32 line limit leaves no room): the syringe model, the lift pump, force pump and bicycle pump, the water pump and its 10 m limit, brakes and tyre pressure, the area unit conversion cm² to m², and the knife numbers (8 MPa and 0.8 MPa). The knife idea (Lesson 1) is tested only in words, in line 6a iii; the siphon (Lesson 7) only in line 4a iii.", count=1)
    sub(d, "Atmospheric pressure and its effects; drinking straw (L5).", "Atmospheric pressure and its effects; drinking straw (L5); siphon (L7).")
    sub(d, "changing cm² to m² (L5)", "changing cm to m (L4)")
    sub(d, "Suction pulls (on the cardboard, on juice in a straw), instead of air pushing.", "Suction pulls (on the cardboard, on juice in a straw, in a siphon tube), instead of air pushing.")
    add_code_row(d, ["M9", "Pressure does not depend on area: the same force always gives the same pressure, so a small area makes no difference.", "Force, area and pressure; P = F/A (L1: the sharp and blunt knife; the brick on flour)."])
    add_code_row(d, ["M9", "Area makes no difference to pressure", ""])
def extra_log(d):
    remap_lessons(d, {1: 1, 2: 1, 3: 1, 4: 2, 5: 3, 6: 4, 7: 5, 8: 6, 9: 7}, table_paras(d.tables[1]))
    sub(d, "L1–L1", "L1")
    sub(d, "Build Log: Pressure Pre/Post Assessment (v1)", "Build Log: Pressure Pre/Post Assessment (v2)")
    sub(d, "Physics Grade 10  ·  KICD Sub-Strand 1.2 Pressure  ·  Built by Claude (P1) from the Pilot Pack, 1 December 2026",
        f"Physics Grade 10  ·  KICD Sub-Strand 1.2 Pressure (repo module phys_1_1)  ·  Unit ID {UID}  ·  Built by Claude (P1) from the Pilot Pack, 1 December 2026; v2 edit 6 December 2026")
    add_unit_ids_to_buildlog(d, MOD, UID)
    sub(d, "Eight misconception codes (M1 to M8) plus SF and calc.",
        "Nine misconception codes (M1 to M9) plus SF and calc. v2: new M9 covers 'pressure does not depend on area' (L1, the knife anchoring idea); M5 now also covers 'a siphon tube pulls the water' (L7).")
    add_para_after(d, "Exactly one argument item",
        "v2 changes (two lines swapped; the count stays 31 lines and 34 points): 4a i (was: the weight of the water pushes down on the cardboard, SF) is now the suction line, and 4a ii is now 'water flows through a siphon because air pushes on the water, not because the tube pulls it' (True; a wrong answer is M5; Lesson 7). The old ii (suction pulls the cardboard, M5) moves up to line i, so that the first two True/False lines do not follow the same pattern in every bundle; the key for 4a is now i F, ii T, iii F. 6a iii (was: the pressure is used up as it moves through the liquid, M7) is now 'a 50 N push on a small area gives a greater pressure than the same push on a large area' (True; a wrong answer is M9; Lesson 1, the knife idea). M7 keeps 6a i, 6b B and 6c C. Answer key: 4a now i F ii T iii F, 6a now i T ii F iii T. The knife idea (KICD does not list P = F/A for solids) is tested only by this one line; this is the teacher's scope decision.")
    add_para_after(d, "v2 changes",
        "Lesson numbers: v1 cited the older nine-lesson unit (L4 to L9). The current unit has seven lessons (L1 knife and P = F/A; L2 depth; L3 depth, density, direction; L4 P = ρgh; L5 atmospheric pressure; L6 Pascal's principle; L7 applications and final explanation). The Teacher Guide and the Section 2 table here now use the current numbers; the narrative in Sections 4 and 5 describes the build against the older pack and is left as written. Lesson coverage in v2: L1 line 6a iii (M9); L2 Q1; L3 Q2, Q7; L4 Q3 and Q7; L5 Q4, Q5; L6 Q6; L7 line 4a ii (siphon), and the dam in Q1. Every lesson now has at least one coded line.")
    sub(d, "Beyond KICD: not tested.", "Beyond KICD: tested in words only, in line 6a iii (v2).")
    sub(d, "Syringe, siphon, bicycle pump: NOT tested (line limit).", "Siphon: line 4a ii (v2). Syringe, bicycle pump: NOT tested (line limit).")
    sub(d, "Done. Map in Section 2 and the Teacher Guide. P = F/A for solids not tested.", "Done. Map in Section 2 and the Teacher Guide. P = F/A for solids is tested in one line only (6a iii, v2).")
build("Physics_Pressure_v1", "Physics_Pressure_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log}, LMAP)
