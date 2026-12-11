"""Checks for understanding (CFUs) drafted by P1, read straight from the draft files (coordination issue 25: no lesson-data field yet).

Source: data/cfu_pilot_2026-12-06/substrands/<module>.json, joined to a lesson by `lessonId` (never by lesson number).
The model only decides WHERE each CFU goes; the question, options, answer and notes come from the file, word for word.
Presentations branch only. Every CFU is a draft (`drafted_v2`), none is teacher-checked."""
import csv
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "data", "cfu_pilot_2026-12-06", "substrands")
PLAN = os.path.join(ROOT, "data", "p1_to_p2_2026-12-07", "CFU_PLACEMENT_PLAN_2026-12-09.csv")
_INDEX = None
_PLAN = None


def _plan():
    """P1 placement plan (2026-12-09, replaced 0d0818c8): one row per CFU, BUILD (= the "cfus" list of the CFU file) or RESERVE (the "reserveCfus" list: never built), keyed by lessonId + order in lesson."""
    global _PLAN
    if _PLAN is None:
        _PLAN = {}
        for r in csv.DictReader(open(PLAN, encoding="utf8")):
            if r["deckStatus"] == "BUILD" and r["cfuOrderInLesson"]:   # RESERVE rows have no order: they are in the file's reserveCfus list, never read here
                _PLAN[(r["lessonId"], int(r["cfuOrderInLesson"]))] = r
    return _PLAN


def _index():
    global _INDEX
    if _INDEX is None:
        _INDEX = {}
        for p in sorted(glob.glob(os.path.join(DIR, "*.json"))):
            j = json.load(open(p, encoding="utf8"))
            for c in j.get("cfus", []):
                c = dict(c, module=j["module"], status=j.get("status", ""))
                _INDEX.setdefault(c["lessonId"], []).append(c)
        for lid, lst in _INDEX.items():
            for i, c in enumerate(lst):
                c["id"] = f"C{i + 1}"
                row = _plan().get((lid, i + 1))
                if row is None:   # a CFU the plan does not list is not built
                    c["deck_status"], c["hold_reason"] = "HOLD", "not in P1's placement plan"
                else:
                    if row["code"] != c["code"]:
                        raise ValueError(f"placement plan and CFU file disagree for {lid} #{i + 1}: {row['code']} vs {c['code']}")
                    c["deck_status"], c["hold_reason"] = row["deckStatus"], row["reason"]
    return _INDEX


def cfus_for(lesson_id):
    """CFUs of one lesson in file order, each with an id C1, C2."""
    return [dict(c) for c in _index().get(lesson_id, [])]


def holds(c):
    """True when the CFU must not be built: P1 plan does not say BUILD (not in the plan, or marked RESERVE),
    or the CFU file marks it do-not-release."""
    return c.get("deck_status") != "BUILD" or bool(re.search(r"do not release", json.dumps(c.get("teacherCheck", "")), re.I))


def placement(c):
    """What the model sees: where each CFU goes. The question is context only; the code inserts the real slides from the file."""
    return {"id": c["id"], "when": c["when"], "next_activity": c["nextActivity"], "big_idea": c["bigIdea"], "phase_tag": c["phaseTag"], "question_for_context_only": c["question"]}


def clip(t, n):
    w = t.split()
    return t if len(w) <= n else " ".join(w[:n]).rstrip(",;:") + "..."


# CFU time (Mark, 2026-12-09): 4 minutes in all, Part 1 timer 1:30 and Part 2 timer 2:30 (the approved template v3 had 2:00 and 3:00).
# Slide minutes are whole numbers, so the two slides count 2 + 2 = 4 and the model's 5-minute placement slide gives 1 minute back
# to a neighbour in the same phase (see give_back), so the lesson total and the phase totals stay as authored.
PART1_TIMER, PART2_TIMER = "1:30", "2:30"


