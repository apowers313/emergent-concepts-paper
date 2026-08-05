# Wave-2 run-owner probe: runs/wave2-mule-t20000-s2 (mule, seed 2, 20000
# ticks, as-written). Read-only over retained artifacts; ASCII only.
# Covers the wave-watch items this run owns: W2-1 (Qa full-merge census,
# shape mix), W2-2 (formation timeline), inherited-provenance share,
# context-tier trajectory, W2-4 cost trend vs the wall model.
import json
import sys
import collections

RUN = "runs/wave2-mule-t20000-s2"

shapes = collections.Counter()
starved_shapes = collections.Counter()
shape_first = {}
shape_by_tier = collections.Counter()
cert_states = collections.Counter()
cert_states_ctx = collections.Counter()
early_div = []          # DIVERGENT certs with tiny/one-sided evidence
hoists = []             # (tick, tier, fired_by, parent_id)
dissolutions = []       # (tick, tier, parent_id, child_id)
full_merges = []
prov = collections.Counter()
prov_by_q = collections.defaultdict(collections.Counter)
rung_primary = collections.Counter()
ctx_acquired = []       # ticks
pair_nominated = collections.Counter()  # tier
pair_closed = collections.Counter()     # (tier, reason)
merge_verdicts = collections.Counter()  # (tier, verdict)
monitor_fired = 0
last_tick = 0
n_pred = 0

T = 20000
Q = T // 4

