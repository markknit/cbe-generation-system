#!/usr/bin/env python3
"""Build Mathematics_Linear_Motion_v3 (module math_2_9, unit ARES-U-S0GV4AQ2): one test for the sub-strand, a Core paper (about 35 min) and an
Essential paper (30 min) sharing questions under the same codes. Layout, question types and rules: PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4.docx
and the pilot builder prepost_v3_math_1_2.py (via prepost_v3_math_lib.py). All questions are new.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_9.py   (from repo root; python-docx from venv)"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prepost_v3_math_lib import mcq, tf, asn, w2, build

ROOT = "/home/markk/ares/cbe-generation-system/"
MODULE = "math_2_9"
raw = subprocess.run(["node", "-e", f"const m=require('{ROOT}generators/data/{MODULE}_data.js');console.log(JSON.stringify(m.LESSONS.map(x=>[x.number,x.lessonId,x.title])))"], capture_output=True, text=True, check=True).stdout
LESSONS = [tuple(x) for x in json.loads(raw)]

CODES = [
    ("M1", "Mixes up distance and displacement: gives the displacement as the whole length of the path, or gives the distance as zero when the journey ends where it began.", "Motion"),
    ("M2", "Uses the wrong operation or turns a formula upside down: time ÷ distance for speed, distance × time, or forgets to divide by the time when finding acceleration.", "Speed and acceleration"),
    ("M3", "Slips on units and time: uses minutes in a km/h calculation, or leaves a stop out of the time for a whole-journey average speed.", "Units and time"),
    ("M4", "Gets the sign wrong: says a body that slows down has positive acceleration, or reads a downward-sloping line on a displacement–time graph as “slowing down”.", "Signs"),
    ("M5", "Misreads a flat line: thinks a horizontal line on a displacement–time graph means the body is still moving at a steady speed, or that a flat line on a velocity–time graph means the body is at rest.", "Graphs"),
    ("M6", "Mixes up what a graph measures: judges speed by how high a displacement–time line is (or because it rises) instead of how steep it is, or reads a single height as the answer.", "Graphs"),
    ("M7", "Gets the distance from a velocity–time graph wrongly: top velocity × the whole time, or only the rectangle (forgets the triangle, which is half base × height).", "Graphs (Core)"),
    ("M8", "Adds the speeds when two bodies move in the SAME direction, or subtracts them when they move TOWARDS each other.", "Relative speed"),
    ("M9", "Thinks acceleration is the same as velocity: says a body moving fast at a steady speed is accelerating, or gives the final velocity as the acceleration.", "Acceleration"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    # ---- Section: distance, speed and acceleration
    mcq("I1", "both", "A boda-boda rider rides 6 km east from home to a market, then rides 6 km back home along the same road. What is the total distance he rode, and what is his displacement from home at the end?",
        [("Distance 6 km, displacement 6 km", "calc"), ("Distance 0 km, displacement 12 km", "M1"), ("Distance 12 km, displacement 0 km", None), ("Distance 12 km, displacement 12 km", "M1")], "2.9 a", "L1–L2"),
    mcq("I2", "both", "A learner runs 100 m in 20 seconds at a steady speed. What is her speed in metres per second (m/s)?",
        [("5 m/s", None), ("0.2 m/s", "M2"), ("2 000 m/s", "M2"), ("80 m/s", "calc")], "2.9 b", "L2–L3"),
    mcq("I3", "both", "Which working gives the correct answer to I2?",
        [("speed = time ÷ distance = 20 ÷ 100", "M2"), ("speed = distance × time = 100 × 20", "M2"), ("speed = distance − time = 100 − 20", "calc"), ("speed = distance ÷ time = 100 ÷ 20", None)], "2.9 b", "L2–L3"),
    mcq("I4", "both", "A matatu travels 30 km in 30 minutes at a steady speed. What is its speed in kilometres per hour (km/h)?",
        [("1 km/h", "M3"), ("60 km/h", None), ("900 km/h", "M3"), ("15 km/h", "calc")], "2.9 b", "L3, L13"),
    mcq("I5", "both", "A bus speeds up steadily from rest to 20 m/s in 10 seconds. What is its acceleration?",
        [("0.5 m/s²", "M2"), ("10 m/s²", "calc"), ("2 m/s²", None), ("20 m/s²", "M9")], "2.9 b", "L3"),
    mcq("I6", "core", "A car slows down steadily from 20 m/s to rest in 5 seconds. What is its acceleration?",
        [("−4 m/s²", None), ("4 m/s²", "M4"), ("−0.25 m/s²", "M2"), ("−100 m/s²", "M2")], "2.9 b", "L3"),
    mcq("I7", "ess", "A runner’s speed changes steadily from 2 m/s to 14 m/s in 4 seconds. What is her acceleration?",
        [("12 m/s²", "M2"), ("3 m/s²", None), ("1/3 m/s²", "M2"), ("14 m/s²", "M9")], "2.9 b", "L3"),
    tf("I8", "ess", "Decide whether each statement is True or False.",
       [("A runner who runs one full lap of a 400 m track and stops at the start has run a distance of 400 m.", "T", "M1"),
        ("A car that travels 90 km in 3 hours has an average speed of 270 km/h.", "F", "M2"),
        ("A bus moving at a steady 60 km/h is not accelerating.", "T", "M9"),
        ("A cyclist who rides 12 km in 30 minutes has an average speed of 6 km/h.", "F", "M3")], "2.9 a, b", "L1–L3"),
    # ---- Section: graphs
    mcq("I9", "both", "A matatu’s displacement from Nakuru is 0 km at 0 minutes, 6 km at 10 minutes, 10 km at 20 minutes and 12 km at 30 minutes. The points are joined by straight lines on a displacement–time graph. In which 10-minute period was the matatu moving fastest?",
        [("0 to 10 minutes", None), ("10 to 20 minutes", "calc"), ("20 to 30 minutes", "M6"), ("It moved at the same speed throughout", "M6")], "2.9 d", "L4–L7"),
    mcq("I10", "core", "On a displacement–time graph, a straight line passes through the points (20 min, 12 km) and (40 min, 22 km). What is the velocity, in km per minute, from the gradient of this line?",
        [("0.25 km/min", "calc"), ("0.5 km/min", None), ("0.55 km/min", "M6"), ("2 km/min", "M2")], "2.9 d", "L6"),
    mcq("I11", "core", "Which part of a velocity–time graph gives the acceleration of a body?",
        [("The area under the line", "M6"), ("The height of the line at the end", "M9"), ("The total time shown on the graph", "calc"), ("Its gradient (steepness)", None)], "2.9 f", "L9"),
    mcq("I12", "core", "A velocity–time graph rises steadily from 0 m/s to 12 m/s in 4 seconds, then stays at 12 m/s for 6 seconds. How far does the body travel in the 10 seconds?",
        [("12 m", "M6"), ("72 m", "M7"), ("96 m", None), ("120 m", "M7")], "2.9 f", "L10"),
    # ---- Section: relative speed
    mcq("I13", "both", "A car travelling at 90 km/h follows a bus travelling at 60 km/h in the same direction on a straight road. At what rate is the car closing the gap, in km/h?",
        [("150 km/h", "M8"), ("15 km/h", "calc"), ("60 km/h", "calc"), ("30 km/h", None)], "2.9 g", "L11"),
    mcq("I14", "core", "A cyclist and a walker start 40 m apart and move towards each other along a path, the cyclist at 6 m/s and the walker at 2 m/s. After how many seconds do they meet?",
        [("5 s", None), ("10 s", "M8"), ("20 s", "calc"), ("2 s", "calc")], "2.9 g", "L11"),
    mcq("I15", "ess", "A car travelling at 50 km/h and a lorry travelling at 40 km/h drive towards each other on a straight road. At what rate are they closing the gap between them?",
        [("10 km/h", "M8"), ("45 km/h", "calc"), ("90 km/h", None), ("2 000 km/h", "M2")], "2.9 g", "L11"),
    # ---- Always / Sometimes / Never
    asn("S1", "both", "The distance travelled by a body is the same as its displacement.", "Sometimes", "M1", "Understanding check (2.9 a)", "L1"),
    asn("S2", "both", "A body moving at a constant velocity in a straight line has zero acceleration.", "Always", "M9", "Understanding check (2.9 b)", "L3, L9"),
    asn("S3", "core", "A horizontal line on a displacement–time graph shows that the body is moving at a steady speed.", "Never", "M5", "Understanding check (2.9 d)", "L4, L6"),
    asn("S4", "core", "A straight line sloping downwards on a displacement–time graph shows that the body is slowing down.", "Never", "M4", "Understanding check (2.9 d)", "L6"),
    asn("S5", "ess", "A runner who runs a lap of a track and finishes at the starting point has run a distance of zero.", "Never", "M1", "Understanding check (2.9 a)", "L1"),
    # ---- Who is right
    mcq("W1", "both", "Who is right?",
        [("Achieng", "M3"), ("Kiprop", None), ("Both of them", "M3"), ("Neither of them", "calc")], "2.9 b", "L13"),
    w2("W2", "both", "2.9 b", "L13"),
]

SECTIONS_CORE = [("Distance, Speed and Acceleration", ["I1", "I2", "I3", "I4", "I5", "I6"]),
                 ("Graphs", ["I9", "I10", "I11", "I12"]),
                 ("Relative Speed", ["I13", "I14"]),
                 ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                 ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Distance, Speed and Acceleration", ["I1", "I2", "I3", "I4", "I5", "I7", "I8"]),
                ("Graphs and Relative Speed", ["I9", "I13", "I15"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S5"]),
                ("Who Is Right?", ["W1", "W2"])]

NUM = {"I2": [5, 0.2, 2000, 80], "I4": [1, 60, 900, 15], "I5": [0.5, 10, 2, 20], "I6": [-4, 4, -0.25, -100], "I7": [12, 3, 1 / 3, 14],
       "I10": [0.25, 0.5, 0.55, 2], "I12": [12, 72, 96, 120], "I13": [150, 15, 60, 30], "I14": [5, 10, 20, 2], "I15": [10, 45, 90, 2000]}

def CHECKS():
    from fractions import Fraction as F
    assert F(100, 20) == 5 and F(20, 100) == F(1, 5) and 100 * 20 == 2000 and 100 - 20 == 80
    assert F(30, 1) / F(30, 60) == 60 and 30 / 30 == 1 and 30 * 30 == 900
    assert (20 - 0) / 10 == 2 and 20 - 10 == 10 and 10 / 20 == 0.5
    assert (0 - 20) / 5 == -4 and -5 / 20 == -0.25 and -20 * 5 == -100
    assert (14 - 2) / 4 == 3 and 14 - 2 == 12 and F(4, 12) == F(1, 3)
    g = [(6 - 0) / 10, (10 - 6) / 10, (12 - 10) / 10]; assert g == [0.6, 0.4, 0.2] and g.index(max(g)) == 0
    assert (22 - 12) / (40 - 20) == 0.5 and 22 / 40 == 0.55 and (40 - 20) / (22 - 12) == 2 and (22 - 12) / 40 == 0.25
    assert 0.5 * 4 * 12 + 12 * 6 == 96 and 12 * 6 == 72 and 12 * 10 == 120 and 0.5 * 4 * 12 == 24
    assert 90 - 60 == 30 and 90 + 60 == 150
    assert 40 / (6 + 2) == 5 and 40 / (6 - 2) == 10 and 40 / 2 == 20
    assert 50 + 40 == 90 and 50 - 40 == 10 and 50 * 40 == 2000
    assert 90 / 3 == 30 and 12 / 0.5 == 24
    # W1 journey: 60 km in 1 h, 30 min stop, 30 km in 1 h
    assert (60 + 30) / (1 + 0.5 + 1) == 36 and (60 + 30) / (1 + 1) == 45 and 36 * 2.5 == 90

HOW = ["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
       "“Which working…?” (I3) shows whether a right answer came from the right method.",
       "True / False (I8, Essential only) checks four statements about distance, speed, acceleration and units.",
       "Graph questions (I9 to I12) give the points of a graph in words; I9, I10 and I12 also print the graph as a small sketch (teacher reply r3 #8). Learners read the graph; they do not draw one.",
       "Always / Sometimes / Never (Section 4 on Core, Section 3 on Essential) tests understanding, not procedure.",
       "Who is right? (W1, W2) is the only written answer. It uses the whole-journey average speed of a matatu that stops on the way."]

NOTES = [
    ("Section: Distance, speed and acceleration", "Whether learners tell distance from displacement, use speed = distance ÷ time with matching units, and find acceleration = change in velocity ÷ time, including a negative value for slowing down (I6, Core).",
     "Mixing distance and displacement (M1); the formula upside down or without the division (M2); minutes used where hours are needed (M3); a slowing body given a positive acceleration (M4); the final velocity given as the acceleration (M9).",
     "Lessons 1 to 3. Use the race and marathon data again, and always say the unit with the number."),
    ("Section: Graphs (Core, and I9 on Essential)", "Whether learners read speed from the steepness of a displacement–time line (I9, I10), say what gives acceleration on a velocity–time graph (I11) and find distance as an area (I12).",
     "Speed taken from how high a line is (M6); the gradient found with only one point (M6); the area worked as top velocity × the whole time, or the rectangle only (M7).",
     "Lessons 4 to 7 (displacement–time) and 9 to 10 (velocity–time). Ask learners to find the gradient between TWO points, and to split the area into a triangle and a rectangle."),
    ("Section: Relative speed", "Whether learners subtract the speeds for the same direction (I13) and add them for bodies moving towards each other (I14, I15).",
     "Speeds added for the same direction, or subtracted for opposite directions (M8).",
     "Lesson 11. Draw the two bodies on the board and ask: “Is the gap closing faster or slower than each body alone?”"),
    ("Always / Sometimes / Never", "Understanding behind the procedures. Core: S1 “Sometimes”, S2 “Always”, S3 “Never”, S4 “Never”. Essential: S1 “Sometimes”, S2 “Always”, S5 “Never”.",
     "S1: learners who say “Always” have only met straight out-and-back journeys that start and end at the same place (M1). S3: a flat displacement–time line is a body at rest (M5). S4: a downward line is a body returning, not slowing (M4). S2: a fast but steady body does accelerate (M9).",
     "Ask: “Can you find a journey that breaks the rule?” (a walk to the market and back for S1)."),
    ("Who Is Right?", "Whether learners can find the error in a whole-journey average speed and check a result.",
     "Learners who choose Achieng or “Both” leave the stop out of the total time (M3).",
     "Lesson 13: the average speed of a journey uses the total time, including any stop. Check by speed × time = distance.")]

COVER_ROWS = [
    ["a) explain distance, displacement, speed, velocity and acceleration", "L1–L3", "Yes", "I1, I8, S1, S5"],
    ["b) determine velocity and acceleration in different situations", "L2, L3, L13", "Yes", "I2–I8, S2, W1, W2"],
    ["c) draw a displacement–time graph", "L4, L5", "NO: drawing cannot be tested on paper. The points are given and learners reason from them.", "—"],
    ["d) interpret a displacement–time graph", "L4–L7", "Yes (points given in words and sketched)", "I9, I10, S3, S4"],
    ["e) draw a velocity–time graph", "L8, L9", "NO: drawing is not tested on paper.", "—"],
    ["f) interpret a velocity–time graph", "L9, L10", "Yes (Core; points given in words, I12 sketched)", "I11, I12"],
    ["g) determine relative speed of two moving bodies", "L11", "Yes", "I13, I14, I15"],
    ["h) appreciate the use of linear motion", "L1–L13", "Not scored (an attitude)", "—"]]

INVENTED = [
    ["I1", "6 km east and 6 km back", "Distance 12 km, displacement 0. Distractors: 0 and 12 (swapped), 12 and 12, 6 and 6 (outward leg only)."],
    ["I2", "100 m in 20 s", "100 ÷ 20 = 5 m/s. 0.2 (20 ÷ 100), 2 000 (100 × 20), 80 (100 − 20)."],
    ["I3", "same data", "distance ÷ time is right; the three wrong workings match the three wrong values of I2."],
    ["I4", "30 km in 30 minutes", "30 ÷ 0.5 h = 60 km/h. 1 (30 ÷ 30), 900 (30 × 30), 15 (30 ÷ 2)."],
    ["I5", "0 to 20 m/s in 10 s", "20 ÷ 10 = 2 m/s². 0.5 (10 ÷ 20), 10 (20 − 10), 20 (the final velocity)."],
    ["I6", "20 m/s to rest in 5 s", "(0 − 20) ÷ 5 = −4 m/s². 4 (sign), −0.25 (5 ÷ 20), −100 (20 × 5)."],
    ["I7", "2 m/s to 14 m/s in 4 s", "12 ÷ 4 = 3 m/s². 12 (no division), 1/3 (4 ÷ 12), 14 (final velocity)."],
    ["I8", "400 m lap; 90 km in 3 h; 60 km/h steady; 12 km in 30 min", "T (distance 400 m); F (30 km/h); T (a = 0); F (24 km/h). Keys T F T F."],
    ["I9", "0, 6, 10, 12 km at 0, 10, 20, 30 min", "Gradients 0.6, 0.4, 0.2 km/min: fastest in 0 to 10 minutes. 20 to 30 is the highest point but the gentlest line."],
    ["I10", "(20, 12) and (40, 22)", "(22 − 12) ÷ (40 − 20) = 0.5 km/min. 0.55 (22 ÷ 40), 2 (20 ÷ 10), 0.25 (10 ÷ 40)."],
    ["I11", "none", "The gradient. Area (M6), final height (M9), total time (slip)."],
    ["I12", "0 to 12 m/s in 4 s, then 12 m/s for 6 s", "½ × 4 × 12 + 12 × 6 = 24 + 72 = 96 m. 12 (a height), 72 (rectangle only), 120 (12 × 10)."],
    ["I13", "90 km/h and 60 km/h, same direction", "90 − 60 = 30 km/h. 150 (sum), 15 and 60 (slips)."],
    ["I14", "40 m, 6 m/s and 2 m/s towards each other", "40 ÷ (6 + 2) = 5 s. 10 s (40 ÷ (6 − 2)), 20 s (40 ÷ 2), 2 s (slip)."],
    ["I15", "50 km/h and 40 km/h towards each other", "50 + 40 = 90. 10 (difference), 45 (mean), 2 000 (product)."],
    ["S1 to S5", "distance and displacement; a = 0; flat line; downward line; a lap", "S1: Sometimes (a straight one-way walk: equal; out and back: not). S2: Always. S3: Never (flat = at rest). S4: Never (a downward straight line is constant velocity back towards the start). S5: Never (a lap is 400 m, not 0)."],
    ["W1, W2", "60 km in 1 h, 30-minute stop, 30 km in 1 h", "Kiprop: 90 ÷ 2.5 = 36 km/h. Achieng: 90 ÷ 2 = 45 km/h leaves the 30-minute stop out. Check: 36 × 2.5 = 90."]]

def ASSUMPTIONS(C, cl, el):
    return [
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK (Essential scope): there are NO Essential Mathematics lesson plans for Linear Motion in the repository (generators/data has essmath_* files for other sub-strands only). The Essential paper is therefore built from the Core lessons’ simplest ideas: distance and displacement, speed, acceleration with positive values only, one displacement–time reading (I9, steepness) and relative speed in both directions. Essential does NOT get the negative acceleration item (I6), the gradient from two points (I10), the velocity–time items (I11, I12) or the time-to-meet item (I14). The Essential-only items I7, I8, I15 and S5 are new and stay inside that scope; the leads must confirm what Essential learners are taught.",
        f"ASSUMPTION: size. Guide v0.4 says circled lines must be at least 85% of points and the written item is 3 points, so at least 17 circled lines are needed. Core has {cl} circled lines (+ W2 = {cl + 3} points) in about 35 minutes; Essential has {el} (+ W2 = {el + 3}) in 30 minutes. This equals the pilot math_1_2 density. Linear Motion has 13 lessons but the test stays the same size as the 8-lesson sets, so lessons 8 and 12 are not reached.",
        "ASSUMPTION: timing has NOT been tested with learners. Claude’s estimate is about 25 to 30 minutes for Core and 20 to 25 minutes for Essential. Teachers should take each paper and record the time before any set goes to schools.",
        "Pretest and posttest are identical, taken before Lesson 1 and after Lesson 13.",
        "No calculators or tables (Mark, 7 December 2026). Every number is hand-friendly (divisions come out exactly, or to one simple decimal).",
        "Graphs: drawing a graph is not tested on paper (outcomes c and e). Graph questions give the points in words and say “joined by straight lines”, as the build guide allows; since teacher reply r3 #8, I9, I10 and I12 also print the graph as a small black-and-white sketch.",
        "Formulas and meanings GIVEN: none. Speed = distance ÷ time, acceleration = change in velocity ÷ time, closing speed and the area under a velocity–time graph are recalled, because KICD outcomes b, f and g are about using them. The only given definition is “gradient from two points” wording in I10 (“from the gradient of this line”).",
        "Exactly ONE written item (W2, 3 points): 1 for naming the mistake (the stop left out), 1 for the reason (the average speed uses all the time, including the stop), 1 for a check (speed × time = distance).",
        "Real-life contexts: a boda-boda ride, a matatu from Nakuru, a car and a bus, a lorry, a cyclist and a walker. Names Achieng and Kiprop are the unit’s own group names.",
        "Notation: units written out (m/s, km/h, km/min); the minus sign is the true minus; fractions on one line (1/3); superscript 2 in m/s²; thousands with a space (2 000).",
        "Levels: for the first section (distance, speed and acceleration) and the whole paper; the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions."]

JUDGE = [
    "Essential scope (Section 5): which of distance and displacement, speed, acceleration (positive only), reading a displacement–time graph and relative speed are taught to Essential learners? Is relative speed in the Essential syllabus at all?",
    "I9, I10 and I12 now print a small drawn graph (teacher reply r3 #8). Are the sketches clear?",
    "I6 (negative acceleration −4 m/s²): taught in Lesson 3, but is a negative answer expected of every Core learner?",
    "I14 uses m/s and a 40 m gap (cyclist and walker); the unit’s relative-speed lesson uses km/h and road examples. Keep, or change to km/h?",
    "W2: is the 3-point rubric (name, reason, check) easy to mark?",
    "Time check: take each paper yourself; on first use record how long learners really took."]

PROBLEMS = [
    "1. Units and time. Lesson 11 mixes km/h with a gap in km and a time in minutes, and Lesson 13 names “forgetting to convert minutes to hours” and “leaving out the stationary period” as common errors. The test checks these once each (I4, W1; M3).",
    "2. Illustrative data. Lesson 9 labels the SGR velocity values “illustrative”. They are not used as test data.",
    "3. Homework. Lesson 13 sets its Question 5 (graph interpretation about Runner B) as homework. It is the unit’s own task and is not tested.",
    "4. Curved lines. Lessons 4 to 7 only meet straight-line segments, so no item uses a curved graph; the unit leaves “What if the line is curved?” open.",
    "5. KICD outcome h (“appreciate the use of linear motion”) is an attitude and is not tested.",
    "6. Lessons 8 and 12 (drawing velocity–time graphs; the full marathon explanation) are not reached by any question, because drawing is not tested on paper and the explanation is the unit’s own task."]

JUDGE_NOTE = None

cfg = dict(
    ROOT=ROOT, MODULE=MODULE, UNIT_ID="ARES-U-S0GV4AQ2", PFX="Mathematics_Linear_Motion_", TITLE_SUB="Linear Motion", KICD="2.9", FOLDER="SS2.9_Linear_Motion",
    HEADER="Grade 10 Mathematics · Linear Motion · Pre/Post Assessment v3 (pilot draft)",
    OUT=ROOT + "data/pre_post_assessments/Mathematics_Linear_Motion_v3/",
    CODES_JSON=ROOT + "data/cfu_pilot_2026-12-06/source/prepost_v3_math_2_9_codes.json",
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, CHECKS=CHECKS,
    ESS_NOTE="The Essential paper leaves out the negative-acceleration, gradient-from-two-points and velocity–time questions (see the Build Log: Essential scope is assumed).",
    NOT_TESTED="Not tested on paper: drawing a displacement–time or velocity–time graph (Lessons 4, 5, 8). Drawing is a hands-on skill; check it during the lessons.",
    HOW=HOW, MAP_NOTE="Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 2.9 (a to h). Lesson numbers are the lessons of the 13-lesson unit (Lessons 1 to 13). Lessons 8 and 12 have no question (see the Build Log). Essential lesson numbers are not shown: the Maths leads will add them.",
    NOTES=NOTES, LEVEL_SECS=[("Distance, speed and acceleration, Core", 6), ("Distance, speed and acceleration, Essential", 10)],
    W1_INTRO="A matatu travels 60 km in 1 hour, stops for 30 minutes, then travels 30 km in 1 hour. Two learners find its average speed for the whole journey.",
    W1_COLS=[("Achieng’s working", ["Total distance = 60 + 30 = 90 km", "Time moving = 1 + 1 = 2 hours", "Average speed = 90 ÷ 2 = 45 km/h"]),
             ("Kiprop’s working", ["Total distance = 60 + 30 = 90 km", "Total time = 1 + 0.5 + 1 = 2.5 hours", "Average speed = 90 ÷ 2.5 = 36 km/h"])],
    W2_RUBRIC=["1 point: says Achieng left the 30-minute stop out of the time (used 2 hours instead of 2.5 hours).",
               "1 point: gives the reason: the average speed of a whole journey uses the total time, including the time stopped.",
               "1 point: shows a check, e.g. 36 × 2.5 = 90 km, the total distance, but 45 × 2.5 = 112.5 km, which is too far."],
    KICD_NOTE=None,
    COVER_INTRO="The KICD design for 2.9 has eight outcomes (a to h), listed in the unit as UNIT.learningOutcomes. Drawing graphs (c, e) cannot be tested on paper, so the questions give the points of each graph in words (and, since teacher reply r3 #8, a sketch of the graph). No calculators or tables are used.",
    COVER_ROWS=COVER_ROWS,
    SECTION_LINE="Sections in order: Distance, Speed and Acceleration (diagnostic multiple choice, “Which working…?” I3, a True/False set I8 on Essential), Graphs, Relative Speed (Core and Essential), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    CODE_NOTE="Nine misconception codes (M1 to M9) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. M1, M3, M4, M5 and M8 follow errors the unit names or builds against (Lesson 1 distance against displacement; Lesson 6 the downward slope and the flat line; Lesson 13 minutes and hours, the stop, and adding instead of subtracting); M6 and M7 follow from the graph lessons (4 to 10); M2 (formula turned round) and M9 (acceleration read as velocity) are common slips on the same ideas and are NOT named in the unit.",
    TYPES_NOTE="Question types follow the build guide: diagnostic multiple choice, “Which working…?” (I3), a True/False set (I8, Essential only), Always / Sometimes / Never (key set has Sometimes AND Always or Never on both papers), Who Is Right? (W1 and W2).",
    REAL_LIFE="Real-life items: I1 (boda-boda), I4 (matatu), I9 (matatu from Nakuru), I13 (car and bus), I14 (cyclist and walker), I15 (car and lorry), W1 (matatu with a stop). A real-life item is not forced elsewhere.",
    PROBLEMS=PROBLEMS, ASSUMPTIONS=ASSUMPTIONS, INVENTED=INVENTED, JUDGE=JUDGE,
    ESS_FILES="No Essential lesson plan for Linear Motion exists (no essmath_2_9_data.js); essmath_* files exist only for other sub-strands (e.g. essmath_2_8 Commercial Arithmetic 1, essmath_3_1 Statistics I). The Essential scope here is therefore an ASSUMPTION (Section 5).",
    LESSON_MAP_NOTE="Lessons-covered map. Reached: Lessons 1 to 7, 9, 10, 11 and 13. NOT reached by any question: Lesson 8 (drawing velocity–time graphs: drawing is not tested on paper) and Lesson 12 (consolidation: the full marathon explanation is the unit’s own task). Lessons 4, 5 and 7 are reached only through the shared displacement–time items (I9, I10, S3).",
    GUIDE_ISSUES=[
        "1. The guide asks for “graphs described in words”, but not how many points may be listed. This set lists three or four points per graph (I9, I10, I12). A rule of at most four points would help.",
        "2. The guide says Essential items must be taught to Essential learners, but for a sub-strand with no Essential lesson plan (math_2_9) there is nothing to check against. The guide should say who decides the Essential scope.",
        "3. For long units (13 and 16 lessons) the guide keeps the 8-lesson size. Some lessons then have no question. The guide should say that this is accepted, or add a line count for long units.",
        "4. M-codes: the guide allows at most 9; this unit needs all nine, so no room is left for a unit-specific error (for example sign errors in relative speed).",
        "5. The 85% rule and the 35% letter rule are tight for papers with few lettered lines (Essential here: 9 lettered lines, so at most 3 of one letter)."],
)

if __name__ == "__main__":
    build(cfg)
