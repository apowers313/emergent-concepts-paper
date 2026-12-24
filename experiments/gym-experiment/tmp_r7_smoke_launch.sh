#!/bin/bash
# Round 7 validation matrix (BUG-14/15 fixes + AN-1 rows):
#   800-tick as-written smokes of mule, mule-insight, gridcreatures,
#   each with a determinism twin; then instrumented monitor probes for
#   mule and mule-insight (PYTHONHASHSEED=0 in the PARENT env, BUG-16).
cd "$(dirname "$0")"
for gym in mule mule-insight gridcreatures; do
  short=$gym
  [ "$gym" = mule-insight ] && short=mi
  [ "$gym" = gridcreatures ] && short=gc
  for tag in "" "-det"; do
    rid="r7-${short}-800-s1${tag}"
    python3 -m src.harness --gym "$gym" --ticks 800 --seed 1 \
      --config as-written --run-id "$rid" \
      > "runs/${rid}.launch.log" 2>&1
    echo "done $rid exit=$?"
  done
done
for gym in mule mule-insight; do
  short=$gym
  [ "$gym" = mule-insight ] && short=mi
  rid="r7-${short}-800-s1-probe"
  PYTHONHASHSEED=0 python3 tmp_r7_monitor_probe.py "$gym" 800 "$rid" \
    > "runs/${rid}.probe.log" 2>&1
  echo "done $rid exit=$?"
done
echo ALL-DONE
