#!/usr/bin/env python3
"""Build Physics_Energy_Work_Power_and_Machines_v2 (module phys_1_4, unit ARES-U-HRG76MSH) from v1 by in-place text edits.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_1_4.py   (from repo root; needs python-docx from venv)"""
import sys, json
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *

SRC = "Physics_Energy_Work_Power_and_Machines_v1"
DST = "Physics_Energy_Work_Power_and_Machines_v2"
STEM_OLD = "At a garage in Nakuru, a mechanic pumps the handle of a hydraulic jack. The small piston moves down and the large piston lifts one corner of a matatu. Beside the jack, a bicycle stands on a stand. Its pedal gear has 44 teeth and its rear sprocket has 11 teeth. A chain joins them."
STEM_NEW = STEM_OLD + " Next door, the belt of a posho mill joins a small pulley on the motor to a larger pulley on the grinding wheel."
EDITS = {
 "QuestionBooklet": [
  (STEM_OLD, STEM_NEW),
  ("iii.  The jack gives out more energy than the mechanic puts in.",
   "iii.  The larger pulley of the posho mill turns more slowly than the small pulley on the motor."),
 ],
 "TeacherGuide": [
  ("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW"),
  ("c) describe applications of simple machines in making work easier (gears, hydraulic lift)",
   "c) describe applications of simple machines in making work easier (gears, hydraulic lift, pulley belt)"),
  ("Whether learners can use the teeth of two gears to say which turns faster and how many times (44 ÷ 11 = 4), and know that a hydraulic jack gives a larger force on a smaller movement and gives out no more energy than is put in.",
   "Whether learners can use the teeth of two gears to say which turns faster and how many times (44 ÷ 11 = 4), know that a hydraulic jack gives a larger force on a smaller movement, and know that on a pulley belt the larger pulley turns more slowly than the small one."),
  ("Learners turn the gear ratio round, or say the gear with more teeth turns faster (M7). Some think the large piston moves further, or that the jack gives out more energy than it takes in (M7, M3).",
   "Learners turn the gear ratio round, or say the gear with more teeth turns faster (M7). Some think the large piston moves further, or that the larger pulley of a belt turns faster (M7). Some think a machine such as a gear gives more force and more speed together (M3, line 6c D)."),
  ("Lesson 9 (bicycle gears: 48 and 16 teeth, the wheel turns 3 times; the syringe model of the hydraulic lift, where the large piston moves a shorter distance; the sentence on why a hydraulic lift cannot give out more energy than is put in).",
   "Lesson 9 (bicycle gears: 48 and 16 teeth, the wheel turns 3 times; the syringe model of the hydraulic lift, where the large piston moves a shorter distance; the belt of the posho mill, where the larger driven pulley turns more slowly)."),
  ("i F   ii T   iii F", "i F   ii T   iii T"),   # 6a (5a is 'i T ii F iii F', 3a 'i T ii F iii T': only 6a has this exact string)
  ("i: M7   ii: M7   iii: M3", "i: M7   ii: M7   iii: M7"),
  ("i: M3   ii: M6   iii: M6", "i: M3   ii: M6   iii: M3"),
  ("Gears and the hydraulic lift: takes the ratio the wrong way round (more teeth turns faster; the large piston moves further), or thinks nothing changes.",
   "Gears, the hydraulic lift and the pulley belt: takes the ratio the wrong way round (more teeth turns faster; the large piston moves further; the larger pulley turns faster), or thinks nothing changes."),
  ("Gears and the hydraulic lift (L9).", "Gears, the hydraulic lift and the pulley belt (L9)."),
  ("Gear and hydraulic lift ratios the wrong way round", "Gear, hydraulic lift and pulley belt ratios the wrong way round"),
 ],
}
SUBS_TG = [
 ("Question 6: 44 ÷ 11 = 4 turns of the sprocket for one turn of the pedal gear.",
  "Question 6: 44 ÷ 11 = 4 turns of the sprocket for one turn of the pedal gear; on the belt the larger driven pulley turns more slowly than the small motor pulley (no numbers)."),
 ("Many learners think a smaller effort means less work (M3)", "Many learners think a smaller effort means less work, or disagree that the work put in is not less (M3)"),
]
def extra_guide(d):
    for o, n in SUBS_TG:
        try: sub(d, o, n)
        except SystemExit as e: print("note:", e)
