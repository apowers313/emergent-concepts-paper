# Round-3 mechanism audit probe: GridCreatures runs (F1-A detector, A-3,
# localization side effects). Single pass over truth/events/metrics.
# Usage: python3 tmp_audit3_gc.py <rundir> [outjson]
import json, sys, math, collections

rundir = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else None

# ---- truth pass: context label per tick, kind per (tick, idx) ----------
label_by_tick = {}
kind_by_tok = {}
occl_by_tok = {}
with open(rundir + "/truth.jsonl") as f:
    for line in f:
        d = json.loads(line)
        t = d["tick"]
        label_by_tick[t] = d["context_label"]
        for tok in d["tokens"]:
            kind_by_tok[(t, tok["idx"])] = tok["kind"]
            occl_by_tok[(t, tok["idx"])] = tok.get("occlusion_level", 0.0)

maxtick = max(label_by_tick)
transitions = []  # ticks where label changes vs previous tick
prev = None
for t in sorted(label_by_tick):
    lab = label_by_tick[t]
    if prev is not None and lab != prev:
        transitions.append(t)
    prev = lab

def dist_to_transition(t):
    if not transitions:
        return None
    return min(abs(t - x) for x in transitions)

# ---- events pass -------------------------------------------------------
Q = maxtick / 4.0
def quarter(t):
    return min(3, int((t - 1) / Q))

ctx_fired = []           # dicts: tick, W, n_events, family_wealth, chain
ctx_rearb = []           # dicts: tick, verdict, s_inc, s_shadow, s_win, from, to
ctx_acquired = []        # (tick, context_id, n_members)
ctx_matched_margin = [[] for _ in range(4)]  # score - score_novelty per quarter
ctx_committed = {}       # tick -> context_id (last of tick)
novelty_ticks = []
novelty_margin = []      # score_novelty - best_existing_score
commits = []             # (tick, concept_id, kind, chain_id)
merges = []              # (tick, surv, absorbed)
mon_fired = []           # concept tier (tick, W, chain)
rearbs = []              # concept tier
chain_len = collections.Counter()
psamp = []               # (tick, p_new, p_new_ctx)

with open(rundir + "/events.jsonl") as f:
    for line in f:
        d = json.loads(line)
        ev = d["ev"]
        if ev == "match_committed":
            k = kind_by_tok.get((d["tick"], d["token_idx"]))
            commits.append((d["tick"], d["concept_id"], k, d["chain_id"]))
            chain_len[d["chain_id"]] += 1
        elif ev == "context_matched":
            ctx_committed[d["tick"]] = d["context_id"]
            ctx_matched_margin[quarter(d["tick"])].append(
                d["score"] - d["score_novelty"])
        elif ev == "context_monitor_fired":
            ctx_fired.append(d)
        elif ev == "context_rearbitration":
            ctx_rearb.append(d)
        elif ev == "context_acquired":
            ctx_acquired.append((d["tick"], d["context_id"],
                                 d.get("n_members")))
        elif ev == "novelty_won":
            novelty_ticks.append(d["tick"])
            if d.get("best_existing_score") is not None:
                novelty_margin.append(
                    d["score_novelty"] - d["best_existing_score"])
        elif ev == "merge":
            merges.append((d["tick"], d["survivor_id"], d["absorbed_id"]))
        elif ev == "monitor_fired":
            mon_fired.append((d["tick"], d["W"], d["chain_id"]))
        elif ev == "rearbitration":
            rearbs.append(d)
        elif ev == "tick_summary":
            if d["tick"] % 100 == 0 or d["tick"] == 1:
                psamp.append((d["tick"], d.get("p_new"), d.get("p_new_ctx")))

# ---- metrics pass ------------------------------------------------------
win_ctx_ari = []
win_kind_ari = []
with open(rundir + "/metrics.jsonl") as f:
    for line in f:
        d = json.loads(line)
        win_ctx_ari.append(round(d["context_matching"]["ari"], 3))
        win_kind_ari.append(round(d["matching"]["ari"], 3))

# ---- derived: F1-A detector --------------------------------------------
def pct(v, q):
    if not v:
        return None
    s = sorted(v)
    return s[min(len(s) - 1, int(q * len(s)))]

