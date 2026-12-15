#!/usr/bin/env python3
"""Essential_Mathematics_Statistics_I_v3 (module essmath_3_1, unit ARES-U-3G9WY9XM): ONE paper (Essential Mathematics, 30 minutes,
no calculator, no tables, same test pre and post). Batch 3 (P0 brief 20261213T092644Z-P1). No graphs are printed (as the EM
no-diagram rule): every table and graph is described in words and numbers, and every calculation can be done by hand.
Engine: prepost_v3_maths_engine.py via the one-paper wrapper prepost_v3_ess_single.py.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_essmath_3_1.py"""
import sys, datetime
from fractions import Fraction as F
sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
import prepost_v3_ess_single as S1
from prepost_v3_maths_engine import mcq

UID = "ARES-U-3G9WY9XM"
P = "ess"
LESSONS = [
    (1, "ARES-L-PFZAPQM4", "Which actual data would support a stock decision?"),
    (2, "ARES-L-ADJN50ZZ", "Can a table preserve all observations?"),
    (3, "ARES-L-SCMHK26F", "How sensitive is an ungrouped mean?"),
    (4, "ARES-L-99JTZRFK", "When do median and mode differ?"),
    (5, "ARES-L-6772MZXG", "What makes a category bar graph readable?"),
    (6, "ARES-L-62XFV8SX", "Why does a line graph need ordered times?"),
    (7, "ARES-L-NMSY8YF8", "Which whole does a pie chart represent?"),
    (8, "ARES-L-QEMXNW75", "Which graph reports overstate their evidence?"),
    (9, "ARES-L-BMKWRD2J", "Can we construct all three actual digital graphs?"),
    (10, "ARES-L-SW1RWSKZ", "What decision does the actual project support?"),
    (11, "ARES-L-GTXPA6AF", "Independent ungrouped statistics and graph decisions"),
]
CODES = [
    ("M1", "Treats number codes for categories as amounts: finds a mean or median of codes such as red = 1, blue = 2, green = 3.", "Types of data; mean"),
    ("M2", "Loses or invents observations: the frequencies do not add up to the number of observations, a value is counted twice or missed, or a missing record is written as 0.", "Frequency distribution table"),
    ("M3", "Gets the mean wrong: adds the values without their frequencies, divides by the wrong count, or thinks changing one value cannot change the mean.", "Mean of ungrouped data"),
    ("M4", "Gets the median wrong: takes the middle of an unordered list, or takes one of the two middle values of an even list instead of their mean.", "Median of ungrouped data"),
    ("M5", "Mixes up a value and its frequency, or the mode and the median: gives the highest frequency as the mode, or thinks the mode must equal the median.", "Mode of ungrouped data"),
    ("M6", "Uses a line graph for unordered categories: joins category bars or points as if they showed change over time.", "Bar graphs and line graphs"),
    ("M7", "Reads a line graph between or beyond readings as a real record: takes an in-between or future value as observed, or fills a missing reading with an expected value.", "Line graphs; interpreting data"),
    ("M8", "Gets a pie chart wrong: uses the frequency or the percentage as the angle, or puts counts that are not parts of one whole into one pie.", "Pie charts"),
    ("M9", "Reads a misleading graph at face value: takes bar heights on an axis that does not start at 0 as the ratio of the counts.", "Interpreting graphs"),
    ("calc", "A slip, or an idea unrelated to the one being tested.", "All"),
]
ITEMS = [
    # ---- Section 1: tables, mean, median and mode (L1 to L4)
    dict(code="T1", kind="tf", paper=P, stem="Decide whether each statement is True or False.",
         lines=[("In a frequency table, the frequencies add up to the number of observations.", "T", "M2"),
                ("If red = 1, blue = 2 and green = 3, the class can find its mean colour.", "F", "M1"),
                ("The mode of a set of numbers is always equal to its median.", "F", "M5"),
                ("In a pie chart, the angles of all the sectors add up to 360°.", "T", "M8")],
         outcome="a) frequency table; b) mean and mode; c) pie charts", lessons="L2, L4, L7"),
    mcq("F1", P, "The shoe sizes of ten learners are 5, 6, 6, 7, 5, 6, 8, 6, 7, 6. In a frequency table, what is the frequency of size 6?",
        [("4", "M2"), ("5", None), ("6", "M5"), ("10", "calc")], "a) frequency distribution table", "L2"),
    mcq("A1", P, "In a quiz, 2 learners scored 3, 5 learners scored 4 and 3 learners scored 5. What is the mean score?",
        [("4.1", None), ("4", "M3"), ("about 13.7", "M3"), ("about 3.3", "M5")], "b) mean of ungrouped data", "L3"),
    mcq("A2", P, "Five numbers have a total of 40, so their mean is 8. One of them, 8, is changed to 24. What is the new mean?",
        [("8", "M3"), ("14", "M3"), ("11.2", None), ("16", "calc")], "b) mean (sensitivity to one value)", "L3"),
    mcq("N1", P, "The ages of six learners are 18, 14, 17, 15, 16, 15. Which working gives the median age?",
        [("(17 + 15) ÷ 2 = 16, the middle two as listed", "M4"), ("Order them; the middle is 16", "M4"),
         ("15, as it appears twice", "M5"), ("Order them; (15 + 16) ÷ 2 = 15.5", None)], "b) median of ungrouped data", "L4"),
    mcq("D1", P, "A group’s marks are 2, 3, 3, 6, 7, 8, 9. Which statement is right?",
        [("The mode is 2 and the median is 6", "M5"), ("The mode is 3 and the median is 6", None),
         ("The mode is 3 and the median is 3", "M5"), ("The mode is 3 and the median is 5.5", "calc")], "b) mode and median", "L4"),
    # ---- Section 2: graphs (L5 to L8)
    mcq("L1", P, "A line graph joins a temperature of 18 °C read at 8 a.m. to 24 °C read at 10 a.m. What does it tell us about 9 a.m.?",
        [("Exactly 21 °C, as the line passes through there", "M7"), ("24 °C, the last reading taken", "calc"),
         ("18 °C, as it was not read at 9 a.m.", "calc"), ("About 21 °C: an estimate, not a reading", None)], "c), d) line graphs", "L6"),
    mcq("P1", P, "In a class of 30, 10 learners walk to school. On a pie chart of how the class travels, what angle shows walkers?",
        [("10°", "M8"), ("33°", "M8"), ("120°", None), ("240°", "calc")], "c) pie charts", "L7"),
    mcq("P2", P, "A report puts 12 bicycles counted in March, 30 buses in June and 8 cars in July into one pie chart. Is that right?",
        [("No: they are not parts of one whole", None), ("Yes: any counts can share one pie", "M8"),
         ("Yes, if the angles add up to 360°", "M8"), ("No: a pie needs four or more sectors", "calc")], "c), d) pie charts (the whole)", "L7"),
    mcq("G1", P, "On a bar graph whose axis starts at 40, Shop A’s bar is twice as tall as Shop B’s. Shop A sold 60. What did Shop B sell?",
        [("30, half of Shop A", "M9"), ("10, its height above the 40 line", "calc"), ("50, as the bars start at 40", None), ("120, twice Shop A", "calc")],
        "d) interpret data from bar graphs", "L8"),
    # ---- Section 3: using data (L10)
    mcq("U1", P, "A school canteen in Kisumu sold 40, 45, ?, 50 and 55 meals from Monday to Friday; Wednesday’s record is lost. What is best?",
        [("Record 47.5 for Wednesday, the expected value", "M7"), ("Record 0 for Wednesday, as nothing is written", "M2"),
         ("Delete all five days and start again", "calc"), ("Mark Wednesday as missing and say so", None)],
        "e) data in making decisions", "L10"),
    # ---- Section 4: always / sometimes / never
    dict(code="S1", kind="asn", paper=P, stem="A line graph is a good way to show the favourite fruits of a class.", ans="Never", wrong="M6",
         outcome="Understanding check (c)", lessons="L5, L6"),
    dict(code="S2", kind="asn", paper=P, stem="The mean of a set of numbers is one of the numbers in the set.", ans="Sometimes", wrong="M3",
         outcome="Understanding check (b)", lessons="L3"),
    dict(code="S3", kind="asn", paper=P, stem="In a pie chart, the sector for half of all the data has an angle of 180°.", ans="Always", wrong="M8",
         outcome="Understanding check (c)", lessons="L7"),
    # ---- Section 5: who is right
    mcq("W1", P, "Who is right?",
        [("Kiprotich", None), ("Achieng", "M1"), ("Both of them", "M1"), ("Neither of them", "calc")], "b) mean and mode (the unit phenomenon)", "L2, L3"),
    dict(code="W2", kind="w2", paper=P, outcome="b) mean and mode (the unit phenomenon)", lessons="L2, L3"),
]
SECTIONS_ESS = [("Tables, Mean, Median and Mode", ["T1", "F1", "A1", "A2", "N1", "D1"]), ("Graphs", ["L1", "P1", "P2", "G1"]),
                ("Using Data", ["U1"]), ("Always, Sometimes or Never True?", ["S1", "S2", "S3"]), ("Who Is Right?", ["W1", "W2"])]
