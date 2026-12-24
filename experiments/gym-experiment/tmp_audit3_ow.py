# Round-3 mechanism audit probe: ObjectWorld runs (BUG-6 localization,
# A-1 residual churn, context-tier detector behavior, A-4 monitors).
# Usage: python3 tmp_audit3_ow.py <rundir> [outjson]
import json, sys, math, collections

rundir = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else None

# ---- truth pass --------------------------------------------------------
label_by_tick = {}
obj_by_tok = {}    # (tick, idx) -> (object_id, kind, occlusion)
attend_ticks = collections.defaultdict(list)  # object_id -> ticks attended
with open(rundir + "/truth.jsonl") as f:
    for line in f:
        d = json.loads(line)
        t = d["tick"]
        label_by_tick[t] = d["context_label"]
        for tok in d["tokens"]:
            obj_by_tok[(t, tok["idx"])] = (
                tok["object_id"], tok["kind"], tok.get("occlusion_level", 0.0))
            attend_ticks[tok["object_id"]].append(t)

maxtick = max(label_by_tick)
transitions = []
prev = None
for t in sorted(label_by_tick):
    lab = label_by_tick[t]
    if prev is not None and lab != prev:
        transitions.append(t)
    prev = lab

Q = maxtick / 4.0
def quarter(t):
    return min(3, int((t - 1) / Q))

def pct(v, q):
    if not v:
        return None
    s = sorted(v)
    return s[min(len(s) - 1, int(q * len(s)))]

# ---- events pass -------------------------------------------------------
novelty = []             # (tick, token_idx, new_concept_id, margin)
commits = []             # (tick, concept_id, kind, chain_id)
chain_len = collections.Counter()
chain_kind = collections.defaultdict(collections.Counter)
merges = []              # (tick, surv, absorbed)
mon_fired = []
rearbs = []
bifs = []                # concept-tier bifurcation events
ctx_fired_per_1k = collections.Counter()
ctx_rearb = []
ctx_acquired = []
ctx_committed_last_q = collections.Counter()
ctx_matched_margin = [[] for _ in range(4)]
psamp = {}
cands = {}

