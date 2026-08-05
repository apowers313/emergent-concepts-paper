"""Wave-1 objectworld s1 anomaly probes for the wave evaluator:
hierarchy narrative over time, consolidation shapes (full merges?),
monitor verdict mix, prediction-vs-baseline trend, cost trend.
Pure read-only over retained artifacts.

Usage: PYTHONHASHSEED=0 python3 tmp/anomaly-probe-w1-ow-s1.py
"""
import json
import os
from collections import Counter, defaultdict

BASE = "/home/apowers/Projects/emergent-concepts-paper/experiments/abstraction-experiment"
RUN = os.path.join(BASE, "runs", "wave1-objectworld-t20000-s1")
TWIN = os.path.join(BASE, "runs", "wave1-objectworld-t20000-s1-bflat")
NBINS = 10
TICKS = 20000
BIN = TICKS // NBINS

STRUCT = ["novelty_won", "fresh_child_born", "hoist", "adoption",
          "eviction", "devolve", "dissolution", "merge", "split",
          "bifurcation", "rollup_fired", "consolidation_fired",
          "context_acquired"]
MON = ["monitor_fired", "context_monitor_fired", "pair_nominated",
       "pair_channel_certified", "pair_monitor_closed", "rearbitration",
       "challenge_died"]


def bins_of(path):
    struct = defaultdict(Counter)   # bin -> ev -> n
    mon = defaultdict(Counter)
    shapes = Counter()              # (ev-shape) totals
    shape_bins = defaultdict(Counter)
    closed_reasons = Counter()
    merge_routes = Counter()
    tiers = defaultdict(Counter)    # ev -> tier -> n
    full_merges = []
    pred = defaultdict(lambda: [0, 0])  # bin -> [confirmed, scored]
    with open(os.path.join(path, "events.jsonl")) as f:
        for line in f:
            e = json.loads(line)
            ev = e.get("ev")
            b = min((max(e.get("tick", 1), 1) - 1) // BIN, NBINS - 1)
            if ev in STRUCT:
                struct[b][ev] += 1
                if "tier" in e:
                    tiers[ev][e["tier"]] += 1
            if ev in MON:
                mon[b][ev] += 1
            if ev == "consolidation_fired":
                shapes[e.get("shape")] += 1
                shape_bins[b][e.get("shape")] += 1
                if e.get("shape") == "full_merge":
                    full_merges.append(e)
            if ev == "pair_monitor_closed":
                closed_reasons[e.get("reason")] += 1
            if ev == "merge_test":
                merge_routes[e.get("route", e.get("outcome", "?"))] += 1
            if ev == "prediction_resolved":
                # per-channel statuses; expired excluded per IC-18
                for ch in e.get("channels", []):
                    st = ch.get("status")
                    if st in ("confirmed", "failed"):
                        pred[b][1] += 1
                        if st == "confirmed":
                            pred[b][0] += 1
    return struct, mon, shapes, shape_bins, closed_reasons, \
        merge_routes, tiers, full_merges, pred


def show(path, tag):
    print("=" * 70)
    print(tag, path)
    (struct, mon, shapes, shape_bins, closed, routes, tiers,
     fulls, pred) = bins_of(path)
    print("-- structural events per {}-tick bin".format(BIN))
    keys = [k for k in STRUCT if any(struct[b][k] for b in range(NBINS))]
    print("bin_end " + " ".join("{:>12s}".format(k[:12]) for k in keys))
    for b in range(NBINS):
        print("{:7d} ".format((b + 1) * BIN) +
              " ".join("{:>12d}".format(struct[b][k]) for k in keys))
    print("-- tier split: " + json.dumps(
        {k: dict(v) for k, v in tiers.items()}))
    print("-- consolidation shapes: " + json.dumps(dict(shapes)))
    print("-- consolidation shapes by bin:")
    for b in range(NBINS):
        if shape_bins[b]:
            print("   bin_end {}: {}".format((b + 1) * BIN,
                                             dict(shape_bins[b])))
    print("-- FULL MERGES: {}".format(len(fulls)))
    for e in fulls[:20]:
        print("   " + json.dumps(e)[:200])
    print("-- monitor events per bin")
    mkeys = [k for k in MON if any(mon[b][k] for b in range(NBINS))]
    print("bin_end " + " ".join("{:>12s}".format(k[:12]) for k in mkeys))
    for b in range(NBINS):
        print("{:7d} ".format((b + 1) * BIN) +
              " ".join("{:>12d}".format(mon[b][k]) for k in mkeys))
    print("-- pair_monitor_closed reasons: " + json.dumps(dict(closed)))
    print("-- merge_test routes: " + json.dumps(dict(routes)))
    print("-- prediction confirm rate per bin")
    for b in range(NBINS):
        c, n = pred[b]
        print("   bin_end {}: {:.4f} over {}".format(
            (b + 1) * BIN, c / n if n else float("nan"), n))
    tot_c = sum(v[0] for v in pred.values())
    tot_n = sum(v[1] for v in pred.values())
    print("   cumulative: {:.4f} over {}".format(
        tot_c / tot_n if tot_n else float("nan"), tot_n))
    print("-- timing windows (cost trend)")
    tpath = os.path.join(path, "timing.jsonl")
    if os.path.exists(tpath):
        rows = [json.loads(l) for l in open(tpath)]
        for r in rows:
            print("   tick {:6d}: {:6.2f} t/s, concepts {}, contexts {},"
                  " transforms {}, rel_nodes {}, c_parents {},"
                  " ctx_parents {}".format(
                      r.get("window_end_tick", -1),
                      r.get("ticks_per_sec", -1),
                      r.get("live_concepts", -1),
                      r.get("live_contexts", -1),
                      r.get("live_transforms", -1),
                      r.get("relationship_nodes", -1),
                      r.get("concept_parents", -1),
                      r.get("context_parents", -1)))


show(RUN, "AS-WRITTEN")
if os.path.exists(os.path.join(TWIN, "events.jsonl")):
    show(TWIN, "B-FLAT TWIN")
