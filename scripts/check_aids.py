#!/usr/bin/env python3
"""check_aids.py - checks the authored Teacher_aids (L<n>.aids.json) of one subject / unit against the lesson plan and the deck.

  python3 scripts/check_aids.py SPEC_ROOT [--subject Physics] [--unit SS1.2] [--only L1,L2] [--json OUT.json]

No model call. Per lesson it reports FAIL / WARN lines and exits 1 if any FAIL.

  ANSWER_ON_SHEET   a teacher answer (or a long piece of one) is printed on the student sheet, a cell learners should fill
                    is already filled with an answer, or the sheet has an "Answer(s):" line.            FAIL
  NUMBER            a number on a student sheet is not in the lesson plan or the deck (slides + notes). FAIL
                    a number in the teacher answers is not in either: WARN (it may be worked out, e.g. 20 N from 2 kg).
                    Bare whole numbers 0-10 with no unit are not checked (step numbers, counts like "two").
  MATERIALS         - an aid's kind is not a printed item the lesson plan or the deck names         FAIL
                      (e.g. matching_cards when nothing in the plan is cut, sorted or matched)
                    - the plan or deck states a count (e.g. "12 cards", "a two-column table", "five rows") and the aid
                      has a different count                                                          FAIL
                    - the plan or deck names a printed item (activity card, worksheet, data card ...) and no aid has
                      that kind; it may be copied from the board                                     WARN
  SLIDE             the aid's 'slide' is not the exact title of a slide in the deck spec           FAIL

The checks are text matches, not judgement: every FAIL and WARN line quotes the text it found so a person can decide.
"""
import glob, json, os, re, sys

WORDNUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
           "eleven": 11, "twelve": 12, "fifteen": 15, "sixteen": 16, "twenty": 20}

# kind -> words in the plan/deck that name this kind of printed item
KIND_WORDS = {
    "reference_sheet": r"reference (sheet|card|strip|page)|information (sheet|card)|fact (sheet|card)|one-page reference|summary (sheet|card)|formula (sheet|card|strip)|printed (sheet|page|notes)|handout",
    "blank_task": r"worksheet|task (sheet|card)|activity (sheet|card)|blank (table|frame|template|grid)|template|work ?card|exercise (sheet|card)|question (sheet|card)|handout|printed",
    "observation_sheet": r"record(ing)? (sheet|table|card)|observation (sheet|table|card)|results? (sheet|table)|data (table|sheet)|activity card|record (their|your|the) (results|observations|readings)|table",
    "data_card": r"data card|data sheet|reading card|case card|scenario card|information card|data set|dataset|card(s)? (showing|with|giving) (data|numbers|readings|values)",
    "matching_cards": r"matching|card sort|sorting cards|cards? to (cut|sort|match)|cut[- ]out|sort the cards|sorting activity|match(ing)? (the )?cards",
    "evidence_card": r"evidence (card|sheet)|claim cards?|argument cards?",
    "poster_plan": r"poster|chart paper|flip ?chart|gallery",
    "other_handout": r"handout|printed|photocop|sheet|card",
}
PRINTED_ITEM = re.compile(r"\b((?:activity|data|evidence|reference|task|record(?:ing)?|observation|matching|sorting|scenario|case|information|question|role|word|claim|exit|fact|formula|summary|work)\s+(?:cards?|sheets?)|worksheets?|handouts?)\b", re.I)
_N = r"(\d{1,3}|" + "|".join(WORDNUM) + r")"
COUNTED = re.compile(r"\b" + _N + r"[- ](?:(?:cut-out|matching|sorting|evidence|data|scenario|picture|word|role|case|statement)[- ])?(cards)\b"
                     r"|\b" + _N + r"[- ](column|row)[- ](?:\w+[- ])?(?:table|record|grid|chart)\b"
                     r"|\btable (?:with|of) " + _N + r" (columns|rows)\b", re.I)

NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?(?![\w])")
UNIT_AFTER = re.compile(r"^\s?(%|°|[a-zA-Zµμ²³/]+)")


def norm(t):
    t = t.lower().replace("’", "'").replace("–", "-").replace("—", "-").replace("×", "x")
    return re.sub(r"\s+", " ", re.sub(r"[^\w%.²³° -]+", " ", t)).strip()


def numbers(text):
    """-> list of (value_string, has_unit, context)"""
    out = []
    for m in NUM.finditer(text):
        whole = m.group(1).replace(",", "")
        v = whole + ("." + m.group(2) if m.group(2) else "")
        try:
            v = repr(float(v)).rstrip("0").rstrip(".") if "." in v else str(int(v))
        except ValueError:
            continue
        unit = bool(UNIT_AFTER.match(text[m.end():m.end() + 4]))
        out.append((v, unit, text[max(0, m.start() - 25):m.end() + 15].replace("\n", " ")))
    return out


