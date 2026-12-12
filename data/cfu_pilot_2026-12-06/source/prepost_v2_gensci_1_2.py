#!/usr/bin/env python3
"""General_Science_The_Cell_v2 (module gensci_1_2, unit ARES-U-F70TQH4K): the first General Science pre/post set.
Layout of the Core science v2 sets (Question Booklet, Answer Sheet, Teacher Guide, Build Log; checked by scripts/prepost_check.py),
sized for the General Science 30-minute paper (P0 decision 2026-12-11): 18 circled lines + one written item (3 points) = 21 points.
Built from scratch (no v1 exists); docx helpers from prepost_v3_maths_engine.py (unchanged). Writes four docx + a codes JSON, deterministically.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v2_gensci_1_2.py"""
import sys, os, json, re, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v3_maths_engine as E
from prepost_v3_maths_engine import para, table, heading, new_doc, title_box, run, borders, cell_margins, set_cols, shade
from docx.shared import Pt

MODULE, UNIT_ID, SS = "gensci_1_2", "ARES-U-F70TQH4K", "1.2"
TITLE = "The Cell"
OUT = E.ROOT + "data/pre_post_assessments/General_Science_The_Cell_v2/"
PFX = "General_Science_The_Cell_PrePost_"
HDR = "Grade 10 General Science · The Cell · Pre/Post Assessment v2 (pilot draft) · Unit " + UNIT_ID
BUILD_DATE = "11 December 2026"
CODES_JSON = E.ROOT + "data/cfu_pilot_2026-12-06/source/prepost_v2_gensci_1_2_codes.json"

LESSONS = [
    (1, "ARES-L-M345B493", "Does a bigger image always reveal more detail?"),
    (2, "ARES-L-VDFEYR8S", "What can we actually see in an onion root light image?"),
    (3, "ARES-L-Y3C3QS4M", "Which cheek-cell labels are supported by a light image?"),
    (4, "ARES-L-922TX4QM", "What does a genuine plant TEM section show?"),
    (5, "ARES-L-SKYBHW5B", "Is the animal TEM a whole generic cell?"),
    (6, "ARES-L-ENCQNV6M", "Which component functions support a cell?"),
    (7, "ARES-L-GQHBXPDB", "Can generalised plant and animal models allow exceptions?"),
    (8, "ARES-L-M7FT2995", "How do cells connect to tissues, organs and organisms?"),
    (9, "ARES-L-V2GJC0WV", "Can a made cell model explain a function and its limits?"),
    (10, "ARES-L-Z4S9YPYD", "Can we retrieve and credit an electron-cell claim?"),
    (11, "ARES-L-AVVVBF9A", "Which cell-poster claims go beyond the evidence?"),
    (12, "ARES-L-BRH800PW", "Independent cell-image and organisation audit"),
]

# (code, what the learner thinks, where the unit addresses it, short tally text)
CODES = [
    ("M1", "A bigger picture always shows more detail: zooming a photo or using a stronger lens would show anything. Magnification (how many times bigger) is mixed up with resolving power (how close two points can be and still be seen as two).",
     "Digital zoom and resolving power; choosing an instrument (L1). The unit's opening question: does a bigger image always reveal more detail?", "A bigger picture shows more detail"),
    ("M2", "The facts about the two microscopes are mixed up: an electron microscope uses light (only brighter), a light microscope can show ribosomes or chloroplasts cannot be seen with light, or living, moving cells are watched with an electron microscope.",
     "Light, transmission electron (TEM) and scanning electron (SEM) microscopes: signal, preparation, living or not, detail (L1); light images of onion root and cheek cells (L2, L3).", "Mixes up the two microscopes"),
    ("M3", "Not seen means not there: if a picture does not show a part, the cell has none; part of a cell in a picture is taken as the whole cell.",
     "Not resolved, not in the section and absent are different statements (L2, L4, L5, L11); the cardiac TEM shows only part of a cell (L5).", "Not seen means not there"),
    ("M4", "Plant and animal cells are mixed up: an animal cell has a cell wall, a plant cell has no mitochondria because its chloroplasts give it energy, or the cell wall takes the place of the cell membrane.",
     "Generalised plant and animal models; the wall lies outside the membrane; plants respire too (L5, L7).", "Plant and animal cell parts mixed up"),
    ("M5", "The job of a cell part is wrong: mitochondria make food or create energy, chloroplasts release energy from food or hold the cell in shape, or the membrane is a rigid support.",
     "Structure, function and benefit table: nucleus, membrane, cytoplasm, ribosomes, mitochondria (L6); wall, chloroplast and vacuole roles (L7).", "A cell part is given the wrong job"),
    ("M6", "Every cell matches the textbook model: every plant cell has chloroplasts, or a cell with no chloroplasts cannot be a plant cell.",
     "The onion root has no chloroplasts and is still a plant (L2); a generalised model allows exceptions (L7); the poster's root claim (L11).", "Every plant cell has chloroplasts"),
    ("M7", "The levels of organisation are mixed up: the order of cell, tissue, organ, organ system and organism is wrong, or every living thing must have tissues and organs (a one-celled organism needs organs).",
     "Organisation maps: cardiac muscle cell to mouse, root cell to onion; a one-celled organism has no tissues or organs (L8).", "Levels mixed up, or one cell needs organs"),
    ("M8", "A still picture or a model shows a life process happening: a photo of mitochondria shows how fast energy is released, or a cell model can respire.",
     "A still image cannot show a process or its rate (L4, L5, L6); models do not perform life processes (L9).", "A picture or model shows the process happening"),
    ("SF", "Does not link the idea to the situation (a true or everyday idea that does not answer the question).", "The driving question and the final audit (L1, L12).", "Does not link the idea to the situation"),
]

