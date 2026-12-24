#!/bin/bash
# Round-5 small-run checker matrix (author directive 1): 1500-tick runs,
# seeds 1 and 2, all three gyms, plus one determinism twin per gym
# (seed 1 duplicate). ASCII only.
cd /home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment
LOG=runs
for spec in \
    "gridcreatures 1 r5s-gc-1500-s1" \
    "gridcreatures 2 r5s-gc-1500-s2" \
    "gridcreatures 1 r5s-gc-1500-s1-det" \
    "objectworld 1 r5s-ow-1500-s1" \
    "objectworld 2 r5s-ow-1500-s2" \
    "objectworld 1 r5s-ow-1500-s1-det" \
    "mule 1 r5s-mule-1500-s1" \
    "mule 2 r5s-mule-1500-s2" \
    "mule 1 r5s-mule-1500-s1-det" \
; do
    set -- $spec
    gym=$1; seed=$2; rid=$3
    setsid nohup python3 -m src.harness --gym "$gym" --ticks 1500 \
        --seed "$seed" --run-id "$rid" \
        > "$LOG/$rid-console.log" 2>&1 &
done
wait
echo "ALL RUNS DONE"
