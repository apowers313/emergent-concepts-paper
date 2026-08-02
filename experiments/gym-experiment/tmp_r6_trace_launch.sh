#!/bin/bash
# R6-T-3 validation: 300-tick GC trace run + untraced twin (byte-identity).
cd "$(dirname "$0")"
python3 -m src.harness --gym gridcreatures --ticks 300 --seed 1 \
  --run-id r6-trace-gc-300-s1 --trace > runs/r6-trace-gc-300-s1.launch.log 2>&1
python3 -m src.harness --gym gridcreatures --ticks 300 --seed 1 \
  --run-id r6-trace-gc-300-s1-notrace > runs/r6-trace-gc-300-s1-notrace.launch.log 2>&1
echo DONE > runs/r6-trace-launch.done
