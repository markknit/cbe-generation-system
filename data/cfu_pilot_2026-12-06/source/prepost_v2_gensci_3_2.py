#!/usr/bin/env python3
"""General_Science_Linear_Motion_v2 (module gensci_3_2, unit ARES-U-F59Y1QEG): General Science pre/post set, 30-minute paper,
18 circled lines + one written item (3 points) = 21 points. Engine: prepost_v2_gensci_engine.py. Batch 5 (P0 brief 20261213T164721Z-P1).
GS PHYSICS RULE SET (no calculator, no diagrams; scaling note EM_GS_PILOT_2026-12-11.md, Batch 5):
  1. Numbers work out by hand: one or two steps, whole numbers (20 ÷ 4, 10 × 5, ½ × 10 × 2²).
  2. Any value needed is printed: g = 10 m/s², and the equations v = u + at, s = ut + ½at², v² = u² + 2as are printed in Question 2's
     context. Speed = distance ÷ time and average velocity = displacement ÷ time are the tested ideas and are not printed.
  3. Any set-up a diagram would show is described in words and in a table (direction east or west, forward, up or down).
     No graph is printed; no item asks the learner to draw.
  4. Supplied data only: no experiment or drop is done during the test.
  5. Every signed quantity comes after a stated positive direction (east positive in Questions 1 and 2; Questions 3 and 4 ask for no signed quantity).
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v2_gensci_3_2.py"""
import sys, os, datetime
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v2_gensci_engine as G

