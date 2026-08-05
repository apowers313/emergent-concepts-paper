# Quick check: does the DECISION-10 devolve-to-last-child branch fire
# on gridcreatures at 2000 ticks (rem124 run)? Count state-only aliases:
# ontology alias_of entries with no producing merge/dissolution event.
import json
import os
import sys

run = sys.argv[1]
ont = json.load(open(os.path.join(run, "ontology.json")))
produced = set()
n_diss = 0
with open(os.path.join(run, "events.jsonl")) as f:
    for line in f:
        if '"dissolution"' in line:
            rec = json.loads(line)
            if rec.get("ev") == "dissolution":
                n_diss += 1
                produced.add((rec.get("tier", "concept"),
                              rec["child_id"]))
        elif '"merge"' in line or '"consolidation' in line:
            rec = json.loads(line)
            ev = rec.get("ev", "")
            if "merge" in ev or "consolid" in ev:
                for k in ("absorbed_id", "child_id", "loser_id"):
                    if k in rec:
                        produced.add((rec.get("tier", "concept"), rec[k]))

for tier, key in (("concept", "concepts"), ("context", "contexts")):
    aliased = []
    nodes = ont.get(key, {})
    it = nodes.items() if isinstance(nodes, dict) else enumerate(nodes)
    for cid, node in it:
        if isinstance(node, dict) and node.get("alias_of") is not None:
            nid = node.get("concept_id", node.get("context_id", cid))
            aliased.append(int(nid))
    state_only = [a for a in aliased if (tier, a) not in produced]
    print("%s: %d aliases, %d with no producing event (devolve "
          "candidates); dissolutions seen: %d"
          % (tier, len(aliased), len(state_only), n_diss))
