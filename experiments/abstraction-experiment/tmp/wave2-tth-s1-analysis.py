# Wave-2 threetier-hard s1 as-written -- run-owner analysis probe.
# Covers the evaluator watch list for this run: consolidation shape
# census + certified FULL MERGE count (Qa), hierarchy formation
# timeline (Qb), inherited-provenance emission share (Qc), context-tier
# trajectory, cost trend vs the wall model. PYTHONHASHSEED=0.
# Output is informational; KPI verdicts come from src.kpi only.
import json
import sys
import collections

RD = sys.argv[1] if len(sys.argv) > 1 else (
    "runs/wave2-threetier-hard-s1-as-written")

def events(path):
    with open(path) as f:
        for line in f:
            yield json.loads(line)

print("== run dir:", RD)

# ---- config / span ----
cfg = json.load(open(RD + "/config.json"))
print("config:", json.dumps(cfg)[:400])

# ---- timing: cost trend, hierarchy counts per window ----
windows = [json.loads(l) for l in open(RD + "/timing.jsonl")]
total_s = sum(w["seconds"] for w in windows)
last = windows[-1]
print("\n== TIMING: {} windows, observed last tick {}, total wall {:.0f} s"
      .format(len(windows), last["window_end_tick"], total_s))
print("window pace t/s: first {:.2f} min {:.2f} last {:.2f}".format(
    windows[0]["ticks_per_sec"],
    min(w["ticks_per_sec"] for w in windows),
    windows[-1]["ticks_per_sec"]))
