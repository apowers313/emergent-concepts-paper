"""Audit probe (OD-2): chain->object continuity from run artifacts.

For each chain, the sequence of ground-truth object_ids of its bound
tokens (joined on (tick, token_idx)). A chain step is CORRECT if the
object stays the same, SAME-KIND swap if it changes to another object of
the same kind, CROSS-KIND if the kind changes.

Usage: python3 tmp_audit_swaps.py <run-dir>
"""
from __future__ import annotations

import collections
import json
import sys


def main() -> None:
    rd = sys.argv[1]
    truth_tok = {}
    with open(f"{rd}/truth.jsonl") as f:
        for line in f:
            t = json.loads(line)
            for tok in t["tokens"]:
                truth_tok[(t["tick"], tok["idx"])] = (tok["object_id"],
                                                      tok["kind"])
    last = {}  # chain -> (object_id, kind)
    counts = collections.Counter()
    per_kind_swaps = collections.Counter()
    with open(f"{rd}/events.jsonl") as f:
        for line in f:
            if '"match_committed"' not in line:
                continue
            e = json.loads(line)
            key = (e["tick"], e["token_idx"])
            if key not in truth_tok:
                continue
            oid, kind = truth_tok[key]
            ch = e["chain_id"]
            if ch in last:
                poid, pkind = last[ch]
                if poid == oid:
                    counts["correct"] += 1
                elif pkind == kind:
                    counts["same_kind_swap"] += 1
                    per_kind_swaps[kind] += 1
                else:
                    counts["cross_kind_swap"] += 1
            last[ch] = (oid, kind)
    total = sum(counts.values())
    print(f"chain continuation steps: {total}")
    for k, v in counts.most_common():
        print(f"  {k:16s} {v:7d}  {v / total:.3f}")
    print("same-kind swaps by kind:", dict(per_kind_swaps.most_common()))


if __name__ == "__main__":
    main()
