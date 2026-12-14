"""Usage: released_cfu_units.py <root>. Prints the CFU units"""
# print the CFU units whose JSON changed (git) AND whose CFU outputs are already released (exist in outputs/)
import json, os, subprocess, sys
os.chdir(sys.argv[1] if len(sys.argv) > 1 else '.')
H = 'data/cfu_pilot_2026-12-06/'
ch = subprocess.run(['git', 'status', '--porcelain', H + 'substrands'], capture_output=True, text=True).stdout.split('\n')
mods = [os.path.basename(l.split()[-1])[:-5] for l in ch if l.strip()]
out = []
for m in mods:
    j = json.load(open(H + f'substrands/{m}.json'))
    stem = f"{j['subject']}_{j['unit'].replace(' ', '_')}_CFUs"
    if os.path.exists(H + f'outputs/{stem}.docx'): out.append(m)
print(' '.join(sorted(out)))
