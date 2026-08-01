# One-off summary computation for the truncated ow-20k-s3 run.
# Computes completed-tick span, creation counts in first/last 2000
# completed ticks, and prediction success over first/last quarters of
# the COMPLETED span (the stock report quarters the configured 20000).
import json
import sys

sys.path.insert(0, "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment")
from src.analysis import _load_run, _registry_maps, _prediction_rows, _prediction_agg

run_dir = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs/ow-20k-s3"
config, events, truth = _load_run(run_dir)
sigma, r_f, quant = _registry_maps(config)

last_event_tick = max(e["tick"] for e in events)
last_truth_tick = max(t["tick"] for t in truth)
print("last_event_tick", last_event_tick, "last_truth_tick", last_truth_tick)

# completed ticks = last learner tick present in events
T = last_event_tick

nov = [e["tick"] for e in events if e["ev"] == "novelty_won"]
first2k = sum(1 for t in nov if t <= 2000)
last2k = sum(1 for t in nov if t > T - 2000)
print("novelty_won total", len(nov), "first2k", first2k,
      "last2k(ticks %d-%d)" % (T - 2000 + 1, T), last2k)

rows = _prediction_rows(events, sigma)
q = T / 4.0
firstq = [r for r in rows if r["tick"] <= q]
lastq = [r for r in rows if r["tick"] > 3 * q]
agg_f = _prediction_agg(firstq)
agg_l = _prediction_agg(lastq)
print("pred first quarter (ticks 1-%d): success %s n_scored %d" %
      (int(q), agg_f["success"], agg_f["n_scored"]))
print("pred last quarter (ticks %d-%d): success %s n_scored %d" %
      (int(3 * q) + 1, T, agg_l["success"], agg_l["n_scored"]))

agg_all = _prediction_agg(rows)
print("pred cumulative: success %s n_scored %d by_rung %s" %
      (agg_all["success"], agg_all["n_scored"],
       json.dumps(agg_all["by_rung"])))

# structure counts
from collections import Counter
c = Counter(e["ev"] for e in events)
print("event counts:", json.dumps({k: c[k] for k in sorted(c)}))
