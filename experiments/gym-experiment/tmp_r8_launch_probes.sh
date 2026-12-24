#!/bin/bash
# Round 8 strict-arm monitor-supply probes (pure-logging replay probes;
# BUG-16: PYTHONHASHSEED=0 exported in the PARENT env).
cd "$(dirname "$0")"
export PYTHONHASHSEED=0
for gym in mule mule-insight; do
  short=$gym
  [ "$gym" = mule-insight ] && short=mi
  rid="r8-strict-${short}-800-s1-probe"
  python3 tmp_r8_monitor_probe.py "$gym" 800 "$rid" strict \
    > "runs/${rid}.probe.log" 2>&1
  echo "done $rid exit=$?"
done
echo ALL-DONE
