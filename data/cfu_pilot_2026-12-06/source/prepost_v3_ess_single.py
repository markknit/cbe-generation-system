#!/usr/bin/env python3
"""One-paper (Essential Mathematics only) wrapper around prepost_v3_maths_engine.py.
The engine is NOT changed: this module configures it, then replaces only what is two-paper specific
(paper set, teacher guide, build log, file list and codes JSON). Writes FOUR docx (teacher guide, Essential
booklet + answer sheet, build log) and a codes JSON, deterministically.
A unit file builds a spec dict (as for the engine, without SECTIONS_CORE) and calls run_single(spec).
Run a unit builder from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/prepost_v3_<module>.py"""
import sys, os, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v3_maths_engine as E
from prepost_v3_maths_engine import para, table, heading, new_doc

BUILD_DATE = "10 December 2026"
PK = "ess"


def configure(spec):
    E.configure(dict(spec, SECTIONS_CORE=[]))
    E.PAPERS = {PK: dict(name="Essential", long="Essential Mathematics", mins=30, sections=spec["SECTIONS_ESS"])}
    E.PFX = spec["PFX"]
    E.HEADER_TXT = spec["HEADER_TXT"]
    E.OUT = E.ROOT + "data/pre_post_assessments/" + spec["OUT_NAME"] + "/"


def verify():
    errs, ranks = E.verify()
    if E.lines(PK) < 17: errs.append(f"only {E.lines(PK)} circled lines (need at least 17)")
    if any(it["paper"] != PK for it in E.ITEMS): errs.append("one-paper set: every item must have paper 'ess'")
    return errs, ranks


# ------------------------------------------------------------------ teacher guide (one paper)
def teacher_guide():
    S = E.SPEC
    d = new_doc()
    el, pts = E.lines(PK), E.points(PK)
    para(d, "PILOT v3 DRAFT FOR REVIEW. Not approved. Not yet timed with learners.", bold=True, size=10, color=E.PINK, after=2)
    d.add_paragraph(f"Teacher Guide: {E.TITLE_SUB} Pre/Post Assessment", style="Title")
    para(d, f"Grade 10 Essential Mathematics  ·  KICD Sub-Strand {E.SS_NUM} {E.TITLE_SUB}  ·  Unit ID {E.UNIT_ID}", after=6)
    heading(d, "1  Before you start")
    para(d, f"The pretest and posttest are the SAME test. Learners take it before the first lesson of {E.TITLE_SUB} and again after the last lesson ({len(E.LESSONS)} lessons). One test covers this one sub-strand.")
    heading(d, "One paper: Essential Mathematics", 2)
    for t in (f"Essential Mathematics learners sit the Essential paper: {el} lines to circle plus one short written answer (W2), 30 minutes.",
              "There is one paper only. Every learner takes the same questions, before and after the unit."):
        para(d, t, style="List Paragraph")
    heading(d, "Timing (one 40-minute lesson)", 2)
    table(d, ["Time", "What happens"], [
        ["5 minutes", "Hand out booklets and answer sheets. Learners write name, admission number and class, and tick PRE or POST."],
        ["30 minutes", "Silent work. No calculators or tables are allowed or needed; every question can be done with pen and paper. Keep it the same for every class, both times."],
        ["At the end", "Collect answer sheets and booklets separately. Keep the booklets."]], [2600, 7038])
    for t in ("Say before the pretest: “This is not for marks. It shows what you know now. Answer honestly, even if you are guessing. You will take it again at the end to see how much you have grown.”",
              *S["NOT_TESTED"],
              "The timing is not yet tested with learners. Please note how long learners really take, and tell SeaVuria if 30 minutes is too short or too long."):
        para(d, t, style="List Paragraph")
    heading(d, "How the questions work", 2)
    for t in S["HOW_BULLETS"]:
        para(d, t, style="List Paragraph")
    heading(d, "Question map", 2)
    table(d, ["Code", "KICD / unit outcome", f"Lessons ({E.MODULE})"], [[it["code"], it["outcome"], it["lessons"]] for it in E.ITEMS], [900, 5000, 3738])
    para(d, S["MAP_NOTE"], size=9.5)
    heading(d, "2  Question-by-question notes")
    for h, a, b, c in S["NOTES"]:
        heading(d, h, 3)
        table(d, None, [["What it checks", a], ["Watch for", b], ["If many miss it", c]], [2200, 7438], bold_first_col=True)
    heading(d, "3  Answer key")
    para(d, "The code shows the misconception each wrong answer suggests (Section 4).")
    rows = []
    for it in E.ITEMS:
        a, b = E.key_cells(it); rows.append([it["code"], a, b])
    table(d, ["Code", "Correct answer", "If wrong, it suggests…"], rows, [900, 4000, 4738], size=9)
    heading(d, "4  Using the pretest (do not grade it)")
    para(d, "Most learners will get many questions wrong on the pretest; that is expected. Count the misconception codes to decide where to slow down.")
    table(d, ["Code", "What the learner thinks", "Area", "Number of learners"], [[c, txt, area, ""] for c, txt, area in E.CODES], [800, 5700, 1700, 1438], size=9)
    heading(d, "5  Levels (KICD rubric language)")
    para(d, S["LEVEL_TEXT"])
    table(d, ["KICD level", "Share correct"], [["Exceeds Expectations", "80% or more"], ["Meets Expectations", "60–79%"],
                                                ["Approaches Expectations", "40–59%"], ["Below Expectations", "Below 40%"]], [4000, 5638])
    para(d, "Number of points for each level on this test:", bold=True, after=2, keep=True)
    secs = list(S["LEVEL_SECS"]) + [(f"Whole paper ({pts} points)", pts)]
    table(d, ["Section", "Exceeds", "Meets", "Approaches", "Below"], [[n] + list(E.cut(x)) for n, x in secs], [3600, 1500, 1500, 1500, 1538])
    para(d, "These cut-offs are SeaVuria suggestions, not official KICD figures.")
    heading(d, "6  Grading the posttest")
    para(d, f"One point per line circled correctly. W2 is out of 3. Essential paper: {pts} points ({el} circled).")
    heading(d, "W2 rubric (3 points)", 3)
    for t in S["W2_RUBRIC"]:
        para(d, t, style="List Paragraph")
    para(d, S["W2_NOTE"])
    return d


