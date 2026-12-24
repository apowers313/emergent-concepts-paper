"""Mule-gym auditor probe (round 4; proposals/gym-mule.md Section 4).

Reads a runs/<id>/ directory and reports the mule-specific readouts that
the generic analysis does not compute:
  1. chain lengths (match_committed per chain_id) + majority individual
     and sub-kind per chain (truth join on token idx);
  2. per-chain curl-binding supply (how many commits carried a curl
     observation -- the behavior-evidence opportunities the gym fed);
  3. the mule event census: monitor_fired / rearbitration / bifurcation
     / rollup_fired / split filtered to glider-majority chains/concepts;
  4. appearance-only k-means (hue, size, shape; the Section 5 recipe):
     kind purity at k=3 and glider sub-kind purity at k=2 within the
     glider kind;
  5. concept/context counts and prediction confirm rate on glider
     chains per channel (llr sums), pooled epoch.

Usage: python3 tmp_r4_mule_probe.py runs/r4-mule-smoke1k-s1
ASCII only. numpy only.
"""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict

import numpy as np


def load_jsonl(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def main(run_dir: str) -> None:
    events = load_jsonl(run_dir + "/events.jsonl")
    truth = load_jsonl(run_dir + "/truth.jsonl")
    truth_by_tick = {t["tick"]: t for t in truth}

    # ---- 1. chains: commits, majority individual, sub-kind ----------
    chain_commits = Counter()
    chain_objs = defaultdict(Counter)
    chain_concepts = defaultdict(Counter)
    chain_curl = Counter()
    concept_subkinds = defaultdict(Counter)
    for ev in events:
        if ev["ev"] != "match_committed":
            continue
        ch = ev["chain_id"]
        chain_commits[ch] += 1
        chain_concepts[ch][ev["concept_id"]] += 1
        t = truth_by_tick.get(ev["tick"])
        if t is None:
            continue
        toks = {tok["idx"]: tok for tok in t["tokens"]}
        tok = toks.get(ev["token_idx"])
        if tok is None:
            continue
        chain_objs[ch][tok["object_id"]] += 1
        concept_subkinds[ev["concept_id"]][
            tok["object_id"].split("#")[0]] += 1

    def sub_of(oid: str) -> str:
        return oid.split("#")[0]

    chain_sub = {}
    for ch, ctr in chain_objs.items():
        top, n = ctr.most_common(1)[0]
        chain_sub[ch] = (sub_of(top), n / sum(ctr.values()))

    lens = sorted(chain_commits.values())
    glider_lens = sorted(n for ch, n in chain_commits.items()
                         if chain_sub.get(ch, ("", 0))[0].startswith(
                             "glider"))
    print("== chains ==")
    print("total chains: %d; commits median %d p90 %d max %d" % (
        len(lens), lens[len(lens) // 2] if lens else 0,
        lens[int(len(lens) * 0.9)] if lens else 0,
        lens[-1] if lens else 0))
    if glider_lens:
        print("glider chains: %d; commits median %d p90 %d max %d" % (
            len(glider_lens), glider_lens[len(glider_lens) // 2],
            glider_lens[int(len(glider_lens) * 0.9)], glider_lens[-1]))
    impure = [ch for ch, (s, p) in chain_sub.items() if p < 0.99]
    print("chains with <99%% single-individual purity: %d of %d" % (
        len(impure), len(chain_sub)))
    # Sub-kind-level purity: with kind-tight appearance, same-kind swaps
    # are possible by design; what the mule readout needs is chains that
    # stay on ONE sub-kind (glider-cw vs glider-ccw).
    subpure_bad = 0
    glider_ch = 0
    w_impure = 0
    for ch, ctr in chain_objs.items():
        subctr = Counter()
        for oid, n in ctr.items():
            subctr[sub_of(oid)] += n
        top_sub, n_top = subctr.most_common(1)[0]
        if top_sub.startswith("glider"):
            glider_ch += 1
            if n_top / sum(subctr.values()) < 0.99:
                subpure_bad += 1
                w_impure += sum(subctr.values()) - n_top
    print("glider chains with <99%% SUB-KIND purity: %d of %d "
          "(wrong-sub-kind commits %d)" % (subpure_bad, glider_ch,
                                           w_impure))

    # ---- 2. curl-binding supply per glider chain --------------------
    # A commit carried curl if that tick's truth token for the chain's
    # individual had curl in true AND the individual was attended the
    # previous tick; approximate from prediction_resolved channels.
    curl_res = Counter()
    curl_llr = defaultdict(float)
    chan_stats = defaultdict(lambda: [0, 0, 0.0])  # confirm, fail, llr
    for ev in events:
        if ev["ev"] != "prediction_resolved":
            continue
        sub = chain_sub.get(ev["chain_id"], ("?", 0))[0]
        for c in ev["channels"]:
            if not sub.startswith("glider"):
                continue
            st = chan_stats[c["type"]]
            if c["status"] == "confirmed":
                st[0] += 1
            elif c["status"] == "failed":
                st[1] += 1
            if c.get("llr_vs_background") is not None:
                st[2] += c["llr_vs_background"]
            if c["type"] == "curl":
                curl_res[ev["chain_id"]] += 1
                if c.get("llr_vs_background") is not None:
                    curl_llr[ev["chain_id"]] += c["llr_vs_background"]
    print("== glider prediction channels (pooled epoch) ==")
    for chn in sorted(chan_stats):
        c, f, s = chan_stats[chn]
        tot = c + f
        rate = c / tot if tot else float("nan")
        print("  %-6s confirm %5d fail %5d rate %.3f mean_llr %+.3f" % (
            chn, c, f, rate, s / tot if tot else float("nan")))

    # ---- 3. mule event census ---------------------------------------
    print("== mule event census ==")
    census = Counter(ev["ev"] for ev in events)
    for k in ("novelty_won", "monitor_fired", "rearbitration",
              "bifurcation", "rollup_fired", "split", "merge",
              "context_acquired", "context_monitor_fired",
              "context_rearbitration", "context_merge"):
        print("  %-24s %d" % (k, census.get(k, 0)))
    for ev in events:
        if ev["ev"] in ("monitor_fired", "rollup_fired", "bifurcation",
                        "split", "rearbitration"):
            ch = ev.get("chain_id")
            sub = chain_sub.get(ch, ("?", 0))[0] if ch is not None else "?"
            print("   ", ev["ev"], "tick", ev["tick"],
                  {k: v for k, v in ev.items()
                   if k in ("chain_id", "concept_id", "W", "W_C",
                            "verdict", "from_concept", "to_concept",
                            "new_concept", "new_concept_id")},
                  "chain-sub:", sub)

    # ---- concept census ---------------------------------------------
    onto = json.load(open(run_dir + "/ontology.json"))
    concepts = onto.get("concepts", {})
    print("== concepts (%d live keys) ==" % len(concepts))
    for cid, ctr in sorted(concept_subkinds.items()):
        wc = None
        c = concepts.get(str(cid))
        if isinstance(c, dict):
            wc = c.get("W_C")
        print("  concept %-4s commits-by-subkind %s W_C %s" % (
            cid, dict(ctr.most_common()), wc))
    last_summary = [e for e in events if e["ev"] == "tick_summary"][-1]
    print("final tick_summary:", {k: last_summary[k] for k in
          ("n_concepts", "n_contexts", "n_tracks", "p_new")})

    # ---- 4. appearance-only k-means (Section 5 recipe) --------------
    rows, kinds, subs = [], [], []
    for t in truth:
        for tok in t["tokens"]:
            tr = tok["true"]
            rows.append([tr["hue"], tr["size"], tr["shape"]])
            kinds.append(tok["kind"])
            subs.append(sub_of(tok["object_id"]))
    x = np.asarray(rows)
    rng = np.random.default_rng(0)

    def kmeans(data, k, iters=50):
        cent = data[rng.choice(len(data), k, replace=False)]
        for _ in range(iters):
            d = ((data[:, None, :] - cent[None, :, :]) ** 2).sum(-1)
            lab = d.argmin(1)
            for j in range(k):
                if (lab == j).any():
                    cent[j] = data[lab == j].mean(0)
        return lab

    def purity(lab, ref):
        n = 0
        for j in set(lab.tolist()):
            mask = lab == j
            n += Counter(np.asarray(ref)[mask].tolist()).most_common(1)[0][1]
        return n / len(ref)

    lab3 = kmeans(x, 3)
    print("== appearance-only k-means (hue,size,shape) ==")
    print("  k=3 kind purity: %.3f" % purity(lab3, kinds))
    gm = np.asarray([s.startswith("glider") for s in subs])
    if gm.any():
        lab2 = kmeans(x[gm], 2)
        print("  k=2 within glider, SUB-KIND purity: %.3f "
              "(expected ~0.5)" % purity(lab2, np.asarray(subs)[gm]))


if __name__ == "__main__":
    main(sys.argv[1])
