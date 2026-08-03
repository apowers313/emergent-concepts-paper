#!/bin/bash
# Round 8 D5 switch validation matrix (post-edit build):
#   default arm (per-bucket): r8-pb-<gym>-800-s1  -- must be
#     byte-identical (events/ontology/truth) to the round-7 build
#     smokes (r7-<gym>-800-s1 / r8-base-mule-800-s1);
#   strict arm: r8-strict-<gym>-800-s1 plus determinism twin -det.
cd "$(dirname "$0")"
for gym in mule mule-insight gridcreatures; do
  short=$gym
  [ "$gym" = mule-insight ] && short=mi
  [ "$gym" = gridcreatures ] && short=gc
  rid="r8-pb-${short}-800-s1"
  python3 -m src.harness --gym "$gym" --ticks 800 --seed 1 \
    --config as-written --dedup per-bucket --run-id "$rid" \
    > "runs/${rid}.launch.log" 2>&1
  echo "done $rid exit=$?"
  for tag in "" "-det"; do
    rid="r8-strict-${short}-800-s1${tag}"
    python3 -m src.harness --gym "$gym" --ticks 800 --seed 1 \
      --config as-written --dedup strict --run-id "$rid" \
      > "runs/${rid}.launch.log" 2>&1
    echo "done $rid exit=$?"
  done
done
echo ALL-DONE