NUM = {"F1": [4, 5, 6, 10], "A1": [4.1, 4, 13.7, 3.3], "A2": [8, 14, 11.2, 16], "P1": [10, 33, 120, 240]}


def extra():
    errs = []
    sizes = [5, 6, 6, 7, 5, 6, 8, 6, 7, 6]
    if sizes.count(6) != 5 or len(sizes) != 10: errs.append("F1")
    tot = 2 * 3 + 5 * 4 + 3 * 5
    if F(tot, 10) != F("4.1") or F(3 + 4 + 5, 3) != 4 or round(tot / 3, 1) != 13.7 or round(10 / 3, 1) != 3.3: errs.append("A1")
    if F(40 - 8 + 24, 5) != F("11.2") or F(56, 4) != 14 or F(40 + 24, 4) != 16: errs.append("A2")
    ages = [18, 14, 17, 15, 16, 15]; o = sorted(ages)
    if F(o[2] + o[3], 2) != F("15.5") or F(ages[2] + ages[3], 2) != 16 or o[3] != 16: errs.append("N1")
    marks = [2, 3, 3, 6, 7, 8, 9]
    if max(set(marks), key=marks.count) != 3 or marks[3] != 6 or marks.count(3) != 2 or F(2 + 9, 2) != F("5.5"): errs.append("D1")
    if F(10, 30) * 360 != 120 or F(20, 30) * 360 != 240 or int(F(100, 3)) != 33: errs.append("P1")
    # G1: axis from 40; A = 60 has height 20; B half as tall = 10 above 40 = 50
    if 40 + (60 - 40) / 2 != 50: errs.append("G1")
    if F(40 + 45 + 50 + 55, 4) != F("47.5"): errs.append("U1 distractor")
    # W1: 5 red (1), 2 blue (2), 3 green (3): code mean 1.8; mode red
    if F(5 * 1 + 2 * 2 + 3 * 3, 10) != F("1.8"): errs.append("W1")
    return errs


