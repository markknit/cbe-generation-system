#!/usr/bin/env python3
"""
check_flow.py - mechanical check that a deck follows its lesson plan's flow (presentations branch).

  python3 scripts/check_flow.py DATA.json LESSON SPEC.json
Checks: (1) the deck's phases appear in the lesson plan's phase order, none missing; (2) minutes per phase in the deck (sum of
slide `minutes`) against the minutes the lesson plan states for that phase (sums '(N min)', 'N minutes' in the phase text);
flags a phase more than 20% shorter or longer than the plan, and a deck total that differs from the lesson length.
Advisory: prints findings, exit 1 when there is a structure error (missing or out-of-order phase).
"""
import json, re, sys

CANON = {"predict": "predict", "observe": "observe", "explain": "explain", "driving": "driving", "model": "model"}


def key(name):
    n = name.lower()
    for k in ("predict", "observe", "explain", "driving", "model"):
        if k in n:
            return k
    return n


def plan_minutes(txt):
    # explicit durations like "(15 min)", "20 minutes"; counted once per sentence-level mention
    return sum(int(m) for m in re.findall(r"\((\d+)\s*(?:min|minutes)\)", txt)) or None


def main(data, lesson, spec):
    d = json.load(open(data)); l = [x for x in d["LESSONS"] if x["number"] == int(lesson)][0]
    s = json.load(open(spec))
    plan = [(key(p["phase"]), p) for p in l["framework"]]
    order = [k for k, _ in plan]
    total = int(re.search(r"(\d+)", l["duration"])[1])
    deck = {}
    seq = []
    for sl in s["slides"]:
        k = sl.get("phase")
        if k in ("predict", "observe", "explain", "driving_question_board", "model_building", "dqb", "model"):
            k = {"driving_question_board": "driving", "dqb": "driving", "model_building": "model"}.get(k, k)
        else:
            continue
        deck[k] = deck.get(k, 0) + (sl.get("minutes") or 0)
        if not seq or seq[-1] != k:
            seq.append(k)
    problems = []
    missing = [k for k in order if k not in deck]
    if missing:
        problems.append(f"STRUCTURE: phase(s) in the lesson plan but not in the deck: {missing}")
    deck_order = [k for k in seq]
    filt = [k for k in deck_order if k in order]
    if filt != sorted(set(filt), key=lambda k: order.index(k)) and len(filt) != len(set(filt)):
        problems.append(f"STRUCTURE: deck phase sequence {filt} is not the plan's {order}")
    elif [k for k in dict.fromkeys(filt)] != [k for k in order if k in filt]:
        problems.append(f"STRUCTURE: deck phase order {list(dict.fromkeys(filt))} differs from the plan {order}")
    rows = []
    for k, p in plan:
        pm = plan_minutes(p.get("learnerExperience", "") + " " + p.get("teacherMoves", ""))
        dm = deck.get(k, 0)
        rows.append((k, pm, dm))
        if pm and abs(dm - pm) / pm > 0.20:
            problems.append(f"TIME: {k}: plan states {pm} min, deck gives {dm} min ({(dm - pm) / pm:+.0%})")
    dt = sum(deck.values())
    if abs(dt - total) > 5:
        problems.append(f"TIME: deck total {dt} min vs lesson length {total} min")
    return rows, dt, total, problems


if __name__ == "__main__":
    rows, dt, total, pr = main(*sys.argv[1:4])
    for k, pm, dm in rows:
        print(f"  {k:9s} plan {pm if pm else '?':>4}  deck {dm:>3}")
    print(f"  total     plan {total:>4}  deck {dt:>3}")
    for p in pr:
        print("  ", p)
    sys.exit(1 if any(p.startswith("STRUCTURE") for p in pr) else 0)
