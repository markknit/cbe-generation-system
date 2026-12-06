#!/usr/bin/env python3
"""Build Biology_Plant_Gaseous_Exchange_and_Respiration_v2 from v1 by in-place text edits (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_2_3.py   (from repo root; venv for python-docx)"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
EDITS = {"QuestionBooklet": [
  ("iv.  Water hyacinth floating on Lake Victoria has most of its stomata on the underside, in the water.",
   "iv.  Water hyacinth floating on Lake Victoria has air-filled spaces in its leaves and stems, which help oxygen reach its roots under water."),
  ("iii.  The gas in the pockets is carbon dioxide.",
   "iii.  The hotter the water, the faster the yeast respires, so boiling water makes the dough rise fastest."),
  ("i.  The root cells are living cells and respire, like all other living cells.",
   "i.  Plant cells respire in the light as well as in the dark, so a maize plant respires both by day and by night."),
], "TeacherGuide": [
  ("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW"),
]}
def extra_guide(d):
    edit_key(d, "3a", 1, "i F   ii T   iii T   iv F", "i F   ii T   iii T   iv T")
    edit_key(d, "4a", 1, "i F   ii T   iii T", "i F   ii T   iii F")
    edit_key(d, "4a", 2, "i: M5   ii: M8   iii: M5", "i: M5   ii: M8   iii: M6")
    edit_row(d, "Question", "3  Mangrove", 1, "a) relate the structure of gaseous exchange sites in plants to their function (aquatic and terrestrial plants, as KICD asks); unit lesson 7: air-filled spaces of water plants (line 3a iv)")
    edit_row(d, "Question", "4  Mandazi", 1, "c) investigate aerobic and anaerobic respiration in living organisms; d) explain the economic importance of anaerobic respiration in nature; unit lesson 6: temperature and the rate of respiration (line 4a iii)")
    edit_row(d, "Question", "4  Mandazi", 2, "L4, L5, L6")
    edit_row(d, "Question", "5  The Flooded", 1, "c) investigate aerobic and anaerobic respiration in living organisms; e) appreciate the significance of gaseous exchange and respiration to plants (plants respire by day and night, line 5a i)")
    sub(d, "Whether learners link the structure of gas exchange sites to the plant's place: pneumatophores (mangrove, aquatic), lenticels (woody stems, terrestrial), stomata in a cactus and in water hyacinth.",
        "Whether learners link the structure of gas exchange sites to the plant's place: pneumatophores (mangrove, aquatic), lenticels (woody stems, terrestrial), stomata in a cactus, and the air-filled spaces that carry oxygen in a water hyacinth (line 3a iv, Lesson 7).")
    sub(d, "Learners may say a cactus has no stomata or that water hyacinth stomata are underneath (M9; the unit names both), or that only leaves exchange gases (M2).",
        "Learners may say a cactus has no stomata or that a water plant needs no air spaces (M9; the unit names the cactus error), or that only leaves exchange gases (M2).")
    sub(d, "Whether learners know that yeast makes carbon dioxide without needing oxygen, and that this anaerobic respiration is useful (mandazi, busaa, biogas).",
        "Whether learners know that yeast makes carbon dioxide without needing oxygen, that this anaerobic respiration is useful (mandazi, busaa, biogas), and that respiration speeds up with warmth only up to a point, after which it falls (line 4a iii, Lesson 6).")
    sub(d, "Learners may think the dough gas is oxygen or that yeast needs air to make it (M5), that anaerobic respiration gives a lot of energy (M6), or that fermentation is not real respiration (M8).",
        "Learners may think the dough gas is oxygen or that yeast needs air to make it (M5), that anaerobic respiration gives a lot of energy or that hotter always means faster (M6), or that fermentation is not real respiration (M8).")
    sub(d, "Lesson 4 (yeast and limewater, both tubes cloud) and Lesson 5 (gallery walk and balloon demonstration). Ask: 'Was oxygen present at each station? What gas filled the balloon?'",
        "Lesson 4 (yeast and limewater, both tubes cloud) and Lesson 5 (gallery walk and balloon demonstration). Ask: 'Was oxygen present at each station? What gas filled the balloon?' Lesson 6 (factors affecting respiration rate): return to the temperature results and ask: 'Did the rate keep rising as the water got hotter?'")
    sub(d, "Whether learners accept that plant roots respire, and that without oxygen they can only respire anaerobically, releasing much less energy.",
        "Whether learners accept that plant cells respire in the light as well as the dark (day and night, line 5a i, Lesson 8), and that without oxygen roots can only respire anaerobically, releasing much less energy.")
    sub(d, "Learners may think plants only photosynthesise (M7; the unit names this),",
        "Learners may think plants only photosynthesise, or respire only at night (M7; the unit names this),")
    # code table + tally
    edit_row(d, "Code", "M6", 1, "Anaerobic respiration releases as much energy as aerobic respiration, or more; or respiration keeps speeding up the hotter it gets, with no limit.", head1="What")
    edit_row(d, "Code", "M6", 2, "Comparison of aerobic and anaerobic respiration, energy released per glucose (L4, L5); temperature and the rate of respiration, with an optimum and then a fall (L6). The unit names 'more CO2 always means more energy'.", head1="What")
    edit_row(d, "Code", "M7", 1, "Plants only make food and do not respire, or roots do not respire, or plants respire only at night and not in the light; respiration is for animals.", head1="What")
    edit_row(d, "Code", "M7", 2, "Respiration happens in plant cells all the time, day and night (L4, L8). The unit names 'plants only photosynthesise, not respire'.", head1="What")
    edit_row(d, "Code", "M9", 1, "Plants of dry or wet places lack gas-exchange structures, or have them in the wrong place (a cactus has no stomata; a water plant needs no air spaces).", head1="What")
    edit_row(d, "Code", "M9", 2, "Adaptations in cactus, acacia, water hyacinth (air-filled spaces), sukuma wiki (L7). The unit names the cactus error.", head1="What")
    edit_row(d, "Code", "M6", 1, "Anaerobic respiration releases as much energy or more; respiration speeds up with no limit as it gets hotter", head1="Short")
    edit_row(d, "Code", "M7", 1, "Plants do not respire (only photosynthesise), or only at night", head1="Short")
    edit_row(d, "Code", "M9", 1, "Cactus has no stomata; water plant needs no air spaces", head1="Short")
def extra_log(d):
    sub(d, "Build Log: Plant Gaseous Exchange and Respiration Pre/Post Assessment (v1)", "Build Log: Plant Gaseous Exchange and Respiration Pre/Post Assessment (v2)")
    sub(d, "Nine misconception codes (M1 to M9) plus SF.",
        "Nine misconception codes (M1 to M9) plus SF. v2 code changes (no code added or renumbered, so v1 and v2 tallies stay comparable): M6 widened from 'anaerobic releases as much energy or more' to also cover 'respiration keeps speeding up the hotter it gets' (L6); M7 widened from 'plants do not respire' to also cover 'plants respire only at night' (L8); M9 now reads 'a water plant needs no air spaces' in place of 'water hyacinth stomata are underneath' (L7).")
    add_para_after(d, "Six questions:",
        "v2 changes (three lines swapped; the count stays 31 lines and 34 points): 3a iv (was: water hyacinth has most stomata on the underside, in the water, False, M9) is now 'water hyacinth has air-filled spaces ... which help oxygen reach its roots under water' (True; a wrong answer is M9; Lesson 7). The key for 3a is now i F, ii T, iii T, iv T. 4a iii (was: the gas in the pockets is carbon dioxide, True, M5) is now 'the hotter the water, the faster the yeast respires, so boiling water makes the dough rise fastest' (False; a wrong answer is M6; Lesson 6). The key for 4a is now i F, ii T, iii F. The carbon dioxide idea stays in 4b B, 4c C and Q6, which carry M5 (now 8 options). 5a i (was: the root cells are living cells and respire, True, M7) is now 'plant cells respire in the light as well as in the dark, so a maize plant respires both by day and by night' (True; a wrong answer is M7; Lesson 8). The idea that roots respire stays in 3c B and 5c A. Lesson coverage in v2 (by lessonId): L1 ARES-L-975DX380 Q1; L2 ARES-L-PNJYFW16 Q1, Q3; L3 ARES-L-VBAQXVTK Q2; L4 ARES-L-GTX6XQ7N Q4, Q5, Q6; L5 ARES-L-F3QENQNT Q4, Q5; L6 ARES-L-RY6XBBZY line 4a iii (new); L7 ARES-L-CTET7HMA lines 3a i and 3a iv; L8 ARES-L-KYQB1CE9 line 5a i (new); L9 to L11 (ARES-L-DA39QMZG, ARES-L-4MVEX0MG, ARES-L-R3SRED8M) are a practical project, assessed by observation, with Q4 to Q6 as the paper link; L12 ARES-L-PAE04BH9 is the capstone (SF). Every lesson with paper-testable content now has at least one coded line. Not tested after v2: sunken stomata, thick cuticle and reduced leaf area (L7, only the cactus line 3a i touches them), and the effect of sugar and oxygen on rate (L6, only temperature is tested).")
    sub(d, "Beyond KICD: not tested. See Section 4.", "Beyond KICD: temperature only, in words, in line 4a iii (v2); glucose, oxygen, enzymes and denaturation not tested. The lesson plan teaches it (Mark: lesson plans are the reference).")
    sub(d, "Not tested as such (photosynthesis is not in the 2.3 content). The idea that plants respire is tested in Q3c and Q5.",
        "Line 5a i (v2) tests that plants respire by day and night. Net gas exchange in light and dark and the photosynthesis arrows are not tested (photosynthesis is not in the 2.3 content). That plants respire is also tested in Q3c and Q5.")
    sub(d, "The test therefore does not use Lesson 6 content and does not test the practical.",
        "The v1 test did not use Lesson 6 content. v2 tests only one idea from it, in words (line 4a iii: respiration does not keep speeding up as the water gets hotter), and still does not test the practical or the bubble-count method.")
    sub(d, "Q3a statements i and iv are false because of the unit's named errors (L7). Statement iv says 'underside, in the water'; the unit says water hyacinth stomata are on the upper surface, which faces the air.",
        "Q3a statement i is false because of the unit's named error (L7: the cactus has stomata). In v1, statement iv said 'underside, in the water' (the unit says water hyacinth stomata are on the upper surface, which faces the air); v2 replaces it with the air-filled spaces of water plants (L7), a True statement.")
    sub(d, "Rate-of-respiration factors, ATP numbers, stages of respiration and lactic acid are not tested.", "Rate-of-respiration factors other than temperature (see line 4a iii, v2), ATP numbers, stages of respiration and lactic acid are not tested.")
    sub(d, "Done. 31 circled lines; one written item", "Done (v2 unchanged). 31 circled lines; one written item")
    add_para_after(d, "•  Time check:",
        "•  v2: Lines 3a iv, 4a iii and 5a i are new. Is 'air-filled spaces' (aerenchyma, named only in the unit) fair to test in words, and is dropping the hyacinth stomata-underside line acceptable? Is 4a iii (boiling water makes dough rise fastest) fair when Lesson 6's data came from a bubble-count investigation that the unit itself calls unreliable? Is 5a i, 'plant cells respire by day and night', worded plainly enough for learners who met it only in Lesson 8? Lesson 6 is tested by one temperature line only; does the SoW owner want sugar and oxygen tested as well, which would need a second line and a decision about the 31-line limit?")
    sub(d, "Lesson 6 has no question at all because it is beyond KICD and has an unrealistic plan. Does the SoW owner want it revised before the test is used?",
        "Lesson 6 now has one temperature line (4a iii, v2) although it is beyond KICD and its plan is unrealistic (Section 4). Does the SoW owner want the lesson revised before the test is used?")
build("Biology_Plant_Gaseous_Exchange_and_Respiration_v1", "Biology_Plant_Gaseous_Exchange_and_Respiration_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log})
