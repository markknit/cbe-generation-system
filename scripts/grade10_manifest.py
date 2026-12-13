"""Grade 10 run manifest for the ready set (no model calls).

For each unit: the lesson data file it would be built from (data/outputs/v2, matched by unitId), every lesson
(number, lessonId, length), the CFUs that would be built and the ones held (with P1's reason), lessons with no CFU,
lessons missing from the diagram survey, and (Maths) whether P1's Core-only pre/post teacher guide exists.

Run: python3 scripts/grade10_manifest.py --json docs/presentations/grade10_run/manifest.json --md docs/presentations/grade10_run/MANIFEST.md
"""
import argparse
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import cfu_data  # noqa: E402
import package_decks  # noqa: E402

CFU_DIR = cfu_data.DIR
SURVEY = os.path.join(ROOT, "data", "presentations_specs", "_survey", "survey.jsonl")
# P0 brief 20261211T030532Z: Bio 7, Phys 11, Chem 1.2/1.3/1.4/2.1, Maths math_* 13. Not chem_1_5, not GS/EM/coremath.
# P0 brief 20261211T222047Z: chem_1_5 (Periodicity, 34 lessons) added; run g10_chem15.
# P0 brief 20261212T171805Z: the four pilot units (bio_2_1, phys_1_1, chem_3_1, math_1_2) were moved into the Grade 10
# folders, so Grade 10 is one set of 40 units / 404 lessons; chem_3_1 (Acids and Bases) joins the Chemistry list.
CHEM = {"chem_1_2", "chem_1_3", "chem_1_4", "chem_2_1", "chem_1_5", "chem_3_1"}


def ready_modules():
    mods = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(CFU_DIR, "*.json")))
    return [m for m in mods if m.startswith(("bio_", "phys_", "math_")) or m in CHEM]


def data_by_unit():
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "data", "outputs", "v2", "*", "*", "*_data.json"))):
        try:
            d = json.load(open(p, encoding="utf8"))
        except (ValueError, OSError):
            continue
        uid = d.get("META", {}).get("unitId")
        if uid and "Grade11" not in p:
            out.setdefault(uid, []).append(p)
    return out


def surveyed():
    s = set()
    if os.path.exists(SURVEY):
        for line in open(SURVEY, encoding="utf8"):
            if line.strip():
                r = json.loads(line)
                s.add((os.path.abspath(os.path.join(ROOT, r.get("file") or r.get("data") or "")), r.get("lesson")))   # by data file, not folder name (EM/Maths share folder names)
    return s


def build():
    units, problems = [], []
    by_unit, surv = data_by_unit(), surveyed()
    for m in ready_modules():
        cf = json.load(open(os.path.join(CFU_DIR, m + ".json"), encoding="utf8"))
        paths = by_unit.get(cf["unitId"], [])
        u = {"module": m, "unitId": cf["unitId"], "subject": cf["subject"], "unit": cf["unit"], "cfu_file_status": cf.get("status", ""),
             "data": os.path.relpath(paths[0], ROOT) if len(paths) == 1 else None, "lessons": []}
        if len(paths) != 1:
            problems.append(f"{m}: {len(paths)} lesson data files carry unitId {cf['unitId']}")
            units.append(u); continue
        d = json.load(open(paths[0], encoding="utf8"))
        cfu_lids = {c["lessonId"] for c in cf.get("cfus", [])}
        data_lids = {l.get("lessonId") for l in d["LESSONS"]}
        for lid in sorted(cfu_lids - data_lids):
            problems.append(f"{m}: CFU file lessonId {lid} is not in the lesson data")
        reserve = {}
        for c in cf.get("reserveCfus", []):
            reserve.setdefault(c.get("lessonId"), []).append(c.get("code", ""))
        for l in sorted(d["LESSONS"], key=lambda x: x["number"]):
            cs = cfu_data.cfus_for(l.get("lessonId", ""))
            held = [{"id": c["id"], "code": c.get("code", ""), "reason": c.get("hold_reason") or "do not release (teacherCheck)"} for c in cs if cfu_data.holds(c)]
            u["lessons"].append({"lesson": l["number"], "lessonId": l.get("lessonId"), "title": l.get("title", ""), "duration": l.get("duration", ""),
                                 "cfus_built": [c["id"] + " " + c.get("code", "") for c in cs if not cfu_data.holds(c)], "held": held,
                                 "reserve_not_built": reserve.get(l.get("lessonId"), []), "surveyed": (os.path.abspath(paths[0]), l["number"]) in surv})
        if m.startswith("math_"):
            pp = package_decks.latest_prepost(d["META"]["subject"], d["META"]["substrand_name"])
            g = sorted(f for f in os.listdir(pp) if "_TeacherGuide_Core_" in f) if pp else []
            u["core_guide"] = os.path.relpath(os.path.join(pp, g[0]), ROOT) if g else None
            if not g:
                problems.append(f"{m}: no Core-only teacher guide (pre/post folder: {pp and os.path.relpath(pp, ROOT)})")
        units.append(u)
    return units, problems


