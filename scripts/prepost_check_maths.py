#!/usr/bin/env python3
"""
prepost_check_maths.py - mechanical conformance check of ONE Maths pre/post assessment set
(Core + Essential papers) against the Maths Build Guide (v0.4 design, approved Numbers and Algebra sample).

  python3 scripts/prepost_check_maths.py DIR [--version v3] [--unit-id ARES-U-XXXXXXXX] [--sample] [--papers both|essential]
--papers essential (added 2026-12-11, P0 brief 20261211T030532Z): ONE-paper set (Essential Mathematics, one paper per unit):
four docx (TeacherGuide, Essential_QuestionBooklet, Essential_AnswerSheet, BuildLog); the Paper column is optional in the
Teacher Guide tables and the Core and shared-stem rules are skipped. Default 'both' is the two-paper check, unchanged.
DIR holds six docx: <Subject>_<Unit>_PrePost_TeacherGuide_v3.docx, ..._Core_QuestionBooklet_v3.docx, ..._Core_AnswerSheet_v3.docx,
..._Essential_QuestionBooklet_v3.docx, ..._Essential_AnswerSheet_v3.docx, ..._BuildLog_v3.docx.
--sample relaxes rules that only apply to a single-sub-strand set (strict file names, build log, <=9 misconception codes) and
downgrades rules the approved 3-sub-strand sample is known to break. Exit 1 on any FAIL. WARN lines need a human look.

Rules (numbers as in the task brief):
 1  six files exist and open; booklets state the time (Core 35 / Essential 30 minutes; Core was 40 before teacher reply r3 #1) and 'No calculators'
 2  codes (R1, I3, Q5, S2, W1...) unique per paper; booklet codes <-> Teacher Guide key agree; question map table
    (Code | Paper | outcome | lessons), Paper in {Core only, Essential only, Both}, agrees with booklets and key
 3  shared (Both) questions have identical stem, options and T/F lines in both booklets; Core-only / Essential-only counts;
    Essential codes subset of Core codes + Essential-only codes
 4  multiple choice: 4 options A-D, key letter exists, correct option not longest (word options, WARN), no all/none of the above,
    no capital NOT in stems, each wrong option has exactly one code (M<letter><digit>, M<digit>, calc, SF), every used code defined in
    the code table, <=9 distinct M codes (single sub-strand), every defined code used (WARN)
 5  True/False and Always/Sometimes/Never: keys and one code per wrong answer; an A/S/N section with Sometimes + Always|Never (WARN);
    a 'Which working' item; a 'Who is right' item
 6  exactly one written item; rubric 3 points (1+1+1); Core points = circled + 3, Teacher Guide states the same totals;
    circled lines >= 85% of points
 7  correct-letter spread per paper (<=40% FAIL, >35% WARN); numeric options: correct never always largest / always smallest (WARN)
 8  answer sheets: one row per circled line, right codes, none from the other paper; name, assessment ID (or admission no.), class, PRE/POST
 9  notation/language: metre not meter; no bar notation for recurring decimals in options; ASCII caret exponents (WARN);
    no colour-dependent diagram language (WARN); 'calculator' only in a 'No calculators' sentence; no answers leaked in a booklet
 10 build log (single sub-strand only): unitId, every lessonId of the unit, words coverage / assumption / invented|sample data
 11 Teacher Guide map: lessons column non-empty for every code
 12 Teacher Guide: Core 35 / Essential 30 timing, Levels table 80/60/40, the 3- or 5-minute settle line
Parsing relies on the sample layout. It does not judge mathematics or KICD scope.
"""
import argparse, glob, os, re, sys
from collections import Counter
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

SUP = str.maketrans("0123456789+-−=()n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁿ")
CODE_RE = re.compile(r"\b(M[A-Z]?\d+|SF|calc)\b")
QCODE = re.compile(r"^([A-Z]{1,2}\d{1,2})\s+(?=\S)")
ROMAN = r"(?:iv|v|i{1,3})"