def extra_buildlog(d):
    sub(d, "Build Log: Energy, Work, Power and Machines Pre/Post Assessment (v1)", "Build Log: Energy, Work, Power and Machines Pre/Post Assessment (v2)")
    sub(d, "Seven misconception codes (M1 to M7) plus SF and calc.", "Seven misconception codes (M1 to M7) plus SF and calc, as in v1 (v1 and v2 code numbering may differ in other units' sets; here M1 to M7 keep their v1 numbers and meanings, and M7 now also covers the pulley belt).")
    sub(d, "Q6 puts a hydraulic jack and a bicycle in one stem (both are in Lesson 9's garage and workshop). Lines 6a i and 6a iii test the jack; 6a ii, 6b and 6c test gears.",
        "Q6 puts a hydraulic jack, a bicycle and a posho mill belt in one stem (all are in Lesson 9's garage and workshop). Line 6a i tests the jack; 6a ii, 6b and 6c test gears; 6a iii (v2) tests the pulley belt.")
    sub(d, "Pulley, wheel and axle, pulley belt and screw not tested (line limit).", "Pulley, wheel and axle and screw not tested (line limit); the pulley belt is tested by one line in v2 (6a iii).")
    sub(d, "Partly: lever, inclined plane, gears, hydraulic lift. Pulleys, wheel and axle, pulley belt, screw: NOT tested (line limit).", "Partly: lever, inclined plane, gears, hydraulic lift, pulley belt (v2, one line). Pulleys, wheel and axle, screw: NOT tested (line limit).")
    sub(d, "Pulleys, wheel and axle, the pulley belt and the screw are not tested at all, and neither is the energy in a motor vehicle (Lesson 9). A second form could cover them.",
        "Pulleys, wheel and axle and the screw are not tested at all, and neither is the energy in a motor vehicle (Lesson 9). A second form could cover them. v2 added the pulley belt (6a iii) in place of the jack-energy line; is a one-line belt item enough?")
    add_para_after(d, "Exactly one argument item (Q7, Pattern B)",
        "v2 changes (two lines changed and one code corrected; the count stays 31 lines and 34 points). v1 was re-checked line by line against the current lessons in generators/data/phys_1_4_data.js (schemaVersion 1.2.0): every v1 line tests something L1 to L10 teach and KICD lists, and every wrong option already carried exactly one code, so nothing was removed for being out of scope. (1) 6a iii (was: the jack gives out more energy than the mechanic puts in, M3; L9) is now 'the larger pulley of the posho mill turns more slowly than the small pulley on the motor' (True; a wrong answer is M7; L9: 'a larger driven pulley turns more slowly'). Reason: the pulley belt is a KICD content item and a Lesson 9 machine that v1 did not test; 'no energy from a machine' is still tested by 1b A, 5a iii, 5b B and 5c A. The Q6 stem gains one sentence about the posho mill belt (no numbers). The 6a answers change from i F ii T iii F to i F ii T iii T. (2) 7a iii: the wrong answer 'Disagree' with Mwende was coded M6 (machine distances); it now carries M3, because a learner who rejects 'the work done is not less' thinks the longer ramp saves work, which is what M3 says. The question text is unchanged. No other code was changed; M1 to M7 keep their v1 numbers and meanings (v1 and v2 numbering may differ for sets where codes were merged or added).")
    add_para_after(d, "v2 changes (two lines changed",
        "SF in v2: nine distractors still carry SF (1b D, 2b B, 2c A, 2c D, 3b B, 3c C, 5b C, 6b B, 6b C). None of them matches one of M1 to M7 cleanly, so they were not re-coded; the guide allows SF. Not re-checked against lessons because unchanged: Q1 to Q5 and Q7 text. Not tested (unchanged from v1): pulleys, wheel and axle, the screw, treadmill/elevator/escalator/excavator applications and energy transformations in a motor vehicle (L9); KE calculations; conservation-of-energy speed calculations (L4).")
    add_para_after(d, "v2 changes (two lines changed",
        "Numbers: v2 adds no invented number or data set. The v1 invented numbers (Section 6) are unchanged and were re-worked again by hand: 20 x 10 x 1.5 / 6 = 50 W; 330 / 110 = 3, 40 / 10 = 4, 110 x 0.40 = 44 J, 330 x 0.10 = 33 J, 33 / 44 = 75%; 44 / 11 = 4 turns; 200 x 2 = 400 J, 150 x 3 = 450 J, 110 x 5 = 550 J against 300 J useful work. Unit consistency checked against the lessons: L2, L3, L4 (1210 J, 390 J), L5, L6, L7, L8, L10 (MA 1.6/2.5/3.2, VR 2/4/4, efficiency 80/62.5/80%) all agree with their stated values. Unit notes carried over from v1: sub-strand numbered 1.4 in the repo but 1.6 in KICD and in the unit text; the unit has 10 lessons while KICD gives 20; Lesson 7 and Lesson 10 purpose texts place MA/VR/efficiency in Lesson 8 although efficiency is first calculated in Lesson 10.")
EXTRAS = {"TeacherGuide": extra_guide, "BuildLog": extra_buildlog}
if __name__ == "__main__":
    build(SRC, DST, EDITS, EXTRAS)
