#!/bin/bash
# SCREEN-2 attribution matrix launcher (current PREP-2 build).
# threetier, seed 1, 8000 ticks per cell, detached, harness wall cap 10800 s.
cd /home/apowers/Projects/emergent-concepts-paper/experiments/abstraction-experiment
export PYTHONHASHSEED=0
mkdir -p tmp/scr2/logs

launch () {
  local arm="$1"; local lev="$2"; local levtag="$3"
  local rid="scr2-tt-${arm}-${levtag}-t8000-s1"
  setsid nohup python3 -m src.harness \
    --gym threetier --ticks 8000 --seed 1 \
    --arm "$arm" --levers "$lev" \
    --max-wall-seconds 10800 \
    --run-id "$rid" \
    > "tmp/scr2/logs/${rid}.log" 2>&1 &
  echo "launched $rid pid $!"
}

# control: current default build (arm a = pairwise-commit, levers off)
launch a "" none
for arm in b c cstate; do
  launch "$arm" ""           none
  launch "$arm" "basis"      basis
  launch "$arm" "suff"       suff
  launch "$arm" "basis+suff" basis_suff
done