fires_per_2k = collections.Counter()
for d in ctx_fired:
    fires_per_2k[(d["tick"] - 1) // 2000] += 1

fire_dist = [dist_to_transition(d["tick"]) for d in ctx_fired]
verdict_by_half = {0: collections.Counter(), 1: collections.Counter()}
for d in ctx_rearb:
    verdict_by_half[0 if d["tick"] <= maxtick / 2 else 1][d["verdict"]] += 1

# false fire proxy: verdict retain AND >30 ticks from any label transition
false_fires = [d for d in ctx_rearb
               if d["verdict"] == "retain"
               and (dist_to_transition(d["tick"]) or 0) > 30]
late_false = [d for d in false_fires if d["tick"] > maxtick / 2]

# family wealth aggregation at fires
fam_sum = collections.Counter()
fam_n = collections.Counter()
for d in ctx_fired:
    for k, v in (d.get("family_wealth") or {}).items():
        fam_sum[k] += v
        fam_n[k] += 1

# committed-context switch cadence vs transitions
switch_ticks = []
prev_c = None
for t in sorted(ctx_committed):
    c = ctx_committed[t]
    if prev_c is not None and c != prev_c:
        switch_ticks.append(t)
    prev_c = c
switch_dist = [dist_to_transition(t) for t in switch_ticks]

# bifurcation births and post-birth usage of the new context
bif = [d for d in ctx_rearb if d["verdict"] == "bifurcate"]
bif_usage = []
for d in bif:
    newc = d["to_context"]
    used = sum(1 for t, c in ctx_committed.items()
               if c == newc and t > d["tick"])
    bif_usage.append((d["tick"], newc, used,
                      round(d["s_shadow"], 1), round(d["s_incumbent"], 1)))

# ---- derived: concept tier / A-3 ---------------------------------------
# concept -> kind counters (whole run) and per-commit wrong-kind rate by
# END-label majority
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

# merge pair kind composition using commits BEFORE the merge tick
merge_rows = []
for mt, sv, ab in merges:
    sk = collections.Counter()
    ak = collections.Counter()
    for t, cid, k, ch in commits:
        if t >= mt or not k:
            continue
        if cid == sv:
            sk[k] += 1
        if cid == ab:
            ak[k] += 1
    smaj = sk.most_common(1)[0][0] if sk else None
    amaj = ak.most_common(1)[0][0] if ak else None
    merge_rows.append({"tick": mt, "survivor": sv, "absorbed": ab,
                      "surv_kind": smaj, "abs_kind": amaj,
                       "surv_n": sum(sk.values()), "abs_n": sum(ak.values()),
                       "same_kind": (smaj == amaj and smaj is not None)})
same_kind_merges = sum(1 for r in merge_rows if r["same_kind"])
fresh_absorb = sum(1 for r in merge_rows if r["abs_n"] <= 1)

# top concepts by commit mass with kind mix
top_concepts = []
mass = collections.Counter()
for cid, c in ckind.items():
    mass[cid] = sum(c.values())
for cid, n in mass.most_common(6):
    mix = ckind[cid].most_common(4)
    top_concepts.append({"concept": cid, "n": n, "mix": mix})

# post-transition clustering of novelty and concept-monitor fires
def offset_hist(ticks, lo=0, hi=30):
    h = collections.Counter()
    tset = sorted(transitions)
    for t in ticks:
        # distance to most recent transition at or before t
        best = None
        for x in tset:
            if x <= t:
                best = t - x
            else:
                break
        if best is not None and lo <= best <= hi:
            h[best] += 1
    return dict(sorted(h.items()))

# chain lengths
cl = list(chain_len.values())

res = {
    "run": rundir,
    "maxtick": maxtick,
    "n_transitions": len(transitions),
    "labels": sorted(set(label_by_tick.values())),
    # F1-A detector
    "ctx_fires_total": len(ctx_fired),
    "ctx_fires_per_2k": [fires_per_2k.get(i, 0)
                         for i in range(int(maxtick // 2000))],
    "fire_W": {"p10": pct([d["W"] for d in ctx_fired], .1),
               "med": pct([d["W"] for d in ctx_fired], .5),
               "p90": pct([d["W"] for d in ctx_fired], .9),
               "max": max([d["W"] for d in ctx_fired], default=None)},
    "fire_n_events": {"med": pct([d["n_events"] for d in ctx_fired], .5),
                      "p90": pct([d["n_events"] for d in ctx_fired], .9)},
    "fire_dist_to_transition": {"med": pct(fire_dist, .5),
                                "p90": pct(fire_dist, .9)},
    "verdicts_first_half": dict(verdict_by_half[0]),
    "verdicts_second_half": dict(verdict_by_half[1]),
    "false_fires_retain_far": len(false_fires),
    "late_false_fires": len(late_false),
    "family_wealth_mean_at_fire": {k: round(fam_sum[k] / fam_n[k], 2)
                                   for k in fam_sum},
    "s_incumbent_at_rearb": {"med": pct([d["s_incumbent"]
                                         for d in ctx_rearb], .5),
                             "p90": pct([d["s_incumbent"]
                                         for d in ctx_rearb], .9),
                             "max": max([d["s_incumbent"]
                                         for d in ctx_rearb], default=None)},
    "ctx_argmax_margin_by_quarter": [
        {"med": round(pct(m, .5), 1) if m else None,
         "p90": round(pct(m, .9), 1) if m else None,
         "max": round(max(m), 1) if m else None} for m in ctx_matched_margin],
    "ctx_switches": len(switch_ticks),
    "ctx_switch_dist_to_transition": {"med": pct(switch_dist, .5),
                                      "p90": pct(switch_dist, .9)},
    "ctx_acquired": ctx_acquired,
    "bifurcation_births": bif_usage,
    "win_ctx_ari": win_ctx_ari,
    "win_kind_ari": win_kind_ari,
    "p_samples_every_2k": [(t, round(p, 4), round(pc, 4))
                           for (t, p, pc) in psamp if t % 2000 == 0 or t == 1],
    # concept tier
    "novelty_total": len(novelty_ticks),
    "novelty_offset_after_transition": offset_hist(novelty_ticks),
    "monitor_fire_offset_after_transition": offset_hist(
        [t for t, w, c in mon_fired]),
    "wrong_kind_rate_by_quarter": [
        round(w / t, 4) if t else None
        for w, t in zip(wrong_by_q, tot_by_q)],
    "merges": merge_rows,
    "same_kind_merges": same_kind_merges,
    "fresh_absorbed_merges": fresh_absorb,
    "top_concepts": top_concepts,
    "chain_len": {"med": pct(cl, .5), "p90": pct(cl, .9),
                  "max": max(cl, default=None), "n_chains": len(cl)},
    "concept_monitor_fires": [(t, round(w, 2)) for t, w, c in mon_fired],
    "concept_rearb_verdicts": collections.Counter(
        d["verdict"] for d in rearbs),
}

txt = json.dumps(res, indent=1, default=str)
print(txt)
if out:
    with open(out, "w") as f:
        f.write(txt)
