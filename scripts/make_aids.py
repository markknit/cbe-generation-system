#!/usr/bin/env python3
"""make_aids.py - teacher aids for a deck (System-A style): printable handouts, cards and sheets the slide notes refer to,
plus a Word teacher-notes document and a PDF of the reference figures.

  python3 scripts/make_aids.py SPEC_ROOT DECK_ROOT [--subject Physics] [--unit SS1.2] [--only L7,..] [--model gpt-6.2-sol]
                                [--force] [--missing-only] [--jobs N] [--usage-log PATH]

--subject / --unit limit the run to one subject folder / one sub-strand folder (exact folder name, or its "SSx.y" prefix).
Lessons outside the filter are not touched at all (no model call, no re-render), so existing aids elsewhere stay byte-identical.
Every model call appends one JSON line (real token usage from the API response, response id, estimated cost) to the usage
log (default logs/aids/usage_<UTC time>.jsonl).

Per lesson one authoring call (OpenAI engine, same as the deck): it reads the lesson plan and the finished deck spec (slides,
notes) and returns ONLY the aids this lesson needs: reference sheet, blank task / record table, observation sheet, data card,
matching cards, evidence card, poster plan, with a teacher answer key. Rendering is code (generators/presentations/build_aids.js):
the model writes content, never layout. Output beside the deck: <deck>_aids/. Aid JSON is kept in the spec folder (L<n>.aids.json).
Teacher notes and the reference-figure PDF need no model call.

--missing-only: only lessons with no L<n>.aids.json yet (others are not re-rendered either, so their Teacher_aids stay byte-identical).
--jobs N: N lessons at a time (threads; each lesson is one model call plus local rendering).
Essential Mathematics and General Science: P1 wrote unit StudentMaterials (Word, one section per lesson code such as IX3 or CL5). The
sections the lesson plan names are given to the model as the student sheets to reuse (P0 brief 20261213T002501Z, decision 1).
"""
import glob, json, os, re, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import openai_engine as oe

SECTION = {"type": "object", "additionalProperties": False, "required": ["heading", "text", "table", "cards", "lines"],
           "properties": {"heading": {"type": "string"}, "text": {"type": "string"},
                          "table": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
                          "cards": {"type": "array", "items": {"type": "string"}}, "lines": {"type": "integer"}}}
AID = {"type": "object", "additionalProperties": False, "required": ["kind", "title", "slide", "intro", "sections", "answers"],
       "properties": {"kind": {"type": "string", "enum": ["reference_sheet", "blank_task", "observation_sheet", "data_card", "matching_cards", "evidence_card", "poster_plan", "other_handout"]},
                      "title": {"type": "string"}, "slide": {"type": "string"}, "intro": {"type": "string"},
                      "sections": {"type": "array", "items": SECTION}, "answers": {"type": "array", "items": {"type": "string"}}}}
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["aids", "no_aid_reason"],
          "properties": {"aids": {"type": "array", "items": AID}, "no_aid_reason": {"type": "string"}}}

SYSTEM_TMPL = """You write the printed teacher aids that go with ONE classroom {subject} deck (Kenya Grade 10 CBE, many schools have only a blackboard, paper and a photocopier or hand-copied sheets).
You are given the lesson plan (authoritative for content) and the finished deck: every slide with its student task and teacher notes.
Make ONLY the aids this lesson genuinely needs, as the slide notes already imply: any printed or copied item the notes mention (a Food Card, a one-page reference, a record table, a data card, cards to cut and sort, an evidence card, a poster plan). If the notes need none, return an empty list and say why. Usually 1-4 aids. Do not pad.
Kinds: reference_sheet (labelled information learners consult after predicting); blank_task (blank frames and tables learners fill in); observation_sheet (a record table for a practical or demonstration); data_card (numbers or readings learners use, sized to copy by hand); matching_cards (items to cut out and match, one per card in cards[], matching sets balanced); evidence_card (the evidence learners cite, two-sided allowed: put the sides in separate sections); poster_plan (a layout learners follow to make a group poster or model); other_handout.
Rules:
- 'slide' is the exact title of the deck slide where the aid is used. The aid must agree with the notes (same names, same numbers) and with the lesson plan. Never invent data, measurements or results: use only what the lesson plan and the notes give; if a number is not given, leave the cell blank for learners to fill.
- Student sheets must NOT contain answers or the finished result of a task students must work out. Put every answer in 'answers' (teacher only), one short line each, in order.
- Keep text plain and short, Grade 10 reading level, one idea per line. No images. In a table, the FIRST row is the header row; use "" for cells learners fill in. Tables at most 5 columns and 10 rows. For writing space use lines (a count, 0 if none).
- The aid is for PHOTOCOPYING or hand-copying: no colour needed, no fine detail.
- Do not write quiz questions or checks for understanding."""

