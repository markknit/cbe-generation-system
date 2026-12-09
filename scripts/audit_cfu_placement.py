#!/usr/bin/env python3
"""audit_cfu_placement.py - independent check that every CFU sits where P1's `when` puts it (presentations branch).

For each CFU slide pair in a deck spec, a reviewer model (claude-sonnet-5-5, one small call per CFU, ~$0.02) is shown the lesson's
slide sequence with minute marks and P1's `when` / `nextActivity` / big idea, plus the CFU design rules, and answers
ok / misplaced with the slide it should follow. The verdict is advisory; misplaced ones are fixed by a repair round or reported to P1.

  python3 scripts/audit_cfu_placement.py --data DATA.json --out-tag TAG [--lessons 1-10] [--json OUT.json]
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import generate_deck as gd  # noqa: E402
import cfu_data  # noqa: E402

MODEL = "claude-sonnet-5-5"
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["verdict", "follows_slide", "reason"],
          "properties": {"verdict": {"type": "string", "enum": ["ok", "misplaced"]},
                         "follows_slide": {"type": "string", "description": "exact title of the slide the CFU should come right after (the slide that finishes the activity named in `when`)"},
                         "reason": {"type": "string"}}}
SYSTEM = """You audit where ONE check for understanding (CFU) sits in a classroom slide deck. The lesson-plan team wrote, for the CFU, WHEN it goes (the activity it follows and the activity it must come before). The deck author placed the CFU as a pair of slides.
Judge only the placement. Answer "ok" when the CFU comes right after the slide(s) that finish the activity named in `when` and before the slide(s) for `next_activity`, allowing for the deck splitting an activity over several slides (the CFU belongs after the LAST slide of that activity, and before the first slide of the next one).
Answer "misplaced" when: it comes before the named activity is finished; it is separated from it by other activities; it comes after the next activity has started; it follows a prediction, partner talk, Driving Question Board notes or votes, or written work the teacher collects and scores (Claim-Evidence-Reasoning), which are never CFU points; or it is within 15 minutes of another CFU. When misplaced, give the exact title of the slide it should follow.
Be strict about order, lenient about wording: the deck's slide titles are not the lesson plan's words. Keep the reason to two sentences."""


def lessons(spec, n):
    out = set()
    for part in spec.split(","):
        if "-" in part:
            x, y = part.split("-"); out |= set(range(int(x), int(y) + 1))
        elif part:
            out.add(int(part))
    return sorted(v for v in out if 1 <= v <= n) or list(range(1, n + 1))


def brief(sl):
    t = (sl.get("subtitle") or "").strip()
    for b in sl.get("blocks", []):
        if b.get("type") in ("text", "bullets", "numbered", "tiles", "columns") and len(t) < 160:
            t += " " + " / ".join([b.get("text", "")] + [str(x) for x in b.get("items", [])])[:140]
    return t.strip()[:200]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out-tag", required=True)
    ap.add_argument("--lessons", default="")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    import anthropic
    gd.load_env()
    client = anthropic.Anthropic()
    data_path = os.path.abspath(a.data)
    data = json.load(open(data_path, encoding="utf8"))
    meta = data["META"]
    sub = os.path.basename(os.path.dirname(data_path))
    spec_dir = os.path.join(ROOT, gd.CFG["spec_root"] + "_" + a.out_tag, meta["subject"], sub)
    results, total = [], 0.0
    for n in lessons(a.lessons, len(data["LESSONS"])):
        sp = os.path.join(spec_dir, f"L{n}.spec.json")
        if not os.path.exists(sp):
            continue
        spec = json.load(open(sp, encoding="utf8"))
        cfus = {c["id"]: c for c in cfu_data.cfus_for(gd.lesson_id(data_path, n))}
        at = spec["unit_map_minutes"] + spec["goals_minutes"] + (spec["safety"]["minutes"] if spec["safety"]["rules"] else 0)
        seq, stops = [], []
        for sl in spec["slides"]:
            cf = (sl.get("cfu") or {})
            if cf.get("part") == 1:
                stops.append((len(seq), cf["id"], at))
            if not cf:
                seq.append({"minute": at, "phase": sl["phase"], "title": sl["title"], "does": brief(sl)})
            elif cf.get("part") == 1:
                seq.append({"minute": at, "phase": sl["phase"], "title": f"[CFU {cf['id']}] Check for understanding + Why did you choose that?", "does": ""})
            at += sl["minutes"]
        for pos, cid, minute in stops:
            c = cfus[cid]
            other = [f"{x[1]} at minute {x[2]}" for x in stops if x[1] != cid]
            user = json.dumps({"lesson": f"Lesson {n}: {data['LESSONS'][n - 1]['title']}", "cfu": {"id": cid, "when": c["when"], "next_activity": c["nextActivity"], "big_idea": c["bigIdea"], "question": c["question"]},
                               "other_cfus_in_this_lesson": other, "deck_slides_in_order": seq}, ensure_ascii=False, indent=1)
            params = gd.call_params(MODEL, SYSTEM, user, SCHEMA, max_tokens=4000, effort="medium")
            with client.messages.stream(**params) as st:
                msg = st.get_final_message()
            u = gd.usage_dict(msg.usage); total += gd.cost(u)
            r = json.loads(next(x.text for x in msg.content if x.type == "text"))
            r.update(lesson=n, cfu=cid, code=c["code"], minute=minute)
            results.append(r)
            print(f"L{n} {cid} {c['code']} @min {minute}: {r['verdict'].upper()}" + ("" if r["verdict"] == "ok" else f" -> after '{r['follows_slide']}': {r['reason']}"), flush=True)
    print(f"audit cost ~${total:.2f}; misplaced: {[f'L{r['lesson']} {r['cfu']}' for r in results if r['verdict'] != 'ok'] or 'none'}")
    if a.json:
        json.dump(results, open(a.json, "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
