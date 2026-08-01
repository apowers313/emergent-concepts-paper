"""Round-2 probe (A-4): mimic-vs-grazer treatment in an OW run.
Mimic is appearance-identical to grazer, behavior-distinct (gym O2) --
the designed sub-kind/bifurcation stress. Measures:
  - concept sets matched by mimic tokens vs grazer tokens (overlap?)
  - monitor fires / bifurcations on mimic or grazer chains
  - since OW individuates (per-individual concepts), do mimic tokens
    ever share a concept with grazer tokens at all?

Usage: python3 tmp_audit2_mimic.py <run_dir>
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

    concept_kind = defaultdict(Counter)   # concept -> kind counts (matches)
    chain_kind = {}
    fires = []
    bifs = []
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            e = json.loads(line)
            if e["ev"] == "match_committed":
                m = tok_meta.get((e["tick"], e["token_idx"]))
                if m:
                    concept_kind[e["concept_id"]][m[1]] += 1
                    chain_kind[e["chain_id"]] = m[1]
            elif e["ev"] == "novelty_won":
                m = tok_meta.get((e["tick"], e["token_idx"]))
                if m:
                    concept_kind[e["new_concept_id"]][m[1]] += 1
                    chain_kind[e["chain_id"]] = m[1]
            elif e["ev"] == "monitor_fired":
                fires.append((e["tick"], e["chain_id"],
                              chain_kind.get(e["chain_id"], "?"), e["W"]))
            elif e["ev"] == "bifurcation":
                bifs.append((e["tick"], chain_kind.get(e["chain_id"], "?")))

    mimic_c = {c for c, k in concept_kind.items() if k.get("mimic")}
    grazer_c = {c for c, k in concept_kind.items() if k.get("grazer")}
    shared = mimic_c & grazer_c
    print("run %s" % run_dir)
    print("concepts ever matched by mimic tokens: %d; by grazer: %d; "
          "shared: %d" % (len(mimic_c), len(grazer_c), len(shared)))
    for c in sorted(shared):
        print("  shared concept %d: %s" % (c, dict(concept_kind[c])))
    print("monitor fires by chain kind: %s"
          % dict(Counter(k for _, _, k, _ in fires)))
    print("bifurcations by chain kind: %s"
          % dict(Counter(k for _, k in bifs)))
    n_mimic_tok = sum(1 for m in tok_meta.values() if m[1] == "mimic")
    mimic_ids = {m[0] for m in tok_meta.values() if m[1] == "mimic"}
    print("mimic tokens %d over %d mimic individuals; mimic-matched "
          "concepts %d" % (n_mimic_tok, len(mimic_ids), len(mimic_c)))


if __name__ == "__main__":
    main()