step = max(1, len(windows) // 12)
print("tick  t/s   conc ctx  trans  reln  cpar xpar")
for w in windows[::step] + ([last] if (len(windows) - 1) % step else []):
    print("{:>6} {:>6.2f} {:>5} {:>4} {:>6} {:>6} {:>4} {:>4}".format(
        w["window_end_tick"], w["ticks_per_sec"], w["live_concepts"],
        w["live_contexts"], w["live_transforms"],
        w["relationship_nodes"], w["concept_parents"],
        w["context_parents"]))

# ---- event pass ----
shape = collections.Counter()          # (tier, shape, starved)
cert = collections.Counter()           # (tier, state)
struct = collections.Counter()         # structural events by name
first_hoist = {}                       # tier -> tick
hoist_ticks = {"concept": [], "context": []}
dissolution_ticks = []
devolve_ticks = []
full_merge_events = []
ctx_acquired = []
prov = collections.Counter()           # provenance of channel emissions
prov_by_half = [collections.Counter(), collections.Counter()]
first_emis_inherited = 0
first_emis_total = 0
seen_chain = set()
nom = collections.Counter()            # (tier) pair nominations
closed = collections.Counter()         # (tier, reason)
n_ticks_cfg = cfg.get("ticks", 60000)
half_tick = None  # set after span known; use last window end
span = last["window_end_tick"]
half_tick = span / 2.0

for e in events(RD + "/events.jsonl"):
    ev = e["ev"]
    if ev == "prediction_emitted":
        first = e["chain_id"] not in seen_chain
        if first:
            seen_chain.add(e["chain_id"])
            first_emis_total += 1
        got_inh = False
        h = 0 if e["tick"] <= half_tick else 1
        for ch in e["channels"]:
            p = ch.get("provenance", "own")
            prov[p] += 1
            prov_by_half[h][p] += 1
            if p == "inherited":
                got_inh = True
        if first and got_inh:
            first_emis_inherited += 1
    elif ev == "consolidation_fired":
        shape[(e["tier"], e["shape"], bool(e.get("starved")))] += 1
        if e["shape"] == "full_merge":
            full_merge_events.append(e)
    elif ev == "pair_channel_certified":
        cert[(e["tier"], e["state"])] += 1
    elif ev == "hoist":
        t = e.get("tier", "concept")
        hoist_ticks.setdefault(t, []).append(e["tick"])
        first_hoist.setdefault(t, e["tick"])
        struct["hoist:" + t] += 1
    elif ev == "dissolution":
        dissolution_ticks.append(e["tick"])
        struct[ev] += 1
    elif ev == "devolve":
        devolve_ticks.append(e["tick"])
        struct[ev] += 1
    elif ev in ("fresh_child_born", "adoption", "eviction",
                "channel_hoisted", "override_born", "override_retired",
                "novelty_won", "challenge_died", "context_merge",
                "context_birth_by_monitor"):
        struct[ev] += 1
    elif ev == "context_acquired":
        ctx_acquired.append(e["tick"])
    elif ev == "pair_nominated":
        nom[e["tier"]] += 1
    elif ev == "pair_monitor_closed":
        closed[(e["tier"], e.get("reason"))] += 1

print("\n== CONSOLIDATION CENSUS (tier, shape, starved) -> n")
for k in sorted(shape):
    print("  {:>8} {:>10} starved={} : {}".format(k[0], k[1], k[2],
                                                  shape[k]))
print("CERTIFIED FULL MERGES: {}".format(len(full_merge_events)))
for e in full_merge_events[:20]:
    print("   ", json.dumps(e))

print("\n== CHANNEL CERTIFICATES (tier, state) -> n")
for k in sorted(cert):
    print("  ", k, cert[k])

print("\n== PAIR NOMINATIONS by tier:", dict(nom))
print("pair_monitor_closed (tier, reason):", dict(closed))

print("\n== STRUCTURAL EVENTS:", dict(struct))
for name, ticks in (("hoist:concept", hoist_ticks.get("concept", [])),
                    ("hoist:context", hoist_ticks.get("context", [])),
                    ("dissolution", dissolution_ticks),
                    ("devolve", devolve_ticks)):
    if ticks:
        q = len(ticks)
        print("  {}: n={} first={} last={} per-quarter={}".format(
            name, q, min(ticks), max(ticks),
            [sum(1 for t in ticks
                 if i * span / 4 < t <= (i + 1) * span / 4)
             for i in range(4)]))

print("\n== HIERARCHY TIMELINE (from timing windows)")
print("first concept-tier hoist tick:", first_hoist.get("concept"))
print("first context-tier hoist tick:", first_hoist.get("context"))
print("concept_parents trajectory:",
      [w["concept_parents"] for w in windows[::step]],
      "end:", last["concept_parents"])
print("context_parents trajectory:",
      [w["context_parents"] for w in windows[::step]],
      "end:", last["context_parents"])

print("\n== INHERITED PROVENANCE")
tot = sum(prov.values())
print("channel emissions by provenance:", dict(prov),
      "inherited share {:.4f}".format(prov["inherited"] / tot
                                      if tot else 0.0))
for h, c in enumerate(prov_by_half):
    s = sum(c.values())
    print("  half {}: {} inherited share {:.4f}".format(
        h + 1, dict(c), c["inherited"] / s if s else 0.0))
print("chains with inherited channel on FIRST emission: {}/{}".format(
    first_emis_inherited, first_emis_total))

print("\n== CONTEXT TIER")
print("context_acquired events:", len(ctx_acquired))
if ctx_acquired:
    print("  per-quarter:",
          [sum(1 for t in ctx_acquired
               if i * span / 4 < t <= (i + 1) * span / 4)
           for i in range(4)])
print("live_contexts trajectory:",
      [w["live_contexts"] for w in windows[::step]],
      "end:", last["live_contexts"])

# ---- ontology summary ----
try:
    ont = json.load(open(RD + "/ontology.json"))
    parents = ont.get("parent_links") or None
    keys = list(ont.keys())
    print("\n== ONTOLOGY DUMP keys:", keys[:20])
    for k in ("next_concept_id", "clock_events"):
        if k in ont:
            print("  ", k, ont[k])
except FileNotFoundError:
    print("\n== ONTOLOGY DUMP: missing (run killed uncleanly?)")

print("\n== WALL MODEL COMPARISON")
print("planned expected wall 6059 s (1.68 h); alt bases 3910 s /")
print("21862 s pessimistic; cap 10800 s. Observed: {:.0f} s over {} "
      "ticks ({:.2f} t/s cumulative)".format(
          total_s, span, span / total_s if total_s else 0))
