#!/bin/bash
# CONFIRMATION SET launcher for the three SCREEN-2 cells that met the
# PRIMARY BAR (arm cstate x levers {none, basis, suff}).
# Same build, same defaults as SCREEN-2: routes "", consolidation
# pairwise, --lever-basis/--lever-suff off; only --arm/--levers vary.
cd /home/apowers/Projects/emergent-concepts-paper/experiments/abstraction-experiment
export PYTHONHASHSEED=0
mkdir -p tmp/conf/logs

launch () {
  local rid="$1"; shift
  setsid nohup python3 -m src.harness "$@" \
    --max-wall-seconds 10800 --run-id "$rid" \
    > "tmp/conf/logs/${rid}.log" 2>&1 &
  echo "launched $rid pid $!"
}

for pair in "none:" "basis:basis" "suff:suff"; do
  tag="${pair%%:*}"; lev="${pair#*:}"
  # (1) seed robustness: three-level world, seed 2, 8000 ticks
  launch "conf-tt-cstate-${tag}-t8000-s2" \
    --gym threetier --ticks 8000 --seed 2 --arm cstate --levers "$lev"
  # (2) SUB-KIND GUARD: mule 4000, seed 1
  launch "conf-mule-cstate-${tag}-t4000-s1" \
    --gym mule --ticks 4000 --seed 1 --arm cstate --levers "$lev"
  # (3) true-duplicate merging still completes: supplyproven 2000, s1+s2
  launch "conf-sp-cstate-${tag}-t2000-s1" \
    --gym supplyproven --ticks 2000 --seed 1 --arm cstate --levers "$lev"
  launch "conf-sp-cstate-${tag}-t2000-s2" \
    --gym supplyproven --ticks 2000 --seed 2 --arm cstate --levers "$lev"
done

# (4) PREDICTION guard: flat-ontology (B-FLAT) twins of the three-level
# world.  Arms/levers are unreachable under b-flat (learner.py gates the
# whole pool block on `not self.b_flat`), so one twin per (gym, seed).
launch "conf-bflat-tt-t8000-s1" \
  --gym threetier --ticks 8000 --seed 1 --config b-flat
launch "conf-bflat-tt-t8000-s2" \
  --gym threetier --ticks 8000 --seed 2 --config b-flat