# Questions: list of dict(num, title, context, parts). Part kinds: tf (lines [(text, key, code)]), mcq (opts [(text, code or None)]),
# ad (agree/disagree lines [(name, key, code)]), w (written).
Q = [
    dict(num=1, title="The Zoomed Phone Photo", lessons="L1, L3",
         outcome="a) explain the differences between a light and an electron microscope; content: types of microscopes",
         context="At a school in Nyeri, Wambui looks at a stained cheek cell with the school light microscope. She takes a photo through the eyepiece with a phone and zooms the photo ten times on the screen. The cell looks bigger but blurred, and no new parts appear. Her teacher then shows an electron micrograph of an animal cell from a book. It shows ribosomes, which the phone photo does not show.",
         parts=[dict(p="1a", kind="tf", stem="Decide whether each statement is True or False. About microscopes…",
                     lines=[("A light microscope uses light and glass lenses, and an electron microscope uses a beam of electrons.", "T", "M2"),
                            ("Zooming a photo ten times on a phone shows parts that were too small to see in the first photo.", "F", "M1"),
                            ("Living, moving cells are usually watched with an electron microscope.", "F", "M2")]),
                dict(p="1b", kind="mcq", stem="Which ONE explains BEST why the zoomed photo shows no ribosomes?",
                     opts=[("The cheek cell has no ribosomes, because none can be seen in the photo.", "M3"),
                           ("Ribosomes show up only under a brighter lamp, like the one in an electron microscope.", "M2"),
                           ("Ribosomes are smaller than the finest detail the light microscope can show.", None),
                           ("The phone did not zoom in far enough; zooming a hundred times on a bigger screen would show them.", "M1")]),
                dict(p="1c", kind="mcq", stem="Which reason BEST supports your answer to 1b?",
                     opts=[("Making a picture bigger does not change its resolving power, the finest detail it holds.", None),
                           ("Magnification and resolving power mean the same thing, so a bigger picture always shows more.", "M1"),
                           ("An electron microscope has a lamp that is much brighter than the lamp in a school microscope.", "M2"),
                           ("Phones with good cameras are now common in many towns in Kenya.", "SF")])]),
    dict(num=2, title="The Onion Root Slide", lessons="L2, L7",
         outcome="c) compare plant and animal cell structures under light and electron microscope; d) functions of the components (chloroplast)",
         context="Learners in Kisumu look at a stained slide of an onion root tip under the light microscope. They see cell walls and a dark nucleus in many cells, but no chloroplasts. A poster on the wall says: “No chloroplasts, so these are not plant cells.”",
         parts=[dict(p="2a", kind="tf", stem="Decide whether each statement is True or False. About plant cells…",
                     lines=[("Every cell in a plant has chloroplasts.", "F", "M6"),
                            ("A plant cell has a cell membrane just inside its cell wall.", "T", "M4"),
                            ("Plant cells have mitochondria, as animal cells do.", "T", "M4")]),
                dict(p="2b", kind="mcq", stem="Which ONE explains BEST why the onion root cells have no chloroplasts?",
                     opts=[("The cells are animal cells, because a plant cell always has chloroplasts.", "M6"),
                           ("Root cells grow away from light and do not make food, so they have no chloroplasts.", None),
                           ("The cells do have chloroplasts, but a light microscope cannot show anything that small.", "M2"),
                           ("Chloroplasts only hold the shape of a leaf cell, and root cells get their shape from the soil around them.", "M5")]),
                dict(p="2c", kind="mcq", stem="Which reason BEST supports your answer to 2b?",
                     opts=[("All the cells of a plant are built the same way inside, because they come from one seed.", "M6"),
                           ("Chloroplasts release the energy from food, and root cells take their energy from the soil.", "M5"),
                           ("Onions are sold in most markets in Kenya and are easy to grow.", "SF"),
                           ("Chloroplasts trap light to make food, and a cell has the parts it needs for its job.", None)])]),
    dict(num=3, title="Inside Two Cells", lessons="L4, L5, L6, L7",
         outcome="b) describe the plant and animal cell under an electron microscope; d) explain the functions of the components of plant and animal cells",
         context="At a school in Machakos, the teacher shows two electron micrographs. One is part of a leaf cell from a bean plant: it shows a cell wall, a large vacuole, a nucleus, chloroplasts and a few mitochondria. The other is part of a heart muscle cell from a mouse: it shows a nucleus and many mitochondria with folded inner membranes. The edges of the heart muscle cell are outside the picture.",
         parts=[dict(p="3a", kind="tf", stem="Decide whether each statement is True or False. About the parts of cells…",
                     lines=[("The nucleus holds most of the cell’s DNA and controls what the cell does.", "T", "M5"),
                            ("The cell membrane controls which substances enter and leave the cell.", "T", "M5"),
                            ("The edges of the heart muscle cell are outside the picture, so this cell has no cell membrane.", "F", "M3")]),
                dict(p="3b", kind="mcq", stem="Which ONE explains BEST why the heart muscle cell has many mitochondria?",
                     opts=[("Mitochondria release energy from food in respiration, and a heart muscle cell needs a lot of energy.", None),
                           ("Mitochondria make food for the heart muscle cell, as chloroplasts make food in a leaf cell.", "M5"),
                           ("The picture shows the mitochondria releasing energy, so we can see that the heart cell is working hard all day and night.", "M8"),
                           ("Only animal cells have mitochondria; a leaf cell gets its energy from its chloroplasts.", "M4")]),
                dict(p="3c", kind="mcq", stem="Which reason BEST supports your answer to 3b?",
                     opts=[("Chloroplasts trap light energy, so a leaf cell has no need for mitochondria.", "M4"),
                           ("The folds of a mitochondrion in a still picture show how fast it releases energy.", "M8"),
                           ("The heart beats all the time, so its muscle cells use energy all the time.", None),
                           ("Mice are small animals that live in fields and eat seeds and grain.", "SF")])]),
    dict(num=4, title="One Cell or Many?", lessons="L8",
         outcome="e) partly: the order of levels in writing, not a drawn concept map (assessed in Lessons 8 and 12); construct a concept map of the levels of cell organisation; content: levels of cell organisation; f) the cell as the basic unit of life (attitude, not scored)",
         context="Learners in Eldoret compare three living things: an amoeba from pond water, an onion plant and a mouse. They make a table (sample data).",
         table=(["Living thing", "Number of cells", "Tissues?", "Organs?", "Feeds, grows and reproduces?"],
                [["Amoeba", "1", "No", "No", "Yes"],
                 ["Onion plant", "Millions or more", "Yes", "Yes (roots, leaves)", "Yes"],
                 ["Mouse", "Millions or more", "Yes", "Yes (heart, stomach)", "Yes"]]),
         claims=[("Njeri", "Every living thing must have organs, or it cannot stay alive."),
                 ("Otieno", "One cell can carry out all the life processes on its own. In larger living things, cells are grouped into tissues, and tissues into organs.")],
         parts=[dict(p="4a", kind="ad", stem="Do you Agree or Disagree with each learner?", lines=[("Njeri", "Disagree", "M7"), ("Otieno", "Agree", "M7")]),
                dict(p="4b", kind="mcq3", stem="Which claim do the data in the table support BEST?",
                     opts=[("Njeri’s claim", "M7"), ("Otieno’s claim", None), ("Both claims equally", "M7")]),
                dict(p="4c", kind="w", stem="On your answer sheet: (i) Explain how the data support the claim you chose. (ii) Write the levels of organisation for the mouse in order, from a heart muscle cell to the whole mouse.")]),
]
LET = "ABCD"


