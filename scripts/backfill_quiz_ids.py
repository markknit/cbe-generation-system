#!/usr/bin/env python3
"""backfill_quiz_ids.py - add the stable quizId (ARES-Q-<lessonId suffix>) to every lesson entry of every *_quiz.json.
  python3 scripts/backfill_quiz_ids.py            # report only
  python3 scripts/backfill_quiz_ids.py --write    # stamp the files
A lesson entry without a lessonId is reported and left alone. Existing quizIds that disagree with the lessonId are reported (never silently changed)."""
import glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
write = "--write" in sys.argv
n_files = n_add = n_bad = n_noid = 0
for f in sorted(glob.glob(os.path.join(ROOT, "data/outputs/v2/**/*_quiz.json"), recursive=True)):
    if "/PDF/" in f: continue
    raw = open(f, encoding="utf-8").read(); d = json.loads(raw); changed = False
    if d["meta"].get("grade") != 10 and "--all-grades" not in sys.argv: continue   # Grade 11 is parked
    for L in d["lessons"]:
        lid = L.get("lessonId")
        if not lid: n_noid += 1; print("no lessonId:", os.path.relpath(f, ROOT), "L", L.get("number")); continue
        want = "ARES-Q-" + lid.split("ARES-L-", 1)[1]
        if L.get("quizId") == want: continue
        if L.get("quizId"): n_bad += 1; print("MISMATCH:", os.path.relpath(f, ROOT), "L", L["number"], L["quizId"], "!=", want); continue
        # keep key order: lessonId, quizId, then the rest
        items = list(L.items()); L.clear()
        for k, v in items:
            L[k] = v
            if k == "lessonId": L["quizId"] = want
        n_add += 1; changed = True
    if changed:
        n_files += 1
        if write:
            tmp = f + ".tmp"; open(tmp, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1)); os.replace(tmp, f)
print(f"{'wrote' if write else 'would add'} {n_add} quizIds in {n_files} files; {n_bad} mismatches; {n_noid} lessons without lessonId")