spec = dict(
    MODULE="essmath_3_1", UNIT_ID=UID, TITLE_SUB="Statistics I", SS_NUM="3.1", SS_FOLDER="SS3.1_Statistics_I",
    OUT_NAME="Essential_Mathematics_Statistics_I_v3", PFX="Essential_Mathematics_Statistics_I_",
    HEADER_TXT=f"Grade 10 Essential Mathematics · Statistics I · Pre/Post Assessment v3 (pilot draft) · Unit {UID}",
    BUILD_DATE="13 December 2026", BUILD_DT=datetime.datetime(2026, 12, 13),
    LESSONS=LESSONS, CODES=CODES, ITEMS=ITEMS, SECTIONS_ESS=SECTIONS_ESS, NUM=NUM, EXTRA_VERIFY=extra,
    W1=dict(intro="A shop codes its T-shirt colours as red = 1, blue = 2 and green = 3. In one day it sold 5 red, 2 blue and 3 green T-shirts. Two learners described the typical colour sold.",
            heads=("Achieng’s working", "Kiprotich’s working"),
            rows=(["Mean code = (5 × 1 + 2 × 2 + 3 × 3) ÷ 10", "= 18 ÷ 10 = 1.8, about 2", "So blue is the typical colour."],
                  ["The codes are labels, not amounts.", "The most common colour is red (5 sold).", "So red is the typical colour (the mode)."])),
    NOT_TESTED=["Not tested on this paper: drawing a bar graph, line graph or pie chart on axes, collecting real counts, and the digital graphs (Lessons 1, 5, 6, 7 and 9). Check these in the learners’ records and graph work.",
                "The paper prints no graph (as the EM no-diagram rule): each graph is described in words and numbers. Every calculation can be done by hand, so no calculator or table is needed."],
    HOW_BULLETS=["Diagnostic questions. Every wrong answer comes from one known error, so the letter a learner circles tells you what went wrong (for example, 4 in A1 means the frequencies were ignored).",
                 "“Which working…?” (N1) shows whether a learner orders the data and takes the mean of the two middle values.",
                 "True / False (T1) checks four facts: frequencies add up to the total, codes are not amounts, the mode and the median can differ, and the pie angles add up to 360°.",
                 "Always / Sometimes / Never (Section 4) tests understanding, not procedure.",
                 "Who is right? (W1, W2) is the only written answer. It uses the unit phenomenon (a report that averages colour codes).",
                 "The real-life question (U1) uses a canteen in Kisumu with a lost record: it asks what an honest record does with missing data."],
    MAP_NOTE="Outcome letters refer to the KICD Grade 10 Essential Mathematics design, Sub-Strand 3.1 Statistics I, as printed in the unit data (UNIT.learningOutcomes): a) draw a frequency distribution table for ungrouped data, b) determine mean, mode and median of ungrouped data, c) represent data using bar graphs, line graphs and pie charts, d) interpret data from bar graphs, line graphs and pie charts, e) appreciate the importance of data organisation and interpretation in making decisions (attitude, not scored; U1 tests the use). Lesson numbers are the lessons of the 11-lesson unit essmath_3_1. Lesson 11 (the independent task) has no question of its own (see the Build Log).",
    NOTES=[("Section 1: Tables, Mean, Median and Mode", "Whether learners keep every observation in a table, weight values by their frequencies, order the data for the median, and tell a value from its frequency.",
            "Missed or extra counts (M2); codes averaged as amounts (M1); the values averaged without frequencies, the wrong count, or a mean that cannot change (M3); an unordered middle, or one middle value of an even list (M4); the frequency given as the mode, or the mode taken as the median (M5).",
            "Lessons 2 to 4: tally the data again and check the total. Ask: “How many observations? Do the frequencies add up to it?” and “Did you order the list before finding the middle?”"),
           ("Section 2: Graphs", "Whether learners read a line between readings as an estimate, find a pie angle as a fraction of 360°, keep one whole in a pie, and check where a bar axis starts.",
            "An in-between value read as a real record (M7); the frequency or the percentage used as the angle, or unrelated counts in one pie (M8); bar heights read as the ratio when the axis starts at 40 (M9).",
            "Lessons 6 to 8: ask: “Was a reading taken at this time?”, “What is the whole for this pie?” and “Where does the axis start? What does each bar really show?”"),
           ("Section 3: Using Data", "Whether learners keep a missing record visible instead of filling it in.",
            "47.5 written in as if it were a record (M7); 0 written for a lost record (M2).",
            "Lesson 10: ask: “Did anyone count Wednesday? What should the report say about it?”"),
           ("Always / Sometimes / Never", "Understanding behind the rules. S1 is “Never”, S2 is “Sometimes” and S3 is “Always”.",
            "S1: learners who say “Always” or “Sometimes” join categories with a line (M6). S2: learners who say “Always” or “Never” think the mean must (or cannot) be a data value (M3). S3: learners who say “Sometimes” or “Never” do not use fraction × 360° (M8).",
            "Ask: “Can you find a case that breaks the rule?” (the mean of 2 and 4 is 3, not in the set; the mean of 2, 3 and 4 is 3, in the set)."),
           ("Who Is Right?", "Whether learners see that number codes for colours are labels, and use the mode for categories.",
            "Learners who choose Achieng or “Both” average the codes as if they were amounts (M1), the error of the unit phenomenon.",
            "Lesson 2: re-code the colours as red = 3, blue = 2, green = 1 and work Achieng’s mean again. Ask: “Did the shop sell different T-shirts? Why did the ‘typical colour’ change?”")],
    LEVEL_TEXT="Give each learner a level for Sections 1 and 2 together (Tables, Mean, Median and Mode; Graphs; 13 lines) and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.",
    LEVEL_SECS=[("Sections 1 and 2 Tables, Mean, Median and Mode; Graphs (13 lines)", 13)],
    W2_RUBRIC=["1 point: says Achieng averaged the colour codes as if they were amounts.",
               "1 point: gives the reason: the codes are labels for categories, so their mean has no meaning; the typical category is the mode, red (5 of 10).",
               "1 point: shows a check, e.g. re-coding the colours (red = 3, green = 1) changes Achieng’s answer although the sales did not change, or a frequency table with red highest."],
    W2_NOTE="A learner who chose Achieng or “Both” in W1 can still earn the check point.",
    BL_FILES_EXTRA=[["KICD", "The KICD wording copied into the unit data: UNIT.content (ungrouped data; application of graphs of data) and UNIT.learningOutcomes. The Essential design PDF (CBE_Curriculums/Grade 10/STEM/, screenshot pages, no text layer) was not re-read for this build; the pilot (essmath_1_2) found it matches the unit data word for word."]],
    BL_COVER_INTRO="The KICD Essential design for 3.1 lists frequency tables for ungrouped data, the mean, mode and median, and bar graphs, line graphs and pie charts (drawing and interpreting). The paper has no calculator and prints no graph: every table and graph is given in words and numbers. Coverage below.",
    BL_COVER_ROWS=[
        ["a) draw a frequency distribution table for ungrouped data", "L1, L2", "Yes (reading a frequency; drawing not tested)", "T1 i, F1"],
        ["b) determine mean, mode and median of ungrouped data", "L2, L3, L4", "Yes", "T1 ii, iii, A1, A2, N1, D1, S2, W1, W2"],
        ["c) represent data using bar graphs, line graphs and pie charts", "L5, L6, L7, L9", "Partly (choice of graph and pie angles; drawing not tested)", "T1 iv, P1, S1, S3"],
        ["d) interpret data from bar graphs, line graphs and pie charts", "L5 to L8", "Yes (graphs described in words)", "L1, P2, G1"],
        ["e) appreciate data organisation and interpretation in decisions (attitude)", "L9, L10", "Not scored; the use is tested", "U1"]],
    BL_SECTIONS="Tables, Mean, Median and Mode (the True/False set T1, F1, A1, A2, N1 with “Which working…?”, D1), Graphs (L1, P1, P2, G1), Using Data (U1), Always / Sometimes / Never, Who Is Right? (W1 multiple choice, W2 the one written item, 3 points).",
    BL_QTYPES="Question types follow the sample: diagnostic multiple choice, “Which working…?” (N1), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2).",
    BL_DIAGRAMS="No graphs or diagrams are printed (as EM geometry rule 4, scaling note). Each graph is described in words and numbers (two temperature readings joined by a line; a bar axis starting at 40). Black and white only; no colour-dependent item (the T-shirt colours are named, not shown). Learners may sketch on the back of the answer sheet.",
    BL_NOCALC="NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. Every total and mean uses small whole numbers (A1: 41 ÷ 10; A2: 56 ÷ 5). P1 uses 10 out of 30 (one third of 360°). Two distractors are given as “about 13.7” and “about 3.3”, so no long division is needed to reject them.",
    BL_NOTATION="Notation: frequency, mean, median, mode as in the KICD design; °C and degrees; the true minus sign. Magenta headings print as dark grey in black and white; no question depends on colour.",
    BL_LEVELS="Levels: for the whole paper and for Sections 1 and 2 together (13 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2.",
    BL_CODES_NOTE="All nine come from the unit’s predictions and knowledge statements: M1 (Lessons 2 and 3 and the unit phenomenon: do colour codes make a meaningful mean colour?), M2 (Lessons 1 and 2: duplicate and missing rules, complete totals; Lesson 10: missing records), M3 (Lesson 3: weighted means; can replacing 8 by 24 leave the mean unchanged?), M4 (Lesson 4: even and odd positions), M5 (Lesson 4: must the most frequent equal the middle?), M6 (Lesson 5: would joining colour bars show change over time?), M7 (Lessons 6 and 10: is the line between readings an actual count; may missing points be filled with expected values?), M8 (Lesson 7: fraction, percent and angle; do three unrelated counts make one pie?), M9 (Lesson 8: do truncated bar heights prove a 2 : 1 ratio?).",
    BL_REAL_LIFE="Real-life items: U1 (a school canteen in Kisumu; Lesson 10), P1 (how a class travels to school), W1 (T-shirt sales). All numbers invented.",
    BL_PROBLEMS=[
        "1. KICD outcome a) says “draw” a frequency table and c) says “represent” data with graphs. A no-diagram paper cannot test drawing; F1 tests reading a frequency, and P1, S1 and S3 test the choices behind a graph. Drawing is left to the lessons.",
        "2. The lessons rely on companion cards ES1 to ES14 (Student Materials, Teacher Materials Key) that are not in generators/data; items were checked against the lesson text, the summary-table prompts and the Final Explanation only.",
        "3. The lesson text has many missing spaces (e.g. “averagesarbitrarycolourcodes”). Readable, but should be cleaned before teachers use it. Not changed here.",
        "4. The lessons use calculators and digital graphs (Lessons 9 and 11). The paper does not; that is the P0 no-calculator decision for EM.",
        "5. The unit is an evaluation copy of the lesson materials and its outputs carry a Codex_ prefix."],
    BL_ASSUMPTIONS=[
        "ASSUMPTION (scope): ungrouped data only, as KICD names. No grouped data, no class intervals.",
        "ASSUMPTION: L1’s key “about 21 °C: an estimate, not a reading” follows Lesson 6 (a line between readings is not an actual count at every instant).",
        "ASSUMPTION: G1 says Shop A’s bar is twice as tall as Shop B’s on an axis starting at 40, so A shows 20 above 40 and B shows 10 above 40: B sold 50 (Lesson 8).",
        "ASSUMPTION: U1’s key is “mark Wednesday as missing and say so” (Lesson 10: missing time points are not filled with expected values)."],
    BL_INVENTED=[
        ["T1", "four statements", "i T (M2). ii F (codes are labels, M1). iii F (the mode and median can differ, M5). iv T (M8). Keys T F F T."],
        ["F1", "10 shoe sizes", "5 (key: five 6s). 4 (one missed, M2); 6 (the value, not its frequency, M5); 10 (the total, slip)."],
        ["A1", "2 × 3, 5 × 4, 3 × 5", "4.1 (key: 41 ÷ 10). 4 (mean of 3, 4, 5 without frequencies, M3); about 13.7 (41 ÷ 3, M3); about 3.3 (mean of the frequencies, M5)."],
        ["A2", "total 40, 8 → 24", "11.2 (key: 56 ÷ 5). 8 (unchanged, M3); 14 (56 ÷ 4, M3); 16 (64 ÷ 4, slip)."],
        ["N1", "18, 14, 17, 15, 16, 15", "Order; (15 + 16) ÷ 2 = 15.5 (key). Middle two as listed (M4); one middle value, 16 (M4); 15, the mode (M5)."],
        ["D1", "2, 3, 3, 6, 7, 8, 9", "Mode 3, median 6 (key). Mode 2, the frequency (M5); median 3, as the mode (M5); median 5.5, halfway between the ends (slip)."],
        ["L1", "18 °C at 8 a.m., 24 °C at 10 a.m.", "About 21 °C, an estimate (key). Exactly 21 (M7); 24 or 18 (slips)."],
        ["P1", "10 of 30 walk", "120° (key: 1/3 of 360°). 10° (the frequency, M8); 33° (the percentage, M8); 240° (the other learners, slip)."],
        ["P2", "12 bicycles in March, 30 buses in June, 8 cars in July", "Not one whole (key). Any counts (M8); angles add to 360° (M8); four sectors (slip)."],
        ["G1", "axis from 40; A 60, A twice as tall", "50 (key). 30 (bar ratio as count ratio, M9); 10 (bar height, slip); 120 (slip)."],
        ["U1", "40, 45, ?, 50, 55 meals", "Mark it missing (key). 47.5 filled in (M7); 0 (M2); delete all (slip)."],
        ["S1 to S3", "fruit graph; mean in the set; half a pie", "S1 Never (categories have no order). S2 Sometimes (the mean of 2 and 4 is 3). S3 Always (½ × 360° = 180°)."],
        ["W1, W2", "5 red, 2 blue, 3 green; codes 1, 2, 3", "Kiprotich is right: the codes are labels; the mode is red. Achieng averages the codes (M1)."]],
    BL_JUDGE=[
        "F1 tests reading a frequency, not drawing a table. Is that enough for outcome a) on a no-diagram paper?",
        "No graph is printed. Should a later version print one simple bar graph, if the decks can carry it?",
        "U1 key “mark Wednesday as missing”: is this fair for Essential learners, or does it read as a trick?",
        "Size: 18 circled lines and W2 (21 points) in 30 minutes. Is that right for Essential learners?",
        "W2: is the 3-point rubric (name, reason, check) easy to mark?",
        "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."],
    BL_COVER_NOTE="Lessons-covered map. Reached: Lessons 2 to 8 and 10 (Lesson 5 through S1). NOT reached: Lesson 1’s and Lesson 9’s real counts and digital graphs (not testable on paper) and Lesson 11 (the independent task, the unit’s own summative task).",
    BL_GUIDE_ISSUES=[
        "1. The guide describes two papers (Core and Essential). It does not describe a one-paper Essential set; this set follows the Essential rules (30 minutes, about 17 to 18 lines, W2) with no Core paper.",
        "2. The guide does not say how to test graph drawing on a paper without diagrams; this set tests the choices behind each graph and leaves drawing to the lessons."],
)

if __name__ == "__main__":
    S1.run_single(spec)