with open(rundir + "/events.jsonl") as f:
    for line in f:
        d = json.loads(line)
        ev = d["ev"]
        t = d.get("tick", 0)
        if ev == "match_committed":
            info = obj_by_tok.get((t, d["token_idx"]))
            k = info[1] if info else None
            commits.append((t, d["concept_id"], k, d["chain_id"]))
            chain_len[d["chain_id"]] += 1
            if k:
                chain_kind[d["chain_id"]][k] += 1
        elif ev == "novelty_won":
            m = None
            if d.get("best_existing_score") is not None:
                m = d["score_novelty"] - d["best_existing_score"]
            novelty.append((t, d["token_idx"], d["new_concept_id"], m))
        elif ev == "merge":
            merges.append((t, d["survivor_id"], d["absorbed_id"]))
        elif ev == "monitor_fired":
            mon_fired.append((t, d["W"], d["chain_id"]))
        elif ev == "rearbitration":
            rearbs.append(d)
        elif ev == "bifurcation":
            bifs.append(d)
        elif ev == "context_monitor_fired":
            ctx_fired_per_1k[(t - 1) // 1000] += 1
        elif ev == "context_rearbitration":
            ctx_rearb.append((t, d["verdict"]))
        elif ev == "context_acquired":
            ctx_acquired.append(t)
        elif ev == "context_matched":
            ctx_matched_margin[quarter(t)].append(
                d["score"] - d["score_novelty"])
            if t > 0.75 * maxtick:
                ctx_committed_last_q[d["context_id"]] += 1
        elif ev == "tick_summary":
            if t % 1000 == 0 or t == 1:
                psamp[t] = (d.get("p_new"), d.get("p_new_ctx"))
                cands[t] = d.get("total_candidates_scored")

# ---- A-1: novelty per individual, redundancy ---------------------------
first_spawn_seen = set()
per_obj_novelty = collections.Counter()
redundant = []           # (tick, object_id, kind, occl, gap, margin, cid)
novelty_kind = collections.Counter()
zero_evidence_like = 0
for (t, idx, cid, m) in novelty:
    info = obj_by_tok.get((t, idx))
    if info is None:
        continue
    oid, kind, occ = info
    per_obj_novelty[oid] += 1
    novelty_kind[kind] += 1
    if oid in first_spawn_seen:
        ticks = attend_ticks[oid]
        # gap = t - last attended tick strictly before t
        import bisect
        i = bisect.bisect_left(ticks, t)
        gap = t - ticks[i - 1] if i > 0 else None
        redundant.append((t, oid, kind, occ, gap, m, cid))
    else:
        first_spawn_seen.add(oid)

n_individuals = len(attend_ticks)
n_spawned = len(per_obj_novelty)
red_gaps = [r[4] for r in redundant if r[4] is not None]
red_occ = [r[3] for r in redundant]
red_margin = [r[5] for r in redundant if r[5] is not None]
red_by_q = collections.Counter(quarter(r[0]) for r in redundant)
red_kind = collections.Counter(r[2] for r in redundant)

# same-tick merge absorption of redundant spawns
merge_by_absorbed = {}
for (t, sv, ab) in merges:
    merge_by_absorbed.setdefault(ab, t)
absorbed_fast = 0
for r in redundant:
    mt = merge_by_absorbed.get(r[6])
    if mt is not None and mt - r[0] <= 1:
        absorbed_fast += 1

# ---- concept kind mixing / absorption ----------------------------------
ckind = collections.defaultdict(collections.Counter)
for t, cid, k, ch in commits:
    if k:
        ckind[cid][k] += 1
maj = {cid: c.most_common(1)[0][0] for cid, c in ckind.items()}
wrong_by_q = [0, 0, 0, 0]
tot_by_q = [0, 0, 0, 0]
for t, cid, k, ch in commits:
    if not k:
        continue
    q = quarter(t)
    tot_by_q[q] += 1
    if maj.get(cid) != k:
        wrong_by_q[q] += 1
mixed_concepts = []
for cid, c in ckind.items():
    n = sum(c.values())
    if n >= 200:
        top, topn = c.most_common(1)[0]
        if topn / n < 0.9:
            mixed_concepts.append((cid, n, c.most_common(3)))
mixed_concepts.sort(key=lambda x: -x[1])

# mimic/grazer shared concepts + fires on them
mg_shared = []
for cid, c in ckind.items():
    if c.get("mimic", 0) >= 20 and c.get("grazer", 0) >= 20:
        mg_shared.append((cid, c["mimic"], c["grazer"]))
bif_kinds = collections.Counter()
for d in bifs:
    ck = chain_kind.get(d["chain_id"])
    if ck:
        bif_kinds[ck.most_common(1)[0][0]] += 1

# monitor fire chain kinds and whether chain was on a mimic/grazer concept
mg_ids = set(c for c, _, _ in mg_shared)
fires_on_mg = 0
for (t, w, ch) in mon_fired:
    ck = chain_kind.get(ch)
    if ck and ck.most_common(1)[0][0] in ("mimic", "grazer"):
        fires_on_mg += 1

# ---- context tier ------------------------------------------------------
ctx_births_per_2k = collections.Counter()
for t in ctx_acquired:
    ctx_births_per_2k[(t - 1) // 2000] += 1
ctx_verdicts = collections.Counter(v for _, v in ctx_rearb)
ctx_verdicts_last_q = collections.Counter(
    v for t, v in ctx_rearb if t > 0.75 * maxtick)

cl = list(chain_len.values())

res = {
    "run": rundir,
    "maxtick": maxtick,
    "n_situation_transitions": len(transitions),
    "p_new_p_newctx_every_4k": {t: psamp[t] for t in sorted(psamp)
                                if t % 4000 == 0 or t == 1},
    "candidates_every_4k": {t: cands[t] for t in sorted(cands)
                            if t % 4000 == 0},
    # A-1 localization outcome
    "distinct_individuals_attended": n_individuals,
    "individuals_spawned": n_spawned,
    "novelty_total": len(novelty),
    "novelty_per_spawned_individual": round(len(novelty) / n_spawned, 3),
    "redundant_spawns": len(redundant),
    "redundant_fraction_of_novelty": round(len(redundant) / len(novelty), 3),
    "redundant_by_quarter": [red_by_q.get(i, 0) for i in range(4)],
    "redundant_gap": {"med": pct(red_gaps, .5), "p90": pct(red_gaps, .9),
                      "frac_le1": round(sum(1 for g in red_gaps if g <= 1)
                                        / len(red_gaps), 3) if red_gaps else None},
    "redundant_occlusion": {"med": pct(red_occ, .5), "p90": pct(red_occ, .9)},
    "redundant_margin": {"med": pct(red_margin, .5),
                         "p90": pct(red_margin, .9)},
    "redundant_kind_top6": red_kind.most_common(6),
    "objects_with_multi_spawn": sum(1 for v in per_obj_novelty.values()
                                    if v > 1),
    "max_spawns_one_object": max(per_obj_novelty.values(), default=0),
    "merges_total": len(merges),
    "redundant_absorbed_within_1_tick": absorbed_fast,
    # absorption / kind mixing
    "wrong_kind_rate_by_quarter": [
        round(w / t, 4) if t else None for w, t in zip(wrong_by_q, tot_by_q)],
    "mixed_concepts_ge200_lt90pct": len(mixed_concepts),
    "top_mixed": mixed_concepts[:8],
    "top_share_concept": max(
        ((cid, sum(c.values())) for cid, c in ckind.items()),
        key=lambda x: x[1]),
    "total_commits": len(commits),
    # A-4
    "concept_monitor_fires": len(mon_fired),
    "fire_W": {"med": pct([w for _, w, _ in mon_fired], .5),
               "p90": pct([w for _, w, _ in mon_fired], .9)},
    "fires_by_quarter": collections.Counter(
        quarter(t) for t, _, _ in mon_fired),
    "concept_rearb_verdicts": collections.Counter(
        d["verdict"] for d in rearbs),
    "bifurcation_kinds": bif_kinds,
    "mimic_grazer_shared_concepts": len(mg_shared),
    "mg_shared_top": sorted(mg_shared, key=lambda x: -(x[1] + x[2]))[:6],
    "fires_on_mimic_or_grazer_chains": fires_on_mg,
    "chain_len": {"med": pct(cl, .5), "p90": pct(cl, .9),
                  "max": max(cl, default=None), "n_chains": len(cl)},
    # context tier
    "ctx_acquired_total": len(ctx_acquired),
    "ctx_births_per_2k": [ctx_births_per_2k.get(i, 0)
                          for i in range(int(maxtick // 2000))],
    "ctx_fires_per_1k_first5_last5": (
        [ctx_fired_per_1k.get(i, 0) for i in range(5)],
        [ctx_fired_per_1k.get(i, 0)
         for i in range(int(maxtick // 1000) - 5, int(maxtick // 1000))]),
    "ctx_rearb_verdicts": dict(ctx_verdicts),
    "ctx_rearb_verdicts_last_q": dict(ctx_verdicts_last_q),
    "effective_contexts_last_q": len(ctx_committed_last_q),
    "ctx_top_share_last_q": (round(max(ctx_committed_last_q.values())
                                   / sum(ctx_committed_last_q.values()), 3)
                             if ctx_committed_last_q else None),
    "ctx_argmax_margin_by_quarter": [
        {"med": round(pct(m, .5), 1) if m else None,
         "p90": round(pct(m, .9), 1) if m else None} for m in ctx_matched_margin],
}

txt = json.dumps(res, indent=1, default=str)
print(txt)
if out:
    with open(out, "w") as f:
        f.write(txt)
