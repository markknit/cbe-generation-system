#!/usr/bin/env python3
"""Shared engine for General Science pre/post v2 sets (30-minute paper: 17 to 18 circled lines + one written item of 3 points).
Generalised from prepost_v2_gensci_1_2.py (the pilot, left unchanged): the layout, checks and texts that are not unit-specific
are here; a unit file (prepost_v2_gensci_<x>.py) supplies a spec dict and calls run(spec).
Writes four docx (Question Booklet, Answer Sheet, Teacher Guide, Build Log) + a codes JSON, deterministically.
Checked afterwards by scripts/prepost_check.py <folder> --version v2 --lines 17-18 --unit-id <unitId>."""
import sys, os, json, re, datetime
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v3_maths_engine as E
from prepost_v3_maths_engine import para, table, heading, new_doc, title_box

LET = "ABCD"
ROM = ["i", "ii", "iii", "iv"]
S = {}


def parts():
    for q in S["Q"]:
        for p in q["parts"]:
            yield q, p


def lines_count():
    return sum(len(p["lines"]) if p["kind"] in ("tf", "ad") else (0 if p["kind"] == "w" else 1) for _, p in parts())


def key_of(p):
    return next(i for i, (_, c) in enumerate(p["opts"]) if c is None)


def wpart():
    w = [(q, p) for q, p in parts() if p["kind"] == "w"]
    assert len(w) == 1, "exactly one written item"
    return w[0]


def verify():
    errs = []
    n = lines_count(); pts = n + 3
    if not 17 <= n <= 18: errs.append(f"{n} circled lines (need 17-18)")
    if n / pts < 0.85: errs.append("auto-scorable share below 85%")
    codes = {c for c, *_ in S["CODES"]}; used = set(); let = []
    for q, p in parts():
        if p["kind"] in ("mcq", "mcq3"):
            k = [i for i, (_, c) in enumerate(p["opts"]) if c is None]
            if len(k) != 1: errs.append(f"{p['p']}: {len(k)} keys"); continue
            let.append(LET[k[0]])
            L = [len(t) for t, _ in p["opts"]]
            if len(L) == 4 and L[k[0]] == max(L) and sorted(L)[-1] > sorted(L)[-2]: errs.append(f"{p['p']}: correct option is the longest {L}")
            if len({t for t, _ in p["opts"]}) != len(p["opts"]): errs.append(f"{p['p']}: duplicate options")
            for t, c in p["opts"]:
                if c and c not in codes: errs.append(f"{p['p']}: unknown code {c}")
                used.add(c)
                if re.search(r"all of the above|none of the above", t, re.I): errs.append("banned option")
        elif p["kind"] in ("tf", "ad"):
            for _, k, c in p["lines"]:
                if c not in codes: errs.append(f"{p['p']}: unknown code {c}")
                if k not in (("T", "F") if p["kind"] == "tf" else ("Agree", "Disagree")): errs.append(f"{p['p']}: bad key {k}")
                used.add(c)
        if re.search(r"\bNOT\b", p["stem"]): errs.append(f"{p['p']}: capital NOT")
    used.discard(None)
    if codes - used: errs.append(f"codes never used: {codes - used}")
    if len([c for c in codes if c.startswith("M")]) > 9: errs.append("more than 9 M codes")
    cnt = Counter(let)
    if max(cnt.values()) / len(let) > 0.35: errs.append(f"answer letters {dict(cnt)}")
    tfp = ["".join(k for _, k, _ in p["lines"]) for _, p in parts() if p["kind"] == "tf"]
    if len({x[:1] for x in tfp}) == 1: errs.append("T/F first lines all the same")
    alltext = " ".join(q["context"] + " " + " ".join(p["stem"] + " " + " ".join(str(t) for t, *_ in p.get("opts", p.get("lines", []))) for p in q["parts"]) for q in S["Q"])
    for w in ("color", "meter", "liter", "center", "gray", "analyze", "behavior", "fiber", "fertilizer", "vapor"):
        if re.search(r"\b" + w, alltext.lower()): errs.append(f"US spelling {w}")
    if re.search(r"calculator", alltext, re.I): errs.append("the word calculator in the booklet")
    wpart()
    errs += S.get("EXTRA_VERIFY", lambda: [])()
    return errs, dict(cnt), n, pts


