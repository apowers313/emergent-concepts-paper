"""Round-2 probe: merge-pair composition (A-1/A-3). For every merge,
classify: same-object, cross-object-same-kind, cross-kind; and whether
the absorbed side was the fresh spawn (near-spawn direction).

Usage: python3 tmp_audit2_mergekind.py <run_dir>
"""
from __future__ import annotations

import json
import os
import sys
from collections import Counter, defaultdict


def main() -> None:
    run_dir = sys.argv[1]

    tok_meta = {}
    with open(os.path.join(run_dir, "truth.jsonl")) as f:
        for line in f:
            t = json.loads(line)
            for tk in t["tokens"]:
                tok_meta[(t["tick"], tk["idx"])] = (tk["object_id"], tk["kind"])

    concept_meta = {}   # concept -> (object, kind) at spawn
    spawn_tick = {}
    rows = []
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            e = json.loads(line)
            if e["ev"] == "novelty_won":
                m = tok_meta.get((e["tick"], e["token_idx"]))
                if m:
                    concept_meta[e["new_concept_id"]] = m
                    spawn_tick[e["new_concept_id"]] = e["tick"]
            elif e["ev"] == "merge":
                rows.append(e)

    cls = Counter()
    absorbed_fresh = 0
    q_cls = defaultdict(Counter)
    last = max((e["tick"] for e in rows), default=1)
    for e in rows:
        s = concept_meta.get(e["survivor_id"])
        a = concept_meta.get(e["absorbed_id"])
        if s is None or a is None:
            c = "unjoined"
        elif s[0] == a[0]:
            c = "same-object"
        elif s[1] == a[1]:
            c = "cross-object-same-kind"
        else:
            c = "cross-kind"
        cls[c] += 1
        qi = min(3, (e["tick"] - 1) * 4 // last)
        q_cls[qi][c] += 1
        if spawn_tick.get(e["absorbed_id"]) == e["tick"]:
            absorbed_fresh += 1

    n = len(rows)
    print("run %s  merges %d" % (run_dir, n))
    for k, v in cls.most_common():
        print("  %-24s %6d (%.1f pct)" % (k, v, 100.0 * v / max(1, n)))
    print("  absorbed side = same-tick fresh spawn: %d (%.1f pct)"
          % (absorbed_fresh, 100.0 * absorbed_fresh / max(1, n)))
    print("by quarter:")
    for qi in range(4):
        c = q_cls.get(qi, Counter())
        tot = sum(c.values())
        if tot:
            print("  q%d: n %5d  same-obj %.2f  same-kind %.2f  cross-kind %.2f"
                  % (qi + 1, tot, c["same-object"] / tot,
                     c["cross-object-same-kind"] / tot, c["cross-kind"] / tot))


if __name__ == "__main__":
    main()
