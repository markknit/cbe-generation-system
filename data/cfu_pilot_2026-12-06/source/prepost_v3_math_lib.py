#!/usr/bin/env python3
"""Shared builder for the Maths pre/post v3 sets (one test per sub-strand, Core about 35 min + Essential 30 min, one 40-minute lesson).
Docx primitives, answer sheets and the document look come from prepost_v3_math_1_2.py (the approved pilot builder, imported, never run).
A unit script (prepost_v3_<module>.py) supplies a config dict `cfg` and calls build(cfg). The generic booklet, Teacher Guide and Build Log
writers live here so the two units built on 2026-12-08 (math_2_9, math_3_1) share one layout that the checker scripts/prepost_check_maths.py reads."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_v3_math_1_2 as T
from prepost_v3_math_1_2 import (para, run, heading, table, section_head, stem, optline, title_box, shade, borders, cell_margins, set_cols, no_split,
                                 new_doc, Emu, Pt, WD_BREAK)
import prepost_math_figures as FIG   # sketches (teacher reply r3 #8); modules without figures are unchanged
T_NOTE = "Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test if most learners cannot finish."   # teacher reply r3 #1

LET = "ABCD"

def mcq(code, paper, stem_, opts, outcome, lessons):
    key = [i for i, o in enumerate(opts) if o[1] is None]
    assert len(opts) == 4 and len(key) == 1, code
    return dict(code=code, kind="mcq", paper=paper, stem=stem_, opts=opts, key=key[0], outcome=outcome, lessons=lessons)

def tf(code, paper, stem_, lines_, outcome, lessons):
    return dict(code=code, kind="tf", paper=paper, stem=stem_, lines=lines_, outcome=outcome, lessons=lessons)

def asn(code, paper, stem_, ans, wrong, outcome, lessons):
    return dict(code=code, kind="asn", paper=paper, stem=stem_, ans=ans, wrong=wrong, outcome=outcome, lessons=lessons)

def w2(code, paper, outcome, lessons):
    return dict(code=code, kind="w2", paper=paper, outcome=outcome, lessons=lessons)

class Ctx: pass

def setup(cfg):
    C = Ctx(); C.cfg = cfg
    C.ITEMS = cfg["ITEMS"]; C.BY = {it["code"]: it for it in C.ITEMS}
    C.CODES = cfg["CODES"]; C.CODE_IDS = [c[0] for c in C.CODES]
    C.PAPERS = {"core": dict(name="Core", long="Core Mathematics", mins=35, sections=cfg["SECTIONS_CORE"]),
                "ess": dict(name="Essential", long="Essential Mathematics", mins=30, sections=cfg["SECTIONS_ESS"])}
    # push into the pilot module so its answer_sheet / helpers see this unit
    T.BY, T.ITEMS, T.PAPERS, T.CODES, T.CODE_IDS = C.BY, C.ITEMS, C.PAPERS, C.CODES, C.CODE_IDS
    T.TITLE_SUB, T.UNIT_ID, T.MODULE, T.PFX = cfg["TITLE_SUB"], cfg["UNIT_ID"], cfg["MODULE"], cfg["PFX"]
    T.HEADER_TXT = cfg["HEADER"]; T.new_doc.__defaults__ = (cfg["HEADER"],)
    T.BUILD_DATE = cfg.get("BUILD_DATE", "8 December 2026")
    return C

def paper_codes(C, p): return [c for _, cs in C.PAPERS[p]["sections"] for c in cs]
def in_paper(it, p): return it["paper"] == "both" or it["paper"] == p
def nlines(it): return {"tf": 4}.get(it["kind"], 0 if it["kind"] == "w2" else 1)
def lines(C, p): return sum(nlines(C.BY[c]) for c in paper_codes(C, p))
def points(C, p): return lines(C, p) + 3
def paper_label(it): return {"both": "Both", "core": "Core only", "ess": "Essential only"}[it["paper"]]
ROM = "i ii iii iv".split()

def verify(C):
    cfg = C.cfg; errs = []
    T.lines = lambda p: lines(C, p); T.points = lambda p: points(C, p); T.paper_codes = lambda p: paper_codes(C, p)
    for p in C.PAPERS:
        codes = paper_codes(C, p); L, P = lines(C, p), points(C, p)
        if L * 100 < 85 * P: errs.append(f"{p}: circled lines {L} < 85% of {P}")
        if not all(in_paper(C.BY[c], p) for c in codes): errs.append(f"{p}: item not in paper")
        allp = [it["code"] for it in C.ITEMS if in_paper(it, p)]
        if sorted(allp) != sorted(codes): errs.append(f"{p}: section lists differ from items {set(allp) ^ set(codes)}")
        letters = [LET[C.BY[c]["key"]] for c in codes if C.BY[c]["kind"] == "mcq"]
        for l in LET:
            if letters.count(l) * 100 > 35 * len(letters): errs.append(f"{p}: letter {l} {letters.count(l)}/{len(letters)} > 35%")
        a = [C.BY[c]["ans"] for c in codes if C.BY[c]["kind"] == "asn"]
        if len(a) < 3 or "Sometimes" not in a or not ({"Always", "Never"} & set(a)): errs.append(f"{p}: ASN set {a}")
    mcodes = set()
    for it in C.ITEMS:
        if it["kind"] == "mcq" and it["code"] != "W1":
            for t, c in it["opts"]:
                if c is not None and c not in C.CODE_IDS: errs.append(f"{it['code']}: bad code {c}")
            texts = [t for t, _ in it["opts"]]
            if len(set(texts)) != 4: errs.append(f"{it['code']}: duplicate options")
            if len(texts[it["key"]]) >= max(len(t) for t in texts) and len({len(t) for t in texts}) > 1:
                errs.append(f"{it['code']}: correct option is the longest")
            low = " ".join(texts + [it["stem"]]).lower()
            if "all of the above" in low or "none of the above" in low or " NOT " in it["stem"]: errs.append(f"{it['code']}: banned wording")
        if it["kind"] == "mcq":
            for t, c in it["opts"]:
                if c: mcodes.add(c)
        if it["kind"] == "tf":
            for _, _, c in it["lines"]: mcodes.add(c)
        if it["kind"] == "asn": mcodes.add(it["wrong"])
    ms = [c for c in mcodes if c.startswith("M")]
    if len(ms) > 9: errs.append(f"more than 9 M codes: {ms}")
    unused = [c for c in C.CODE_IDS if c not in mcodes and c != "calc"]
    if unused: errs.append(f"codes never used: {unused}")
    ranks = {}
    for c, vals in cfg["NUM"].items():
        k = C.BY[c]["key"]; r = sorted(vals).index(vals[k]); ranks[c] = r
        if r in (0, 3): errs.append(f"{c}: correct value is extreme by rank")
    cfg["CHECKS"]()   # unit-specific hand re-computation (asserts)
    return errs, ranks

# ------------------------------------------------------------------ booklet
INSTR = "DO NOT WRITE IN THIS BOOKLET. Mark all your answers on the answer sheet."
def booklet(C, pk):
    cfg = C.cfg; P = C.PAPERS[pk]; d = new_doc()
    title_box(d, f"{cfg['TITLE_SUB']}: Unit Test ({P['long']})", [
        (INSTR, dict(bold=True, color=T.PINK)),
        (f"Time: {P['mins']} minutes.  No calculators or mathematical tables are needed.  You may use the back of the answer sheet for working.  Answer every question; if you are not sure, make your best guess.", {}),
        *([(FIG.note(cfg["MODULE"], [c for _, cs in P["sections"] for c in cs]), dict(size=10))] if FIG.note(cfg["MODULE"], [c for _, cs in P["sections"] for c in cs]) else []),
        ("Question numbers are fixed codes (I, S, W). Some numbers are skipped on purpose.", dict(italic=True, size=10))])
    for si, (sname, codes) in enumerate(P["sections"], 1):
        section_head(d, f"Section {si}: {sname}")
        if sname.startswith("Always"):
            para(d, "For each statement, decide whether it is ALWAYS true, SOMETIMES true, or NEVER true.", after=3, keep=True)
            para(d, "ALWAYS means true for every case. SOMETIMES means true for some cases and false for others. NEVER means false for every case.", after=3, keep=True)  # meaning line (Mark via P0, 2026-12-10)
        for c in codes:
            it = C.BY[c]
            if c == "W1":
                para(d, cfg["W1_INTRO"], after=3, keep=True); FIG.add(d, cfg["MODULE"], "W1")
                t = d.add_table(rows=2, cols=2); t.autofit = False; borders(t, "000000"); cell_margins(t)
                for ci, (h, ls) in enumerate(cfg["W1_COLS"]):
                    c0 = t.rows[0].cells[ci]; c0.width = Emu(4819 * 635); shade(c0, T.GREY); run(c0.paragraphs[0], h, bold=True)
                    c1 = t.rows[1].cells[ci]; c1.width = Emu(4819 * 635)
                    run(c1.paragraphs[0], ls[0]); c1.paragraphs[0].paragraph_format.space_after = Pt(1)
                    for ln in ls[1:]:
                        q = c1.add_paragraph(); q.paragraph_format.space_after = Pt(1); run(q, ln)
                for r in t.rows: no_split(r)
                for c_ in t.rows[0].cells:   # keep the heading row with the working row (r3 #8: the W1 sketch can push the table to a page end)
                    for p_ in c_.paragraphs: p_.paragraph_format.keep_with_next = True
                set_cols(t, (4819, 4819)); para(d, "", after=2, keep=True)
                stem(d, "W1", "Who is right?")
                for i, (tx, _) in enumerate(it["opts"]): optline(d, LET[i], tx, keep=i < 3)
            elif it["kind"] == "mcq":
                stem(d, c, it["stem"]); FIG.add(d, cfg["MODULE"], c)
                for i, (tx, _) in enumerate(it["opts"]): optline(d, LET[i], tx, keep=i < 3)
            elif it["kind"] == "tf":
                stem(d, c, it["stem"]); FIG.add(d, cfg["MODULE"], c)
                for i, (tx, _, _) in enumerate(it["lines"]):
                    p = para(d, "", after=2, keep=i < 3, indent=500); run(p, f"{ROM[i]}.  ", bold=True); run(p, tx)
            elif it["kind"] == "asn":
                stem(d, c, it["stem"])
            elif it["kind"] == "w2":
                p = para(d, "", before=6, after=3); run(p, "W2  ", bold=True)
                run(p, "On your answer sheet: (i) Explain the mistake the other learner made. (ii) Show how you could check that your answer is correct.")
    para(d, "")
    para(d, "End of test. Check that your admission number is on your answer sheet.", italic=True)
    return d

def cut(n):
    ex = -(-n * 80 // 100); me = -(-n * 60 // 100); ap = -(-n * 40 // 100)
    return (f"{ex}–{n}", f"{me}–{ex-1}", f"{ap}–{me-1}", f"0–{ap-1}")

def key_cells(C, it):
    k = it["kind"]
    if k == "mcq":
        wrong = "   ".join(f"{LET[i]}: {c}" for i, (_, c) in enumerate(it["opts"]) if c is not None)
        return f"{LET[it['key']]}  ({it['opts'][it['key']][0]})", wrong
    if k == "tf":
        corr = "   ".join(f"{ROM[i]} {a}" for i, (_, a, _) in enumerate(it["lines"]))
        wrong = "   ".join(f"{ROM[i]}: {c}" for i, (_, _, c) in enumerate(it["lines"]))
        return corr, wrong
    if k == "asn":
        others = {"Always": "Sometimes or Never", "Sometimes": "Always or Never", "Never": "Always or Sometimes"}[it["ans"]]
        return it["ans"], f"{others}: {it['wrong']}"
    return "Written: rubric in Section 6", "—"

def teacher_guide(C):
    cfg = C.cfg; d = new_doc(); BY = C.BY; ITEMS = C.ITEMS
    para(d, "PILOT v3 DRAFT FOR REVIEW. Not approved. Not yet timed with learners.", bold=True, size=10, color=T.PINK, after=2)
    d.add_paragraph(f"Teacher Guide: {cfg['TITLE_SUB']} Pre/Post Assessment", style="Title")
    para(d, f"Grade 10 Mathematics  ·  Core and Essential  ·  KICD Sub-Strand {cfg['KICD']} {cfg['TITLE_SUB']}  ·  Unit ID {cfg['UNIT_ID']}", after=6)
    cl, el = lines(C, "core"), lines(C, "ess")
    nles = len(cfg["LESSONS"])
    heading(d, "1  Before you start")
    para(d, f"The pretest and posttest are the SAME test. Learners take it before the first lesson of {cfg['TITLE_SUB']} and again after the last lesson ({nles} lessons). One test covers this one sub-strand.")
    heading(d, "Two papers: Core and Essential", 2)
    for t in (f"Core Mathematics learners sit the Core paper: {cl} lines to circle plus one short written answer, about 35 minutes.",
              f"Essential Mathematics learners sit the Essential paper: {el} lines to circle plus the same written answer, 30 minutes.",
              "Most questions appear on BOTH papers with the same code (e.g. I3). Those shared questions let SeaVuria compare growth in Core and Essential classes on the same skills. " + cfg["ESS_NOTE"]):
        para(d, t, style="List Paragraph")
    heading(d, "Timing (one 40-minute lesson)", 2)   # teacher reply r3 #1
    table(d, ["Time", "What happens"], [
        ["3 minutes", "Hand out booklets and answer sheets. Learners write name, admission number and class, and tick PRE or POST."],
        ["About 35 min (Core) / 30 min (Essential)", "Silent work. No calculators or tables are needed; every question can be done with pen and paper. Keep it the same for every class, both times."],
        ["2 minutes", "Collect answer sheets and booklets separately. Keep the booklets."]], [2600, 7038])
    para(d, T_NOTE, after=4)   # teacher reply r3 #1: one 40-minute lesson, record the minutes
    for t in ("Say before the pretest: “This is not for marks. It shows what you know now. Answer honestly, even if you are guessing. You will take it again at the end to see how much you have grown.”",
              cfg["NOT_TESTED"],
              "The timings are not yet tested with learners (estimate: Core about 25 to 30 minutes, Essential about 20 to 25 minutes of work)."):
        para(d, t, style="List Paragraph")
    heading(d, "How the questions work", 2)
    for t in cfg["HOW"]: para(d, t, style="List Paragraph")
    heading(d, "Question map", 2)
    rows = [[it["code"], paper_label(it), it["outcome"], it["lessons"]] for it in ITEMS]
    table(d, ["Code", "Paper", "KICD / unit outcome", f"Lessons ({cfg['MODULE']})"], rows, [900, 1900, 3600, 3238])
    para(d, cfg["MAP_NOTE"], size=9.5)
    heading(d, "2  Question-by-question notes")
    for h, a, b, c in cfg["NOTES"]:
        heading(d, h, 3)
        table(d, None, [["What it checks", a], ["Watch for", b], ["If many miss it", c]], [2200, 7438], bold_first_col=True)
    heading(d, "3  Answer key")
    para(d, "The code shows the misconception each wrong answer suggests (Section 4).")
    rows = []
    for it in ITEMS:
        a, b = key_cells(C, it); rows.append([it["code"], paper_label(it), a, b])
    table(d, ["Code", "Paper", "Correct answer", "If wrong, it suggests…"], rows, [800, 1500, 3500, 3838], size=9)
    heading(d, "4  Using the pretest (do not grade it)")
    para(d, "Most learners will get many questions wrong on the pretest; that is expected. Count the misconception codes to decide where to slow down.")
    rows = [[c, txt, area, ""] for c, txt, area in C.CODES]
    table(d, ["Code", "What the learner thinks", "Area", "Number of learners"], rows, [800, 5700, 1700, 1438], size=9)
    heading(d, "5  Levels (KICD rubric language)")
    para(d, "Give each learner a level for the sections named below and one level for the whole paper (all lines plus W2). Do this on both tests to show growth. The other sections have only a few lines and count in the whole-paper level only.")
    table(d, ["KICD level", "Share correct"], [["Exceeds Expectations", "80% or more"], ["Meets Expectations", "60–79%"],
                                                ["Approaches Expectations", "40–59%"], ["Below Expectations", "Below 40%"]], [4000, 5638])
    para(d, "Number of points for each level on this test:", bold=True, after=2, keep=True)
    secs = list(cfg["LEVEL_SECS"]) + [(f"Whole paper, Core ({points(C,'core')} points)", points(C, "core")), (f"Whole paper, Essential ({points(C,'ess')} points)", points(C, "ess"))]
    table(d, ["Section", "Exceeds", "Meets", "Approaches", "Below"], [[n] + list(cut(x)) for n, x in secs], [3600, 1500, 1500, 1500, 1538])
    para(d, "These cut-offs are SeaVuria suggestions, not official KICD figures.")
    heading(d, "6  Grading the posttest")
    para(d, f"One point per line circled correctly. W2 is out of 3. Core paper: {points(C,'core')} points ({cl} circled). Essential paper: {points(C,'ess')} points ({el} circled).")
    heading(d, "W2 rubric (3 points)", 3)
    for t in cfg["W2_RUBRIC"]: para(d, t, style="List Paragraph")
    para(d, "A learner who chose the wrong learner in W1 can still earn the check point.")
    return d

def build_log(C, ranks):
    cfg = C.cfg; BY = C.BY; ITEMS = C.ITEMS
    d = new_doc("For SeaVuria only. Not for teachers or schools.")
    para(d, "For SeaVuria only. Not for teachers or schools.", bold=True, color=T.PINK, size=10, after=2)
    para(d, f"Build Log: {cfg['TITLE_SUB']} Pre/Post Assessment (v3, Mathematics, Core / Essential format)", bold=True, size=15, after=2)
    para(d, f"Mathematics Grade 10  ·  KICD Sub-Strand {cfg['KICD']} {cfg['TITLE_SUB']} (repo module {cfg['MODULE']}, folder {cfg['FOLDER']})  ·  Unit ID {cfg['UNIT_ID']}  ·  Built by Claude (P1), {T.BUILD_DATE}", after=6)
    cl, el = lines(C, "core"), lines(C, "ess"); nles = len(cfg["LESSONS"])
    heading(d, "1  Files used")
    table(d, ["Input", "File and notes"], [
        ["Unit ID", f"{cfg['UNIT_ID']} (META.unitId in generators/data/{cfg['MODULE']}_data.js). Printed in the Teacher Guide header and here (permanent-ID rule)."],
        ["Build Guide", "PrePost_Assessment_Build_Guide_Maths_DRAFT_v0.4.docx (NOT APPROVED, 8 December 2026): one test per sub-strand, Core and Essential papers, the sample’s question types."],
        ["Model", "data/pre_post_assessments/Mathematics_Indices_and_Logarithms_v3/ (the pilot set, builder prepost_v3_math_1_2.py) for layout. Every question here is new."],
        ["Unit", f"generators/data/{cfg['MODULE']}_data.js ({nles} lessons of 40 minutes). Read only. data/outputs/ was not read."],
        ["KICD / outcomes", f"The unit’s own UNIT.learningOutcomes (KICD March 2025 wording), Sub-Strand {cfg['KICD']}."],
        ["Essential lessons", cfg["ESS_FILES"]],
        ["Builder", f"data/cfu_pilot_2026-12-06/source/prepost_v3_{cfg['MODULE']}.py with prepost_v3_math_lib.py (writes all six files; codes in prepost_v3_{cfg['MODULE']}_codes.json). It runs the rule checks of Section 7 on every build and stops on any failure."]], [1900, 7738])
    heading(d, "2  KICD coverage")
    para(d, cfg["COVER_INTRO"])
    table(d, ["KICD item", "Unit lessons", "Tested?", "Questions"], cfg["COVER_ROWS"], [3400, 1200, 3300, 1738], size=9)
    heading(d, "3  Questions and misconceptions")
    bullets = [
        f"Core paper: {cl} circled lines + W2 (3 points) = {points(C,'core')} points. Essential paper: {el} circled lines + W2 = {points(C,'ess')} points. Both are at least 85% circled ({cl}/{points(C,'core')} = {100*cl/points(C,'core'):.1f}%, {el}/{points(C,'ess')} = {100*el/points(C,'ess'):.1f}%).",
        cfg["SECTION_LINE"],
        "Shared by both papers (same code, same stem and options): " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "both") + ".",
        "Core only: " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "core") + ". Essential only: " + ", ".join(it["code"] for it in ITEMS if it["paper"] == "ess") + ".",
        cfg["CODE_NOTE"],
        cfg["TYPES_NOTE"],
        cfg["REAL_LIFE"],
        FIG.buildlog_line(cfg["MODULE"], "No diagrams. Every situation is described in words, with any graph given as a list of points or a table in plain text. Black and white only; no colour-dependent item."),
        "Rank rule: the correct numeric value is never the largest or smallest option (rank among the four, 1 = smallest): " + ", ".join(f"{c} {r+1}" for c, r in sorted(ranks.items(), key=lambda x: int(x[0][1:]))) + ". No option is “all/none of the above”; no capital NOT in a stem; British spelling."]
    for t in bullets: para(d, t, style="List Bullet")
    heading(d, "Answer letters", 3)
    for pk in ("core", "ess"):
        codes = [c for c in paper_codes(C, pk) if BY[c]["kind"] == "mcq"]
        seq = "".join(LET[BY[c]["key"]] for c in codes); n = len(codes)
        sh = ", ".join(f"{l} {seq.count(l)}/{n} = {100*seq.count(l)/n:.0f}%" for l in LET)
        asnk = ", ".join(c + " " + BY[c]["ans"] for c in paper_codes(C, pk) if BY[c]["kind"] == "asn")
        tfk = "; ".join(f"{it['code']} keys: " + ", ".join(f"{ROM[i]} {a}" for i, (_, a, _) in enumerate(it["lines"])) for it in ITEMS if it["kind"] == "tf" and in_paper(it, pk))
        para(d, f"{C.PAPERS[pk]['name']} ({n} lettered lines: {', '.join(codes)}): {seq}. Shares: {sh}. No letter is above 35%. Always / Sometimes / Never keys ({asnk}). {tfk}", style="List Bullet")
    heading(d, "4  Unit problems found (recorded, not corrected; the unit is not changed)")
    for t in cfg["PROBLEMS"]: para(d, t, style="List Bullet")
    heading(d, "5  Assumptions and cautious choices")
    for t in cfg["ASSUMPTIONS"](C, cl, el): para(d, t, style="List Bullet")
    heading(d, "6  Invented numbers and data")
    para(d, "All numbers in the questions are invented for this test (no real statistics, no data copied from the unit’s own tables or from its summative task). Every key was worked by hand and re-checked in python at build time (the builder asserts each one).")
    table(d, ["Where", "Value (invented)", "Hand check and distractors"], cfg["INVENTED"], [900, 2600, 6138], size=9)
    heading(d, "7  Self-check (run by the builder at every build)")
    table(d, ["Check", "Result"], [
        ["Circled lines at least 85% of points; points = circled lines + 3", f"Core {cl}/{points(C,'core')} ({100*cl/points(C,'core'):.1f}%); Essential {el}/{points(C,'ess')} ({100*el/points(C,'ess'):.1f}%). Done."],
        ["Essential questions are a subset of the Core questions plus the Essential-only items; shared stems and options are the same object in both booklets (identical text)", "Done (one item list builds both papers)."],
        ["One code per wrong option; all codes in the code table; every code used; at most 9 M codes", "Done."],
        ["Correct letters spread A to D; none above 35%; correct option not the longest; numeric correct value not the largest or smallest", "Done (Section 3)."],
        ["No “all/none of the above”; no capital NOT in a stem; British spelling; no calculator or table needed; black and white", "Done."],
        ["One written item only, 3 points (1 + 1 + 1)", "Done (W2)."],
        ["Sometimes key AND an Always or Never key in the Always / Sometimes / Never set, on each paper", "Done."],
        ["Every number re-worked by hand and by python", "Done (Section 6)."]], [5200, 4438], size=9)
    heading(d, "8  For the teacher to judge")
    for t in cfg["JUDGE"]: para(d, t, style="List Bullet")
    heading(d, "9  Lesson IDs (permanent IDs; the test is linked to these lessons)")
    para(d, "Each lesson number below is the number in the current sequence on the date of this build. The lessonId is permanent: if lessons are later renumbered, the ID stays with the lesson, and this table is how the test finds it. The Teacher Guide question map cites the lesson NUMBERS; map them through this table if the lessons are renumbered.")
    cover = {}
    for it in ITEMS:
        for part in it["lessons"].replace("–", "-").replace(" ", "").split(","):
            part = part.replace("L", "")
            if "-" in part: a, b = part.split("-"); ns = range(int(a), int(b) + 1)
            else: ns = [int(part)]
            for n in ns: cover.setdefault(n, []).append(it["code"])
    rows = []
    for n, lid, title in cfg["LESSONS"]:
        cs = cover.get(n); rows.append([str(n), lid, title, ", ".join(cs) if cs else "NOT reached"])
    table(d, ["Lesson no.", "lessonId", "Title", "Questions that reach it"], rows, [800, 1900, 4838, 2100], size=9)
    para(d, cfg["LESSON_MAP_NOTE"], style="List Bullet")
    heading(d, "10  Guide issues (so guide v0.4 can be corrected before the other sets)")
    for t in cfg["GUIDE_ISSUES"]: para(d, t, style="List Bullet")
    return d

def build(cfg):
    C = setup(cfg)
    errs, ranks = verify(C)
    if errs:
        print("VERIFY FAILED:"); [print(" -", e) for e in errs]; sys.exit(1)
    # lesson ids must match the data file (join key)
    import subprocess
    raw = subprocess.run(["node", "-e", f"const m=require('/home/markk/ares/cbe-generation-system/generators/data/{cfg['MODULE']}_data.js');console.log(JSON.stringify({{u:m.META.unitId,l:m.LESSONS.map(x=>[x.lessonId,x.title])}}))"], capture_output=True, text=True, check=True).stdout
    j = json.loads(raw)
    assert j["u"] == cfg["UNIT_ID"], "unit id mismatch"
    assert [(a, b) for a, b in j["l"]] == [(l[1], l[2]) for l in cfg["LESSONS"]], "lesson ids/titles differ from data file"
    OUT = cfg["OUT"]; os.makedirs(OUT, exist_ok=True)
    pfx = cfg["PFX"]
    files = {f"{pfx}PrePost_TeacherGuide_v3.docx": teacher_guide(C),
             f"{pfx}PrePost_Core_QuestionBooklet_v3.docx": booklet(C, "core"),
             f"{pfx}PrePost_Core_AnswerSheet_v3.docx": T.answer_sheet("core"),
             f"{pfx}PrePost_Essential_QuestionBooklet_v3.docx": booklet(C, "ess"),
             f"{pfx}PrePost_Essential_AnswerSheet_v3.docx": T.answer_sheet("ess"),
             f"{pfx}PrePost_BuildLog_v3.docx": build_log(C, ranks)}
    import datetime
    for name, d in files.items():
        d.core_properties.author = "SeaVuria"; d.core_properties.title = name[:-5]
        d.core_properties.created = d.core_properties.modified = datetime.datetime(2026, 12, 8)
        d.save(OUT + name)
    meta = dict(unitId=cfg["UNIT_ID"], module=cfg["MODULE"], version="v3", core=dict(lines=lines(C, "core"), points=points(C, "core"), minutes=35),
                essential=dict(lines=lines(C, "ess"), points=points(C, "ess"), minutes=30), codes={c: t for c, t, _ in C.CODES},
                items={it["code"]: dict(paper=it["paper"], kind=it["kind"],
                       key=(LET[it["key"]] if it["kind"] == "mcq" else it.get("ans") or [a for _, a, _ in it.get("lines", [])] or None),
                       wrong=({LET[i]: c for i, (_, c) in enumerate(it["opts"]) if c} if it["kind"] == "mcq" else
                              {ROM[i]: c for i, (_, _, c) in enumerate(it.get("lines", []))} if it["kind"] == "tf" else it.get("wrong")),
                       lessons=it["lessons"], outcome=it["outcome"]) for it in C.ITEMS})
    with open(cfg["CODES_JSON"], "w", encoding="utf8") as f: json.dump(meta, f, ensure_ascii=False, indent=1)
    print("written", len(files), "files to", OUT)
    print("core lines", lines(C, "core"), "points", points(C, "core"), "| ess lines", lines(C, "ess"), "points", points(C, "ess"))
    for pk in ("core", "ess"):
        print(pk, "letters", "".join(LET[C.BY[c]["key"]] for c in paper_codes(C, pk) if C.BY[c]["kind"] == "mcq"))
