# Probe for run ow-20k-s3-r2 (round-2 objectworld 20k seed 3).
# Computes mission-summary fields not in the standard analysis report:
# creation counts in first/last 2k observed ticks, L1+L2 (bold) channel
# share/success, distinct individuals, spinner late-gate acquisition,
# mimic/grazer separation and bifurcation attribution, merge/monitor
# counts, tick_summary trajectories.
import json
import sys
from collections import Counter, defaultdict

RUN = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs/ow-20k-s3-r2"

# ---- pass 1: truth -> per (tick, token_idx): kind, object_id
kind_at = {}
obj_at = {}
object_ids = set()
spinner_ticks = []
last_truth_tick = 0
for line in open(RUN + "/truth.jsonl"):
    t = json.loads(line)
    tick = t["tick"]
    last_truth_tick = max(last_truth_tick, tick)
    for tok in t["tokens"]:
        kind_at[(tick, tok["idx"])] = tok["kind"]
        obj_at[(tick, tok["idx"])] = tok["object_id"]
        object_ids.add(tok["object_id"])
        if tok["kind"] == "spinner":
            spinner_ticks.append(tick)

# ---- pass 2: events
last_tick = 0
novelty = []              # (tick, token_idx, new_concept_id)
merges = 0
monitor_fired = 0
ctx_monitor_fired = 0
bifs = []                 # raw bifurcation events
rearbs = Counter()        # verdict counts
match_by_tick_chain = {}  # (tick, chain_id) -> token_idx  (for bif attribution)
concept_kinds = defaultdict(Counter)   # concept_id -> kind counter (all ticks)
late_concepts_by_kind = defaultdict(set)   # kind -> concepts matched in last quarter
rung_by_chain = {}        # chain_id -> rung of latest emitted
bold_n = 0
bold_ok = 0
all_n = 0
all_ok = 0
tick_summaries = []       # (tick, n_concepts, n_contexts, p_new)
novelty_ticks = []

for line in open(RUN + "/events.jsonl"):
    e = json.loads(line)
    ev = e["ev"]
    tick = e.get("tick", 0)
    last_tick = max(last_tick, tick)
    if ev == "novelty_won":
        novelty.append((tick, e["token_idx"], e["new_concept_id"]))
        novelty_ticks.append(tick)
    elif ev == "match_committed":
        match_by_tick_chain[(tick, e["chain_id"])] = e["token_idx"]
        k = kind_at.get((tick, e["token_idx"]))
        if k is not None:
            concept_kinds[e["concept_id"]][k] += 1
            if tick > 15000:
                late_concepts_by_kind[k].add(e["concept_id"])
    elif ev == "merge":
        merges += 1
    elif ev == "monitor_fired":
        monitor_fired += 1
    elif ev == "context_monitor_fired":
        ctx_monitor_fired += 1
    elif ev == "bifurcation":
        bifs.append(e)
    elif ev == "rearbitration":
        rearbs[e["verdict"]] += 1
    elif ev == "prediction_emitted":
        rung_by_chain[e["chain_id"]] = e["rung"]
    elif ev == "prediction_resolved":
        rung = rung_by_chain.get(e["chain_id"], "unknown")
        for ch in e["channels"]:
            st = ch.get("status")
            if st not in ("confirmed", "failed"):
                continue  # expired/other excluded, matching IC-18
            all_n += 1
            ok = 1 if st == "confirmed" else 0
            all_ok += ok
            if rung in ("L1", "L2"):
                bold_n += 1
                bold_ok += ok
    elif ev == "tick_summary":
        tick_summaries.append((tick, e["n_concepts"], e["n_contexts"],
                               e["p_new"]))

out = {}
out["observed_last_tick"] = last_tick
out["distinct_individuals"] = len(object_ids)

# creation in first/last 2000 OBSERVED ticks
lo2k = [t for t in novelty_ticks if t <= 2000]
hi2k = [t for t in novelty_ticks if t > last_tick - 2000]
out["creation_first_2k"] = len(lo2k)
out["creation_last_2k"] = len(hi2k)

# per-2k-window novelty counts (creation-rate trend)
wins = Counter((t - 1) // 2000 for t in novelty_ticks)
out["novelty_per_2k_window"] = [wins.get(i, 0)
                                for i in range((last_tick + 1999) // 2000)]

out["bold_share"] = bold_n / all_n if all_n else None
out["bold_success"] = bold_ok / bold_n if bold_n else None
out["bold_n"] = bold_n
out["all_scored_channels"] = all_n
out["all_success"] = all_ok / all_n if all_n else None

out["merges"] = merges
out["monitor_fired"] = monitor_fired
out["context_monitor_fired"] = ctx_monitor_fired
out["bifurcations"] = len(bifs)
out["rearbitration_verdicts"] = dict(rearbs)

# concept/context counts at end + p_new trajectory (every 2000 ticks)
out["final_n_concepts"] = tick_summaries[-1][1] if tick_summaries else None
out["final_n_contexts"] = tick_summaries[-1][2] if tick_summaries else None
out["trajectory_every_2k"] = [
    {"tick": t, "n_concepts": nc, "n_contexts": nk, "p_new": round(p, 3)}
    for (t, nc, nk, p) in tick_summaries if t % 2000 == 0]

# ---- spinner late gate
out["spinner_first_truth_tick"] = min(spinner_ticks) if spinner_ticks else None
out["spinner_truth_ticks"] = len(spinner_ticks)
spin_novelty = [(t, tok, cid) for (t, tok, cid) in novelty
                if kind_at.get((t, tok)) == "spinner"]
out["spinner_novelty_events"] = len(spin_novelty)
out["spinner_first_novelty"] = (list(spin_novelty[0])
                                if spin_novelty else None)
# concepts whose majority kind is spinner
spin_concepts = [cid for cid, c in concept_kinds.items()
                 if c and c.most_common(1)[0][0] == "spinner"]
out["spinner_majority_concepts"] = len(spin_concepts)
spin_match_total = sum(sum(c.values()) for cid, c in concept_kinds.items()
                       if "spinner" in c)
out["spinner_matches_into_spinner_majority"] = sum(
    concept_kinds[cid]["spinner"] for cid in spin_concepts)
out["spinner_matches_total"] = sum(
    c["spinner"] for c in concept_kinds.values())

# ---- mimic vs grazer separation (last quarter, ticks 15001-20000)
mim = late_concepts_by_kind.get("mimic", set())
grz = late_concepts_by_kind.get("grazer", set())
out["late_mimic_concepts"] = len(mim)
out["late_grazer_concepts"] = len(grz)
out["late_mimic_grazer_shared"] = len(mim & grz)
# bifurcation attribution: kind of the chain's token at the bif tick
bif_kinds = []
for e in bifs:
    tok = match_by_tick_chain.get((e["tick"], e["chain_id"]))
    k = kind_at.get((e["tick"], tok)) if tok is not None else None
    bif_kinds.append({"tick": e["tick"], "parent": e["parent_concept"],
                      "new": e["new_concept"], "kind": k})
out["bifurcation_details"] = bif_kinds

# mimic purity check: where do mimic instances land?
mimic_home = Counter()
for cid, c in concept_kinds.items():
    if c["mimic"]:
        mimic_home[cid] = c["mimic"]
top = mimic_home.most_common(5)
out["mimic_top_concepts"] = [
    {"concept": cid, "n_mimic": n,
     "majority_kind": concept_kinds[cid].most_common(1)[0][0],
     "n_total": sum(concept_kinds[cid].values())}
    for cid, n in top]

json.dump(out, sys.stdout, indent=1)
print()
