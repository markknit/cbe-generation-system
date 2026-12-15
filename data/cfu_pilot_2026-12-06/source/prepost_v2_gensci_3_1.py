#!/usr/bin/env python3
"""General_Science_Turning_Effect_of_Force_v2 (module gensci_3_1, unit ARES-U-9TQCRW8B): General Science pre/post set, 30-minute paper,
18 circled lines + one written item (3 points) = 21 points. Engine: prepost_v2_gensci_engine.py. Batch 5 (P0 brief 20261213T164721Z-P1).
GS PHYSICS RULE SET (no calculator, no diagrams; scaling note EM_GS_PILOT_2026-12-11.md, Batch 5):
  1. Numbers work out by hand: one or two steps, whole numbers or simple decimals; cm convert exactly to m.
  2. Any value needed is printed in the question. Moment = force × perpendicular distance is the tested idea and is not printed.
  3. Any set-up a diagram would show is described in words and in a table (position from the pivot, side, size and direction of
     each force). No graph is printed; no item asks the learner to draw.
  4. Supplied data only: no experiment or apparatus is used during the test.
  5. A turning sense is asked only where the stem says which way each force acts and on which side of the pivot.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v2_gensci_3_1.py"""
import sys, os, datetime
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v2_gensci_engine as G

LESSONS = [
    (1, "ARES-L-MWKCC36C", "Which distance gives a moment?"),
    (2, "ARES-L-HNZKW9K4", "How do units and unknown forces connect?"),
    (3, "ARES-L-1DMMVHN5", "How do force direction and position set turning sense?"),
    (4, "ARES-L-CC8C0631", "What conditions balance an ideal bar?"),
    (5, "ARES-L-KZ3W0W4X", "Can an actual metre rule demonstrate the principle?"),
    (6, "ARES-L-2WGSGX69", "How should a small balance mismatch be interpreted?"),
    (7, "ARES-L-D9D4H9TA", "Why can equal opposite forces still turn a body?"),
    (8, "ARES-L-1HZQ0CN7", "When are anti-parallel forces not a couple?"),
    (9, "ARES-L-ZW7P6Z9E", "How can a turning model support a practical choice?"),
    (10, "ARES-L-C8EX6T2A", "Where are moments used around the school?"),
    (11, "ARES-L-XSS1DG6E", "Which moment claims withstand an audit?"),
    (12, "ARES-L-VERE0E5S", "Can turning-effect evidence support an independent explanation?"),
]
CODES = [
    ("M1", "A moment is misread: the force alone is taken as the moment, a distance that is not the perpendicular distance is used, a force whose line passes through the pivot is thought to have a moment, or a bar's own weight is placed at the pivot or an end instead of its middle.",
     "Moment = force × perpendicular distance from the pivot; a force through the pivot has zero moment (L1).", "Moment misread"),
    ("M2", "Units are wrong: centimetres are used as metres, the conversion is left out, or a moment is given in N or N/m instead of N m.",
     "Distances in metres and moments in newton metres (N m) (L2).", "Units wrong"),
    ("M3", "The turning sense is taken from the force direction alone (every downward force turns the same way), without the side of the pivot.",
     "Turning sense depends on the force direction and which side of the pivot it acts (L3).", "Turning sense from direction alone"),
    ("M4", "Balance is misread: equal forces (or equal distances) are thought to balance a bar, forces are added instead of moments, a bigger force is thought always to give a bigger moment, or a balanced bar is thought to have zero moments.",
     "A bar balances when the clockwise moments equal the anticlockwise moments about any point (L4).", "Equal forces balance"),
    ("M5", "The support force is forgotten or wrong: the reaction is left out, or taken as only one of the weights.",
     "In equilibrium the upward support force equals the total downward force (L4).", "Support force forgotten"),
    ("M6", "A measured trial is misjudged: a small mismatch is taken to disprove the principle, or one reading is taken as exact proof of balance.",
     "Real readings carry small uncertainties; compare the mismatch with the reading limits and repeat (L5, L6).", "Small mismatch misjudged"),
    ("M7", "Equal and opposite forces are thought never to turn a body, because the resultant force is zero.",
     "A couple has zero resultant force but a turning effect: one force × the perpendicular distance between the lines (L7).", "Zero resultant, no turning"),
    ("M8", "A couple is misread: any two anti-parallel forces are called a couple, or a couple's moment is taken from one force and half the gap.",
     "A couple needs equal, opposite, parallel forces on different lines; its moment is F × separation (L7, L8).", "Couple misread"),
    ("M9", "A practical choice is wrong: a force near the hinge or a short handle is thought to turn as easily, or a longer arm is thought to need more force.",
     "A longer perpendicular distance gives the same moment with a smaller force (L9, L10).", "Arm length ignored"),
    ("SF", "Does not link the idea to the situation (a true or everyday idea that does not answer the question).", "The driving question and the final task (L1, L12).", "Does not link the idea to the situation"),
]
Q = [
    dict(num=1, title="Forces on a Metre Rule", lessons="L1, L2, L3",
         outcome="a) determine moments of a force at a point",
         context="A worksheet in Nakuru gives this supplied record (the class did not do this). A light metre rule is pivoted at its centre O. Three forces act on it, as in the table.",
         table=(["Force", "Size", "Direction", "Where it acts"],
                [["P", "4 N", "down", "0.3 m to the left of O"], ["Q", "6 N", "down", "0.2 m to the right of O"], ["R", "10 N", "up", "at O (its line passes through O)"]]),
         widths=[1400, 1600, 1800, 4838],
         parts=[dict(p="1a", kind="tf", stem="Decide whether each statement is True or False. About these forces…",
                     lines=[("Force R has no moment about O, because its line passes through O.", "T", "M1"),
                            ("Q has the bigger moment about O, because it is the bigger force.", "F", "M4"),
                            ("P and Q both act downward, so they turn the rule the same way.", "F", "M3")]),
                dict(p="1b", kind="mcq", stem="What is the moment of force P about O?",
                     opts=[("120 N m", "M2"), ("1.2 N m", None), ("4 N m, the force alone", "M1"), ("0 N m, as the rule balances", "M4")]),
                dict(p="1c", kind="mcq", stem="Which reason BEST supports your answer to 1b?",
                     opts=[("Moment = force × perpendicular distance: 4 × 0.3.", None),
                           ("A bigger force always gives a bigger moment.", "M4"),
                           ("The distance must stay in centimetres, so 4 × 30.", "M2"),
                           ("Metre rules are usually made of wood.", "SF")])]),
    dict(num=2, title="A Balanced Plank", lessons="L4, L5, L6",
         outcome="a) determine moments of a force at a point (the principle of moments)",
         context="A textbook in Kisii gives these sample data. A light plank rests on a support at its centre. Two children sit on it and it balances. A separate supplied trial with a metre rule is also given.",
         table=(["Record", "What it says"],
                [["Child X", "300 N, sitting 2 m to the left of the support"], ["Child Y", "Unknown weight, sitting 1.5 m to the right of the support"],
                 ["Metre-rule trial (supplied)", "Anticlockwise moments 0.60 N m, clockwise moments 0.58 N m"]]),
         widths=[3000, 6638],
         parts=[dict(p="2a", kind="tf", stem="Decide whether each statement is True or False. About these records…",
                     lines=[("Child Y weighs 400 N.", "T", "M4"),
                            ("The support pushes up with only 300 N, the weight of one child.", "F", "M5"),
                            ("The metre-rule trial proves that the principle of moments is wrong.", "F", "M6")]),
                dict(p="2b", kind="mcq", stem="Which ONE BEST explains why the plank balances?",
                     opts=[("The two children have the same weight", "M4"),
                           ("The support pushes up harder than both weights together", "M5"),
                           ("The heavier child sits further from the support", "M4"),
                           ("The clockwise and anticlockwise moments are equal", None)]),
                dict(p="2c", kind="mcq", stem="Which reason BEST supports your answer to 2b?",
                     opts=[("Equal forces on the two sides always balance a plank.", "M4"),
                           ("Each side’s moment is 600 N m: 300 × 2 and 400 × 1.5.", None),
                           ("A small mismatch in a reading means the rule is wrong.", "M6"),
                           ("Children enjoy playing on see-saws at school.", "SF")])]),
    dict(num=3, title="Pairs of Forces", lessons="L7, L8, L9",
         outcome="b) calculate the moments of anti-parallel forces",
         context="Learners in Kitui read three supplied cases. Each force acts at right angles to the object.",
         table=(["Case", "Forces"],
                [["A: a steering wheel, centre C", "20 N up at 0.2 m to the left of C; 20 N down at 0.2 m to the right of C (0.4 m apart)"],
                 ["B: a beam, pivot O", "30 N up at 0.5 m to the left of O; 10 N down at 0.5 m to the right of O"],
                 ["C: a door, hinge H", "A 40 N push at the handle, 0.8 m from the hinge"]]),
         widths=[3000, 6638],
         parts=[dict(p="3a", kind="tf", stem="Decide whether each statement is True or False. About these cases…",
                     lines=[("In case A the resultant force is zero, so the wheel does not turn.", "F", "M7"),
                            ("The two forces in case B form a couple.", "F", "M8"),
                            ("Pushing the door in case C near its hinge needs a bigger force for the same turning effect.", "T", "M9")]),
                dict(p="3b", kind="mcq", stem="What is the turning effect (moment) of the pair of forces in case A?",
                     opts=[("0 N m, as the forces cancel", "M7"), ("4 N m, from one force × 0.2 m", "M8"),
                           ("40 N, adding the two forces", "M1"), ("8 N m", None)]),
                dict(p="3c", kind="mcq", stem="Which reason BEST supports your answer to 3b?",
                     opts=[("Equal and opposite forces cancel, so nothing turns.", "M7"),
                           ("A couple’s moment is one force times half the gap.", "M8"),
                           ("Both forces turn it the same way: 20 × 0.4.", None),
                           ("Steering wheels are found in cars and buses.", "SF")])]),
    dict(num=4, title="Choosing a Spanner", lessons="L9, L10, L11",
         outcome="c) apply the turning effect of force in real-life situations; d) appreciate its importance (attitude, not scored)",
         context="A learner in Eldoret must loosen a wheel nut. The nut needs a moment of 60 N m. The learner can push with at most 200 N. Each push is at the end of the spanner, at right angles to it (sample data).",
         table=(["Spanner", "Distance from the nut to where the hand pushes", "Force needed"],
                [["A", "0.2 m", "300 N"], ["B", "0.4 m", "150 N"]]),
         widths=[1800, 5000, 2838],
         claims=[("Kamau", "Spanner A is better: a short spanner is easier to control, and the force needed is the same with either."),
                 ("Njeri", "Spanner B is better: it needs 150 N, which the learner can give, but A needs 300 N, which is too much.")],
         parts=[dict(p="4a", kind="ad", stem="Do you Agree or Disagree with each learner?", lines=[("Kamau", "Disagree", "M9"), ("Njeri", "Agree", "M9")]),
                dict(p="4b", kind="mcq3", stem="Which claim do the facts in the table support BEST?",
                     opts=[("Njeri’s claim", None), ("Kamau’s claim", "M9"), ("Both claims equally", "M9")]),
                dict(p="4c", kind="w", stem="On your answer sheet: (i) Explain how the facts support the claim you chose. (ii) Name one more fact the learner should check before choosing, and say why.")]),
]
NOTES = {
    1: ("Whether learners find a moment from force × perpendicular distance in metres, know a force through the pivot has no moment, and use the side of the pivot for the turning sense (Lessons 1 to 3).",
        "Learners may give the force alone or a moment for R (M1), use 30 cm as 30 (M2), think a bigger force always has a bigger moment or that balance means zero moments (M4), or think two downward forces always turn the same way (M3). Option D in 1c is true but does not answer the question (SF).",
        "Lessons 1 to 3. Ask: “How far is P from O, in metres? Which way would P alone turn the rule? Which way would Q alone?”"),
    2: ("Whether learners use the principle of moments to find an unknown weight, include the support force, and judge a small mismatch in a measured trial (Lessons 4 to 6).",
        "Learners may think equal weights or equal distances balance (M4), take the support force as one weight (M5), or take the 0.02 N m mismatch as disproof (M6).",
        "Lessons 4 and 6. Ask: “What moment does child X make? What force at 1.5 m makes the same? What holds both children up? How close can a metre-rule reading be?”"),
    3: ("Whether learners see that a couple turns a body although the resultant force is zero, tell a couple from other anti-parallel forces, and use arm length in a practical choice (Lessons 7 to 9).",
        "Learners may think zero resultant means no turning (M7), call any anti-parallel pair a couple or use half the gap (M8), add the forces (M1), or think pushing near the hinge is as easy (M9).",
        "Lessons 7 and 8. Ask: “Which way does each force turn the wheel? Are the two forces in case B equal? Where on a door do you push?”"),
    4: ("Whether learners use facts to judge two claims: the longer spanner gives the needed moment with a force the learner can give (Lessons 9 to 11; KICD outcomes c and d).",
        "Learners may agree with Kamau because short tools feel easier (M9), or choose “both”. In 4c some name a fact without saying why it matters.",
        "Lesson 9 (door and wrench forces). Ask: “What force does each spanner need for 60 N m? Can the learner push 300 N?”"),
}
W_RUBRIC = [
    ("1 point: uses the facts", "Quotes the table: A needs 300 N, more than the 200 N the learner can give; B needs 150 N, which the learner can give (60 ÷ 0.4 = 150)."),
    ("1 point: draws the conclusion", "A longer distance from the nut gives the same moment with a smaller force, so Njeri is right; Kamau’s claim that the force is the same is wrong."),
    ("1 point: a further fact and why", "Names a fact and its reason, e.g. whether the push stays at right angles to the spanner (a slanted push has a shorter perpendicular distance), whether spanner B fits the nut or the space, or whether the nut is rusted (it may need more than 60 N m)."),
]


