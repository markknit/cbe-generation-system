#!/usr/bin/env python3
"""General_Science_Waves_v2 (module gensci_3_3, unit ARES-U-RVZAHKQ2): General Science pre/post set, 30-minute paper,
18 circled lines + one written item (3 points) = 21 points. Engine: prepost_v2_gensci_engine.py. Batch 5 (P0 brief 20261213T164721Z-P1).
GS PHYSICS RULE SET (no calculator, no diagrams; scaling note EM_GS_PILOT_2026-12-11.md, Batch 5):
  1. Numbers work out by hand: 0.5 × 0.5, 0.20 ÷ 5, 340 × 0.5 ÷ 2.
  2. Any value needed is printed (the speed of sound, 340 m/s; each wave speed). v = fλ and T = 1/f are the tested ideas and are not printed.
  3. Any set-up a diagram would show is described in words and in a table (crest spacing, crest height, the medium on each side,
     the gap width and the wavelength). No wave graph or ray diagram is printed; no item asks the learner to draw.
  4. Supplied data only: no ripple tank, clap, echo or sound source is used during the test.
  5. No signed quantity is asked.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v2_gensci_3_3.py"""
import sys, os, datetime
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v2_gensci_engine as G

LESSONS = [
    (1, "ARES-L-GBW52DRJ", "Which graph gives which wave quantity?"),
    (2, "ARES-L-T8PDDGC0", "What relationship does the wave equation express?"),
    (3, "ARES-L-N5ANATHC", "Can units check a wave calculation?"),
    (4, "ARES-L-X8DKQZXX", "What changes across a stationary boundary?"),
    (5, "ARES-L-RF8G5NP1", "How is reflection represented?"),
    (6, "ARES-L-D00NNPQN", "What would demonstrate an echo safely?"),
    (7, "ARES-L-MWNE7V2D", "How can a temperature gradient bend sound?"),
    (8, "ARES-L-ND1VWATG", "When is diffraction most obvious?"),
    (9, "ARES-L-H8XF898G", "What does hearing around a corner establish?"),
    (10, "ARES-L-YHXF4T0E", "How can different waves affect environments?"),
    (11, "ARES-L-ZFYGAVEC", "What makes a mitigation proposal defensible?"),
    (12, "ARES-L-Q014J8F6", "How can wave knowledge support road-use reasoning?"),
    (13, "ARES-L-DRRGTQY5", "Can wave evidence support an independent application?"),
]
CODES = [
    ("M1", "Wave quantities are mixed up: the amplitude is taken as crest-to-trough height, or a wavelength is read from a time record (or a period from a distance record).",
     "Amplitude is measured from the still level; wavelength from a snapshot in space; period from one point in time (L1).", "Wave quantities mixed up"),
    ("M2", "Frequency and period are mixed up: the period is used as the frequency (f = T instead of f = 1/T), or hertz and seconds are swapped.",
     "f = 1/T: a crest every 2 s is 0.5 Hz (L1, L2).", "Frequency taken as period"),
    ("M3", "The wave equation is misread: the speed is thought to be set by the source’s frequency (or the amplitude) in one medium, or v = f ÷ λ (or λ ÷ f) is used, dividing instead of multiplying.",
     "v = fλ; in one medium the speed is set by the medium, so a higher frequency gives a shorter wavelength (L2).", "Source sets the speed"),
    ("M4", "Units are not checked: centimetres or milliseconds are used as metres or seconds.",
     "Convert to metres, seconds and hertz before using v = fλ; check the units of the answer (L3).", "Units not checked"),
    ("M5", "At a boundary the frequency is thought to change (with the speed), instead of the wavelength.",
     "The source sets the frequency; at a boundary the speed and wavelength change and the frequency stays the same (L4).", "Frequency changes at a boundary"),
    ("M6", "Reflection is misread: an echo distance is taken from the whole there-and-back path (the factor 2 is left out), or angles are measured from the surface.",
     "Angle of incidence = angle of reflection, measured from the normal; an echo travels to the wall and back (L5, L6).", "Echo path not halved"),
    ("M7", "Refraction of sound is misread: sound is thought to travel faster in cool air, or to bend only at a visible boundary.",
     "Sound is slower in cooler air; a temperature gradient bends sound toward the slower, cooler layer (L7).", "Cool air is faster"),
    ("M8", "Diffraction is misread: spreading is thought greatest when the gap is much wider than the wavelength, or light is thought never to spread.",
     "Spreading is most obvious when the gap is about the size of the wavelength (L8, L9).", "Wide gaps spread most"),
    ("M9", "A single measure is thought to solve a whole wave problem, or its limits are left out (cost alone decides; a mirror image is taken as exact).",
     "A proposal names its mechanism, its limits and the evidence still needed (L10 to L12).", "One measure solves everything"),
    ("SF", "Does not link the idea to the situation (a true or everyday idea that does not answer the question).", "The driving question and the final task (L1, L13).", "Does not link the idea to the situation"),
]
Q = [
    dict(num=1, title="Waves on a Pond", lessons="L1, L2, L3",
         outcome="a) explain the terms used in waves; c) calculate the wave characteristics using the wave equation",
         context="A worksheet in Naivasha gives two supplied records of the same steady water wave on a pond (sample data).",
         table=(["Record", "What it says"],
                [["A snapshot of the surface along one line", "Neighbouring crests are 0.5 m apart. Each crest is 4 cm above the still water level; each trough is 4 cm below it."],
                 ["A leaf floating at one point", "A crest lifts the leaf every 2 s."]]),
         widths=[3400, 6238],
         parts=[dict(p="1a", kind="tf", stem="Decide whether each statement is True or False. About this wave…",
                     lines=[("The amplitude of the wave is 8 cm.", "F", "M1"),
                            ("The wavelength of the wave is 0.5 m.", "T", "M1"),
                            ("The frequency of the wave is 2 Hz.", "F", "M2")]),
                dict(p="1b", kind="mcq", stem="What is the speed of the wave?",
                     opts=[("1 m/s, as 0.5 × 2", "M2"), ("4 m/s, as 2 ÷ 0.5", "M2"),
                           ("0.25 m/s", None), ("25 m/s, using 50 cm", "M4")]),
                dict(p="1c", kind="mcq", stem="Which reason BEST supports your answer to 1b?",
                     opts=[("Speed = wavelength × period, so 0.5 × 2 = 1 m/s.", "M2"),
                           ("The amplitude of a wave sets its speed.", "M3"),
                           ("Waves on a lake can rock small boats.", "SF"),
                           ("v = fλ, and f = 1 ÷ 2 = 0.5 Hz: 0.5 × 0.5.", None)])]),
    dict(num=2, title="Ripples Crossing a Boundary", lessons="L2, L4",
         outcome="b) interpret the wave equation as used in science",
         context="A textbook in Meru gives this supplied ripple-tank record (no ripple tank is used in class). A dipper vibrates 5 times a second (5 Hz). The ripples pass from deep water into shallow water.",
         table=(["Region", "Wave speed", "Frequency"],
                [["Deep water", "0.20 m/s", "5 Hz (set by the dipper)"], ["Shallow water", "0.10 m/s", "to be decided"]]),
         widths=[3000, 2600, 4038],
         parts=[dict(p="2a", kind="tf", stem="Decide whether each statement is True or False. About these ripples…",
                     lines=[("In the deep water the wavelength is 4 cm.", "T", "M4"),
                            ("In the shallow water the frequency drops to 2.5 Hz.", "F", "M5"),
                            ("If the dipper vibrates faster, the ripples in the deep water travel faster.", "F", "M3")]),
                dict(p="2b", kind="mcq", stem="Which ONE BEST describes the ripples in the shallow water?",
                     opts=[("Lower frequency, same wavelength", "M5"), ("Same frequency, shorter wavelength", None),
                           ("Same frequency, longer wavelength", "M3"), ("Lower frequency, and a lower speed too", "M5")]),
                dict(p="2c", kind="mcq", stem="Which reason BEST supports your answer to 2b?",
                     opts=[("The dipper sets f; a lower speed gives a shorter λ = v ÷ f.", None),
                           ("The frequency changes at a boundary, just as the speed does.", "M5"),
                           ("A wave’s speed is set by how fast its source vibrates.", "M3"),
                           ("Ripple tanks are used in school laboratories.", "SF")])]),
    dict(num=3, title="Echoes, Bending and Spreading", lessons="L5, L6, L7, L8, L9",
         outcome="d) demonstrate the effects of properties of waves in real life (reflection, refraction, diffraction; reading the records)",
         context="The speed of sound in air is 340 m/s. Learners in Kakamega read three supplied records (no sound is made in class).",
         table=(["Record", "What it says"],
                [["Echo", "A learner claps once, facing a tall wall across a field. The echo is heard 0.5 s after the clap."],
                 ["Evening", "On a cool, still evening a generator 2 km away is heard clearly. At midday, when the ground is hot, it is not."],
                 ["Doorway", "A voice (sound wavelength about 1 m) passes through an open doorway 1 m wide. Light passes through the same doorway."]]),
         widths=[2000, 7638],
         parts=[dict(p="3a", kind="tf", stem="Decide whether each statement is True or False. About these records…",
                     lines=[("The wall is 170 m from the learner.", "F", "M6"),
                            ("In the evening the sound is heard because sound travels faster in cool air.", "F", "M7"),
                            ("After the doorway the sound spreads out more than the light does.", "T", "M8")]),
                dict(p="3b", kind="mcq", stem="Which ONE BEST explains why a learner beside the doorway, out of line with it, hears the voice?",
                     opts=[("Sound is faster than light, so it gets round first", "M3"),
                           ("The sound spreads out as it passes the doorway", None),
                           ("Warm air in the room bends the sound sideways", "M7"),
                           ("Only sound can reflect off the walls of a room", "M6")]),
                dict(p="3c", kind="mcq", stem="Which reason BEST supports your answer to 3b?",
                     opts=[("Spreading is greatest when the gap is much wider than the wavelength.", "M8"),
                           ("Light never changes direction at a gap or an edge.", "M8"),
                           ("Doors keep classrooms quiet during lessons.", "SF"),
                           ("Spreading is greatest when the gap is close to the wavelength.", None)])]),
    dict(num=4, title="A Hidden Bend", lessons="L10, L11, L12",
         outcome="d) effects of wave properties in real life; e) appreciate the applications of waves (attitude, not scored)",
         context="A road in Murang’a has a sharp bend beside a school, where drivers cannot see what is coming. The county has two options (sample facts).",
         table=(["Option", "Cost", "What it does", "Limits"],
                [["A curved (convex) mirror at the bend", "KES 15 000", "Reflects light so drivers see round the bend", "Images look smaller and further away; it must be kept clean"],
                 ["Drivers sound the horn at the bend", "KES 0", "Warns people ahead with sound", "Noise near homes and the school; may not be heard over traffic; shows nothing"]]),
         widths=[2600, 1400, 2800, 2838],
         claims=[("Mutua", "The horn rule is best: it costs nothing, so it solves the problem at the bend."),
                 ("Wanjiru", "The mirror lets drivers see round the bend, which a horn cannot; its images look smaller, so drivers must still slow down.")],
         parts=[dict(p="4a", kind="ad", stem="Do you Agree or Disagree with each learner?", lines=[("Mutua", "Disagree", "M9"), ("Wanjiru", "Agree", "M9")]),
                dict(p="4b", kind="mcq3", stem="Which claim do the facts in the table support BEST?",
                     opts=[("Wanjiru’s claim", None), ("Mutua’s claim", "M9"), ("Both claims equally", "M9")]),
                dict(p="4c", kind="w", stem="On your answer sheet: (i) Explain how the facts support the claim you chose. (ii) Name one more fact the county should find out before choosing, and say why.")]),
]
NOTES = {
    1: ("Whether learners read amplitude and wavelength from a snapshot and period from one point, turn a period into a frequency, and use v = fλ (Lessons 1 to 3).",
        "Learners may give the crest-to-trough height as the amplitude (M1), take 2 s as 2 Hz (M2), divide the wrong way or think the amplitude sets the speed (M3), or use 50 cm as 50 (M4). Option C in 1c is true but does not answer the question (SF).",
        "Lessons 1 and 2. Ask: “How high is a crest above the still water? How many crests pass the leaf each second?”"),
    2: ("Whether learners know the source sets the frequency, the medium sets the speed, and the wavelength changes at a boundary (Lessons 2 and 4).",
        "Learners may think the frequency changes at the boundary (M5), that a faster dipper makes faster ripples (M3), or forget to turn 0.04 m into 4 cm (M4).",
        "Lesson 4. Ask: “Can the shallow water get more or fewer ripples each second than the dipper makes? If the ripples are slower, are they closer together or further apart?”"),
    3: ("Whether learners halve the echo path, know sound is slower in cool air, and know spreading is greatest when the gap is close to the wavelength (Lessons 5 to 9).",
        "Learners may leave out the factor 2 or think only sound reflects (M6), think sound is faster in cool air (M7), or think wide gaps spread most or light never spreads (M8).",
        "Lessons 6 to 8. Ask: “How far does the clap travel before you hear the echo? Which is wider compared with its wavelength: the doorway for sound, or for light?”"),
    4: ("Whether learners use facts to judge two road-safety claims: one cheap measure is not enough when it cannot show what is round the bend (Lessons 10 to 12; KICD outcomes d and e).",
        "Learners may agree with Mutua because the horn is free (M9), or choose “both”. In 4c some name a fact without saying why it matters.",
        "Lesson 12. Ask: “What can a driver see with the mirror? What can a horn tell a driver? What does each one fail to do?”"),
}
W_RUBRIC = [
    ("1 point: uses the facts", "Quotes the table: the mirror shows vehicles round the bend; the horn shows nothing, may not be heard over traffic and makes noise near the school; the horn is free but cost is not the only fact."),
    ("1 point: draws the conclusion", "Seeing round the bend needs reflected light, which a horn cannot give, and the mirror’s small images mean drivers must still slow down, so Wanjiru is right and Mutua’s claim is too narrow."),
    ("1 point: a further fact and why", "Names a fact and its reason, e.g. how many crashes happen at the bend (is the cost justified), who will clean and check the mirror (a dirty mirror shows nothing), how close homes are (horn noise), or whether a lower speed limit is also needed."),
]


