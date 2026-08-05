# Wave-2 twin analysis probe: runs/wave2-gridcreatures-t16000-s1-bflat
# Owned by the wave-2 gc-s1 b-flat run owner (2026-08-05). ASCII only.
# Computes, from retained artifacts only, the twin-side quantities the
# adversarial evaluator needs: b-flat guarantee checks (zero merges,
# zero parents, zero inherited provenance), context-tier trajectory,
# cost trend vs the registered wall model, and provenance census.
import json
import sys
import collections

RD = "runs/wave2-gridcreatures-t16000-s1-bflat"

# ---- timing / cost -------------------------------------------------
windows = [json.loads(l) for l in open(RD + "/timing.jsonl")]
total_secs = sum(w["seconds"] for w in windows)
last_tick = max(w["window_end_tick"] for w in windows) if windows else 0
print("WINDOWS n=%d observed_last_window_tick=%d total_seconds=%.1f" %
      (len(windows), last_tick, total_secs))
for w in windows:
    print("  tick=%6d t/s=%7.2f concepts=%4d contexts=%5d transforms=%6d "
          "relnodes=%6d cparents=%d xparents=%d" %
          (w["window_end_tick"], w["ticks_per_sec"], w["live_concepts"],
           w["live_contexts"], w["live_transforms"],
           w["relationship_nodes"], w["concept_parents"],
           w["context_parents"]))
first = windows[0]["ticks_per_sec"] if windows else 0.0
lastp = windows[-1]["ticks_per_sec"] if windows else 0.0
print("PACE first_window=%.2f last_window=%.2f decay_ratio=%.2f "
      "planned_wall_s=854 (registration row 8)" %
      (first, lastp, (first / lastp if lastp else float("inf"))))

# ---- events census -------------------------------------------------
ev_census = collections.Counter()
prov = collections.Counter()
prov_first = collections.Counter()   # provenance on chain FIRST emission
seen_chain = set()
consolidation_shapes = collections.Counter()
parent_events = []
observed_max_tick = 0
n_pred_emitted = 0
first_parent_tick = None
for line in open(RD + "/events.jsonl"):
    e = json.loads(line)
    ev = e.get("ev", "?")
    ev_census[ev] += 1
    t = e.get("tick", 0)
    if t > observed_max_tick:
        observed_max_tick = t
    if ev == "prediction_emitted":
        n_pred_emitted += 1
        cid = e.get("chain_id")
        firstemit = cid not in seen_chain
        seen_chain.add(cid)
        for ch in e.get("channels", []):
            p = ch.get("provenance", "MISSING")
            prov[p] += 1
            if firstemit:
                prov_first[p] += 1
    elif ev == "consolidation_fired":
        consolidation_shapes[(e.get("shape"),
                              bool(e.get("starved")))] += 1
    elif ev in ("hoist", "hoist_applied", "parent_created",
                "fresh_child_born", "channel_hoist"):
        parent_events.append((t, ev))
        if first_parent_tick is None:
            first_parent_tick = t

print("OBSERVED max event tick = %d" % observed_max_tick)
print("EVENT CENSUS:")
for k, v in ev_census.most_common():
    print("  %-24s %d" % (k, v))
print("CONSOLIDATION SHAPES (shape, starved): %s" %
      (dict(consolidation_shapes) or "NONE (expected under b-flat)"))
print("PARENT/HOIST EVENTS: %d first_tick=%s" %
      (len(parent_events), first_parent_tick))
tot_prov = sum(prov.values())
print("PROVENANCE CENSUS over %d emissions, %d channel slots:" %
      (n_pred_emitted, tot_prov))
for k, v in prov.most_common():
    print("  %-10s %8d  (%.4f)" % (k, v, v / max(tot_prov, 1)))
print("PROVENANCE ON FIRST EMISSION PER CHAIN (%d chains): %s" %
      (len(seen_chain), dict(prov_first)))
inh = prov.get("inherited", 0)
print("B-FLAT GUARANTEE inherited_emissions=%d (MUST be 0)" % inh)

# ---- merges at both tiers ------------------------------------------
merges = ev_census.get("merge", 0)
full_merges = sum(v for (shape, s), v in consolidation_shapes.items()
                  if shape == "full_merge")
print("CERTIFIED FULL MERGES (consolidation_fired shape=full_merge): %d"
      % full_merges)
print("CARRIED-MACHINERY (confusion-route) merge events: %d" % merges)

# ---- ontology final state ------------------------------------------
ont = json.load(open(RD + "/ontology.json"))
def _n(x):
    return len(x) if isinstance(x, (list, dict)) else x
for key in sorted(ont.keys()):
    v = ont[key]
    if isinstance(v, (int, float, str, bool)) or v is None:
        print("ONT %-32s %s" % (key, v))
    else:
        print("ONT %-32s len=%d" % (key, _n(v)))

# concept/context parent links in final ontology
def parent_count(nodes):
    n = 0
    if isinstance(nodes, dict):
        nodes = nodes.values()
    for c in nodes or []:
        if isinstance(c, dict) and c.get("parent_link"):
            n += 1
    return n
for key in ("concepts", "contexts"):
    if key in ont:
        print("ONT %s with parent_link: %d" % (key, parent_count(ont[key])))

# ---- context-tier trajectory ---------------------------------------
ctx_births = ev_census.get("context_acquired", 0)
print("CONTEXT TIER: context_acquired=%d final_live=%s trajectory=%s" %
      (ctx_births,
       windows[-1]["live_contexts"] if windows else "?",
       [w["live_contexts"] for w in windows]))
print("CONCEPT trajectory=%s" % [w["live_concepts"] for w in windows])
