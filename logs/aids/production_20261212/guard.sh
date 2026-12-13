#!/bin/bash
# kills the stage-2 aids run if its usage log passes $39 (stage cap $40)
LOG=$1
while pgrep -f '[m]ake_aids.py data/presentations_specs_grade10' >/dev/null; do
  T=$(python3 -c "import json,sys;print(sum(json.loads(l)['est_cost_usd'] for l in open('$LOG')) if __import__('os').path.exists('$LOG') else 0)")
  if python3 -c "import sys;sys.exit(0 if $T>39 else 1)"; then pkill -f '[m]ake_aids.py data/presentations_specs_grade10'; echo "KILLED at \$$T" >> $(dirname $LOG)/guard.txt; fi
  sleep 30
done