SUBJECT_NAME = {"Maths": "Mathematics", "Mathematics": "Mathematics", "Essential_Mathematics": "Essential Mathematics",
                "Core_Mathematics": "Mathematics", "General_Science": "General Science"}
STUDENT_MATERIALS_SUBJECTS = {"Essential Mathematics", "General Science"}
STUDENT_MATERIALS_RULE = """
P1 STUDENT MATERIALS: the input also has STUDENT MATERIALS, the student sheets already written for this lesson's unit (the sections this lesson plan names). Reuse them: where a sheet the notes need is already there, make the aid FROM it (same title, same wording, same numbers and table layout) instead of writing a new one; only add an aid the notes need that the student materials do not cover. Answers stay off the student sheet, as above."""


def student_materials(data_path, lesson):
    """The StudentMaterials sections this lesson names: [{code, heading, text}] (empty if the unit has no StudentMaterials file)."""
    fs = sorted(glob.glob(os.path.join(os.path.dirname(data_path), "*_StudentMaterials.docx")))
    if not fs: return []
    import docx
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    doc = docx.Document(fs[0]); secs, cur = [], None
    for el in doc.element.body.iterchildren():
        tag = el.tag.rsplit("}", 1)[-1]
        if tag == "p":
            p = Paragraph(el, doc)
            if p.style.name == "Heading 1":
                cur = {"heading": p.text.strip(), "lines": []}; secs.append(cur); continue
            if cur is not None and p.text.strip(): cur["lines"].append(p.text.strip())
        elif tag == "tbl" and cur is not None:
            for row in Table(el, doc).rows:
                cells = []
                for c in row.cells:
                    if not cells or cells[-1] != c.text.strip(): cells.append(c.text.strip())
                cur["lines"].append(" | ".join(cells))
    codes = set(re.findall(r"\b[A-Z]{1,4}\d{1,2}\b", json.dumps(lesson, ensure_ascii=False)))
    out = []
    for sct in secs:
        m = re.match(r"([A-Z]{1,4}\d{1,2})\b", sct["heading"])
        if m and m.group(1) in codes:
            out.append({"code": m.group(1), "heading": sct["heading"], "text": "\n".join(sct["lines"])})
    return out


def system_for(subj):
    """The prompt names the deck's real subject (it used to say 'science deck' for Maths too)."""
    name = SUBJECT_NAME.get(subj, subj.replace("_", " "))
    return SYSTEM_TMPL.format(subject=name) + (STUDENT_MATERIALS_RULE if name in STUDENT_MATERIALS_SUBJECTS else "")


def unit_matches(sub, unit):
    return unit is None or sub == unit or sub.startswith(unit + "_")


def build_user(data_path, lesson_no, spec):
    d = json.load(open(data_path))
    lesson = next(l for l in d["LESSONS"] if l["number"] == lesson_no)
    slides = [{"title": s["title"], "phase": s["phase"], "task": s.get("subtitle", ""), "blocks": [{"type": b["type"], "text": b.get("text", ""), "items": b.get("items", []), "rows": b.get("rows", [])} for b in s["blocks"]], "notes": s["notes"]} for s in spec["slides"]]
    out = "LESSON PLAN\n" + json.dumps(lesson, ensure_ascii=False) + "\n\nDECK\n" + json.dumps({"before_class": spec["before_class"], "materials": spec["glance"]["materials"], "slides": slides}, ensure_ascii=False)
    if d["META"].get("subject") in STUDENT_MATERIALS_SUBJECTS:
        sm = student_materials(data_path, lesson)
        if sm: out += "\n\nSTUDENT MATERIALS (P1, for this lesson)\n" + json.dumps(sm, ensure_ascii=False)
    return out


_LOG_LOCK = threading.Lock()


