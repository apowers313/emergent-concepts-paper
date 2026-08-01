"""Round-2 probe: cross-run summary for A-2 (context lock), A-4
(monitors), BUG-3 (presence bounds).

Per run: event counts; context count trajectory + context match margins;
monitor/bifurcation counts joined to kind; rollup wealth W_C distribution
and log Z_mix; max presence counts (feature edges, ladder rungs, pooled
relations, transforms) vs the 1/(1-rho_ret) ceiling.

Usage: python3 tmp_audit2_summary.py <run_dir> [<run_dir> ...]
"""
from __future__ import annotations

import json
import math
import os
import statistics
import sys
from collections import Counter, defaultdict


def one(run_dir: str) -> None:
    print("=" * 72)
    print("run %s" % run_dir)

    tok_meta = {}
    kinds = Counter()
    with open(os.path.join(run_dir, "truth.jsonl")) as f:
        for line in f:
            t = json.loads(line)
            for tk in t["tokens"]:
                tok_meta[(t["tick"], tk["idx"])] = (tk["object_id"], tk["kind"])
                kinds[tk["kind"]] += 1
    print("true kinds (%d): %s" % (len(kinds), dict(kinds.most_common())))

    evc = Counter()
    ctx_margin_q = defaultdict(list)   # quarter -> S(K_inc) - S(nu_K)
    n_ctx_last = 0
    monitor_rows = []
    bif_rows = []
    chain_last_match = {}   # chain -> (tick, token_idx)
    rearb = Counter()
    last_tick = 1
    ctx_fired = Counter()
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            e = json.loads(line)
            evc[e["ev"]] += 1
            last_tick = max(last_tick, e["tick"])
            if e["ev"] == "context_matched":
                ctx_margin_q[0].append((e["tick"], e["score"] - e["score_novelty"]))
            elif e["ev"] == "tick_summary":
                n_ctx_last = e["n_contexts"]
            elif e["ev"] == "match_committed":
                chain_last_match[e["chain_id"]] = (e["tick"], e["token_idx"])
            elif e["ev"] == "monitor_fired":
                monitor_rows.append(e)
            elif e["ev"] == "bifurcation":
                m = chain_last_match.get(e["chain_id"])
                kind = tok_meta.get(m, (None, "?"))[1] if m else "?"
                bif_rows.append((e["tick"], kind))
            elif e["ev"] == "rearbitration":
                rearb[e["verdict"]] += 1
            elif e["ev"] == "context_monitor_fired":
                ctx_fired[e["context_id"]] += 1
    print("events: %s" % dict(evc.most_common()))
    print("final n_contexts: %d  context_monitor fires: %s"
          % (n_ctx_last, dict(ctx_fired)))
    print("rearbitration verdicts: %s" % dict(rearb))
    print("bifurcations by chain kind: %s" % dict(Counter(k for _, k in bif_rows)))

    # context margin by quarter
    rows = ctx_margin_q[0]
    if rows:
        print("context argmax margin S(K_win) - S(nu_K), by quarter:")
        for qi in range(4):
            qr = [m for t, m in rows
                  if min(3, (t - 1) * 4 // last_tick) == qi]
            if qr:
                qs = sorted(qr)
                print("  q%d: n %6d  median %8.2f  p10 %8.2f  max %8.2f"
                      % (qi + 1, len(qr), qs[len(qs)//2], qs[len(qs)//10], qs[-1]))

    ont_path = os.path.join(run_dir, "ontology.json")
    if not os.path.exists(ont_path):
        print("(no ontology.json)")
        return
    o = json.load(open(ont_path))
    led = o["concept_ledger"]
    print("ledger: n~ %.1f N1~ %.1f p_new %.3f Z %.1f  log(Z+2) = %.2f"
          % (led["n_tilde"], led["n1_tilde"], led["p_new"], led["Z"],
             math.log(led["Z"] + 2.0)))
    cled = o.get("context_ledger", {})
    if cled:
        print("context ledger: p_new_ctx %.3f Z %.1f"
              % (cled.get("p_new", -1), cled.get("Z", -1)))

    live = [c for c in o["concepts"].values() if not c.get("alias_of")]
    wc = [c.get("W_C") for c in live if c.get("W_C") is not None]
    if wc:
        ws = sorted(wc)
        print("rollup wealth W_C over %d live concepts: min %.2f p10 %.2f "
              "median %.2f max %.2f  frac>0: %.3f"
              % (len(ws), ws[0], ws[len(ws)//10], ws[len(ws)//2], ws[-1],
                 sum(1 for x in ws if x > 0) / len(ws)))

    # presence bounds (BUG-3)
    max_feat = max((e["presence"]["a"] for c in live
                    for e in c["feature_edges"].values()), default=0)
    max_tr = 0.0
    for c in live:
        for tr in c["transforms"].values():
            if isinstance(tr, dict):
                pres = tr.get("presence")
                if isinstance(pres, dict):
                    max_tr = max(max_tr, pres.get("a", 0))
    max_rung = 0.0
    max_rel = 0.0
    for k in o["contexts"].values():
        for rungs in k["member_ladders"].values():
            for r in rungs:
                max_rung = max(max_rung, r["a"])
        for e in k["relation_edges"].values():
            max_rel = max(max_rel, e["presence"]["a"])
    print("BUG-3 presence maxima: feature a %.1f  transform a %.1f  "
          "ladder rung a %.1f  pooled relation a %.1f  "
          "(1/(1-rho_ret) = %.0f)"
          % (max_feat, max_tr, max_rung, max_rel,
             1.0 / (1.0 - led["rho_ret"])))


def main() -> None:
    for d in sys.argv[1:]:
        one(d)


if __name__ == "__main__":
    main()
