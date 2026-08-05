# Wave-1 mule s1 probe: run-owner evidence extraction for the wave
# evaluator (charter 2.4: evaluator re-derives; this file is a probe,
# not a verdict). PYTHONHASHSEED=0. ASCII only.
import json
import sys
import collections

RUN = sys.argv[1] if len(sys.argv) > 1 else (
    "runs/wave1-mule-t20000-s1")

STRUCT = ["hoist", "adoption", "dissolution", "eviction", "devolve",
          "channel_hoisted", "fresh_child_born", "novelty_won",
          "override_born", "override_retired", "context_acquired",
          "context_birth_by_monitor", "bifurcation", "rearbitration"]
QW = 2500  # 8 windows over 20k ticks

per_win = collections.defaultdict(collections.Counter)
shapes = collections.Counter()
shapes_by_half = collections.defaultdict(collections.Counter)
full_merges = []
closed = collections.Counter()
cert = collections.Counter()
cert_by_half = collections.defaultdict(collections.Counter)
merge_test = collections.Counter()
mfires = []
cmfires = []
nominated = 0
nominated_by_win = collections.Counter()
pred = collections.defaultdict(lambda: [0, 0])   # win -> [ok, n]
last_tick = 0
consol_ticks = []

with open(RUN + "/events.jsonl") as f:
    for line in f:
        e = json.loads(line)
        ev = e["ev"]
        t = e.get("tick", 0)
        last_tick = max(last_tick, t)
        w = min(t // QW, 7)
        h = 0 if t <= 10000 else 1
        if ev in STRUCT:
            per_win[w][ev] += 1
        elif ev == "consolidation_fired":
            key = "{}:{}".format(e.get("tier"), e.get("shape"))
            shapes[key] += 1
            shapes_by_half[h][key] += 1
            consol_ticks.append((t, e.get("tier"), e.get("shape"),
                                 e.get("starved")))
            if e.get("shape") == "full_merge":
                full_merges.append(e)
        elif ev == "pair_monitor_closed":
            closed[e.get("reason") or e.get("outcome")] += 1
        elif ev == "pair_channel_certified":
            s = e.get("state") or e.get("verdict")
            cert[s] += 1
            cert_by_half[h][s] += 1
        elif ev == "merge_test":
            merge_test[(e.get("verdict"), e.get("tier"))] += 1
        elif ev == "monitor_fired":
            mfires.append(t)
        elif ev == "context_monitor_fired":
            cmfires.append(t)
        elif ev == "pair_nominated":
            nominated += 1
            nominated_by_win[w] += 1
        elif ev == "prediction_resolved":
            ok = e.get("confirmed")
            if ok is None:
                ok = e.get("success")
            if ok is not None:
                pred[w][1] += 1
                if ok:
                    pred[w][0] += 1

print("last_tick", last_tick)
print()
print("== structural events per 2500-tick window (hierarchy narrative) ==")
hdr = ["win"] + STRUCT
print(" ".join(hdr))
for w in range(8):
    print(" ".join([str(w)] + [str(per_win[w].get(k, 0))
                               for k in STRUCT]))
print()
print("== consolidation_fired shapes (tier:shape) ==", dict(shapes))
print("  first half (<=10k):", dict(shapes_by_half[0]))
print("  second half (>10k):", dict(shapes_by_half[1]))
print("  FULL MERGES:", len(full_merges))
for e in full_merges[:20]:
    print("   ", e)
print()
print("== pair monitors ==")
print("  nominated", nominated, "by window",
      [nominated_by_win.get(w, 0) for w in range(8)])
print("  closed reasons", dict(closed))
print("  channel certifications", dict(cert))
print("   first half:", dict(cert_by_half[0]),
      " second half:", dict(cert_by_half[1]))
print("  merge_test verdicts", dict(merge_test))
print("  identity monitor_fired n={} ticks(first 10)={}".format(
    len(mfires), mfires[:10]))
print("  context_monitor_fired n={} ticks(first 10)={}".format(
    len(cmfires), cmfires[:10]))
print()
print("== prediction resolved success by window ==")
for w in range(8):
    ok, n = pred[w]
    print("  win {} n={} success={}".format(
        w, n, round(ok / n, 4) if n else None))
print()
print("== consolidation timeline (tick, tier, shape, starved) ==")
for row in consol_ticks:
    print("  ", row)
print()
print("== timing.jsonl (cost trend) ==")
with open(RUN + "/timing.jsonl") as f:
    for line in f:
        r = json.loads(line)
        print("  tick {} t/s {} concepts {} contexts {} transforms {} "
              "cparents {}".format(
                  r["window_end_tick"], r["ticks_per_sec"],
                  r.get("live_concepts"), r.get("live_contexts"),
                  r.get("live_transforms"), r.get("concept_parents")))
