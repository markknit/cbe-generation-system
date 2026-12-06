#!/usr/bin/env python3
"""Build Biology_Plant_Nutrition_v2 (bio_2_1) from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_2_1.py   (from repo root; venv for python-docx)
Three lines swapped (2a ii, 4a iii, 5a i); 31 lines and 34 points unchanged. Old M3 merged into M2; M3 reused for leaf structure; M4 widened (limiting factor); M1 widened (minerals)."""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
import prepost_v2_phys_3_4 as P
from prepost_v2_phys_3_4 import append_sections, footers, code_cell
_of = P._find
P._find = lambda d, start: _of(d, "No other number or data set was invented" if start.startswith("Pretest and posttest") else start)
EDITS = {"QuestionBooklet": [
  ("ii.  It takes in ready-made food from the soil through its roots.",
   "ii.  Its roots take in minerals such as nitrogen and magnesium; the plant needs them to grow, but they are not its food."),
  ("iii.  The light stage is where carbon dioxide is changed into sugar.",
   "iii.  If the torch is moved closer and closer, the weed keeps making more and more bubbles, with no limit."),
  ("5a  Decide whether each statement is True or False.", "5a  Decide whether each statement is True or False. About photosynthesis in the leaf…"),
  ("i.  Chlorophyll is a raw material that is used up, like water.",
   "i.  The palisade cells near the top of a leaf hold many chloroplasts, so they catch a lot of light."),
], "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")]}
def extra_guide(d):
    # answer key
    edit_key(d, "1a", 2, "i: M2   ii: M3   iii: M3   iv: M2", "i: M2   ii: M2   iii: M2   iv: M2")
    edit_key(d, "1b", 2, "A: M3   C: M2   D: M3", "A: M2   C: M2   D: M2")
    edit_key(d, "1c", 2, "A: M2   B: M3   C: M3", "A: M2   B: M2   C: M2")
    edit_key(d, "2a", 1, "i T   ii F   iii F", "i T   ii T   iii F")
    edit_key(d, "4a", 2, "i: M5   ii: M6   iii: M7   iv: M7", "i: M5   ii: M6   iii: M4   iv: M7")
    edit_key(d, "5a", 1, "i F   ii F   iii T", "i T   ii F   iii T")
    edit_key(d, "5a", 2, "i: M8   ii: M1   iii: M8", "i: M3   ii: M1   iii: M8")
    # code table and tally sheet
    code_cell(d, "what", "M1", "carbon dioxide comes in through the roots).", "carbon dioxide comes in through the roots; or the minerals the roots take in, such as nitrogen and magnesium, are food rather than building materials the plant needs).")
    code_cell(d, "where", "M1", "Plants make their own food; minerals are building materials (L1, L4, L9).", "Plants make their own food; minerals taken in as ions are needed for growth and for chlorophyll, but are not food (L1, L4, L9).")
    code_cell(d, "what", "M2", "A plant with green leaves always makes all of its own food, or a plant that attaches to a host or catches insects cannot also be green.",
              "A plant with green leaves always makes all of its own food, or a plant that attaches to a host or catches insects cannot also be green; or the feeding modes are mixed up: parasite, saprophyte and symbiosis (who is harmed, who is dead, who gains).")
    code_cell(d, "where", "M2", "The unit names this error.", "The unit names this error. Comparison table of the modes; 'Is the other organism alive or dead?' (L2).")
    code_cell(d, "tally", "M2", "Green plants never take food from elsewhere", "Green plants never take food from elsewhere; feeding modes mixed up")
    code_cell(d, "what", "M3", "Mixes up the feeding modes: parasite, saprophyte and symbiosis (who is harmed, who is dead, who gains).",
              "Leaf structure: the parts of a leaf have no special job in photosynthesis (for example, the palisade cells have no more chloroplasts than other cells), so the leaf is the same all through.")
    code_cell(d, "where", "M3", "Comparison table of the modes; 'Is the other organism alive or dead?' (L2).", "Leaf cross-section: palisade cells, stomata, guard cells, vascular bundles fit photosynthesis (L3).")
    code_cell(d, "tally", "M3", "Mixes up parasite, saprophyte and symbiosis", "Leaf parts have no job in photosynthesis")
    code_cell(d, "what", "M4", "light energy is not the issue.", "light energy is not the issue; or more light (or heat) always gives more food, with no limit.")
    code_cell(d, "where", "M4", "(L1, L4, L6, L7).", "(L1, L4, L6, L7); the rate levels off, because one factor limits it (L8).")
    code_cell(d, "tally", "M4", "Shade is cold; heat not light is the energy", "Shade is cold; heat not light is the energy; no limit to the rate")
    # question table
    edit_row(d, "Question", "2  Sukuma", 1, "a) describe types of nutrition in plants (autotrophic); c) the process of photosynthesis: light energy is needed to make food; unit lesson 9: minerals are taken in by the roots and needed for growth, but are not food (line 2a ii, beyond the KICD list)")
    edit_row(d, "Question", "2  Sukuma", 2, "L1, L4, L6, L7, L9")
    edit_row(d, "Question", "4  Bubbles", 1, "c) illustrate the light and dark stages of photosynthesis in plants; unit lesson 8: more light does not give more bubbles without limit (line 4a iii, beyond the KICD list)")
    edit_row(d, "Question", "4  Bubbles", 2, "L6, L7, L8")
    edit_row(d, "Question", "5  The Equation", 1, "c) illustrate the light and dark stages of photosynthesis (equations); unit lesson 3: the palisade cells hold many chloroplasts (line 5a i, beyond the KICD list)")
    edit_row(d, "Question", "5  The Equation", 2, "L3, L4")
    # question notes
    sub(d, "or mix up parasite, saprophyte and symbiosis (M3).", "or mix up parasite, saprophyte and symbiosis (also M2: v2 merged the old M3 into M2).")
    sub(d, "Soil, manure and water are the same, so the cause is the light.", "Soil, manure and water are the same, so the cause is the light. Line 2a ii (v2) checks that the minerals the roots take in are needed for growth but are not the plant's food (Lesson 9).")
    sub(d, "Where does its food come from?'", "Where does its food come from?' For line 2a ii, Lesson 9 (what the soil gives the plant).")
    sub(d, "as in the Elodea data card.", "as in the Elodea data card. Line 4a iii (v2) checks that more light does not give more bubbles without limit: the rate levels off (Lesson 8).")
    sub(d, "Some say heat from the torch splits the water (M4).", "Some say heat from the torch splits the water, or that more light always gives more bubbles with no limit (M4).")
    sub(d, "and Lesson 7 (ATP and NADPH come before the sugar step; the dark stage does not use light directly).", "and Lesson 7 (ATP and NADPH come before the sugar step; the dark stage does not use light directly). For line 4a iii, Lesson 8 (the graphs level off: githeri analogy).")
    sub(d, "are not raw materials that are used up (Lesson 4).", "are not raw materials that are used up (Lesson 4). Line 5a i (v2) checks the leaf's structure for photosynthesis: the palisade cells hold many chloroplasts near the light (Lesson 3).")
    sub(d, "Learners may say chlorophyll is used up (M8), run the equation backwards (M8), or think the plant builds its food from soil minerals or takes in carbon dioxide through the roots (M1).",
        "Learners may say chlorophyll is used up (M8), run the equation backwards (M8), think the plant builds its food from soil minerals or takes in carbon dioxide through the roots (M1), or think the parts of a leaf have no special job (M3, line 5a i).")
    sub(d, "Items test only ideas that are in the KICD design and were taught in a named lesson. Some things the unit teaches go further than KICD (for example the structure of the leaf, what limits the rate of photosynthesis, the parts of the light stage such as the photosystems, and mineral nutrition). They are not tested.",
        "Items test ideas that were taught in a named lesson; the lesson plans decide what is tested. Most are in the KICD design. Three lines go a little further, as the unit teaches them: the palisade cells of the leaf (line 5a i, Lesson 3), the limit to the rate of photosynthesis (line 4a iii, Lesson 8) and minerals needed for growth but not food (line 2a ii, Lesson 9). The rest of what the unit teaches beyond KICD is taught but not tested here (the 28 to 32 line limit leaves no room): the other leaf layers, stomata and vascular bundles, the rate graphs and the githeri analogy, deficiency signs of each mineral, and the parts of the light stage such as the photosystems.")