def extra():
    e = []
    if F(4) * F(3, 10) != F(6, 5) or F(6) * F(2, 10) != F(6, 5): e.append("1 moments P, Q")
    if F(300 * 2) / F(3, 2) != 400 or 300 + 400 != 700: e.append("2 child Y / support")
    if F(20) * F(4, 10) != 8 or F(20) * F(2, 10) != 4 or 30 == 10: e.append("3 couple")
    if F(60) / F(2, 10) != 300 or F(60) / F(4, 10) != 150 or not (150 <= 200 < 300): e.append("4 spanner forces")
    return e


spec = dict(
    MODULE="gensci_3_1", UNIT_ID="ARES-U-9TQCRW8B", SS="3.1", TITLE="Turning Effect of Force", FOLDER="SS3.1_Turning_Effect_of_Force",
    OUT_NAME="General_Science_Turning_Effect_of_Force_v2", PFX="General_Science_Turning_Effect_of_Force_PrePost_",
    HDR="Grade 10 General Science · Turning Effect of Force · Pre/Post Assessment v2 (pilot draft) · Unit ARES-U-9TQCRW8B",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13), EXTRA_VERIFY=extra,
    LESSONS=LESSONS, CODES=CODES, Q=Q, NOTES=NOTES, W_RUBRIC=W_RUBRIC,
    W_SHEET="4c (i) How do the facts support the claim you chose?  (ii) Name one more fact the learner should check before choosing, and say why.",
    W_NOTE="A learner who chose Kamau or “both” cannot earn the conclusion point, but can still earn the facts point (if the table is described correctly) and the further-fact point.",
    TG_POST="It does not replace the independent task in Lesson 12, which is the unit's summative task.",
    TG_NOT_TESTED=["Not tested on paper: balancing an actual metre rule (Lesson 5, only if the school approves it), drawing force lines and perpendicular distances (Lessons 1 and 3) and the school-route observation (Lesson 10). Assess these with the unit’s own records.",
                   "GS physics rule set (no calculator, no diagrams): every set-up is described in words and in a table; every number works out by hand (4 × 0.3, 600 ÷ 1.5, 20 × 0.4, 60 ÷ 0.4). Every record is supplied data; learners do no experiment during the test."],
    TG_HOW_INTRO="Questions 1 to 3 follow three steps:",
    TG_ARG="Question 4 is an argument from data (Agree/Disagree, one choice from the facts, and one short written answer in two parts).",
    TG_ATTITUDE="Outcome d) (“appreciate the importance of the turning effect of force in everyday life”) is an attitude. It is not scored, though Question 4 asks learners to weigh a practical choice.",
    TG_BELOW_EG="the force alone is the moment; 30 cm used as 30; every downward force turns the same way; equal forces balance; the support holds one child; equal and opposite forces cannot turn; a short spanner is as easy",
    BL_KICD="UNIT.learningOutcomes and UNIT.content in the data file (moment of a force, principle of moments, anti-parallel forces and couples, applications). The General Science design PDF is in CBE_Curriculums/Grade 10/STEM/; it was not re-read for this build.",
    BL_MODEL_EXTRA="The Core Physics sets do not include this sub-strand in the same form; no question was copied from any set.",
    BL_COVER=[
        ["a) determine moments of a force at a point", "L1 to L6", "Yes", "1a, 1b, 1c, 2a, 2b, 2c"],
        ["b) calculate the moments of anti-parallel forces", "L7, L8", "Yes", "3a i, 3a ii, 3b, 3c"],
        ["c) apply the turning effect of force in real-life situations", "L9 to L11", "Yes", "3a iii, 4a, 4b, 4c"],
        ["d) appreciate the importance of the turning effect of force (attitude)", "L9, L10", "Not scored (Question 4 asks for a judgement)", "4a, 4b, 4c"]],
    BL_PLAN=["Nine misconception codes (M1 to M9) and SF, each tied to a lesson (Teacher Guide Section 5). No calc code: each calculation is one hand step, coded through the idea it tests.",
             "Four questions: 1 Forces on a Metre Rule (a; moment, units, turning sense), 2 A Balanced Plank (a; principle of moments, support force, a measured mismatch), 3 Pairs of Forces (b, c; couple against other anti-parallel pairs, the door), 4 Choosing a Spanner (c, d; argument from data and the one written item)."],
    BL_PLACES="Every place and name is Kenyan (Nakuru, Kisii, Kitui, Eldoret). All forces and distances are invented sample data. No diagram is printed: every set-up is a table (GS physics rule set).",
    BL_PROBLEMS=["1. The lessons rely on companion cards TF1 to TF12 (Student Materials, Teacher Materials Key) that are not in generators/data; item wording was checked against the lesson text, the summary-table prompts and the Final Explanation only.",
                 "2. The lessons ask learners to draw force lines and perpendicular segments; the paper does not (rule 3). Drawing is assessed by the lessons' own records.",
                 "3. Signed moments with an anticlockwise-positive convention (Lesson 3) are tested only as “turn the same way” (1a iii), not with signs.",
                 "4. Case B in Question 3 (30 N up, 10 N down) is an anti-parallel pair that is not a couple (Lesson 8): its resultant is 20 N."],
    BL_TIME="Claude’s estimate is 22 to 28 minutes; the reading load (four tables) is the risk. Teachers should take the paper and record the time.",
    BL_ASSUMPTIONS=["ASSUMPTION: every force in Questions 1 to 3 acts at right angles to the rule, plank, wheel or door, so the stated distance is the perpendicular distance.",
                    "ASSUMPTION: the metre rule and the plank are light (their own weight is left out), as in Lesson 4's first record.",
                    "ASSUMPTION: the 0.02 N m mismatch in Question 2 is within reading limits (Lesson 6); 2a iii asks only whether it proves the principle wrong.",
                    "Exactly ONE written item (4c, 3 points): facts, conclusion, and a further fact with its reason (KICD outcomes c and d)."],
    BL_INVENTED="All forces, distances and the metre-rule trial are invented sample data. The worked values are exact: 1.2 N m for P and Q, 400 N for child Y, 700 N for the support, 8 N m for the couple, 300 N and 150 N for the spanners.",
    BL_JUDGE=["Size and time: 18 circled lines and 4c (21 points) in 30 minutes. Is the reading load right for General Science learners?",
              "1a iii asks about turning sense without signs. Should signed moments (anticlockwise positive) be tested instead?",
              "2a iii (a 0.02 N m mismatch): is this fair for General Science learners?",
              "Is a wheel-nut spanner a good context, or should Question 4 use a door or a wheelbarrow?"],
    BL_COVER_NOTE="Lessons-covered map (coverage): reached Lessons 1 to 4, 6 to 9 and 11 (Lesson 11's claim audit through the 1a and 3a statements). Lesson 5 is reached only as the supplied trial in Question 2. NOT reached: the school-route observation (Lesson 10) and Lesson 12 (the independent task, the unit's summative task).",
)

if __name__ == "__main__":
    G.run(spec)
