#!/usr/bin/env python3
"""grade10_checks.py - re-run every automated deck check on the finished lessons of one or more deck_batch runs. No model call.

  python3 scripts/grade10_checks.py --run RUN [--run RUN ...] [--sheets DIR [--cuda-sheets]] [--unit-stamps] [--json OUT]

Per finished lesson (stage done), on the saved deck and spec:
  V    validate_deck.js (C1-C8 CFU rules, L7 quiz links, N1 notes language and the rest) - ERROR lines
  TF1  check_text_fit: every text shape fits its own box
  RO1  check_render: no text drawn on top of other text
  RO2  check_render.check_strokes: no figure label crossed by a drawn line, rectangle edge or ellipse outline
  FIG  figure coverage: every survey-listed figure drawn or declined with a reason
  ZIP  the .pptx opens as a zip and every member's CRC is good (zipfile.testzip)
  HELD no held CFU (P1 RESERVE / do not release) appears in the spec's CFU slides
Once per call: stamp_ids.py --check on each spec root, check_cfu_ids.py --prepost, SHA256SUMS written beside the decks of each unit.
--sheets DIR also writes one contact sheet per deck (scripts/deck_contact_sheet.py).
--cuda-sheets requires CUDA for contact-sheet thumbnail resizing.
--unit-stamps limits spec and aid ID checks to the units reviewed in this invocation.
Exit 1 if any check fails.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import generate_deck as gd  # noqa: E402
import cfu_data  # noqa: E402

RUNS = os.path.join(ROOT, "data", "presentations_specs", "_batch")


def run(cmd):
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def lesson_checks(job):
    deck, spec_p, data, n = job["deck_path"], job["spec_path"], job["data"], job["lesson"]
    out = {"V": [], "TF1": [], "RO1": [], "RO2": [], "FIG": [], "ZIP": [], "HELD": []}
    rc, txt = run(["node", "scripts/validate_deck.js", deck, spec_p, data, str(n), "--json"])
    try:
        out["V"] = [f"{i['id']} slide {i['slide']}: {i['msg']}" for i in json.loads(txt) if i["severity"] == "ERROR"]
    except Exception:
        out["V"] = ["VALIDATOR CRASH: " + txt.strip()[-300:]]
    import check_text_fit, check_render
    out["TF1"] = [f"slide {sn}: {t[:80]}" for sn, over, h, t in check_text_fit.check(deck, 0.04)]
    out["RO1"] = [f"slide {sn}: '{a}'/'{b}'" for sn, a, b in check_render.check(deck, pdf=job.get("pdf_path"))]
    out["RO2"] = [f"slide {sn}: '{t}'" for sn, t in check_render.check_strokes(deck)]
    spec = json.load(open(spec_p, encoding="utf8"))
    out["FIG"] = gd.coverage_problems(spec, gd.required_figures(data, n))
    try:
        bad = zipfile.ZipFile(deck).testzip()
        if bad:
            out["ZIP"] = [f"bad member {bad}"]
    except Exception as e:
        out["ZIP"] = [str(e)]
    held = [c for c in cfu_data.cfus_for(gd.lesson_id(data, n)) if cfu_data.holds(c)]
    built = json.dumps(spec.get("slides", []), ensure_ascii=False)
    for c in held:
        q = (c.get("question") or "")[:60]
        if q and q in built:
            out["HELD"].append(f"held CFU {c.get('code')} question text found in the spec")
    # RESERVE CFUs live in the file's reserveCfus list (never read by cfu_data); check their question text too
    for f in __import__("glob").glob(os.path.join(cfu_data.DIR, "*.json")):
        for c in json.load(open(f, encoding="utf8")).get("reserveCfus", []):
            if c.get("lessonId") == gd.lesson_id(data, n) and (c.get("question") or "")[:60] and c["question"][:60] in built:
                out["HELD"].append(f"RESERVE CFU {c.get('code')} question text found in the spec")
    return out


def sha256sums(deck_dirs):
    for d in sorted(deck_dirs):
        lines = []
        for f in sorted(os.listdir(d)):
            if f.endswith(".pptx"):
                lines.append(f"{hashlib.sha256(open(os.path.join(d, f), 'rb').read()).hexdigest()}  {f}")
        open(os.path.join(d, "SHA256SUMS"), "w").write("\n".join(lines) + "\n")
        rc = subprocess.run(["sha256sum", "-c", "--quiet", "SHA256SUMS"], cwd=d, capture_output=True, text=True).returncode
        yield d, len(lines), rc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="append", required=True)
    ap.add_argument("--sheets", default="")
    ap.add_argument("--cuda-sheets", action="store_true")
    ap.add_argument("--unit-stamps", action="store_true")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    if a.cuda_sheets and not a.sheets:
        ap.error("--cuda-sheets requires --sheets")
    rows, fails = [], 0
    spec_units, deck_dirs, decks = {}, set(), []
    for r in a.run:
        st = json.load(open(os.path.join(RUNS, r, "state.json")))
        for k, j in sorted(st["jobs"].items()):
            if j["stage"] != "done" or not j.get("deck_path"):
                rows.append({"run": r, "key": k, "stage": j["stage"], "checked": False}); continue
            c = lesson_checks(j)
            n_bad = sum(len(v) for v in c.values())
            fails += n_bad > 0
            rows.append({"run": r, "key": k, "stage": "done", "checked": True, "clean_build": j.get("clean"), "checks": c})
            unit_dir = os.path.dirname(j["spec_path"])
            spec_root = os.path.dirname(os.path.dirname(unit_dir))
            spec_units.setdefault(spec_root, set()).add(os.path.relpath(unit_dir, spec_root))
            deck_dirs.add(os.path.dirname(j["deck_path"])); decks.append(j["deck_path"])
            print(f"{'OK  ' if not n_bad else 'FAIL'} {k:52s} " + " ".join(f"{x}={len(v)}" for x, v in c.items()))
            for x, v in c.items():
                for m in v[:5]:
                    print(f"       {x}: {m[:200]}")
    for sr, units in sorted(spec_units.items()):
        cmd = [sys.executable, "scripts/stamp_ids.py", sr, "--check"]
        if a.unit_stamps:
            for unit in sorted(units):
                cmd.extend(["--unit", unit])
        rc, txt = run(cmd)
        fails += rc != 0
        print(f"stamp_ids --check {os.path.relpath(sr, ROOT)}: exit {rc}: {txt.strip().splitlines()[-1] if txt.strip() else ''}")
    rc, txt = run([sys.executable, "scripts/check_cfu_ids.py", "--prepost"])
    fails += rc != 0
    print("check_cfu_ids --prepost:", txt.strip().splitlines()[-1])
    for d, n, rc in sha256sums(deck_dirs):
        fails += rc != 0
        print(f"SHA256SUMS {os.path.relpath(d, ROOT)}: {n} deck(s), verify exit {rc}")
    if a.sheets:
        cmd = [sys.executable, "scripts/deck_contact_sheet.py", *decks, "--out", a.sheets]
        if a.cuda_sheets:
            cmd.append("--cuda")
        rc, txt = run(cmd)
        fails += rc != 0
        print(f"contact sheets: {txt.count('OK ')} written to {a.sheets}, {txt.count('FAIL')} failed")
        if a.cuda_sheets or rc:
            print(txt.rstrip())
    done = sum(r["checked"] for r in rows)
    print(f"SUMMARY: {done} lesson(s) checked, {sum(1 for r in rows if r['checked'] and not any(r['checks'].values()))} pass all lesson checks, "
          f"{len(rows) - done} not checked (not done, or kept from an earlier run with no deck built here); overall {'FAIL' if fails else 'PASS'}")
    if a.json:
        json.dump(rows, open(a.json, "w"), indent=1, ensure_ascii=False)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
