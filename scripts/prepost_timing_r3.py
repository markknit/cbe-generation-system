#!/usr/bin/env python3
"""r3 #1 (Priority 2 teacher questions, 2026-12-11; no reply = accepted, Mark 2026-12-14): the unit test fits ONE
40-minute lesson, including handing out and collecting the papers, and the teacher records the minutes on first use.

Edits finished science v2 pre/post sets (Biology, Chemistry, Physics) in place; idempotent (a second run changes nothing).
  TeacherGuide:    "Timing: fits one 45-minute session" -> "Timing: one 40-minute lesson"
                   timing table "40 minutes" (learners work) -> "About 35 minutes"
                   + one note paragraph after the timing table (record the minutes; we shorten a test if most cannot finish)
  QuestionBooklet: "Time: 40 minutes." -> "Time: about 35 minutes."
Run after any science pre/post rebuild from a builder (the builders start from v1 templates that still say 45 minutes).
Usage: prepost_timing_r3.py [--apply] [SET_DIR ...]   (default: every Biology_/Chemistry_/Physics_*_v2 set)
"""
import copy, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import normalise_office
import docx
from docx.text.paragraph import Paragraph

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLD_HEAD, NEW_HEAD = "Timing: fits one 45-minute session", "Timing: one 40-minute lesson"
OLD_ROW, NEW_ROW = "40 minutes", "About 35 minutes"
OLD_TIME, NEW_TIME = "Time: 40 minutes.", "Time: about 35 minutes."
NOTE = ("Give the test in one lesson; it is written to take well under 40 minutes, including handing out and collecting "
        "the papers. On first use, write down how many minutes the class needed and tell SeaVuria: we shorten a test "
        "if most learners cannot finish.")


def set_runs(p, old, new):
    for r in p.runs:
        if old in r.text:
            r.text = r.text.replace(old, new); return True
    if old in p.text:  # text split over runs: put it all in the first run, keep its format
        t = p.text.replace(old, new)
        for r in p.runs[1:]: r.text = ""
        p.runs[0].text = t; return True
    return False


def guide(path, apply):
    d = docx.Document(path); n = 0
    heads = [p for p in d.paragraphs if p.text.strip() in (OLD_HEAD, NEW_HEAD)]
    if len(heads) != 1: return f"FAIL {path}: timing heading found {len(heads)} times"
    h = heads[0]
    if h.text.strip() == OLD_HEAD: set_runs(h, OLD_HEAD, NEW_HEAD); n += 1
    tbl = h._p.getnext()
    if tbl is None or not tbl.tag.endswith('}tbl'): return f"FAIL {path}: no table after the timing heading"
    from docx.table import Table
    T = Table(tbl, h._parent)
    cells = [r.cells[0] for r in T.rows if r.cells[0].text.strip() in (OLD_ROW, NEW_ROW)]
    if len(cells) != 1: return f"FAIL {path}: working-time row found {len(cells)} times"
    if cells[0].text.strip() == OLD_ROW: set_runs(cells[0].paragraphs[0], OLD_ROW, NEW_ROW); n += 1
    nxt = tbl.getnext()
    if not (nxt is not None and nxt.tag.endswith('}p') and Paragraph(nxt, h._parent).text == NOTE):
        # copy the format of the first body paragraph after the table that has text (e.g. "Pretest: one session ...")
        src = nxt
        while src is not None and not (src.tag.endswith('}p') and Paragraph(src, h._parent).text.strip()): src = src.getnext()
        new = copy.deepcopy(src); tbl.addnext(new)
        P = Paragraph(new, h._parent)
        for r in P.runs[1:]: r._r.getparent().remove(r._r)
        P.runs[0].text = NOTE; n += 1
    if apply and n: d.save(path)
    return f"{'changed' if n else 'ok'} ({n}) {os.path.relpath(path, ROOT)}"


def booklet(path, apply):
    d = docx.Document(path); n = 0
    ps = [p for p in d.paragraphs if OLD_TIME in p.text or NEW_TIME in p.text]
    if len(ps) != 1: return f"FAIL {path}: time line found {len(ps)} times"
    if OLD_TIME in ps[0].text: set_runs(ps[0], OLD_TIME, NEW_TIME); n += 1
    if apply and n: d.save(path)
    return f"{'changed' if n else 'ok'} ({n}) {os.path.relpath(path, ROOT)}"


def main():
    apply = "--apply" in sys.argv
    if apply: normalise_office.install()
    dirs = [a for a in sys.argv[1:] if not a.startswith("--")] or sorted(
        g for s in ("Biology_", "Chemistry_", "Physics_") for g in glob.glob(f"{ROOT}/data/pre_post_assessments/{s}*_v2"))
    fails = 0
    for dd in dirs:
        for f, fn in ((glob.glob(dd + "/*TeacherGuide_v2.docx"), guide), (glob.glob(dd + "/*QuestionBooklet_v2.docx"), booklet)):
            if len(f) != 1: print(f"FAIL {dd}: {len(f)} files"); fails += 1; continue
            r = fn(f[0], apply); print(r); fails += r.startswith("FAIL")
    print(f"{len(dirs)} sets, {fails} FAIL, {'applied' if apply else 'dry run'}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