LESSONS = [
    (1, "ARES-L-F5Q2ED0P", "How do distance and displacement differ?"),
    (2, "ARES-L-57PTGCW7", "What does a position-time graph show?"),
    (3, "ARES-L-NER43S2F", "Does negative acceleration always mean slowing?"),
    (4, "ARES-L-Z73S96Q0", "When is v=u+at valid?"),
    (5, "ARES-L-AEHY8KP5", "How is displacement calculated during acceleration?"),
    (6, "ARES-L-5EZ8XKHP", "What can an equation without time determine?"),
    (7, "ARES-L-2Z37ZKSC", "How can one trip need two models?"),
    (8, "ARES-L-9ZDX7G97", "What can a safe low-drop investigation establish?"),
    (9, "ARES-L-H54QJBKB", "How do equal-time positions support a gravity model?"),
    (10, "ARES-L-7V2Z0K5Y", "How are downward free-fall variables calculated?"),
    (11, "ARES-L-ZH0XQKES", "What is acceleration at the highest point?"),
    (12, "ARES-L-P8B0ZX7T", "How do motion models support safer decisions?"),
    (13, "ARES-L-X4HN7WS9", "Can motion evidence support an independent explanation?"),
]
CODES = [
    ("M1", "Distance and displacement are mixed up: the displacement is taken as the length of the path, or the direction is left off.",
     "Distance is the path length; displacement is the change in position, with a direction (L1).", "Distance taken as displacement"),
    ("M2", "Speed and velocity are mixed up: average velocity is found from the distance, the sign of a velocity is ignored, or a negative velocity is read as slowing down.",
     "Average velocity = displacement ÷ time; a negative velocity means motion in the negative direction (L1, L2).", "Velocity taken as speed"),
    ("M3", "A negative acceleration is thought always to mean slowing down, whatever the direction of motion.",
     "An object slows down only when its acceleration and velocity have opposite signs (L3).", "Negative acceleration means slowing"),
    ("M4", "An equation of motion is misused: a sign is lost, the wrong unknown is found, or a value is put in the wrong place.",
     "Choose the equation that holds the known values; substitute with signs and units (L4, L6).", "Equation misused"),
    ("M5", "Displacement during acceleration is found as if the speed stayed the same: the starting or final speed × the time.",
     "During steady acceleration, displacement = average velocity × time, or s = ut + ½at² (L5, L7).", "Speed taken as constant"),
    ("M6", "The highest point is misread: the acceleration is thought to be zero there, or the time to the top is taken as the whole flight time.",
     "At the top the velocity is zero but the acceleration is still g downward (L11).", "Zero velocity, zero acceleration"),
    ("M7", "Heavier objects are thought to fall faster, or a single low drop or one timing is taken as a measured value of g.",
     "Without air resistance all objects fall with the same acceleration g; g needs repeated, calibrated records (L8, L9, L10).", "Heavier falls faster"),
    ("M8", "Stopping distance is thought to rise in step with speed (double the speed, double the distance), or the thinking distance is left out.",
     "Braking distance grows with the square of the speed (v² = u² + 2as); stopping distance = thinking + braking (L6, L12).", "Stopping distance in step with speed"),
    ("SF", "Does not link the idea to the situation (a true or everyday idea that does not answer the question).", "The driving question and the final task (L1, L13).", "Does not link the idea to the situation"),
]
Q = [
    dict(num=1, title="A Walk in Thika", lessons="L1, L2",
         outcome="a) explain terms used in linear motion",
         context="Take east as positive. A worksheet in Thika gives this supplied record of a learner’s walk along a straight road (sample data).",
         table=(["Part of the walk", "Direction", "Distance", "Time taken"],
                [["Home to the shop", "east", "300 m", "250 s"], ["Shop to the kiosk", "west", "100 m", "150 s"]]),
         widths=[3000, 1900, 2000, 2738],
         parts=[dict(p="1a", kind="tf", stem="Decide whether each statement is True or False. About this walk…",
                     lines=[("The total distance walked is 400 m.", "T", "M1"),
                            ("The learner’s displacement from home is 400 m east.", "F", "M1"),
                            ("On the walk west the velocity is negative, so the learner was slowing down.", "F", "M2")]),
                dict(p="1b", kind="mcq", stem="What is the learner’s average velocity for the whole walk?",
                     opts=[("0.5 m/s east", None), ("1 m/s east, as 400 ÷ 400", "M2"),
                           ("200 m east", "M1"), ("0.5 m/s west, the last direction", "M2")]),
                dict(p="1c", kind="mcq", stem="Which reason BEST supports your answer to 1b?",
                     opts=[("Average velocity = total distance ÷ time: 400 ÷ 400.", "M2"),
                           ("Displacement is the total length of the path walked.", "M1"),
                           ("Thika has many busy shops and kiosks.", "SF"),
                           ("Average velocity = displacement ÷ time: 200 ÷ 400.", None)])]),
    dict(num=2, title="A Matatu and a Cyclist", lessons="L3, L4, L5, L6",
         outcome="b) calculate variables of motion using equations of linear motion with constant acceleration",
         context="Take east as positive. Use v = u + at, s = ut + ½at² or v² = u² + 2as. A textbook in Nyahururu gives two records (sample data, steady acceleration).",
         table=(["Record", "What it says"],
                [["Matatu", "Moving east at 20 m/s (u = +20 m/s). The driver brakes: a = −4 m/s² until it stops."],
                 ["Cyclist", "Moving west at 6 m/s (u = −6 m/s), with a = −2 m/s² for 3 s."]]),
         widths=[2000, 7638],
         parts=[dict(p="2a", kind="tf", stem="Decide whether each statement is True or False. About these records…",
                     lines=[("The matatu takes 5 s to stop.", "T", "M4"),
                            ("The cyclist’s acceleration is negative, so the cyclist is slowing down.", "F", "M3"),
                            ("After the 3 s, the cyclist is moving west at 12 m/s.", "T", "M3")]),
                dict(p="2b", kind="mcq", stem="How far does the matatu travel while it is braking to a stop?",
                     opts=[("100 m, as 20 × 5", "M5"), ("50 m", None),
                           ("200 m, as 20² ÷ 2", "M4"), ("150 m, adding ½ × 4 × 5²", "M4")]),
                dict(p="2c", kind="mcq", stem="Which reason BEST supports your answer to 2b?",
                     opts=[("It covers 20 m every second until it stops.", "M5"),
                           ("A negative acceleration always makes a vehicle slow down.", "M3"),
                           ("Matatus carry passengers between towns.", "SF"),
                           ("Its average velocity is 10 m/s for 5 s: 10 × 5.", None)])]),
    dict(num=3, title="Falling and Thrown Objects", lessons="L8, L9, L10, L11",
         outcome="c) investigate the effect of gravity on bodies under free fall (reading the records)",
         context="Use g = 10 m/s². Ignore air resistance. Learners in Embu read three supplied records (no object is dropped or thrown in class).",
         table=(["Record", "What it says"],
                [["Stone", "Dropped from rest from a bridge; it falls for 2 s before it reaches the water."],
                 ["Ball", "Thrown straight up at 20 m/s; it rises, stops for an instant at the top, then falls back."],
                 ["Two balls", "A 0.1 kg ball and a 1 kg ball of the same size are dropped together from the same low height."]]),
         widths=[2000, 7638],
         parts=[dict(p="3a", kind="tf", stem="Decide whether each statement is True or False. About these records…",
                     lines=[("At the top of its flight, the ball’s acceleration is zero.", "F", "M6"),
                            ("The 1 kg ball reaches the ground well before the 0.1 kg ball.", "F", "M7"),
                            ("The stone falls 20 m in the 2 s.", "T", "M5")]),
                dict(p="3b", kind="mcq", stem="How long does the thrown ball take to reach its highest point?",
                     opts=[("4 s, the time up and back down", "M6"), ("0.5 s, as 10 ÷ 20", "M4"),
                           ("2 s", None), ("200 s, as 20 × 10", "M4")]),
                dict(p="3c", kind="mcq", stem="Which reason BEST supports your answer to 3b?",
                     opts=[("Its velocity falls by 10 m/s each second, from 20 to 0.", None),
                           ("At the top the acceleration is zero, so it stays there.", "M6"),
                           ("Heavier balls always rise more slowly than light balls.", "M7"),
                           ("Balls are used in many games played at school.", "SF")])]),
    dict(num=4, title="Speed near a School", lessons="L6, L12",
         outcome="b) equations of motion; d) appreciate the significance of linear motion in real life (attitude, not scored)",
         context="A county in Machakos is choosing the speed limit outside a school. A road-safety card gives these stopping distances for the same car, driver and dry road (sample data; thinking time 1 s).",
         table=(["Speed", "Thinking distance", "Braking distance", "Total stopping distance"],
                [["10 m/s", "10 m", "10 m", "20 m"], ["20 m/s", "20 m", "40 m", "60 m"]]),
         widths=[1800, 2400, 2400, 3038],
         claims=[("Wafula", "Doubling the speed only doubles the stopping distance, so 20 m/s is safe enough outside the school."),
                 ("Achieng", "At 20 m/s the car needs 60 m to stop, three times the 20 m at 10 m/s, so a lower limit near the school is safer.")],
         parts=[dict(p="4a", kind="ad", stem="Do you Agree or Disagree with each learner?", lines=[("Wafula", "Disagree", "M8"), ("Achieng", "Agree", "M8")]),
                dict(p="4b", kind="mcq3", stem="Which claim do the facts in the table support BEST?",
                     opts=[("Wafula’s claim", "M8"), ("Achieng’s claim", None), ("Both claims equally", "M8")]),
                dict(p="4c", kind="w", stem="On your answer sheet: (i) Explain how the facts support the claim you chose. (ii) Name one more fact the county should find out before choosing, and say why.")]),
]
NOTES = {
    1: ("Whether learners tell distance from displacement and speed from velocity, and read a negative velocity as a direction (Lessons 1 and 2).",
        "Learners may take the displacement as the path length (M1), find the average velocity from the distance or read a negative velocity as slowing (M2). Option C in 1c is true but does not answer the question (SF).",
        "Lessons 1 and 2. Ask: “Where does the learner end up, compared with home? How long did the whole walk take?”"),
    2: ("Whether learners use an equation of motion with signs, know a negative acceleration does not always mean slowing, and find a displacement during braking (Lessons 3 to 6).",
        "Learners may think a negative acceleration always slows (M3), lose a sign or misplace a value (M4), or use 20 m/s for the whole 5 s (M5).",
        "Lessons 3 and 5. Ask: “Which way is the cyclist moving? Which way is the acceleration? What is the matatu’s speed halfway through braking?”"),
    3: ("Whether learners use g for a falling and a thrown object, know the acceleration at the top is still g, and know that mass does not change the fall (Lessons 8 to 11).",
        "Learners may think the acceleration is zero at the top or take the whole flight time (M6), think heavier balls fall faster (M7), or use the final speed for the whole fall (M5).",
        "Lessons 10 and 11. Ask: “What is the ball’s velocity 1 s after it is thrown? After 2 s? Is gravity still pulling at the top?”"),
    4: ("Whether learners use facts to judge two claims about speed and stopping distance (Lesson 12; KICD outcomes b and d).",
        "Learners may agree with Wafula because the thinking distance doubles (M8), or choose “both”. In 4c some name a fact without saying why it matters.",
        "Lesson 12. Ask: “How many times longer is 60 m than 20 m? Which part of the stopping distance grows fastest?”"),
}
W_RUBRIC = [
    ("1 point: uses the facts", "Quotes the table: at 10 m/s the car stops in 20 m; at 20 m/s it needs 60 m, three times as far; the braking distance goes from 10 m to 40 m, four times."),
    ("1 point: draws the conclusion", "Doubling the speed more than doubles the stopping distance, so Achieng is right and Wafula’s claim is wrong; a lower limit near the school is safer."),
    ("1 point: a further fact and why", "Names a fact and its reason, e.g. how far from the gate children cross (the car must stop within it), whether the road is often wet (braking distances grow), how many vehicles pass, or whether drivers keep to the limit."),
]


