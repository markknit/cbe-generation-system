#!/usr/bin/env python3
"""Build Biology_Plant_Nutrition_v2 (bio_2_1) from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_2_1.py   (from repo root; venv for python-docx)
Revised 14 Dec 2026 (BIO-N-11, teachers and Mark): Lessons 3, 8 and 9 are optional extension lessons and are not tested, and the test does not use
the extension words ATP, NADPH, thylakoid and stroma. The 6 Dec v2 swaps of 2a ii and 4a iii are undone (v1 lines back); 5a i (palisade cells) is
replaced by a KICD-level chlorophyll line (True, M8); Q3 and 4a iv are reworded without the extension words (same keys). 31 lines, 34 points.
Old M3 stays merged into M2; M3 is now unused; M1 and M4 keep their v1 meaning."""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
import prepost_v2_phys_3_4 as P
from prepost_v2_phys_3_4 import append_sections, footers, code_cell
_of = P._find
P._find = lambda d, start: _of(d, "No other number or data set was invented" if start.startswith("Pretest and posttest") else start)
EDITS = {"QuestionBooklet": [
  # BIO-N-11 (14 Dec 2026): extension words out of Q3 and 4a iv; same statements, same keys and codes
  ("Mwalimu Achieng shows a drawing of a chloroplast from a sukuma wiki leaf cell, cut open. It shows stacks of flat membranes called thylakoids. They lie in a fluid called the stroma. The chlorophyll is in the thylakoid membranes.",
   "Mwalimu Achieng shows a drawing of a chloroplast from a sukuma wiki leaf cell, cut open. It shows stacks of flat membranes. They lie in a fluid. The chlorophyll is in the membranes."),
  ("i.  The stacks of thylakoids give the chlorophyll a large surface to catch light.", "i.  The stacks of membranes give the chlorophyll a large surface to catch light."),
  ("ii.  Light energy is trapped by the stroma, the fluid around the thylakoids.", "ii.  Light energy is trapped by the fluid around the stacks of membranes."),
  ("iii.  Carbon dioxide is changed into sugar in the stroma.", "iii.  Carbon dioxide is changed into sugar in the fluid around the stacks."),
  ("3b  Which ONE explains BEST why a chloroplast has stacks of thylakoid membranes?", "3b  Which ONE explains BEST why a chloroplast has stacks of membranes?"),
  ("A.  The stroma is where light energy is used, so the stacks sit inside the stroma.", "A.  The fluid is where light energy is used, so the stacks sit inside the fluid."),
  ("iv.  The dark stage uses the ATP and NADPH made in the light stage.", "iv.  The dark stage uses substances made in the light stage to make sugar."),
  # 5a i: v1 'chlorophyll is a raw material that is used up' (F) clashed with Lesson 4, which lists chlorophyll among the raw materials; now a True line (M8)
  ("i.  Chlorophyll is a raw material that is used up, like water.", "i.  Chlorophyll traps light energy and is not used up when the plant makes food."),
], "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")]}
def extra_guide(d):
    # P0 brief 20261215T082755Z follow-up 3 (Mark #12): reteach points to core lessons, not the optional L8/L9, and uses no extension words
    sub(d, "Lesson 4 (raw materials and the equation) and Lesson 9 (minerals are building materials, not food).",
        "Lesson 4 (raw materials and the equation) and Lesson 2 (plants make their own food; they do not take it in from the soil).", count=1)
    sub(d, "Lesson 6 (photolysis of water at the thylakoid membranes) and Lesson 7 (ATP and NADPH come before the sugar step; the dark stage does not use light directly).",
        "Lesson 6 (water is split in the light stage, on the stacked membranes of the chloroplast) and Lesson 7 (the light stage supplies the dark stage before the sugar step; the dark stage does not use light directly).", count=1)
    sub(d, "Plants make their own food; minerals are building materials (L1, L4, L9).", "Plants make their own food (L1, L2, L4).", count=1)
    replace(d, "L6, L7 (L8)", "L6, L7")
    # answer key
    edit_key(d, "1a", 2, "i: M2   ii: M3   iii: M3   iv: M2", "i: M2   ii: M2   iii: M2   iv: M2")
    edit_key(d, "1b", 2, "A: M3   C: M2   D: M3", "A: M2   C: M2   D: M2")
    edit_key(d, "1c", 2, "A: M2   B: M3   C: M3", "A: M2   B: M2   C: M2")
    edit_key(d, "5a", 1, "i F   ii F   iii T", "i T   ii F   iii T")
    # code table and tally sheet: old M3 merged into M2; M3 unused
    code_cell(d, "what", "M2", "A plant with green leaves always makes all of its own food, or a plant that attaches to a host or catches insects cannot also be green.",
              "A plant with green leaves always makes all of its own food, or a plant that attaches to a host or catches insects cannot also be green; or the feeding modes are mixed up: parasite, saprophyte and symbiosis (who is harmed, who is dead, who gains).")
    code_cell(d, "where", "M2", "The unit names this error.", "The unit names this error. Comparison table of the modes; 'Is the other organism alive or dead?' (L2).")
    code_cell(d, "tally", "M2", "Green plants never take food from elsewhere", "Green plants never take food from elsewhere; feeding modes mixed up")
    code_cell(d, "what", "M3", "Mixes up the feeding modes: parasite, saprophyte and symbiosis (who is harmed, who is dead, who gains).",
              "Not used in this version (v1: the feeding-mode mix-up, now part of M2).")
    code_cell(d, "where", "M3", "Comparison table of the modes; 'Is the other organism alive or dead?' (L2).", "Not used.")
    code_cell(d, "tally", "M3", "Mixes up parasite, saprophyte and symbiosis", "Not used")
    # question notes
    sub(d, "or mix up parasite, saprophyte and symbiosis (M3).", "or mix up parasite, saprophyte and symbiosis (also M2: v2 merged the old M3 into M2).")
    sub(d, "the stroma is where carbon dioxide is changed into sugar (dark stage).",
        "the stroma is where carbon dioxide is changed into sugar (dark stage). The booklet describes these parts without naming them ('stacks of flat membranes', 'the fluid'): thylakoid and stroma are extension words that the test does not use (BIO-N-11).")
    sub(d, "that the light stage makes ATP and NADPH, and that the dark stage uses them to make sugar (Lessons 6 and 7)",
        "and that the dark stage uses substances made in the light stage to make sugar (Lessons 6 and 7; the lessons call them ATP and NADPH, but the test does not use these words)")
    sub(d, "and mineral nutrition). They are not tested.",
        "and mineral nutrition). They are not tested. Lessons 3, 8 and 9 are optional extension lessons, and the test does not use the extension words ATP, NADPH, thylakoid and stroma (teachers and Mark, 14 December 2026).")
