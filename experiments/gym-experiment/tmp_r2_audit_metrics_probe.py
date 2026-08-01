# Round-2 metrics-audit probe (adversarial re-derivation from raw artifacts).
# Reads truth.jsonl / events.jsonl / metrics.jsonl / timing.jsonl / config.json
# for each round-2 matrix run and recomputes the quantities the audit relies
# on, independently of report.md / analysis.py cumulative blocks.
# ASCII only. Reporting only; no learner code touched.

import json
import os
import sys
from collections import Counter, defaultdict

RUNS = [
    ("ow-s1", "runs/objectworld-s1-t20000-20260731-203717"),
    ("ow-s2", "runs/ow-20k-s2-r2"),
    ("ow-s3", "runs/ow-20k-s3-r2"),
    ("ow-s4-50k", "runs/ow-50k-s4-r2"),
    ("gc-s2", "runs/gridcreatures-s2-t20000-20260731-203723"),
    ("gc-s3", "runs/gridcreatures-s3-t20000-20260731-203715"),
    ("gc-s4-50k", "runs/gridcreatures-s4-t50000-20260731-203712"),
]

W = 1000


def probe_run(tag, run_dir):
    out = {"tag": tag, "dir": run_dir}
    cfg = json.load(open(os.path.join(run_dir, "config.json")))
    out["gym"] = cfg.get("gym_name")
    out["seed"] = cfg.get("gym_seed")
    out["configured_ticks"] = cfg.get("ticks")

    # ---- truth pass ----
    tok_map = {}          # (tick, idx) -> (object_id, kind)
    ctx_label = {}        # tick -> context_label
    kind_first_tick = {}
    last_truth_tick = 0
    n_truth_tokens = 0
    with open(os.path.join(run_dir, "truth.jsonl")) as f:
        for line in f:
            rec = json.loads(line)
            t = rec["tick"]
            last_truth_tick = max(last_truth_tick, t)
            ctx_label[t] = rec.get("context_label")
            for tok in rec["tokens"]:
                n_truth_tokens += 1
                tok_map[(t, tok["idx"])] = (tok["object_id"], tok["kind"])
                k = tok["kind"]
                if k not in kind_first_tick:
                    kind_first_tick[k] = t
    out["last_truth_tick"] = last_truth_tick
    out["true_kinds"] = len(kind_first_tick)
    out["kind_first_tick"] = dict(sorted(kind_first_tick.items(),
                                         key=lambda kv: kv[1]))

    # ---- events pass ----
    novelty_w = Counter()      # window -> novelty_won count
    merge_w = Counter()
    last_ev_tick = 0
    attended_objs = set()
    novelty_by_kind = Counter()
    novelty_by_obj = Counter()
    concept_kind = defaultdict(Counter)       # concept -> kind counter (ever)
    commit_by_tc = {}                          # (tick, chain) -> token_idx
    ctx_acq_ticks = []
    ctx_match = {}                             # tick -> matched context_id
    monitor_fires = []
    bifurcations = []
    spinner_novelty_ticks = []
    n_commits = 0
    prefixes = ('{"ev": "novelty_won"', '{"ev": "match_committed"',
                '{"ev": "merge"', '{"ev": "context_acquired"',
                '{"ev": "context_matched"', '{"ev": "monitor_fired"',
                '{"ev": "bifurcation"')
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            if not line.startswith(prefixes):
                # still track last tick cheaply on tick_summary lines
                continue
            rec = json.loads(line)
            t = rec["tick"]
            last_ev_tick = max(last_ev_tick, t)
            ev = rec["ev"]
            if ev == "novelty_won":
                w = (t - 1) // W
                novelty_w[w] += 1
                key = (t, rec["token_idx"])
                if key in tok_map:
                    obj, kind = tok_map[key]
                    novelty_by_kind[kind] += 1
                    novelty_by_obj[obj] += 1
                    if kind == "spinner":
                        spinner_novelty_ticks.append(t)
                    concept_kind[rec["new_concept_id"]][kind] += 1
            elif ev == "match_committed":
                n_commits += 1
                key = (t, rec["token_idx"])
                commit_by_tc[(t, rec["chain_id"])] = rec["token_idx"]
                if key in tok_map:
                    obj, kind = tok_map[key]
                    attended_objs.add(obj)
                    concept_kind[rec["concept_id"]][kind] += 1
            elif ev == "merge":
                merge_w[(t - 1) // W] += 1
            elif ev == "context_acquired":
                ctx_acq_ticks.append(t)
            elif ev == "context_matched":
                ctx_match[t] = rec["context_id"]
            elif ev == "monitor_fired":
                monitor_fires.append(t)
            elif ev == "bifurcation":
                kind = None
                idx = commit_by_tc.get((t, rec["chain_id"]))
                if idx is not None and (t, idx) in tok_map:
                    kind = tok_map[(t, idx)][1]
                bifurcations.append({"tick": t, "kind": kind})
    out["last_event_tick"] = last_ev_tick
    out["n_commits"] = n_commits
    out["distinct_individuals_attended"] = len(attended_objs)
    nwins = sorted(novelty_w)
    out["novelty_per_1k_window"] = [novelty_w[w] for w in
                                    range(0, (last_ev_tick - 1) // W + 1)]
    nz = [novelty_w[w] for w in range(0, (last_ev_tick - 1) // W + 1)
          if novelty_w[w] > 0 or True]
    # first/last quarter means over the observed windows
    seq = out["novelty_per_1k_window"]
    q = max(len(seq) // 4, 1)
    out["novelty_first_quarter_mean"] = sum(seq[:q]) / q
    out["novelty_last_quarter_mean"] = sum(seq[-q:]) / q
    out["novelty_total"] = sum(seq)
    out["merges_total"] = sum(merge_w.values())
    out["novelty_per_individual_mean"] = (
        sum(novelty_by_obj.values()) / max(len(novelty_by_obj), 1))
    out["novelty_per_individual_max"] = (
        max(novelty_by_obj.values()) if novelty_by_obj else 0)
    out["novelty_top_kinds"] = novelty_by_kind.most_common(6)
    out["monitor_fires"] = len(monitor_fires)
    out["bifurcations"] = bifurcations
    out["contexts_acquired"] = len(ctx_acq_ticks)
    out["context_acq_ticks_first10"] = ctx_acq_ticks[:10]
    out["context_acq_ticks_last5"] = ctx_acq_ticks[-5:]

    # ---- context matching vs truth ----
    cont = defaultdict(Counter)   # label -> context counter
    used = Counter()
    for t, cid in ctx_match.items():
        lab = ctx_label.get(t)
        if lab is not None:
            cont[lab][cid] += 1
            used[cid] += 1
    n_ctx_ticks = sum(used.values())
    if n_ctx_ticks:
        # purity of contexts w.r.t. labels and coverage per label
        ctx_lab = defaultdict(Counter)
        for lab, cc in cont.items():
            for cid, n in cc.items():
                ctx_lab[cid][lab] += n
        pur = sum(c.most_common(1)[0][1] for c in ctx_lab.values())
        inv = sum(c.most_common(1)[0][1] for c in cont.values())
        out["ctx_ticks_scored"] = n_ctx_ticks
        out["ctx_distinct_used"] = len(used)
        out["ctx_top_share"] = used.most_common(1)[0][1] / n_ctx_ticks
        out["ctx_purity"] = pur / n_ctx_ticks
        out["ctx_inverse_purity"] = inv / n_ctx_ticks
        out["true_context_labels"] = sorted(cont.keys())
        out["ctx_majority_label_share"] = (
            max(sum(cc.values()) for cc in cont.values()) / n_ctx_ticks)

    # ---- concept-level composition ----
    n_used_concepts = len([c for c in concept_kind if concept_kind[c]])
    out["concepts_ever_matched"] = n_used_concepts
    single_kind = sum(1 for c in concept_kind.values() if len(c) == 1)
    out["concepts_single_kind_frac"] = single_kind / max(n_used_concepts, 1)

    # spinner probe (objectworld only)
    if "spinner" in kind_first_tick:
        out["spinner_first_truth_tick"] = kind_first_tick["spinner"]
        out["spinner_novelty_count"] = len(spinner_novelty_ticks)
        out["spinner_first_novelty_tick"] = (
            spinner_novelty_ticks[0] if spinner_novelty_ticks else None)
        sp_concepts = [c for c, cc in concept_kind.items()
                       if cc and cc.most_common(1)[0][0] == "spinner"]
        out["spinner_majority_concepts"] = len(sp_concepts)
        sp_total = sum(cc["spinner"] for cc in concept_kind.values())
        sp_in_major = sum(concept_kind[c]["spinner"] for c in sp_concepts)
        out["spinner_commits_total"] = sp_total
        out["spinner_commits_in_majority"] = sp_in_major

    # mimic vs grazer overlap (objectworld only)
    if "mimic" in kind_first_tick:
        mimic_c = {c for c, cc in concept_kind.items() if cc["mimic"] > 0}
        grazer_c = {c for c, cc in concept_kind.items() if cc["grazer"] > 0}
        shared = mimic_c & grazer_c
        out["mimic_concepts_ever"] = len(mimic_c)
        out["grazer_concepts_ever"] = len(grazer_c)
        out["mimic_grazer_shared_ever"] = len(shared)
        shared_tok = sum(concept_kind[c]["mimic"] + concept_kind[c]["grazer"]
                         for c in shared)
        all_tok = sum(cc["mimic"] + cc["grazer"]
                      for cc in concept_kind.values())
        out["mimic_grazer_shared_token_frac"] = (
            shared_tok / max(all_tok, 1))
        out["mimic_bifurcations"] = sum(
            1 for b in bifurcations if b["kind"] == "mimic")

    # ---- metrics.jsonl (windowed analysis output; spot use) ----
    mfile = os.path.join(run_dir, "metrics.jsonl")
    if os.path.exists(mfile):
        wins = [json.loads(l) for l in open(mfile)]
        wins = [w for w in wins if "n_concepts" in w]
        out["n_concepts_trajectory"] = [w["n_concepts"] for w in wins]
        out["window_ari"] = [round(w["matching"]["ari"], 3) for w in wins
                             if "matching" in w and w["matching"].get("ari")
                             is not None]
        out["mean_cand_first"] = wins[0]["matching_cost"]["mean_candidates"] \
            if "matching_cost" in wins[0] else None
        # mean candidates key may differ; fall back
        if out["mean_cand_first"] is None and "mean_candidates_scored" in wins[0]:
            out["mean_cand_first"] = wins[0]["mean_candidates_scored"]

    # ---- timing ----
    tfile = os.path.join(run_dir, "timing.jsonl")
    if os.path.exists(tfile):
        tws = [json.loads(l) for l in open(tfile)]
        out["ticks_per_sec_windows"] = [t["ticks_per_sec"] for t in tws]
        out["wall_seconds_sum"] = round(sum(t["seconds"] for t in tws), 1)

    return out


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    results = []
    for tag, run_dir in RUNS:
        sys.stderr.write("probing %s\n" % tag)
        results.append(probe_run(tag, run_dir))
    with open("runs/r2-audit-metrics-probe.json", "w") as f:
        json.dump(results, f, indent=1, default=str)
    # compact console summary
    for r in results:
        print("==", r["tag"], r["gym"], "seed", r["seed"],
              "ticks %s/%s" % (r["last_event_tick"], r["configured_ticks"]))
        print("  novelty total", r["novelty_total"], "merges",
              r["merges_total"], "indiv", r["distinct_individuals_attended"],
              "novelty/indiv %.2f" % r["novelty_per_individual_mean"],
              "max", r["novelty_per_individual_max"])
        print("  novelty qtr means first %.1f last %.1f" % (
            r["novelty_first_quarter_mean"], r["novelty_last_quarter_mean"]))
        print("  top churn kinds", r["novelty_top_kinds"])
        print("  contexts acquired", r["contexts_acquired"],
              "used", r.get("ctx_distinct_used"),
              "ctx purity %.3f inv %.3f top-share %.3f maj-label %.3f" % (
                  r.get("ctx_purity", -1), r.get("ctx_inverse_purity", -1),
                  r.get("ctx_top_share", -1),
                  r.get("ctx_majority_label_share", -1)))
        print("  monitor fires", r["monitor_fires"], "bifurcations",
              len(r["bifurcations"]),
              "kinds", Counter(b["kind"] for b in r["bifurcations"]))
        if "spinner_first_truth_tick" in r:
            print("  spinner: first truth", r["spinner_first_truth_tick"],
                  "first novelty", r["spinner_first_novelty_tick"],
                  "novelty n", r["spinner_novelty_count"],
                  "majority concepts", r["spinner_majority_concepts"],
                  "commits in-majority %d/%d" % (
                      r["spinner_commits_in_majority"],
                      r["spinner_commits_total"]))
        if "mimic_concepts_ever" in r:
            print("  mimic/grazer: mimic-c", r["mimic_concepts_ever"],
                  "grazer-c", r["grazer_concepts_ever"],
                  "shared", r["mimic_grazer_shared_ever"],
                  "shared-token-frac %.4f" % r["mimic_grazer_shared_token_frac"],
                  "mimic bifs", r["mimic_bifurcations"])
        print("  single-kind concept frac %.3f over %d concepts" % (
            r["concepts_single_kind_frac"], r["concepts_ever_matched"]))
        print("  t/s windows", [round(x, 1) for x in
                                r.get("ticks_per_sec_windows", [])])


if __name__ == "__main__":
    main()
