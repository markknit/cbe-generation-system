"""Build the synthetic run `emgs1_final` (state.json only) for grade10_checks.py: one job per EM/GS lesson, taken from the LAST
run that built it (g10_emgs1 < g10_emgs1_fix < g10_emgs1cfu < g10_emgs1cfu_fix). Jobs a later run left unchanged (no deck_path)
keep the earlier job. Every deck_path must exist. No model call."""
import json, os
R = 'data/presentations_specs/_batch'
jobs = {}
src = {}
for run in ('g10_emgs1', 'g10_emgs1_fix', 'g10_emgs1cfu', 'g10_emgs1cfu_fix'):
    for k, j in json.load(open(f'{R}/{run}/state.json'))['jobs'].items():
        if j.get('stage') == 'done' and j.get('deck_path'):
            jobs[k] = j; src[k] = run
missing = [k for k, j in jobs.items() if not os.path.exists(j['deck_path'])]
assert not missing, missing
os.makedirs(f'{R}/emgs1_final', exist_ok=True)
json.dump({'jobs': jobs, 'batches': {}, 'config': {'synthetic': 'logs/production_20261212/emgs_final_run.py'}},
          open(f'{R}/emgs1_final/state.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter
print(len(jobs), 'lessons;', dict(Counter(src.values())))
