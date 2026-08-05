"""Wave-1 anomaly probe for runs/wave1-gridcreatures-t20000-s2.

Read-only over retained artifacts (events.jsonl, timing.jsonl,
ontology.json). Produces the per-bin narrative the wave evaluator
needs: hierarchy event trajectory, consolidation shapes (certified
full merges?), monitor verdict mix / false-fire pressure, prediction
channel-outcome trend, and cost trend. ASCII only. numpy-free.

Usage: PYTHONHASHSEED=0 python3 tmp/w1-gc-s2-probe.py <run_dir> [bin]
"""
import json
import sys
import collections

run_dir = sys.argv[1]
BIN = int(sys.argv[2]) if len(sys.argv) > 2 else 2000

struct_evs = ["hoist", "adoption", "dissolution", "eviction", "devolve",
              "fresh_child_born", "override_born", "override_retired",
              "channel_hoisted", "context_acquired", "novelty_won",
              "challenge_died", "context_monitor_fired",
              "context_birth_by_monitor", "edge_acquired",
              "transform_acquired", "pair_nominated",
              "pair_monitor_closed"]

bins = collections.defaultdict(lambda: collections.Counter())
shape_bins = collections.defaultdict(lambda: collections.Counter())
verdict_bins = collections.defaultdict(lambda: collections.Counter())
pred_bins = collections.defaultdict(lambda: collections.Counter())
close_reasons = collections.Counter()
tier_struct = collections.defaultdict(lambda: collections.Counter())
full_merges = []
merged_verdicts = []
last_tick = 0
open_pairs = collections.Counter()  # tier -> nominated - closed

with open(run_dir + "/events.jsonl") as f:
    for line in f:
        d = json.loads(line)
        ev = d.get("ev")
        t = d.get("tick", 0)
        last_tick = max(last_tick, t)
        b = t // BIN
        if ev in struct_evs:
            bins[b][ev] += 1
            tier = d.get("tier")
            if tier:
                tier_struct[tier][ev] += 1
            if ev == "pair_nominated":
                open_pairs[d.get("tier", "?")] += 1
            if ev == "pair_monitor_closed":
                open_pairs[d.get("tier", "?")] -= 1
                close_reasons[d.get("reason", "?")] += 1
        elif ev == "consolidation_fired":
            shape = d.get("shape", "?")
            shape_bins[b][(d.get("tier", "?"), shape)] += 1
            if shape not in ("deferred", "hoist", "dissolution"):
                full_merges.append(d)
        elif ev == "merge_test":
            verdict_bins[b][(d.get("route", "?"), d.get("verdict", "?"))] += 1
            if d.get("verdict") == "merged":
                merged_verdicts.append(d)
        elif ev == "prediction_resolved":
            for ch in d.get("channels", []):
                pred_bins[b][ch.get("status", "?")] += 1

print("last_tick", last_tick)
print()
print("== hierarchy / structural events per %d-tick bin ==" % BIN)
cols = ["hoist", "adoption", "dissolution", "eviction", "devolve",
        "fresh_child_born", "override_born", "channel_hoisted",
        "context_acquired", "pair_nominated", "pair_monitor_closed"]
print("bin_start " + " ".join("%s" % c for c in cols))
for b in sorted(set(list(bins) + list(shape_bins) + list(pred_bins))):
    print("%8d " % (b * BIN) +
          " ".join("%d" % bins[b][c] for c in cols))
print()
print("== consolidation_fired shapes per bin (tier, shape) ==")
for b in sorted(shape_bins):
    print(b * BIN, dict(shape_bins[b]))
print()
print("NON-deferred/hoist/dissolution shapes (certified full merges?):",
      len(full_merges))
for d in full_merges[:10]:
    print("  ", json.dumps(d)[:200])
print()
print("== merge_test verdict mix per bin (route, verdict) ==")
for b in sorted(verdict_bins):
    print(b * BIN, dict(verdict_bins[b]))
print("total 'merged' merge_test verdicts:", len(merged_verdicts))
for d in merged_verdicts[:5]:
    print("  ", json.dumps(d)[:200])
print()
print("== pair monitor close reasons ==", dict(close_reasons))
print("== open pair monitors at end (nominated-closed) ==",
      dict(open_pairs))
print()
print("== per-tier structural totals ==")
for tier in tier_struct:
    print(tier, dict(tier_struct[tier]))
print()
print("== prediction channel outcomes per bin ==")
print("bin_start confirmed failed expired confirm_rate(conf/(conf+fail))"
      " coverage(resolved_nonexpired_share)")
for b in sorted(pred_bins):
    c = pred_bins[b]["confirmed"]
    fl = pred_bins[b]["failed"]
    ex = pred_bins[b]["expired"]
    tot = c + fl + ex
    cr = c / (c + fl) if (c + fl) else float("nan")
    cov = (c + fl) / tot if tot else float("nan")
    print("%8d %9d %6d %7d %.4f %.4f" % (b * BIN, c, fl, ex, cr, cov))
print()
print("== cost trend (timing.jsonl) ==")
with open(run_dir + "/timing.jsonl") as f:
    rows = [json.loads(x) for x in f]
step = max(1, len(rows) // 20)
for r in rows[::step] + ([rows[-1]] if rows else []):
    print("tick %6d  %6.2f t/s  concepts %4d contexts %4d "
          "transforms %5d rel_nodes %6d cpar %3d xpar %3d" % (
              r["window_end_tick"], r["ticks_per_sec"],
              r["live_concepts"], r["live_contexts"],
              r["live_transforms"], r["relationship_nodes"],
              r.get("concept_parents", -1), r.get("context_parents", -1)))
