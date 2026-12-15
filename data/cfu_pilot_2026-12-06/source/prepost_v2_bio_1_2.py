#!/usr/bin/env python3
"""Build Biology_Chemicals_of_Life_v2 (bio_1_2) from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_1_2.py   (from repo root; venv for python-docx)
Three lines swapped (1a iii, 2a iv, 4a iii); 31 lines and 34 points unchanged. Old M3 merged into M4; M3 reused for digestion / fate of glucose; M2 widened."""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
import prepost_v2_phys_3_4 as P
from prepost_v2_phys_3_4 import append_sections, footers, code_cell
_of = P._find
P._find = lambda d, start: _of(d, "No other number or data set was invented" if start.startswith("Pretest and posttest") else start)  # this log has no unbulleted paragraph with that start
MOD = "bio_1_2"
EDITS = {"QuestionBooklet": [
  ("1a  Decide whether each statement is True or False. About the ugali tests…", "1a  Decide whether each statement is True or False. About ugali…"),
  ("iii.  Starch is made of many glucose units joined together.",
   "iii.  After a meal of ugali, the glucose in the blood rises and then falls, because cells use the glucose and the liver and muscles store the extra."),
  ("iv.  Lipids, such as the oil in groundnuts, are made of amino acids.",
   "iv.  When a piece of mandazi is burned and turns black, the black part is carbon, so the food contains carbon."),
  ("4a  Decide whether each statement is True or False. About the fresh potato…", "4a  Decide whether each statement is True or False. About enzymes and the fresh potato…"),
  ("iii.  Enzymes work only in the stomach and gut, not inside other living cells.",
   "iii.  In the mouth, an enzyme in saliva starts to break down the starch in ugali into sugar."),
], "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")]}
def extra_guide(d):
    # r3 #3 (Priority 2 teacher questions, Accept, 2026-12-14): Q3 stays as written; say why it is fair where the iodine alternative was used.
    sub(d, "The composition of vitamins and minerals is not asked.",
        "The composition of vitamins and minerals is not asked. The question explains the DCPIP method itself (juice added drop by drop until the blue colour disappears), so it stays fair where the class used the iodine-and-starch alternative in Lesson 5.", 1)
    edit_key(d, "1a", 2, "i: M1   ii: M1   iii: M1", "i: M1   ii: M1   iii: M3")
    edit_key(d, "2a", 1, "i F   ii T   iii T   iv F", "i F   ii T   iii T   iv T")
    edit_key(d, "2a", 2, "i: M2   ii: M2   iii: M4   iv: M4", "i: M2   ii: M2   iii: M4   iv: M2")
    edit_key(d, "2b", 2, "A: M3   B: M4   C: M4", "A: M4   B: M4   C: M4")
    edit_key(d, "2c", 2, "B: M2   C: M3   D: SF", "B: M2   C: M4   D: SF")
    edit_key(d, "4a", 1, "i T   ii F   iii F", "i T   ii F   iii T")
    edit_key(d, "4a", 2, "i: M6   ii: M6   iii: M8", "i: M6   ii: M6   iii: M3")
    # code table and tally sheet
    code_cell(d, "what", "M2", "or more drops means more vitamin C).", "more drops means more vitamin C, or the black char of burnt food does not show carbon).")
    code_cell(d, "where", "M2", "(L3, L4, L5).", "(L3, L4, L5); the burn test and element cards (L2).")
    code_cell(d, "tally", "M2", "Mixes up what a food test shows or how to read it", "Mixes up what a food test shows or how to read it; burnt food shows carbon")
    code_cell(d, "what", "M3", "One food or nutrient is enough: ugali gives everything, or energy is all that food is for.",
              "Digestion and the fate of glucose: starch goes into the blood whole without being digested, or glucose that leaves the blood is simply lost, not used or stored.")
    code_cell(d, "where", "M3", "Roles of carbohydrates, proteins and lipids; why beans, milk and groundnuts still matter (L4).",
              "Saliva digests starch to sugar (L6); the blood glucose graph rises and then falls (L1); glucose is absorbed, used in respiration and stored in the liver and muscles (L9).")
    code_cell(d, "tally", "M3", "One food or nutrient is enough", "Starch not digested, or glucose lost")
    code_cell(d, "what", "M4", "iron has no job).", "iron has no job), or one food or nutrient is enough (ugali gives everything, or energy is all that food is for).")
    code_cell(d, "where", "M4", "water and mineral salts (L6).", "water and mineral salts (L6); why beans, milk and groundnuts still matter (L4).")
    code_cell(d, "tally", "M4", "Wrong job or wrong make-up for a nutrient", "Wrong job or wrong make-up for a nutrient; one food is enough")
    # question table
    edit_row(d, "Question", "1  Ugali", 1, "a) describe the composition, properties and functions of the chemicals of life (carbohydrates); b) investigate the presence of carbohydrates in food substances; unit lessons 1 and 9: what happens to glucose after a meal (line 1a iii, beyond the KICD list)")
    edit_row(d, "Question", "1  Ugali", 2, "L1, L3, L9")
    edit_row(d, "Question", "2  Beans", 1, "a) composition and functions of proteins and lipids; b) investigate the presence of proteins and lipids in food substances; unit lesson 2: burnt food chars because it contains carbon (line 2a iv, beyond the KICD list)")
    edit_row(d, "Question", "2  Beans", 2, "L2, L4")
    edit_row(d, "Question", "4  The Potato", 1, "c) investigate the presence of enzymes in living tissues (catalase); content: enzymes (meaning); unit lesson 6: saliva starts to digest starch (line 4a iii)")
    edit_row(d, "Question", "4  The Potato", 2, "L6, L7")
    # question notes
    sub(d, "and link them to starch being many glucose units joined together. The question does not ask how starch is digested; that is not in KICD for this sub-strand.",
        "and link them to starch being many glucose units joined together (lines 1b and 1c). Line 1a iii (v2) checks that learners know the glucose in the blood after a meal of ugali is used by the cells and stored, not lost (Lessons 1 and 9); that is in the unit, beyond the KICD list.")
    sub(d, "Others mix up which reagent finds which chemical (M2).", "Others mix up which reagent finds which chemical (M2). Some think glucose that leaves the blood is simply lost (M3).")
    sub(d, "Which did ugali give?", "Which did ugali give? For line 1a iii, return to Lesson 9 (the role-play of glucose absorption, use in respiration and storage) and the falling part of the Lesson 1 graph.")
    sub(d, "and what proteins and lipids are made of (amino acids; fatty acids and glycerol). Chemical structure is not asked.",
        "and what proteins and lipids are made of (amino acids; fatty acids and glycerol), and that food that chars black when burned contains carbon (line 2a iv, Lesson 2). Chemical structure is not asked.")
    sub(d, "may think ugali alone is enough (M3), or may swap the jobs or the make-up of the nutrients (M4).",
        "may not link the black char of burnt food to carbon (M2), may think ugali alone is enough (M4), or may swap the jobs or the make-up of the nutrients (M4).")
    sub(d, "What did the beans give with biuret?", "What did the beans give with biuret? Lesson 2 (burn test and element cards): what is the black part of burnt food?")
    sub(d, "and an enzyme is a biological catalyst that is not used up.", "and an enzyme is a biological catalyst that is not used up. Line 4a iii (v2) checks that saliva holds an enzyme that starts to break starch down into sugar (Lesson 6).")
    sub(d, "or that enzymes work only in the gut and the foam is steam or wetness (M8;", "that enzymes work only in the gut and the foam is steam or wetness (M8), or that starch goes into the blood without being digested (M3, line 4a iii;")
    sub(d, "Ask: 'What did the boiled potato and the sand tell us? Did the same potato foam again?'", "Ask: 'What did the boiled potato and the sand tell us? Did the same potato foam again?' For line 4a iii, Lesson 6: what did saliva do to the starch?")
    sub(d, "Items test only ideas that are in the KICD design and were taught in a named lesson. Some things the unit teaches go further than KICD (for example elements and compounds, organic and inorganic compounds, cell respiration and glycogen). They are not tested.",
        "Items test ideas that were taught in a named lesson; the lesson plans decide what is tested. Most are in the KICD design. Three lines go a little further, as the unit teaches them: what happens to glucose after a meal (line 1a iii, Lessons 1 and 9), the burn test showing carbon (line 2a iv, Lesson 2) and saliva starting to digest starch (line 4a iii, Lesson 6). The rest of what the unit teaches beyond KICD is taught but not tested here (the 28 to 32 line limit leaves no room): organic and inorganic compounds, the respiration equation, glycogen and insulin, and calculations from the blood glucose graph.")
