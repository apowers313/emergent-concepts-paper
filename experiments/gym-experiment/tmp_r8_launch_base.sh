#!/bin/bash
# Round 8 switch-inertness baselines: 800-tick as-written PER-BUCKET
# smokes on the PRE-EDIT (round-7 gate-cleared) build. The post-edit
# default-arm smokes must be byte-identical to these (events.jsonl,
# ontology.json, truth.jsonl).
cd "$(dirname "$0")"
for gym in mule mule-insight gridcreatures; do
  short=$gym
  [ "$gym" = mule-insight ] && short=mi
  [ "$gym" = gridcreatures ] && short=gc
  rid="r8-base-${short}-800-s1"
  python3 -m src.harness --gym "$gym" --ticks 800 --seed 1 \
    --config as-written --run-id "$rid" \
    > "runs/${rid}.launch.log" 2>&1
  echo "done $rid exit=$?"
done
echo ALL-DONE