def totals(units):
    ls = [l for u in units for l in u["lessons"]]
    return {"units": len(units), "lessons": len(ls), "cfus_built": sum(len(l["cfus_built"]) for l in ls),
            "cfus_held": sum(len(l["held"]) for l in ls), "reserve_not_built": sum(len(l["reserve_not_built"]) for l in ls), "lessons_no_cfu": sum(not l["cfus_built"] for l in ls),
            "lessons_not_surveyed": sum(not l["surveyed"] for l in ls),
            "minutes": sum(int(package_decks_minutes(l["duration"])) for l in ls)}


def package_decks_minutes(s):
    import re
    m = re.search(r"(\d+)\s*min", str(s))
    return m.group(1) if m else 0


def markdown(units, problems):
    t = totals(units)
    out = ["# Grade 10 run manifest (ready set)", "",
           "Generated by `scripts/grade10_manifest.py` (no model calls). CFU counts come from the CFU files and P1's placement plan on this branch.", "",
           "| Total | " + " | ".join(t) + " |", "|---|" + "---|" * len(t), "| | " + " | ".join(str(v) for v in t.values()) + " |", "",
           "## Units", "", "| Module | Unit | Lessons | CFUs built | Held | Reserve (never built) | No-CFU lessons | Not surveyed | Core guide |", "|---|---|---|---|---|---|---|---|---|"]
    for u in units:
        ls = u["lessons"]
        out.append(f"| {u['module']} | {u['unit']} | {len(ls)} | {sum(len(l['cfus_built']) for l in ls)} | {sum(len(l['held']) for l in ls)} | {sum(len(l['reserve_not_built']) for l in ls)} | "
                   f"{', '.join('L' + str(l['lesson']) for l in ls if not l['cfus_built']) or '-'} | {sum(not l['surveyed'] for l in ls)} | "
                   f"{('yes' if u.get('core_guide') else 'MISSING') if u['module'].startswith('math_') else 'n/a'} |")
    out += ["", "## Held CFUs", ""]
    out += [f"- {u['module']} L{l['lesson']} {h['id']} {h['code']}: {h['reason']}" for u in units for l in u["lessons"] for h in l["held"]] or ["None."]
    out += ["", "## Lessons with no survey record (no required-figure list until the survey is re-run)", ""]
    out += [f"- {u['module']} L{l['lesson']}" for u in units for l in u["lessons"] if not l["surveyed"]] or ["None."]
    out += ["", "## Problems", ""] + ([f"- {p}" for p in problems] or ["None."])
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default="")
    ap.add_argument("--md", default="")
    a = ap.parse_args()
    units, problems = build()
    print(json.dumps(totals(units)))
    for p in problems:
        print("PROBLEM:", p)
    if a.json:
        json.dump({"totals": totals(units), "problems": problems, "units": units}, open(a.json, "w"), indent=1, ensure_ascii=False)
    if a.md:
        open(a.md, "w").write(markdown(units, problems))


if __name__ == "__main__":
    main()
