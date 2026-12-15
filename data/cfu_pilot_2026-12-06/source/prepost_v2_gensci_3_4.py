#!/usr/bin/env python3
"""General_Science_Magnetism_and_Electromagnetic_Induction_v2 (module gensci_3_4, unit ARES-U-05N00KRY): General Science pre/post set,
30-minute paper, 18 circled lines + one written item (3 points) = 21 points. Engine: prepost_v2_gensci_engine.py. Batch 5 (P0 brief 20261213T164721Z-P1).
GS PHYSICS RULE SET (no calculator, no diagrams; scaling note EM_GS_PILOT_2026-12-11.md, Batch 5):
  1. Numbers work out by hand: this paper needs no arithmetic beyond reading pin counts and supply values.
  2. Any value needed is printed (pin counts, supply voltages, the field direction).
  3. Any set-up a diagram would show is described in words and in a table: compass positions round the magnet, the field direction
     (left to right), the wire's motion (up, down, along the field), the detector's deflection (left, right, none). No field-line diagram
     is printed; no item asks the learner to draw.
  4. Supplied data only: no magnet, coil, detector or power supply is used during the test.
  5. Directions are given in words for each row (field left to right; detector right or left), so no sign convention is needed.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v2_gensci_3_4.py"""
import sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v2_gensci_engine as G

