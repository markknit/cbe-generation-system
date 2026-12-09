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
    next1 = "Go straight to the next slide (Why did you choose that?). Do not reveal the answer until after slide 2."
    one = dict(common, title="Check for understanding", cfu_about=clip(c["bigIdea"], 8), minutes=2, time_note="",
               timers=[{"label": "Think, then show", "time": "2:00"}], cfu={**cfu, "part": 1},
               notes=dict(ordered=[["BIG IDEA BEING CHECKED", [clip(c["bigIdea"], 40)]], ["DO", [do1]], ["LOOK FOR", [look1]],
                                   ["WHAT EACH WRONG ANSWER MEANS", [tag] + wrong], ["NEXT", [next1]]],
                          do=[do1], say=[], wait_time="30 seconds of silent thinking.", look_for=[look1, tag] + wrong,
                          if_then=[], why_this_works="", answer_key=[], science_note=""))
    purpose = "Hear the reasoning behind each answer. A right letter with a guess for a reason is NOT YET understood."
    do2 = 'Pairs say "I chose __ because __" (1 minute). Then hear one reason from each answer group, wrong groups first (1 minute). Then say "show me again" (30 seconds). Reveal the answer only after this.'
    looks = [clip(x, 26) for x in (c.get("reasonLooks") or [])]
    reteach = [clip(x, 70) for x in ifs[:2]]
    ifl = reteach + ["The class is split: pair a correct learner with an incorrect one for 1 minute to convince each other, then show again.", f"When the check is done, go on to: {c['nextActivity']}."]
    two = dict(common, title="Why did you choose that?", cfu_about="", minutes=3, time_note="",
               timers=[{"label": "Talk, share, show again", "time": "3:00"}], cfu={**cfu, "part": 2},
               notes=dict(ordered=[["PURPOSE", [purpose]], ["DO", [do2]], ["LOOK FOR", looks], ["IF…", ifl]],
                          do=[do2], say=[], wait_time="", look_for=looks, if_then=ifl, why_this_works="", answer_key=[], science_note=""))
    return [one, two]


def collapse(slides):
    """Undo expand(): one placement slide per CFU again (what the model authors), so a repair round can re-expand without doubling."""
    out = []
    for sl in slides:
        c = sl.get("cfu")
        if not c:
            out.append(sl)
        elif c.get("part") == 1:
            keep = {k: v for k, v in sl.items() if k != "cfu"}
            out.append(dict(keep, minutes=5, time_note="5 min: question, then reasons", timers=[{"label": "Answer, then reason", "time": "5:00"}]))
    return out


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
    spec["slides"] = out
    spec["cfu_expected"] = sorted(by_id)
    spec["cfu_held"] = sorted(c["id"] for c in cfus if holds(c))
    return spec
