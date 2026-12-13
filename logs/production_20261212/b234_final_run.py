"""Synthetic run state (state.json only, no model call) for grade10_checks.py on ONE unit of EM/GS batches 2-4.
  python3 logs/production_20261212/b234_final_run.py NAME KEYSUBSTR RUN [RUN ...]
One job per lesson whose key contains KEYSUBSTR (e.g. 'EM-SS2.2_Reflection_L'), taken from the LAST run in the list that built it
(stage done with a deck_path). Every deck_path must exist."""
import json, os, sys, collections
R = 'data/presentations_specs/_batch'
name, sub, runs = sys.argv[1], sys.argv[2], sys.argv[3:]
jobs, src = {}, {}
for run in runs:
    for k, j in json.load(open(f'{R}/{run}/state.json'))['jobs'].items():
        if sub in k and j.get('stage') == 'done' and j.get('deck_path'):
            jobs[k] = j; src[k] = run
missing = [k for k, j in jobs.items() if not os.path.exists(j['deck_path'])]
assert not missing, missing
assert jobs, 'no finished jobs for ' + sub
os.makedirs(f'{R}/{name}', exist_ok=True)
json.dump({'jobs': jobs, 'batches': {}, 'config': {'synthetic': 'logs/production_20261212/b234_final_run.py', 'runs': runs}},
          open(f'{R}/{name}/state.json', 'w'), indent=1, ensure_ascii=False)
print(name, len(jobs), 'lessons;', dict(collections.Counter(src.values())))
