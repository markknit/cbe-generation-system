#!/usr/bin/env python3
"""Make Core-only Maths teacher guides from the existing two-paper v3 guides (Mark, 2026-12-10: the pilot package carries the Core papers only).
Reads  data/pre_post_assessments/Mathematics_<Unit>_v3/*_PrePost_TeacherGuide_v3.docx  (never modified)
Writes *_PrePost_TeacherGuide_Core_v3.docx beside it. Deterministic; no model use.
What it removes: table rows for Essential-only items, the 'Paper' column, Essential level rows, every sentence that names the Essential paper.
What it rewrites: the 'Core and Essential' subtitle, the 'Two papers' heading, the timing row.
Run (repo root): PYTHONPATH=<pylib> python3 data/cfu_pilot_2026-12-06/source/make_core_guides.py [folder ...]   (no args = all 14 sets except math_1_2, which has its own generator flag)
Afterwards it scans each output and prints any remaining 'ssential' text, 'Essential only' rows or 30-minute / Essential point counts."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import sys, os, re, glob, copy, datetime
import docx
from docx.oxml.ns import qn

ROOT = "/home/markk/ares/cbe-generation-system/"
BASE = ROOT + "data/pre_post_assessments/"
SENT = re.compile(r"(?<=[.!?”])\s+")
ESS = re.compile(r"ssential")


def strip_sentences(text):
    parts = SENT.split(text)
    keep = [s for s in parts if not ESS.search(s)]
    return " ".join(keep)


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prepost_math_figures as FIG   # stacked column vectors (teacher reply r3 #8)


def set_text(p, text):
    runs = p.runs
    if not runs:
        return
    maths = p._p.findall(qn("m:oMath"))
    if maths or FIG.has_vector(text):
        # a paragraph with stacked column vectors: rebuild it from the first visible run's formatting, so every
        # "(x over y)" is again a hidden text run plus a column equation (the old equations are removed)
        tmpl = next((r for r in runs if not r.font.hidden), runs[0])._r
        for m in maths: m.getparent().remove(m)
        for r in runs: r._r.getparent().remove(r._r)
        def mk(t):
            e = copy.deepcopy(tmpl); p._p.append(e)
            from docx.text.run import Run
            rr = Run(e, p); rr.text = t; rr.font.hidden = None; return rr
        sz = tmpl.find(qn("w:rPr")); sz = sz.find(qn("w:sz")) if sz is not None else None
        FIG.write_with_vectors(p, text, mk, int(sz.get(qn("w:val"))) / 2 if sz is not None else 11)
        return
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


CORE_PREFIX = re.compile(r"procedures\. Core: (S\d)")
SECTION_ON = re.compile(r"\(Section (\d+) on Core, Section \d+ on Essential\)")


def fix_par(p, repl):
    t = p.text
    if not t:
        return
    if t.startswith("Most questions appear on BOTH papers"):  # the two-paper comparison note
        p._p.getparent().remove(p._p); return
    if CORE_PREFIX.search(t):
        set_text(p, CORE_PREFIX.sub(lambda m: "procedures. " + m.group(1), t)); t = p.text
    if SECTION_ON.search(t):
        set_text(p, SECTION_ON.sub(lambda m: f"(Section {m.group(1)})", t)); t = p.text
    for a, b in repl:
        if a in t:
            set_text(p, t.replace(a, b)); t = p.text
    if ESS.search(t):
        new = strip_sentences(t)
        if new.strip() != t.strip():
            if new.strip():
                set_text(p, new)
            else:
                p._p.getparent().remove(p._p)


def drop_column(tbl, idx):
    grid = tbl._tbl.tblGrid
    cols = grid.findall(qn("w:gridCol"))
    removed = int(cols[idx].get(qn("w:w")))
    grid.remove(cols[idx])
    rest = grid.findall(qn("w:gridCol"))
    tot = sum(int(c.get(qn("w:w"))) for c in rest)
    for r in tbl.rows:
        tcs = r._tr.findall(qn("w:tc"))
        tcs[idx].getparent().remove(tcs[idx])
    # give the removed width back, in proportion
    new = [int(c.get(qn("w:w"))) + round(removed * int(c.get(qn("w:w"))) / tot) for c in rest]
    for c, w in zip(rest, new): c.set(qn("w:w"), str(w))
    for r in tbl.rows:
        for tc, w in zip(r._tr.findall(qn("w:tc")), new):
            pr = tc.find(qn("w:tcPr"))
            if pr is not None and pr.find(qn("w:tcW")) is not None:
                pr.find(qn("w:tcW")).set(qn("w:w"), str(w))


def process(src, dst):
    d = docx.Document(src)
    repl = [("Two papers: Core and Essential", "The paper: Core Mathematics"), ("Core and Essential", "Core"),
            ("40 min (Core) / 30 min (Essential)", "40 minutes"), ("40 minutes (Core) or 30 minutes (Essential)", "40 minutes"),
            ("About 35 min (Core) / 30 min (Essential)", "About 35 minutes"),   # timing row since teacher reply r3 #1
            ("(estimate: Core about 25 to 30 minutes, Essential about 20 to 25 minutes of work)", "(estimate: about 25 to 30 minutes of work)"),
            # per-unit clauses that name the Essential paper (checked one by one, 2026-12-10)
            (", and ab sin C for a parallelogram (Essential).", "."),
            ("; treating compatible events as exclusive (M9, Essential E1).", "."),
            ("; the reciprocal of 1 as 0 (M9, Essential).", "."),
            ("Section: Graphs (Core, and I9 on Essential)", "Section: Graphs (Core)"),
            # references to Essential-only items (S5, I15, E1) that do not say 'Essential'
            ("(I14, I15)", "(I14)"), ("S4 and S5: M7.", "S4: M7."), (" S5: 0 has no reciprocal (M9).", ""),
            (" S5: M2.", ""), ("S4 and S5: M7 and M6.", "S4: M7."),
            (" S5: the median is the mean of two values when the list has an even number of values (M3).", ""),
            ("; the fares 10, 30, 40, 50, 60 for S5)", ")"), ("(SA2 a roof, V3 and E1 tanks)", "(SA2 a roof, V3 tanks)"),
            ("S3 and S5 are “Always”", "S3 is “Always”")]
    # tables first
    for t in d.tables:
        hdr = [c.text.strip() for c in t.rows[0].cells]
        if "Paper" in hdr:
            pi = hdr.index("Paper")
            for r in list(t.rows)[1:]:
                if r.cells[pi].text.strip() == "Essential only":
                    r._tr.getparent().remove(r._tr)
            drop_column(t, pi)
        if hdr and hdr[0] == "Section":
            for r in list(t.rows)[1:]:
                label = r.cells[0].text
                for a, b in repl:
                    label = label.replace(a, b)
                if ESS.search(label):
                    r._tr.getparent().remove(r._tr)
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs:
                    fix_par(p, repl)
    for p in list(d.paragraphs):
        fix_par(p, repl)
    d.core_properties.author = "SeaVuria"
    d.core_properties.title = os.path.basename(dst)[:-5]
    d.core_properties.created = d.core_properties.modified = datetime.datetime(2026, 12, 8)
    d.save(dst)


def empties(dst):
    d = docx.Document(dst); out = []
    for t in d.tables:
        h = [c.text.strip() for c in t.rows[0].cells]
        if "Number of learners" in h: continue
        for r in t.rows[1:] if h and h[0] not in ("", "What it checks") else t.rows:
            cs = [c.text.strip() for c in r.cells]
            if cs[0] and any(not c for c in cs[1:]): out.append(" | ".join(cs)[:100])
    return out


def scan(dst):
    d = docx.Document(dst)
    txt = [p.text for p in d.paragraphs] + [c.text for t in d.tables for r in t.rows for c in r.cells]
    bad = ["EMPTY CELL: " + e for e in empties(dst)] + [t[:150] for t in txt if ESS.search(t) or "Essential only" in t or re.search(r"(?<!25 to )\b30 min", t) or re.search(r"\b20 points\b", t)]
    return bad


def main(argv):
    folders = argv or sorted(glob.glob(BASE + "Mathematics_*_v3"))
    n = 0
    for f in folders:
        f = f.rstrip("/")
        if not f.startswith("/"): f = BASE + f
        g = glob.glob(f + "/*_PrePost_TeacherGuide_v3.docx")
        if len(g) != 1:
            print("skip", f, g); continue
        src = g[0]; dst = src.replace("_TeacherGuide_v3.docx", "_TeacherGuide_Core_v3.docx")
        if os.path.exists(dst) and not argv and "Indices_and_Logarithms" in dst:
            continue  # built by prepost_v3_math_1_2.py --core-guide
        process(src, dst); n += 1
        bad = scan(dst)
        print(("OK   " if not bad else "LEFT ") + os.path.basename(os.path.dirname(dst)), len(bad))
        for b in bad: print("     -", b)
    print("written", n)


if __name__ == "__main__":
    main(sys.argv[1:])
