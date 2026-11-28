#!/usr/bin/env python3
"""apply_cfu.py SPEC_ROOT - bring existing deck specs in line with the CFU rules (Build Manual): all current check flags are removed
(their questions stay in the notes as teacher prompts), and one PLACEHOLDER CFU slide is inserted after each chosen decision-point
slide (3 minutes, taken from that slide so the phase totals do not change). No question is written: there is no pre/post or
misconception list yet (rule 10). Decision points come from DECISIONS below (title of the slide the CFU follows); a teacher confirms them."""
import copy, glob, json, os, sys
DECISIONS = {
 "SS1.1_Cell_Structure/L9": ["Defend one match", "Revisit your prediction"],
 "SS1.2_Chemicals_of_Life/L6": ["How did the cards move?", "Check the chain and revise"],
 "SS2.1_Plant_Nutrition/L2": ["Your turn: Look for one stoma", "Explain the midday wilt"],
 "SS2.2_Plant_Transport/L4": ["What did our groups record?", "Use evidence to explain root entry"],
 "SS2.3_Plant_Gaseous_Exchange_and_Respiration/L1": ["Compare your prediction with the evidence", "Connect the reading to your notes"],
 "SS3.1_Animal_Nutrition/L7": ["Complete your Meal Journey Table", "Explain how we get nutrients"],
 "SS3.2_Animal_Transport/L10": ["Extend the grid to Rh+ and Rh−", "Write a short evidence-based explanation"],
 "SS3.3_Animal_Gaseous_Exchange_and_Respiration/L8": ["Explain the ratio, then name the fuel", "What changed by 30 km?"],
}
PH = "PLACEHOLDER CFU - write after pre/post is finished."
def main():
    root = sys.argv[1]
    for key, titles in DECISIONS.items():
        subj = "Biology"; p = os.path.join(root, subj, key + ".spec.json"); s = json.load(open(p))
        sl = s["slides"]
        for x in sl: x["check_for_understanding"] = False
        tpl = next(b for x in sl for b in x["blocks"] if b["type"] == "text")
        out = []
        for x in sl:
            out.append(x)
            hit = next((t for t in titles if x["title"].startswith(t[:30])), None)
            if not hit: continue
            nxt = sl[sl.index(x) + 1]["title"] if sl.index(x) + 1 < len(sl) else "the next slide"
            x["minutes"] -= 3
            x["time_note"] = (x.get("time_note") or "").rstrip() + (" " if x.get("time_note") else "") + "Keep to the shortened time: the check follows."
            for t in x.get("timers") or []:   # keep timers inside the slide's minutes
                pass
            b = copy.deepcopy(tpl); b.update(type="text", text=PH, style="emphasis", items=[], rows=[], labels=[], figure="", template="none")
            n = {k: ([] if isinstance(v, list) else "") for k, v in x["notes"].items()}
            n["do"] = ["Hold up the slide. Each student answers at once with a letter card, hand signal or mini whiteboard (answer + reason where possible). 2-3 minutes in total. Do not discuss until every student has shown an answer."]
            n["say"] = ["Targets Misconception #__: to be assigned from the unit's misconception list (the question is written after the pre/post assessment is finished).", f"This check decides whether you move on to '{nxt}' or reteach first."]
            n["look_for"] = [f"A correct answer with a correct reason for the main idea just taught in '{x['title']}' (criterion only; the question and answer options are written with the pre/post)."]
            n["if_then"] = [f"If most students get it, move on to '{nxt}'. If many miss it, give a 3-5 minute reteach of the main idea of '{x['title']}' with one fresh example before moving on (specific move to be written with the question)."]
            n["why_this_works"] = "A whole-class response shows the teacher, not just the confident few, whether the idea has landed before the next activity builds on it."
            out.append({"phase": x["phase"], "title": "Check for understanding", "subtitle": "One answer from every student, then a reason.", "check_for_understanding": True, "student_task": False,
                        "minutes": 3, "time_note": "2-3 minutes; whole class answers at once.", "timers": [{"label": "Answer and reason", "time": "3:00"}], "blocks": [b], "resources": [], "notes": n})
        s["slides"] = out
        json.dump(s, open(p, "w"), indent=1, ensure_ascii=False)
        print(key, "CFU:", sum(1 for x in out if x["check_for_understanding"]), "slides", len(out))
main()
