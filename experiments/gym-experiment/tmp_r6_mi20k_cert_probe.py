"""Round-6 mule-insight 20k CERTIFICATION probe (ruling #13; the
in-view regime). Extends tmp_r4_mule_probe.py with the full monitor
evidence chain the round-6 brief requires:
  1. glider chain lengths (commits per chain_id) + per-chain individual
     and SUB-KIND purity (truth join);
  2. does the glider kind POOL: concept census by sub-kind commits;
  3. monitor wealth TRAJECTORIES on split-kind (glider) chains, parsed
     from the traced twin's ONTOLOGY SNAPSHOT blocks (every 50 ticks);
  4. monitor_fired census joined to chain sub-kind (W vs boundary);
  5. rearbitration verdicts (s_incumbent / s_winner / s_shadow);
  6. bifurcation events + descendant sub-kind purity;
  7. post-split curl prediction vs pooled parent: per-channel confirm
     rate + mean llr_vs_background on glider chains, pooled epoch vs
     post-first-bifurcation epoch (if any split happened);
  8. appearance-only k-means (hue,size,shape; gym-mule.md Section 5
     recipe): k=3 kind purity, k=2 within-glider sub-kind purity + ARI.

Usage: python3 tmp_r6_mi20k_cert_probe.py runs/r6-mi-20k-s2 \
           [runs/r6-mi-20k-s2-trace/trace.txt]
ASCII only. numpy only. Read-only.
"""

from __future__ import annotations

import json
import re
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


def sub_of(oid):
    return oid.split("#")[0]


