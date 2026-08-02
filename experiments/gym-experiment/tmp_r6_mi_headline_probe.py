"""Round-6 headline probe: mule-insight 20k seed 1 (ruling-#13
certification run). Produces the full monitor evidence chain the
round-6 brief requires:
  1. glider chain lengths + chain sub-kind purity
  2. whether the kind pools (concept x object / sub-kind census)
  3. fires (monitor_fired joined to chain kind/sub-kind)
  4. re-arbitration verdicts
  5. descendant sub-kind purity (bifurcation / split provenance)
  6. curl prediction: per-concept-regime confirm rate + mean
     llr_vs_background on glider chains, pooled vs split epochs
  7. appearance-columns k-means (proposal gym-mule.md Section 5 recipe)
Usage: python3 tmp_r6_mi_headline_probe.py <run-id>     ASCII only.
"""

import json
import os
import sys
from collections import Counter, defaultdict

import numpy as np

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")


def load_jsonl(run, name):
    out = []
    with open(os.path.join(RUNS, run, name)) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def alias_resolve(dump, cid):
    seen = set()
    k = str(cid)
    con = dump["concepts"]
    while k in con and con[k].get("alias_of") is not None and k not in seen:
        seen.add(k)
        k = str(con[k]["alias_of"])
    return int(k)


def subkind(object_id):
    """glider-cw#0 -> glider-cw; pulser#0 -> pulser."""
    return object_id.split("#")[0]


def kind(object_id):
    s = subkind(object_id)
    return "glider" if s.startswith("glider") else s


