#!/usr/bin/env python3
"""
prepost_check.py - mechanical conformance check of one pre/post assessment set against Build Guide v2.0.

  python3 scripts/prepost_check.py DIR [--unit-id ARES-U-XXXXXXXX] [--lines 28-32]
--lines MIN-MAX (added 2026-12-11, P0 brief 20261211T030532Z): circled-line range; default 28-32 (45-minute science paper).
General Science uses a 30-minute paper of about 17-18 lines (--lines 17-18). All other rules unchanged.
DIR holds the four files: *_QuestionBooklet_v1.docx, *_AnswerSheet_v1.docx, *_TeacherGuide_v1.docx, *_BuildLog_v1.docx
(layout of the approved Physics Pressure set). Exit 1 on any FAIL. WARN lines need a human look.

Checks (guide section 3, Item-writing rules, Step 5-7): 28-32 circled lines, exactly one written item, <=35 points, >=85% auto-scorable,
no answer letter above 40%, every wrong option has exactly one code, correct option never the longest, no all/none-of-the-above or
capitalised NOT, answer sheet = 1 page, booklet <= 5 pages, teacher-guide sections in order, British spelling hints,
true/false position pattern, and (issue 23) the unit's permanent unitId in the build log and teacher guide, plus the unit's lessonIds (number | lessonId | title) in the build log.
Parsing relies on the Pressure layout (answer-key table rows 'Part | Correct | If wrong'). It does not judge science or KICD scope.
"""
import argparse, glob, os, re, subprocess, sys, tempfile
from collections import Counter
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

CODE = re.compile(r"\b(M\d+|SF|calc)\b")
US = ["color", "meter ", "meters", "liter", "center", "gray ", "analyze", "behavior", "program ", "fiber", "favorite", "neighbor"]
SECTIONS = ["Before you start", "How the questions work", "Question-by-question", "Answer key", "Using the pretest", "Levels", "Grading the posttest"]


def lines(path):
    d = docx.Document(path); out = []
    for ch in d.element.body.iterchildren():
        if ch.tag.endswith("}p"):
            t = Paragraph(ch, d).text.strip()
            if t: out.append(t)
        elif ch.tag.endswith("}tbl"):
            for r in Table(ch, d).rows:
                cells = []
                for c in r.cells:
                    x = c.text.strip().replace("\n", " / ")
                    if not cells or cells[-1] != x: cells.append(x)
                out.append("  | " + " | ".join(cells))
    return out