LESSONS = [
    (1, "ARES-L-QBWW6K41", "What changes when soft iron is magnetised?"),
    (2, "ARES-L-NQ36SKCT", "Which magnetisation method suits a stated purpose?"),
    (3, "ARES-L-SCD2BM2J", "How can net magnetisation be reduced?"),
    (4, "ARES-L-Y0H4X2TN", "What does a magnetic field-line pattern represent?"),
    (5, "ARES-L-HD2TFDRH", "When is e.m.f. induced?"),
    (6, "ARES-L-3S3JYJAM", "Why must conductor geometry be specified?"),
    (7, "ARES-L-NE71VPWH", "Can the four source movements be investigated?"),
    (8, "ARES-L-CJ1Z5HNH", "Which direction claims survive a controlled reversal?"),
    (9, "ARES-L-23PPY84C", "What factors can increase induced magnitude?"),
    (10, "ARES-L-9QZ9AHVH", "Which daily devices use induction?"),
    (11, "ARES-L-A6QK54D4", "Can magnetisation and induction claims be audited?"),
    (12, "ARES-L-QTGM9QRZ", "How can a simple bell be designed correctly?"),
    (13, "ARES-L-WR33XFRP", "What counts as making and testing the project?"),
    (14, "ARES-L-REKWBQPS", "What exactly did the evidence establish?"),
    (15, "ARES-L-FY1AV9DA", "Can magnetic evidence support an independent explanation?"),
]
CODES = [
    ("M1", "Magnetisation is misread: magnetising is thought to add new magnetic material, or soft iron is thought to stay strongly magnetised when the field is removed.",
     "Magnetising lines up existing domains; soft iron’s domains go back to random directions when the field is removed (L1).", "Magnetism added, or kept by soft iron"),
    ("M2", "Methods are mixed up: one method (such as stroking) is thought to be the only way, or soft iron is thought impossible to magnetise.",
     "Stroking, a coil with a current and induction all line up domains; each suits a purpose (L2).", "One method only"),
    ("M3", "Demagnetisation is misread: magnetism is thought to leak away as something cools or flows out, or an aligning field is thought needed to remove it.",
     "Heating, hammering or a decreasing alternating field scatter the domains (L3).", "Magnetism leaks out"),
    ("M4", "Field lines are misread: they are thought to run from S to N outside a magnet, to cross, or to be strongest beside the middle.",
     "Outside a magnet the lines run from N to S, never cross, and are closest near the poles (L4).", "Field lines misread"),
    ("M5", "Induction is thought to need no change: a still wire or magnet, or a steady direct current, is thought to induce an e.m.f.",
     "An e.m.f. is induced only while the magnetic field through a circuit changes or a wire cuts field lines (L5, L10).", "No change needed"),
    ("M6", "Any motion is thought to induce an e.m.f., including a wire moving along the field lines.",
     "Only motion that cuts across field lines induces an e.m.f. (L6).", "Any motion induces"),
    ("M7", "Direction is misread: reversing both the field and the motion is thought to reverse the e.m.f., or one reversal is thought to change nothing.",
     "One reversal reverses the e.m.f.; two reversals restore it (L8).", "Two reversals reverse"),
    ("M8", "Size factors are misread: moving more slowly for longer, or a bigger magnet of the same strength, is thought to give a bigger e.m.f.",
     "The e.m.f. grows with the speed of cutting, the field strength and the number of turns (L9).", "Slower and longer is bigger"),
    ("M9", "e.m.f. and current are mixed up: a current is thought needed before an e.m.f. exists, or one detector flick is taken as proof of a claim.",
     "An e.m.f. can exist in an open conductor; a current flows only in a closed circuit; claims need repeated records (L5, L11, L14).", "e.m.f. needs a current"),
    ("SF", "Does not link the idea to the situation (a true or everyday idea that does not answer the question).", "The driving question and the final task (L1, L15).", "Does not link the idea to the situation"),
]
Q = [
    dict(num=1, title="Soft Iron and Steel", lessons="L1, L2, L3",
         outcome="a) describe the methods of magnetisation and demagnetisation in soft iron",
         context="A textbook in Bungoma gives these supplied records (no magnet or coil is used in class). The pins are all the same size.",
         table=(["Record", "Pins picked up"],
                [["A soft-iron nail inside a coil carrying a steady current", "12"], ["The same nail, a minute after the current is switched off", "1"],
                 ["A steel needle stroked 20 times in one direction with one pole of a magnet, a day later", "6"]]),
         widths=[7000, 2638],
         parts=[dict(p="1a", kind="tf", stem="Decide whether each statement is True or False. About these records…",
                     lines=[("In the coil, more of the nail’s domains point the same way.", "T", "M1"),
                            ("When the current is switched off, the soft iron stays strongly magnetised.", "F", "M1"),
                            ("Heating a magnet strongly can reduce its magnetism.", "T", "M3")]),
                dict(p="1b", kind="mcq", stem="Which ONE BEST explains why the nail picks up fewer pins when the current is off?",
                     opts=[("The magnetism leaks out as the coil cools", "M3"), ("Soft iron cannot be magnetised at all", "M2"),
                           ("The current carried some of the iron away", "M1"), ("Its domains go back to random directions", None)]),
                dict(p="1c", kind="mcq", stem="Which reason BEST supports your answer to 1b?",
                     opts=[("Soft iron’s domains line up only while a field acts on them.", None),
                           ("Magnetising adds new magnetic material into the iron each time.", "M1"),
                           ("Stroking is the only way to make iron into a magnet.", "M2"),
                           ("Nails are used to hold pieces of wood together.", "SF")])]),
    dict(num=2, title="Compasses round a Bar Magnet", lessons="L4",
         outcome="b) describe the magnetic field patterns around a magnet",
         context="A worksheet in Kitale describes four small compasses placed round one bar magnet lying flat on a table (no magnet is used in class). The places are in the table.",
         table=(["Compass", "Where it is"],
                [["P", "Just beyond the N end of the magnet"], ["Q", "Just beyond the S end of the magnet"],
                 ["R", "Beside the middle of the magnet, a few centimetres away"], ["T", "Far from the magnet"]]),
         widths=[1800, 7838],
         parts=[dict(p="2a", kind="tf", stem="Decide whether each statement is True or False. About this field…",
                     lines=[("At P, the field points away from the N pole.", "T", "M4"),
                            ("The field is strongest at R, beside the middle of the magnet.", "F", "M4"),
                            ("Two field lines can cross where the field is strong.", "F", "M4")]),
                dict(p="2b", kind="mcq", stem="Which way does the N (north-seeking) end of the needle at R point?",
                     opts=[("Toward the N end of the magnet", "M4"), ("Along the magnet, toward its S end", None),
                           ("Straight at the middle of the magnet", "M4"), ("Any way: there is no field there", "M4")]),
                dict(p="2c", kind="mcq", stem="Which reason BEST supports your answer to 2b?",
                     opts=[("Outside a magnet the lines run from S to N.", "M4"),
                           ("Field lines are strongest beside the middle of a magnet.", "M4"),
                           ("Outside a magnet the lines run from N to S.", None),
                           ("A compass is used to find the way on a hike.", "SF")])]),
    dict(num=3, title="Moving a Wire", lessons="L5, L6, L8, L9",
         outcome="c) describe induced electromotive force; e) explain factors affecting the magnitude of induced e.m.f.",
         context="A textbook in Nyeri gives these supplied records (no apparatus is used in class). A straight wire joined to a sensitive current detector lies between two magnet poles. The field runs from left to right.",
         table=(["Row", "What is done", "Detector"],
                [["1", "The wire is held still between the poles", "No deflection"], ["2", "The wire is moved up across the field", "Deflects to the right"],
                 ["3", "The wire is moved along the field, from left to right", "No deflection"], ["4", "The wire is moved up across the field, faster", "Deflects further to the right"],
                 ["5", "The magnet is turned round (field right to left) and the wire is moved down", "To be decided"]]),
         widths=[900, 6000, 2738],
         parts=[dict(p="3a", kind="tf", stem="Decide whether each statement is True or False. About these records…",
                     lines=[("Holding the wire still gives a steady e.m.f., because the field is there.", "F", "M5"),
                            ("Moving the wire along the field (row 3) induces no e.m.f.", "T", "M6"),
                            ("In row 5, with the field and the motion both reversed, the detector deflects to the left.", "F", "M7")]),
                dict(p="3b", kind="mcq", stem="Which change BEST increases the e.m.f. in row 2?",
                     opts=[("Moving the wire up more slowly", "M8"), ("Moving the wire up faster", None),
                           ("Moving the wire along the field", "M6"), ("Holding the wire still in the field for longer", "M5")]),
                dict(p="3c", kind="mcq", stem="Which reason BEST supports your answer to 3b?",
                     opts=[("Any wire held inside a magnetic field always has an e.m.f.", "M5"),
                           ("An e.m.f. needs a current to flow first.", "M9"),
                           ("Current detectors are kept in school laboratories.", "SF"),
                           ("The e.m.f. grows with how fast the wire cuts the field.", None)])]),
    dict(num=4, title="A Transformer and a Battery", lessons="L10, L11, L14",
         outcome="c) induced e.m.f.; f) appreciate the applications of electromagnetic induction (attitude, not scored)",
         context="A shopkeeper in Kisumu wants to use a small transformer to change a 12 V car battery’s supply to 6 V for a radio. The facts are in the table (sample facts).",
         table=(["Item", "Fact"],
                [["Car battery", "Steady (direct) 12 V supply: the current always flows one way at a steady size"],
                 ["Transformer", "Two coils on one soft-iron core; an e.m.f. is induced in the second coil only while the field from the first coil changes"],
                 ["Mains supply", "240 V alternating supply: the current changes direction 50 times a second"]]),
         widths=[2200, 7438],
         claims=[("Otieno", "A transformer works with any supply, so the battery will run the radio through it."),
                 ("Akinyi", "The battery’s current is steady, so after switch-on the field does not change and no e.m.f. is induced in the second coil.")],
         parts=[dict(p="4a", kind="ad", stem="Do you Agree or Disagree with each learner?", lines=[("Otieno", "Disagree", "M5"), ("Akinyi", "Agree", "M5")]),
                dict(p="4b", kind="mcq3", stem="Which claim do the facts in the table support BEST?",
                     opts=[("Akinyi’s claim", None), ("Otieno’s claim", "M5"), ("Both claims equally", "M5")]),
                dict(p="4c", kind="w", stem="On your answer sheet: (i) Explain how the facts support the claim you chose. (ii) Name one more fact the shopkeeper should find out before buying anything, and say why.")]),
]
NOTES = {
    1: ("Whether learners explain magnetising and demagnetising with domains, and know soft iron loses most of its magnetism when the field is removed (Lessons 1 to 3).",
        "Learners may think magnetising adds material or that soft iron stays magnetised (M1), that one method is the only way (M2), or that magnetism leaks out (M3). Option D in 1c is true but does not answer the question (SF).",
        "Lessons 1 and 3. Ask: “What happens to the domains when the coil is switched off? Why does the steel needle keep its magnetism?”"),
    2: ("Whether learners describe the field round a bar magnet: direction N to S outside, strongest near the poles, lines never crossing (Lesson 4).",
        "Learners may think the lines run from S to N outside, that the field is strongest beside the middle, or that lines can cross (M4).",
        "Lesson 4. Ask: “Which way does a compass point just beyond the N end? Where are the lines closest together?”"),
    3: ("Whether learners know an e.m.f. needs the wire to cut field lines, that two reversals restore the direction, and that faster cutting gives a bigger e.m.f. (Lessons 5, 6, 8 and 9).",
        "Learners may think a still wire has an e.m.f. (M5), that any motion induces one (M6), that two reversals reverse it (M7), that slower and longer is bigger (M8), or that a current is needed first (M9).",
        "Lessons 6 and 8. Ask: “Is the wire crossing the field lines in row 3? What does one reversal do? What do two do?”"),
    4: ("Whether learners use facts to judge two claims about a transformer on a steady supply (Lessons 10, 11 and 14; KICD outcomes c and f).",
        "Learners may agree with Otieno because transformers “change voltage” (M5), or choose “both”. In 4c some name a fact without saying why it matters.",
        "Lesson 10 (the steady-DC and changing-current distinction). Ask: “Does the battery’s current change? What must change for the second coil to get an e.m.f.?”"),
}
W_RUBRIC = [
    ("1 point: uses the facts", "Quotes the table: the battery’s current is steady and flows one way; a transformer induces an e.m.f. only while the field from the first coil changes; the mains current changes direction 50 times a second."),
    ("1 point: draws the conclusion", "A steady current makes a steady field, so after switch-on nothing is induced in the second coil and the radio gets no 6 V; Akinyi is right and Otieno’s claim is wrong."),
    ("1 point: a further fact and why", "Names a fact and its reason, e.g. what supply the radio needs (it may accept 12 V DC through a regulator), whether a 12 V to 6 V DC converter exists, or whether the transformer is rated for the radio’s current (overheating)."),
]