# ------------------------------------------------------------------ build log (one paper)
def build_log(ranks):
    S = E.SPEC
    d = new_doc("For SeaVuria only. Not for teachers or schools.")
    el, pts = E.lines(PK), E.points(PK)
    para(d, "For SeaVuria only. Not for teachers or schools.", bold=True, color=E.PINK, size=10, after=2)
    para(d, f"Build Log: {E.TITLE_SUB} Pre/Post Assessment (v3, Essential Mathematics, one paper)", bold=True, size=15, after=2)
    para(d, f"Essential Mathematics Grade 10  ·  KICD Sub-Strand {E.SS_NUM} {E.TITLE_SUB} (repo module {E.MODULE}, folder {E.SS_FOLDER})  ·  Unit ID {E.UNIT_ID}  ·  Built by Claude (P1), {S.get("BUILD_DATE", BUILD_DATE)}", after=6)
    heading(d, "1  Files used")
    table(d, ["Input", "File and notes"], [
        ["Unit ID", f"{E.UNIT_ID} (META.unitId in generators/data/{E.MODULE}_data.js). Printed in the Teacher Guide header and here (permanent-ID rule)."],
        ["Decisions (P0)", "One paper only (Essential); no calculator and no tables (any value needed is printed in the question); 30 minutes; the same test pre and post."],
        ["Build Guide", "PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4 (NOT APPROVED): Essential format = 30 minutes, about 17 to 18 circled lines plus one written item W2 (3 points, 1+1+1), circled lines at least 85% of points."],
        ["Model", "data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v3/ (Core Mathematics Indices and Logarithms: a different unit and lesson sequence). Its format was followed; none of its questions was reused."],
        ["Unit", f"generators/data/{E.MODULE}_data.js ({len(E.LESSONS)} lessons of 40 minutes; outputs carry a Codex_ prefix by design). Read only. data/outputs/ was not read."],
        *S["BL_FILES_EXTRA"],
        ["Builder", f"data/cfu_pilot_2026-12-06/source/prepost_v3_{E.MODULE}.py with the one-paper wrapper prepost_v3_ess_single.py, which imports the shared engine prepost_v3_maths_engine.py unchanged (booklet, answer sheet and rule checks) and replaces only the two-paper parts (teacher guide, build log, file list). Codes in prepost_v3_{E.MODULE}_codes.json. The rule checks of Section 7 run on every build and stop it on any failure."]], [1900, 7738])
    heading(d, "2  KICD coverage")
    para(d, S["BL_COVER_INTRO"])
    table(d, ["KICD item", "Unit lessons", "Tested?", "Questions"], S["BL_COVER_ROWS"], [3400, 1200, 3300, 1738], size=9)
    heading(d, "3  Questions and misconceptions")
    for t in (f"Essential paper: {el} circled lines + W2 (3 points) = {pts} points; circled lines are {100*el/pts:.1f}% of points (at least 85%).",
              "Sections in order: " + S["BL_SECTIONS"],
              "Misconception codes (Teacher Guide Section 4), each written as a learner would think it; each wrong option carries exactly one code; at most 9 M codes. " + S["BL_CODES_NOTE"],
              S.get("BL_QTYPES", "Question types follow the sample: diagnostic multiple choice, “Which working…?” (P2), a True/False set (T1), Always / Sometimes / Never (key set has Sometimes AND Always and Never), Who Is Right? (W1 and W2)."),
              S["BL_REAL_LIFE"],
              S.get("BL_DIAGRAMS", "No diagrams. Every situation is described in words. Black and white only; no colour-dependent item."),
              "Rank rule: for the items whose four options are all plain numbers, the correct value is never the largest or smallest option (rank among the four, 1 = smallest): " + ", ".join(f"{c} {r+1}" for c, r in sorted(ranks.items())) + ". No option is “all/none of the above”; no capital NOT in a stem; British spelling."):
        para(d, t, style="List Bullet")
    heading(d, "Answer letters", 3)
    codes = [c for c in E.paper_codes(PK) if E.BY[c]["kind"] == "mcq"]
    seq = "".join(E.LET[E.BY[c]["key"]] for c in codes); n = len(codes)
    sh = ", ".join(f"{l} {seq.count(l)}/{n} = {100*seq.count(l)/n:.0f}%" for l in E.LET)
    tfk = "; ".join(f"{c} keys: " + " ".join(f"{'i ii iii iv'.split()[i]} {a}" for i, (_, a, _) in enumerate(E.BY[c]["lines"])) for c in E.paper_codes(PK) if E.BY[c]["kind"] == "tf")
    asn = ", ".join(E.BY[c]["code"] + " " + E.BY[c]["ans"] for c in E.paper_codes(PK) if E.BY[c]["kind"] == "asn")
    para(d, f"Essential ({n} lettered lines: {', '.join(codes)}): {seq}. Shares: {sh}. No letter is above 35%. Always / Sometimes / Never keys ({asn}). {tfk}.", style="List Bullet")
    heading(d, "4  Unit problems found (recorded, not corrected; the unit is not changed)")
    for t in S["BL_PROBLEMS"]: para(d, t, style="List Bullet")
    heading(d, "5  Assumptions and cautious choices")
    common = [
        f"ASSUMPTION: size. The build guide asks for about 17 to 18 circled lines plus W2 on the Essential paper. This set has {el} circled lines and {pts} points ({100*el/pts:.1f}% circled).",
        "ASSUMPTION: timing has NOT been tested with learners. Claude’s estimate is 20 to 25 minutes inside the 30 minutes. Teachers should take the paper and record the time before the set goes to schools.",
        f"Pretest and posttest are identical, taken before Lesson 1 and after Lesson {len(E.LESSONS)}.",
        S.get("BL_NOCALC", "NO-CALCULATOR CHOICE (P0 decision): no calculators and no tables. Every number was chosen so that it can be worked by hand in a few lines (largest powers: 3⁵ = 243, 3⁶ = 729, 2⁶ = 64, 4³ = 64); no power has to be evaluated beyond that, and several items ask for a single power (7⁷, 5⁶, 6⁶) instead of its value, so no value needs to be printed in a question."),
        "Exactly ONE written item (W2, 3 points): 1 for naming the other learner’s mistake, 1 for the reason, 1 for a check. A learner who chose the wrong learner in W1 can still earn the check point.",
        S.get("BL_NOTATION", "Notation: Unicode superscripts for indices (no caret), the true minus sign, numbers with a space as the thousands separator (63 480). Magenta headings print as dark grey in black and white; no question depends on colour."),
        S.get("BL_LEVELS", "Levels: for the whole paper and for Section 2 (Laws of Indices, 9 lines); the other sections have too few lines for a level. Cut-offs 80, 60 and 40 per cent are SeaVuria suggestions, not official KICD figures. Points: one per circled line plus 3 for W2."),
        "Answer sheet: name, admission number, class, PRE/POST tick, one circle line per answer, the W2 box on a second page."]
    for t in S["BL_ASSUMPTIONS"] + common: para(d, t, style="List Bullet")
    heading(d, "6  Invented numbers and data")
    para(d, "All numbers in the questions are invented for this test (no real statistics; the population count in A3 is made up). Every key was worked by hand and re-checked in python at build time (the builder asserts each one).")
    table(d, ["Where", "Value (invented)", "Hand check and distractors"], S["BL_INVENTED"], [900, 2600, 6138], size=9)
    heading(d, "7  Self-check (run by the builder at every build)")
    table(d, ["Check", "Result"], [
        ["Circled lines at least 85% of points and at least 17; points = circled lines + 3", f"{el}/{pts} ({100*el/pts:.1f}%). Done."],
        ["One code per wrong option; all codes in the code table; at most 9 M codes; every defined code used", "Done."],
        ["Correct letters spread A to D; none above 35%; correct option not the longest (word options); numeric correct value not the largest or smallest; numeric options distinct", "Done (Section 3)."],
        ["No “all/none of the above”; no capital NOT in a stem; British spelling; no calculator or table needed; black and white", "Done."],
        ["One written item only, 3 points (1 + 1 + 1)", "Done (W2)."],
        ["Sometimes key AND an Always or Never key in the Always / Sometimes / Never set", "Done."],
        ["Every number re-worked by hand and by python", "Done (Section 6)."],
        ["Conformance checker: scripts/prepost_check_maths.py <folder> --papers essential --unit-id " + E.UNIT_ID, "Run after the build (result in the P1 report, not printed here)."]], [5200, 4438], size=9)
    heading(d, "8  For the teacher to judge")
    for t in S["BL_JUDGE"]: para(d, t, style="List Bullet")
    heading(d, "9  Lesson IDs (permanent IDs; the test is linked to these lessons)")
    para(d, "Each lesson number below is the number in the current sequence on the date of this build. The lessonId is permanent: if lessons are later renumbered, the ID stays with the lesson, and this table is how the test finds it.")
    cover = E.cover_map()
    rows = [[str(n), lid, title, ", ".join(cover[n]) if cover.get(n) else "NOT reached"] for n, lid, title in E.LESSONS]
    table(d, ["Lesson no.", "lessonId", "Title", "Questions that reach it"], rows, [800, 1900, 4838, 2100], size=9)
    para(d, S["BL_COVER_NOTE"], style="List Bullet")
    heading(d, "10  Guide issues")
    for t in S["BL_GUIDE_ISSUES"]: para(d, t, style="List Bullet")
    return d


