"""REM-9 confirmation-probe analysis (wave-1 D-8).

For each probe run dir: prediction-confirm rates (overall, halves,
per-channel) from prediction_resolved events, and hoist counts
classified same-kind vs cross-kind by joining match_committed events
to truth.jsonl (concept -> modal committed generative kind).

Usage: python3 tmp/rem9-analyze.py <run_dir> [<run_dir> ...]
ASCII only. Read-only over retained artifacts.
"""

import json
import os
import sys
from collections import Counter, defaultdict


def analyze(run_dir):
    name = os.path.basename(run_dir.rstrip("/"))
    # tick -> idx -> kind (generative), from truth.jsonl.
    kind_at = {}
    with open(os.path.join(run_dir, "truth.jsonl")) as f:
        for line in f:
            row = json.loads(line)
            kind_at[row["tick"]] = {
                t["idx"]: t["object_id"].split("#")[0]
                for t in row["tokens"]}

    status = Counter()
    status_half = [Counter(), Counter()]
    by_channel = defaultdict(Counter)
    concept_kinds = defaultdict(Counter)
    hoists = []
    merges = Counter()
    last_tick = 0
    ev_path = os.path.join(run_dir, "events.jsonl")
    with open(ev_path) as f:
        for line in f:
            e = json.loads(line)
            last_tick = max(last_tick, e.get("tick", 0))
    half = last_tick / 2.0
    with open(ev_path) as f:
        for line in f:
            e = json.loads(line)
            ev = e["ev"]
            if ev == "prediction_resolved":
                h = 0 if e["tick"] <= half else 1
                for ch in e["channels"]:
                    status[ch["status"]] += 1
                    status_half[h][ch["status"]] += 1
                    by_channel[ch["type"]][ch["status"]] += 1
            elif ev == "match_committed":
                k = kind_at.get(e["tick"], {}).get(e["token_idx"])
                if k is not None and e.get("concept_id") is not None:
                    concept_kinds[e["concept_id"]][k] += 1
            elif ev == "hoist":
                hoists.append(e)
            elif ev == "consolidation_fired":
                merges[e.get("shape", "?")] += 1

    def conf(c):
        n = sum(c.values())
        return (c.get("confirmed", 0) / n, n) if n else (float("nan"), 0)

    print("== %s ==" % name)
    r, n = conf(status)
    print("confirm rate overall: %.4f  (n=%d resolved channel outcomes)"
          % (r, n))
    for h, lab in ((0, "first half"), (1, "second half")):
        r, n = conf(status_half[h])
        print("  %s: %.4f (n=%d)" % (lab, r, n))
    print("  statuses: %s" % dict(status))
    for ch in sorted(by_channel):
        r, n = conf(by_channel[ch])
        print("  channel %-6s confirm %.4f (n=%d)" % (ch, r, n))

    modal = {cid: kc.most_common(1)[0][0]
             for cid, kc in concept_kinds.items()}
    same = cross = unknown = ctx = 0
    same_kinds = Counter()
    for h in hoists:
        if h.get("tier") == "context":
            ctx += 1
            continue
        ka = modal.get(h["child_a"])
        kb = modal.get(h["child_b"])
        if ka is None or kb is None:
            unknown += 1
        elif ka == kb:
            same += 1
            same_kinds[ka] += 1
        else:
            cross += 1
    print("hoists: %d concept-tier (same-kind %d %s, cross-kind %d, "
          "unmapped-child %d), %d context-tier"
          % (len(hoists) - ctx, same, dict(same_kinds), cross, unknown,
             ctx))
    print("consolidation shapes: %s" % dict(merges))
    print()


if __name__ == "__main__":
    for d in sys.argv[1:]:
        analyze(d)