with open(RUN + "/events.jsonl") as f:
    for line in f:
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        ev = e.get("ev")
        t = e.get("tick", 0)
        if t > last_tick:
            last_tick = t
        if ev == "consolidation_fired":
            sh = e.get("shape")
            tier = e.get("tier")
            shapes[sh] += 1
            shape_by_tier[(tier, sh)] += 1
            if e.get("starved"):
                starved_shapes[sh] += 1
            if sh not in shape_first:
                shape_first[sh] = t
            if sh == "full_merge":
                full_merges.append(e)
        elif ev == "pair_channel_certified":
            st = e.get("state")
            if e.get("tier") == "context":
                cert_states_ctx[st] += 1
            else:
                cert_states[st] += 1
                if st == "DIVERGENT":
                    na, nb = e.get("n_events_a", 0), e.get("n_events_b", 0)
                    if na + nb <= 12 or na == 0 or nb == 0:
                        early_div.append((t, e.get("a_id"), e.get("b_id"),
                                          e.get("channel"), na, nb))
        elif ev == "hoist":
            hoists.append((t, e.get("tier"), e.get("fired_by"),
                           e.get("parent_id")))
        elif ev == "dissolution":
            dissolutions.append((t, e.get("tier"), e.get("parent_id"),
                                 e.get("child_id")))
        elif ev == "prediction_emitted":
            n_pred += 1
            rung_primary[e.get("rung")] += 1
            q = min(t // Q, 3) if Q else 0
            for ch in e.get("channels", []):
                p = ch.get("provenance", "own")
                prov[p] += 1
                prov_by_q[q][p] += 1
        elif ev == "context_acquired":
            ctx_acquired.append(t)
        elif ev == "pair_nominated":
            pair_nominated[e.get("tier")] += 1
        elif ev == "pair_monitor_closed":
            pair_closed[(e.get("tier"), e.get("reason"))] += 1
        elif ev == "merge_test":
            merge_verdicts[(e.get("tier"), e.get("verdict"))] += 1
        elif ev == "monitor_fired":
            monitor_fired += 1

print("== run span ==")
print("last event tick:", last_tick, "of configured", T)

print()
print("== W2-1 Qa: consolidation shape census (consolidation_fired) ==")
for sh, n in shapes.most_common():
    print("  shape=%-12s n=%-6d first_tick=%s starved=%d"
          % (sh, n, shape_first.get(sh), starved_shapes.get(sh, 0)))
print("  by tier:", dict(shape_by_tier))
print("  CERTIFIED FULL MERGES:", len(full_merges))
for e in full_merges[:20]:
    print("   ", json.dumps(e)[:300])
print("  pair_channel_certified (concept):", dict(cert_states))
print("  pair_channel_certified (context):", dict(cert_states_ctx))
print("  early/one-sided DIVERGENT certs (na+nb<=12 or a stream empty):",
      len(early_div))
for row in early_div[:12]:
    print("   tick=%d pair=(%s,%s) ch=%s n_a=%d n_b=%d" % row)
print("  pair_nominated by tier:", dict(pair_nominated))
print("  pair_monitor_closed by (tier, reason):", dict(pair_closed))
print("  monitor_fired:", monitor_fired)

print()
print("== W2-2 Qb: hierarchy formation timeline ==")
ch = [h for h in hoists if h[1] == "concept"]
xh = [h for h in hoists if h[1] == "context"]
cd = [d for d in dissolutions if d[1] == "concept"]
xd = [d for d in dissolutions if d[1] == "context"]
print("  concept hoists:", len(ch), "first:", ch[0] if ch else None,
      "last:", ch[-1] if ch else None)
print("  concept hoists by fired_by:",
      dict(collections.Counter(h[2] for h in ch)))
print("  context hoists:", len(xh), "first:", xh[0] if xh else None)
print("  concept dissolutions:", len(cd), "context dissolutions:", len(xd))
halves = lambda xs: (sum(1 for x in xs if x[0] <= last_tick // 2),
                     sum(1 for x in xs if x[0] > last_tick // 2))
print("  concept hoists by half:", halves(ch),
      " dissolutions by half:", halves(cd))
print("  merge_test verdicts by (tier, verdict):", dict(merge_verdicts))

print()
print("== inherited-provenance emission share ==")
tot = sum(prov.values())
print("  channel emissions:", tot, "predictions:", n_pred)
for p, n in prov.most_common():
    print("  %-10s %d (%.3f)" % (p, n, n / max(tot, 1)))
print("  primary rung census:", dict(rung_primary))
for q in sorted(prov_by_q):
    d = prov_by_q[q]
    s = sum(d.values())
    print("  quarter %d: inherited share %.4f (of %d)"
          % (q + 1, d.get("inherited", 0) / max(s, 1), s))

print()
print("== context-tier trajectory ==")
print("  context_acquired total:", len(ctx_acquired))
for w in range(0, T, 2000):
    n = sum(1 for t in ctx_acquired if w < t <= w + 2000)
    print("   ticks %5d-%5d: %d" % (w, w + 2000, n))

print()
print("== W2-4 cost trend (timing.jsonl) vs wall model ==")
rows = []
with open(RUN + "/timing.jsonl") as f:
    for line in f:
        rows.append(json.loads(line))
tot_s = sum(r["seconds"] for r in rows)
print("  windows:", len(rows), " total wall (sum windows): %.0f s" % tot_s)
print("  registered expected_wall: 7839 s (seed-1 fit basis, "
      "UNBOUNDED-RISK); cap 10800 s")
for r in rows:
    print("   end=%6d t/s=%6.2f concepts=%4d contexts=%4d transforms=%5d "
          "rel_nodes=%6d c_parents=%3d x_parents=%3d"
          % (r["window_end_tick"], r["ticks_per_sec"], r["live_concepts"],
             r["live_contexts"], r["live_transforms"],
             r["relationship_nodes"], r["concept_parents"],
             r["context_parents"]))

print()
print("== ontology end-state ==")
try:
    with open(RUN + "/ontology.json") as f:
        onto = json.load(f)
    concepts = onto.get("concepts", {})
    live = [c for c in concepts.values() if not c.get("alias_of")]
    parents = [c for c in live if any(
        (cc.get("parent_link") or {}).get("parent_id") == c.get("id")
        for cc in live)]
    withpar = [c for c in live if c.get("parent_link")]
    print("  concepts total records:", len(concepts), "non-alias:", len(live))
    print("  live concepts with parent_link:", len(withpar),
          " distinct live parents:", len(parents))
    ctxs = onto.get("contexts", {})
    livex = [c for c in ctxs.values() if not c.get("alias_of")]
    print("  contexts total records:", len(ctxs), "non-alias:", len(livex))
except Exception as ex:
    print("  ontology read failed:", ex)
