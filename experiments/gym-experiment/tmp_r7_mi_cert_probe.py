"""Round-7 mule-insight 20k CERTIFICATION probe (ruling #13, post-BUG-14
rerun). Extends tmp_r6_mi20k_cert_probe.py; the monitor evidence chain
now comes from the instrumented twin's per-event wealth.jsonl
(tmp_r7_monitor_probe.py) instead of 50-tick trace snapshots (the
round-6 R6-MI-4(b) undersampling correction), and adds the round-7
questions:

  0. twin identity: sha256(events.jsonl) headline vs probe twin (both
     run under PYTHONHASHSEED=0, harness _pin_hash_seed);
  1. glider chain lengths + per-chain individual and SUB-KIND purity;
  2. does the glider kind POOL: concept census by sub-kind commits;
  3. per-chain monitor event counts vs chain length (round 6: frozen at
     3-7 on the birth tick regardless of length; must GROW now) +
     event-key kind census (round 6: {"feature"} only) + monitors with
     events on >1 tick (round 6: 0);
  4. wealth TRAJECTORIES on glider chains, per-event resolution:
     W0 / maxW / endW / n_events, boundary crossings;
  5. monitor_fired census joined to chain sub-kind; rearbitration
     verdicts (s_incumbent / s_winner / s_shadow); bifurcations;
  6. descendant sub-kind purity by epoch if any split occurs;
  7. post-split curl prediction vs pooled parent (per-channel confirm
     rate + mean llr, pooled epoch vs post-first-bifurcation epoch);
  8. appearance-only k-means (lattice validity re-check on the run's
     own truth stream);
  9. PER-INDIVIDUAL monitor behavior (the TF-2a/T-3 fallback readout if
     the pooled premise still does not form): for each individual's
     chains, is behavior stable -> monitor quiet, and does wealth
     ACCUMULATE with evidence (n_events growth, W drift) rather than
     freeze?

Usage: python3 tmp_r7_mi_cert_probe.py runs/r7-mi-20k-s1 \
           runs/r7-mi-20k-s1-probe
ASCII only. numpy only. Read-only.
"""

from __future__ import annotations

