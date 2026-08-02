#!/bin/bash
# Round 6 AUTHOR TRACE DEMOS (round-6 brief job 2): four small diverse
# trace-enabled as-written runs for hand review. Launched only after
# the r6h health matrix passed. Analysis runs after each so the phase
# tables are available next to the trace.
cd "$(dirname "$0")"
run_one () {
  gym="$1"; seed="$2"; ticks="$3"; rid="$4"
  python3 -m src.harness --gym "$gym" --ticks "$ticks" --seed "$seed" \
    --config as-written --trace --run-id "$rid" \
    > "runs/${rid}.launch.log" 2>&1
  echo "run  $rid exit=$?"
  python3 -m src.analysis "runs/${rid}" \
    > "runs/${rid}/analysis.log" 2>&1
  echo "anal $rid exit=$?"
}
run_one gridcreatures 1 400 trace-gridcreatures-s1
run_one gridcreatures 7 400 trace-gridcreatures-s7
run_one objectworld  5 400 trace-objectworld-s5
run_one mule-insight 1 600 trace-mule-insight-s1
echo ALL-DONE
