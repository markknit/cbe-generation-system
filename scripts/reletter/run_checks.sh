#!/bin/bash
# Run every check the answer-letter pass must pass, on one tree. Usage: run_checks.sh <root> <logdir>
# Run ONE at a time: prepost_check counts pages with soffice, and two concurrent runs give page count -1 (false FAILs).
# Prints one summary line per check; full output in <logdir>. Read-only on the tree.
ROOT=$(cd "$1" && pwd); LOG=$2; mkdir -p "$LOG"
PY=/home/markk/ares/cbe-generation-system/venv/bin/python
cd "$ROOT" || exit 2
H=data/cfu_pilot_2026-12-06
summ() { printf '%-34s exit %-3s %s\n' "$1" "$2" "$(grep -hiE "$3" "$LOG/$1.log" | tail -1)"; }

# pre/post: one checker call per MANIFEST set
: > "$LOG/prepost.log"; pfail=0
$PY -c "
import json; m=json.load(open('$H/MANIFEST.json'))['rows']
for r in m: print(r['module'], r['prepost'])" | while read mod set; do
  d=data/pre_post_assessments/$set; uid=$(ls "$d" >/dev/null 2>&1 && echo)
  case $mod in
    essmath_*) c=(scripts/prepost_check_maths.py "$d" --version v3 --papers essential);;
    math_*)    c=(scripts/prepost_check_maths.py "$d" --version v3);;
    gensci_*)  c=(scripts/prepost_check.py "$d" --version v2 --lines 17-18);;
    *)         c=(scripts/prepost_check.py "$d" --version v2);;
  esac
  out=$($PY -I "${c[@]}" 2>&1); e=$?
  echo "=== $mod $set exit $e" >> "$LOG/prepost.log"; echo "$out" >> "$LOG/prepost.log"
  printf '%-14s exit %s  %s\n' "$mod" "$e" "$(echo "$out" | grep -E 'FAIL|WARN' | tail -1)" >> "$LOG/prepost_summary.txt"
done
echo "prepost sets: $(wc -l < "$LOG/prepost_summary.txt")  non-zero exits: $(grep -vc 'exit 0' "$LOG/prepost_summary.txt")"

/usr/bin/python3 scripts/prepost_capture/check_bundle.py data/pre_post_assessments/ARES-U-C1DF7840/capture/essential > "$LOG/check_bundle.log" 2>&1; summ check_bundle $? 'FAIL|PASS'
mods_math=$(ls $H/substrands/ | sed -n 's/^\(\(ess\)\?math_[0-9_]*\)\.json$/\1/p' | tr '\n' ' ')
$PY -I $H/source/cfu_math_validate.py $mods_math > "$LOG/cfu_math_validate.log" 2>&1; summ cfu_math_validate $? 'OK|FAIL'
(cd $H/source && $PY -c "
import glob, os, sys, cfu_gensci_check as g
mods = sorted(os.path.basename(f)[:-5] for f in glob.glob('../substrands/gensci_*.json'))
n = sum(g.check(m) for m in mods); print(f'cfu_gensci_check: {len(mods)} units, FAIL {n}'); sys.exit(1 if n else 0)") > "$LOG/cfu_gensci_check.log" 2>&1; summ cfu_gensci_check $? 'units, FAIL'
$PY -I $H/source/balance_answers.py --check > "$LOG/balance_check.log" 2>&1; summ balance_check $? 'PASS|FAIL'
$PY -I scripts/check_cfu_ids.py --prepost > "$LOG/check_cfu_ids.log" 2>&1; summ check_cfu_ids $? 'PASS|FAIL'
$PY -I scripts/check_attribution.py data/pre_post_assessments $H/outputs > "$LOG/check_attribution.log" 2>&1; summ check_attribution $? 'FAIL|PASS'
node scripts/validate_corpus.js > "$LOG/validate_corpus.log" 2>&1; summ validate_corpus $? 'error|pass|ok'
node scripts/ids.js check > "$LOG/ids_check.log" 2>&1; summ ids_check $? 'checked'
