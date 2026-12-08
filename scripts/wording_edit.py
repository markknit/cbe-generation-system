#!/usr/bin/env python3
"""
wording_edit.py - apply exact-text wording edits to generators/data/<module>_data.js, with a change log.

  python3 scripts/wording_edit.py EDITS.json [--apply] [--log data/wording_fixes_2026-12-05/changes_<subject>.jsonl]

EDITS.json is a list of:
  {"item": "BIO-01", "module": "bio_1_2", "path": "LESSONS[3].framework[2].teacherMoves", "old": "exact text", "new": "replacement"}
    path is a JS path from the module object (UNIT.x, LESSONS[i].x, FINAL_EXPLANATION..., SUMMARY_TABLE..., META.x); the string field
    must contain `old` exactly once; the whole field text must be unique in the file.
  {"item": ..., "module": ..., "src": true, "old": "raw source text", "new": "..."}   raw-source edit (numbers, arrays); old must occur once.
Without --apply it is a dry run. ALL edits for a module are validated before any is written; a failed edit rejects the whole call
for that module (nothing is written for it). Lesson IDs, unit IDs and lesson numbers are never touched by this tool.
"""
import json, os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "generators", "data")

def field(src_text, path):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "m.js"); open(p, "w", encoding="utf-8").write(src_text)
        js = "const m=require(process.argv[1]);const {META,UNIT,LESSONS,FINAL_EXPLANATION,SUMMARY_TABLE}=m;process.stdout.write(JSON.stringify(eval(process.argv[2])))"
        r = subprocess.run(["node", "-e", js, p, path], capture_output=True, text=True)
        if r.returncode: raise ValueError("path error: " + r.stderr.strip().splitlines()[-1][:160])
        return json.loads(r.stdout)

BLOCKS = ["META", "UNIT", "LESSONS", "FINAL_EXPLANATION", "SUMMARY_TABLE"]
def block(src, path):
    """character span of the top-level `const <ROOT> =` block that the path starts in"""
    import re
    root = re.match(r"[A-Z_]+", path).group(0)
    marks = {b: src.find(f"const {b} =") for b in BLOCKS}
    if marks.get(root, -1) < 0: raise ValueError(f"no block {root}")
    starts = sorted(v for v in marks.values() if v >= 0) + [src.find("const schemaVersion") if "const schemaVersion" in src else len(src)]
    lo = marks[root]; hi = min(x for x in starts if x > lo)
    return lo, hi

def main():
    a = sys.argv[1:]; apply = "--apply" in a
    log = a[a.index("--log") + 1] if "--log" in a else None
    edits = json.load(open(a[0]))
    by = {}
    for e in edits: by.setdefault(e["module"], []).append(e)
    bad = 0
    for m, es in by.items():
        p = os.path.join(DATA, f"{m}_data.js")
        if not os.path.exists(p): print(f"REJECT {m}: no such module"); bad += len(es); continue
        src = open(p, encoding="utf-8").read(); out = []; ok = True
        for e in es:
            try:
                if e.get("src"):
                    if src.count(e["old"]) != 1: raise ValueError(f"raw old text occurs {src.count(e['old'])} times")
                    src = src.replace(e["old"], e["new"]); out.append((e, e["old"][:90], e["new"][:90]))
                else:
                    cur = field(src, e["path"])
                    if not isinstance(cur, str): raise ValueError("field is not a string")
                    if cur.count(e["old"]) != 1: raise ValueError(f"old text occurs {cur.count(e['old'])} times in the field")
                    new_cur = cur.replace(e["old"], e["new"])
                    o = json.dumps(cur, ensure_ascii=False)[1:-1]; n = json.dumps(new_cur, ensure_ascii=False)[1:-1]
                    lo, hi = block(src, e["path"])
                    seg = src[lo:hi]
                    if seg.count(o) != 1: raise ValueError(f"whole field text occurs {seg.count(o)} times in its block")
                    src = src[:lo] + seg.replace(o, n) + src[hi:]; out.append((e, e["old"][:90], e["new"][:90]))
            except Exception as ex:
                print(f"REJECT {m} {e.get('item')} {e.get('path', 'src')}: {ex}"); ok = False; bad += 1
        if ok:
            print(f"{'APPLIED' if apply else 'ok (dry run)'} {m}: {len(out)} edit(s)")
            if apply:
                open(p, "w", encoding="utf-8").write(src)
                if log:
                    os.makedirs(os.path.dirname(os.path.join(ROOT, log)), exist_ok=True)
                    with open(os.path.join(ROOT, log), "a", encoding="utf-8") as f:
                        for e, o, n in out: f.write(json.dumps({"item": e.get("item"), "module": m, "path": e.get("path", "src"), "old": e["old"], "new": e["new"]}, ensure_ascii=False) + "\n")
        else:
            print(f"NOT WRITTEN {m}: fix the rejected edit(s) and re-run the whole module's edits")
    sys.exit(1 if bad else 0)

if __name__ == "__main__": main()
