#!/usr/bin/env python3
"""Check that CFU files carry valid permanent IDs (for P1 and P2).
For every data/cfu_pilot_2026-12-06/substrands/<module>.json: top-level unitId is an active unit in data/id_ledger.json
whose module matches; every CFU (cfus and reserveCfus) has a lessonId that is an active lesson of that unit.
Optionally (--prepost) also checks that each pre/post set's docx contain a unit ID that is active in the ledger.
Exit code 1 on any failure. Run from the repo root: python3 scripts/check_cfu_ids.py [--prepost]"""
import json, glob, sys, re, zipfile, os
led = json.load(open('data/id_ledger.json')); U = led['units']; L = led['lessons']
fail = 0
def bad(msg):
    global fail; fail += 1; print('FAIL', msg)
n = 0
for f in sorted(glob.glob('data/cfu_pilot_2026-12-06/substrands/*.json')):
    d = json.load(open(f)); m = d['module']; u = d.get('unitId')
    if not u: bad(f'{m}: no top-level unitId'); continue
    if u not in U or U[u]['status'] != 'active' or U[u]['module'] != m: bad(f'{m}: unitId {u} not an active unit of this module'); continue
    for c in d['cfus'] + d.get('reserveCfus', []):
        n += 1; lid = c.get('lessonId')
        if lid not in L or L[lid]['status'] != 'active' or L[lid]['unitId'] != u: bad(f'{m} L{c.get("lesson")} {c.get("code")}: lessonId {lid} not an active lesson of {u}')
print(f'checked {len(glob.glob("data/cfu_pilot_2026-12-06/substrands/*.json"))} CFU files, {n} CFUs')
if '--prepost' in sys.argv:
    for d in sorted(glob.glob('data/pre_post_assessments/*_v[23]')):
        t = ''
        for f in glob.glob(d + '/*BuildLog*.docx') + glob.glob(d + '/*TeacherGuide*.docx'):
            z = zipfile.ZipFile(f); t += ''.join(z.read(x).decode('utf8', 'ignore') for x in z.namelist() if x.startswith('word/') and x.endswith('.xml'))
        us = set(re.findall(r'ARES-U-\w{8}', t))
        if not us or any(u not in U or U[u]['status'] != 'active' for u in us): bad(f'{os.path.basename(d)}: missing or inactive unit ID {us}')
    print('pre/post sets checked')
print('check_cfu_ids:', 'FAIL' if fail else 'PASS', fail)
sys.exit(1 if fail else 0)