def main(run_dir, trace_path=None):
    events = load_jsonl(run_dir + "/events.jsonl")
    truth = load_jsonl(run_dir + "/truth.jsonl")
    truth_by_tick = {t["tick"]: t for t in truth}

    # ---- chains: commits, majority individual, sub-kind --------------
    chain_commits = Counter()
    chain_objs = defaultdict(Counter)
    chain_concepts = defaultdict(Counter)
    concept_subkinds = defaultdict(Counter)
    concept_subkinds_by_epoch = defaultdict(lambda: defaultdict(Counter))
    first_bif_tick = None
    for ev in events:
        if ev["ev"] == "bifurcation" and first_bif_tick is None:
            first_bif_tick = ev["tick"]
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
        concept_subkinds[ev["concept_id"]][sub_of(tok["object_id"])] += 1
        epoch = ("pooled" if first_bif_tick is None
                 or ev["tick"] < first_bif_tick else "post-split")
        concept_subkinds_by_epoch[epoch][ev["concept_id"]][
            sub_of(tok["object_id"])] += 1

    chain_sub = {}
    chain_subpurity = {}
    for ch, ctr in chain_objs.items():
        subctr = Counter()
        for oid, n in ctr.items():
            subctr[sub_of(oid)] += n
        top, n = subctr.most_common(1)[0]
        chain_sub[ch] = top
        chain_subpurity[ch] = n / sum(subctr.values())

    lens = sorted(chain_commits.values())
    glider_lens = sorted(
        n for ch, n in chain_commits.items()
        if chain_sub.get(ch, "").startswith("glider"))
    print("== 1. chains ==")
    print("total chains %d; commits median %d p90 %d max %d" % (
        len(lens), lens[len(lens) // 2],
        lens[int(len(lens) * 0.9)], lens[-1]))
    print("glider chains %d; commits median %d p90 %d max %d" % (
        len(glider_lens),
        glider_lens[len(glider_lens) // 2] if glider_lens else 0,
        glider_lens[int(len(glider_lens) * 0.9)] if glider_lens else 0,
        glider_lens[-1] if glider_lens else 0))
    bad = [(ch, chain_subpurity[ch]) for ch in chain_sub
           if chain_sub[ch].startswith("glider")
           and chain_subpurity[ch] < 0.99]
    wrong = sum(int(round((1 - p) * chain_commits[ch])) for ch, p in bad)
    print("glider chains <99%% sub-kind pure: %d of %d "
          "(wrong-sub-kind commits ~%d)" % (
              len(bad), len(glider_lens), wrong))

    # ---- 2. pooling ---------------------------------------------------
    print("== 2. concept census by sub-kind commits (pooling) ==")
    onto = json.load(open(run_dir + "/ontology.json"))
    concepts = onto.get("concepts", {})
    live = {cid for cid, c in concepts.items()
            if not c.get("alias_of")}
    for cid, ctr in sorted(concept_subkinds.items(),
                           key=lambda kv: -sum(kv[1].values())):
        c = concepts.get(str(cid), {})
        tot = sum(ctr.values())
        print("  concept %-4s %s commits %6d by-subkind %s W_C %s "
              "prov %s" % (
                  cid, "LIVE " if str(cid) in live else "alias",
                  tot, dict(ctr.most_common()),
                  ("%.3f" % c["W_C"]) if "W_C" in c else "?",
                  c.get("provenance", "?")))
    gl_concepts = {cid: ctr for cid, ctr in concept_subkinds.items()
                   if any(k.startswith("glider") for k in ctr)}
    pooled = [cid for cid, ctr in gl_concepts.items()
              if len([k for k in ctr if k.startswith("glider")]) > 1
              and min(ctr.get("glider-cw", 0),
                      ctr.get("glider-ccw", 0)) >= 0.1 * sum(ctr.values())]
    print("glider concepts with BOTH halves >= 10%% of commits "
          "(pooled): %s" % (pooled if pooled else "NONE"))

    # ---- 3. wealth trajectories from trace ---------------------------
    if trace_path:
        print("== 3. monitor wealth trajectories (trace snapshots) ==")
        snap_re = re.compile(r"ONTOLOGY SNAPSHOT @ tick (\d+)")
        mon_re = re.compile(
            r"chain (\d+): concept (\d+), W=(-?[\d.]+) \((\d+) events\)")
        traj = defaultdict(list)  # chain -> [(tick, W, n_events)]
        tick = None
        with open(trace_path) as f:
            for line in f:
                m = snap_re.search(line)
                if m:
                    tick = int(m.group(1))
                    continue
                m = mon_re.search(line)
                if m and tick is not None:
                    traj[int(m.group(1))].append(
                        (tick, float(m.group(3)), int(m.group(4))))
        # summarize glider chains: start W, max W, end W, max n_events
        print("glider-chain monitor trajectories "
              "(chain sub start->maxW->endW nev):")
        rows = []
        for ch, pts in sorted(traj.items()):
            s = chain_sub.get(ch, "?")
            if not s.startswith("glider"):
                continue
            ws = [w for _, w, _ in pts]
            rows.append((ch, s, pts[0][1], max(ws), pts[-1][1],
                         pts[-1][2], len(pts)))
        for r in rows[:40]:
            print("  chain %-4d %-10s W0 %+7.3f maxW %+7.3f "
                  "endW %+7.3f events %d snaps %d" % r)
        if len(rows) > 40:
            print("  ... (%d glider chains total)" % len(rows))
        if rows:
            maxw = max(r[3] for r in rows)
            print("MAX monitor wealth ever seen on a glider chain: "
                  "%+.3f (boundary 6.91)" % maxw)
            allev = sorted(set(r[5] for r in rows))
            print("distinct terminal n_events values: %s" % allev)
        nong = [ch for ch in traj if not chain_sub.get(ch, "?")
                .startswith("glider")]
        if nong:
            mx = max(w for ch in nong for _, w, _ in traj[ch])
            print("max wealth on NON-glider chains: %+.3f" % mx)

    # ---- 4-6. mule event census --------------------------------------
    print("== 4. event census ==")
    census = Counter(ev["ev"] for ev in events)
    for k in ("novelty_won", "monitor_fired", "rearbitration",
              "bifurcation", "rollup_fired", "split", "merge",
              "context_acquired", "context_matched",
              "context_monitor_fired"):
        print("  %-24s %d" % (k, census.get(k, 0)))
    for ev in events:
        if ev["ev"] in ("monitor_fired", "rollup_fired", "bifurcation",
                        "split", "rearbitration", "merge"):
            ch = ev.get("chain_id")
            s = chain_sub.get(ch, "?") if ch is not None else "-"
            print("   ", ev["ev"], "tick", ev["tick"],
                  {k: v for k, v in ev.items()
                   if k in ("chain_id", "concept_id", "W", "W_C",
                            "boundary", "verdict", "from_concept",
                            "to_concept", "parent_concept", "new_concept",
                            "new_concept_id", "s_incumbent", "s_winner",
                            "s_shadow", "survivor_id", "absorbed_id",
                            "lambda", "certificate")},
                  "chain-sub:", s)

    # ---- 6b. descendant purity if any bifurcation/split --------------
    if first_bif_tick is not None:
        print("== 6. post-split epochs (first bifurcation tick %d) =="
              % first_bif_tick)
        for epoch in ("pooled", "post-split"):
            print(" epoch %s:" % epoch)
            for cid, ctr in sorted(
                    concept_subkinds_by_epoch[epoch].items()):
                gl = {k: v for k, v in ctr.items()
                      if k.startswith("glider")}
                if not gl:
                    continue
                tot = sum(gl.values())
                top = max(gl.values())
                print("  concept %-4s glider commits %5d sub-purity "
                      "%.3f %s" % (cid, tot, top / tot,
                                   dict(Counter(gl).most_common())))

    # ---- 7. glider prediction channels, pooled vs post-split ---------
    print("== 7. glider prediction channels ==")
    def chan_table(lo, hi, label):
        st = defaultdict(lambda: [0, 0, 0.0, 0])
        for ev in events:
            if ev["ev"] != "prediction_resolved":
                continue
            if not (lo <= ev["tick"] < hi):
                continue
            if not chain_sub.get(ev["chain_id"], "?").startswith(
                    "glider"):
                continue
            for c in ev["channels"]:
                s = st[c["type"]]
                if c["status"] == "confirmed":
                    s[0] += 1
                elif c["status"] == "failed":
                    s[1] += 1
                if c.get("llr_vs_background") is not None:
                    s[2] += c["llr_vs_background"]
                    s[3] += 1
        print(" %s:" % label)
        for chn in sorted(st):
            c, f, tot_llr, n_llr = st[chn]
            tot = c + f
            print("  %-6s confirm %6d fail %5d rate %.3f "
                  "mean_llr %+.3f" % (
                      chn, c, f, c / tot if tot else float("nan"),
                      tot_llr / n_llr if n_llr else float("nan")))
    last_tick = truth[-1]["tick"]
    if first_bif_tick is not None:
        chan_table(0, first_bif_tick, "pooled epoch [0, %d)"
                   % first_bif_tick)
        chan_table(first_bif_tick, last_tick + 1,
                   "post-split epoch [%d, %d]"
                   % (first_bif_tick, last_tick))
    else:
        chan_table(0, last_tick + 1,
                   "pooled epoch (NO split ever happened)")

    # ---- 8. appearance-only k-means ----------------------------------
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
        cent = data[rng.choice(len(data), k, replace=False)].copy()
        for _ in range(iters):
            d = ((data[:, None, :] - cent[None, :, :]) ** 2).sum(-1)
            lab = d.argmin(1)
            for j in range(k):
                if (lab == j).any():
                    cent[j] = data[lab == j].mean(0)
        return lab

    def purity(lab, ref):
        n = 0
        ref = np.asarray(ref)
        for j in set(lab.tolist()):
            n += Counter(ref[lab == j].tolist()).most_common(1)[0][1]
        return n / len(ref)

    def ari(lab, ref):
        ref = np.asarray(ref)
        cats = {c: i for i, c in enumerate(sorted(set(ref.tolist())))}
        r = np.asarray([cats[c] for c in ref.tolist()])
        n = len(r)
        table = np.zeros((lab.max() + 1, r.max() + 1))
        for a, b in zip(lab, r):
            table[a, b] += 1
        def comb2(v):
            return v * (v - 1) / 2.0
        sum_ij = comb2(table).sum()
        a_i = comb2(table.sum(1)).sum()
        b_j = comb2(table.sum(0)).sum()
        exp = a_i * b_j / comb2(n)
        mx = 0.5 * (a_i + b_j)
        return (sum_ij - exp) / (mx - exp) if mx != exp else 0.0

    print("== 8. appearance-only k-means (hue,size,shape) ==")
    lab3 = kmeans(x, 3)
    print("  k=3 kind purity %.3f ari %.3f" % (
        purity(lab3, kinds), ari(lab3, kinds)))
    gm = np.asarray([s.startswith("glider") for s in subs])
    lab2 = kmeans(x[gm], 2)
    print("  k=2 within glider SUB-KIND purity %.3f ari %.3f "
          "(expected ~0.5, ~0.0)" % (
              purity(lab2, np.asarray(subs)[gm]),
              ari(lab2, np.asarray(subs)[gm])))

    ls = [e for e in events if e["ev"] == "tick_summary"][-1]
    print("final tick_summary:", {k: ls[k] for k in (
        "tick", "n_concepts", "n_contexts", "n_tracks", "p_new")})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