def all_text(o):
    if isinstance(o, str): return [o]
    if isinstance(o, dict): return [t for v in o.values() for t in all_text(v)]
    if isinstance(o, list): return [t for v in o for t in all_text(v)]
    return [str(o)] if isinstance(o, (int, float)) else []


def student_parts(aid):
    """(where, text, fillable) for everything printed on the student sheet."""
    parts = [("title", aid["title"], False), ("intro", aid["intro"], False)]
    blankish = aid["kind"] in ("blank_task", "observation_sheet", "evidence_card", "poster_plan")
    for si, s in enumerate(aid["sections"]):
        parts += [(f"s{si+1}.heading", s["heading"], False), (f"s{si+1}.text", s["text"], False)]
        for ri, row in enumerate(s["table"]):
            for ci, cell in enumerate(row):
                parts.append((f"s{si+1}.table[{ri}][{ci}]", cell, blankish and ri > 0 and ci > 0))
        for ci, c in enumerate(s["cards"]):
            parts.append((f"s{si+1}.card{ci+1}", c, False))
    return parts


def answer_fragments(ans):
    """Pieces of a teacher answer worth looking for on the sheet: the whole line, and what follows ':' or '=' or ';'."""
    frags = {norm(ans)}
    for piece in re.split(r"[;:=]|\. ", ans):
        p = norm(piece)
        if p: frags.add(p)
    return [f for f in frags if f]


def check_lesson(spec, aids, lesson, unit_data):
    res = []
    add = lambda lvl, code, msg: res.append({"level": lvl, "check": code, "msg": msg})
    plan_text = "\n".join(all_text(lesson))
    deck_text = "\n".join(all_text({k: spec.get(k) for k in ("before_class", "glance", "slides", "safety", "summary")}))
    src_nums = {v for v, _, _ in numbers(plan_text + "\n" + deck_text)}
    src_lower = (plan_text + "\n" + deck_text).lower()
    titles = {s["title"] for s in spec["slides"]}

    for ai, aid in enumerate(aids["aids"], 1):
        tag = f"aid {ai} {aid['kind']} '{aid['title']}'"
        parts = student_parts(aid)
        sheet = norm(" \n ".join(t for _, t, _ in parts))
        # SLIDE
        if aid["slide"] not in titles:
            add("FAIL", "SLIDE", f"{tag}: slide '{aid['slide']}' is not a slide title in the deck")
        # ANSWER_ON_SHEET
        if re.search(r"\banswers?\s*:", " ".join(t for _, t, _ in parts), re.I):
            add("FAIL", "ANSWER_ON_SHEET", f"{tag}: the student sheet has an 'Answer:' line")
        for k, ans in enumerate(aid["answers"], 1):
            for f in answer_fragments(ans):
                if len(f) >= 25 and f in sheet:
                    add("FAIL", "ANSWER_ON_SHEET", f"{tag}: answer {k} text is on the student sheet: '{f[:90]}'")
                    break
            for where, cell, fillable in parts:
                c = norm(cell)
                if not (fillable and c): continue
                fr = answer_fragments(ans)
                if c in fr:
                    add("FAIL", "ANSWER_ON_SHEET", f"{tag}: {where} '{cell}' is filled in and is answer {k} ('{ans[:80]}')")
                elif len(c) >= 8 and any(re.search(r"(^|\W)" + re.escape(c) + r"($|\W)", f) for f in fr):
                    add("WARN", "ANSWER_ON_SHEET", f"{tag}: {where} '{cell}' is filled in and appears in answer {k} ('{ans[:80]}'); given data or answer?")
        # NUMBER
        for where, t, _ in parts:
            for v, unit, ctx in numbers(t):
                if v in src_nums or (not unit and v.isdigit() and int(v) <= 10): continue
                add("FAIL", "NUMBER", f"{tag}: {where}: {v} not in the lesson plan or deck: '...{ctx}...'")
        for k, ans in enumerate(aid["answers"], 1):
            for v, unit, ctx in numbers(ans):
                if v in src_nums or (not unit and v.isdigit() and int(v) <= 10): continue
                add("WARN", "NUMBER", f"{tag}: answer {k}: {v} not in the lesson plan or deck (worked out?): '...{ctx}...'")
        # MATERIALS: kind named in plan/deck?
        if not re.search(KIND_WORDS[aid["kind"]], src_lower):
            add("FAIL", "MATERIALS", f"{tag}: the lesson plan and deck name no printed item of this kind")
        # MATERIALS: stated counts near the aid's own words
        ncards = sum(len(s["cards"]) for s in aid["sections"])
        tables = [s["table"] for s in aid["sections"] if s["table"]]
        title_words = [w for w in norm(aid["title"]).split() if len(w) > 3]
        for m in COUNTED.finditer(plan_text + "\n" + deck_text):
            ctx = (plan_text + "\n" + deck_text)[max(0, m.start() - 80):m.end() + 40]
            if not any(w in ctx.lower() for w in title_words): continue     # count is about another item
            g = [x for x in m.groups() if x]
            n = g[0].lower(); n = WORDNUM.get(n, None) if not n.isdigit() else int(n)
            what = g[1].lower()
            if what.startswith("card") and ncards and n != ncards:
                add("FAIL", "MATERIALS", f"{tag}: plan/deck says {n} cards, the aid has {ncards}: '...{ctx.strip()[:140]}...'")
            if what.startswith("column") and tables and all(len(t[0]) != n for t in tables):
                add("FAIL", "MATERIALS", f"{tag}: plan/deck says {n} columns, the aid's tables have {[len(t[0]) for t in tables]}: '...{ctx.strip()[:140]}...'")
            if what.startswith("row") and tables and all(len(t) - 1 != n and len(t) != n for t in tables):
                add("FAIL", "MATERIALS", f"{tag}: plan/deck says {n} rows, the aid's tables have {[len(t) - 1 for t in tables]} (+ header): '...{ctx.strip()[:140]}...'")
    # MATERIALS: printed items named in the plan with no aid of a fitting kind
    kinds = {a["kind"] for a in aids["aids"]}
    named = sorted({m.group(1).lower() for m in PRINTED_ITEM.finditer(plan_text)})
    for item in named:
        fits = [k for k, pat in KIND_WORDS.items() if k != "other_handout" and re.search(pat, item)]
        if fits and not (kinds & set(fits)) and "other_handout" not in kinds:
            add("WARN", "MATERIALS", f"lesson plan names '{item}' and no aid is a {'/'.join(fits)}")
    if not aids["aids"]:
        add("WARN" if named else "INFO", "MATERIALS", f"no aids; reason given: '{aids.get('no_aid_reason', '')[:120]}'" + (f"; plan names {named}" if named else ""))
    return res