def ptext(p):
    out = []
    for r in p.runs:
        t = r.text
        if r.font.superscript:
            t = t.translate(SUP)
        out.append(t)
    return "".join(out).strip()


def cells_of(row):
    seen, out = set(), []
    for c in row.cells:
        if id(c._tc) in seen:
            continue
        seen.add(id(c._tc))
        out.append(c)
    return out


def ctext(c):
    return " / ".join(t for t in (ptext(p) for p in c.paragraphs) if t)


def load(path):
    """Return (flat paragraph list, tables as list of rows of cell text, full text)."""
    d = docx.Document(path)
    paras, tables, alltext = [], [], []
    for ch in d.element.body.iterchildren():
        if ch.tag.endswith("}p"):
            t = ptext(Paragraph(ch, d))
            if t:
                paras.append(t); alltext.append(t)
        elif ch.tag.endswith("}tbl"):
            rows = []
            for r in Table(ch, d).rows:
                cs = [ctext(c) for c in cells_of(r)]
                rows.append(cs); alltext.append(" | ".join(cs))
            tables.append(rows)
    return paras, tables, "\n".join(alltext)


# ---------------------------------------------------------------- booklet
def parse_booklet(paras):
    items, order, sec, cur = {}, [], "", None
    dups = []
    for l in paras:
        m = re.match(r"^Section\s+(\d+)\s*:\s*(.*)", l)
        if m:
            sec = l; cur = None; continue
        m = QCODE.match(l)
        if m and not re.match(r"^[A-D]\.\s", l):
            code = m.group(1)
            if code in items:
                dups.append(code)
            cur = {"code": code, "stem": l[m.end():].strip(), "opts": {}, "tf": {}, "sec": sec}
            items.setdefault(code, cur); order.append(code)
            continue
        m = re.match(r"^([A-D])\.\s+(.*)", l)
        if m and cur is not None:
            cur["opts"][m.group(1)] = m.group(2).strip(); continue
        m = re.match(r"^(" + ROMAN + r")\.\s+(.*)", l)
        if m and cur is not None:
            cur["tf"][m.group(1)] = m.group(2).strip(); continue
    for it in items.values():
        if it["opts"]:
            it["type"] = "MC"
        elif it["tf"]:
            it["type"] = "TF"
        elif re.search(r"always|sometimes|never", it["sec"], re.I):
            it["type"] = "ASN"
        else:
            it["type"] = "W"
    return items, order, dups


LEAK = re.compile(r"\s*(true|false|agree|disagree)\s*$", re.I)


def n_circled(items):
    return sum(len(i["tf"]) if i["type"] == "TF" else (1 if i["type"] in ("MC", "ASN") else 0) for i in items.values())


# ---------------------------------------------------------------- teacher guide
def parse_guide(tables):
    key, kmap, codes = {}, {}, {}
    for rows in tables:
        if not rows:
            continue
        h = [c.lower() for c in rows[0]]
        if not h or h[0] != "code":
            continue
        j = " ".join(h)
        pi = h.index("paper") if "paper" in h else None
        if "correct answer" in j:
            ai = next(i for i, x in enumerate(h) if "correct answer" in x)
            for r in rows[1:]:
                if len(r) > ai:
                    key[r[0]] = {"paper": r[pi] if pi is not None else "", "ans": r[ai], "why": r[ai + 1] if len(r) > ai + 1 else ""}
        elif "what the learner thinks" in j:
            for r in rows[1:]:
                codes[r[0]] = r[1] if len(r) > 1 else ""
        elif "lessons" in j and ("paper" in j or "outcome" in j):
            li = next(i for i, x in enumerate(h) if x.startswith("lessons"))
            for r in rows[1:]:
                if len(r) > li:
                    kmap[r[0]] = {"paper": r[pi] if pi is not None else "", "outcome": r[li - 1], "lessons": r[li]}
    return key, kmap, codes