def parts():
    for q in Q:
        for p in q["parts"]:
            yield q, p


def lines_count():
    return sum(len(p["lines"]) if p["kind"] in ("tf", "ad") else (0 if p["kind"] == "w" else 1) for _, p in parts())


def key_of(p):
    return next(i for i, (_, c) in enumerate(p["opts"]) if c is None)


# ------------------------------------------------------------------ verify (stops the build on any failure)
def verify():
    errs = []
    n = lines_count(); pts = n + 3
    if not 17 <= n <= 18: errs.append(f"{n} circled lines (need 17-18)")
    if n / pts < 0.85: errs.append("auto-scorable share below 85%")
    codes = {c for c, *_ in CODES}; used = set()
    let = []
    for q, p in parts():
        if p["kind"] in ("mcq", "mcq3"):
            k = [i for i, (_, c) in enumerate(p["opts"]) if c is None]
            if len(k) != 1: errs.append(f"{p['p']}: {len(k)} keys")
            let.append(LET[k[0]])
            L = [len(t) for t, _ in p["opts"]]
            if len(L) == 4 and L[k[0]] == max(L): errs.append(f"{p['p']}: correct option is the longest {L}")
            for t, c in p["opts"]:
                if c and c not in codes: errs.append(f"{p['p']}: unknown code {c}")
                used.add(c)
            for t, _ in p["opts"]:
                if re.search(r"all of the above|none of the above", t, re.I): errs.append("banned option")
        elif p["kind"] in ("tf", "ad"):
            for _, k, c in p["lines"]:
                if c not in codes: errs.append(f"{p['p']}: unknown code {c}")
                used.add(c)
        if re.search(r"\bNOT\b", p["stem"]): errs.append(f"{p['p']}: capital NOT")
    used.discard(None)
    if codes - used: errs.append(f"codes never used: {codes - used}")
    from collections import Counter
    cnt = Counter(let)
    if max(cnt.values()) / len(let) > 0.35: errs.append(f"answer letters {dict(cnt)}")
    tfp = ["".join(k for _, k, _ in p["lines"]) for _, p in parts() if p["kind"] == "tf"]
    if len({x[:1] for x in tfp}) == 1: errs.append("T/F first lines all the same")
    alltext = " ".join(q["context"] + " ".join(p["stem"] + " ".join(t for t, *_ in p.get("opts", p.get("lines", []))) for p in q["parts"]) for q in Q)
    for w in ("color", "meter", "liter", "center", "gray", "analyze", "behavior", "fiber"):
        if w in alltext.lower(): errs.append(f"US spelling {w}")
    return errs, dict(cnt), n, pts


