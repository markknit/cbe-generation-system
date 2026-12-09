#!/usr/bin/env python3
"""make_aids.py - teacher aids for a deck (System-A style): printable handouts, cards and sheets the slide notes refer to,
plus a Word teacher-notes document and a PDF of the reference figures.

  python3 scripts/make_aids.py SPEC_ROOT DECK_ROOT [--only L7,..] [--model gpt-6.2-sol] [--force]

Per lesson one authoring call (OpenAI engine, same as the deck): it reads the lesson plan and the finished deck spec (slides,
notes) and returns ONLY the aids this lesson needs: reference sheet, blank task / record table, observation sheet, data card,
matching cards, evidence card, poster plan, with a teacher answer key. Rendering is code (generators/presentations/build_aids.js):
the model writes content, never layout. Output beside the deck: <deck>_aids/. Aid JSON is kept in the spec folder (L<n>.aids.json).
Teacher notes and the reference-figure PDF need no model call.
"""
import glob, json, os, re, subprocess, sys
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

SYSTEM = """You write the printed teacher aids that go with ONE classroom science deck (Kenya Grade 10 CBE, many schools have only a blackboard, paper and a photocopier or hand-copied sheets).
You are given the lesson plan (authoritative for content) and the finished deck: every slide with its student task and teacher notes.
Make ONLY the aids this lesson genuinely needs, as the slide notes already imply: any printed or copied item the notes mention (a Food Card, a one-page reference, a record table, a data card, cards to cut and sort, an evidence card, a poster plan). If the notes need none, return an empty list and say why. Usually 1-4 aids. Do not pad.
Kinds: reference_sheet (labelled information learners consult after predicting); blank_task (blank frames and tables learners fill in); observation_sheet (a record table for a practical or demonstration); data_card (numbers or readings learners use, sized to copy by hand); matching_cards (items to cut out and match, one per card in cards[], matching sets balanced); evidence_card (the evidence learners cite, two-sided allowed: put the sides in separate sections); poster_plan (a layout learners follow to make a group poster or model); other_handout.
Rules:
- 'slide' is the exact title of the deck slide where the aid is used. The aid must agree with the notes (same names, same numbers) and with the lesson plan. Never invent data, measurements or results: use only what the lesson plan and the notes give; if a number is not given, leave the cell blank for learners to fill.
- Student sheets must NOT contain answers or the finished result of a task students must work out. Put every answer in 'answers' (teacher only), one short line each, in order.
- Keep text plain and short, Grade 10 reading level, one idea per line. No images. In a table, the FIRST row is the header row; use "" for cells learners fill in. Tables at most 5 columns and 10 rows. For writing space use lines (a count, 0 if none).
- The aid is for PHOTOCOPYING or hand-copying: no colour needed, no fine detail.
- Do not write quiz questions or checks for understanding."""


def build_user(data_path, lesson_no, spec):
    d = json.load(open(data_path))
    lesson = next(l for l in d["LESSONS"] if l["number"] == lesson_no)
    slides = [{"title": s["title"], "phase": s["phase"], "task": s.get("subtitle", ""), "blocks": [{"type": b["type"], "text": b.get("text", ""), "items": b.get("items", []), "rows": b.get("rows", [])} for b in s["blocks"]], "notes": s["notes"]} for s in spec["slides"]]
    return "LESSON PLAN\n" + json.dumps(lesson, ensure_ascii=False) + "\n\nDECK\n" + json.dumps({"before_class": spec["before_class"], "materials": spec["glance"]["materials"], "slides": slides}, ensure_ascii=False)


def main():
    a = sys.argv[1:]
    spec_root, deck_root = os.path.abspath(a[0]), os.path.abspath(a[1])
    only = a[a.index("--only") + 1].split(",") if "--only" in a else None
    model = a[a.index("--model") + 1] if "--model" in a else "gpt-6.2-sol"
    force = "--force" in a
    total = 0.0
    for sp in sorted(glob.glob(os.path.join(spec_root, "*", "*", "L*.spec.json"))):
        subj, sub, fn = sp.split(os.sep)[-3:]
        n = int(re.match(r"L(\d+)", fn).group(1))
        if only and f"L{n}" not in only: continue
        spec = json.load(open(sp)); ap = sp.replace(".spec.json", ".aids.json")
        import stamp_ids
        dp = stamp_ids.data_for("Mathematics" if subj in ("Maths", "Mathematics") else subj, sub)  # by subject, not glob order (Core Maths shares folder names)
        uid, lid = stamp_ids.ids_for(dp, n)
        if force or not os.path.exists(ap):
            body = oe.responses_body(model, SYSTEM, build_user(dp, n, spec), SCHEMA, "aids", effort="high", max_output_tokens=60000)
            out, u = oe.parse_response(oe.create_response(body))
            c = oe.cost(u); total += c
            json.dump({"unitId": uid, "lessonId": lid, **out}, open(ap, "w"), indent=1, ensure_ascii=False)
            print(f"L{n}: {len(out['aids'])} aid(s) ~${c:.2f}  {[x['kind'] for x in out['aids']]} {out['no_aid_reason'][:80]}")
        decks = glob.glob(os.path.join(deck_root, subj, sub, f"*_L{n}_*.pptx"))
        deck = decks[0]; base = deck[:-5] + "_aids"
        os.makedirs(base, exist_ok=True)
        for old in os.listdir(base):   # files of an earlier authoring (other titles) must not sit beside the new ones
            if os.path.isfile(os.path.join(base, old)): os.remove(os.path.join(base, old))
        r = subprocess.run(["node", os.path.join(ROOT, "generators/presentations/build_aids.js"), dp, str(n), sp, ap, base], cwd=ROOT, capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip()[-400:])
        # reference figures: the figure/diagram slides of the deck as a PDF (hidden slides are skipped by the export)
        subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "ref_figures.py"), deck, sp, os.path.join(base, "ReferenceFigures.pdf")], cwd=ROOT)
    print(f"aids authoring total ~${total:.2f}")


if __name__ == "__main__":
    main()