def main(run):
    print("=" * 70)
    print("RUN", run)
    evs = load_jsonl(run, "events.jsonl")
    truth = {t["tick"]: t for t in load_jsonl(run, "truth.jsonl")}
    dump = json.load(open(os.path.join(RUNS, run, "ontology.json")))

    # ---- join: every match_committed -> object_id ----------------------
    chain_obj = defaultdict(Counter)      # chain -> object commits
    chain_concept = defaultdict(Counter)  # chain -> resolved concept commits
    con_obj = defaultdict(Counter)        # resolved concept -> object commits
    con_obj_raw = defaultdict(Counter)    # unresolved (per-epoch honest)
    chain_ticks = defaultdict(list)
    # chain -> list of (tick, raw concept) in order, for epoch splits
    chain_commits = defaultdict(list)
    for e in evs:
        if e["ev"] != "match_committed":
            continue
        t = truth.get(e["tick"])
        if t is None:
            continue
        tok = None
        for tk in t["tokens"]:
            if tk["idx"] == e["token_idx"]:
                tok = tk
                break
        if tok is None:
            continue
        oid = tok["object_id"]
        ch = e["chain_id"]
        chain_obj[ch][oid] += 1
        rcid = alias_resolve(dump, e["concept_id"])
        chain_concept[ch][rcid] += 1
        con_obj[rcid][oid] += 1
        con_obj_raw[e["concept_id"]][oid] += 1
        chain_ticks[ch].append(e["tick"])
        chain_commits[ch].append((e["tick"], e["concept_id"]))

    # ---- 1. chain lengths + purity -------------------------------------
    print("\n-- 1. CHAINS (length = match_committed count) --")
    by_kind = defaultdict(list)
    glider_purity = []          # (chain, length, sub-kind purity)
    chain_major = {}
    for ch, cnt in chain_obj.items():
        oid, n_maj = cnt.most_common(1)[0]
        total = sum(cnt.values())
        chain_major[ch] = oid
        by_kind[kind(oid)].append(total)
        if kind(oid) == "glider":
            sk = Counter()
            for o, n in cnt.items():
                sk[subkind(o)] += n
            glider_purity.append((ch, total,
                                  sk.most_common(1)[0][1] / total))
    for k in sorted(by_kind):
        arr = sorted(by_kind[k])
        n = len(arr)
        print("  %-8s chains=%-4d len median=%-6d p90=%-6d max=%-6d"
              % (k, n, arr[n // 2], arr[int(n * 0.9) - 1 if n > 1 else 0],
                 arr[-1]))
    if glider_purity:
        ps = sorted(p for _, _, p in glider_purity)
        print("  glider chain SUB-KIND purity: median %.4f min %.4f"
              % (ps[len(ps) // 2], ps[0]))
        big = [(ch, ln, p) for ch, ln, p in glider_purity if ln >= 100]
        if big:
            print("  glider chains >=100 commits: n=%d purity min=%.4f"
                  % (len(big), min(p for _, _, p in big)))

    # ---- 2. pooling census ---------------------------------------------
    print("\n-- 2. POOLING (resolved concept -> commits by sub-kind) --")
    glider_total = 0
    glider_by_con = Counter()
    for cid in sorted(con_obj):
        cnt = con_obj[cid]
        total = sum(cnt.values())
        sks = Counter()
        for o, n in cnt.items():
            sks[subkind(o)] += n
        objs = Counter()
        for o, n in cnt.items():
            objs[o] += n
        g = sum(n for o, n in cnt.items() if kind(o) == "glider")
        glider_total += g
        glider_by_con[cid] += g
        print("  concept %-4d n=%-6d subkinds=%s" % (cid, total, dict(sks)))
        print("             objects=%s" % objs.most_common(8))
    if glider_total:
        top_cid, top_n = glider_by_con.most_common(1)[0]
        print("  GLIDER commits total=%d  top-concept share=%.3f (concept %d)"
              % (glider_total, top_n / glider_total, top_cid))
        # pooled = any concept whose glider commits span >1 individual
        for cid, g in glider_by_con.most_common():
            if g == 0:
                continue
            inds = set(o for o in con_obj[cid] if kind(o) == "glider")
            both = (any(subkind(o) == "glider-cw" for o in inds)
                    and any(subkind(o) == "glider-ccw" for o in inds))
            print("    concept %-4d glider commits=%-6d individuals=%d "
                  "spans-both-halves=%s" % (cid, g, len(inds), both))

    # ---- 3-4. fires + rearbitration verdicts ---------------------------
    print("\n-- 3/4. MONITOR FIRES + RE-ARBITRATION --")
    fires = [e for e in evs if e["ev"] == "monitor_fired"]
    rearbs = [e for e in evs if e["ev"] == "rearbitration"]
    print("  monitor_fired=%d rearbitration=%d" % (len(fires), len(rearbs)))
    for e in fires:
        oid = chain_major.get(e["chain_id"], "?")
        print("  fire t=%-6d chain=%-4d concept=%-4d W=%.2f boundary=%.2f "
              "chain-major-obj=%s" % (e["tick"], e["chain_id"],
                                      e["concept_id"], e["W"],
                                      e["boundary"], oid))
    for e in rearbs:
        oid = chain_major.get(e["chain_id"], "?")
        print("  rearb t=%-6d chain=%-4d verdict=%-9s from=%-4d to=%s "
              "s_inc=%.2f s_win=%.2f s_shadow=%.2f obj=%s"
              % (e["tick"], e["chain_id"], e["verdict"], e["from_concept"],
                 e["to_concept"], e["s_incumbent"], e["s_winner"],
                 e["s_shadow"], oid))

    # ---- 5. bifurcation / split / rollup + descendant purity -----------
    print("\n-- 5. BIFURCATION / SPLIT / ROLLUP + DESCENDANT PURITY --")
    bifs = [e for e in evs if e["ev"] == "bifurcation"]
    splits = [e for e in evs if e["ev"] == "split"]
    rollups = [e for e in evs if e["ev"] == "rollup_fired"]
    merges = [e for e in evs if e["ev"] == "merge"]
    print("  bifurcation=%d split=%d rollup_fired=%d merge=%d"
          % (len(bifs), len(splits), len(rollups), len(merges)))
    for e in bifs:
        nc = e["new_concept"]
        cnt = con_obj_raw.get(nc, Counter())
        total = sum(cnt.values())
        sks = Counter()
        for o, n in cnt.items():
            sks[subkind(o)] += n
        pur = (sks.most_common(1)[0][1] / total) if total else float("nan")
        print("  bif t=%-6d chain=%-4d parent=%-4d new=%-4d cert=%s"
              % (e["tick"], e["chain_id"], e["parent_concept"], nc,
                 e.get("certificate", "")[:60]))
        print("      descendant census=%s purity=%.4f n=%d"
              % (dict(sks), pur, total))
    for e in splits:
        nc = e["new_concept_id"]
        cnt = con_obj_raw.get(nc, Counter())
        total = sum(cnt.values())
        sks = Counter()
        for o, n in cnt.items():
            sks[subkind(o)] += n
        print("  split t=%-6d concept=%-4d new=%-4d lambda=%.2f census=%s"
              % (e["tick"], e["concept_id"], nc, e.get("lambda", 0.0),
                 dict(sks)))
    for e in rollups:
        print("  rollup t=%-6d concept=%-4d W_C=%.3f"
              % (e["tick"], e["concept_id"], e["W_C"]))
    for e in merges:
        s, a = e["survivor_id"], e["absorbed_id"]
        ks = Counter()
        for o, n in con_obj_raw.get(a, Counter()).items():
            ks[subkind(o)] += n
        print("  merge t=%-6d survivor=%-4d absorbed=%-4d lambda=%.2f "
              "eta=%.2f absorbed-census=%s"
              % (e["tick"], s, a, e.get("lambda", 0.0), e.get("eta", 0.0),
                 dict(ks)))

    # W_C rollup wealth at dump
    print("  dump W_C (rollup wealth) on concepts with glider commits:")
    for cid, g in glider_by_con.most_common():
        c = dump["concepts"].get(str(cid))
        if c is not None and g > 0:
            print("    concept %-4d glider-commits=%-6d W_C=%.4f"
                  % (cid, g, c.get("W_C", 0.0)))

    # ---- 6. curl prediction by epoch -----------------------------------
    print("\n-- 6. CURL PREDICTION on glider chains --")
    # epoch boundary = first bifurcation/split tick if any, else none
    split_tick = min([e["tick"] for e in bifs + splits], default=None)
    pre = {"n": 0, "conf": 0, "llr": 0.0}
    post = {"n": 0, "conf": 0, "llr": 0.0}
    for e in evs:
        if e["ev"] != "prediction_resolved":
            continue
        oid = chain_major.get(e["chain_id"])
        if oid is None or kind(oid) != "glider":
            continue
        for chn in e["channels"]:
            if chn["type"] != "curl" or chn["status"] == "expired":
                continue
            tgt = (post if (split_tick is not None
                            and e["tick"] > split_tick) else pre)
            tgt["n"] += 1
            if chn["status"] == "confirmed":
                tgt["conf"] += 1
            if chn.get("llr_vs_background") is not None:
                tgt["llr"] += chn["llr_vs_background"]
    for name, d in (("pooled-epoch", pre), ("post-split", post)):
        if d["n"]:
            print("  %-12s n=%-6d confirm=%.4f mean-llr-vs-bg=%.3f"
                  % (name, d["n"], d["conf"] / d["n"], d["llr"] / d["n"]))
        else:
            print("  %-12s n=0" % name)
    if split_tick is None:
        print("  (no bifurcation/split event: post-split epoch empty; "
              "pooled-epoch row is the whole run)")
    # last-quarter curl on glider chains, for trend
    tmax = max(truth)
    lq = {"n": 0, "conf": 0, "llr": 0.0}
    for e in evs:
        if e["ev"] != "prediction_resolved" or e["tick"] <= tmax * 3 // 4:
            continue
        oid = chain_major.get(e["chain_id"])
        if oid is None or kind(oid) != "glider":
            continue
        for chn in e["channels"]:
            if chn["type"] != "curl" or chn["status"] == "expired":
                continue
            lq["n"] += 1
            if chn["status"] == "confirmed":
                lq["conf"] += 1
            if chn.get("llr_vs_background") is not None:
                lq["llr"] += chn["llr_vs_background"]
    if lq["n"]:
        print("  last-quarter glider curl: n=%d confirm=%.4f mean-llr=%.3f"
              % (lq["n"], lq["conf"] / lq["n"], lq["llr"] / lq["n"]))

    # ---- 7. appearance-columns k-means (Section 5 recipe) --------------
    print("\n-- 7. APPEARANCE-ONLY K-MEANS (hue,size,shape; Section 5) --")
    rng = np.random.default_rng(0)
    rows = []
    labs = []
    for t in truth.values():
        for tk in t["tokens"]:
            tr = tk["true"]
            rows.append([tr["hue"], tr["size"], tr["shape"]])
            labs.append(subkind(tk["object_id"]))
    X = np.asarray(rows)
    labs = np.asarray(labs)
    # k=2 within the glider kind on the hidden split
    gm = np.array([l.startswith("glider") for l in labs])
    Xg, lg = X[gm], labs[gm]
    sub = rng.choice(len(Xg), size=min(8000, len(Xg)), replace=False)
    Xg, lg = Xg[sub], lg[sub]

    def kmeans(X, k, iters=50):
        cent = X[rng.choice(len(X), size=k, replace=False)]
        for _ in range(iters):
            d = ((X[:, None, :] - cent[None]) ** 2).sum(-1)
            asg = d.argmin(1)
            for j in range(k):
                if (asg == j).any():
                    cent[j] = X[asg == j].mean(0)
        return asg

    asg = kmeans(Xg, 2)
    pur = 0
    for j in range(2):
        m = asg == j
        if m.any():
            pur += Counter(lg[m]).most_common(1)[0][1]
    print("  k=2 within gliders: sub-kind purity=%.4f (0.5 = chance)"
          % (pur / len(lg)))


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