# ------------------------------------------------------------------ booklet
def booklet():
    d = new_doc(HDR)
    title_box(d, f"{TITLE}: Unit Test", [("General Science Grade 10  ·  Pre/Post Assessment", dict(size=11)),
                                          ("DO NOT WRITE IN THIS BOOKLET. Mark all your answers on the answer sheet.", dict(bold=True, size=10.5)),
                                          ("Time: 30 minutes.  Answer every question. If you are not sure, make your best guess.", dict(size=10.5))])
    for q in Q:
        para(d, f"Question {q['num']}.  {q['title']}", bold=True, size=12.5, color=E.PINK, before=8, after=3, keep=True)
        para(d, q["context"], size=10.5, after=3)
        if "table" in q:
            h, rows = q["table"]; table(d, h, rows, [1900, 1900, 1300, 2300, 2238], size=9.5)
        for name, txt in q.get("claims", []):
            para(d, f"{name}: “{txt}”", size=10.5, after=2, indent=300)
        for p in q["parts"]:
            para(d, f"{p['p']}  {p['stem']}", bold=True, size=10.5, before=3, after=2, keep=True)
            if p["kind"] == "tf":
                for i, (t, _, _) in enumerate(p["lines"]):
                    para(d, f"{['i', 'ii', 'iii', 'iv'][i]}.  {t}", size=10.5, after=1, indent=300)
            elif p["kind"] == "ad":
                for i, (nm, _, _) in enumerate(p["lines"]):
                    para(d, f"{['i', 'ii', 'iii'][i]}.  {nm}", size=10.5, after=1, indent=300)
            elif p["kind"] in ("mcq", "mcq3"):
                for i, (t, _) in enumerate(p["opts"]):
                    para(d, f"{LET[i]}.  {t}", size=10.5, after=1, indent=300)
    para(d, "End of test. Check that your admission number is on your answer sheet.", italic=True, size=10, before=8)
    return d


# ------------------------------------------------------------------ answer sheet
def answer_sheet(pts):
    d = new_doc(HDR)
    para(d, f"ANSWER SHEET · {TITLE} (General Science Grade 10)", bold=True, size=13, after=4)
    table(d, None, [["Name: ____________________", "Admission no.: __________", "Class: ________", "☐ PRE    ☐ POST"]], [3300, 2500, 1700, 2138], size=10)
    para(d, "Circle ONE answer for each line. Do not write in the question booklet.", size=10, after=3)
    rows = []
    for _, p in parts():
        if p["kind"] == "tf":
            rows.append([p["p"], "     ".join(f"{['i', 'ii', 'iii'][i]}.  T    F" for i in range(len(p["lines"])))])
        elif p["kind"] == "ad":
            rows.append([p["p"], "     ".join(f"{['i', 'ii', 'iii'][i]}. Agree  Disagree" for i in range(len(p["lines"])))])
        elif p["kind"] == "mcq":
            rows.append([p["p"], "A          B          C          D"])
        elif p["kind"] == "mcq3":
            rows.append([p["p"], "A          B          C"])
    table(d, None, rows, [900, 8738], size=11)
    para(d, "4c (i) How do the data support the claim you chose?  (ii) Write the levels for the mouse in order, from a heart muscle cell to the whole mouse.", size=10, after=2)
    table(d, None, [["(i)\n\n\n\n"], ["(ii)\n\n\n"]], [9638], size=10)
    para(d, f"For the teacher:  Score (out of {pts}) ________     Marked by ________", size=10, before=4)
    return d


# ------------------------------------------------------------------ teacher guide
NOTES = {
    1: ("Whether learners can tell the light microscope from the electron microscope by what they use (light and glass lenses, or a beam of electrons) and what each is used for (living, moving cells need the light microscope), and know that making a picture bigger (magnification) does not add detail that the first picture did not hold (resolving power). Lesson 1 asks this exact question with a zoomed image.",
        "Learners may think that zooming in further would show the ribosomes (M1), mix up what the two microscopes use or think the electron microscope just has a brighter lamp (M2), or think the cell has no ribosomes because none are seen (M3). Option D in 1c is true but does not answer the question (SF).",
        "Lesson 1 (the zoom case and the instrument choice table). Ask: “When a blurred photo is made bigger, does the blur go away?” Then Lesson 3 (what the cheek-cell light image can and cannot support)."),
    2: ("Whether learners know that not every plant cell has chloroplasts: root cells grow in the dark, do not make food and have none, but they are still plant cells with a wall, a membrane inside it and mitochondria (Lessons 2 and 7). It is the unit's anchoring phenomenon (the poster that rejects a root cell as plant).",
        "Learners may agree with the poster that a cell with no chloroplasts is not a plant cell (M6), think chloroplasts are too small for a light microscope (M2), give chloroplasts the job of releasing energy or holding shape (M5), or think the cell wall replaces the membrane or that plants have no mitochondria (M4).",
        "Lesson 2 (the onion root image: walls and nuclei seen, no chloroplasts) and Lesson 7 (the generalised plant model and its exceptions). Ask: “Where does a root grow? Does it need to make food there?”"),
    3: ("Whether learners can describe what electron micrographs of a plant cell and an animal cell show, give the job of the nucleus, the cell membrane and the mitochondria, and link many mitochondria to a cell that uses a lot of energy (Lessons 4, 5 and 6). Line 3a iii checks that a part cut off at the edge of a picture is not missing from the cell (Lesson 5).",
        "Learners may think mitochondria make food or that plants have none (M5, M4), that a still picture shows the energy being released (M8), or that a cell has no membrane because its edge is outside the picture (M3).",
        "Lesson 5 (the mouse heart TEM: a partial field, mitochondria with folded inner membranes) and Lesson 6 (the structure, function and benefit table). Ask: “What does a heart do all day? What does that need?” and “Can a photo show how fast something happens?”"),
    4: ("Whether learners can use a small table to judge two claims about levels of organisation, and write the levels in order for a many-celled animal: cell, tissue, organ, organ system, organism (Lesson 8; KICD outcome e). The amoeba shows that one cell can be a whole organism with no tissues or organs.",
        "Learners may agree with Njeri because the animals and plants they know have organs (M7), or choose “both” without reading the amoeba row (M7). In 4c some put organ before tissue or leave out the organ system.",
        "Lesson 8 (the two organisation maps and the one-celled case). Ask: “Does an amoeba have a stomach? How does it feed?” and “What is a heart made of?”"),
}
W_RUBRIC = [
    ("1 point: uses the data", "Quotes the table: the amoeba is one cell with no tissues and no organs, yet it feeds, grows and reproduces. A learner who chose Otieno’s claim should name the amoeba row."),
    ("1 point: draws the conclusion", "One cell can carry out the life processes on its own, so organs are not needed by every living thing; in the onion plant and the mouse, cells are grouped into tissues and organs."),
    ("1 point: levels in order", "Heart muscle cell → heart muscle tissue → heart → circulatory system → mouse (cell, tissue, organ, organ system, organism). All five in the right order; accept another correct system and organ for the mouse, e.g. stomach and digestive system, only if the chain starts from a cell of that organ."),
]


