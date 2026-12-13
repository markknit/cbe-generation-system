#!/usr/bin/env python3
"""Build Physics_Introduction_to_Physics_v2 (phys_intro, unit ARES-U-VPKZA0JN) from the finished Physics_Current_Electricity_v2 set by in-place text swaps.
Run: venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v2_phys_intro.py   (needs python-docx from the venv; node for the lesson list)
Model: prepost_v2_chem_1_1.py (Introduction to Chemistry), built the same way.
Template: Current Electricity v2 (7 questions, 31 circled lines, 34 points, five Pattern A bundles Q1-Q5, one calculation Q6, one argument Q7).
ALL question, key, code and log text is new. No earlier set exists for this unit. The template set is never touched.
Also writes prepost_v2_phys_intro_codes.json next to this script."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, subprocess, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC = R + "Physics_Current_Electricity_v2/"
OUTNAME = "Physics_Introduction_to_Physics_v2"
DST = R + OUTNAME + "/"
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
MOD = "phys_intro"
UNIT_ID = "ARES-U-VPKZA0JN"
OLD_UNIT_ID = "ARES-U-HN7PGAX8"
OLD_NAME, NEW_NAME = "Current Electricity", "Introduction to Physics"

# ---------------------------------------------------------------- helpers (as in prepost_v2_chem_1_1.py)
def set_text(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)
def elems(d):
    out = []
    for el in d.element.body:
        if el.tag.endswith("}p"): out.append(Paragraph(el, d))
        elif el.tag.endswith("}tbl"): out.append(Table(el, d))
    return out
def setp(E, i, new, old_prefix=None):
    p = E[i]
    if not isinstance(p, Paragraph): sys.exit(f"element {i} is not a paragraph")
    if old_prefix is not None and not p.text.startswith(old_prefix): sys.exit(f"element {i}: expected {old_prefix!r}, found {p.text[:60]!r}")
    set_text(p, new)
def cell_set(c, text):
    set_text(c.paragraphs[0], text)
    for p in c.paragraphs[1:]: set_text(p, "")
def row_cells(r):
    seen, out = set(), []
    for c in r.cells:
        if id(c._tc) not in seen: seen.add(id(c._tc)); out.append(c)
    return out
def resize(t, n):
    while len(t.rows) < n: t.rows[-1]._tr.addnext(copy.deepcopy(t.rows[-1]._tr))
    while len(t.rows) > n: t._tbl.remove(t.rows[-1]._tr)
def fill(t, data, first=1):
    """data: list of row lists; rows resized to fit"""
    resize(t, first + len(data))
    for k, row in enumerate(data):
        cs = row_cells(t.rows[first + k])
        if len(cs) != len(row): sys.exit(f"row width {len(cs)} != {len(row)}: {row[:1]}")
        for c, txt in zip(cs, row): cell_set(c, txt)
def fill_head(t, heads):
    for c, txt in zip(row_cells(t.rows[0]), heads): cell_set(c, txt)
def block(E, i0, i1, texts):
    """replace the consecutive paragraphs E[i0..i1] by texts (clones the last one, or removes extras)"""
    ps = E[i0:i1 + 1]
    assert all(isinstance(p, Paragraph) for p in ps), (i0, i1)
    last = ps[-1]
    for k, t in enumerate(texts):
        if k < len(ps): set_text(ps[k], t); tail = ps[k]
        else:
            new = copy.deepcopy(last._p); tail._p.addnext(new)
            tail = Paragraph(new, last._parent); set_text(tail, t)
    for p in ps[len(texts):]: p._p.getparent().remove(p._p)
def lessons():
    js = f"const m=require('{ROOT}generators/data/{MOD}_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
    return json.loads(subprocess.check_output(["node", "-e", js]))
def hf_swap(d):
    for s in d.sections:
        for p in s.header.paragraphs + s.footer.paragraphs:
            for r in p.runs:
                if OLD_NAME in r.text: r.text = r.text.replace(OLD_NAME, NEW_NAME)
                if OLD_UNIT_ID in r.text: r.text = r.text.replace(OLD_UNIT_ID, UNIT_ID)
LES = lessons()
assert len(LES) == 7

# ---------------------------------------------------------------- content: the questions
K = None  # keep template text
BOOKLET = [
 "Introduction to Physics: Unit Test", K, K,
 # Q1  (outcome a; L1, L2)
 "Question 1.  The Mwangaza Express at Dusk",
 "A matatu, the Mwangaza Express, climbs the Rift Valley escarpment near Kijabe at dusk. Its headlights switch on, steam rises from the radiator, phones receive M-Pesa messages, passengers lean sideways when the driver brakes at a bend, and stars appear in the sky. Wambui asks, “Which of these events are Physics?”",
 K,
 "i.  Physics is only a set of formulae that learners memorise in a classroom.",
 "ii.  Physics studies matter, energy and how they interact.",
 "iii.  The M-Pesa message arriving on a phone is not Physics, because it is part of everyday life.",
 "1b  Which ONE explains BEST why all five events on the journey are Physics?",
 "A.  Each one could be written as a formula, and Physics is a list of formulae.",
 "B.  Each involves matter and energy interacting, which Physics studies.",
 "C.  Each one happens on a road, and roads are built by engineers.",
 "D.  Only the headlights and the engine are Physics; the rest is everyday life.",
 K,
 "A.  A phone message is not science, so only the machine parts of the matatu count.",
 "B.  Physics is learnt only from formulae, so an event needs a number to count.",
 "C.  Steam and stars belong to Chemistry and Geography, so they are not Physics.",
 "D.  Physics is knowledge built by observing and measuring matter and energy.",
 # Q2  (outcome b; L3, with the L2 sorting idea in 2a iii)
 "Question 2.  The Phone and the Solar Panel",
 "A boda boda rider in Kisumu charges his phone from a solar panel at a shop. A customer then sends him an M-Pesa message. Radio waves carry it from a mast to his phone, and the circuits in the phone turn it into words on the screen. Physics has eight branches: mechanics, electricity and magnetism, thermodynamics, geometrical optics, waves, electronics, modern physics and astronomy.",
 K,
 "i.  The radio waves that carry the message are studied in the branch called waves.",
 "ii.  One event can belong to only one branch of Physics.",
 "iii.  Things are best grouped in Physics by what they are made of, such as metal or plastic.",
 "2b  Which ONE describes BEST the branches needed for the message to reach the phone and show on the screen?",
 "A.  Astronomy, because the message travels to the phone through the sky.",
 "B.  Thermodynamics, because the phone gets warm while it is charging.",
 "C.  Waves for the radio waves, and electronics for the phone’s circuits.",
 "D.  Electronics only, because the phone is made of metal and plastic parts.",
 K,
 "A.  Each branch studies one kind of effect, so one event can need two branches.",
 "B.  The branches are separate subjects, so an event must go in one only.",
 "C.  A branch is chosen from the place where the event happens, such as the sky.",
 "D.  The phone was charged at a shop, so the message belongs to business.",
 # Q3  (outcomes c, f; L4)
 "Question 3.  A Day Without Physics?",
 "Near Naivasha, the Olkaria geothermal plant produces about 800 MW of electricity from hot steam underground. On a nearby farm, solar water pumps lift water for the crops. At Nakuru Level 5 Hospital, a doctor uses an X-ray to see a broken bone. Kipkemboi says, “Physics only matters to scientists in laboratories.”",
 K,
 "i.  The doctor who uses the X-ray is using Physics to help a patient.",
 "ii.  The solar pumps on the farm work because of Physics ideas about energy.",
 "iii.  If Physics were taken away, daily life in Naivasha would go on the same.",
 "3b  Which ONE is the BEST reply to Kipkemboi?",
 "A.  He is right: farmers and doctors do not need Physics in their work.",
 "B.  He is right: Physics is only formulae that scientists write down.",
 "C.  He is wrong, but only because Olkaria makes electricity for laboratories.",
 "D.  He is wrong: Physics is used in energy, farming, health and more.",
 K,
 "A.  The plant, the pumps and the X-ray all use Physics in daily work.",
 "B.  Only scientists can use Physics, because it needs a laboratory.",
 "C.  Steam from underground is Geography, so Olkaria is not about Physics.",
 "D.  Naivasha has many farms, so farming matters more than Physics does.",
 # Q4  (outcome d; L5)
 "Question 4.  Physics in Other Subjects",
 "Wambui’s class finds links between the Mwangaza Express journey and other subjects. In Geography they work out that the road climbs from about 1 700 m at Nairobi to about 2 200 m near Kijabe. In Chemistry they discuss the engine coolant that heats to about 95 °C and makes steam. In Biology they learn how the eye lets Baraka see the headlights. Halima says, “Physics is a lonely subject. It has nothing to do with the others.”",
 K,
 "i.  If an idea is studied in Geography, it cannot also be studied in Physics.",
 "ii.  Physics is a lonely subject, separate from Biology and Chemistry.",
 "iii.  Seeing the headlights uses Physics ideas about light inside Biology.",
 "4b  Which ONE explains BEST how Physics is related to other subjects?",
 "A.  Physics ideas such as light, heat and height are used in other subjects.",
 "B.  Physics is used only in Physics lessons, so other subjects do not need it.",
 "C.  Physics is the same as Mathematics, because both of them use numbers.",
 "D.  Other subjects are easier, so learners should study them in place of Physics.",
 K,
 "A.  Each subject studies its own events, and no event is shared between two.",
 "B.  The climb is Geography and the coolant is Chemistry, so neither is Physics.",
 "C.  The eye uses light and the coolant gains heat: Physics in two subjects.",
 "D.  Halima is good at Biology, so she knows best about the other subjects.",
 # Q5  (outcome e, PCI gender disparity; L6, L7)
 "Question 5.  Career Day in Nakuru",
 "At a career day in a Nakuru school, a resource person shows profile cards for a geothermal engineer at KenGen, a telecommunications engineer, a meteorologist and a radiographer. Wanjiku wants to be a geothermal engineer. Her cousin Kipchumba says, “Physics careers are for boys, and only for geniuses.”",
 K,
 "i.  A geothermal engineer uses thermodynamics, the branch about heat and temperature.",
 "ii.  Physics careers are for boys, so Wanjiku should choose another job.",
 "iii.  The only job that uses Physics is teaching it in a school laboratory.",
 "5b  Which ONE is the BEST reply to Kipchumba?",
 "A.  He is right: Wanjiku should pick a career with no Physics in it.",
 "B.  He is right about geniuses, but girls may still become Physics teachers.",
 "C.  It does not matter, because Physics careers are only in laboratories.",
 "D.  Girls and boys who study Physics can both become geothermal engineers.",
 K,
 "A.  Interest and study decide who can do a career, not being a girl or a boy.",
 "B.  Few girls appear in old photos of engineers, which proves the job is for boys.",
 "C.  A radiographer uses no Physics, so only engineers need the subject.",
 "D.  Olkaria is far from Nakuru, so Wanjiku could not work there anyway.",
 # Q6  (calculation; outcome d, L5 Geography link; the L2, L3, L5 'numbers from the journey')
 "Question 6.  The Climb to Kericho",
 "A school bus carries learners from Kisumu, about 1 100 m above sea level, up to Kericho, about 2 000 m above sea level. Use: height climbed = height at the end − height at the start. You do not need a calculator.",
 "6a  How much higher is Kericho than Kisumu?",
 "A.  1 100 m", "B.  2 000 m", "C.  900 m", "D.  3 100 m",
 K,
 "A.  2 000 + 1 100 = 3 100 m",
 "B.  2 000 − 1 100 = 900 m",
 "C.  Take the height at the end only: 2 000 m",
 "D.  2 000 ÷ 1 100, which is about 1.8",
 # Q7  (argument from data; outcome a, KIQ; L1, L2, L3, L7)
 "Question 7.  An Evening at Dunga Beach",
 "On a school trip to Dunga Beach in Kisumu, learners record five events one evening. For each event they note the matter involved and the energy or change involved. They measured a number for only two of the events. Three learners give their ideas about what the records show.",
 "Nekesa: “Only the events where we measured a number are Physics. The others are just everyday life.”",
 "Omondi: “Every event involves matter and energy interacting, so every event is Physics, even with no number.”",
 "Chebet: “Lightning and thunder belong to Geography, so they cannot be Physics as well.”",
 K,
 "i.  Nekesa", "ii.  Omondi", "iii.  Chebet",
 "7b  The learners’ records are in the table (sample data). Which claim do the records support BEST?",
 "A.  Nekesa’s claim", "B.  Omondi’s claim", "C.  Chebet’s claim",
 K, K,
]
Q7_HEAD = ["Event", "Matter involved", "Energy or change involved"]
Q7_TABLE = [
 ["Lightning flashes over the lake", "air and clouds", "electrical energy becomes light and heat"],
 ["Thunder is heard about 3 seconds later", "air", "sound travels through the air"],
 ["A fishing boat’s engine gets hot (about 80 °C)", "engine metal and fuel", "energy from the fuel becomes heat and motion"],
 ["A radio at a stall plays the news", "radio and air", "radio waves become electrical energy, then sound"],
 ["A solar lamp, charged by day, lights the stall", "solar panel, battery and lamp", "light becomes electrical energy, then light"],
]

# answer key (part, correct, "if wrong" text)
KEY = [
 ("1a", "i F   ii T   iii F", "i: M1   ii: M1   iii: M2"),
 ("1b", "B", "A: M1   C: SF   D: M2"),
 ("1c", "D", "A: M2   B: M1   C: M7"),
 ("2a", "i T   ii F   iii F", "i: M4   ii: M5   iii: M3"),
 ("2b", "C", "A: M4   B: M4   D: M3"),
 ("2c", "A", "B: M5   C: M4   D: SF"),
 ("3a", "i T   ii T   iii F", "i: M6   ii: M6   iii: M6"),
 ("3b", "D", "A: M6   B: M1   C: M6"),
 ("3c", "A", "B: M6   C: M7   D: SF"),
 ("4a", "i F   ii F   iii T", "i: M7   ii: M7   iii: M7"),
 ("4b", "A", "B: M7   C: M1   D: SF"),
 ("4c", "C", "A: M7   B: M7   D: SF"),
 ("5a", "i T   ii F   iii F", "i: M8   ii: M9   iii: M8"),
 ("5b", "D", "A: M9   B: M9   C: M8"),
 ("5c", "A", "B: M9   C: M8   D: SF"),
 ("6a", "C  (900 m)", "A: calc: gave the starting height   B: calc: gave the end height   D: calc: added the heights"),
 ("6b", "B  (2 000 − 1 100 = 900 m)", "A: calc: added the heights   C: calc: used one height only   D: calc: divided the heights"),
 ("7a", "i Disagree   ii Agree   iii Disagree", "i: M1   ii: M2   iii: M7"),
 ("7b", "B", "A: M1   C: M7"),
 ("7c", "Written: see Section 7", "—"),
]
CODES = {
 "M1": ("Physics is only formulae, numbers or laboratory experiments to memorise, not a body of knowledge built by observation, measurement and models; an event needs a number or a formula to count as Physics.",
        "Physics is only formulae or laboratory work",
        "Lesson 1 (the class meaning: Physics studies matter, energy and how they interact, a body of knowledge built by observation, measurement and models; the unit names ‘Physics is only formulae’ and ‘only for experiments in a lab’); Lesson 7 (the Final Explanation; ‘check that learners no longer say Physics is only formulae’).",
        ["L1", "L7"]),
 "M2": ("An everyday event (a phone message, steam, stars, leaning at a bend) is not Physics because it is part of daily life; misses that every event involves matter and energy interacting.",
        "Everyday events are not Physics",
        "Lesson 1 (the five Matatu Event Cards, each with ‘what matter’ and ‘what energy or change’; the unit names ‘a phone message is not Physics’); Lesson 2 (sorting everyday things by effect); Lesson 7 (all five events are Physics).",
        ["L1", "L2", "L7"]),
 "M3": ("Groups things by how they look or what they are made of (metal, plastic, shiny) instead of by the energy or effect they show.",
        "Sorts by looks or material, not by effect",
        "Lesson 2 (jiko, torch, bell and mirror sorted under Heat, Light, Sound, Electricity, Motion; the unit asks the teacher to tally learners who group by appearance).",
        ["L2"]),
 "M4": ("Mixes up the branches of Physics: picks a branch from a familiar word, the place where the event happens or the object involved, not from what the branch studies.",
        "Mixes up the branches",
        "Lesson 3 (eight branch cards with one-line scopes; event cards matched with evidence: headlights, radiator steam, SMS, the lean at the bend, stars, the mirror, the solar panel).",
        ["L3"]),
 "M5": ("Thinks one event belongs to only one branch, or that the branches are separate subjects that never overlap.",
        "One event, one branch only",
        "Lesson 3 (the M-Pesa SMS needs waves and electronics; the class discusses why some events need more than one branch).",
        ["L3"]),
 "M6": ("Thinks Physics matters only to scientists, or only in one place (laboratories, electricity), not in transport, energy, communication, health and farming.",
        "Physics matters only to scientists",
        "Lesson 4 (five sector fact cards: matatu brakes, Olkaria about 800 MW, M-Pesa SMS, X-ray and ultrasound at Nakuru Level 5 Hospital, solar water pumps; the unit names ‘Physics is only for scientists’).",
        ["L4"]),
 "M7": ("Thinks Physics is separate from other subjects (‘a lonely subject’), or that an event studied in another subject cannot also be Physics.",
        "Physics is separate from other subjects",
        "Lesson 5 (six Link Cards: Mathematics, Geography, Biology, Chemistry, Agriculture, Computer Science; Wambui’s question ‘Is Physics a lonely subject?’).",
        ["L5"]),
 "M8": ("Has a narrow or wrong idea of Physics careers: the only Physics job is teaching or laboratory work, or a career is matched to a branch it does not use.",
        "Narrow or wrong idea of Physics careers",
        "Lesson 6 (Career Evidence Cards: job, branch, matatu event or sector, who can do it; the myth ‘Physics jobs are only in laboratories’); Lesson 7 (career charts link career, branch, event, sector and subject).",
        ["L6", "L7"]),
 "M9": ("Believes a gender or ability myth: Physics and its careers are for boys only, or only for geniuses.",
        "Gender or ability myth about Physics",
        "Lesson 6 (the Myth Check: ‘Physics is only for boys’, ‘You must be a genius to do Physics’; the fictional role models; KICD PCI Gender Disparity); Lesson 1 (every passenger meets Physics).",
        ["L6", "L1"]),
 "SF": ("Does not link the idea to the situation (an idea unrelated to the matatu, the farm, the subjects or the career).",
        "Does not link the idea to the situation",
        "The driving question and the Final Explanation (L1, L7).",
        ["L1", "L7"]),
 "calc": ("Calculation error with heights: adds the heights, gives one height in place of the difference, or divides.",
        "Calculation error",
        "Numbers from the journey: the climb 2 200 − 1 700 = 500 m (L5) and the coolant rise 95 − 30 = 65 °C (L2, L3, L5).",
        ["L5", "L2"]),
}
CODE_ORDER = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "SF", "calc"]
LINE_DESC = {
 "1a i": "Physics is only formulae memorised in class", "1a ii": "Physics studies matter, energy and how they interact", "1a iii": "the M-Pesa message is not Physics",
 "1b": "why all five matatu events are Physics", "1c": "reason: Physics is knowledge built by observing and measuring",
 "2a i": "radio waves belong to the branch waves", "2a ii": "one event belongs to only one branch", "2a iii": "group things by what they are made of",
 "2b": "branches for the message reaching the phone", "2c": "reason: one event can need two branches",
 "3a i": "the doctor's X-ray uses Physics", "3a ii": "solar pumps work by Physics ideas about energy", "3a iii": "life would go on the same without Physics",
 "3b": "reply to Kipkemboi (Physics only for scientists)", "3c": "reason: plant, pumps and X-ray use Physics",
 "4a i": "an idea in Geography cannot also be Physics", "4a ii": "Physics is a lonely subject", "4a iii": "seeing the headlights uses light ideas in Biology",
 "4b": "how Physics relates to other subjects", "4c": "reason: light in Biology, heat in Chemistry",
 "5a i": "a geothermal engineer uses thermodynamics", "5a ii": "Physics careers are for boys", "5a iii": "the only Physics job is teaching",
 "5b": "reply to Kipchumba (careers for boys and geniuses)", "5c": "reason: interest and study decide a career",
 "6a": "height climbed, Kisumu to Kericho", "6b": "working for the height climbed",
 "7a i": "Nekesa: only measured events are Physics", "7a ii": "Omondi: every event is matter and energy interacting", "7a iii": "Chebet: lightning is Geography, not Physics",
 "7b": "claim the records support",
}
def code_lines():
    out = {c: [] for c in CODE_ORDER}
    for part, cor, wrong in KEY:
        for lab, code in re.findall(r"\b([ivx]+|[A-D]):\s*([A-Za-z0-9]+)", wrong):
            out[code].append(part + " " + lab)
    return out

# ---------------------------------------------------------------- QUESTION BOOKLET and ANSWER SHEET
def do_booklet(d):
    E = elems(d)
    paras = [e for e in E if isinstance(e, Paragraph) and e.text.strip()]
    if len(paras) != len(BOOKLET): sys.exit(f"booklet paragraphs {len(paras)} != {len(BOOKLET)}")
    for p, t in zip(paras, BOOKLET):
        if t is not None: set_text(p, t)
    t = [e for e in E if isinstance(e, Table)][0]
    fill(t, Q7_TABLE); fill_head(t, Q7_HEAD)
    hf_swap(d)
def do_answer(d):
    E = elems(d)
    setp(E, 0, "ANSWER SHEET  ·  Introduction to Physics (Physics Grade 10)", "ANSWER SHEET")
    hf_swap(d)

# ---------------------------------------------------------------- TEACHER GUIDE
def do_guide(d):
    E = elems(d)
    setp(E, 1, "Teacher Guide: Introduction to Physics Pre/Post Assessment", "Teacher Guide")
    setp(E, 2, f"Physics Grade 10  ·  KICD Sub-Strand 1.1 Introduction to Physics  ·  Unit ID {UNIT_ID}  ·  Use with the Question Booklet and Answer Sheet", "Physics Grade 10")
    setp(E, 5, "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 7. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.", "The pretest")
    setp(E, 10, "Posttest: one session AFTER Lesson 7. It does not replace the Final Explanation, which is the unit’s summative task.", "Posttest")
    setp(E, 13, "Not tested on paper: the group and hands-on work (the Matatu Event Cards, the jiko, torch, bell and mirror stations, the branch card sort, the sector jigsaw, the subject Link Cards, the resource person or media search, the career charts and gallery walk, the Driving Question Board and the class model). Assess these by observation during the lessons. The paper items test the reasoning behind them.", "Not tested")
    setp(E, 14, "Learners do not need a calculator. In Question 6 the rule (height climbed = height at the end − height at the start) is given and the numbers are chosen to work by hand.", "Learners do not")
    setp(E, 15, "Taught in the unit but not tested here: recall of the eight branch names (they are printed in the stem of Question 2); recall of the career list (Lesson 6) and of the sector facts (Lesson 4); the numbers on the Lesson 1 and 3 event cards (12 V battery, 110 W, about 9 A, about 3 seconds, about 40 km/h). Lists of careers, sectors and subjects are not asked for as answers: each item asks learners to reason about a situation. Outcome f (appreciate) is an attitude; Question 3 tests the reasoning behind it.", "Taught in the unit")
    t = E[23]
    cell_set(t.rows[0].cells[1], "KICD Sub-Strand 1.1 learning outcome")
    fill(t, [
     ["1  The Mwangaza Express at Dusk", "a) explain Physics as a body of knowledge in science (matter, energy and how they interact; built by observation, measurement and models); KIQ: how is Physics relevant in day-to-day life?", "L1, L2 (L7)"],
     ["2  The Phone and the Solar Panel", "b) describe the branches of Physics as a field of study (matching an event to branches; one event can need two); line 2a iii: grouping things by the effect they show (Lesson 2, supports a)", "L3 (L2)"],
     ["3  A Day Without Physics?", "c) outline the importance of Physics in day-to-day life (energy, farming, health); f) appreciate the importance of Physics (the reasoning only)", "L4"],
     ["4  Physics in Other Subjects", "d) relate Physics to other fields of study (Geography, Chemistry, Biology)", "L5"],
     ["5  Career Day in Nakuru", "e) identify possible career opportunities in the field of Physics; PCI gender disparity (myths about who can do Physics)", "L6, L7"],
     ["6  The Climb to Kericho", "d) relate Physics to other fields of study (a height difference used in Geography and Physics, as in the Lesson 5 Link Card: 2 200 − 1 700 = 500 m); beyond KICD: the subtraction itself", "L5 (L2, L3)"],
     ["7  An Evening at Dunga Beach", "a) explain Physics as a body of knowledge in science (every event involves matter and energy interacting); d) an event can also be studied in another subject", "L1, L2, L7 (L5)"],
    ])
    setp(E, 24, "Outcome f is an attitude (“appreciate the importance of Physics in day-to-day life”). It is not scored as an attitude; the reasoning behind it is in Question 3. The KICD rubric for this sub-strand (‘ability to explain the importance of Physics and possible career opportunities related to it’) is covered by Questions 3 and 5.", "Outcome")
    notes = [
     ("Question 1.  The Mwangaza Express at Dusk",
      "Whether learners can say what Physics is (the study of matter, energy and how they interact; a body of knowledge built by observation, measurement and models) and use it to decide that all five matatu events are Physics (Lessons 1 and 2).",
      "Learners may think Physics is only formulae or laboratory work (M1), or that an everyday event such as a phone message is not Physics (M2). Some put steam and stars in other subjects only (M7).",
      "Lesson 1 (the Matatu Event Cards): for each event ask ‘What matter is involved? What energy or change?’ Then ask: ‘Did we need a formula to see that?’"),
     ("Question 2.  The Phone and the Solar Panel",
      "Whether learners can match an event to the branches that study it (radio waves: waves; the phone’s circuits: electronics) and know that one event can need two branches (Lesson 3). Line 2a iii checks the Lesson 2 idea that things are grouped by the effect they show.",
      "Learners may pick a branch from a familiar word or place, such as ‘the sky’ for astronomy (M4), or think an event can belong to one branch only (M5). Some group things by what they are made of (M3).",
      "Lesson 3 (the branch cards and the SMS discussion): ask ‘What does each branch study? Which part of the message does each branch explain?’ For 2a iii, Lesson 2: ‘Did the torch go under one heading or two? Why?’"),
     ("Question 3.  A Day Without Physics?",
      "Whether learners can explain why Physics matters in Kenyan daily life using examples from more than one sector: energy (Olkaria), farming (solar pumps) and health (the X-ray) (Lesson 4).",
      "Learners may think Physics matters only to scientists in laboratories, or only for electricity (M6), or that Physics is only formulae (M1). Some put geothermal steam in Geography only (M7).",
      "Lesson 4 (the five sector fact cards and the jigsaw): ask ‘What would stop in Nakuru without this Physics?’ for each card."),
     ("Question 4.  Physics in Other Subjects",
      "Whether learners can relate Physics to other subjects: ideas such as light, heat and height are used in Biology, Chemistry and Geography, and an event can be studied in two subjects at once (Lesson 5).",
      "Many learners think Physics is ‘a lonely subject’, or that an event studied in Geography or Chemistry cannot also be Physics (M7). Some think Physics is just Mathematics (M1).",
      "Lesson 5 (the six Link Cards): ask ‘What is the Physics idea inside this subject card?’ Return to Wambui’s question: ‘Is Physics a lonely subject?’"),
     ("Question 5.  Career Day in Nakuru",
      "Whether learners can link a Physics career to the branch it uses (a geothermal engineer uses thermodynamics) and reject myths about who can do Physics (Lessons 6 and 7).",
      "Learners may think the only Physics job is teaching or laboratory work, or match a career to a branch it does not use (M8). Some hold the myths that Physics careers are for boys or for geniuses (M9).",
      "Lesson 6 (the Career Evidence Cards and the Myth Check): ask ‘What evidence did the resource person or the profile cards give about who does this job?’ Handle the gender discussion respectfully; no learner is teased about the career they choose."),
     ("Question 6.  The Climb to Kericho",
      "Whether learners can work out a height difference from two heights above sea level, as in the Lesson 5 Geography Link Card (the climb from about 1 700 m to about 2 200 m is 500 m). The rule is given.",
      "Learners may add the heights (3 100 m), give one height in place of the difference (1 100 m or 2 000 m), or divide (all calc).",
      "Lesson 5 (the Link Cards, the ‘checker of numbers’ role): ask ‘Where did the bus start, where did it end, and how much higher is the end?’"),
     ("Question 7.  An Evening at Dunga Beach",
      "Whether learners can use records of five new events to decide whether an event must have a measured number to be Physics, in a situation never taught (an evening at Dunga Beach).",
      "Many learners think only measured or formula events are Physics (M1), or that lightning and thunder belong to Geography and not Physics (M7). Some ignore the table and answer from the idea ‘Physics is numbers’.",
      "Lessons 1, 2 and 7 (the event table with ‘what matter’ and ‘what energy or change’): ask ‘Which events have no number? Do they still have matter and energy?’"),
    ]
    for k, (h, a, b, c) in enumerate(notes):
        setp(E, 26 + 2 * k, h, "Question")
        t = E[27 + 2 * k]
        cell_set(t.rows[0].cells[1], a); cell_set(t.rows[1].cells[1], b); cell_set(t.rows[2].cells[1], c)
    fill(E[42], [[p, c, w] for p, c, w in KEY])
    setp(E, 43, "Question 6 working: height climbed = 2 000 m − 1 100 m = 900 m. Wrong answers: 3 100 m adds the heights; 1 100 m is the starting height and 2 000 m the end height (no subtraction); about 1.8 divides one height by the other and has no unit of height.", "Question 6 working")
    fill(E[47], [[c, CODES[c][0], CODES[c][2]] for c in CODE_ORDER])
    fill(E[50], [[c, CODES[c][1], ""] for c in CODE_ORDER])
    t = E[53]; cell_set(t.rows[4].cells[1], "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: Physics is only formulae; a phone message is not Physics; Physics careers are for boys).")
    fill(E[57], [
     ["1  The Mwangaza Express at Dusk", "1a: 1 per line (3);  1b: 1;  1c: 1", "5"],
     ["2  The Phone and the Solar Panel", "2a: 1 per line (3);  2b: 1;  2c: 1", "5"],
     ["3  A Day Without Physics?", "3a: 1 per line (3);  3b: 1;  3c: 1", "5"],
     ["4  Physics in Other Subjects", "4a: 1 per line (3);  4b: 1;  4c: 1", "5"],
     ["5  Career Day in Nakuru", "5a: 1 per line (3);  5b: 1;  5c: 1", "5"],
     ["6  The Climb to Kericho", "6a: 1;  6b: 1", "2"],
     ["7  An Evening at Dunga Beach", "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7"],
     ["Total", "", "34"],
    ])
    t = E[59]
    cell_set(t.rows[1].cells[1], "Uses the records. For example: the lightning and the radio have no number, yet each row names matter (air and clouds; radio and air) and an energy or change (light and heat; radio waves to sound). Or: the rows with a number (3 seconds, about 80 °C) and the rows without one all show matter and energy.")
    cell_set(t.rows[2].cells[1], "Every event involves matter and energy interacting, so all five are Physics whether or not a number was measured; an event such as lightning can also be studied in another subject. Omondi’s claim is the one the records support.")
    cell_set(t.rows[3].cells[1], "For example: name the branch for each event (lightning: electricity and magnetism; thunder and the radio: waves; the engine: thermodynamics; the solar lamp: modern physics); time the gap between more lightning flashes and their thunder; measure the temperature of the lamp or the radio after an hour.")
    setp(E, 60, "A learner who chose Nekesa’s or Chebet’s claim can still earn the evidence point if the evidence would genuinely test a claim.", "A learner who chose")
    hf_swap(d)

# ---------------------------------------------------------------- BUILD LOG
def do_log(d):
    E = elems(d)
    setp(E, 1, "Build Log: Introduction to Physics Pre/Post Assessment (v2)", "Build Log")
    setp(E, 2, f"Physics Grade 10  ·  KICD Sub-Strand 1.1 Introduction to Physics (repo module {MOD}, folder SS1.1_Introduction_to_Physics)  ·  Unit ID {UNIT_ID}  ·  Built by Claude (P1), 12 December 2026 (a new set: no earlier version exists)", "Physics Grade 10")
    fill(E[4], [
     ["Unit ID", f"{UNIT_ID} (META.unitId in generators/data/{MOD}_data.js). Printed in the Teacher Guide header and here (permanent-ID rule, coordination issue 23). Lesson IDs are in Section 9."],
     ["Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (version 2.0, approved 3 December 2026). Followed as written, with the same exception as Chemistry 1.1: the Guide says introduction sub-strands are mostly careers and branches and are not built unless SeaVuria asks; this unit is new (P0 brief 20261213T015810Z-P1) and the set was built on request, as Chemistry 1.1 was after Mark’s 2026-12-12 decision. KICD numbering is authoritative; the answer sheet keeps the template format; inputs and outputs stay in the repository."],
     ["Unit", f"generators/data/{MOD}_data.js (the source of truth), read in full: seven lessons of 40 minutes with their lessonIds and titles, the unit text, the phenomenon (the Mwangaza Express at dusk), the supporting phenomena and the safety notes. The unit’s title line reads ‘Sub-Strand 1.1 (7 Lessons)’. The lesson-sequence docx, the quiz JSON and the Final Explanation were not opened separately. No ‘Codex_’ file and no Archive folder was used."],
     ["KICD", "data/new_units_2026-12-13/kicd/phys_intro_kicd.txt (extract of data/raw/curriculum_text/g10_physics_kicd_layout.txt lines 359-413, PDF pp.18-20, and the Strand 1.0 rubric row, pp.43-44) and data/new_units_2026-12-13/kicd_coverage_phys_intro.md. Strand 1.0 Mechanics and Thermal Physics, Sub-Strand 1.1 Introduction to Physics (7 lessons)."],
     ["Template and models", "data/pre_post_assessments/Physics_Current_Electricity_v2/ (7 questions, 31 circled lines, 34 points, Q1 to Q5 bundles, one calculation Q6, one argument Q7) was used as the template and all text was swapped in place (script prepost_v2_phys_intro.py, modelled on prepost_v2_chem_1_1.py for Introduction to Chemistry). It is a finished Physics v2 set with the full structure and a lesson-coverage section in its log. No question was copied from any set."],
     ["Style models", "Carbon TIME style (true/false bundles, choose-then-explain, written reasoning) as used in the template. The Carbon TIME source files were not re-read."],
    ])
    setp(E, 6, "The KICD design for 1.1 has no ‘include’, ‘exclude’ or ‘omit’ wording and lists no calculation, apparatus or practical, so no explicit depth limit applies. Coverage table:", "The KICD design")
    fill(E[7], [
     ["a) explain Physics as a body of knowledge in science", "L1, L2 (L7)", "Physics studies matter, energy and how they interact; a body of knowledge built by observation, measurement and models; the five matatu events (L1); sorting everyday things by effect (L2).", "Yes: Q1, Q7"],
     ["b) describe the branches of Physics as a field of study", "L3 (L7)", "Eight branches with a one-line scope each; seven event cards matched with evidence; the SMS needs waves and electronics.", "Yes: Q2 (matching a situation; the names are given, not recalled)."],
     ["c) outline the importance of physics in day-to-day life", "L4 (L7)", "Five sectors: transport (brakes), energy (Olkaria about 800 MW), communication (SMS), health (X-ray, ultrasound), farming (solar pumps).", "Yes: Q3 (energy, farming, health). Transport and communication appear in Q1 and Q2."],
     ["d) relate Physics to other fields of study", "L5 (L7)", "Six Link Cards: Mathematics (about 40 km/h), Geography (500 m climb), Biology (X-ray, the eye), Chemistry (coolant about 95 °C), Agriculture (solar pumps), Computer Science (SMS).", "Yes: Q4, Q6 (a height difference), Q7 line iii."],
     ["e) identify possible career opportunities in the field of Physics", "L6, L7", "Career Evidence Cards (eight careers), resource person or media, fictional role models, career charts.", "Yes, as reasoning: Q5 (a career linked to its branch; the only-teaching myth). No career is asked for as recall."],
     ["f) appreciate the importance of Physics in day-to-day life", "L4, L7", "Captions, exit ticket ‘Physics matters to me because…’.", "Not scored (an attitude). The reasoning behind it: Q3."],
     ["KIQ: How is Physics relevant in day-to-day life?", "L1 to L7", "DQB Q1 to Q5 answered in L7.", "Yes: Q1, Q3, Q7"],
     ["Content: meaning of Physics as a body of knowledge in science", "L1, L2", "As (a).", "Yes: Q1, Q7"],
     ["Content: branches of Physics (mechanics, electricity and magnetism, thermodynamics, geometrical optics, waves, electronics, modern physics, astronomy)", "L3", "As (b).", "Yes: Q2 (waves, electronics, thermodynamics, astronomy in the options), 5a i (thermodynamics). Recall of the list is not tested."],
     ["Content: importance of Physics in day-to-day life", "L4", "As (c).", "Yes: Q3"],
     ["Content: relationship of Physics with other fields of study", "L5", "As (d).", "Yes: Q4, Q6"],
     ["Content: possible career opportunities beyond Senior School", "L6, L7", "As (e).", "Yes: Q5"],
     ["Experiences: discuss meaning, branches, importance, links with other subjects; search careers with a resource person or media; design and present career charts", "L1 to L7", "Group discussions, jigsaw, card sorts, resource person, career charts, gallery walk.", "The reasoning only (Q1 to Q5). The discussions, the search and the charts are practical: not tested."],
     ["PCI Gender Disparity: myths and misconceptions about Physics careers", "L6 (L1, L5)", "Myth Check: ‘Physics is only for boys’, ‘You must be a genius to do Physics’.", "Yes: Q5 (5a ii, 5b, 5c; M9)."],
     ["Rubric: ability to explain the importance of Physics and possible career opportunities related to it", "L4, L6, L7", "Final Explanation and career charts.", "Yes: Q3 and Q5 (circled answers)."],
     ["Beyond KICD 1.1: the subtraction of two heights (2 200 − 1 700 = 500 m) and the temperature rise (95 − 30 = 65 °C)", "L2, L3, L5", "Taught as ‘numbers from the journey’ on the Link Cards and event cards.", "Tested in Q6 (Pattern C) with new heights and the rule given. See Section 5."],
    ])
    setp(E, 9, "Nine misconception codes (M1 to M9) plus SF and calc, listed with the unit lessons in the Teacher Guide, Section 5, and in prepost_v2_phys_intro_codes.json. The unit names several of them itself: ‘Physics is only formulae’ and ‘only for experiments in a lab’ (M1, L1, L4, L7), ‘a phone message is not Physics’ (M2, L1), learners who group ‘by appearance’ (M3, L2), ‘only one kind of Physics’ (M5, L3), ‘Physics is only for scientists’ (M6, L4), ‘Is Physics a lonely subject?’ (M7, L5), ‘Physics jobs are only in laboratories’ (M8, L6) and ‘Physics is only for boys’, ‘You must be a genius to do Physics’ (M9, L6).", "Nine")
    setp(E, 10, "Seven questions: 1 The Mwangaza Express at Dusk (a, KIQ), 2 The Phone and the Solar Panel (b; 2a iii supports a), 3 A Day Without Physics? (c, f), 4 Physics in Other Subjects (d), 5 Career Day in Nakuru (e, PCI), 6 The Climb to Kericho (d, the calculation), 7 An Evening at Dunga Beach (a, d; the argument item).", "Seven")
    setp(E, 11, "Anchoring phenomenon (the Mwangaza Express at dusk, with its five events) used in Q1 and Q4. Supporting phenomena used: the boda boda rider’s phone charged from a solar panel (Q2), the X-ray at a hospital (Q3). Sector facts from Lesson 4 (Olkaria, solar pumps, Nakuru Level 5 Hospital) in Q3. Transfer situations never taught: the bus from Kisumu to Kericho (Q6), the evening at Dunga Beach (Q7; the lightning and thunder echo the unit’s supporting phenomenon over Lake Victoria, but the records and claims are new), the career day (Q5).", "Anchoring")
    setp(E, 13, "No diagrams or pictures are used; the matatu scene, the branch names and the records are given in words.", "No diagrams")
    block(E, 15, 24, [
     "1. Scope. The Guide says introduction sub-strands are mostly careers and branches and are not built unless SeaVuria asks. This unit also teaches the meaning of Physics, importance by sector and links to other subjects. The test covers the reasoning the lesson plans teach and KICD lists; it does not test recall of the branch list, the career list, the sectors or the subjects.",
     "2. Lesson count agrees: KICD ‘Introduction to Physics (7 lessons)’; unit ‘7 lessons × 40 minutes = 280 minutes total’.",
     "3. KICD lists no calculation. The unit’s Link Cards and event cards use numbers (2 200 − 1 700 = 500 m; 95 − 30 = 65 °C; about 40 km/h means about 40 km in 1 h). Q6 tests the height subtraction only, with the rule given (Section 5).",
     "4. Beyond KICD 1.1, taught in the unit and not tested: the photoelectric effect for the solar panel and the phone camera sensor (Lesson 3, ‘modern physics’); inertia for the lean at the bend (Lesson 3); the headlight figures 12 V, 2 × 55 W = 110 W, about 9 A (Lessons 1 and 3). The solar panel appears in Q2 only as the situation; line 2a iii is about grouping, and the solar panel is not asked about.",
     "5. Facts to check, not errors found: Olkaria ‘about 800 MW’ (Lesson 4; the installed Olkaria complex is in this range); the Kijabe road ‘about 2 200 m’ and Nairobi ‘about 1 700 m’ (Lessons 1, 4, 5); 12 V × 9 A ≈ 108 W against 110 W for the two lamps (rounded, Lesson 3). None of these numbers is used in an answer.",
     "6. The fictional role models (Eng. Wanjiru at KenGen, Dr. Achieng at Kenyatta National Hospital) must be labelled fictional (Lessons 6 and 7). The test does not use them; Q5 uses an unnamed resource person and the learner Wanjiku.",
     "7. Lesson 7 is synthesis (career charts, the Final Explanation, the final model) and has no new central idea; it is covered by Q1, Q5 and Q7 and by the Final Explanation, not by a line of its own.",
     "8. Safety: Lesson 2 says no charcoal jiko is lit in the classroom and no mirror is used to direct sunlight at anyone’s eyes. No item describes or asks for any practical.",
    ])
    block(E, 26, 41, [
     "Pretest and posttest are identical, taken before Lesson 1 and after Lesson 7 (the unit’s count, which matches KICD’s 7).",
     "Scope decision: as for Chemistry 1.1, the set tests the reasoning the lessons teach: what Physics is and that everyday events are Physics (Q1, Q7), matching an event to branches (Q2), why Physics matters (Q3), Physics in other subjects (Q4, Q6), careers and the gender myth (Q5). No list (branches, careers, sectors, subjects) is asked for as recall.",
     "Template: Current Electricity v2 (7 questions, 31 lines, 34 points). All text was replaced. Layout, the answer-sheet grid (one calculation Q6 with two lines, one argument Q7 with three claims) and the table structure are unchanged; the Q7 table keeps three columns and five rows; the Teacher Guide and Build Log tables were resized to this unit.",
     "Pattern C is included although KICD 1.1 lists no calculation, to keep the template’s shape (one calculation, 2 points), because the unit teaches and checks the climb 2 200 − 1 700 = 500 m (Lesson 5, ‘checker of numbers’) and the rise 95 − 30 = 65 °C (Lessons 2, 3, 5). The rule is GIVEN. A teacher may judge that Q6 is too easy for Grade 10 or not needed (Section 8); it is 2 of 34 points.",
     "The branch names are printed in the Q2 stem so that no item depends on recalling the list of eight.",
     "Careers: Q5 asks about one career (geothermal engineer) linked to its branch, the only-teaching myth and the gender and ability myths. No career title is an answer to any item. The gender lines (5a ii, 5b A and B, 5c B) are False or wrong options; learners are asked to reject the myth.",
     "KICD numbering is used in all labels: ‘KICD Sub-Strand 1.1 Introduction to Physics’. The repository module is phys_intro; the folder is SS1.1_Introduction_to_Physics.",
     f"Permanent ID rule (coordination issue 23): the unit’s unitId {UNIT_ID} is printed in the Teacher Guide (subtitle and header) and in this log. It was read from META.unitId in generators/data/{MOD}_data.js.",
     "KICD levels are given for the five bundle questions (1 to 5). Q6 and Q7 are points only. Overall cut-offs are the exemplar’s (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
     "Several bundles share one code across their lines (Q3a: M6 on all three; Q4a: M7 on all three). That keeps the nine-code cap, as in the template, but a wrong line then shows the code, not which sector or subject was missed.",
     "Words outside KICD and the unit, used only in the situations: boda boda, shop, customer, bus, sea level, career day, profile cards, cousin, records, stall, fishing boat, beach. All other terms (matter, energy, branches and their names, sector, geothermal, solar panel, radio waves, circuits, X-ray, coolant, resource person, career, engineer, radiographer, meteorologist) come from KICD or the unit.",
     "Kenyan places: Kijabe, Kisumu, Naivasha, Olkaria, Nakuru, Nairobi, Kericho, Dunga Beach. Names: Wambui and Baraka (the unit’s own passengers), Kipkemboi, Halima, Wanjiku, Kipchumba, Nekesa, Omondi, Chebet.",
     "British spelling; SI units (m, MW, °C, seconds).",
     "The answer sheet is the template’s (Pressure layout): name, admission number, class, PRE/POST, circling grid, one written box. The keys are by line, so they carry over to a redesigned sheet.",
    ])
    fill(E[43], [
     ["Q3 stem", "Olkaria about 800 MW", "The unit’s own figure (Lesson 4). Not used in any answer."],
     ["Q4 stem", "about 1 700 m (Nairobi), about 2 200 m (near Kijabe), about 95 °C (coolant)", "The unit’s own figures (Lessons 1, 2, 5). Not used in any answer."],
     ["Q6", "Kisumu about 1 100 m and Kericho about 2 000 m above sea level; answer 900 m. Wrong: 1 100 m, 2 000 m, 3 100 m, about 1.8", "Rounded real heights (Kisumu about 1 130 m, Kericho about 2 000 m). By hand: 2 000 − 1 100 = 900; 2 000 + 1 100 = 3 100; 2 000 ÷ 1 100 ≈ 1.82."],
     ["Q7 table (sample data)", "Thunder about 3 seconds after the lightning; boat engine about 80 °C; the other three rows have no number", "Invented to look like a real evening by Lake Victoria. A 3-second gap means a storm about 1 km away (sound about 340 m/s), which is realistic; the gap is not used in any answer. An outboard engine block at about 80 °C is realistic. The table is labelled ‘sample data’."],
    ])
    fill(E[45], [
     ["Every question tests a KICD outcome; nothing beyond KICD is tested.", "Done, with one scoped exception the lesson plans justify: the height subtraction in Q6 (Lesson 5; KICD lists no calculation). Map in Section 2 and the Teacher Guide. Lists of branches, careers, sectors and subjects are not tested as recall."],
     ["Every term used appears in the KICD design or the unit.", "Done, with the everyday words listed in Section 5."],
     ["28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.", "Done. 31 circled lines (15 true/false, 3 agree/disagree, 13 lettered); one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34)."],
     ["Answer sheet fits on ONE A4 page.", "Checked by the checker script (converted to PDF)."],
     ["Correct answers spread across A–D (no letter above 40%).", "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5b, 5c, 6a, 6b, 7b): BDCADAACDACBB. Shares: A 4/13 = 31%, B 3/13 = 23%, C 3/13 = 23%, D 3/13 = 23%. The correct option is not the longest in any lettered item (checker)."],
     ["True/False order varies between bundles.", "Done. Q1 F T F; Q2 T F F; Q3 T T F; Q4 F F T; Q5 T F F. Q7a: Disagree, Agree, Disagree."],
     ["Every wrong option has a misconception code.", "Done. Each wrong option and each line has exactly one code in the key; none was left uncoded."],
     ["All contexts Kenyan; British spelling; SI units; constants stated.", "Done. Metres, megawatts, degrees Celsius, seconds. No constant is needed."],
     ["Every calculation re-worked by hand; every answer key entry double-checked.", "Done. Q6: 2 000 − 1 100 = 900 m; wrong: 3 100 (added), 1 100 and 2 000 (one height), about 1.8 (divided). Q7 rows checked against the three claims by hand: all five rows name matter and an energy or change; only rows 2 and 3 carry a number."],
     ["Data tables realistic and labelled ‘sample data’.", "Done (Q7b); see Section 6."],
     ["No item depends on a practice KICD advises against.", "Done. No practical is described; no item asks learners to light a jiko, touch anything hot or look at the Sun. KICD gives no safety limit for this sub-strand."],
     ["Build log lists all unit problems, assumptions and invented numbers.", "Done (Sections 4, 5, 6)."],
    ])
    block(E, 47, 56, [
     "Scope: is a test on an introduction unit worth giving at all? The Guide says not to build it unless SeaVuria asks. This set tests only reasoning the lessons teach; the teacher may prefer a shorter test.",
     "Q6 is a one-step subtraction with the rule given. KICD 1.1 lists no calculation. Keep it, or replace it with a sixth bundle (for example on the sector or subject links)?",
     "Q2 prints the eight branch names in the stem. Should learners recall them instead? That would test recall, which the Guide avoids.",
     "Q5 tests careers through one career (geothermal engineer) and the gender and ability myths. Is that enough for KICD outcome e and the rubric row on careers?",
     "Q7 uses lightning and thunder, which the unit names as a supporting phenomenon over Lake Victoria. Is an evening at Dunga Beach different enough to count as a transfer situation?",
     "Q3 and Q4 use the unit’s own sector and subject facts. Is that too close to Lessons 4 and 5 for a pretest, or a fair check of what was taught?",
     "Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes).",
     "Q6 and Q7 are points only. Do teachers want KICD levels for them as well?",
     "Hand-over: built for Physics KICD Sub-Strand 1.1 Introduction to Physics (this set) for P0 brief 20261213T015810Z-P1. A draft for teacher review and sign-off; not uploaded to Drive; not teacher-reviewed.",
    ])
    setp(E, 58, f"Permanent IDs for Unit {UNIT_ID}, from generators/data/{MOD}_data.js. The Teacher Guide names lessons by number.", "Permanent IDs")
    fill(E[59], [[str(k), lid, title] for k, (lid, title) in enumerate(LES, 1)])
    setp(E, 60, "10  Template and scope", "10  v2")
    block(E, 61, 66, [
     "This is a new set; there is no v1. It was built on the CURRENT seven lessons, cited by permanent lessonId, from the structure of Physics_Current_Electricity_v2. Every line, option, key entry, code, table and log entry was written for this unit; nothing from Current Electricity remains except the layout.",
     "Scope: see Section 5 and Section 2. Branches appear as matching a situation (Q2); careers as one career linked to its branch and the myths (Q5); no list is recalled. Practical and group work (cards, stations, jigsaw, resource person, charts, DQB, class model) is not tested on paper.",
     "Answer-key letters are spread A to D as shown in Section 7. The True/False pattern is Q1 F T F, Q2 T F F, Q3 T T F, Q4 F F T, Q5 T F F.",
    ])
    setp(E, 67, "11  Code list (nine codes plus SF and calc)", "11  Code")
    block(E, 68, 70, [
     "M1 Physics is only formulae or laboratory work; M2 everyday events are not Physics; M3 sorts by looks or material, not by effect; M4 mixes up the branches; M5 one event, one branch only; M6 Physics matters only to scientists; M7 Physics is separate from other subjects; M8 narrow or wrong idea of Physics careers; M9 gender or ability myth about Physics; SF does not link the idea to the situation; calc calculation error. The nine-code cap is reached.",
     "Each wrong option carries exactly one code. M3 and M5 have two lines each (Lesson 2 sorting and the one-branch idea). M7 is carried by Q4 and by options in Q1, Q3 and Q7. The codes and the lines that carry them are in prepost_v2_phys_intro_codes.json.",
    ])
    setp(E, 71, "12  Lesson coverage (by permanent lessonId)", "12  Lesson")
    cov = [
     "Q1 (all lines; the meaning of Physics, every matatu event is Physics; M1, M2) and Q7 (7a, 7b; M1, M2). Predicting and the event table are practical.",
     "Q2 2a iii (grouping by effect, not by material; M3) and Q7 (matter and energy in every row; M2). The four stations are practical.",
     "Q2 2a i, 2a ii, 2b, 2c (matching an event to branches; one event can need two; M4, M5) and 5a i (a career’s branch). Recall of the eight names is not tested.",
     "Q3 (all lines; importance in energy, farming and health; M6).",
     "Q4 (all lines; Physics in Geography, Chemistry and Biology; M7), Q6 (the height difference; calc) and 7a iii (M7).",
     "Q5 (all lines; a career and its branch, the only-teaching myth, the gender and ability myths; M8, M9).",
     "No line of its own: Lesson 7 is synthesis. Its ideas (all five events are Physics; careers linked to branches) are in Q1, Q5 and Q7, and the Final Explanation is the unit’s summative task.",
    ]
    fill(E[72], [[str(k), lid, cov[k - 1]] for k, (lid, title) in enumerate(LES, 1)])
    setp(E, 73, "Weakest links: Lesson 7 has no line of its own; Lesson 2 has one line (2a iii) and shares Q7; Lesson 6’s resource-person search and Lesson 7’s career charts are practical. If lessons are added or renumbered, re-check the lesson numbers in the Teacher Guide (the KICD table, the ‘If many miss it’ lines, the ‘Where the unit addresses it’ column, ‘before Lesson 1 and after Lesson 7’) and Section 9. The lessonIds do not change.", "If lessons")
    hf_swap(d)

# ---------------------------------------------------------------- build
def build():
    os.makedirs(DST, exist_ok=True)
    fns = {"QuestionBooklet": do_booklet, "AnswerSheet": do_answer, "TeacherGuide": do_guide, "BuildLog": do_log}
    for kind, fn in fns.items():
        src = glob.glob(SRC + f"*{kind}_v2.docx")[0]
        d = docx.Document(src)
        fn(d)
        out = DST + os.path.basename(src).replace("Physics_Current_Electricity", "Physics_Introduction_to_Physics")
        d.save(out); print("wrote", out)
    lines = code_lines()
    js = {"unit": "phys_intro Introduction to Physics", "unitId": UNIT_ID, "template": "Physics_Current_Electricity_v2",
          "lessons": {f"L{k}": lid for k, (lid, t) in enumerate(LES, 1)},
          "codes": [{"id": c, "wording": CODES[c][0], "short": CODES[c][1], "lessons": CODES[c][3],
                     "lessonIds": [LES[int(x[1:]) - 1][0] for x in CODES[c][3]],
                     "addressed_in_unit": CODES[c][2],
                     "question_lines": [{"line": ln, "about": LINE_DESC.get(ln if ln.split()[-1] in ("i", "ii", "iii") else ln.split()[0], "")} for ln in lines[c]]} for c in CODE_ORDER]}
    with open(HERE + "prepost_v2_phys_intro_codes.json", "w", encoding="utf-8") as f: json.dump(js, f, ensure_ascii=False, indent=1)
    print("wrote codes json")
if __name__ == "__main__": build()