def extra():
    e = []
    if 300 + 100 != 400 or F(300 - 100, 250 + 150) != F(1, 2) or F(400, 400) != 1: e.append("1 walk")
    t = F(0 - 20, -4); s = 20 * t + F(1, 2) * (-4) * t * t
    if t != 5 or s != 50 or F(20 * 20, 2 * 4) != 50 or F(20 + 0, 2) * 5 != 50: e.append("2 matatu")
    if -6 + (-2) * 3 != -12: e.append("2 cyclist")
    if F(1, 2) * 10 * 2 * 2 != 20 or F(20, 10) != 2: e.append("3 stone / ball")
    if F(10 * 10, 2 * 5) != 10 or F(20 * 20, 2 * 5) != 40 or 10 + 10 != 20 or 20 + 40 != 60: e.append("4 stopping distances")
    return e


spec = dict(
    MODULE="gensci_3_2", UNIT_ID="ARES-U-F59Y1QEG", SS="3.2", TITLE="Linear Motion", FOLDER="SS3.2_Linear_Motion",
    OUT_NAME="General_Science_Linear_Motion_v2", PFX="General_Science_Linear_Motion_PrePost_",
    HDR="Grade 10 General Science · Linear Motion · Pre/Post Assessment v2 (pilot draft) · Unit ARES-U-F59Y1QEG",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13), EXTRA_VERIFY=extra,
    LESSONS=LESSONS, CODES=CODES, Q=Q, NOTES=NOTES, W_RUBRIC=W_RUBRIC,
    W_SHEET="4c (i) How do the facts support the claim you chose?  (ii) Name one more fact the county should find out before choosing, and say why.",
    W_NOTE="A learner who chose Wafula or “both” cannot earn the conclusion point, but can still earn the facts point (if the table is described correctly) and the further-fact point.",
    TG_POST="It does not replace the independent task in Lesson 13, which is the unit's summative task.",
    TG_NOT_TESTED=["Not tested on paper: plotting position-time and velocity-time graphs (Lessons 2 and 7), the approved low-drop investigation (Lesson 8, only if the school approves it) and the two-stage trip (Lesson 7). Assess these with the unit’s own records.",
                   "GS physics rule set (no calculator, no diagrams): every number works out by hand (200 ÷ 400, 20 ÷ 4, 10 × 5, ½ × 10 × 2²); g = 10 m/s² and the equations of motion are printed; every set-up is described in words and in a table, with a stated positive direction. Every record is supplied data; learners drop or throw nothing during the test."],
    TG_HOW_INTRO="Questions 1 to 3 follow three steps:",
    TG_ARG="Question 4 is an argument from data (Agree/Disagree, one choice from the facts, and one short written answer in two parts).",
    TG_ATTITUDE="Outcome d) (“appreciate the significance of linear motion and free fall in real life”) is an attitude. It is not scored, though Question 4 asks learners to weigh a speed limit.",
    TG_BELOW_EG="displacement is the path length; average velocity from distance; negative acceleration always slows; the matatu keeps 20 m/s while braking; acceleration is zero at the top; heavier balls fall faster; double the speed, double the stopping distance",
    BL_KICD="UNIT.learningOutcomes and UNIT.content in the data file (distance, displacement, speed, velocity, acceleration; equations of linear motion; free fall). The General Science design PDF is in CBE_Curriculums/Grade 10/STEM/; it was not re-read for this build.",
    BL_MODEL_EXTRA="The Core Physics sets do not include this sub-strand in the same form; no question was copied from any set.",
    BL_COVER=[
        ["a) explain terms used in linear motion", "L1 to L3", "Yes", "1a, 1b, 1c, 2a ii, 2a iii"],
        ["b) calculate variables of motion using equations of linear motion with constant acceleration", "L4 to L7", "Yes", "2a i, 2b, 2c, 4a, 4b, 4c"],
        ["c) investigate the effect of gravity on bodies under free fall", "L8 to L11", "Partly (reading records; investigating is not testable on paper)", "3a, 3b, 3c"],
        ["d) appreciate the significance of linear motion and free fall (attitude)", "L12", "Not scored (Question 4 asks for a judgement)", "4a, 4b, 4c"]],
    BL_PLAN=["Eight misconception codes (M1 to M8) and SF, each tied to a lesson (Teacher Guide Section 5). No calc code: each calculation is one or two hand steps, coded through the idea it tests.",
             "Four questions: 1 A Walk in Thika (a; distance, displacement, velocity), 2 A Matatu and a Cyclist (a, b; signs, v = u + at, braking displacement), 3 Falling and Thrown Objects (c; g, the top of the flight, mass), 4 Speed near a School (b, d; argument from data and the one written item)."],
    BL_PLACES="Every place and name is Kenyan (Thika, Nyahururu, Embu, Machakos). All distances, times, speeds and stopping distances are invented sample data with exact values. No graph is printed: every record is a table.",
    BL_PROBLEMS=["1. The lessons rely on companion cards GSLM1 to GSLM13 (Student Materials, Teacher Materials Key) that are not in generators/data; item wording was checked against the lesson text, the summary-table prompts and the Final Explanation only.",
                 "2. Graph plotting (Lessons 2 and 7) is not tested; rule 3 prints no graph and asks for no drawing.",
                 "3. Outcome c) (investigate) is only partly tested: Question 3 reads supplied records. The approved low-drop investigation in Lesson 8 is assessed by its own records.",
                 "4. Question 4’s braking distances use a = −5 m/s² (u² ÷ 10); the value is not printed because only the table is needed."],
    BL_TIME="Claude’s estimate is 22 to 28 minutes; the reading load (four tables, printed equations) is the risk. Teachers should take the paper and record the time.",
    BL_ASSUMPTIONS=["ASSUMPTION: the walk in Question 1 is along one straight road, so the displacement is 300 − 100 = 200 m east.",
                    "ASSUMPTION: every acceleration in Questions 2 and 3 is steady, and air resistance is ignored in Question 3 (Lesson 10).",
                    "ASSUMPTION: the two balls in Question 3 are the same size and dropped from a low height, so air resistance is small for both.",
                    "Exactly ONE written item (4c, 3 points): facts, conclusion, and a further fact with its reason (KICD outcomes b and d)."],
    BL_INVENTED="All records are invented sample data. Worked values: 400 m, 200 m east, 0.5 m/s east; 5 s and 50 m for the matatu; −12 m/s for the cyclist; 20 m for the stone; 2 s to the top for the ball; 20 m and 60 m stopping distances.",
    BL_JUDGE=["Size and time: 18 circled lines and 4c (21 points) in 30 minutes. Is the reading load right for General Science learners?",
              "Question 2 prints three equations. Is that the right support, or should learners recall v = u + at?",
              "2a iii (the cyclist speeds up with a negative acceleration): is this fair for General Science learners?",
              "Is a school speed limit a good context for Question 4?"],
    BL_COVER_NOTE="Lessons-covered map (coverage): reached Lessons 1 to 6 and 8 to 12 (Lesson 8 only through the two-ball record). NOT reached: the two-stage trip and its graph (Lesson 7) and Lesson 13 (the independent task, the unit's summative task).",
)

if __name__ == "__main__":
    G.run(spec)