def teacher_guide(n, pts):
    d = new_doc(HDR)
    para(d, "PILOT v2 DRAFT FOR REVIEW. Not approved. Not yet timed with learners.", bold=True, size=10, color=E.PINK, after=2)
    d.add_paragraph(f"Teacher Guide: {TITLE} Pre/Post Assessment", style="Title")
    para(d, f"General Science Grade 10  ·  KICD Sub-Strand {SS} {TITLE}  ·  Use with the Question Booklet and Answer Sheet", after=2)
    para(d, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)", size=10, after=6)
    heading(d, "1  Before you start")
    heading(d, "The big idea", 2)
    para(d, f"The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson {len(LESSONS)}. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.")
    heading(d, "Timing: fits one 40-minute lesson", 2)
    table(d, ["Time", "What happens"], [
        ["5 minutes", "Hand out booklets and answer sheets. Learners write their name, admission number and class, and tick PRE or POST. Read the instructions aloud."],
        ["30 minutes", f"Learners work silently. There are {n} lines to circle and one short written answer (4c)."],
        ["At the end", "Collect answer sheets and booklets separately. Keep the booklets for the next class."]], [2600, 7038])
    for t in (f"Pretest: BEFORE Lesson 1. Do not go over the answers afterwards; learners will find them out during the unit.",
              f"Posttest: AFTER Lesson {len(LESSONS)}. It does not replace the independent audit in Lesson 12, which is the unit's summative task.",
              "Say before the pretest: “This is not for marks. It shows what you think now, so answer honestly, even if you are guessing. You will take it again at the end of the unit to see how much your thinking has grown.”",
              "Admission numbers matter. They are how each learner's pretest is matched to their posttest.",
              "Not tested on paper: making a cell model (Lesson 9), searching for, saving and crediting an image source (Lesson 10), and sketching from a real micrograph. Assess these by observation and with the unit's own records. No calculator is needed.",
              "Items test ideas that were taught in a named lesson and are in the KICD design. The unit also teaches scale bars, the scanning electron microscope, the endoplasmic reticulum and Golgi body, and crediting sources; they are not tested here (the 30-minute paper leaves no room).",
              "The timing is not yet tested with learners. Please note how long learners really take, and tell SeaVuria if 30 minutes is too short or too long."):
        para(d, t, style="List Paragraph")
    heading(d, "2  How the questions work")
    para(d, f"{n} circled lines carry {n} of the {pts} points and can be marked quickly with the key. Questions 1 to 3 follow three steps:")
    for t in ("True/False statements. The false ones are common misconceptions, so a wrong answer tells you what a learner thinks.",
              "“Which ONE explains BEST?” The learner commits to one idea.",
              "“Which reason BEST supports your answer?” Shows whether a right answer came from right reasoning or a lucky guess."):
        para(d, "•  " + t)
    para(d, "Question 4 is an argument from data (Agree/Disagree, one choice from the data, and one short written answer in two parts).")
    heading(d, "Questions and KICD learning outcomes", 2)
    table(d, ["Question", f"KICD Sub-Strand {SS} learning outcome", "Unit lessons"],
          [[f"{q['num']}  {q['title']}", q["outcome"], q["lessons"]] for q in Q], [2600, 5400, 1638], size=9)
    para(d, "Outcome f) (“appreciate the function of the cell as a basic unit of life”) is an attitude. It is not scored; the idea that one cell can be a whole organism appears in Question 4.", size=9.5)
    heading(d, "3  Question-by-question notes")
    for q in Q:
        heading(d, f"Question {q['num']}.  {q['title']}", 3)
        a, b, c = NOTES[q["num"]]
        table(d, None, [["What it checks", a], ["Watch for", b], ["If many miss it", c]], [2200, 7438], bold_first_col=True)
    heading(d, "4  Answer key")
    para(d, "For each wrong answer, the code shows the misconception it suggests (see Section 5).")
    rows = []
    for _, p in parts():
        if p["kind"] == "tf":
            rows.append([p["p"], "   ".join(f"{['i', 'ii', 'iii'][i]} {k}" for i, (_, k, _) in enumerate(p["lines"])),
                         "   ".join(f"{['i', 'ii', 'iii'][i]}: {c}" for i, (_, _, c) in enumerate(p["lines"]))])
        elif p["kind"] == "ad":
            rows.append([p["p"], "   ".join(f"{['i', 'ii', 'iii'][i]} {k}" for i, (_, k, _) in enumerate(p["lines"])),
                         "   ".join(f"{['i', 'ii', 'iii'][i]}: {c}" for i, (_, _, c) in enumerate(p["lines"]))])
        elif p["kind"] in ("mcq", "mcq3"):
            k = key_of(p)
            rows.append([p["p"], LET[k], "   ".join(f"{LET[i]}: {c}" for i, (_, c) in enumerate(p["opts"]) if c)])
        else:
            rows.append([p["p"], "Written: see Section 7", "—"])
    table(d, ["Part", "Correct answer", "If wrong, it suggests…"], rows, [900, 3600, 5138], size=9.5)
    heading(d, "5  Using the pretest (do not grade it)")
    para(d, "The pretest shows what learners think BEFORE the unit. Most learners will choose many wrong answers. That is expected and useful: each wrong answer points to an idea you can plan for.")
    heading(d, "Misconception codes", 2)
    table(d, ["Code", "What the learner thinks", "Where the unit addresses it"], [[c, w, a] for c, w, a, _ in CODES], [800, 4700, 4138], size=9)
    heading(d, "Class tally sheet", 2)
    para(d, "Count how many learners chose an answer with each code. The two or three biggest numbers show where to slow down.")
    table(d, ["Code", "Short description", "Number of learners"], [[c, s, ""] for c, _, _, s in CODES], [800, 6000, 2838], size=9.5)
    heading(d, "6  Levels (KICD rubric language)")
    para(d, "Questions 1, 2 and 3 can each be placed on the four KICD levels using only the circled answers. You do not need to read any writing.")
    table(d, ["KICD level", "Pattern of answers on that question"], [
        ["Exceeds Expectations", "The “BEST” answer and the reason are both correct, and every True/False line is correct."],
        ["Meets Expectations", "The “BEST” answer and the reason are both correct, with one True/False line wrong."],
        ["Approaches Expectations", "Only one of the two (answer or reason) is correct, or two or more True/False lines are wrong."],
        ["Below Expectations", "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: zooming shows everything; every plant cell is green; mitochondria make food)."]], [2600, 7038])
    para(d, "Question 4 (argument) is scored by points only and is not given a level. On the pretest, expect most learners at Approaches or Below. Meets Expectations is the goal for the end of the unit. Record each learner's level per question on both tests so growth can be compared.")
    heading(d, "7  Grading the posttest")
    heading(d, "Points", 2)
    prow = []
    for q in Q:
        segs, tot = [], 0
        for p in q["parts"]:
            if p["kind"] in ("tf", "ad"): segs.append(f"{p['p']}: 1 per line ({len(p['lines'])})"); tot += len(p["lines"])
            elif p["kind"] == "w": segs.append(f"{p['p']}: rubric below (3)"); tot += 3
            else: segs.append(f"{p['p']}: 1"); tot += 1
        prow.append([f"{q['num']}  {q['title']}", ";  ".join(segs), str(tot)])
    prow.append(["Total", "", str(pts)])
    table(d, ["Question", "How to score", "Points"], prow, [3000, 5638, 1000])
    heading(d, "Question 4c rubric (3 points)", 2)
    table(d, ["Points", "What earns it"], [list(r) for r in W_RUBRIC], [2600, 7038], size=9.5)
    para(d, "A learner who chose Njeri or “both” cannot earn the conclusion point, but can still earn the data point (if the amoeba row is described correctly) and the levels point.")
    heading(d, "Overall level (suggested)", 2)
    cut = lambda f: int(-(-pts * f // 1))
    e, m, a = cut(0.8), cut(0.6), cut(0.4)
    table(d, ["KICD level", "Points", "About"], [["Exceeds Expectations", f"{e}–{pts}", "80% and above"], ["Meets Expectations", f"{m}–{e - 1}", "60–79%"],
                                                ["Approaches Expectations", f"{a}–{m - 1}", "40–59%"], ["Below Expectations", f"0–{a - 1}", "below 40%"]], [3600, 2000, 4038])
    para(d, "These cut-offs are SeaVuria suggestions, not official KICD figures. The school decides how points convert to report-card grades.")
    return d


# ------------------------------------------------------------------ build log
def build_log(n, pts, cnt):
    d = new_doc("For SeaVuria only. Not for teachers or schools.")
    para(d, "For SeaVuria only. Not for teachers or schools.", bold=True, color=E.PINK, size=10, after=2)
    para(d, f"Build Log: {TITLE} Pre/Post Assessment (v2, General Science, 30-minute paper)", bold=True, size=15, after=2)
    para(d, f"General Science Grade 10  ·  KICD Sub-Strand {SS} {TITLE} (repo module {MODULE}, folder SS1.2_The_Cell)  ·  Built by Claude (P1), {BUILD_DATE}. First General Science set.", after=2)
    para(d, f"Unit ID (META.unitId in {MODULE}_data.js): {UNIT_ID}", after=6)
    heading(d, "1  Files used")
    table(d, ["Input", "File and notes"], [
        ["Unit", f"generators/data/{MODULE}_data.js ({len(LESSONS)} lessons of 40 minutes; outputs carry a Codex_ prefix and the subtitle 'Sub-Strand … teacher review copy' (an evaluation copy of the lesson materials) by design). Read only. The exported {MODULE} data.json in data/outputs/v2/General_Science/SS1.2_The_Cell/ matches the data file except resourceLinks (checked 11 December 2026), so the Codex_ files are current."],
        ["KICD", "UNIT.learningOutcomes a) to f) and UNIT.content in the data file (types of microscopes; differences between light and electron microscopes; cell structure and functions; levels of cell organisation). The General Science design PDF is in CBE_Curriculums/Grade 10/STEM/; it was not re-read for this build."],
        ["Decisions (P0)", "30-minute paper, about 17 to 18 circled lines plus one written item; the same test pre and post; gensci_1_1 (introduction) has no set."],
        ["Model", "data/pre_post_assessments/Biology_Cell_Structure_and_Specialisation_v2/ (Core Biology 1.3): layout and question types followed; no question was copied. Contexts, numbers and claims here are new."],
        ["Builder", f"data/cfu_pilot_2026-12-06/source/prepost_v2_{MODULE}.py (docx helpers from prepost_v3_maths_engine.py, unchanged). Codes and keys in prepost_v2_{MODULE}_codes.json. The rule checks in Section 7 run on every build and stop it on any failure."]], [1900, 7738], size=9)
    heading(d, "2  KICD coverage")
    table(d, ["KICD item", "Unit lessons", "Tested?", "Questions"], [
        ["a) differences between a light and an electron microscope", "L1, L3", "Yes", "1a, 1b, 1c, 2b C"],
        ["b) the plant and animal cell under an electron microscope", "L4, L5", "Yes", "3 (context), 3a iii, 3b"],
        ["c) compare plant and animal cell structures under light and electron microscope", "L2, L3, L7", "Yes", "2a, 2b, 3b D, 3c A"],
        ["d) functions of the components of plant and animal cells", "L4 to L7", "Yes (nucleus, membrane, mitochondria, chloroplast)", "2b, 2c, 3a, 3b, 3c"],
        ["e) construct a concept map of the levels of cell organisation", "L8", "Partly: the order of levels in writing (4c ii); a drawn map is not asked", "4a, 4b, 4c"],
        ["f) appreciate the cell as a basic unit of life (attitude)", "L8, L11", "Not scored", "Idea appears in 4"],
        ["Digital literacy, model making (core competences)", "L9, L10", "Not tested on paper", "—"]], [3300, 1300, 3200, 1838], size=9)
    heading(d, "3  Misconceptions and question plan")
    for t in (f"Eight misconception codes (M1 to M8) and SF, each tied to a lesson (Teacher Guide Section 5). No calc code: the paper has no calculation.",
              "Four questions: 1 The Zoomed Phone Photo (a), 2 The Onion Root Slide (c, d; the unit's anchoring phenomenon), 3 Inside Two Cells (b, d), 4 One Cell or Many? (e; argument from data and the one written item).",
              f"Size: {n} circled lines + 4c (3 points) = {pts} points; circled lines are {100 * n / pts:.1f}% of points (at least 85%).",
              "Correct letters (A to D items 1b to 3c, and the three-option 4b): " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) + ". No letter above 35%. The correct option is never the longest of four. True/False keys: 1a T F F, 2a F T T, 3a T T F; 4a Disagree, Agree.",
              "Every place and name is Kenyan (Nyeri, Kisumu, Machakos, Eldoret); the amoeba table is sample data, not a real survey. No diagram: every image is described in words, so nothing depends on colour."):
        para(d, t, style="List Bullet")
    heading(d, "4  Unit problems found (recorded, not corrected; the unit is not changed)")
    for t in ("1. The unit is strongly about the limits of evidence (what an image can and cannot show), more than about naming cell parts. The test follows the KICD outcomes and keeps one evidence item per question (1a ii, 1b, 3a iii, 3b C, 3c B) so the unit's main thread is tested without going beyond KICD.",
              "2. Lesson text has many missing spaces (e.g. “TEMsection”, “Predict whether10×digitalzoom”). Cosmetic; not changed.",
              "3. The lessons rely on companion cards CL1 to CL14 (Student Materials, Teacher Materials Key) that are not in generators/data; item wording was checked against the lesson text and the Final Explanation only.",
              "4. The nucleus is described as holding “most” of the DNA (Final Explanation), because mitochondria and chloroplasts have a little of their own. 3a i says “most”, matching the unit."):
        para(d, t, style="List Bullet")
    heading(d, "5  Assumptions and cautious choices")
    for t in ("ASSUMPTION: General Science paper size. P0 set 30 minutes and about 17 to 18 lines; the science checker was run with --lines 17-18.",
              "ASSUMPTION: timing has NOT been tested with learners. Claude's estimate is 22 to 28 minutes; the reading load (four contexts, one table) is the risk. Teachers should take the paper and record the time.",
              f"Pretest and posttest are identical, taken before Lesson 1 and after Lesson {len(LESSONS)}.",
              "ASSUMPTION: the amoeba (Question 4) is not named in the unit; Lesson 8 teaches “the unicellular case” with no named organism. The amoeba is the usual Kenyan school example; teachers may swap it for another one-celled organism they used.",
              "ASSUMPTION: the bean leaf and mouse heart micrographs in Question 3 are described in words only. The mouse heart (cardiac) TEM is the unit's own image (Lesson 5); the leaf TEM in Lesson 4 is not named by species, so a bean leaf is used.",
              "Exactly ONE written item (4c, 3 points): data, conclusion and the ordered chain of levels (the KICD concept-map outcome in its simplest written form)."):
        para(d, t, style="List Bullet")
    heading(d, "6  Invented numbers and data")
    para(d, "The only invented data are the Question 4 table (sample data: the amoeba has one cell and no tissues or organs; the onion and mouse have millions or more cells, tissues and organs). These match standard biology. No other number or data set was invented; Question 1 uses “ten times” zoom only as a description.")
    heading(d, "7  Self-check (run by the builder at every build)")
    table(d, ["Check", "Result"], [
        ["17 to 18 circled lines; at least 85% of points circled; one written item of 3 points", f"{n} lines, {pts} points. Done."],
        ["Every wrong option and every True/False or Agree/Disagree line carries exactly one code; every code is used", "Done."],
        ["Correct letters spread; none above 35%; correct option never the longest of four", "Done (Section 3)."],
        ["No “all/none of the above”; no capital NOT in a stem; British spelling; black and white", "Done."],
        ["Conformance checker: scripts/prepost_check.py <folder> --version v2 --lines 17-18 --unit-id " + UNIT_ID, "Run after the build (result in the P1 report)."]], [5600, 4038], size=9)
    heading(d, "8  For the teacher to judge")
    for t in ("Size and time: 18 circled lines and 4c (21 points) in 30 minutes. Is the reading load right for General Science learners?",
              "Question 3: is the electron-micrograph description in words enough, or should the teacher show the Lesson 4 and 5 images while learners answer?",
              "Question 4: is the amoeba familiar to learners, or should another one-celled organism be named?",
              "1a iii and 3b C test the unit's evidence thread (watching living cells; a still picture cannot show a process). Are they fair for General Science learners?",
              "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."):
        para(d, t, style="List Bullet")
    heading(d, "9  Lesson IDs (permanent IDs; the test is linked to these lessons)")
    para(d, "Each lesson number below is the number in the current sequence on the date of this build. The lessonId is permanent: if lessons are later renumbered, the ID stays with the lesson.")
    reach = {}
    for q in Q:
        for l in re.findall(r"L(\d+)", q["lessons"]): reach.setdefault(int(l), []).append(str(q["num"]))
    table(d, ["Lesson no.", "lessonId", "Title", "Questions that reach it"],
          [[str(k), lid, t, ", ".join(reach.get(k, [])) or "NOT reached"] for k, lid, t in LESSONS], [800, 1900, 4838, 2100], size=9)
    para(d, "Lessons-covered map (coverage): reached Lessons 1 to 8. NOT reached: Lesson 9 (model making), Lesson 10 (digital source search), Lesson 11 (claim audit; its ideas are tested through Questions 1 to 3) and Lesson 12 (the independent audit, the unit's summative task).", style="List Bullet")
    return d


def main():
    errs, cnt, n, pts = verify()
    if errs:
        print("VERIFY FAILED:"); [print(" -", e) for e in errs]; sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    files = {f"{PFX}QuestionBooklet_v2.docx": booklet(), f"{PFX}AnswerSheet_v2.docx": answer_sheet(pts),
             f"{PFX}TeacherGuide_v2.docx": teacher_guide(n, pts), f"{PFX}BuildLog_v2.docx": build_log(n, pts, cnt)}
    for name, d in files.items():
        d.core_properties.author = "SeaVuria"; d.core_properties.title = name[:-5]
        d.core_properties.created = d.core_properties.modified = datetime.datetime(2026, 12, 11)
        d.save(OUT + name)
    lid = {k: l for k, l, _ in LESSONS}
    codes = []
    for c, w, a, s in CODES:
        ls = sorted({int(x) for x in re.findall(r"L(\d+)", a)})
        lines_ = [p["p"] + (" " + ["i", "ii", "iii"][i] if p["kind"] in ("tf", "ad") else " " + LET[i]) for _, p in parts()
                  for i, x in enumerate(p.get("lines", p.get("opts", []))) if x[-1] == c]
        codes.append(dict(id=c, wording=w, short=s, lessons=[f"L{x}" for x in ls], lesson_ids=[lid[x] for x in ls], addressed_in_unit=a, lines=lines_))
    items = {}
    for q, p in parts():
        e = dict(question=q["num"], title=q["title"], kind=p["kind"], stem=p["stem"], context=q["context"], lessons=q["lessons"])
        if p["kind"] in ("tf", "ad"): e.update(lines=[x[0] for x in p["lines"]], key=[x[1] for x in p["lines"]], wrong=[x[2] for x in p["lines"]])
        elif p["kind"] in ("mcq", "mcq3"): e.update(options=[t for t, _ in p["opts"]], key=LET[key_of(p)], wrong={LET[i]: c for i, (_, c) in enumerate(p["opts"]) if c})
        items[p["p"]] = e
    meta = dict(unit=TITLE, module=MODULE, unitId=UNIT_ID, version="v2", minutes=30, lines=n, points=pts, codes=codes, items=items)
    with open(CODES_JSON, "w", encoding="utf8") as f: json.dump(meta, f, ensure_ascii=False, indent=1)
    print("written", len(files), "files to", OUT, "| lines", n, "points", pts, "| letters", cnt)


if __name__ == "__main__":
    main()