def part_slides(base, c):
    """The two spec slides for one CFU (Part 1 ANSWER, Part 2 REASON), notes in the fixed order of the approved template
    (CFU design handoff 2026-12-09, rule 7). `base` is the slide the model placed (phase, position)."""
    wrong = [f"{w['opt']} ({w['code']}): {clip(w['text'].rstrip('.'), 18)}." for w in c["wrong"]]
    ifs = c["ifs"]
    cfu = {"id": c["id"], "question": c["question"], "options": c["options"], "answer": c["answer"], "module": c["module"], "lesson_id": c["lessonId"]}
    common = dict(phase=base["phase"], subtitle="", student_task=False, resources=[], blocks=[], check_for_understanding=True, cfu_id=c["id"])
    do1 = 'Show the slide. Give 30 seconds of silent thinking. Say "show me" so everyone holds up a letter card (or 1 to 4 fingers) at once. Scan the cards and note roughly how many show the correct answer. Do not say which is correct yet.'
    look1 = f"Correct answer: {clip(c['correctNote'], 30)}"
    tag = f"Targets misconception {c['code']}: {clip(c['codeText'], 24)}"
    next1 = ("Go straight to the next slide (Why did you choose that?). Do not reveal the answer until after slide 2. "
             "If about 8 in 10 learners show the correct answer, you may give the answer and the reason in one sentence and skip slide 2.")
    one = dict(common, title="Check for understanding", cfu_about=clip(c["bigIdea"], 8), minutes=2, time_note="1.5 min",
               timers=[{"label": "Think, then show", "time": PART1_TIMER}], cfu={**cfu, "part": 1},
               notes=dict(ordered=[["BIG IDEA BEING CHECKED", [clip(c["bigIdea"], 40)]], ["DO", [do1]], ["LOOK FOR", [look1]],
                                   ["WHAT EACH WRONG ANSWER MEANS", [tag] + wrong], ["NEXT", [next1]]],
                          do=[do1], say=[], wait_time="30 seconds of silent thinking.", look_for=[look1, tag] + wrong,
                          if_then=[], why_this_works="", answer_key=[], science_note=""))
    purpose = "Hear the reasoning behind each answer. A right letter with a guess for a reason is NOT YET understood."
    do2 = 'Pairs say "I chose __ because __" (1 minute). Then hear one reason from each answer group, wrong groups first (1 minute). Then say "show me again" (30 seconds). Reveal the answer only after this.'
    looks = [clip(x, 26) for x in (c.get("reasonLooks") or [])]
    reteach = [clip(x, 70) for x in ifs[:2]]
    ifl = reteach + ["The class is split: pair a correct learner with an incorrect one for 1 minute to convince each other, then show again.", f"When the check is done, go on to: {c['nextActivity']}."]
    two = dict(common, title="Why did you choose that?", cfu_about="", minutes=2, time_note="2.5 min",
               timers=[{"label": "Talk, share, show again", "time": PART2_TIMER}], cfu={**cfu, "part": 2},
               notes=dict(ordered=[["PURPOSE", [purpose]], ["DO", [do2]], ["LOOK FOR", looks], ["IF…", ifl]],
                          do=[do2], say=[], wait_time="", look_for=looks, if_then=ifl, why_this_works="", answer_key=[], science_note=""))
    return [one, two]


def collapse(slides):
    """Undo expand(): one placement slide per CFU again (what the model authors), so a repair round can re-expand without doubling.
    Also takes back the minute that expand() gave to a neighbouring slide (recorded in the Part 2 slide's cfu.returned)."""
    slides = [dict(s) for s in slides]
    out = []
    for i, sl in enumerate(slides):
        c = sl.get("cfu")
        if not c:
            out.append(sl)
        elif c.get("part") == 1:
            keep = {k: v for k, v in sl.items() if k != "cfu"}
            out.append(dict(keep, minutes=5, time_note="5 min: question, then reasons", timers=[{"label": "Answer, then reason", "time": "5:00"}]))
        elif c.get("part") == 2 and c.get("returned"):
            r = c["returned"]
            after, before = list(range(i + 1, len(slides))), list(range(i - 2, -1, -1))
            # recorded side first, then the other side: a CFU moved by hand can leave its minute-holder on the other side
            for j in (after + before if r["side"] == "after" else before + after):
                t = slides[j]
                if not t.get("cfu") and t["title"] == r["title"] and t["phase"] == sl["phase"]:
                    t["minutes"] -= 1; break
    return out


def give_back(out):
    """Part 1 + Part 2 count 4 minutes, the placement slide counted 5: give the minute back to the nearest slide of the same phase,
    first the one after the CFU (so every 'STOP at minute N' stays where it was), else the one before. If the phase has no other slide,
    Part 2 keeps it (3 minutes on the slide, 2:30 on its timer). Returns how many went before the CFU (their stop minute moves by 1)."""
    moved_before = 0
    for i, sl in enumerate(out):
        c = sl.get("cfu")
        if not c or c.get("part") != 2 or c.get("returned"): continue
        ph = sl["phase"]
        j = next((k for k in range(i + 1, len(out)) if not out[k].get("cfu") and out[k]["phase"] == ph), None)
        side = "after"
        if j is None:
            j = next((k for k in range(i - 2, -1, -1) if not out[k].get("cfu") and out[k]["phase"] == ph), None); side = "before"
        if j is None:
            sl["minutes"] += 1; continue
        out[j]["minutes"] += 1
        c["returned"] = {"side": side, "title": out[j]["title"]}
        moved_before += side == "before"
    return moved_before