def do_lesson(sp, subj, sub, n, deck_root, model, force, usage_log):
    """Author (if needed) and render one lesson's aids. Returns (cost, printed text)."""
    import stamp_ids
    msg, c = [], 0.0
    spec = json.load(open(sp)); ap = sp.replace(".spec.json", ".aids.json")
    dp = stamp_ids.data_for(subj, sub)  # by subject + folder, not glob order (Core/Essential Maths share folder names)
    uid, lid = stamp_ids.ids_for(dp, n)
    if force or not os.path.exists(ap):
        body = oe.responses_body(model, system_for(subj), build_user(dp, n, spec), SCHEMA, "aids", effort="high", max_output_tokens=60000)
        t0 = time.time(); resp = oe.create_response(body)
        out, u = oe.parse_response(resp)
        c = oe.cost(u)
        with _LOG_LOCK:
            os.makedirs(os.path.dirname(usage_log), exist_ok=True)
            with open(usage_log, "a") as f:
                f.write(json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "subject": subj, "unit": sub,
                                    "lesson": n, "lessonId": lid, "model": resp.get("model", model), "response_id": resp.get("id"),
                                    "seconds": round(time.time() - t0, 1), **u, "est_cost_usd": round(c, 4),
                                    "price_per_mtok": oe.PRICE, "aids": len(out["aids"])}) + "\n")
        json.dump({"unitId": uid, "lessonId": lid, **out}, open(ap, "w"), indent=1, ensure_ascii=False)
        msg.append(f"{subj}/{sub} L{n}: {len(out['aids'])} aid(s) ~${c:.2f}  {[x['kind'] for x in out['aids']]} {out['no_aid_reason'][:80]}")
    decks = glob.glob(os.path.join(deck_root, subj, sub, f"*_L{n}_*.pptx"))
    deck = decks[0]; base = deck[:-5] + "_aids"
    os.makedirs(base, exist_ok=True)
    for old in os.listdir(base):   # files of an earlier authoring (other titles) must not sit beside the new ones
        if os.path.isfile(os.path.join(base, old)): os.remove(os.path.join(base, old))
    r = subprocess.run(["node", os.path.join(ROOT, "generators/presentations/build_aids.js"), dp, str(n), sp, ap, base], cwd=ROOT, capture_output=True, text=True)
    msg.append(r.stdout.strip() or r.stderr.strip()[-400:])
    # reference figures: the figure/diagram slides of the deck as a PDF (hidden slides are skipped by the export)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "ref_figures.py"), deck, sp, os.path.join(base, "ReferenceFigures.pdf")], cwd=ROOT, capture_output=True, text=True)
    msg.append((r.stdout + r.stderr).strip())
    return c, "\n".join(m for m in msg if m)


def main():
    a = sys.argv[1:]
    spec_root, deck_root = os.path.abspath(a[0]), os.path.abspath(a[1])
    only = a[a.index("--only") + 1].split(",") if "--only" in a else None
    model = a[a.index("--model") + 1] if "--model" in a else "gpt-6.2-sol"
    force = "--force" in a
    missing_only = "--missing-only" in a
    jobs = int(a[a.index("--jobs") + 1]) if "--jobs" in a else 1
    subject = a[a.index("--subject") + 1] if "--subject" in a else None
    unit = a[a.index("--unit") + 1] if "--unit" in a else None
    usage_log = a[a.index("--usage-log") + 1] if "--usage-log" in a else os.path.join(
        ROOT, "logs", "aids", time.strftime("usage_%Y%m%dT%H%M%SZ.jsonl", time.gmtime()))
    todo = []
    for sp in sorted(glob.glob(os.path.join(spec_root, "*", "*", "L*.spec.json"))):
        subj, sub, fn = sp.split(os.sep)[-3:]
        n = int(re.match(r"L(\d+)", fn).group(1))
        if subject and subj != subject: continue
        if not unit_matches(sub, unit): continue
        if only and f"L{n}" not in only: continue
        if missing_only and os.path.exists(sp.replace(".spec.json", ".aids.json")): continue
        todo.append((sp, subj, sub, n))
    if (subject or unit) and not todo and not missing_only:
        sys.exit(f"no lesson matched --subject {subject} --unit {unit}")
    total, fails = 0.0, []

    def one(t):
        try:
            return t, do_lesson(t[0], t[1], t[2], t[3], deck_root, model, force, usage_log), None
        except Exception as e:   # one failed lesson must not stop the others; it is listed at the end
            return t, (0.0, ""), f"{type(e).__name__}: {e}"
    with ThreadPoolExecutor(max_workers=max(1, jobs)) as ex:
        for t, (c, text), err in ex.map(one, todo):
            total += c
            print(text if not err else f"FAILED {t[1]}/{t[2]} L{t[3]}: {err}", flush=True)
            if err: fails.append(f"{t[1]}/{t[2]} L{t[3]}: {err}")
    print(f"{len(todo)} lesson(s); aids authoring total ~${total:.2f}" + (f"  (usage log {usage_log})" if total else ""))
    for f in fails: print("FAILED " + f)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
