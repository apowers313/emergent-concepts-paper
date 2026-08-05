"""REM-3 confirmation probe: inherited-provenance emissions, their
first-tick availability for first-encounter members of familiar kinds,
and K25(v)-style precondition counts. ASCII only."""
import json
import sys
from collections import defaultdict

run = sys.argv[1]

tok_truth = {}
first_seen_tick = {}   # object -> first tick in truth
kind_of = {}
with open(run + "/truth.jsonl") as f:
    for line in f:
        row = json.loads(line)
        for i, t in enumerate(row["tokens"]):
            tok_truth[(row["tick"], i)] = t["object_id"]
            kind_of[t["object_id"]] = t["kind"]
            first_seen_tick.setdefault(t["object_id"], row["tick"])

prov_counts = defaultdict(int)
rung_counts = defaultdict(int)
inh_first = []            # (tick, chain, concept, holder, channels)
chain_obj = {}            # chain -> object via commits
chain_first_emit = {}     # chain -> first emission tick
hoists = []
fresh_children = []

with open(run + "/events.jsonl") as f:
    for line in f:
        ev = json.loads(line)
        tag = ev["ev"]
        if tag == "match_committed":
            obj = tok_truth.get((ev["tick"], ev.get("token_idx")))
            if obj is not None and ev["chain_id"] not in chain_obj:
                chain_obj[ev["chain_id"]] = obj
        elif tag == "prediction_emitted":
            rung_counts[ev["rung"]] += 1
            inh_ch = []
            for c in ev.get("channels", []):
                prov_counts[c.get("provenance", "own")] += 1
                if c.get("provenance") == "inherited":
                    inh_ch.append((c["type"], c.get("holder_id")))
            cid = ev["chain_id"]
            if cid not in chain_first_emit:
                chain_first_emit[cid] = ev["tick"]
                if inh_ch:
                    inh_first.append((ev["tick"], cid,
                                      ev.get("concept_id"), inh_ch))
        elif tag == "hoist":
            hoists.append((ev.get("tick"), ev.get("parent_id"),
                           ev.get("a_id"), ev.get("b_id")))
        elif tag == "fresh_child_born":
            fresh_children.append((ev.get("tick"), ev.get("child_id"),
                                   ev.get("parent_id")))

print("provenance counts over all emitted channels:", dict(prov_counts))
print("rung counts:", dict(rung_counts))
print("hoists:", len(hoists), hoists[:10])
print("fresh_children:", len(fresh_children), fresh_children[:10])
print()
print("chains whose FIRST emission carries inherited channels:",
      len(inh_first))
for t, cid, con, chans in inh_first[:20]:
    obj = chain_obj.get(cid)
    fs = first_seen_tick.get(obj)
    print("  tick=%d chain=%d concept=%s obj=%s kind=%s obj_first_seen=%s"
          % (t, cid, con, obj, kind_of.get(obj), fs), chans[:4])