def stop_minutes(spec):
    """The minute each CFU starts, counted the way build_deck.js does for the glance slide."""
    at = spec.get("unit_map_minutes", 0) + spec.get("goals_minutes", 0) + (spec["safety"]["minutes"] if spec.get("safety", {}).get("rules") else 0)
    stops = []
    for sl in spec["slides"]:
        if sl.get("check_for_understanding") and not (sl.get("cfu") or {}).get("part") == 2: stops.append(at)
        at += sl["minutes"]
    return stops


def fix_stop_text(spec):
    """The model writes 'STOP at minute N' in its glance rows. When expand() gave the minute back to the slide BEFORE a CFU, that stop moved
    by 1: rewrite N to the computed minute when N is exactly one less (idempotent: a correct N is left alone)."""
    if "glance" not in spec: return
    stops = stop_minutes(spec)
    for r in spec["glance"].get("rows", []):
        def fix(m):
            n = int(m.group(2))
            return m.group(1) + str(n + 1) if (n not in stops and n + 1 in stops) else m.group(0)
        r["what"] = re.sub(r"(STOP at minute )(\d+)", fix, r["what"])


def refresh_in_place(spec, cfus):
    """Re-write the text of CFU slides that are already expanded, where they stand (P2 brief 20261211T205624Z).
    Used by rebuild_cfu_decks.py when only P1's CFU wording changed: a CFU that was moved by hand in the spec stays where
    it was, and slide minutes, phase and the record of the minute given back (cfu.returned) are kept as they are.
    Returns False, changing nothing, unless every BUILD CFU is present exactly once as an adjacent Part 1 + Part 2 pair
    and no other CFU slide is in the spec; then the caller falls back to collapse() + expand()."""
    by_id = {c["id"]: c for c in cfus if not holds(c)}
    slides = spec.get("slides", [])
    pairs, seen = [], set()
    i = 0
    while i < len(slides):
        c = slides[i].get("cfu")
        if not c:
            i += 1; continue
        nxt = slides[i + 1].get("cfu") if i + 1 < len(slides) else None
        if c.get("part") != 1 or not nxt or nxt.get("part") != 2 or nxt.get("id") != c.get("id") or c.get("id") not in by_id or c["id"] in seen:
            return False
        pairs.append(i); seen.add(c["id"]); i += 2
    if seen != set(by_id):
        return False
    for i in pairs:
        old1, old2 = slides[i], slides[i + 1]
        new1, new2 = part_slides(old1, by_id[old1["cfu"]["id"]])
        for new, old in ((new1, old1), (new2, old2)):
            new["minutes"] = old["minutes"]
            if "returned" in old["cfu"]:
                new["cfu"]["returned"] = old["cfu"]["returned"]
            for k, v in old.items():   # keys added after expand() (none today) are kept
                new.setdefault(k, v)
        slides[i], slides[i + 1] = new1, new2
    spec["cfu_expected"] = sorted(by_id)
    spec["cfu_held"] = sorted(c["id"] for c in cfus if holds(c))
    return True


def expand(spec, cfus):
    """Replace each model-placed CFU slide (cfu_id set) by the two CFU slides built from the P1 file.
    Records what is expected, so the validator can check that every CFU was placed exactly once."""
    by_id = {c["id"]: c for c in cfus if not holds(c)}
    out, placed = [], []
    for sl in spec.get("slides", []):
        cid = (sl.get("cfu_id") or "").strip()
        if cid and cid in by_id and cid not in placed:
            out += part_slides(sl, by_id[cid]); placed.append(cid)
        else:   # no id: an ordinary slide; unknown or repeated id: kept as an ordinary slide, the validator reports it (C8)
            out.append(dict(sl, check_for_understanding=False))
    give_back(out)
    spec["slides"] = out
    fix_stop_text(spec)
    spec["cfu_expected"] = sorted(by_id)
    spec["cfu_held"] = sorted(c["id"] for c in cfus if holds(c))
    return spec