def main():
    a = sys.argv[1:]
    spec_root = os.path.abspath(a[0])
    subject = a[a.index("--subject") + 1] if "--subject" in a else None
    unit = a[a.index("--unit") + 1] if "--unit" in a else None
    only = a[a.index("--only") + 1].split(",") if "--only" in a else None
    jout = a[a.index("--json") + 1] if "--json" in a else None
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import stamp_ids
    report, nfail, nwarn, nles = [], 0, 0, 0
    for ap in sorted(glob.glob(os.path.join(spec_root, "*", "*", "L*.aids.json")), key=lambda p: (p.split(os.sep)[-3:-1], int(re.search(r"L(\d+)", os.path.basename(p)).group(1)))):
        subj, sub, fn = ap.split(os.sep)[-3:]
        n = int(re.match(r"L(\d+)", fn).group(1))
        if subject and subj != subject: continue
        if unit and not (sub == unit or sub.startswith(unit + "_")): continue
        if only and f"L{n}" not in only: continue
        spec = json.load(open(ap.replace(".aids.json", ".spec.json"))); aids = json.load(open(ap))
        dp = stamp_ids.data_for("Mathematics" if subj in ("Maths", "Mathematics") else subj, sub)
        d = json.load(open(dp)); lesson = next(l for l in d["LESSONS"] if l["number"] == n)
        res = check_lesson(spec, aids, lesson, d)
        nles += 1
        f = sum(r["level"] == "FAIL" for r in res); w = sum(r["level"] == "WARN" for r in res); nfail += f; nwarn += w
        print(f"{'FAIL' if f else 'PASS'} {subj}/{sub} L{n}: {len(aids['aids'])} aid(s) {[x['kind'] for x in aids['aids']]}  FAIL={f} WARN={w}")
        for r in res:
            if r["level"] != "INFO" or True: print(f"   {r['level']:4} {r['check']:15} {r['msg']}")
        report.append({"subject": subj, "unit": sub, "lesson": n, "aids": len(aids["aids"]), "results": res})
    print(f"SUMMARY: {nles} lesson(s), {sum(1 for r in report if not any(x['level']=='FAIL' for x in r['results']))} without FAIL; FAIL lines {nfail}, WARN lines {nwarn}")
    if jout: json.dump(report, open(jout, "w"), indent=1, ensure_ascii=False)
    if not nles: sys.exit("no aids.json matched")
    sys.exit(1 if nfail else 0)


if __name__ == "__main__":
    main()