def extra_log(d):
    footers(d)
    sub(d, "Build Log: Plant Nutrition Pre/Post Assessment (v1)", "Build Log: Plant Nutrition Pre/Post Assessment (v2)")
    sub(d, "Built by Claude (P1), 5 December 2026", "Built by Claude (P1), 5 December 2026; v2 edit 6 December 2026")
    edit_row(d, "KICD item", "Beyond KICD: leaf structure", 3, "Beyond KICD: only the palisade cells holding many chloroplasts are tested (line 5a i, v2; Lesson 3). Water loss and transport belong to 2.2 Transport.", "Beyond KICD: not tested. (Water loss and transport belong to 2.2 Transport.)")
    edit_row(d, "KICD item", "Beyond KICD: factors", 3, "Beyond KICD: only 'more light does not give more bubbles without limit' is tested, in words (line 4a iii, v2; Lesson 8). The graphs, the other factors and the githeri analogy are not tested.", "Beyond KICD: not tested.")
    edit_row(d, "KICD item", "Beyond KICD: mineral", 3, "Beyond KICD: line 2a ii (v2; Lesson 9) tests that minerals are taken in and needed for growth but are not food; 'minerals are food' (M1) is also a wrong idea in 3b C and 5b C. Deficiency signs by mineral are not tested.", "Beyond KICD: not tested (only M1, 'minerals are food', is used as a wrong idea).")
    sub(d, "Nine misconception codes (M1 to M9) plus SF. They are listed", "Nine misconception codes (M1 to M9) plus SF (v2: old M3 merged into M2 and M3 reused for leaf structure; M4 and M1 widened; see Section 12). They are listed")
    sub(d, "None of this is tested. Lessons 3, 8 and 9 (80 + 80 + 40 = 200 of the 560 minutes) therefore have no question.", "v2 tests one idea from each of Lessons 3, 8 and 9 in words (lines 5a i, 4a iii and 2a ii); the rest of them is not tested.")
    sub(d, "Leaf structure, rate factors, minerals and the detail of the light stage are not tested.", "Exceptions in v2 (lesson plans decide): lines 2a ii, 4a iii and 5a i, see Section 11. The other leaf layers, the rate graphs, deficiency signs and the detail of the light stage are not tested.")
    sub(d, "Lessons 3, 8 and 9 have no question because they go beyond KICD. Does the SoW owner want them kept, or the KICD list extended?", "Lessons 3, 8 and 9 go beyond KICD. v2 gives each one line (5a i, 4a iii, 2a ii). Does the SoW owner want them kept, or the KICD list extended?")
    cov = [
     ("1", "ARES-L-B5HGAXZ7", "Q2 2a i, 2b, 2c (shade means less light energy, so less food; autotroph; M1, M4, M8). Midday wilting is 2.2 content and is not tested."),
     ("2", "ARES-L-ZQ5E94H4", "Q1 (parasite, saprophyte, symbiosis, sundew, green parasite; M2)."),
     ("3", "ARES-L-T796XDM9", "Q5 5a i (v2: the palisade cells near the top of a leaf hold many chloroplasts; M3). Epidermis, stomata, guard cells and vascular bundles are not tested."),
     ("4", "ARES-L-RD4WFXSZ", "Q5 5a ii, 5a iii, 5b, 5c (raw materials and the equation; M1, M8) and Q6 (light and chlorophyll; M9)."),
     ("5", "ARES-L-X34WRQ6V", "Q6 (starch test on a leaf: green and lit; M9)."),
     ("6", "ARES-L-7AQ2JXX5", "Q3 3a i, 3a ii, 3b, 3c (thylakoids, chlorophyll; M7, M6, M1) and Q4 4a i, 4b, 4c (water split, oxygen; M5, M6)."),
     ("7", "ARES-L-3D47R89Z", "Q3 3a iii (sugar made in the stroma; M7) and Q4 4a ii, 4a iv (dark stage by day, uses ATP and NADPH; M6, M7)."),
     ("8", "ARES-L-R85VGDGA", "Q4 4a iii (v2: more light does not give more bubbles without limit; M4). The graphs, CO2 and temperature factors and the githeri analogy are not tested."),
     ("9", "ARES-L-MTW7ZE2K", "Q2 2a ii (v2: minerals taken in by the roots are needed for growth but are not food; M1), and 3b C, 5b C as wrong options (minerals as food; M1). Deficiency signs by mineral are not tested."),
     ("10", "ARES-L-GXGQ1H8A", "No line of its own: the capstone gathers Lessons 1 to 9, all of which are now tested."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "Built on the CURRENT 10 lessons, cited by permanent lessonId. Three lines were swapped; nothing was added. The 5a stem now reads 'About photosynthesis in the leaf…'.",
      "2a ii (was: the sukuma wiki takes in ready-made food from the soil through its roots, false, M1) is now 'its roots take in minerals such as nitrogen and magnesium; the plant needs them to grow, but they are not its food' (true; M1; Lesson 9, ARES-L-MTW7ZE2K). The soil-is-not-food idea is still tested by 2b B, 2c B and 3b C. The key for 2a is now i T, ii T, iii F.",
      "4a iii (was: the light stage is where carbon dioxide is changed into sugar, false, M7) is now 'if the torch is moved closer and closer, the weed keeps making more and more bubbles, with no limit' (false; M4; Lesson 8, ARES-L-R85VGDGA). The stage mix-up is still tested by 3a i to iii, 3b A, 3c A, 4a iv and 4c B (M7 keeps 7 items). The key for 4a is unchanged: i T, ii F, iii F, iv T.",
      "5a i (was: chlorophyll is a raw material that is used up, like water, false, M8) is now 'the palisade cells near the top of a leaf hold many chloroplasts, so they catch a lot of light' (true; M3; Lesson 3, ARES-L-T796XDM9). Chlorophyll-not-used-up is still tested by 5b B, 5c B, 2b D and 2c D (M8). The key for 5a is now i T, ii F, iii T.",
      "Answer-key letters (1b to 6b) and the A to D spread are unchanged."]),
     ("Code changes (nine codes plus SF)", [
      "No code added. Old M3 (mixing up parasite, saprophyte and symbiosis) was merged into M2, which now reads 'a green plant always makes all its own food, or the feeding modes are mixed up'. The freed code M3 now means 'leaf structure: the parts of a leaf have no special job' (line 5a i, one item). M4 was widened to include 'more light or heat always gives more food, with no limit' (line 4a iii), and M1 to include 'the minerals the roots take in are food' (line 2a ii).",
      "Because M3 changed meaning and M2 absorbed old M3, v1 and v2 tallies for M2 and M3 are not comparable (1a ii, 1a iii, 1b A, 1b D, 1c B and 1c C were M3 in v1 and are M2 now). M1, M4 to M9 keep their v1 meaning (M4 and M1 are wider, not different)."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Weakest links: Lessons 3, 8 and 9 each rest on one line, and M3 has only one item (5a i), so a class tally of M3 is thin evidence. Lesson 1 covers only the shade half of the anchor."]),
     ("For the teacher to judge (v2)", [
      "Lines 2a ii, 4a iii and 5a i test lesson-plan ideas that are not on the KICD list (leaf structure, limiting factors, minerals). The lesson plans decide what is tested, so they were added in place of KICD-only duplicates. Does the SoW owner want to keep them?",
      "Line 5a i tests only the palisade cells of Lesson 3's longer list (stomata, guard cells, vascular bundles, spongy layer). Is one line enough, or should Lesson 3 carry more weight?",
      "Merging the feeding-mode mix-up into M2 means the tally can no longer tell 'green means self-feeding' apart from 'parasite or saprophyte confusion'. Is the combined code useful?",
      "2a now has two True statements and one False. Is that acceptable for the pretest guessing pattern?",
      "The 'carbon dioxide enters through the roots' idea (5a ii) is kept; 'carbon dioxide enters through the stomata' is not asked directly."]),
    ]
    append_sections(d, secs)
build("Biology_Plant_Nutrition_v1", "Biology_Plant_Nutrition_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log})
