#!/bin/bash
# Answer-letter pass, every step in order (P0 brief 20261214T035603Z-P1). Usage:
#   scripts/reletter/run_pass.sh <root> <plan.json> <date YYYY-MM-DD>
# <root> = the repo root to change (a scratch worktree, or the real repo for the real pass). Run the teacher changes FIRST:
# the planner reads the current files. Stops at the first failing step (each Python step writes nothing when it fails).
# Afterwards: scripts/reletter/key_integrity.py --before <copy of the tree before> --after <root>, then run_checks.sh.
# Needs: venv python (python-docx), python-pptx on PYTHONPATH for build_cfu_outputs (PPTX_LIB, default /tmp/p1cfu/pylib),
# /usr/bin/python3 for the scan bundle, soffice, pdftoppm. The builder sources and make_core_guides.py write to the ROOT
# hard-coded in them: in a scratch worktree, rewrite that path first.
set -euo pipefail
ROOT=$(cd "$1" && pwd); PLAN=$2; DATE=$3
HERE=$(cd "$(dirname "$0")" && pwd)
PY=/home/markk/ares/cbe-generation-system/venv/bin/python
PPTX_LIB=${PPTX_LIB:-/tmp/p1cfu/pylib}
H=data/cfu_pilot_2026-12-06
say() { echo; echo "=== $*"; }

say "1 Predict moves (6 CFUs)";            $PY -I "$HERE/predict_moves.py" --root "$ROOT" --apply | tail -1
say "2 plan";                              $PY -I "$HERE/plan.py" --root "$ROOT" --out "$PLAN" | tail -3
say "3 CFU re-order";                      $PY -I "$HERE/cfu_reorder.py" --root "$ROOT" --plan "$PLAN" --apply | tail -2
say "4 builder sources";                   $PY -I "$HERE/prepost_builder.py" --root "$ROOT" --plan "$PLAN" --apply | tail -1
say "5 run the builders"
cd "$ROOT"
for m in $($PY -c "import json;print(' '.join(m for m,v in json.load(open('$PLAN'))['prepost'].items() if v['kind']=='builder'))"); do
  f=$(ls $H/source/prepost_v3_${m}.py 2>/dev/null || ls $H/source/prepost_v2_${m}.py)
  $PY -I "$f" > /dev/null || { echo "builder FAILED: $m ($f)"; exit 1; }
done
say "5b Core-only Maths teacher guides";   $PY -I $H/source/make_core_guides.py | tail -1
                                           $PY -I $H/source/prepost_v3_math_1_2.py --core-guide | tail -1
say "6 science sets (Word files)";         $PY -I "$HERE/prepost_science.py" --root "$ROOT" --plan "$PLAN" --apply --date "$DATE" | tail -1
say "6b science 40-minute timing (r3 #1) still present"
# prepost_timing_r3.py is idempotent: it changes a set only if the r3 #1 timing is missing (e.g. after a science builder
# re-run; run_pass runs none, so expect 'changed' 0). It fails if a heading/row/time line is not found exactly once.
T3=$($PY -I scripts/prepost_timing_r3.py --apply) || { echo "$T3" | grep FAIL; echo "prepost_timing_r3 FAILED"; exit 1; }
echo "$T3" | tail -1; echo "sets changed: $(echo "$T3" | grep -c '^changed')"
say "7 CFU citations of pre/post letters"; $PY -I "$HERE/cfu_prepost_refs.py" --root "$ROOT" --plan "$PLAN" --apply | tail -1
say "8 CFU docx/pptx (released units only)"
U=$($PY -I "$HERE/released_cfu_units.py" "$ROOT")
PYTHONPATH="$PPTX_LIB" $PY $H/source/build_cfu_outputs.py $U | tail -1
say "9 placement plan + MANIFEST counts";  $PY -I $H/source/regen_placement_plan.py | tail -1
say "10 scan prototype (essmath_1_2): key_revision 2, rebuild unissued bundle, README, previews"
sed -i 's/^KEY_REVISION = 1 .*/KEY_REVISION = 2                # re-lettered '"$DATE"' (P0 brief 20261214T035603Z-P1); 1 = Teacher Guide v3 as committed in 6c7b605a \/ 0a46dc5a/' scripts/prepost_capture/build_bundle.py
grep -q '^KEY_REVISION = 2 ' scripts/prepost_capture/build_bundle.py
/usr/bin/python3 -I scripts/prepost_capture/build_bundle.py --replace-unissued | tail -2
B=data/pre_post_assessments/ARES-U-C1DF7840/capture/essential
sed -i 's/`key_revision` = 1\./`key_revision` = 2 (re-lettered '"$DATE"'; was 1)./' $B/README.md
T=$(mktemp -d)
for spec in "PRE FX-PRE-03 5" "PRE FX-PRE-03 6" "POST FX-POST-01 1" "POST FX-POST-04_wrong-stage 7"; do
  set -- $spec; pdftoppm -r 100 -png -f $3 -l $3 -singlefile $B/$1/1/fixtures/marked-set.pdf $T/p && cp $T/p.png $B/_previews/${1}_marked_${2}_p-$3.png
done
for st in PRE POST; do for pg in 1 2; do
  pdftoppm -r 100 -png -f $pg -l $pg -singlefile $B/$st/1/answer-sheet.pdf $T/p && cp $T/p.png $B/_previews/${st}_answer-sheet_p-$pg.png
done; done
/usr/bin/python3 -I scripts/prepost_capture/check_bundle.py $B | tail -1
say "done"
