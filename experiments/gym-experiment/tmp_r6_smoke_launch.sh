#!/bin/bash
# Round 6 as-written smoke matrix (R6-C-5): 800-tick runs of all four
# gyms under --config as-written, plus a determinism twin each.
cd "$(dirname "$0")"
for gym in gridcreatures objectworld mule mule-insight; do
  short=$gym
  [ "$gym" = gridcreatures ] && short=gc
  [ "$gym" = objectworld ] && short=ow
  [ "$gym" = mule-insight ] && short=mi
  for tag in "" "-det"; do
    rid="r6-${short}-800-s1${tag}"
    python3 -m src.harness --gym "$gym" --ticks 800 --seed 1 \
      --config as-written --run-id "$rid" \
      > "runs/${rid}.launch.log" 2>&1
    echo "done $rid exit=$?"
  done
done
echo ALL-DONE
