#!/usr/bin/env python3
"""Build Mathematics_Statistics_I_v3 (module math_3_1, unit ARES-U-D3NRZH7V): one test for the sub-strand, a Core paper (about 35 min) and an
Essential paper (30 min) sharing questions under the same codes. Layout, question types and rules: PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4.docx
and the pilot builder prepost_v3_math_1_2.py (via prepost_v3_math_lib.py). All questions are new; the unit's own Thika Road data are not used.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v3_math_3_1.py   (from repo root; python-docx from venv)"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prepost_v3_math_lib import mcq, tf, asn, w2, build

ROOT = "/home/markk/ares/cbe-generation-system/"
MODULE = "math_3_1"
raw = subprocess.run(["node", "-e", f"const m=require('{ROOT}generators/data/{MODULE}_data.js');console.log(JSON.stringify(m.LESSONS.map(x=>[x.number,x.lessonId,x.title])))"], capture_output=True, text=True, check=True).stdout
LESSONS = [tuple(x) for x in json.loads(raw)]

CODES = [
    ("M1", "Ignores the frequencies in a frequency table: adds the listed values and divides by the number of rows, counts rows instead of learners, or forgets to divide at the end.", "Tables and mean"),
    ("M2", "Misreads a histogram: takes the frequency from the height of the bars alone (with unequal class widths the tallest bar is not the largest frequency), or thinks the area stands for the class width or the density.", "Histograms (Core)"),
    ("M3", "Finds the median without putting the values in order, or takes one of the two middle values instead of the mean of the two.", "Median"),
    ("M4", "Mixes up the measures: gives the highest frequency, the largest value, or the mean in place of the mode, the median or the range.", "Mode, median, range"),
    ("M5", "Treats an opinion or a judgement as data, or chooses a source that cannot give the facts needed.", "Collecting data"),
    ("M6", "Uses a class limit (or the class width) instead of the midpoint of the class, when estimating a mean from grouped data or plotting a frequency polygon.", "Grouped data (Core)"),
    ("M7", "Puts a boundary value in the wrong class (20 in 10 to <20), or in both classes.", "Grouped data (Core)"),
    ("M8", "Mixes up the position and the value of the median: gives n ÷ 2, or the middle row or class of the table, as the median.", "Median"),
    ("M9", "Treats the mean as a typical value: expects it to be one of the data values, or thinks a few very large values cannot move it.", "Understanding"),
    ("calc", "An arithmetic slip, or an operation unrelated to the idea being tested.", "All"),
]

ITEMS = [
    # ---- Section 1: data, tables and averages
    mcq("I1", "both", "Which of these statements is data (a recorded fact or figure) rather than an opinion?",
        [("48 matatus stopped at the stage between 6 am and 7 am on Monday", None), ("The stage near our school is far too crowded and noisy for everyone", "M5"),
         ("The drivers at the stage are careless, so the road is unsafe for all", "M5"), ("The stage ought to be moved, because it is not a good place", "M5")], "3.1 a", "L1–L2"),
    mcq("I2", "both", "A class records how many days 20 learners were absent in a term. The days absent were 1, 2, 3, 4 and 5, and the number of learners for each was 6, 5, 4, 3 and 2 (so 6 learners were absent for 1 day, 5 learners for 2 days, and so on). How many learners are in this table altogether?",
        [("5 learners", "M1"), ("15 learners", "M1"), ("20 learners", None), ("50 days in total", "calc")], "3.1 b", "L3–L4"),
    mcq("I3", "both", "Use the table in I2. What is the mean number of days absent per learner?",
        [("2.0 days", "M4"), ("2.5 days", None), ("3.0 days", "M1"), ("10.0 days", "M1")], "3.1 c", "L5"),
    mcq("I4", "both", "Which working gives the correct answer to I3?",
        [("(1 + 2 + 3 + 4 + 5) ÷ 5", "M1"), ("(1×6 + 2×5 + 3×4 + 4×3 + 5×2) ÷ 5", "M1"), ("(1×6 + 2×5 + 3×4 + 4×3 + 5×2) ÷ 20", None),
         ("(1×6 + 2×5 + 3×4 + 4×3 + 5×2) ÷ (1 + 2 + 3 + 4 + 5)", "M1")], "3.1 c", "L5"),
    mcq("I5", "both", "Use the table in I2. What is the median number of days absent?",
        [("2", None), ("1", "M4"), ("3", "M8"), ("10", "M8")], "3.1 c", "L6"),
    mcq("I6", "both", "Eight passengers paid these fares in KSh, in the order they got on a matatu: 30, 60, 90, 50, 10, 60, 40, 60. What is the median fare?",
        [("KSh 50", "M4"), ("KSh 60", "M3"), ("KSh 30", "M3"), ("KSh 55", None)], "3.1 c", "L6"),
    mcq("I7", "both", "What is the mode of the fares in I6?",
        [("3 passengers", "M4"), ("KSh 90", "M4"), ("KSh 60", None), ("KSh 50", "M4")], "3.1 c", "L5–L6"),
    mcq("I8", "both", "What is the range of the fares in I6?",
        [("KSh 70", "calc"), ("KSh 90", "M4"), ("KSh 100", "calc"), ("KSh 80", None)], "3.1 c", "L6"),
    tf("I14", "ess", "Decide whether each statement is True or False.",
       [("The mode of the list 2, 5, 5, 7, 9 is 5.", "T", "M4"),
        ("The range of the list 4, 9, 12 is 12.", "F", "M4"),
        ("The median of the list 7, 2, 9, 4, 5 is 9.", "F", "M3"),
        ("Three learners scored 2 and five learners scored 6. The mean score of these eight learners is 4.5.", "T", "M1")], "3.1 c", "L5–L6"),
    # ---- Section 2: grouped data (Core)
    mcq("I9", "core", "The waiting times of 20 patients at a clinic are grouped into the classes (in minutes) 0 to <10, 10 to <20, 20 to <30 and 30 to <40. A patient waited exactly 20 minutes. Which class holds this time?",
        [("10 to <20", "M7"), ("20 to <30", None), ("Both 10 to <20 and 20 to <30", "M7"), ("30 to <40", "calc")], "3.1 b", "L7"),
    mcq("I10", "core", "The same 20 patients, by class in minutes: 0 to <10 has 5 patients, 10 to <20 has 6, 20 to <30 has 1 and 30 to <40 has 8. Which is the modal class?",
        [("30 to <40", None), ("8 patients", "M4"), ("10 to <20", "M4"), ("35", "calc")], "3.1 c", "L7"),
    mcq("I11", "core", "Use the table in I10. What is the estimated mean waiting time?",
        [("15 minutes", "M6"), ("20 minutes", "M1"), ("420 minutes", "M1"), ("21 minutes", None)], "3.1 c", "L8"),
    mcq("I12", "core", "Use the table in I10. The 20 waiting times are put in order. In which class are the 10th and 11th times, which give the median?",
        [("0 to <10", "calc"), ("10 to <20", None), ("20 to <30, the middle row", "M8"), ("30 to <40, the most patients", "M4")], "3.1 c", "L9"),
    mcq("I13", "core", "A histogram of waiting times has one column for 0 to <10 minutes holding 8 patients and one column for 10 to <30 minutes holding 12 patients. Which statement about the two columns is correct?",
        [("The 0 to <10 column is taller, although it holds fewer patients", None), ("The 10 to <30 column is taller, because it holds more patients", "M2"),
         ("The two columns are equally tall, because both classes hold patients", "M2"), ("The 10 to <30 column is exactly twice as tall as the 0 to <10 column", "calc")], "3.1 d, e", "L11"),
    # ---- Always / Sometimes / Never
    asn("S1", "both", "The mean of a list of numbers is one of the numbers in the list.", "Sometimes", "M9", "Understanding check (3.1 c)", "L5–L6"),
    asn("S2", "both", "If one number in a list is made much larger, the mean of the list gets larger.", "Always", "M9", "Understanding check (3.1 c)", "L5–L6"),
    asn("S3", "core", "In a histogram whose classes all have the same width, the tallest bar is the class with the most observations.", "Always", "M2", "Understanding check (3.1 e)", "L10"),
    asn("S4", "both", "A frequency table shows the shoe size of each learner in a class. The mode is the number of learners who have the most common shoe size.", "Never", "M4", "Understanding check (3.1 c)", "L5"),
    asn("S5", "ess", "The median of a list of numbers is one of the numbers in the list. (For an even number of values, the median is the mean of the two middle values.)", "Sometimes", "M3", "Understanding check (3.1 c)", "L6"),
    # ---- Who is right
    mcq("W1", "both", "Who is right?",
        [("Kiprop", "M1"), ("Njeri", None), ("Both of them", "M1"), ("Neither of them", "calc")], "3.1 c", "L5"),
    w2("W2", "both", "3.1 c", "L5"),
]

SECTIONS_CORE = [("Data, Tables and Averages", ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8"]),
                 ("Grouped Data and Histograms", ["I9", "I10", "I11", "I12", "I13"]),
                 ("Always, Sometimes or Never True?", ["S1", "S2", "S3", "S4"]),
                 ("Who Is Right?", ["W1", "W2"])]
SECTIONS_ESS = [("Data, Tables and Averages", ["I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "I14"]),
                ("Always, Sometimes or Never True?", ["S1", "S2", "S4", "S5"]),
                ("Who Is Right?", ["W1", "W2"])]

NUM = {"I2": [5, 15, 20, 50], "I3": [2, 2.5, 3, 10], "I5": [2, 1, 3, 10], "I6": [50, 60, 30, 55], "I7": [3, 90, 60, 50],
       "I8": [70, 90, 100, 80], "I11": [15, 20, 420, 21]}

def CHECKS():
    from statistics import mean, median
    xs, fs = [1, 2, 3, 4, 5], [6, 5, 4, 3, 2]
    assert sum(fs) == 20 and sum(x * f for x, f in zip(xs, fs)) == 50 and 50 / 20 == 2.5 and sum(xs) / 5 == 3 and 50 / 5 == 10
    assert (1 * 6 + 2 * 5 + 3 * 4 + 4 * 3 + 5 * 2) == 50 and sum(xs) == 15 and 20 / 5 == 4
    raw_ = [x for x, f in zip(xs, fs) for _ in range(f)]; assert median(raw_) == 2 and min(raw_) == 1 and max(fs) == 6 and 20 / 2 == 10 and xs[2] == 3
    fares = [30, 60, 90, 50, 10, 60, 40, 60]; s = sorted(fares)
    assert s == [10, 30, 40, 50, 60, 60, 60, 90] and median(fares) == 55 and mean(fares) == 50 and max(set(fares), key=fares.count) == 60 and fares.count(60) == 3
    assert max(fares) - min(fares) == 80 and fares[3] == 50 and fares[4] == 10 and (fares[3] + fares[4]) / 2 == 30 and max(fares) + min(fares) == 100 and max(fares) - 20 == 70
    # grouped table: 0-<10:5, 10-<20:6, 20-<30:1, 30-<40:8
    f = [5, 6, 1, 8]; mid = [5, 15, 25, 35]; low = [0, 10, 20, 30]
    assert sum(f) == 20 and sum(m * k for m, k in zip(mid, f)) == 420 and 420 / 20 == 21 and sum(low) / 4 == 15 and sum(mid) / 4 == 20
    cum = [5, 11, 12, 20]; assert cum[0] < 10 <= cum[1] and cum[0] < 11 <= cum[1] and f.index(max(f)) == 3
    assert 8 / 10 == 0.8 and 12 / 20 == 0.6 and 0.8 > 0.6
    # TF
    assert sorted([2, 5, 5, 7, 9]).count(5) == 2 and max([4, 9, 12]) - min([4, 9, 12]) == 8 and median([7, 2, 9, 4, 5]) == 5 and (3 * 2 + 5 * 6) / 8 == 4.5
    # W1 goals table
    g, m = [1, 2, 3, 4, 5], [3, 3, 2, 1, 1]
    assert sum(m) == 10 and sum(a * b for a, b in zip(g, m)) == 24 and 24 / 10 == 2.4 and sum(g) / 5 == 3
    # S1 Sometimes (mean 2.5 not in 1,2,3,4; mean 2 in 1,2,3), S2 Always (adding to one value raises sum)
    assert mean([1, 2, 3, 4]) == 2.5 and mean([1, 2, 3]) == 2 and mean([1, 2, 30]) > mean([1, 2, 3])

HOW = ["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong.",
       "“Which working…?” (I4) shows whether a right mean came from the right method.",
       "True / False (I14, Essential only) checks four statements about mode, range, median and the mean of two groups of scores.",
       "Tables are written in a sentence, so no drawing or table-reading is needed. Grouped data (Section 2) are on Core only.",
       "Always / Sometimes / Never (Section 3 on Core, Section 2 on Essential) tests understanding, not procedure.",
       "Who is right? (W1, W2) is the only written answer. It uses the mean from a frequency table (goals scored by a school team)."]

NOTES = [
    ("Section 1: Data, tables and averages", "Whether learners tell data from opinion (I1), use the frequencies in a table (I2, I3, I4), find the median of a table and of a list of eight values (I5, I6), and the mode and range (I7, I8).",
     "Counting rows instead of learners, or averaging the listed values (M1); the median read off an unordered list or as one middle value (M3); n ÷ 2 or the middle row given as the median (M8); the highest frequency or largest value given as the mode or range (M4); an opinion taken as data (M5).",
     "Lessons 1 to 6. Re-do the table from the class’s own count: add a ‘frequency × value’ column and divide by the total frequency."),
    ("Section 2: Grouped data and histograms (Core only)", "Whether learners place a boundary value in the right class (I9), find the modal class (I10), estimate the mean from midpoints (I11), find the class that holds the median (I12) and read a histogram with unequal class widths (I13).",
     "20 put in the class that ends at 20, or in both classes (M7); a class limit used in place of the midpoint (M6); the frequency given as the modal class (M4); the middle class of the table taken as the median class (M8); the taller bar read as the larger frequency (M2).",
     "Lessons 7, 8, 9 and 11. Write the class as ‘20 to <30’ and ask: does 20 belong here? Show that area, not height, stands for frequency when widths differ."),
    ("Always / Sometimes / Never", "Understanding behind the procedures. Core: S1 “Sometimes”, S2 “Always”, S3 “Always”, S4 “Never”. Essential: S1 “Sometimes”, S2 “Always”, S4 “Never”, S5 “Sometimes”.",
     "S1 and S2: learners who think the mean is always typical (M9). S4: the highest frequency taken as the mode (M4). S3: only true when the class widths are equal (M2). S5: the median is the mean of two values when the list has an even number of values (M3).",
     "Ask: “Can you find a list that breaks the rule?” (1, 2, 3, 4 for S1; the fares 10, 30, 40, 50, 60 for S5)."),
    ("Who Is Right?", "Whether learners can find the error in a mean from a frequency table and check a result.",
     "Learners who choose Kiprop or “Both” average the listed values and ignore how many matches each goal count had (M1).",
     "Lesson 5: multiply each value by its frequency, add, and divide by the total frequency. Check: mean × total frequency = the sum.")]

COVER_ROWS = [
    ["a) collect data from real-life sources", "L1–L2", "Yes (data or opinion; the best source is a unit task)", "I1"],
    ["b) draw a frequency distribution table for grouped and ungrouped data", "L3, L4, L7", "Partly: tables are read, not drawn. Total, and the class for a boundary value, are tested.", "I2, I9"],
    ["c) determine mean, mode and median of grouped and ungrouped data", "L5, L6, L8, L9", "Yes: ungrouped (both papers); grouped mean and median class (Core)", "I3–I8, I10–I12, I14, S1, S2, S4, S5, W1, W2"],
    ["d) represent data using histograms and frequency polygons", "L10–L13", "NO: drawing cannot be tested on paper (the histogram is read in I13).", "I13"],
    ["e) interpret data from histograms and frequency polygons", "L10–L12", "Partly (Core): equal-width tallest bar and unequal widths; frequency polygons are not tested.", "I13, S3"],
    ["f) promote data collection, organisation and representation for informed decision making", "L14–L15", "Not scored (an attitude)", "—"]]

INVENTED = [
    ["I1", "48 matatus at a stage, 6 to 7 am", "A recorded count is data; the other three are judgements (opinions)."],
    ["I2 to I5", "days absent 1 to 5; learners 6, 5, 4, 3, 2", "Total 20. Sum of days = 6 + 10 + 12 + 12 + 10 = 50, mean 2.5. Wrong: 5 (rows), 15 (1+2+3+4+5), 50 (the sum), 2 (the median), 3 (15 ÷ 5), 10 (50 ÷ 5). Median: 10th and 11th are both 2 (cumulative 6, 11); 1 is the mode, 3 the middle row, 10 is n ÷ 2."],
    ["I6 to I8", "fares 30, 60, 90, 50, 10, 60, 40, 60 KSh", "Ordered 10, 30, 40, 50, 60, 60, 60, 90. Median (50 + 60) ÷ 2 = 55; mode 60 (3 times); range 90 − 10 = 80; mean 400 ÷ 8 = 50. Wrong: 50 (mean), 60 (one middle value), 30 (unordered 4th and 5th: 50 and 10), 3 (frequency), 90 (largest)."],
    ["I9 to I12", "waiting times of 20 patients: 5, 6, 1, 8 in classes 0 to <10 … 30 to <40", "20 belongs in 20 to <30. Modal class 30 to <40 (8). Mean: midpoints 5, 15, 25, 35: 25 + 90 + 25 + 280 = 420; 420 ÷ 20 = 21. Median class: cumulative 5, 11, 12, 20, so the 10th and 11th are in 10 to <20. Wrong: 15 (mean of the lower limits), 20 (mean of the midpoints), 420 (not divided)."],
    ["I13", "8 patients in a width-10 class; 12 in a width-20 class", "Heights as frequency density: 8 ÷ 10 = 0.8 and 12 ÷ 20 = 0.6, so the first bar is taller."],
    ["I14", "lists 2, 5, 5, 7, 9; 4, 9, 12; 7, 2, 9, 4, 5; scores", "Mode 5 (T); range 8, not 12 (F); median 5, not 9 (F); (3 × 2 + 5 × 6) ÷ 8 = 36 ÷ 8 = 4.5 (T). Keys T F F T."],
    ["S1 to S5", "mean in the list; one value larger; equal-width histogram; mode; median", "S1: mean of 1, 2, 3 is 2 (in the list) but of 1, 2, 3, 4 is 2.5 (not). S2: the sum rises, the count stays. S3: equal widths, height is proportional to frequency. S4: the mode is a value, not a frequency. S5: 5 in 3, 5, 7 but 4 in 3, 5."],
    ["W1, W2", "goals 1 to 5; matches 3, 3, 2, 1, 1", "Njeri: (3 + 6 + 6 + 4 + 5) ÷ 10 = 24 ÷ 10 = 2.4. Kiprop: 15 ÷ 5 = 3 (ignores the matches). Check: 2.4 × 10 = 24 goals."]]

def ASSUMPTIONS(C, cl, el):
    return [
        "ASSUMPTION FOR THE MATHS LEADS TO CHECK (Essential scope): the Essential plan essmath_3_1_data.js (11 lessons) teaches ungrouped data only: ungrouped frequency tables, the mean, median and mode of ungrouped data, and bar graphs, line graphs and pie charts. The Essential paper therefore has NO grouped-data questions (I9 to I13, S3 are Core only). The Essential lessons’ overviews do not show whether the mean is found from a table with a frequency × value column, or whether the range is taught; this test assumes yes to both (I2 to I5, I8). The Essential-only items I14 and S5 are new and stay inside ungrouped data. Bar graphs, line graphs and pie charts (Essential outcomes c and d) are not tested because drawing is not tested on paper.",
        f"ASSUMPTION: size. Guide v0.4 says circled lines must be at least 85% of points and the written item is 3 points, so at least 17 circled lines are needed. Core has {cl} circled lines (+ W2 = {cl + 3} points) in about 35 minutes; Essential has {el} (+ W2 = {el + 3}) in 30 minutes. Statistics I has 16 lessons, but the test stays the size of the 8-lesson sets, so Lessons 12 to 16 (polygons, spreadsheets, the final explanation, recommendations and the summative) are not reached.",
        "ASSUMPTION: timing has NOT been tested with learners. Claude’s estimate is about 30 minutes for Core (the grouped questions take longer) and 20 to 25 minutes for Essential. Teachers should take each paper and record the time before any set goes to schools.",
        "Pretest and posttest are identical, taken before Lesson 1 and after Lesson 16.",
        "No calculators or tables (Mark, 7 December 2026). Every sum divides exactly (50 ÷ 20, 400 ÷ 8, 420 ÷ 20, 24 ÷ 10).",
        "Formulas and meanings GIVEN: none. The mean from a frequency table, the midpoint of a class, the median and the mode are recalled, because KICD outcome c is about finding them. “Modal class” and “median” are named in the stems as the lessons name them.",
        "Class notation: the unit’s own “10 to <20” (lower limit included, upper limit excluded) is used in every class, and I9 tests that rule.",
        "Exactly ONE written item (W2, 3 points): 1 for naming the mistake (the frequencies ignored), 1 for the reason (each value counts as often as its frequency), 1 for a check (2.4 × 10 = 24, the total goals).",
        "Real-life contexts: a matatu stage, a class absence record, matatu fares, waiting times at a clinic, goals scored by a school team. The data are invented, not the unit’s Thika Road data or its summative data.",
        "Notation: classes written “20 to <30”; money as KSh; × and ÷ as symbols; decimals with a point (2.5); no calculator keys or tables.",
        "Levels: for the first section (data, tables and averages) and the whole paper; the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions."]

JUDGE = [
    "Essential scope (Section 5): do Essential learners find the mean from a frequency table (frequency × value, I3, I4, W1) and the median from a frequency table (I5)? Is the range taught (I8, I14)?",
    "Range is taught in Lesson 6 but is not named in the KICD outcomes. Keep I8 and the range line of I14?",
    "I12 asks only for the class that holds the median, not the interpolated value (the Lesson 9 formula), to stay hand-friendly. Is that acceptable?",
    "I13 describes a histogram with unequal widths (8 patients in a width-10 class, 12 in a width-20 class); since teacher reply r3 #8 a sketch shows the two classes on the time axis, column heights not drawn and the vertical axis not named. Is it clear?",
    "S5 (the median is one of the numbers; reworded 2026-12-10 to state the rule for an even number of values): is “Sometimes” right for the leads’ definition of the median for an even number of values?",
    "W2: is the 3-point rubric (name, reason, check) easy to mark?",
    "Time check: take each paper yourself; on first use record how long learners really took."]

PROBLEMS = [
    "1. Range. Lesson 6 teaches the range, but the KICD outcomes name only mean, mode and median. The test checks the range in I8 and I14 (Essential).",
    "2. Grouped median. KICD outcome c includes the median of grouped data; the unit (Lesson 9) uses the interpolation formula L + ((n/2 − cf) ÷ f) × w. The test does not ask for the interpolated value (it needs a two-step calculation); it asks for the class that holds the median (I12).",
    "3. Frequency polygons (KICD outcome d), spreadsheets, the Final Explanation, recommendations and the summative task (Lessons 12 to 16) are drawing or project work and are not tested on paper.",
    "4. The unit’s own Thika Road numbers and the Lesson 16 pedestrian counts are used by its tasks and by its summative; none is reused in this test.",
    "5. KICD outcome f (“promote data collection … for informed decision making”) is an attitude and is not tested.",
    "6. The Essential unit (essmath_3_1) teaches bar graphs, line graphs and pie charts, which the Core unit does not. This test does not cover them."]

cfg = dict(
    ROOT=ROOT, MODULE=MODULE, UNIT_ID="ARES-U-D3NRZH7V", PFX="Mathematics_Statistics_I_", TITLE_SUB="Statistics I", KICD="3.1", FOLDER="SS3.1_Statistics_I",
    HEADER="Grade 10 Mathematics · Statistics I · Pre/Post Assessment v3 (pilot draft)",
    OUT=ROOT + "data/pre_post_assessments/Mathematics_Statistics_I_v3/",
    CODES_JSON=ROOT + "data/cfu_pilot_2026-12-06/source/prepost_v3_math_3_1_codes.json",
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_CORE=SECTIONS_CORE, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, CHECKS=CHECKS,
    ESS_NOTE="The Essential paper has no grouped-data or histogram questions (see the Build Log: Essential scope is assumed from the Essential Statistics I plan).",
    NOT_TESTED="Not tested on paper: drawing a histogram or a frequency polygon, using a spreadsheet, and the project and presentation lessons (Lessons 10 to 16). Drawing is a hands-on skill; check it during the lessons.",
    HOW=HOW, MAP_NOTE="Outcome letters refer to the KICD Grade 10 Mathematics design, Sub-Strand 3.1 (a to f). Lesson numbers are the lessons of the 16-lesson unit (Lessons 1 to 16). Lessons 12 to 16 have no question (see the Build Log). Essential lesson numbers are not shown: the Maths leads will add them.",
    NOTES=NOTES, LEVEL_SECS=[("Data, tables and averages, Core", 8), ("Data, tables and averages, Essential", 12), ("Grouped data and histograms, Core", 5)],
    W1_INTRO="The table shows the goals scored by a school team in 10 matches. Goals in a match: 1, 2, 3, 4, 5. Number of matches: 3, 3, 2, 1, 1 (so the team scored 1 goal in 3 matches, 2 goals in 3 matches, and so on). Two learners find the mean number of goals per match.",
    W1_COLS=[("Kiprop’s working", ["Mean = (1 + 2 + 3 + 4 + 5) ÷ 5", "= 15 ÷ 5", "= 3 goals per match"]),
             ("Njeri’s working", ["Mean = (1×3 + 2×3 + 3×2 + 4×1 + 5×1) ÷ 10", "= 24 ÷ 10", "= 2.4 goals per match"])],
    W2_RUBRIC=["1 point: says Kiprop used each number of goals only once and ignored the number of matches for each.",
               "1 point: gives the reason: a value counts as many times as its frequency, so multiply each value by its frequency and divide by the total number of matches (10).",
               "1 point: shows a check, e.g. 2.4 × 10 = 24, the total goals (3 + 6 + 6 + 4 + 5), or says a mean of 3 is too high because six of the ten matches had only 1 or 2 goals."],
    COVER_INTRO="The KICD design for 3.1 has six outcomes (a to f), listed in the unit as UNIT.learningOutcomes. Drawing histograms and polygons (d) cannot be tested on paper. No calculators or tables are used.",
    COVER_ROWS=COVER_ROWS,
    SECTION_LINE="Sections in order: Data, Tables and Averages (diagnostic multiple choice, “Which working…?” I4, a True/False set I14 on Essential), Grouped Data and Histograms (Core only), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    CODE_NOTE="Nine misconception codes (M1 to M9) plus calc, each written as a learner would think it (Teacher Guide Section 4). Each wrong option carries exactly one code. M1, M3, M6, M7 and M8 follow the unit’s own working (Lessons 5, 6, 7, 8 and 9: frequency × value, ordering and the two middle values, class boundaries, midpoints, cumulative frequency); M2 follows Lessons 10 and 11 (bar area and frequency density); M5 follows Lessons 1 and 2 (data and opinion); M4 and M9 (mixing the measures; the mean as typical) follow Lessons 5 and 6 and are NOT named as errors in the unit.",
    TYPES_NOTE="Question types follow the build guide: diagnostic multiple choice, “Which working…?” (I4), a True/False set (I14, Essential only), Always / Sometimes / Never (key set has Sometimes AND Always or Never on both papers), Who Is Right? (W1 and W2).",
    REAL_LIFE="Real-life items: I1 (matatu stage), I2 (absence record), I6 (matatu fares), I9 to I13 (clinic waiting times), W1 (school football goals). A real-life item is not forced elsewhere.",
    PROBLEMS=PROBLEMS, ASSUMPTIONS=ASSUMPTIONS, INVENTED=INVENTED, JUDGE=JUDGE,
    ESS_FILES="generators/data/essmath_3_1_data.js (Essential Statistics I, 11 lessons, ARES-U-3G9WY9XM), read for scope only: ungrouped frequency table, mean, median and mode of ungrouped data, bar, line and pie graphs. Its overviews do not give worked detail, so parts of the Essential scope are an ASSUMPTION (Section 5).",
    LESSON_MAP_NOTE="Lessons-covered map. Reached: Lessons 1 to 11. NOT reached by any question: Lessons 12 to 16 (frequency polygons by hand, spreadsheet polygons and comparing roads, the Final Explanation, recommendations and presentation, and the summative task: drawing, project and assessment lessons). Lesson 10 is reached only through S3.",
    GUIDE_ISSUES=[
        "1. For long units (13 and 16 lessons) the guide keeps the 8-lesson size, so the last lessons (project, presentation, summative) are not reached. The guide should say this is accepted.",
        "2. Essential scope for a sub-strand whose Essential plan has only short overviews (essmath_3_1) cannot be checked in detail. The guide should say who confirms it.",
        "3. The “Which working…?” item (I4) uses long options. The rule that the correct option is not the longest forces a longer wrong option, which makes it look odd; the guide could allow equal lengths.",
        "4. The checker reads a statistics table only if it is written in the stem. A small black-and-white table printed as a table would read better but is not allowed by the parsing rules.",
        "5. M-codes: the guide allows at most 9; this unit needs all nine."],
)

if __name__ == "__main__":
    build(cfg)
