#!/bin/bash
cd "$(dirname "$0")"
python3 -m src.harness --gym gridcreatures --ticks 300 --seed 1 \
  --run-id r6-trace-gc-300-s1 --trace > runs/r6-trace-gc-300-s1.launch.log 2>&1
python3 -m src.analysis runs/r6-trace-gc-300-s1 > runs/r6-trace-gc-300-s1/analysis.log 2>&1
echo DONE > runs/r6-trace-launch.done