def run_single(spec):
    configure(spec)
    E.SPEC = spec
    errs, ranks = verify()
    if errs:
        print("VERIFY FAILED:"); [print(" -", e) for e in errs]; sys.exit(1)
    os.makedirs(E.OUT, exist_ok=True)
    pfx = E.PFX
    files = {
        f"{pfx}PrePost_TeacherGuide_v3.docx": teacher_guide(),
        f"{pfx}PrePost_Essential_QuestionBooklet_v3.docx": E.booklet(PK),
        f"{pfx}PrePost_Essential_AnswerSheet_v3.docx": E.answer_sheet(PK),
        f"{pfx}PrePost_BuildLog_v3.docx": build_log(ranks)}
    for name, d in files.items():
        d.core_properties.author = "SeaVuria"; d.core_properties.title = name[:-5]
        d.core_properties.created = d.core_properties.modified = spec.get("BUILD_DT", datetime.datetime(2026, 12, 10))
        d.save(E.OUT + name)
    LET = E.LET
    meta = dict(unitId=E.UNIT_ID, module=E.MODULE, version="v3", papers="essential",
                essential=dict(lines=E.lines(PK), points=E.points(PK), minutes=30),
                codes={c: t for c, t, _ in E.CODES},
                items={it["code"]: dict(paper=it["paper"], kind=it["kind"],
                                        key=(LET[it["key"]] if it["kind"] == "mcq" else it.get("ans") or [a for _, a, _ in it.get("lines", [])] or None),
                                        wrong=({LET[i]: c for i, (_, c) in enumerate(it["opts"]) if c} if it["kind"] == "mcq" else
                                               {"i ii iii iv".split()[i]: c for i, (_, _, c) in enumerate(it.get("lines", []))} if it["kind"] == "tf" else it.get("wrong")),
                                        stem=it.get("stem"), opts=[o[0] for o in it["opts"]] if it["kind"] == "mcq" else None,
                                        lines=[l[0] for l in it["lines"]] if it["kind"] == "tf" else None,
                                        lessons=it["lessons"], outcome=it["outcome"]) for it in E.ITEMS})
    with open(E.CODES_JSON, "w", encoding="utf8") as f: json.dump(meta, f, ensure_ascii=False, indent=1)
    print("written", len(files), "files to", E.OUT)
    print("essential lines", E.lines(PK), "points", E.points(PK))