def extra_log(d):
    footers(d)
    sub(d, "Build Log: Plant Nutrition Pre/Post Assessment (v1)", "Build Log: Plant Nutrition Pre/Post Assessment (v2)")
    sub(d, "Built by Claude (P1), 5 December 2026", "Built by Claude (P1), 5 December 2026; v2 edit 6 December 2026, revised 14 December 2026")
    sub(d, "Nine misconception codes (M1 to M9) plus SF. They are listed", "Nine misconception codes (M1 to M9) plus SF (v2: old M3 merged into M2, and M3 is not used; see Section 12). They are listed")
    sub(d, "Yes: Q3 (thylakoid stacks, stroma, chlorophyll).", "Yes: Q3 (the stacked membranes, the fluid around them and the chlorophyll, described without the words thylakoid and stroma).")
    sub(d, "Yes: Q4 (stage level: water split, ATP and NADPH, dark stage uses them)", "Yes: Q4 (stage level: water split, the dark stage uses what the light stage makes; the words ATP and NADPH are not used)")
    sub(d, "Words from the unit but not KICD: thylakoid, stroma, ATP, NADPH, glucose", "Words from the unit but not KICD: glucose")
    sub(d, "Lessons 3, 8 and 9 have no question because they go beyond KICD. Does the SoW owner want them kept, or the KICD list extended?",
        "Answered 14 December 2026 (BIO-N-11, teachers and Mark): Lessons 3, 8 and 9 are optional extension lessons and are not tested.")
    sub(d, "Q4 and Q3 use ATP, NADPH, thylakoid and stroma, which the unit teaches but KICD does not name. Is that vocabulary fair for the test, or should only the unit-free wording be used?",
        "Answered 14 December 2026 (BIO-N-11): the test does not use ATP, NADPH, thylakoid or stroma; Q3 and line 4a iv describe the parts and the products in plain words.")
    cov = [
     ("1", "ARES-L-B5HGAXZ7", "Q2 2a i, 2b, 2c (shade means less light energy, so less food; autotroph; M1, M4, M8). Midday wilting is 2.2 content and is not tested."),
     ("2", "ARES-L-ZQ5E94H4", "Q1 (parasite, saprophyte, symbiosis, sundew, green parasite; M2)."),
     ("3", "ARES-L-T796XDM9", "Not tested: optional extension lesson (leaf structure; BIO-N-11, 14 Dec 2026)."),
     ("4", "ARES-L-RD4WFXSZ", "Q2 2a ii (no ready-made food from the soil; M1); Q5 (raw materials and the equation, chlorophyll traps light and is not used up; M1, M8) and Q6 (light and chlorophyll; M9)."),
     ("5", "ARES-L-X34WRQ6V", "Q6 (starch test on a leaf: green and lit; M9)."),
     ("6", "ARES-L-7AQ2JXX5", "Q3 3a i, 3a ii, 3b, 3c (stacked membranes, chlorophyll; M7, M6, M1) and Q4 4a i, 4b, 4c (water split, oxygen; M5, M6)."),
     ("7", "ARES-L-3D47R89Z", "Q3 3a iii (sugar made in the fluid around the stacks; M7) and Q4 4a ii, 4a iii, 4a iv (dark stage by day, the light stage does not make sugar, the dark stage uses what the light stage makes; M6, M7)."),
     ("8", "ARES-L-R85VGDGA", "Not tested: optional extension lesson (factors affecting the rate; BIO-N-11, 14 Dec 2026)."),
     ("9", "ARES-L-MTW7ZE2K", "Not tested: optional extension lesson (mineral nutrition; BIO-N-11, 14 Dec 2026). 'Minerals are food' (M1) is still a wrong idea in 3b C and 5b C."),
     ("10", "ARES-L-GXGQ1H8A", "No line of its own: the capstone gathers the tested lessons."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "History: the 6 December v2 swapped three lines to test the extension Lessons 3, 8 and 9 (2a ii minerals, 4a iii no limit to the rate, 5a i palisade cells). On 14 December 2026 the teachers asked that the extended content not be tested (r2 BIO-N-11) and Mark decided: no test lines or CFUs on Lessons 3, 8 and 9, and no extension vocabulary (ATP, NADPH, thylakoid, stroma) in the test or CFUs. The lesson plans keep the content as optional extension.",
      "Against v1, the current v2 differs as follows. 2a ii and 4a iii are the v1 lines again (2a ii: it takes in ready-made food from the soil through its roots, False, M1; 4a iii: the light stage is where carbon dioxide is changed into sugar, False, M7). Keys 2a i T ii F iii F and 4a i T ii F iii F iv T.",
      "5a i (v1: chlorophyll is a raw material that is used up, like water, False, M8) is now 'chlorophyll traps light energy and is not used up when the plant makes food' (True, M8; Lesson 4). The v1 line clashed with Lesson 4, which lists chlorophyll among the four raw materials and then says it is not used up. Key 5a: i T, ii F, iii T.",
      "Q3 and line 4a iv keep their statements and keys, but name no extension words: 'stacks of flat membranes' and 'the fluid' replace thylakoids and stroma; 4a iv reads 'the dark stage uses substances made in the light stage to make sugar' (True, M7).",
      "Answer-key letters (1b to 6b) and the A to D spread are unchanged from v1."]),
     ("Code changes (nine codes plus SF)", [
      "No code added. Old M3 (mixing up parasite, saprophyte and symbiosis) was merged into M2, which now reads 'a green plant always makes all its own food, or the feeding modes are mixed up'. M3 is not used (the 6 December leaf-structure meaning went with line 5a i on 14 December). M1 and M4 have their v1 meaning.",
      "Because M2 absorbed old M3, v1 and v2 tallies for M2 and M3 are not comparable (1a ii, 1a iii, 1b A, 1b D, 1c B and 1c C were M3 in v1 and are M2 now). The other codes keep their v1 meaning."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Lessons 3, 8 and 9 are optional extension lessons and have no line. Lesson 1 covers only the shade half of the anchor."]),
     ("For the teacher to judge (v2)", [
      "Merging the feeding-mode mix-up into M2 means the tally can no longer tell 'green means self-feeding' apart from 'parasite or saprophyte confusion'. Is the combined code useful?",
      "Line 5a i (chlorophyll is not used up) overlaps with 2b D, 2c D, 5b B and 5c B (M8). Is the overlap acceptable?",
      "The 'carbon dioxide enters through the roots' idea (5a ii) is kept; 'carbon dioxide enters through the stomata' is not asked directly."]),
    ]
    append_sections(d, secs)
build("Biology_Plant_Nutrition_v1", "Biology_Plant_Nutrition_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log})
