"""Round-2 probe: are redundant spawns triggered by feature-poor
(occluded) views? Counts feature edges founded at each spawn (edge_acquired
events at the spawn tick for the new concept) and splits by redundant vs
new-object, per quarter. Also: n_candidates trend at match_committed (the
Z/N proxy) vs redundant-spawn rate per window.

Usage: python3 tmp_audit2_spawnfeat.py <run_dir>
"""
from __future__ import annotations

import json
import os
import statistics
import sys
from collections import Counter, defaultdict


def main() -> None:
    run_dir = sys.argv[1]
    tok_obj = {}
    with open(os.path.join(run_dir, "truth.jsonl")) as f:
        for line in f:
            t = json.loads(line)
            for tk in t["tokens"]:
                tok_obj[(t["tick"], tk["idx"])] = tk["object_id"]

    spawn_info = {}    # concept -> (tick, redundant)
    seen_objs = set()
    edge_counts = Counter()
    cand_by_window = defaultdict(list)
    last_tick = 1
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            e = json.loads(line)
            last_tick = max(last_tick, e["tick"])
            if e["ev"] == "novelty_won":
                oid = tok_obj.get((e["tick"], e["token_idx"]))
                red = oid in seen_objs
                if oid is not None:
                    seen_objs.add(oid)
                spawn_info[e["new_concept_id"]] = (e["tick"], red)
            elif e["ev"] == "edge_acquired" and e["edge_kind"] == "feature":
                si = spawn_info.get(e["concept_id"])
                if si and si[0] == e["tick"]:
                    edge_counts[e["concept_id"]] += 1
            elif e["ev"] == "match_committed":
                cand_by_window[(e["tick"] - 1) // 1000].append(
                    e["n_candidates_scored"])

    by_class = defaultdict(list)
    for cid, (t, red) in spawn_info.items():
        qi = min(3, (t - 1) * 4 // last_tick)
        by_class[(red, qi)].append(edge_counts.get(cid, 0))
        by_class[(red, "all")].append(edge_counts.get(cid, 0))

    print("run %s" % run_dir)
    print("feature edges founded at spawn (median [p10, p90]):")
    for red in (False, True):
        rows = by_class.get((red, "all"), [])
        if rows:
            rs = sorted(rows)
            print("  %-10s n %5d  median %d  p10 %d  p90 %d  mean %.2f"
                  % ("redundant" if red else "new-object", len(rs),
                     rs[len(rs)//2], rs[len(rs)//10], rs[9*len(rs)//10],
                     statistics.mean(rs)))
        for qi in range(4):
            rows = by_class.get((red, qi), [])
            if rows:
                rs = sorted(rows)
                print("      q%d: n %5d median %d mean %.2f"
                      % (qi + 1, len(rs), rs[len(rs)//2],
                         statistics.mean(rs)))
    print("\nmean candidates scored per window (N proxy):")
    for w in sorted(cand_by_window):
        print("  w%02d  %8.1f" % (w, statistics.mean(cand_by_window[w])))


if __name__ == "__main__":
    main()
