#!/bin/bash
# Round 6 small-run HEALTH matrix (author directive 1, round-6 checker):
# 1000-tick as-written runs, seeds 1 and 2, each of gridcreatures /
# objectworld / mule / mule-insight, plus ONE determinism twin per gym
# (twin of seed 1). Analysis runs after each run so the checker can
# verify report.md incl. the new phase-conditioned rows.
cd "$(dirname "$0")"
for gym in gridcreatures objectworld mule mule-insight; do
  short=$gym
  [ "$gym" = gridcreatures ] && short=gc
  [ "$gym" = objectworld ] && short=ow
  [ "$gym" = mule-insight ] && short=mi
  for spec in "1:" "2:" "1:-det"; do
    seed="${spec%%:*}"
    tag="${spec#*:}"
    rid="r6h-${short}-1000-s${seed}${tag}"
    python3 -m src.harness --gym "$gym" --ticks 1000 --seed "$seed" \
      --config as-written --run-id "$rid" \
      > "runs/${rid}.launch.log" 2>&1
    echo "run  $rid exit=$?"
    python3 -m src.analysis "runs/${rid}" \
      > "runs/${rid}/analysis.log" 2>&1
    echo "anal $rid exit=$?"
  done
done
echo ALL-DONE