import hashlib
import json
import os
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


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(run_dir, probe_dir):
    events = load_jsonl(run_dir + "/events.jsonl")
    truth = load_jsonl(run_dir + "/truth.jsonl")
    truth_by_tick = {t["tick"]: t for t in truth}
    wealth = load_jsonl(probe_dir + "/wealth.jsonl")

    # ---- 0. twin identity -------------------------------------------
    print("== 0. twin identity ==")
    h1 = sha(run_dir + "/events.jsonl")
    h2 = sha(probe_dir + "/events.jsonl")
    print("  headline events sha256 %s" % h1[:16])
    print("  probe    events sha256 %s -> %s" % (
        h2[:16], "IDENTICAL" if h1 == h2 else "DIFFER (BUG-16 check!)"))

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
    chain_obj = {}
    chain_subpurity = {}
    for ch, ctr in chain_objs.items():
        subctr = Counter()
        for oid, n in ctr.items():
            subctr[sub_of(oid)] += n
        top, n = subctr.most_common(1)[0]
        chain_sub[ch] = top
        chain_subpurity[ch] = n / sum(subctr.values())
        chain_obj[ch] = ctr.most_common(1)[0][0]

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

    # ---- 3. monitor SUPPLY: n_events vs chain length ------------------
    print("== 3. monitor evidence supply (per-event wealth stream) ==")
    key_kinds = Counter()
    per_chain_events = {}
    per_chain_ticks = defaultdict(set)
    traj = defaultdict(list)  # chain -> [(tick, W, n_events, keykind)]
    for r in wealth:
        kk = r["key"][0].split("#")[0]
        key_kinds[kk] += 1
        c = r["chain"]
        per_chain_events[c] = max(per_chain_events.get(c, 0),
                                  r["n_events"])
        per_chain_ticks[c].add(r["tick"])
        traj[c].append((r["tick"], r["W"], r["n_events"], kk))
    print("event-key kind census (round 6: feature only):",
          dict(key_kinds.most_common()))
    print("monitors with >=1 logged event: %d" % len(per_chain_events))
    multi = sum(1 for c in per_chain_ticks
                if len(per_chain_ticks[c]) > 1)
    print("monitors with events on >1 tick (round 6: 0): %d" % multi)
    hist = Counter(per_chain_events.values())
    top_hist = dict(sorted(hist.items())[:12])
    print("n_events histogram (low end): %s ... max %d" % (
        top_hist, max(per_chain_events.values())
        if per_chain_events else 0))
    print("chain-length bucket -> monitor n_events "
          "(round 6: frozen 3-7 in every bucket):")
    buckets = [(1, 9), (10, 49), (50, 199), (200, 999), (1000, 10**9)]
    for lo, hi in buckets:
        sel = [per_chain_events[c] for c in per_chain_events
               if lo <= chain_commits.get(c, 0) <= hi]
        if sel:
            print("  len %4d-%-6s n=%3d  mean_events %8.1f  "
                  "median %5d  max %5d" % (
                      lo, str(hi) if hi < 10**9 else "+", len(sel),
                      sum(sel) / len(sel),
                      sorted(sel)[len(sel) // 2], max(sel)))
        else:
            print("  len %4d-%-6s n=0" % (
                lo, str(hi) if hi < 10**9 else "+"))
    # correlation, glider chains only
    xs, ys = [], []
    for c in per_chain_events:
        if chain_sub.get(c, "").startswith("glider"):
            xs.append(chain_commits.get(c, 0))
            ys.append(per_chain_events[c])
    if len(xs) > 2:
        r = float(np.corrcoef(xs, ys)[0, 1])
        print("glider chains: corr(chain length, n_events) = %.3f "
              "(n=%d; round 6: undefined/0 -- supply frozen)"
              % (r, len(xs)))

    # ---- 4. wealth trajectories on glider chains ----------------------
    print("== 4. glider-chain wealth trajectories (per-event) ==")
    rows = []
    for ch, pts in sorted(traj.items()):
        s = chain_sub.get(ch, "?")
        if not s.startswith("glider"):
            continue
        ws = [w for _, w, _, _ in pts]
        rows.append((ch, s, pts[0][1], max(ws), pts[-1][1],
                     pts[-1][2], len(per_chain_ticks[ch])))
    rows.sort(key=lambda r: -r[3])
    for r in rows[:30]:
        print("  chain %-5d %-10s W0 %+8.3f maxW %+8.3f endW %+8.3f "
              "events %5d ticks-with-events %5d" % r)
    if len(rows) > 30:
        print("  ... (%d glider chains with logged monitors)" % len(rows))
    if rows:
        print("MAX wealth on a glider chain: %+.3f (boundary 6.908)"
              % max(r[3] for r in rows))
        over = [r for r in rows if r[3] >= 6.908]
        print("glider chains that ever crossed the boundary: %d" %
              len(over))
    nong = [(ch, pts) for ch, pts in traj.items()
            if not chain_sub.get(ch, "?").startswith("glider")]
    if nong:
        mx = max(w for _, pts in nong for _, w, _, _ in pts)
        print("max wealth on NON-glider chains: %+.3f" % mx)

    # ---- 5. event census / fires / verdicts ---------------------------
    print("== 5. event census ==")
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
            o = chain_obj.get(ch, "?") if ch is not None else "-"
            print("   ", ev["ev"], "tick", ev["tick"],
                  {k: v for k, v in ev.items()
                   if k in ("chain_id", "concept_id", "W", "W_C",
                            "boundary", "verdict", "from_concept",
                            "to_concept", "parent_concept", "new_concept",
                            "new_concept_id", "s_incumbent", "s_winner",
                            "s_shadow", "survivor_id", "absorbed_id",
                            "lambda", "lam", "theta_m", "eta",
                            "certificate")},
                  "chain-sub:", s, "obj:", o)

    # ---- 6. descendant purity if any bifurcation/split ----------------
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

    # ---- 7. glider prediction channels, pooled vs post-split ----------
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

    # ---- 8. appearance-only k-means -----------------------------------
    rows8, kinds, subs = [], [], []
    for t in truth:
        for tok in t["tokens"]:
            tr = tok["true"]
            rows8.append([tr["hue"], tr["size"], tr["shape"]])
            kinds.append(tok["kind"])
            subs.append(sub_of(tok["object_id"]))
    x = np.asarray(rows8)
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

    print("== 8. appearance-only k-means (hue,size,shape) ==")
    lab3 = kmeans(x, 3)
    print("  k=3 kind purity %.3f" % purity(lab3, kinds))
    gm = np.asarray([s.startswith("glider") for s in subs])
    lab2 = kmeans(x[gm], 2)
    print("  k=2 within glider SUB-KIND purity %.3f "
          "(design premise ~0.5; seed pre-check R7-MI-1)" % (
              purity(lab2, np.asarray(subs)[gm])))

    # ---- 9. per-individual monitor behavior (TF-2a/T-3 fallback) ------
    print("== 9. per-individual monitor behavior ==")
    fired_chains = {ev.get("chain_id") for ev in events
                    if ev["ev"] == "monitor_fired"}
    by_obj = defaultdict(list)
    for ch, pts in traj.items():
        o = chain_obj.get(ch)
        if o is None:
            continue
        by_obj[o].append((ch, pts))
    for o in sorted(by_obj):
        chains = by_obj[o]
        tot_ev = sum(pts[-1][2] for _, pts in chains)
        max_w = max(w for _, pts in chains for _, w, _, _ in pts)
        end_w = [pts[-1][1] for _, pts in chains]
        n_fired = sum(1 for ch, _ in chains if ch in fired_chains)
        main_len = max(chain_commits.get(ch, 0) for ch, _ in chains)
        print("  %-14s chains %2d longest %5d  total n_events %6d  "
              "maxW %+8.3f  endW(last) %+8.3f  fires %d" % (
                  o, len(chains), main_len, tot_ev, max_w,
                  end_w[-1], n_fired))
    ls = [e for e in events if e["ev"] == "tick_summary"][-1]
    print("final tick_summary:", {k: ls[k] for k in (
        "tick", "n_concepts", "n_contexts", "n_tracks", "p_new")})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