def pages(path):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", t, path], capture_output=True)
        pdf = os.path.join(t, os.path.basename(path).rsplit(".", 1)[0] + ".pdf")
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        return int(m.group(1)) if m else -1


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--unit-id", default=""); ap.add_argument("--version", default="v1", help="file suffix, e.g. v2")
    ap.add_argument("--lines", default="28-32", help="circled-line range MIN-MAX (default 28-32; General Science 30-minute paper: 17-18)")
    a = ap.parse_args()
    f = lambda pat: (glob.glob(os.path.join(a.dir, pat)) or [None])[0]
    paths = {k: f(f"*{k}_{a.version}.docx") for k in ("QuestionBooklet", "AnswerSheet", "TeacherGuide", "BuildLog")}
    res = []
    def ok(c, name, detail=""): res.append(("PASS" if c else "FAIL", name, detail))
    def warn(name, detail): res.append(("WARN", name, detail))
    for k, p in paths.items():
        ok(p is not None, f"file present: {k}")
    if not all(paths.values()):
        return report(res)
    bk = lines(paths["QuestionBooklet"]); tg = lines(paths["TeacherGuide"]); bl = lines(paths["BuildLog"])
    # options per lettered part from the booklet
    opts, cur, qtext = {}, None, {}
    for l in bk:
        m = re.match(r"^(\d[a-c])\s+(.*)", l)
        if m: cur = m.group(1); opts[cur] = {}; qtext[cur] = m.group(2); continue
        m = re.match(r"^([A-D])\.\s+(.*)", l)
        if m and cur: opts[cur][m.group(1)] = m.group(2)
    # answer key table rows
    key = {}
    in_key = False
    for l in tg:
        if re.match(r"^4\s+Answer key", l): in_key = True; continue
        if in_key and re.match(r"^5\s+Using", l): break
        if in_key and l.startswith("  | ") and not l.startswith("  | Part"):
            cells = [c.strip() for c in l[4:].split(" | ")]
            if len(cells) >= 2 and re.match(r"^\d[a-c]$", cells[0]): key[cells[0]] = (cells[1], cells[2] if len(cells) > 2 else "")
    ok(len(key) > 0, "answer key table found in teacher guide", f"{len(key)} rows")
    lettered = {k: v for k, v in key.items() if re.match(r"^[A-D]\b", v[0])}
    tf = {k: v for k, v in key.items() if k not in lettered and not v[0].lower().startswith("written")}
    written = [k for k, v in key.items() if v[0].lower().startswith("written")]
    tfn = sum(len(re.findall(r"\b(?:i{1,3}|iv|v)\s+(?:T|F|Agree|Disagree)\b", v[0])) for v in tf.values())
    n_lines = len(lettered) + tfn
    pts = n_lines + 3 * len(written)
    lo, hi = (int(x) for x in a.lines.split("-"))
    ok(lo <= n_lines <= hi, f"{lo}-{hi} circled lines", str(n_lines))
    ok(len(written) == 1, "exactly one written item", str(len(written)))
    ok(pts <= 35, "35 points or fewer", str(pts))
    ok(pts and n_lines / pts >= 0.85, ">=85% auto-scorable", f"{100 * n_lines / max(pts, 1):.0f}%")
    # letter spread (A-D items only)
    cnt = Counter(v[0][0] for v in lettered.values())
    share = max(cnt.values()) / max(len(lettered), 1)
    ok(share <= 0.40, "no answer letter above 40%", f"{dict(cnt)} max {100 * share:.0f}%")
    # every wrong option has exactly one code
    for k, (cor, why) in lettered.items():
        n = len(opts.get(k, {}))
        pairs = re.findall(r"\b([A-D])\s*:\s*([^A-D].*?)(?=\s{2,}[A-D]\s*:|$)", why)
        letters = [p[0] for p in pairs]
        wrong = [x for x in opts.get(k, {}) if x != cor[0]]
        if n < 3: ok(False, f"{k}: options found in booklet", str(n)); continue
        miss = [x for x in wrong if x not in letters]
        multi = [p[0] for p in pairs if len(CODE.findall(p[1])) != 1]
        ok(not miss and not multi, f"{k}: every wrong option has exactly one code", f"missing {miss} multi {multi}" if miss or multi else "")
        L = {x: len(v) for x, v in opts[k].items()}
        if len(L) >= 4 and max(L, key=L.get) == cor[0] and sorted(L.values())[-1] > sorted(L.values())[-2]:
            ok(False, f"{k}: correct option is not the longest", str(L))
    for k, (cor, why) in tf.items():
        ok(len(CODE.findall(why)) >= 1, f"{k}: true/false lines carry codes", why[:50])
    # banned phrasing
    allq = " ".join(bk)
    ok(not re.search(r"all of the above|none of the above", allq, re.I), "no all/none-of-the-above")
    ok(not re.search(r"\bNOT\b", " ".join(l for l in bk if re.match(r"^\d[a-c]\s", l))), "no capitalised NOT in question stems")
    bad = [w for w in US if w in (" ".join(bk + tg)).lower()]
    ok(not bad, "British spelling (hint scan)", ",".join(bad))
    # T/F position pattern
    pats = [re.sub(r"\s+", "", v[0]) for v in tf.values() if re.search(r"\bT\b|\bF\b", v[0])]
    if len(pats) >= 3 and len(set(pats)) == 1: warn("true/false pattern identical in every bundle", pats[0])
    elif pats and len({p[:2] for p in pats}) == 1: warn("true/false first two lines follow one pattern in every bundle (guessable)", pats[0][:6])
    # pages
    pa = pages(paths["AnswerSheet"]); pb = pages(paths["QuestionBooklet"])
    ok(pa == 1, "answer sheet is ONE page", str(pa)); ok(0 < pb <= 5, "booklet about 4 pages (<=5)", str(pb))
    # teacher guide sections in order
    joined = "\n".join(tg); pos = [joined.find(s) for s in SECTIONS]
    ok(all(p >= 0 for p in pos) and pos == sorted(pos), "teacher guide sections present and in order", str(pos))
    ok(re.search(r"Exceeds", joined) and re.search(r"Below Expectations", joined), "KICD four-level language in teacher guide")
    # unit id rule
    if a.unit_id:
        ok(a.unit_id in " ".join(bl), "build log carries the unitId", a.unit_id)
        ok(a.unit_id in joined, "teacher guide carries the unitId", a.unit_id)
    else:
        warn("unitId not checked", "pass --unit-id ARES-U-XXXXXXXX")
    # lesson IDs (permanent IDs): the build log lists the unit's lessons as number | lessonId | title, every ID belongs to the unit
    if a.unit_id:
        mod = next((f for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "generators", "data", "*_data.js"))
                    if a.unit_id in open(f, encoding="utf-8").read()), None)
        if mod:
            unit_ids = set(re.findall(r"ARES-L-[0-9A-Z]{8}", open(mod, encoding="utf-8").read()))
            logged = set(re.findall(r"ARES-L-[0-9A-Z]{8}", " ".join(bl)))
            foreign = sorted(logged - unit_ids)
            ok(bool(logged) and not foreign, "build log lists the unit's lessonIds (all belong to the unit)", f"{len(logged)} of {len(unit_ids)} lessons" + (f"; foreign {foreign}" if foreign else ""))
            if logged and len(logged) < len(unit_ids): warn("build log lists fewer lessonIds than the unit has", f"{len(logged)} of {len(unit_ids)}")
        else:
            warn("lessonIds not checked", "no module in generators/data carries that unitId")
    for need in ("coverage", "assumption", "invented"):
        ok(need in " ".join(bl).lower(), f"build log mentions '{need}'")
    return report(res)


def report(res):
    for s, n, d in res: print(f"  {s:4} {n}" + (f"  [{d}]" if d else ""))
    f = sum(1 for r in res if r[0] == "FAIL"); w = sum(1 for r in res if r[0] == "WARN")
    print(f"prepost_check: {f} FAIL, {w} WARN, {sum(1 for r in res if r[0] == 'PASS')} PASS")
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    main()