def keytype(ans):
    a = ans.strip()
    if re.match(r"^written", a, re.I):
        return "W"
    if re.match(r"^[A-D](\s|$|\()", a):
        return "MC"
    if re.match(r"^(Always|Sometimes|Never)\b", a):
        return "ASN"
    if re.match(r"^" + ROMAN + r"\s+[TF]\b", a):
        return "TF"
    return "?"


def paper_has(paper, which):
    p = paper.lower()
    return (which == "Core" and p in ("core only", "both")) or (which == "Essential" and p in ("essential only", "both"))


def num_value(s):
    t = s.replace("−", "-").replace(" ", "").replace(" ", "")
    t = re.sub(r"(m|cm|km|kg|g|litres?|l|cups?)$", "", t)
    m = re.fullmatch(r"-?\d+(\.\d+)?", t)
    if m:
        return float(t)
    m = re.fullmatch(r"(-?\d+)/(\d+)", t)
    if m and int(m.group(2)):
        return int(m.group(1)) / int(m.group(2))
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir"); ap.add_argument("--version", default="v3"); ap.add_argument("--unit-id", default="")
    ap.add_argument("--sample", action="store_true", help="relax single-sub-strand-only rules (validate against the 3-sub-strand sample)")
    ap.add_argument("--papers", choices=("both", "essential"), default="both", help="'essential' = one-paper Essential Mathematics set")
    a = ap.parse_args()
    single = a.papers == "essential"
    PAPERS = ("Essential",) if single else ("Core", "Essential")
    res = []

    def ok(c, name, detail="", soft=False):
        res.append(("PASS" if c else ("WARN" if (soft and a.sample) else "FAIL"), name, detail))

    def warn(name, detail=""):
        res.append(("WARN", name, detail))

    def info(name, detail=""):
        res.append(("PASS", name, detail))

    # ---- rule 1: files
    files = {}
    for p in sorted(glob.glob(os.path.join(a.dir, "*.docx"))):
        b = os.path.basename(p); bl = b.lower()
        if b.startswith(("00_", "~$")) or "review" in bl:
            continue
        ess = "essential" in bl or "essbklt" in bl
        core = "core" in bl or "qstnbklt" in bl
        if re.search(r"(teacherguide|tchguide)_core", bl):
            # Core-only guide derived by make_core_guides.py (2026-12-10); not the two-paper guide this checker reads
            info("Core-only teacher guide present (derived file, not checked here)", b); continue
        if "answersheet" in bl or "ans_" in bl or re.search(r"core?ans", bl):
            k = "ess_ans" if ess else "core_ans" if core else None
        elif "tchguide" in bl or "teacherguide" in bl:
            k = "guide"
        elif "buildlog" in bl:
            k = "log"
        elif "qstnbklt" in bl or "essbklt" in bl or "questionbooklet" in bl:
            k = "ess_bk" if ess else "core_bk" if core else None
        else:
            k = None
        if k:
            files.setdefault(k, p)
    label = {"guide": "TeacherGuide", "core_bk": "Core QuestionBooklet", "core_ans": "Core AnswerSheet",
             "ess_bk": "Essential QuestionBooklet", "ess_ans": "Essential AnswerSheet", "log": "BuildLog"}
    need = [k for k in label if not (a.sample and k == "log") and not (single and k.startswith("core"))]
    docs = {}
    for k in need:
        p = files.get(k)
        if p is None:
            ok(False, f"file present: {label[k]}"); continue
        try:
            docs[k] = load(p); ok(True, f"file present and opens: {label[k]}", os.path.basename(p))
        except Exception as e:
            ok(False, f"file opens: {label[k]}", str(e)[:60])
    if not a.sample:
        pat = re.compile(r"^[^_]+_.+_PrePost_(TeacherGuide|Core_QuestionBooklet|Core_AnswerSheet|Essential_QuestionBooklet|Essential_AnswerSheet|BuildLog)_" + re.escape(a.version) + r"\.docx$")
        bad = [os.path.basename(p) for p in files.values() if not pat.match(os.path.basename(p))]
        ok(not bad, "file names follow <Subject>_<Unit>_PrePost_<Part>_%s.docx" % a.version, ", ".join(bad))
    if len(docs) < len(need):
        return report(res)
    if a.sample:
        warn("sample mode", "file-name rule, build log (rule 10) and <=9 M codes skipped")

    gp, gt, gtext = docs["guide"]
    key, kmap, codedefs = parse_guide(gt)
    bks = {}
    for w, k in (("Core", "core_bk"), ("Essential", "ess_bk")):
        if w not in PAPERS:
            continue
        bks[w] = parse_booklet(docs[k][0]) + (docs[k][2],)
    items = {w: bks[w][0] for w in bks}
    btext = {w: bks[w][3] for w in bks}
    mins = {"Core": 35, "Essential": 30}   # r3 #1 (2026-12-14): the test fits one 40-minute lesson
    for w in bks:
        ok(re.search(r"Time:\s*%d\s*minutes" % mins[w], btext[w]) is not None, f"{w} booklet states time {mins[w]} minutes")
        ok(re.search(r"No calculators", btext[w]) is not None, f"{w} booklet states 'No calculators'")

    # ---- rule 2: codes
    ok(len(key) > 0, "answer-key table found in Teacher Guide", f"{len(key)} rows")
    ok(len(kmap) > 0, "question-map table found in Teacher Guide", f"{len(kmap)} rows")
    ok(len(codedefs) > 0, "misconception code table found in Teacher Guide", f"{len(codedefs)} codes")
    for w in bks:
        ok(not bks[w][2], f"{w}: question codes unique", ",".join(bks[w][2]))
        ok(len(items[w]) > 0, f"{w}: booklet questions parsed", str(len(items[w])))
        miss = [c for c in items[w] if c not in key]
        ok(not miss, f"{w}: every booklet code is in the Teacher Guide key", ",".join(miss))
    allb = set().union(*(set(items[w]) for w in items))
    unused = [c for c in key if c not in allb]
    ok(not unused, "every key code appears in at least one booklet", ",".join(unused))
    okp = ("core only", "essential only", "both") + (("",) if single else ())
    bad_paper = [c for c, v in kmap.items() if v["paper"].lower() not in okp]
    bad_paper += [c for c, v in key.items() if v["paper"].lower() not in okp]
    ok(not bad_paper, "Paper values are Core only / Essential only / Both", ",".join(bad_paper))
    ok(set(kmap) == set(key), "question map and answer key list the same codes",
       f"map-only {sorted(set(kmap) - set(key))} key-only {sorted(set(key) - set(kmap))}")
    dis = [c for c in key if c in kmap and key[c]["paper"].lower() != kmap[c]["paper"].lower()]
    ok(not dis, "Paper agrees between map and key", ",".join(dis))
    dis = []
    for c, v in key.items():
        for w in bks:
            if single and not v["paper"]:
                if c not in items[w]: dis.append(f"{c}/{w}")
                continue
            if paper_has(v["paper"], w) != (c in items[w]):
                dis.append(f"{c}/{w}")
    ok(not dis, "Paper column agrees with the booklets", ",".join(dis))

    # ---- rule 3: shared stems
    def norm(it):
        return (it["stem"], tuple(sorted(it["opts"].items())), tuple((k, LEAK.sub("", v)) for k, v in sorted(it["tf"].items())))
    if single:
        info("one-paper set (--papers essential): shared-stem and Core/Essential subset rules skipped", f"{len(items['Essential'])} questions")
    else:
        shared = [c for c, v in key.items() if v["paper"].lower() == "both" and c in items["Core"] and c in items["Essential"]]
        diff = [c for c in shared if norm(items["Core"][c]) != norm(items["Essential"][c])]
        ok(not diff, f"shared (Both) questions identical in both booklets ({len(shared)} shared)", ",".join(diff))
        co = sorted(c for c, v in key.items() if v["paper"].lower() == "core only")
        eo = sorted(c for c, v in key.items() if v["paper"].lower() == "essential only")
        info(f"counts: Core-only {len(co)}, Essential-only {len(eo)}, Both {len(shared)}", f"Core-only {','.join(co)}; Essential-only {','.join(eo)}")
        ok(set(items["Essential"]) <= set(items["Core"]) | set(eo), "Essential codes are a subset of Core codes plus Essential-only codes",
           ",".join(sorted(set(items["Essential"]) - set(items["Core"]) - set(eo))))

    # ---- rule 4/5: per-item key checks
    used_codes = Counter()
    for c, v in key.items():
        for m in CODE_RE.findall(v["why"]):
            used_codes[m] += 1
    for c, v in key.items():
        kt = keytype(v["ans"])
        its = [items[w][c] for w in items if c in items[w]]
        if not its:
            continue
        bt = its[0]["type"]
        ok(kt == bt, f"{c}: key type matches booklet item type", f"key {kt} booklet {bt}")
        if bt == "MC":
            it = its[0]
            ok(list(it["opts"]) == list("ABCD"), f"{c}: exactly 4 options A-D", ",".join(it["opts"]))
            m = re.match(r"^([A-D])", v["ans"])
            cor = m.group(1) if m else None
            ok(cor in it["opts"], f"{c}: key has a correct letter that exists", v["ans"][:20])
            pairs = re.findall(r"\b([A-D])\s*:\s*(.*?)(?=\s+[A-D]\s*:|$)", v["why"])
            letters = [p[0] for p in pairs]
            wrong = [x for x in it["opts"] if x != cor]
            multi = [p[0] for p in pairs if len(CODE_RE.findall(p[1])) != 1]
            miss = [x for x in wrong if x not in letters]
            extra = [x for x in letters if x not in wrong]
            ok(not miss and not multi and not extra and len(letters) == len(set(letters)), f"{c}: each wrong option has exactly one code",
               f"missing {miss} not-one {multi} extra {extra}" if (miss or multi or extra) else "")
            L = {k: len(x) for k, x in it["opts"].items()}
            if cor in L and all(re.search(r"[A-Za-z]{3,}", x) for x in it["opts"].values()):
                top = sorted(L.values())
                if L[cor] == top[-1] and top[-1] > top[-2]:
                    warn(f"{c}: correct option is the longest", str(L))
        elif bt == "TF":
            it = its[0]
            pairs = re.findall(r"\b(" + ROMAN + r")\s*:\s*(.*?)(?=\s+" + ROMAN + r"\s*:|$)", v["why"])
            keyed = re.findall(r"\b(" + ROMAN + r")\s+([TF])\b", v["ans"])
            ok(sorted(k for k, _ in keyed) == sorted(it["tf"]), f"{c}: key has T/F for every line", f"{len(keyed)} of {len(it['tf'])}")
            bad = [p[0] for p in pairs if len(CODE_RE.findall(p[1])) != 1]
            ok(len(pairs) == len(it["tf"]) and not bad, f"{c}: each T/F line carries exactly one code", f"codes for {len(pairs)} of {len(it['tf'])}; not-one {bad}")
        elif bt == "ASN":
            ok(re.match(r"^(Always|Sometimes|Never)\s*$", v["ans"].strip()) is not None, f"{c}: Always/Sometimes/Never key", v["ans"][:20])
            ok(len(CODE_RE.findall(v["why"])) == 1, f"{c}: wrong answers carry one code", v["why"][:40])
    # stems: banned phrasing
    for w in bks:
        txt = " ".join(i["stem"] + " " + " ".join(i["opts"].values()) for i in items[w].values())
        ok(not re.search(r"all of the above|none of the above", txt, re.I), f"{w}: no all/none-of-the-above")
        ns = [c for c, i in items[w].items() if re.search(r"\bNOT\b", i["stem"])]
        ok(not ns, f"{w}: no capital NOT in stems", ",".join(ns))
    undefined = sorted(set(used_codes) - set(codedefs))
    ok(not undefined, "every code used in the key is defined in the code table", ",".join(undefined))
    notused = sorted(set(codedefs) - set(used_codes))
    if notused:
        warn("defined codes never used in the key", ",".join(notused))
    else:
        info("every defined code is used at least once")
    mcodes = {c for c in used_codes if re.fullmatch(r"M[A-Z]?\d+", c)}
    if not a.sample:
        ok(len(mcodes) <= 9, "at most 9 distinct misconception (M) codes", str(len(mcodes)))
    bad = [c for c in codedefs if not (CODE_RE.fullmatch(c))]
    ok(not bad, "code-table codes are M<letter><digit>, M<digit>, calc or SF", ",".join(bad))
    for w in bks:
        its = items[w]
        ty = Counter(i["type"] for i in its.values())
        asn = [c for c, i in its.items() if i["type"] == "ASN"]
        ks = {key[c]["ans"].split()[0] for c in asn if c in key}
        if not asn or "Sometimes" not in ks or not ({"Always", "Never"} & ks):
            warn(f"{w}: Always/Sometimes/Never section with Sometimes and Always|Never keys", str(sorted(ks)))
        else:
            info(f"{w}: Always/Sometimes/Never section has Sometimes and Always|Never keys", ",".join(sorted(ks)))
        ok(any(re.search(r"which working", i["stem"], re.I) for i in its.values()), f"{w}: has a 'Which working' item")
        ok(any(re.search(r"who is right", i["stem"], re.I) for i in its.values()), f"{w}: has a 'Who is right' item")

    # ---- rule 6: written, points
    wr = [c for c, v in key.items() if keytype(v["ans"]) == "W"]
    ok(len(wr) == 1 and re.fullmatch(r"W\d+", wr[0] or "") is not None, "exactly one written item (code W<digit>, key says Written)", ",".join(wr))
    for w in bks:
        ws = [c for c, i in items[w].items() if i["type"] == "W"]
        ok(len(ws) == 1 and ws == wr, f"{w}: exactly one written item in the booklet", ",".join(ws))
    rub = re.search(r"rubric.*", gtext, re.I | re.S)
    pts = [int(m) for m in re.findall(r"^(\d+)\s+points?\s*:", gtext, re.M)]
    ok(bool(rub) and len(pts) == 3 and sum(pts) == 3 and set(pts) == {1}, "written rubric lists 3 points (1+1+1)", str(pts))
    stated = {}
    for w in bks:
        m = re.search(w + r"\s+paper\s*:\s*(\d+)\s*points?\s*\((\d+)\s*circled\)", gtext)
        stated[w] = (int(m.group(1)), int(m.group(2))) if m else None
    for w in bks:
        circ = n_circled(items[w]); tot = circ + 3
        s = stated[w]
        ok(s is not None and s == (tot, circ), f"{w}: Teacher Guide states {tot} points ({circ} circled)", f"guide says {s}")
        ok(circ / tot >= 0.85, f"{w}: circled lines >= 85% of points", f"{100 * circ / tot:.0f}%")
        m = re.search(r"sit the " + w + r" paper\s*:\s*(\d+)\s+lines to circle", gtext)
        ok(m is not None and int(m.group(1)) == circ, f"{w}: 'lines to circle' count in Teacher Guide matches", f"guide {m.group(1) if m else None} actual {circ}")

    # ---- rule 7: letter spread / numeric
    for w in bks:
        letters = []
        hi = lo = nn = 0
        for c, it in items[w].items():
            if it["type"] != "MC" or c not in key:
                continue
            m = re.match(r"^([A-D])", key[c]["ans"])
            if not m:
                continue
            letters.append(m.group(1))
            vals = {k: num_value(x) for k, x in it["opts"].items()}
            if len(vals) == 4 and all(x is not None for x in vals.values()) and len(set(vals.values())) == 4:
                nn += 1; cv = vals[m.group(1)]
                hi += cv == max(vals.values()); lo += cv == min(vals.values())
        cnt = Counter(letters); share = max(cnt.values()) / max(len(letters), 1)
        d = f"{dict(sorted(cnt.items()))} max {100 * share:.0f}%"
        ok(share <= 0.40, f"{w}: no correct letter above 40%", d)
        if 0.35 < share <= 0.40:
            warn(f"{w}: a correct letter above 35%", d)
        if nn >= 3 and (hi == nn or lo == nn):
            warn(f"{w}: numeric items: correct value always the {'largest' if hi == nn else 'smallest'}", f"{nn} items")
        else:
            info(f"{w}: numeric-option items not always largest/smallest", f"{nn} numeric items, largest {hi}, smallest {lo}")

    # ---- rule 8: answer sheets
    for w, k in (("Core", "core_ans"), ("Essential", "ess_ans")):
        if w not in PAPERS:
            continue
        ap_, at, atext = docs[k]
        rows = {}
        for t in at:
            for r in t:
                for i in range(0, len(r) - 1):
                    if re.fullmatch(r"[A-Z]{1,2}\d{1,2}", r[i]) and not re.fullmatch(r"[A-Z]{1,2}\d{1,2}", r[i + 1] or "x"):
                        rows.setdefault(r[i], []).append(r[i + 1])
        it = items[w]
        circ = {c for c, i in it.items() if i["type"] != "W"}
        ok(set(rows) == circ, f"{w} answer sheet: one row per circled item, right codes", f"missing {sorted(circ - set(rows))} extra {sorted(set(rows) - circ)}")
        ok(all(len(v) == 1 for v in rows.values()), f"{w} answer sheet: no code listed twice", ",".join(c for c, v in rows.items() if len(v) > 1))
        wrongfmt = []
        for c, v in rows.items():
            if c not in it:
                continue
            t, s = it[c]["type"], v[0]
            if t == "MC" and not re.fullmatch(r"A\s+B\s+C\s+D", s): wrongfmt.append(c)
            if t == "ASN" and not re.search(r"Always\s+Sometimes\s+Never", s): wrongfmt.append(c)
            if t == "TF" and len(re.findall(r"\bT\s+F\b", s)) != len(it[c]["tf"]): wrongfmt.append(c)
        ok(not wrongfmt, f"{w} answer sheet: response cells fit the item type (and T/F line counts)", ",".join(wrongfmt))
        wc = [c for c, i in it.items() if i["type"] == "W"]
        ok(all(re.search(r"\b" + c + r"\b", atext) for c in wc), f"{w} answer sheet: written item space", ",".join(wc))
        for lab, rx in (("name", r"Name"), ("learner ID (assessment ID; admission number on sheets built before 2026-12-16)", r"Assessment ID|Admission"), ("class", r"Class"), ("PRE box", r"PRE\b"), ("POST box", r"POST\b")):
            ok(re.search(rx, atext) is not None, f"{w} answer sheet: has {lab}")
        m = re.search(r"out of\s+(\d+)", atext)
        ok(m is not None and int(m.group(1)) == n_circled(it) + 3, f"{w} answer sheet: score box out of {n_circled(it) + 3}", f"found {m.group(1) if m else None}")

    # ---- rule 9: notation / language
    for w, k in (("Core", "core_bk"), ("Essential", "ess_bk")):
        if w not in PAPERS:
            continue
        t = btext[w]
        ok(not re.search(r"\bmeters?\b|kilometers?|centimeters?|millimeters?", t, re.I), f"{w}: British 'metre' (no 'meter')")
        opts = [o for i in items[w].values() for o in i["opts"].values()]
        ok(not any(re.search(r"[̲̅̄‾]|\bbar\b|overline", o) for o in opts), f"{w}: no bar notation for recurring decimals in options")
        bad = [c for c, i in items[w].items() if re.search(r"\w\^(?!\(\d+/\d+\))", i["stem"] + " " + " ".join(i["opts"].values()) + " " + " ".join(i["tf"].values()))]
        if bad:
            warn(f"{w}: ASCII caret exponents (use superscripts)", ",".join(bad))
        else:
            info(f"{w}: no ASCII caret exponents")
        bad = [c for c, i in items[w].items() if re.search(r"colour the|color the|red line|blue line|green line|coloured|shaded in (red|blue|green)", i["stem"], re.I)]
        if bad:
            warn(f"{w}: colour-dependent diagram language in stems", ",".join(bad))
        else:
            info(f"{w}: no colour-dependent diagram language")
        sent = [s for s in re.split(r"(?<=[.!?])\s+|\n", t) if re.search(r"calculator", s, re.I) and not re.search(r"No calculators", s)]
        ok(not sent, f"{w}: 'calculator' only in a 'No calculators' sentence", (sent[0][:50] if sent else ""))
        leaks = [c for c, i in items[w].items() if any(LEAK.search(v) and LEAK.sub("", v) != v for v in i["tf"].values())]
        ok(not leaks, f"{w}: no answers printed in the booklet (T/F lines)", ",".join(leaks), soft=True)
    t = gtext
    ok(not re.search(r"\bmeters?\b", t, re.I), "Teacher Guide: British 'metre' (no 'meter')")

    # ---- rule 10: build log
    if not a.sample:
        lp, lt, ltext = docs["log"]
        if not a.unit_id:
            warn("unitId not checked", "pass --unit-id ARES-U-XXXXXXXX")
        else:
            ok(a.unit_id in ltext, "build log carries the unitId", a.unit_id)
            mod = next((f for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "generators", "data", "*_data.js"))
                        if a.unit_id in open(f, encoding="utf-8").read()), None)
            if mod:
                uids = set(re.findall(r"ARES-L-[0-9A-Z]{8}", open(mod, encoding="utf-8").read()))
                logged = set(re.findall(r"ARES-L-[0-9A-Z]{8}", ltext))
                ok(uids <= logged, "build log lists every lessonId of the unit", f"{len(logged & uids)} of {len(uids)} in {os.path.basename(mod)}; missing {sorted(uids - logged)[:3]}")
            else:
                warn("lessonIds not checked", "no module in generators/data carries that unitId")
        low = ltext.lower()
        for n_, alts in (("coverage", ["coverage"]), ("assumption", ["assumption"]), ("invented / sample data", ["invented", "sample data"])):
            ok(any(x in low for x in alts), f"build log mentions '{n_}'")

    # ---- rule 11: lessons column
    empty = [c for c in key if not kmap.get(c, {}).get("lessons", "").strip()]
    ok(not empty, "question map: lessons column non-empty for every code", ",".join(empty))

    # ---- rule 12: teacher guide
    if not single:
        ok(re.search(r"Core[^.]*?\b35\s*min", gtext) is not None, "Teacher Guide: Core timing 35 minutes")
    ok(re.search(r"Essential[^.]*?\b30\s*min", gtext) is not None, "Teacher Guide: Essential timing 30 minutes")
    lev = [t for t in gt if t and t[0] and "level" in " ".join(t[0]).lower()]
    ltxt = " ".join(" ".join(r) for t in lev for r in t)
    ok(bool(lev) and "80%" in ltxt and re.search(r"60\D+79", ltxt) is not None and re.search(r"40\D+59", ltxt) is not None,
       "Teacher Guide: Levels table with 80/60/40 cut-offs")
    ok(re.search(r"\b[35][\s-]*min", gtext) is not None and re.search(r"hand out", gtext, re.I) is not None, "Teacher Guide: settle line (5 minutes; 3 minutes on the two-paper Maths sets since r3 #1)")
    return report(res)


def report(res):
    for s, n, d in res:
        print(f"  {s:4} {n}" + (f"  [{d}]" if d else ""))
    f = sum(1 for r in res if r[0] == "FAIL"); w = sum(1 for r in res if r[0] == "WARN")
    print(f"prepost_check: {f} FAIL, {w} WARN, {sum(1 for r in res if r[0] == 'PASS')} PASS")
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    main()