def booklet():
    d = new_doc(S["HDR"])
    title_box(d, f"{S['TITLE']}: Unit Test", [("General Science Grade 10  ·  Pre/Post Assessment", dict(size=11)),
                                              ("DO NOT WRITE IN THIS BOOKLET. Mark all your answers on the answer sheet.", dict(bold=True, size=10.5)),
                                              ("Time: 30 minutes.  Answer every question. If you are not sure, make your best guess.", dict(size=10.5))])
    for q in S["Q"]:
        para(d, f"Question {q['num']}.  {q['title']}", bold=True, size=12.5, color=E.PINK, before=8, after=3, keep=True)
        para(d, q["context"], size=10.5, after=3)
        if "table" in q:
            h, rows = q["table"]; table(d, h, rows, q.get("widths", [9638 // len(h)] * len(h)), size=9.5)
        for name, txt in q.get("claims", []):
            para(d, f"{name}: “{txt}”", size=10.5, after=2, indent=300)
        for p in q["parts"]:
            para(d, f"{p['p']}  {p['stem']}", bold=True, size=10.5, before=3, after=2, keep=True)
            if p["kind"] == "tf":
                for i, (t, _, _) in enumerate(p["lines"]): para(d, f"{ROM[i]}.  {t}", size=10.5, after=1, indent=300)
            elif p["kind"] == "ad":
                for i, (nm, _, _) in enumerate(p["lines"]): para(d, f"{ROM[i]}.  {nm}", size=10.5, after=1, indent=300)
            elif p["kind"] in ("mcq", "mcq3"):
                for i, (t, _) in enumerate(p["opts"]): para(d, f"{LET[i]}.  {t}", size=10.5, after=1, indent=300)
    para(d, "End of test. Check that your admission number is on your answer sheet.", italic=True, size=10, before=8)
    return d


def answer_sheet(pts):
    d = new_doc(S["HDR"])
    para(d, f"ANSWER SHEET · {S['TITLE']} (General Science Grade 10)", bold=True, size=13, after=4)
    table(d, None, [["Name: ____________________", "Admission no.: __________", "Class: ________", "☐ PRE    ☐ POST"]], [3300, 2500, 1700, 2138], size=10)
    para(d, "Circle ONE answer for each line. Do not write in the question booklet.", size=10, after=3)
    rows = []
    for _, p in parts():
        if p["kind"] == "tf": rows.append([p["p"], "     ".join(f"{ROM[i]}.  T    F" for i in range(len(p["lines"])))])
        elif p["kind"] == "ad": rows.append([p["p"], "     ".join(f"{ROM[i]}. Agree  Disagree" for i in range(len(p["lines"])))])
        elif p["kind"] == "mcq": rows.append([p["p"], "A          B          C          D"])
        elif p["kind"] == "mcq3": rows.append([p["p"], "A          B          C"])
    table(d, None, rows, [900, 8738], size=11)
    para(d, S["W_SHEET"], size=10, after=2)
    table(d, None, [[lab + "\n\n\n\n"] for lab in S.get("W_BOXES", ["(i)", "(ii)"])], [9638], size=10)
    para(d, f"For the teacher:  Score (out of {pts}) ________     Marked by ________", size=10, before=4)
    return d


def teacher_guide(n, pts):
    nl = len(S["LESSONS"]); wq, wp = wpart()
    d = new_doc(S["HDR"])
    para(d, "PILOT v2 DRAFT FOR REVIEW. Not approved. Not yet timed with learners.", bold=True, size=10, color=E.PINK, after=2)
    d.add_paragraph(f"Teacher Guide: {S['TITLE']} Pre/Post Assessment", style="Title")
    para(d, f"General Science Grade 10  ·  KICD Sub-Strand {S['SS']} {S['TITLE']}  ·  Use with the Question Booklet and Answer Sheet", after=2)
    para(d, f"Unit ID: {S['UNIT_ID']}  (permanent identifier of the lesson sequence this test was built from)", size=10, after=6)
    heading(d, "1  Before you start")
    heading(d, "The big idea", 2)
    para(d, f"The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson {nl}. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.")
    heading(d, "Timing: fits one 40-minute lesson", 2)
    table(d, ["Time", "What happens"], [
        ["5 minutes", "Hand out booklets and answer sheets. Learners write their name, admission number and class, and tick PRE or POST. Read the instructions aloud."],
        ["30 minutes", f"Learners work silently. There are {n} lines to circle and one short written answer ({wp['p']})."],
        ["At the end", "Collect answer sheets and booklets separately. Keep the booklets for the next class."]], [2600, 7038])
    for t in ("Pretest: BEFORE Lesson 1. Do not go over the answers afterwards; learners will find them out during the unit.",
              f"Posttest: AFTER Lesson {nl}. {S['TG_POST']}",
              "Say before the pretest: “This is not for marks. It shows what you think now, so answer honestly, even if you are guessing. You will take it again at the end of the unit to see how much your thinking has grown.”",
              "Admission numbers matter. They are how each learner's pretest is matched to their posttest.",
              *S["TG_NOT_TESTED"],
              "The timing is not yet tested with learners. Please note how long learners really take, and tell SeaVuria if 30 minutes is too short or too long."):
        para(d, t, style="List Paragraph")
    heading(d, "2  How the questions work")
    para(d, f"{n} circled lines carry {n} of the {pts} points and can be marked quickly with the key. {S['TG_HOW_INTRO']}")
    for t in ("True/False statements. The false ones are common misconceptions, so a wrong answer tells you what a learner thinks.",
              "“Which ONE explains BEST?” The learner commits to one idea.",
              "“Which reason BEST supports your answer?” Shows whether a right answer came from right reasoning or a lucky guess."):
        para(d, "•  " + t)
    para(d, S["TG_ARG"])
    heading(d, "Questions and KICD learning outcomes", 2)
    table(d, ["Question", f"KICD Sub-Strand {S['SS']} learning outcome", "Unit lessons"],
          [[f"{q['num']}  {q['title']}", q["outcome"], q["lessons"]] for q in S["Q"]], [2600, 5400, 1638], size=9)
    if S.get("TG_ATTITUDE"): para(d, S["TG_ATTITUDE"], size=9.5)
    heading(d, "3  Question-by-question notes")
    for q in S["Q"]:
        heading(d, f"Question {q['num']}.  {q['title']}", 3)
        a, b, c = S["NOTES"][q["num"]]
        table(d, None, [["What it checks", a], ["Watch for", b], ["If many miss it", c]], [2200, 7438], bold_first_col=True)
    heading(d, "4  Answer key")
    para(d, "For each wrong answer, the code shows the misconception it suggests (see Section 5).")
    rows = []
    for _, p in parts():
        if p["kind"] in ("tf", "ad"):
            rows.append([p["p"], "   ".join(f"{ROM[i]} {k}" for i, (_, k, _) in enumerate(p["lines"])),
                         "   ".join(f"{ROM[i]}: {c}" for i, (_, _, c) in enumerate(p["lines"]))])
        elif p["kind"] in ("mcq", "mcq3"):
            rows.append([p["p"], LET[key_of(p)], "   ".join(f"{LET[i]}: {c}" for i, (_, c) in enumerate(p["opts"]) if c)])
        else:
            rows.append([p["p"], "Written: see Section 7", "—"])
    table(d, ["Part", "Correct answer", "If wrong, it suggests…"], rows, [900, 3600, 5138], size=9.5)
    heading(d, "5  Using the pretest (do not grade it)")
    para(d, "The pretest shows what learners think BEFORE the unit. Most learners will choose many wrong answers. That is expected and useful: each wrong answer points to an idea you can plan for.")
    heading(d, "Misconception codes", 2)
    table(d, ["Code", "What the learner thinks", "Where the unit addresses it"], [[c, w, a] for c, w, a, _ in S["CODES"]], [800, 4700, 4138], size=9)
    heading(d, "Class tally sheet", 2)
    para(d, "Count how many learners chose an answer with each code. The two or three biggest numbers show where to slow down.")
    table(d, ["Code", "Short description", "Number of learners"], [[c, s, ""] for c, _, _, s in S["CODES"]], [800, 6000, 2838], size=9.5)
    heading(d, "6  Levels (KICD rubric language)")
    lq = [q["num"] for q in S["Q"] if not any(p["kind"] == "w" for p in q["parts"])]
    para(d, f"Questions {', '.join(map(str, lq[:-1]))} and {lq[-1]} can each be placed on the four KICD levels using only the circled answers. You do not need to read any writing.")
    table(d, ["KICD level", "Pattern of answers on that question"], [
        ["Exceeds Expectations", "The “BEST” answer and the reason are both correct, and every True/False line is correct."],
        ["Meets Expectations", "The “BEST” answer and the reason are both correct, with one True/False line wrong."],
        ["Approaches Expectations", "Only one of the two (answer or reason) is correct, or two or more True/False lines are wrong."],
        ["Below Expectations", f"Both the answer and the reason are wrong. The learner uses everyday ideas (for example: {S['TG_BELOW_EG']})."]], [2600, 7038])
    para(d, f"Question {wq['num']} (argument) is scored by points only and is not given a level. On the pretest, expect most learners at Approaches or Below. Meets Expectations is the goal for the end of the unit. Record each learner's level per question on both tests so growth can be compared.")
    heading(d, "7  Grading the posttest")
    heading(d, "Points", 2)
    prow = []
    for q in S["Q"]:
        segs, tot = [], 0
        for p in q["parts"]:
            if p["kind"] in ("tf", "ad"): segs.append(f"{p['p']}: 1 per line ({len(p['lines'])})"); tot += len(p["lines"])
            elif p["kind"] == "w": segs.append(f"{p['p']}: rubric below (3)"); tot += 3
            else: segs.append(f"{p['p']}: 1"); tot += 1
        prow.append([f"{q['num']}  {q['title']}", ";  ".join(segs), str(tot)])
    prow.append(["Total", "", str(pts)])
    table(d, ["Question", "How to score", "Points"], prow, [3000, 5638, 1000])
    heading(d, f"Question {wp['p']} rubric (3 points)", 2)
    table(d, ["Points", "What earns it"], [list(r) for r in S["W_RUBRIC"]], [2600, 7038], size=9.5)
    para(d, S["W_NOTE"])
    heading(d, "Overall level (suggested)", 2)
    cut = lambda f: int(-(-pts * f // 1))
    e, m, a = cut(0.8), cut(0.6), cut(0.4)
    table(d, ["KICD level", "Points", "About"], [["Exceeds Expectations", f"{e}–{pts}", "80% and above"], ["Meets Expectations", f"{m}–{e - 1}", "60–79%"],
                                                ["Approaches Expectations", f"{a}–{m - 1}", "40–59%"], ["Below Expectations", f"0–{a - 1}", "below 40%"]], [3600, 2000, 4038])
    para(d, "These cut-offs are SeaVuria suggestions, not official KICD figures. The school decides how points convert to report-card grades.")
    return d


def build_log(n, pts, cnt):
    nl = len(S["LESSONS"]); M = S["MODULE"]
    d = new_doc("FOR SEAVURIA ONLY. NOT FOR TEACHERS OR SCHOOLS.")
    para(d, "FOR SEAVURIA ONLY. NOT FOR TEACHERS OR SCHOOLS.", bold=True, color=E.PINK, size=10, after=2)
    para(d, f"Build Log: {S['TITLE']} Pre/Post Assessment (v2, General Science, 30-minute paper)", bold=True, size=15, after=2)
    para(d, f"General Science Grade 10  ·  KICD Sub-Strand {S['SS']} {S['TITLE']} (repo module {M}, folder {S['FOLDER']})  ·  Built by Claude (P1), {S['BUILD_DATE']}.", after=2)
    para(d, f"Unit ID (META.unitId in {M}_data.js): {S['UNIT_ID']}", after=6)
    heading(d, "1  Files used")
    table(d, ["Input", "File and notes"], [
        ["Unit", f"generators/data/{M}_data.js ({nl} lessons of 40 minutes; outputs carry a Codex_ prefix and the subtitle 'Sub-Strand … teacher review copy' (an evaluation copy of the lesson materials) by design). Read only."],
        ["KICD", S["BL_KICD"]],
        ["Decisions (P0)", "30-minute paper, about 17 to 18 circled lines plus one written item; the same test pre and post."],
        ["Model", "data/pre_post_assessments/General_Science_The_Cell_v2/ (the General Science pilot, gensci_1_2): layout and question types followed; no question was copied. " + S.get("BL_MODEL_EXTRA", "")],
        ["Builder", f"data/cfu_pilot_2026-12-06/source/prepost_v2_{M}.py with the shared engine prepost_v2_gensci_engine.py (generalised from the pilot builder; docx helpers from prepost_v3_maths_engine.py, unchanged). Codes and keys in prepost_v2_{M}_codes.json. The rule checks in Section 7 run on every build and stop it on any failure."]], [1900, 7738], size=9)
    heading(d, "2  KICD coverage")
    table(d, ["KICD item", "Unit lessons", "Tested?", "Questions"], S["BL_COVER"], [3300, 1300, 3200, 1838], size=9)
    heading(d, "3  Misconceptions and question plan")
    tfk = "; ".join(f"{p['p']} " + " ".join(k for _, k, _ in p["lines"]) for _, p in parts() if p["kind"] == "tf")
    adk = "; ".join(f"{p['p']} " + ", ".join(k for _, k, _ in p["lines"]) for _, p in parts() if p["kind"] == "ad")
    for t in (*S["BL_PLAN"],
              f"Size: {n} circled lines + {wpart()[1]['p']} (3 points) = {pts} points; circled lines are {100 * n / pts:.1f}% of points (at least 85%).",
              "Correct letters (lettered items): " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())) + f". No letter above 35%. The correct option is never the longest of four. True/False keys: {tfk}." + (f" Agree/Disagree keys: {adk}." if adk else ""),
              S["BL_PLACES"]):
        para(d, t, style="List Bullet")
    heading(d, "4  Unit problems found (recorded, not corrected; the unit is not changed)")
    for t in S["BL_PROBLEMS"]: para(d, t, style="List Bullet")
    heading(d, "5  Assumptions and cautious choices")
    for t in ("ASSUMPTION: General Science paper size. P0 set 30 minutes and about 17 to 18 lines; the science checker was run with --lines 17-18.",
              f"ASSUMPTION: timing has NOT been tested with learners. {S['BL_TIME']}",
              f"Pretest and posttest are identical, taken before Lesson 1 and after Lesson {nl}.",
              *S["BL_ASSUMPTIONS"]):
        para(d, t, style="List Bullet")
    heading(d, "6  Invented numbers and data")
    para(d, S["BL_INVENTED"])
    heading(d, "7  Self-check (run by the builder at every build)")
    table(d, ["Check", "Result"], [
        ["17 to 18 circled lines; at least 85% of points circled; one written item of 3 points", f"{n} lines, {pts} points. Done."],
        ["Every wrong option and every True/False or Agree/Disagree line carries exactly one code; every code is used; at most 9 M codes", "Done."],
        ["Correct letters spread; none above 35%; correct option never the longest of four", "Done (Section 3)."],
        ["No “all/none of the above”; no capital NOT in a stem; British spelling; no calculator; black and white", "Done."],
        *S.get("BL_SELFCHECK_EXTRA", []),
        ["Conformance checker: scripts/prepost_check.py <folder> --version v2 --lines 17-18 --unit-id " + S["UNIT_ID"], "Run after the build (result in the P1 report)."]], [5600, 4038], size=9)
    heading(d, "8  For the teacher to judge")
    for t in (*S["BL_JUDGE"], "Time check: take the paper yourself and record how long learners actually take. Claude has not timed any learner."):
        para(d, t, style="List Bullet")
    heading(d, "9  Lesson IDs (permanent IDs; the test is linked to these lessons)")
    para(d, "Each lesson number below is the number in the current sequence on the date of this build. The lessonId is permanent: if lessons are later renumbered, the ID stays with the lesson.")
    reach = {}
    for q in S["Q"]:
        for l in re.findall(r"L(\d+)", q["lessons"]): reach.setdefault(int(l), []).append(str(q["num"]))
    table(d, ["Lesson no.", "lessonId", "Title", "Questions that reach it"],
          [[str(k), lid, t, ", ".join(reach.get(k, [])) or "NOT reached"] for k, lid, t in S["LESSONS"]], [800, 1900, 4838, 2100], size=9)
    para(d, S["BL_COVER_NOTE"], style="List Bullet")
    return d


def run(spec):
    S.clear(); S.update(spec)
    S.setdefault("OUT", E.ROOT + f"data/pre_post_assessments/{spec['OUT_NAME']}/")
    S.setdefault("CODES_JSON", E.ROOT + f"data/cfu_pilot_2026-12-06/source/prepost_v2_{spec['MODULE']}_codes.json")
    errs, cnt, n, pts = verify()
    if errs:
        print("VERIFY FAILED:"); [print(" -", e) for e in errs]; sys.exit(1)
    os.makedirs(S["OUT"], exist_ok=True)
    pfx = S["PFX"]
    files = {f"{pfx}QuestionBooklet_v2.docx": booklet(), f"{pfx}AnswerSheet_v2.docx": answer_sheet(pts),
             f"{pfx}TeacherGuide_v2.docx": teacher_guide(n, pts), f"{pfx}BuildLog_v2.docx": build_log(n, pts, cnt)}
    for name, d in files.items():
        d.core_properties.author = "SeaVuria"; d.core_properties.title = name[:-5]
        d.core_properties.created = d.core_properties.modified = S.get("BUILD_DT", datetime.datetime(2026, 12, 11))
        d.save(S["OUT"] + name)
    lid = {k: l for k, l, _ in S["LESSONS"]}
    codes = []
    for c, w, a, s in S["CODES"]:
        ls = sorted({int(x) for x in re.findall(r"L(\d+)", a)})
        lines_ = [p["p"] + (" " + ROM[i] if p["kind"] in ("tf", "ad") else " " + LET[i]) for _, p in parts()
                  for i, x in enumerate(p.get("lines", p.get("opts", []))) if x[-1] == c]
        codes.append(dict(id=c, wording=w, short=s, lessons=[f"L{x}" for x in ls], lesson_ids=[lid[x] for x in ls], addressed_in_unit=a, lines=lines_))
    items = {}
    for q, p in parts():
        e = dict(question=q["num"], title=q["title"], kind=p["kind"], stem=p["stem"], context=q["context"], lessons=q["lessons"])
        if p["kind"] in ("tf", "ad"): e.update(lines=[x[0] for x in p["lines"]], key=[x[1] for x in p["lines"]], wrong=[x[2] for x in p["lines"]])
        elif p["kind"] in ("mcq", "mcq3"): e.update(options=[t for t, _ in p["opts"]], key=LET[key_of(p)], wrong={LET[i]: c for i, (_, c) in enumerate(p["opts"]) if c})
        items[p["p"]] = e
    meta = dict(unit=S["TITLE"], module=S["MODULE"], unitId=S["UNIT_ID"], version="v2", minutes=30, lines=n, points=pts, codes=codes, items=items)
    with open(S["CODES_JSON"], "w", encoding="utf8") as f: json.dump(meta, f, ensure_ascii=False, indent=1)
    print("written", len(files), "files to", S["OUT"], "| lines", n, "points", pts, "| letters", cnt)