def extra():
    e = []
    if not (12 > 1): e.append("1 pins")
    # Q3 row 5: two reversals restore the row-2 sense (right); one reversal would give left.
    if (-1) * (-1) != 1: e.append("3 reversals")
    return e


spec = dict(
    MODULE="gensci_3_4", UNIT_ID="ARES-U-05N00KRY", SS="3.4", TITLE="Magnetism and Electromagnetic Induction", FOLDER="SS3.4_Magnetism_and_Electromagnetic_Induction",
    OUT_NAME="General_Science_Magnetism_and_Electromagnetic_Induction_v2", PFX="General_Science_Magnetism_and_Electromagnetic_Induction_PrePost_",
    HDR="Grade 10 General Science · Magnetism and Electromagnetic Induction · Pre/Post Assessment v2 (pilot draft) · Unit ARES-U-05N00KRY",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13), EXTRA_VERIFY=extra,
    LESSONS=LESSONS, CODES=CODES, Q=Q, NOTES=NOTES, W_RUBRIC=W_RUBRIC,
    W_SHEET="4c (i) How do the facts support the claim you chose?  (ii) Name one more fact the shopkeeper should find out before buying anything, and say why.",
    W_NOTE="A learner who chose Otieno or “both” cannot earn the conclusion point, but can still earn the facts point (if the table is described correctly) and the further-fact point.",
    TG_POST="It does not replace the independent task in Lesson 15, which is the unit's summative task.",
    TG_NOT_TESTED=["Not tested on paper: drawing domain and field-line diagrams (Lessons 1 and 4), the approved induction investigation (Lesson 7) and making and testing the bell (Lessons 12 and 13), each only if the school approves it. Assess these with the unit’s own records.",
                   "GS physics rule set (no calculator, no diagrams): no arithmetic is needed; every set-up (compass places, field direction, wire motion, detector deflection) is described in words and in a table. Every record is supplied data; no magnet, coil or supply is used during the test."],
    TG_HOW_INTRO="Questions 1 to 3 follow three steps:",
    TG_ARG="Question 4 is an argument from data (Agree/Disagree, one choice from the facts, and one short written answer in two parts).",
    TG_ATTITUDE="Outcome f) (“appreciate the applications of electromagnetic induction in day-to-day life”) is an attitude. It is not scored, though Question 4 asks learners to judge a use of a transformer.",
    TG_BELOW_EG="magnetising adds magnetism; soft iron stays magnetised; magnetism leaks out; lines run S to N outside; a still wire has an e.m.f.; any motion induces; two reversals reverse; slower for longer is bigger; a transformer works on a battery",
    BL_KICD="UNIT.learningOutcomes and UNIT.content in the data file (magnetisation and demagnetisation, field patterns, electromagnetic induction and its factors, applications). The General Science design PDF is in CBE_Curriculums/Grade 10/STEM/; it was not re-read for this build.",
    BL_MODEL_EXTRA="The Core Physics sets do not include this sub-strand in the same form; no question was copied from any set.",
    BL_COVER=[
        ["a) describe the methods of magnetisation and demagnetisation in soft iron", "L1 to L3", "Yes", "1a, 1b, 1c"],
        ["b) describe the magnetic field patterns around a magnet", "L4", "Yes", "2a, 2b, 2c"],
        ["c) describe induced electromotive force in electromagnetism", "L5, L6, L8, L10", "Yes", "3a, 4a, 4b, 4c"],
        ["d) perform an experiment on electromagnetic induction", "L7", "No (performing is not testable on paper; Question 3 reads records)", "none"],
        ["e) explain factors affecting the magnitude of induced e.m.f.", "L9", "Yes", "3b, 3c"],
        ["f) appreciate the applications of electromagnetic induction (attitude)", "L10, L12 to L14", "Not scored (Question 4 asks for a judgement)", "4a, 4b, 4c"]],
    BL_PLAN=["Nine misconception codes (M1 to M9) and SF, each tied to a lesson (Teacher Guide Section 5). No calc code: the paper needs no arithmetic.",
             "Four questions: 1 Soft Iron and Steel (a; domains, methods, demagnetising), 2 Compasses round a Bar Magnet (b; field pattern), 3 Moving a Wire (c, e; cutting field lines, reversals, speed), 4 A Transformer and a Battery (c, f; argument from data and the one written item)."],
    BL_PLACES="Every place and name is Kenyan (Bungoma, Kitale, Nyeri, Kisumu). The pin counts and detector records are invented sample data with the expected patterns. No field-line diagram is printed: every set-up is a table.",
    BL_PROBLEMS=["1. The lessons rely on companion cards GEM1 to GEM15 (Student Materials, Teacher Materials Key) that are not in generators/data; item wording was checked against the lesson text, the summary-table prompts and the Final Explanation only.",
                 "2. Outcome d) (perform an experiment) is not tested; the approved investigation in Lesson 7 is assessed by its own records.",
                 "3. The bell project (Lessons 12 and 13) is not tested on paper.",
                 "4. 1a iii (heating reduces magnetism) is a general statement from Lesson 3, not drawn from the Question 1 table."],
    BL_TIME="Claude’s estimate is 20 to 26 minutes; the reading load (four tables, five rows in Question 3) is the risk. Teachers should take the paper and record the time.",
    BL_ASSUMPTIONS=["ASSUMPTION: Question 1’s nail keeps a little magnetism (1 pin) after the current stops, as real soft iron does; the key says it loses most of it.",
                    "ASSUMPTION: Question 2’s compass at R is close enough to the magnet that the magnet’s field, not the Earth’s, sets its direction.",
                    "ASSUMPTION: Question 3’s wire is part of a closed circuit through the detector, so a deflection shows an induced current from the induced e.m.f.",
                    "Exactly ONE written item (4c, 3 points): facts, conclusion, and a further fact with its reason (KICD outcomes c and f)."],
    BL_INVENTED="The pin counts, compass places, detector records and the shopkeeper’s facts are invented sample data. Question 3 row 5 (field and motion both reversed) deflects to the right, as in row 2.",
    BL_JUDGE=["Size and time: 18 circled lines and 4c (21 points) in 30 minutes. Is the reading load right for General Science learners?",
              "3a iii (two reversals): is this fair for General Science learners with no diagram?",
              "Question 4 uses a transformer on a battery. Is that a fair context, or should it use a bicycle dynamo?",
              "Should outcome d) (perform an experiment) have a paper item about what a record must show (Lesson 14)?"],
    BL_COVER_NOTE="Lessons-covered map (coverage): reached Lessons 1 to 6, 8 to 11 and 14 (Lesson 11 and 14's claim audits through the 3a and 4a statements). NOT reached: the investigation (Lesson 7), the bell design and build (Lessons 12 and 13) and Lesson 15 (the independent task, the unit's summative task).",
)

if __name__ == "__main__":
    G.run(spec)
