# Wave-2 analysis: runs/wave2-objectworld-s1-b-flat (the manifest's
# wave2-objectworld-t10000-s1-bflat slot). PYTHONHASHSEED=0.
# Computes the run-owner census the evaluator will re-derive:
# ticks, pace/M trajectory vs the wall model, event census,
# consolidation shapes (certified full merges), hierarchy timeline,
# prediction provenance shares, context trajectory.
import json
import collections
import os

RUN = "runs/wave2-objectworld-s1-b-flat"

print("== timing / cost trajectory ==")
timing = []
with open(os.path.join(RUN, "timing.jsonl")) as f:
    for line in f:
        timing.append(json.loads(line))
total_s = 0.0
for w in timing:
    total_s += w["seconds"]
    print("t={:>6} pace={:>6.2f} t/s  M={} (conc {} ctx {} rel {})  "
          "c_par={} x_par={}".format(
              w["window_end_tick"], w["ticks_per_sec"],
              w["live_concepts"] + w["live_contexts"]
              + w["relationship_nodes"],
              w["live_concepts"], w["live_contexts"],
              w["relationship_nodes"],
              w["concept_parents"], w["context_parents"]))
if timing:
    last = timing[-1]
    print("observed span (last window end): {}".format(
        last["window_end_tick"]))
    print("cumulative wall: {:.0f} s ({:.2f} h); cum pace {:.2f} t/s".format(
        total_s, total_s / 3600.0,
        last["window_end_tick"] / total_s if total_s else 0.0))
    print("manifest expected wall: 1415 s (0.39 h); cap 10800 s")
    print("wave-1 ow b-flat precedent: 13.1 -> 0.29 t/s, 16k in 20668 s")

print()
print("== event census ==")
kinds = collections.Counter()
prov = collections.Counter()
first_emission_prov = collections.Counter()
seen_chain_first = set()
shapes = collections.Counter()
starved_shapes = collections.Counter()
first_parent_tick = None
hoist_events = []
full_merges = []
max_tick = 0
with open(os.path.join(RUN, "events.jsonl")) as f:
    for line in f:
        e = json.loads(line)
        k = e["ev"]
        kinds[k] += 1
        t = e.get("tick", 0)
        if isinstance(t, int) and t > max_tick:
            max_tick = t
        if k == "prediction_emitted":
            cid = e.get("chain_id")
            first = cid is not None and cid not in seen_chain_first
            if first:
                seen_chain_first.add(cid)
            for ch in e.get("channels", []):
                p = ch.get("provenance", "MISSING")
                prov[p] += 1
                if first:
                    first_emission_prov[p] += 1
        elif k == "consolidation_fired":
            sh = e.get("shape", "?")
            shapes[sh] += 1
            if e.get("starved"):
                starved_shapes[sh] += 1
            if sh == "full_merge":
                full_merges.append((t, line[:200]))
            if sh == "hoist" and first_parent_tick is None:
                first_parent_tick = t
        elif k in ("hoist_executed", "hoist"):
            hoist_events.append(t)
            if first_parent_tick is None:
                first_parent_tick = t
for k, v in sorted(kinds.items(), key=lambda x: -x[1]):
    print(v, k)
print("max event tick:", max_tick)

print()
print("== consolidation / merge face ==")
print("consolidation_fired shapes:", dict(shapes))
print("  of which starved:", dict(starved_shapes))
print("certified FULL MERGE count:", len(full_merges))
for t, s in full_merges[:10]:
    print("  ", t, s)
print("(b-flat design note: pair monitors + abstraction disabled; "
      "carried-learner 'merge'/'bifurcation' events are the flat "
      "confusion route, not certified merges)")

print()
print("== hierarchy formation ==")
print("first parent tick (hoist):", first_parent_tick)
if timing:
    print("concept_parents at end:", timing[-1]["concept_parents"],
          "; context_parents at end:", timing[-1]["context_parents"])
    trend = [(w["window_end_tick"], w["concept_parents"],
              w["context_parents"]) for w in timing]
    print("parents per window:", trend)

print()
print("== prediction provenance ==")
tot = sum(prov.values())
print("channel emissions by provenance:", dict(prov), "total", tot)
if tot:
    for p, v in prov.items():
        print("  {} share: {:.4f}".format(p, v / tot))
print("first-emission-per-chain provenance:", dict(first_emission_prov))
print("chains with a first emission:", len(seen_chain_first))

print()
print("== ontology end state ==")
onto_path = os.path.join(RUN, "ontology.json")
if os.path.exists(onto_path):
    with open(onto_path) as f:
        onto = json.load(f)
    for key in ("concepts", "contexts"):
        if key in onto:
            items = onto[key]
            n = len(items)
            with_parent = 0
            if isinstance(items, dict):
                vals = items.values()
            else:
                vals = items
            for c in vals:
                if isinstance(c, dict) and c.get("parent_link"):
                    with_parent += 1
            print("{}: {} ({} with parent_link)".format(
                key, n, with_parent))
else:
    print("ontology.json missing (crash or still running)")
print("TRUNCATION-NOTE.md present:",
      os.path.exists(os.path.join(RUN, "TRUNCATION-NOTE.md")))