def extra():
    e = []
    if F(1, 2) * F(1, 2) != F(1, 4) or F(1, 2) * 2 != 1 or F(2) / F(1, 2) != 4: e.append("1 wave speed")
    if F(20, 100) / 5 != F(4, 100) or F(10, 100) / 5 != F(2, 100): e.append("2 wavelengths")
    if 340 * F(1, 2) / 2 != 85 or 340 * F(1, 2) != 170: e.append("3 echo")
    return e


spec = dict(
    MODULE="gensci_3_3", UNIT_ID="ARES-U-RVZAHKQ2", SS="3.3", TITLE="Waves", FOLDER="SS3.3_Waves",
    OUT_NAME="General_Science_Waves_v2", PFX="General_Science_Waves_PrePost_",
    HDR="Grade 10 General Science · Waves · Pre/Post Assessment v2 (pilot draft) · Unit ARES-U-RVZAHKQ2",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13), EXTRA_VERIFY=extra,
    LESSONS=LESSONS, CODES=CODES, Q=Q, NOTES=NOTES, W_RUBRIC=W_RUBRIC,
    W_SHEET="4c (i) How do the facts support the claim you chose?  (ii) Name one more fact the county should find out before choosing, and say why.",
    W_NOTE="A learner who chose Mutua or “both” cannot earn the conclusion point, but can still earn the facts point (if the table is described correctly) and the further-fact point.",
    TG_POST="It does not replace the independent task in Lesson 13, which is the unit's summative task.",
    TG_NOT_TESTED=["Not tested on paper: sketching wave profiles, ray and wavefront diagrams (Lessons 1, 5, 7 and 8), the approved echo and around-the-corner observations (Lessons 6 and 9, only if the school approves them). Assess these with the unit’s own records.",
                   "GS physics rule set (no calculator, no diagrams): every number works out by hand (0.5 × 0.5, 0.20 ÷ 5, 340 × 0.5 ÷ 2); the speed of sound and each wave speed are printed; every set-up is described in words and in a table. Every record is supplied data; no sound is made during the test."],
    TG_HOW_INTRO="Questions 1 to 3 follow three steps:",
    TG_ARG="Question 4 is an argument from data (Agree/Disagree, one choice from the facts, and one short written answer in two parts).",
    TG_ATTITUDE="Outcome e) (“appreciate the applications of waves in real life”) is an attitude. It is not scored, though Question 4 asks learners to weigh two road-safety options.",
    TG_BELOW_EG="amplitude is crest to trough; 2 s is 2 Hz; a faster dipper makes faster ripples; the frequency changes at a boundary; the echo distance is the whole path; sound is faster in cool air; wide gaps spread most; a free option is always best",
    BL_KICD="UNIT.learningOutcomes and UNIT.content in the data file (wave terms, the wave equation, reflection, refraction, diffraction, applications). The General Science design PDF is in CBE_Curriculums/Grade 10/STEM/; it was not re-read for this build.",
    BL_MODEL_EXTRA="The Core Physics sets do not include this sub-strand in the same form; no question was copied from any set.",
    BL_COVER=[
        ["a) explain the terms used in waves", "L1", "Yes", "1a"],
        ["b) interpret the wave equation as used in science", "L2, L4", "Yes", "2a, 2b, 2c"],
        ["c) calculate the wave characteristics using the wave equation", "L2, L3", "Yes", "1b, 1c, 2a i"],
        ["d) demonstrate the effects of properties of waves in real life", "L5 to L12", "Partly (reading records; demonstrating is not testable on paper)", "3a, 3b, 3c, 4a, 4b, 4c"],
        ["e) appreciate the applications of waves in real life (attitude)", "L10 to L12", "Not scored (Question 4 asks for a judgement)", "4a, 4b, 4c"]],
    BL_PLAN=["Nine misconception codes (M1 to M9) and SF, each tied to a lesson (Teacher Guide Section 5). No calc code: each calculation is one or two hand steps, coded through the idea it tests.",
             "Four questions: 1 Waves on a Pond (a, c; terms and v = fλ), 2 Ripples Crossing a Boundary (b; frequency set by the source), 3 Echoes, Bending and Spreading (d; reflection, refraction, diffraction), 4 A Hidden Bend (d, e; argument from data and the one written item)."],
    BL_PLACES="Every place and name is Kenyan (Naivasha, Meru, Kakamega, Murang’a). All wave records, the echo time and the county’s costs are invented sample data with exact values. No wave graph or ray diagram is printed: every record is a table.",
    BL_PROBLEMS=["1. The lessons rely on companion cards GWV1 to GWV13 (Student Materials, Teacher Materials Key) that are not in generators/data; item wording was checked against the lesson text, the summary-table prompts and the Final Explanation only.",
                 "2. Mirror reflection angles (Lesson 5) are not tested directly; reflection is tested through the echo (3a i). Ray drawing is left to the lessons (rule 3).",
                 "3. Outcome d) (demonstrate) is only partly tested: Question 3 reads supplied records. The approved echo and around-the-corner observations are assessed by their own records.",
                 "4. 3b: hearing round a doorway can also involve reflection off walls (Lesson 9). The key names spreading at the doorway because the record gives a gap close to the wavelength; option D is wrong because it says only sound reflects."],
    BL_TIME="Claude’s estimate is 22 to 28 minutes; the reading load (four tables) is the risk. Teachers should take the paper and record the time.",
    BL_ASSUMPTIONS=["ASSUMPTION: Question 1’s snapshot and leaf record are of the same steady wave, so λ = 0.5 m, T = 2 s and v = 0.25 m/s.",
                    "ASSUMPTION: Question 2’s ripples meet the boundary head-on (normal incidence), so only the speed and wavelength change (Lesson 4).",
                    "ASSUMPTION: Question 3’s evening air is cooler near the ground than above it, so sound bends back down toward the ground (Lesson 7).",
                    "Exactly ONE written item (4c, 3 points): facts, conclusion, and a further fact with its reason (KICD outcomes d and e)."],
    BL_INVENTED="All records are invented sample data. Worked values: amplitude 4 cm, λ 0.5 m, f 0.5 Hz, v 0.25 m/s; λ 4 cm and 2 cm in the ripple tank; the wall 85 m away (not 170 m).",
    BL_JUDGE=["Size and time: 18 circled lines and 4c (21 points) in 30 minutes. Is the reading load right for General Science learners?",
              "3a ii (sound in cool air): is refraction of sound fair for General Science learners without a diagram?",
              "3b: is “spreads out” the best answer, given that reflection off walls also helps (Lesson 9)?",
              "Is a road bend a good context for Question 4, or should it use the Lesson 10 and 11 water-wave and noise cases?"],
    BL_COVER_NOTE="Lessons-covered map (coverage): reached Lessons 1 to 4, 6 to 9 and 12 (Lesson 5 through the echo; Lessons 10 and 11 through Question 4's weighing of a measure and its limits). NOT reached: the mirror ray drawing (Lesson 5) and Lesson 13 (the independent task, the unit's summative task).",
)

if __name__ == "__main__":
    G.run(spec)