def extra_log(d):
    footers(d)
    sub(d, "Build Log: Chemicals of Life Pre/Post Assessment (v1)", "Build Log: Chemicals of Life Pre/Post Assessment (v2)")
    sub(d, "Built by Claude (P1), 5 December 2026", "Built by Claude (P1), 5 December 2026; v2 edit 6 December 2026")
    edit_row(d, "KICD item", "Beyond KICD: elements", 3, "Beyond KICD: only the burn test showing carbon is tested (line 2a iv, v2; Lesson 2). Organic and inorganic compounds are not tested.", "Beyond KICD: not tested.")
    edit_row(d, "KICD item", "Beyond KICD: absorption", 3, "Beyond KICD, but tested in words by line 1a iii (v2; Lessons 1 and 9): the glucose rises, cells use it and the liver and muscles store the extra. The respiration equation, glycogen and insulin are not tested.", "Beyond KICD: not tested.")
    sub(d, "the KICD content has no blood glucose item.", "the KICD content has no blood glucose item. v2: the rise and fall is tested in words (line 1a iii, Lesson 1); no reading or calculation from the graph.")
    sub(d, "Enzyme meaning is tested through catalase (Q4).", "Enzyme meaning is tested through catalase (Q4). v2: line 4a iii tests that an enzyme in saliva starts to break starch down (Lesson 6); maltose and the definition of digestion are not tested.")
    sub(d, "Nine misconception codes (M1 to M9) plus SF. They are listed", "Nine misconception codes (M1 to M9) plus SF (v2: old M3 merged into M4 and M3 reused; M2 widened; see Section 12). They are listed")
    sub(d, "salivary amylase and maltose (L6). None of it is tested.", "salivary amylase and maltose (L6). v2 tests three small pieces of it in words (the fate of glucose, L1 and L9; the burn test showing carbon, L2; saliva starting to digest starch, L6); the rest is not tested.")
    sub(d, "but ask only KICD ideas (carbohydrates, proteins, lipids, vitamin C, minerals, water).", "but ask KICD ideas (carbohydrates, proteins, lipids, vitamin C, minerals, water) and, in v2, three lesson-plan ideas (Section 11).")
    sub(d, "No question uses the blood glucose graph, because absorption, respiration and glycogen are beyond KICD.", "No question reads the blood glucose graph. v2 line 1a iii asks in words what happens to glucose after a meal (a lesson-plan idea beyond the KICD list); respiration and glycogen are still not tested by name.")
    sub(d, "Elements, organic and inorganic compounds, respiration, glycogen and the composition of enzymes, vitamins and mineral salts are not tested.", "Exceptions in v2 (lesson plans decide): lines 1a iii, 2a iv and 4a iii, see Section 11. Organic and inorganic compounds, the respiration equation, glycogen and the composition of enzymes, vitamins and mineral salts are not tested.")
    cov = [
     ("1", "ARES-L-7ZV45D2C", "Q1 1a iii (v2: blood glucose rises then falls as cells use it and the liver and muscles store the extra; M3). Graph reading and the percentage calculations are not tested."),
     ("2", "ARES-L-BWRA2FA0", "Q2 2a iv (v2: burnt food turns black because it contains carbon; M2). Organic and inorganic compounds are not tested."),
     ("3", "ARES-L-AZFRNF7S", "Q1 1a i, 1a ii, 1b, 1c (iodine, Benedict's, starch as a chain of glucose units; M1, M2)."),
     ("4", "ARES-L-TNRYQ8RX", "Q2 2a i to 2a iii, 2b, 2c (biuret, grease spot, growth and repair, what lipids are made of; M2, M4)."),
     ("5", "ARES-L-59Q5HG9J", "Q3 3a i, 3a ii, 3b, 3c (DCPIP drops, heat, vitamins and energy; M5, M2)."),
     ("6", "ARES-L-1H3M7V0T", "Q3 3a iii and 3a iv (water, iron; M4), Q4 4a iii (v2: saliva enzyme starts to break starch into sugar; M3), Q4 4c (enzyme as catalyst; M6) and Q5 (temperature; M7)."),
     ("7", "ARES-L-NJ1HPYRH", "Q4 4a i, 4a ii, 4b, 4c (catalase, boiling, enzyme not used up; M6, M7, M8)."),
     ("8", "ARES-L-KE7KMJKZ", "Q5 (temperature, pH; M7, M9) and Q6 (substrate strength; M9). Enzyme amount only in Q6 claim iii."),
     ("9", "ARES-L-89GBBHJA", "Q1 1a iii (v2: glucose is used by cells and stored, not lost; M3). Absorption, the respiration equation, glycogen and the Final Explanation are not tested."),
    ]
    secs = [
     ("v2 changes (from v1; 31 lines and 34 points unchanged)", [
      "Built on the CURRENT 9 lessons, cited by permanent lessonId. Three lines were swapped; nothing was added. The 1a and 4a stems were reworded to fit ('About ugali…'; 'About enzymes and the fresh potato…').",
      "1a iii (was: starch is made of many glucose units joined together, true, M1) is now 'after a meal of ugali, the glucose in the blood rises and then falls, because cells use the glucose and the liver and muscles store the extra' (true; M3; Lessons 1 and 9, ARES-L-7ZV45D2C and ARES-L-89GBBHJA). Starch as a chain of glucose units is still tested by 1b B and 1c D; M1 keeps 1a i, 1a ii, 1b A and 1c A.",
      "2a iv (was: lipids are made of amino acids, false, M4) is now 'when a piece of mandazi is burned and turns black, the black part is carbon, so the food contains carbon' (true; M2; Lesson 2, ARES-L-BWRA2FA0). What lipids are made of is still tested by 2b C. The key for 2a is now i F, ii T, iii T, iv T.",
      "4a iii (was: enzymes work only in the stomach and gut, false, M8) is now 'in the mouth, an enzyme in saliva starts to break down the starch in ugali into sugar' (true; M3; Lesson 6, ARES-L-1H3M7V0T). M8 keeps 4b B and 4c C. The key for 4a is now i T, ii F, iii T.",
      "Answer-key letters (1b to 6b) and the A to D spread are unchanged. Lines 2b A and 2c C (were M3) are now M4."]),
     ("Code changes (nine codes plus SF)", [
      "No code added. Old M3 ('one food or nutrient is enough') was merged into M4, which now reads 'wrong job or wrong make-up for a nutrient, or one food or nutrient is enough'. The freed code M3 now means 'digestion and the fate of glucose: starch goes into the blood whole without being digested, or glucose that leaves the blood is lost' (lines 1a iii and 4a iii). M2 was widened to include the burn test (line 2a iv).",
      "Because M3 changed meaning and M4 absorbed old M3, v1 and v2 tallies for M3 and M4 are not comparable. Do not compare a v1 pretest with a v2 posttest on those two codes; M1, M2 (apart from line 2a iv), M5, M6, M7, M8 and M9 keep their v1 meaning, and M8 now has only two items (4b B, 4c C)."]),
     ("Lesson coverage in v2 (by permanent lessonId)", [("TABLE", cov),
      "Weakest links: Lessons 1, 2 and 9 each rest on one line (1a iii serves both L1 and L9). Their other ideas are not tested: graph reading, organic and inorganic compounds, absorption, the respiration equation, glycogen. Lesson 8 enzyme amount is touched only by Q6 claim iii."]),
     ("For the teacher to judge (v2)", [
      "Lines 1a iii, 2a iv and 4a iii test lesson-plan ideas that are not on the KICD list (the lesson plans decide what is tested, so they were added). Does the teacher want them kept, or the old KICD-only lines back?",
      "Is 1a iii (one line for both Lessons 1 and 9) enough for the central idea of the unit's driving question, or should a Final Explanation task carry it?",
      "2a now has three True statements out of four. Is that acceptable for the pretest guessing pattern?",
      "Merging old M3 into M4 lost the separate 'ugali is enough' tally. Is one combined 'wrong job or one food is enough' code useful to the teacher?",
      "Lesson 2 organic and inorganic compounds, and the 'packaging labels' KICD experience, are still not tested."]),
    ]
    append_sections(d, secs)
build("Biology_Chemicals_of_Life_v1", "Biology_Chemicals_of_Life_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log})
