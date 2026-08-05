"""analysis: offline metrics (arch 3.3-3.4, 4.3; I4 baselines; IC-2).

Joins events.jsonl with truth.jsonl, computes windowed (1000-tick,
IC-17) and cumulative metrics, computes BOTH I4 baseline comparators,
prints the arch 3.4 failure-mode verdict lines, and writes
runs/<run-id>/metrics.jsonl plus runs/<run-id>/report.md.

Never imports learner modules: it reads only the run artifacts.

CLI:  python3 -m src.analysis <run_dir>

ASCII only. Python 3.10, numpy only.
"""

from __future__ import annotations

import argparse
import json
import math
import os
from typing import Any, Optional

import numpy as np

WINDOW = 1000          # metrics window in ticks (IC-17, mission brief)
KMEANS_RESTARTS = 5    # IC-31 ([C], reporting infrastructure only)
KMEANS_MAX_ITER = 100  # IC-31


# =========================================================================
# Loading and small math helpers
# =========================================================================


def _load_jsonl(path: str) -> list[dict]:
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def _load_run(run_dir: str) -> tuple[dict, list[dict], list[dict]]:
    with open(os.path.join(run_dir, "config.json")) as f:
        config = json.load(f)
    events = _load_jsonl(os.path.join(run_dir, "events.jsonl"))
    truth = _load_jsonl(os.path.join(run_dir, "truth.jsonl"))
    return config, events, truth


def _registry_maps(config: dict) -> tuple[dict[str, float], dict[str, float],
                                          dict[str, Optional[float]]]:
    """Channel -> sigma_f, R_f, quantization_step over extractors AND
    relations (config.json carries both per IC-25)."""
    sigma: dict[str, float] = {}
    r_f: dict[str, float] = {}
    quant: dict[str, Optional[float]] = {}
    for spec in config.get("extractors", []) + config.get("relations", []):
        sigma[spec["name"]] = float(spec["sigma_f"])
        r_f[spec["name"]] = float(spec["hi"]) - float(spec["lo"])
        quant[spec["name"]] = spec.get("quantization_step")
    return sigma, r_f, quant


def _student_t_logpdf(x: float, loc: float, scale: float, df: float) -> float:
    """Student-t log-density (spec 1.1 predictive form)."""
    z = (x - loc) / scale
    return (math.lgamma((df + 1.0) / 2.0) - math.lgamma(df / 2.0)
            - 0.5 * math.log(df * math.pi * scale * scale)
            - (df + 1.0) / 2.0 * math.log(1.0 + z * z / df))


def _persistence_confirm(delta: float, sigma_f: float,
                         r_f: float) -> bool:
    """IC-2 confirm rule with the persistence transform in its founded
    state (IC-29): delta birth row NG(0, 1, 1, 2*sigma_f^2) -> Student-t
    df = 2, scale = 2*sigma_f (spec 5.2 birth table row 4, ledger);
    confirm iff its log-density beats the delta background Uniform(2*R_f).
    """
    return (_student_t_logpdf(delta, 0.0, 2.0 * sigma_f, 2.0)
            > -math.log(2.0 * r_f))


def _safe_div(a: float, b: float) -> Optional[float]:
    return a / b if b else None


def _observed_last_tick(events: list[dict], truth: list[dict]) -> int:
    """BUG-4 fix: the LAST OBSERVED EVENT TICK. The window grid and all
    trend verdicts derive from this, never from the configured tick
    count, so a truncated run cannot manufacture zero-padded windows
    (round-1 false 'EXPLOSION: OK' on killed ObjectWorld runs)."""
    last = 0
    for ev in events:
        t = ev.get("tick")
        if isinstance(t, int) and t > last:
            last = t
    if last == 0 and truth:
        last = max(line["tick"] for line in truth)
    return last


# =========================================================================
# Contingency, purity, adjusted Rand index (arch 3.3)
# =========================================================================


def _contingency(pairs: list[tuple[Any, Any]]) -> np.ndarray:
    """pairs (cluster, class) -> counts table."""
    rows = sorted({p[0] for p in pairs}, key=str)
    cols = sorted({p[1] for p in pairs}, key=str)
    ri = {r: i for i, r in enumerate(rows)}
    ci = {c: i for i, c in enumerate(cols)}
    table = np.zeros((len(rows), len(cols)), dtype=np.int64)
    for a, b in pairs:
        table[ri[a], ci[b]] += 1
    return table


def _purity(table: np.ndarray) -> tuple[Optional[float], Optional[float]]:
    """(purity, inverse purity). Purity maps each cluster to its majority
    class; inverse purity maps each class to its majority cluster --
    BOTH reported to catch collapse/explosion (arch 3.3)."""
    n = int(table.sum())
    if n == 0:
        return None, None
    return (float(table.max(axis=1).sum()) / n,
            float(table.max(axis=0).sum()) / n)


def _ari(table: np.ndarray) -> Optional[float]:
    """Standard adjusted Rand index from a contingency table (arch 3.3,
    numpy only). Degenerate denominator -> 1.0 (identical trivial
    partitions), the standard convention (IC-32)."""
    n = float(table.sum())
    if n == 0:
        return None

    def comb2(x: np.ndarray | float) -> Any:
        return x * (x - 1.0) / 2.0

    a = table.sum(axis=1).astype(float)
    b = table.sum(axis=0).astype(float)
    index = float(comb2(table.astype(float)).sum())
    ra = float(comb2(a).sum())
    rb = float(comb2(b).sum())
    total = comb2(n)
    expected = ra * rb / total if total > 0 else 0.0
    maxi = 0.5 * (ra + rb)
    denom = maxi - expected
    if denom == 0.0:
        return 1.0
    return (index - expected) / denom


def _cluster_stats(pairs: list[tuple[Any, Any]]) -> dict:
    """purity / inverse purity / ARI / top-cluster share for a set of
    (cluster_id, class_label) pairs (arch 3.3 treatment)."""
    if not pairs:
        return {"n": 0, "purity": None, "inverse_purity": None,
                "ari": None, "n_clusters": 0, "n_classes": 0,
                "top_cluster_share": None}
    table = _contingency(pairs)
    purity, inverse = _purity(table)
    return {
        "n": int(table.sum()),
        "purity": purity,
        "inverse_purity": inverse,
        "ari": _ari(table),
        "n_clusters": int(table.shape[0]),
        "n_classes": int(table.shape[1]),
        "top_cluster_share": float(table.sum(axis=1).max() / table.sum()),
    }


# =========================================================================
# Alias resolution (arch 3.3: aliases resolved to survivors first)
# =========================================================================


def _alias_resolver(events: list[dict]):
    """Union of all merge events' absorbed -> survivor pointers, followed
    to the final survivor."""
    parent: dict[int, int] = {}
    for ev in events:
        if ev["ev"] == "merge":
            parent[ev["absorbed_id"]] = ev["survivor_id"]

    def resolve(cid: int) -> int:
        seen = set()
        while cid in parent and cid not in seen:
            seen.add(cid)
            cid = parent[cid]
        return cid

    return resolve


def _context_alias_resolver(events: list[dict]):
    """Round 5: same treatment for CONTEXT ids, from the round-4
    "context_merge" events (a deliberately separate tag -- context ids
    collide numerically with concept ids, the BUG-11 lesson)."""
    parent: dict[int, int] = {}
    for ev in events:
        if ev["ev"] == "context_merge":
            parent[ev["absorbed_id"]] = ev["survivor_id"]

    def resolve(kid: int) -> int:
        seen = set()
        while kid in parent and kid not in seen:
            seen.add(kid)
            kid = parent[kid]
        return kid

    return resolve


def _alias_resolver_tiered(events: list[dict], tier: str,
                           ontology: Optional[dict] = None):
    """C7-EXTENDED alias resolution (KPI charter 2.4, Lens A C7):
    keyed by (tier, id), never bare id (the BUG-11 lesson). Alias
    sources per tier: concept tier = "merge" absorbed -> survivor plus
    "dissolution" (tier == concept) child -> parent; context tier =
    "context_merge" plus "dissolution" (tier == context). Adoption and
    eviction preserve identity (no alias); a hoist mints a NEW parent
    id (no alias). Used by src/kpi.py before every clustering
    statistic.

    STATE-ALIAS FALLBACK (wave-1 D-5 forensics, REM8-FILL-1): the AMD
    DECISION-10 devolve-to-last-child inside merge.apply_dissolution
    aliases the under-two-children parent INTO its last child in
    ontology state WITHOUT emitting any event, so an event-only
    resolver treats the devolved parent and its successor as distinct
    nodes (the measured K11 false-unlawful producer on gc-s2). When
    the ontology dump is supplied, alias_of entries with no producing
    event are merged in; their count is disclosed on the returned
    resolver as resolve.state_only_aliases (never silent)."""
    parent: dict[int, int] = {}
    for ev in events:
        if tier == "concept" and ev["ev"] == "merge":
            parent[ev["absorbed_id"]] = ev["survivor_id"]
        elif tier == "context" and ev["ev"] == "context_merge":
            parent[ev["absorbed_id"]] = ev["survivor_id"]
        elif ev["ev"] == "dissolution" \
                and ev.get("tier", "concept") == tier:
            parent[ev["child_id"]] = ev["parent_id"]
    state_only = 0
    if ontology is not None:
        table = ontology.get("concepts" if tier == "concept"
                             else "contexts", {})
        for nid_s, node in table.items():
            target = node.get("alias_of")
            if target is not None and int(nid_s) not in parent:
                parent[int(nid_s)] = target
                state_only += 1

    def resolve(nid: int) -> int:
        seen = set()
        while nid in parent and nid not in seen:
            seen.add(nid)
            nid = parent[nid]
        return nid

    resolve.state_only_aliases = state_only
    return resolve


# =========================================================================
# I4(a): appearance-only clustering baseline (arch 3.3)
# =========================================================================


def _truth_samples(truth: list[dict]) -> tuple[np.ndarray, list[str],
                                               list[str]]:
    """Per-token noiseless static feature vectors (arch 3.3): channels =
    those present in every token's true dict (IC-31); returns
    (X raw values, kinds per sample, channel names)."""
    channels: Optional[set[str]] = None
    for line in truth:
        for tok in line["tokens"]:
            keys = set(tok["true"].keys())
            channels = keys if channels is None else channels & keys
    if not channels:
        return np.zeros((0, 0)), [], []
    names = sorted(channels)
    rows, kinds = [], []
    for line in truth:
        for tok in line["tokens"]:
            rows.append([tok["true"][c] for c in names])
            kinds.append(tok["kind"])
    return np.asarray(rows, dtype=float), kinds, names


def _kmeans(x: np.ndarray, k: int, rng: np.random.Generator) -> np.ndarray:
    """Seeded k-means (k-means++ init, Lloyd, best of KMEANS_RESTARTS by
    inertia; IC-31). Returns labels."""
    n = x.shape[0]
    best_labels, best_inertia = None, None
    for _ in range(KMEANS_RESTARTS):
        # k-means++ init
        centers = [x[rng.integers(n)]]
        for _ in range(1, k):
            d2 = np.min(
                [((x - c) ** 2).sum(axis=1) for c in centers], axis=0)
            total = d2.sum()
            if total <= 0:
                centers.append(x[rng.integers(n)])
                continue
            centers.append(x[rng.choice(n, p=d2 / total)])
        c = np.asarray(centers)
        labels = None
        for _it in range(KMEANS_MAX_ITER):
            d2 = ((x ** 2).sum(axis=1)[:, None]
                  - 2.0 * x @ c.T + (c ** 2).sum(axis=1)[None, :])
            new_labels = d2.argmin(axis=1)
            if labels is not None and (new_labels == labels).all():
                break
            labels = new_labels
            for j in range(k):
                mask = labels == j
                if mask.any():
                    c[j] = x[mask].mean(axis=0)
                else:
                    c[j] = x[rng.integers(n)]  # reseed empty cluster
        inertia = float(
            ((x - c[labels]) ** 2).sum())
        if best_inertia is None or inertia < best_inertia:
            best_inertia, best_labels = inertia, labels.copy()
    return best_labels


def appearance_only_baseline(run_dir: str) -> dict:
    """I4(a): k-means (k = true kind count, seeded from the run config)
    and nearest-centroid clustering over noiseless static feature
    vectors from truth.jsonl; purity/ARI with the same treatment as the
    learner's, plus between-kind channel separations in sigma_f units
    (arch 3.3, critic O3/C3)."""
    config = _load_run_config(run_dir)
    truth = _load_jsonl(os.path.join(run_dir, "truth.jsonl"))

    sigma, _, _ = _registry_maps(config)
    x_raw, kinds, names = _truth_samples(truth)
    if x_raw.shape[0] == 0 or x_raw.shape[1] == 0:
        return {"error": "no common noiseless channels in truth.jsonl"}

    # sigma_f-unit scaling: endowment-derived, not tuned (IC-31).
    scales = np.asarray([sigma.get(c, 1.0) or 1.0 for c in names])
    x = x_raw / scales

    kind_list = sorted(set(kinds))
    k = len(kind_list)
    rng = np.random.default_rng(config["harness_seed"])

    km_labels = _kmeans(x, k, rng)
    km_stats = _cluster_stats(list(zip(km_labels.tolist(), kinds)))

    # Nearest-centroid: per-kind mean centroids (supervised appearance
    # classifier ceiling), same purity/ARI treatment.
    centroids = np.asarray(
        [x[np.asarray(kinds) == kd].mean(axis=0) for kd in kind_list])
    d2 = ((x ** 2).sum(axis=1)[:, None] - 2.0 * x @ centroids.T
          + (centroids ** 2).sum(axis=1)[None, :])
    nc_labels = d2.argmin(axis=1)
    nc_stats = _cluster_stats(list(zip(nc_labels.tolist(), kinds)))

    # Between-kind channel separations in sigma_f units (min over pairs).
    separations = {}
    kind_means = {kd: x[np.asarray(kinds) == kd].mean(axis=0)
                  for kd in kind_list}
    for ci, cname in enumerate(names):
        gaps = [abs(kind_means[a][ci] - kind_means[b][ci])
                for i, a in enumerate(kind_list)
                for b in kind_list[i + 1:]]
        separations[cname] = {
            "min_pair_sep_sigma": float(min(gaps)) if gaps else None,
            "mean_pair_sep_sigma": (float(np.mean(gaps)) if gaps else None),
        }

    return {"true_kind_count": k, "channels": names,
            "kmeans": km_stats, "nearest_centroid": nc_stats,
            "channel_separations_sigma": separations,
            "n_samples": int(x.shape[0])}


def _load_run_config(run_dir: str) -> dict:
    with open(os.path.join(run_dir, "config.json")) as f:
        return json.load(f)


# =========================================================================
# I4(b): per-channel persistence baseline (arch 3.3)
# =========================================================================


# Round-4 (round-3 audit item 4b): channels that only move at phase
# transitions (GC light, OW lum) saturate the persistence baseline at
# 1.000 off-transition, so the all-ticks per-channel contest is decided
# by the handful of transition ticks. The steady/moving split is by the
# NOISELESS ground-truth delta of the channel on that tick pair
# (delta != 0.0 exactly -- threshold-free; for scene-lit channels the
# moving population IS the phase-transition ramp). The IC-28
# label-change definition was tried first and REJECTED on evidence:
# GC's light ramp spans ~12 ticks while the label flips once mid-ramp,
# so label-tagged "transition" ticks scored 1.000 for the baseline and
# the ramp stayed hidden inside "steady" (see implementation-choices.md
# R4-F2 entries).


def persistence_baseline(run_dir: str) -> dict:
    """I4(b): replay L6 (identity deltas) against truth true/true_next
    per channel under the single IC-2 confirm rule (IC-29 predictive);
    success rates PER CHANNEL and per kind class; MOVING channel = any
    nonzero noiseless delta ever (IC-30, threshold-free). Objects gone at
    tick+1 count as correctly-expired (IC-18), reported separately."""
    config = _load_run_config(run_dir)
    truth = _load_jsonl(os.path.join(run_dir, "truth.jsonl"))
    sigma, r_f, quant = _registry_maps(config)

    ticks = int(config.get("ticks", len(truth)))
    final_lo = ticks - max(ticks // 4, 1)

    per_channel: dict[str, dict] = {}
    per_kind: dict[str, dict] = {}
    n_expired = 0
    n_scored_tokens = 0
    for line in truth:
        final = line["tick"] >= final_lo
        for tok in line["tokens"]:
            if tok["true_next"] is None:
                n_expired += 1
                continue
            n_scored_tokens += 1
            for cname, cur in tok["true"].items():
                if cname not in tok["true_next"] or cname not in sigma:
                    continue
                delta = tok["true_next"][cname] - cur
                # Round-4 steady/moving split (see module comment above
                # this function): by the noiseless delta, exactly.
                pop = "moving" if delta != 0.0 else "steady"
                ok = _persistence_confirm(delta, sigma[cname], r_f[cname])
                ch = per_channel.setdefault(cname, {
                    "n": 0, "confirmed": 0, "n_final": 0,
                    "confirmed_final": 0, "moving": False,
                    "quantization_step": quant.get(cname),
                    "n_steady": 0, "confirmed_steady": 0,
                    "n_moving": 0, "confirmed_moving": 0,
                    "n_steady_final": 0, "confirmed_steady_final": 0,
                    "n_moving_final": 0, "confirmed_moving_final": 0})
                ch["n"] += 1
                ch["confirmed"] += int(ok)
                ch["n_" + pop] += 1
                ch["confirmed_" + pop] += int(ok)
                if final:
                    ch["n_final"] += 1
                    ch["confirmed_final"] += int(ok)
                    ch["n_" + pop + "_final"] += 1
                    ch["confirmed_" + pop + "_final"] += int(ok)
                if delta != 0.0:
                    ch["moving"] = True
                kd = per_kind.setdefault(tok["kind"],
                                         {"n": 0, "confirmed": 0})
                kd["n"] += 1
                kd["confirmed"] += int(ok)

    for ch in per_channel.values():
        ch["success"] = _safe_div(ch["confirmed"], ch["n"])
        ch["success_final_quarter"] = _safe_div(ch["confirmed_final"],
                                                ch["n_final"])
        for pop in ("steady", "moving"):
            ch["success_" + pop] = _safe_div(
                ch["confirmed_" + pop], ch["n_" + pop])
            ch["success_" + pop + "_final_quarter"] = _safe_div(
                ch["confirmed_" + pop + "_final"],
                ch["n_" + pop + "_final"])
    for kd in per_kind.values():
        kd["success"] = _safe_div(kd["confirmed"], kd["n"])

    return {
        "per_channel": per_channel,
        "per_kind": per_kind,
        "expired_fraction": _safe_div(
            n_expired, n_expired + n_scored_tokens),
        "moving_channels": sorted(
            c for c, v in per_channel.items() if v["moving"]),
    }


# =========================================================================
# Event digestion
# =========================================================================


def _truth_index(truth: list[dict]):
    by_tick = {line["tick"]: line for line in truth}
    tok = {}
    for line in truth:
        for t in line["tokens"]:
            tok[(line["tick"], t["idx"])] = t
    return by_tick, tok


def _join_matches(events: list[dict], truth: list[dict],
                  resolve) -> list[dict]:
    """match_committed joined with truth on (tick, token_idx)
    (arch 3.3); concept ids alias-resolved to survivors."""
    _, tok_truth = _truth_index(truth)
    out = []
    for ev in events:
        if ev["ev"] != "match_committed":
            continue
        key = (ev["tick"], ev["token_idx"])
        t = tok_truth.get(key)
        if t is None:
            continue
        out.append({
            "tick": ev["tick"], "token_idx": ev["token_idx"],
            "chain_id": ev["chain_id"],
            "concept_id": resolve(ev["concept_id"]),
            "n_candidates_scored": ev.get("n_candidates_scored", 0),
            "via_fast_path": ev.get("via_fast_path", False),
            "object_id": t["object_id"], "kind": t["kind"],
        })
    return out


def _context_rows(events: list[dict], truth: list[dict]) -> list[dict]:
    """One row per tick with a context_matched event: matched id, truth
    label, and the G4 transition flag (context_label differs from the
    previous tick's label; IC-28). Transition ticks are excluded from the
    headline rate and scored separately."""
    by_tick, _ = _truth_index(truth)
    labels = {t: line["context_label"] for t, line in by_tick.items()}
    last_by_tick: dict[int, dict] = {}
    for ev in events:
        if ev["ev"] == "context_matched":
            last_by_tick[ev["tick"]] = ev  # last event of the tick wins
    rows = []
    for tick in sorted(last_by_tick):
        if tick not in labels:
            continue
        prev_label = labels.get(tick - 1)
        rows.append({
            "tick": tick,
            "context_id": last_by_tick[tick]["context_id"],
            "label": labels[tick],
            "n_candidates_scored":
                last_by_tick[tick].get("n_candidates_scored", 0),
            "transition": (prev_label is not None
                           and prev_label != labels[tick]),
        })
    return rows


def _context_rate(rows: list[dict]) -> dict:
    """Purity-treatment context matching rate (arch 3.3): map each
    matched context to its majority ground-truth label over the headline
    (non-transition) set; rate = fraction correct under that map.
    Transition ticks scored separately with the same map (IC-28)."""
    headline = [r for r in rows if not r["transition"]]
    transition = [r for r in rows if r["transition"]]
    if not headline:
        return {"n": 0, "rate": None, "ari": None,
                "n_transition": len(transition), "transition_rate": None}
    pairs = [(r["context_id"], r["label"]) for r in headline]
    table = _contingency(pairs)
    stats = _cluster_stats(pairs)
    # majority map for the separate transition-tick score
    ctx_ids = sorted({p[0] for p in pairs}, key=str)
    lab_ids = sorted({p[1] for p in pairs}, key=str)
    majority = {ctx_ids[i]: lab_ids[int(table[i].argmax())]
                for i in range(len(ctx_ids))}
    tr_ok = [r for r in transition
             if majority.get(r["context_id"]) == r["label"]]
    return {"n": len(headline), "rate": stats["purity"],
            "ari": stats["ari"], "n_contexts": stats["n_clusters"],
            "n_transition": len(transition),
            "transition_rate": _safe_div(len(tr_ok), len(transition))}


def _context_inscope(ctx_rows: list[dict], events: list[dict],
                     windows_summaries: list[Optional[dict]],
                     n_windows: int) -> dict:
    """Round 5 (fidelity-audit Q-C, ruling #10 re-scope): the IN-SCOPE
    context success criterion. Ground-truth situation TYPES are
    situation-KINDS, which form by the out-of-scope abstraction tier
    (F2 closure), so context-ARI-vs-types is DESCRIPTIVE only. In scope:
      (1) PURITY over true situation labels (each context consistently
          one situation; discrimination), context ids alias-RESOLVED
          through context_merge events;
      (2) RE-MATCH CONSISTENCY: a re-visited situation label
          re-activates the same (resolved) context -- label runs
          (maximal same-label spans of matched ticks) scored against
          the previous run of the same label by modal context;
      (3) BOUNDED GROWTH: live context count additions per window not
          accelerating (threshold-free trend, as the existing clauses).
    All existing metrics/lines are untouched; this is additive."""
    cres = _context_alias_resolver(events)
    rows = [dict(r, rid=cres(r["context_id"]))
            for r in sorted(ctx_rows, key=lambda x: x["tick"])]
    headline = [r for r in rows if not r["transition"]]

    pairs = [(r["rid"], r["label"]) for r in headline]
    stats = _cluster_stats(pairs)
    purity_w: list[Optional[float]] = []
    for w in range(n_windows):
        lo, hi = w * WINDOW, (w + 1) * WINDOW
        wp = [(r["rid"], r["label"]) for r in headline
              if lo < r["tick"] <= hi]
        purity_w.append(_cluster_stats(wp)["purity"] if wp else None)

    # Label runs over ALL matched rows (transition ticks open the new
    # label's run; a run's context = modal resolved id).
    runs: list[dict] = []
    for r in rows:
        if runs and runs[-1]["label"] == r["label"]:
            runs[-1]["ids"].append(r["rid"])
        else:
            runs.append({"label": r["label"], "tick": r["tick"],
                         "ids": [r["rid"]]})

    def modal(ids: list) -> Any:
        counts: dict[Any, int] = {}
        for i in ids:
            counts[i] = counts.get(i, 0) + 1
        return max(sorted(counts, key=str), key=lambda k: counts[k])

    last_modal: dict[Any, Any] = {}
    n_scored = n_ok = 0
    rem_w_n = [0] * n_windows
    rem_w_ok = [0] * n_windows
    for run in runs:
        m = modal(run["ids"])
        prev = last_modal.get(run["label"])
        if prev is not None:
            ok = int(m == prev)
            n_scored += 1
            n_ok += ok
            w = min(max(run["tick"] - 1, 0) // WINDOW, n_windows - 1)
            rem_w_n[w] += 1
            rem_w_ok[w] += ok
        last_modal[run["label"]] = m
    rematch_w = [_safe_div(rem_w_ok[w], rem_w_n[w])
                 for w in range(n_windows)]

    # Net live-context additions per window (from tick summaries).
    net_w: list[Optional[float]] = []
    prev_count: Optional[int] = None
    for s in windows_summaries:
        c = s.get("n_contexts") if s else None
        if c is None:
            net_w.append(None)
            continue
        net_w.append(float(c) if prev_count is None
                     else float(c - prev_count))
        prev_count = c

    return {
        "purity_resolved": stats["purity"],
        "n_headline": stats["n"],
        "n_effective_contexts": stats["n_clusters"],
        "n_labels": stats["n_classes"],
        "ari_vs_types_descriptive": stats["ari"],
        "purity_by_window": purity_w,
        "rematch_consistency": _safe_div(n_ok, n_scored),
        "rematch_n_runs_scored": n_scored,
        "rematch_by_window": rematch_w,
        "n_label_runs": len(runs),
        "net_context_additions_by_window": net_w,
    }


def _prediction_rows(events: list[dict], sigma: dict[str, float]
                     ) -> list[dict]:
    """Pair prediction_resolved channels with the chain's open
    prediction_emitted (latest emitted per chain, IC-33) to recover rung
    and predicted delta; one row per resolved channel."""
    open_pred: dict[int, dict] = {}
    rows = []
    for ev in events:
        if ev["ev"] == "prediction_emitted":
            open_pred[ev["chain_id"]] = ev
        elif ev["ev"] == "prediction_resolved":
            em = open_pred.pop(ev["chain_id"], None)
            pred_by_type = {}
            if em is not None:
                pred_by_type = {c["type"]: c for c in em["channels"]}
            for ch in ev["channels"]:
                pred = pred_by_type.get(ch["type"])
                row = {
                    "tick": ev["tick"], "chain_id": ev["chain_id"],
                    "type": ch["type"], "status": ch["status"],
                    "observed_delta": ch.get("observed_delta"),
                    "llr_vs_background": ch.get("llr_vs_background"),
                    "rung": em["rung"] if em else "unknown",
                    "predicted_delta": (pred["predicted_delta"]
                                        if pred else None),
                }
                # Secondary noise-floor diagnostic (IC-2): reported only.
                if (row["status"] != "expired"
                        and row["observed_delta"] is not None
                        and row["predicted_delta"] is not None
                        and ch["type"] in sigma):
                    err = abs(row["observed_delta"]
                              - row["predicted_delta"])
                    row["within_noise_floor"] = bool(
                        err <= 2.0 * math.sqrt(2.0) * sigma[ch["type"]])
                rows.append(row)
    return rows


def _tag_moving(pred_rows: list[dict], matches: list[dict],
                truth: list[dict]) -> None:
    """Round-4 (round-3 audit 4b): tag each resolved prediction row's
    population by the NOISELESS ground-truth delta of its channel on the
    tick pair it scored (see the steady/moving comment above
    persistence_baseline). A row resolved at tick r scores (r-1 -> r):
    the chain's committed match at r-1 names the object; that object's
    truth line at r-1 carries true/true_next. moving = delta != 0.0;
    None (unjoined) when the chain had no committed match at r-1 or
    truth lacks the channel -- excluded from both populations and
    counted."""
    match_obj = {(m["tick"], m["chain_id"]): m["object_id"]
                 for m in matches}
    tok_by = {}
    for line in truth:
        for t in line["tokens"]:
            tok_by[(line["tick"], t["object_id"])] = t
    for r in pred_rows:
        moving = None
        obj = match_obj.get((r["tick"] - 1, r["chain_id"]))
        tt = tok_by.get((r["tick"] - 1, obj)) if obj is not None else None
        if tt is not None and tt.get("true_next"):
            cur = tt["true"].get(r["type"])
            nxt = tt["true_next"].get(r["type"])
            if cur is not None and nxt is not None:
                moving = (nxt - cur) != 0.0
        r["moving"] = moving


def _prediction_channel_split(rows: list[dict]) -> dict:
    """Round-4 (round-3 audit 4b): per-channel success over the STEADY
    and MOVING (phase-transition, for scene-lit channels) populations
    separately; rows pre-tagged by _tag_moving."""
    out: dict[str, dict] = {}
    for r in rows:
        if r["status"] == "expired":
            continue
        d = out.setdefault(r["type"], {
            "n_steady": 0, "confirmed_steady": 0,
            "n_moving": 0, "confirmed_moving": 0, "n_unjoined": 0})
        if r.get("moving") is None:
            d["n_unjoined"] += 1
            continue
        pop = "moving" if r["moving"] else "steady"
        d["n_" + pop] += 1
        d["confirmed_" + pop] += int(r["status"] == "confirmed")
    for d in out.values():
        d["success_steady"] = _safe_div(d["confirmed_steady"],
                                        d["n_steady"])
        d["success_moving"] = _safe_div(d["confirmed_moving"],
                                        d["n_moving"])
    return out


def _tag_phase_kind(pred_rows: list[dict], matches: list[dict],
                    truth: list[dict]) -> None:
    """Round 6 (author directive 6): tag each resolved prediction row
    with (a) the ground-truth PHASE at its EMISSION tick (r-1, the tick
    the transform was selected under) and (b) the TRUE KIND of the
    object the chain was committed to at that tick. Phase = the
    situation label's segment before the first '-' (exact for the
    gridcreatures phase-terrain compounds, e.g. 'day-meadow' -> 'day';
    for gyms without compound labels it degenerates to the full label
    -- recorded choice R6-T-2, threshold-free). true_kind is None
    (unjoined) when the chain had no committed match at r-1."""
    label_by_tick = {line["tick"]: line.get("context_label", "")
                     for line in truth}
    kind_by = {(m["tick"], m["chain_id"]): m["kind"] for m in matches}
    for r in pred_rows:
        lab = label_by_tick.get(r["tick"] - 1)
        r["true_situation"] = lab
        r["true_phase"] = (lab.split("-", 1)[0] if lab else None)
        r["true_kind"] = kind_by.get((r["tick"] - 1, r["chain_id"]))


def _prediction_phase_split(rows: list[dict]) -> dict:
    """Round 6 (author directive 6): per-channel prediction success
    split by ground-truth phase, and by (true kind, phase, channel).
    Threshold-free reporting rows only -- quantifies what (e.g.)
    night-tick motion prediction loses when the context tier pools or
    locks (snapper/fuzzit/burrower motion vs the patroller control).
    Rows pre-tagged by _tag_phase_kind; expired rows excluded (IC-18)."""
    by_cp: dict[str, dict[str, dict]] = {}
    by_kpc: dict[str, dict[str, dict[str, dict]]] = {}
    n_unjoined = 0
    for r in rows:
        if r["status"] == "expired":
            continue
        conf = int(r["status"] == "confirmed")
        phase = r.get("true_phase")
        kind = r.get("true_kind")
        if phase is None:
            n_unjoined += 1
            continue
        d = by_cp.setdefault(r["type"], {}).setdefault(
            phase, {"n": 0, "confirmed": 0})
        d["n"] += 1
        d["confirmed"] += conf
        if kind is None:
            n_unjoined += 1
            continue
        d = by_kpc.setdefault(kind, {}).setdefault(phase, {}).setdefault(
            r["type"], {"n": 0, "confirmed": 0})
        d["n"] += 1
        d["confirmed"] += conf
    for phases in by_cp.values():
        for d in phases.values():
            d["success"] = _safe_div(d["confirmed"], d["n"])
    for phases in by_kpc.values():
        for chans in phases.values():
            for d in chans.values():
                d["success"] = _safe_div(d["confirmed"], d["n"])
    return {"by_channel_phase": by_cp,
            "by_kind_phase_channel": by_kpc,
            "n_unjoined": n_unjoined}


def _prediction_agg(rows: list[dict]) -> dict:
    """Success = confirmed / (confirmed + failed) over NON-expired
    channels (IC-18); expired reported separately (arch 3.3)."""
    scored = [r for r in rows if r["status"] != "expired"]
    n_conf = sum(1 for r in scored if r["status"] == "confirmed")
    n_exp = len(rows) - len(scored)
    nf = [r for r in scored if "within_noise_floor" in r]
    out = {
        "n_scored": len(scored),
        "n_expired": n_exp,
        "success": _safe_div(n_conf, len(scored)),
        "failure": _safe_div(len(scored) - n_conf, len(scored)),
        "expired_fraction": _safe_div(n_exp, len(rows)),
        "within_noise_floor": _safe_div(
            sum(1 for r in nf if r["within_noise_floor"]), len(nf)),
    }
    for key in ("rung", "type"):
        agg: dict[str, dict] = {}
        for r in scored:
            a = agg.setdefault(str(r[key]), {"n": 0, "confirmed": 0})
            a["n"] += 1
            a["confirmed"] += int(r["status"] == "confirmed")
        out["by_" + key] = {
            k: {"n": v["n"], "success": _safe_div(v["confirmed"], v["n"])}
            for k, v in sorted(agg.items())}
    return out


# =========================================================================
# Tracking metrics (arch 4.3)
# =========================================================================


def _tracking_metrics(matches: list[dict], truth: list[dict],
                      n_windows: int) -> dict:
    """Continuity accuracy, chain purity, swap counts (arch 4.3)."""
    present: dict[int, set] = {}
    for line in truth:
        present[line["tick"]] = {t["object_id"] for t in line["tokens"]}

    by_tick: dict[int, dict[int, str]] = {}
    for m in matches:
        by_tick.setdefault(m["tick"], {})[m["chain_id"]] = m["object_id"]

    cont_num = [0] * n_windows
    cont_den = [0] * n_windows
    swaps = [0] * n_windows
    chain_counts: dict[int, dict[str, int]] = {}
    prev: dict[int, str] = {}
    prev_tick = None
    for tick in sorted(by_tick):
        cur = by_tick[tick]
        w = min(max(tick - 1, 0) // WINDOW, n_windows - 1)
        for chain, obj in cur.items():
            chain_counts.setdefault(chain, {}).setdefault(obj, 0)
            chain_counts[chain][obj] += 1
            if prev_tick == tick - 1 and chain in prev:
                cont_den[w] += 1
                if prev[chain] == obj:
                    cont_num[w] += 1
                elif (prev[chain] in present.get(tick, set())
                      and obj in present.get(tick - 1, set())):
                    swaps[w] += 1  # genuine swap, not exit/entry
        prev, prev_tick = cur, tick

    total_bind = sum(sum(c.values()) for c in chain_counts.values())
    maj = sum(max(c.values()) for c in chain_counts.values())
    return {
        "continuity_accuracy": _safe_div(sum(cont_num), sum(cont_den)),
        "continuity_by_window": [
            _safe_div(cont_num[w], cont_den[w]) for w in range(n_windows)],
        "chain_purity": _safe_div(maj, total_bind),
        "swap_count_by_window": swaps,
        "n_chains": len(chain_counts),
    }


# =========================================================================
# AN-1 (round 7): structure-mass and learner-cost information rows.
# REPORTING ONLY -- no thresholds, no verdict changes (round-6 mechanism
# audit item 6 / required next step 2: the UNUSABILITY clause was blind
# to transform-registry growth and wall-clock throughput decay).
# =========================================================================


def _structure_mass(run_dir: str) -> dict:
    """Structure-mass counts from ontology.json (written at run end):
    live transform entries (non-alias concepts), total transform entries
    in the dump (incl. absorbed nodes -- the D-1 distinction), live
    relationship nodes, episodic-timeline length."""
    path = os.path.join(run_dir, "ontology.json")
    if not os.path.exists(path):
        return {"available": False}
    try:
        with open(path) as f:
            d = json.load(f)
    except (json.JSONDecodeError, OSError):
        return {"available": False}
    concepts = d.get("concepts", {})
    live_tf = total_tf = 0
    for c in concepts.values():
        n = len(c.get("transforms", {}))
        total_tf += n
        if c.get("alias_of") is None:
            live_tf += n
    rels = d.get("relationships", {})
    tl = d.get("timeline", {})
    tl_len = tl.get("n_entries") if isinstance(tl, dict) else (
        len(tl) if hasattr(tl, "__len__") else None)
    return {
        "available": True,
        "live_transforms": live_tf,
        "total_transforms_in_dump": total_tf,
        "relationship_nodes": len(rels),
        "timeline_entries": tl_len,
    }


def _learner_cost(run_dir: str) -> dict:
    """Windowed wall-clock throughput from timing.jsonl (harness-side
    stamps). Confounded by box contention on shared machines -- quote
    with that caveat (round-6 metrics audit Section 0(c))."""
    path = os.path.join(run_dir, "timing.jsonl")
    if not os.path.exists(path):
        return {"available": False}
    rows = _load_jsonl(path)
    tps = [r["ticks_per_sec"] for r in rows
           if r.get("ticks_per_sec") is not None]
    if not tps:
        return {"available": False}
    return {
        "available": True,
        "n_timing_windows": len(tps),
        "ticks_per_sec_first": tps[0],
        "ticks_per_sec_last": tps[-1],
        "ticks_per_sec_min": min(tps),
    }


# =========================================================================
# The main offline pass
# =========================================================================


def analyze_run(run_dir: str) -> dict:
    """Windowed + cumulative metrics (arch 3.3), tracking (arch 4.3),
    both I4 baselines, and the arch 3.4 failure-mode verdict lines;
    writes metrics.jsonl and report.md into run_dir."""
    config, events, truth = _load_run(run_dir)
    sigma, _, quant = _registry_maps(config)
    ticks = int(config.get("ticks", (truth[-1]["tick"] + 1) if truth else 0))
    # BUG-4(i): grid and trends derive from the last OBSERVED event
    # tick; learner ticks are 1-based (IG-2), window w = ticks
    # [w*WINDOW+1, (w+1)*WINDOW].
    last_tick = _observed_last_tick(events, truth)
    complete = last_tick >= ticks
    n_windows = max((last_tick + WINDOW - 1) // WINDOW, 1)

    resolve = _alias_resolver(events)
    matches = _join_matches(events, truth, resolve)
    ctx_rows = _context_rows(events, truth)
    pred_rows = _prediction_rows(events, sigma)
    _tag_moving(pred_rows, matches, truth)  # round-4 steady/moving split
    _tag_phase_kind(pred_rows, matches, truth)  # round-6 phase/kind rows

    counts_by_window: list[dict[str, int]] = [
        {} for _ in range(n_windows)]
    counted = ("novelty_won", "context_acquired", "monitor_fired",
               "rearbitration", "bifurcation", "merge", "split",
               "rollup_fired", "context_monitor_fired", "edge_acquired",
               "transform_acquired", "context_merge",
               # Abstraction + shadow-monitor event species (this
               # campaign; interfaces.py Section 22). Additive: zero
               # on pre-campaign event streams. KPI verdicts live in
               # src/kpi.py; these are information rows only.
               "hoist", "devolve", "channel_hoisted", "adoption",
               "eviction", "dissolution", "override_born",
               "override_retired", "fresh_child_born",
               "pair_nominated", "pair_channel_certified",
               "consolidation_fired", "challenge_died",
               "pair_monitor_closed", "context_birth_by_monitor")
    last_summary_by_window: list[Optional[dict]] = [None] * n_windows
    for ev in events:
        w = min(max(ev.get("tick", 1) - 1, 0) // WINDOW, n_windows - 1)
        if ev["ev"] in counted:
            counts_by_window[w][ev["ev"]] = (
                counts_by_window[w].get(ev["ev"], 0) + 1)
        elif ev["ev"] == "tick_summary":
            last_summary_by_window[w] = ev

    # Per-window metric lines
    window_lines = []
    for w in range(n_windows):
        lo, hi = w * WINDOW, (w + 1) * WINDOW  # ticks lo+1..hi, 1-based
        wm = [m for m in matches if lo < m["tick"] <= hi]
        wc = [r for r in ctx_rows if lo < r["tick"] <= hi]
        wp = [r for r in pred_rows if lo < r["tick"] <= hi]
        cands = [m["n_candidates_scored"] for m in wm]
        c = counts_by_window[w]
        summ = last_summary_by_window[w] or {}
        # IC-27: total concept creation = novelty spawns + bifurcations
        # + splits (all three mint concept nodes).
        line = {
            "window": w, "tick_lo": lo + 1,
            "tick_hi": min(hi, last_tick),
            "concept_creation": (c.get("novelty_won", 0)
                                 + c.get("bifurcation", 0)
                                 + c.get("split", 0)),
            "novelty_won": c.get("novelty_won", 0),
            "context_creation": c.get("context_acquired", 0),
            "n_concepts": summ.get("n_concepts"),
            "n_contexts": summ.get("n_contexts"),
            "p_new": summ.get("p_new"),
            "matching": _cluster_stats(
                [(m["concept_id"], m["kind"]) for m in wm]),
            "context_matching": _context_rate(wc),
            "prediction": _prediction_agg(wp),
            "monitor_fired": c.get("monitor_fired", 0),
            "context_monitor_fired": c.get("context_monitor_fired", 0),
            "rearbitration": c.get("rearbitration", 0),
            "bifurcation": c.get("bifurcation", 0),
            "merge": c.get("merge", 0),
            "context_merge": c.get("context_merge", 0),
            "split": c.get("split", 0),
            "rollup_fired": c.get("rollup_fired", 0),
            "edge_acquired": c.get("edge_acquired", 0),
            "transform_acquired": c.get("transform_acquired", 0),
            "mean_candidates_scored": (float(np.mean(cands))
                                       if cands else None),
            "max_candidates_scored": (int(np.max(cands))
                                      if cands else None),
        }
        window_lines.append(line)

    # Cumulative
    tracking = _tracking_metrics(matches, truth, n_windows)
    matching_cum = _cluster_stats(
        [(m["concept_id"], m["kind"]) for m in matches])
    context_cum = _context_rate(ctx_rows)
    context_inscope = _context_inscope(ctx_rows, events,
                                       last_summary_by_window, n_windows)
    prediction_cum = _prediction_agg(pred_rows)
    # Prediction quarters stay defined on the CONFIGURED span (the
    # mission's late-training claim); verdicts gate them on coverage.
    final_lo = ticks - max(ticks // 4, 1)
    prediction_final = _prediction_agg(
        [r for r in pred_rows if r["tick"] >= final_lo])
    prediction_final_split = _prediction_channel_split(
        [r for r in pred_rows if r["tick"] >= final_lo])
    # Round 6 (directive 6): phase-conditioned rows, cumulative and
    # final-quarter (the report prints the final-quarter tables).
    prediction_phase = _prediction_phase_split(pred_rows)
    prediction_final_phase = _prediction_phase_split(
        [r for r in pred_rows if r["tick"] >= final_lo])
    first_q_hi = max(ticks // 4, 1)
    prediction_first = _prediction_agg(
        [r for r in pred_rows if r["tick"] < first_q_hi])

    # AN-3 (round 9): EMISSION COVERAGE -- per channel per quarter, how
    # many predictions were EMITTED. The round-8 mule strict run scored
    # "PREDICTION OK" while the speed channel emitted 3,507 predictions
    # in Q1 and ZERO after; the verdict clause saw only RESOLVED rows
    # and a never-emitted channel cannot lose (BUG-9 family). Quarter
    # bins reuse the existing span definitions: Q1 = tick < first_q_hi,
    # Q4 = tick >= final_lo (the verdict's final quarter, exactly), and
    # the middle split at its integer midpoint.
    emission_coverage: dict[str, list[int]] = {}
    _mid = (first_q_hi + final_lo) // 2
    for ev in events:
        if ev["ev"] != "prediction_emitted":
            continue
        tk = ev.get("tick", 0)
        if tk >= final_lo:
            qb = 3
        elif tk < first_q_hi:
            qb = 0
        elif tk < _mid:
            qb = 1
        else:
            qb = 2
        for chn in ev.get("channels", []):
            emission_coverage.setdefault(
                chn["type"], [0, 0, 0, 0])[qb] += 1

    # Round 9 (T-7): merge_test event summary (route x verdict counts;
    # zero on pre-round-9 event streams, which carry no merge_test
    # lines). Reporting only.
    merge_tests: dict[str, dict[str, int]] = {}
    for ev in events:
        if ev["ev"] != "merge_test":
            continue
        d = merge_tests.setdefault(
            ev.get("route", "?"),
            {"merged": 0, "refused": 0, "deferred": 0})
        d[ev.get("verdict", "refused")] = (
            d.get(ev.get("verdict", "refused"), 0) + 1)

    # Late context re-match rate (arch 3.4 UNUSABILITY): fraction of
    # last-quarter matched ticks whose context was matched before.
    # Span-relative trend clause -> OBSERVED last quarter (BUG-4).
    obs_final_lo = last_tick - max(last_tick // 4, 1)
    seen: set = set()
    late_rematch_n = late_rematch_ok = 0
    for r in ctx_rows:
        if r["tick"] >= obs_final_lo:
            late_rematch_n += 1
            late_rematch_ok += int(r["context_id"] in seen)
        seen.add(r["context_id"])
    late_rematch = _safe_div(late_rematch_ok, late_rematch_n)

    baselines = {
        "appearance_only": appearance_only_baseline(run_dir),
        "persistence": persistence_baseline(run_dir),
    }

    true_kinds = sorted({m["kind"] for m in matches} | {
        t["kind"] for line in truth for t in line["tokens"]})
    cumulative = {
        "window": "cumulative",
        "ticks": ticks,
        "configured_ticks": ticks,
        "observed_last_tick": last_tick,
        "coverage_complete": complete,
        # OD-1 primary explosion denominator: distinct ground-truth
        # individuals the learner actually attended (object_ids joined
        # from truth.jsonl via match_committed).
        "distinct_individuals_attended": len(
            {m["object_id"] for m in matches}),
        "true_kind_count": len(true_kinds),
        "final_n_concepts": next(
            (s["n_concepts"] for s in reversed(last_summary_by_window)
             if s), None),
        "final_n_contexts": next(
            (s["n_contexts"] for s in reversed(last_summary_by_window)
             if s), None),
        "matching": matching_cum,
        "context_matching": context_cum,
        "context_inscope": context_inscope,
        "prediction": prediction_cum,
        "prediction_final_quarter": prediction_final,
        "prediction_final_quarter_split": prediction_final_split,
        "prediction_phase_split": prediction_phase,
        "prediction_final_quarter_phase_split": prediction_final_phase,
        "prediction_first_quarter": prediction_first,
        # AN-3 (round 9): emitted-prediction counts per channel per
        # quarter (Q4 = the verdict's final quarter exactly).
        "emission_coverage": {
            "per_channel_quarters": emission_coverage,
            "quarter_bounds": [first_q_hi, _mid, final_lo],
        },
        # Round 9 (T-7): merge-test outcomes by route.
        "merge_tests": merge_tests,
        "late_context_rematch_rate": late_rematch,
        "tracking": tracking,
        "counts": {k: sum(c.get(k, 0) for c in counts_by_window)
                   for k in counted},
        "quantization_waivers": sorted(
            c for c, q in quant.items()
            if q is not None and sigma.get(c) is not None
            and q > sigma[c]),
        "baselines": baselines,
        # AN-1 (round 7): reporting-only structure-mass and learner-cost
        # rows; surfaced next to UNUSABILITY as information lines.
        "structure_mass": _structure_mass(run_dir),
        "learner_cost": _learner_cost(run_dir),
    }

    verdicts = _verdicts(window_lines, cumulative, n_windows)
    cumulative["verdicts"] = verdicts

    with open(os.path.join(run_dir, "metrics.jsonl"), "w") as f:
        for line in window_lines:
            f.write(json.dumps(line) + "\n")
        f.write(json.dumps(cumulative) + "\n")

    report = _report(config, window_lines, cumulative, verdicts)
    with open(os.path.join(run_dir, "report.md"), "w") as f:
        f.write(report)

    for v in verdicts:
        print(v)
    return cumulative


# =========================================================================
# Failure-mode verdict lines (arch 3.4; conventions in IC-32)
# =========================================================================


# AN-2 (round 9): the monitor-fires UNUSABILITY clause compared one raw
# last-window count against the first-quarter mean, so statistically
# meaningless counts flipped the verdict (r8-strict-mi: 4 total fires ->
# FAIL where round 6 passed the identical spine with 0). Replaced by the
# standard exact conditional test for comparing two Poisson rates
# (Przyborowski-Wilenski 1940): with n_e fires in t_e early-quarter
# ticks and n_l fires in t_l late-quarter ticks, condition on
# n = n_e + n_l; under equal rates X_late ~ Binomial(n, t_l/(t_e+t_l)).
# p_down = P(X <= n_l) small  => late rate significantly LOWER (falling).
# Clause: late-quarter fires == 0 -> OK; else if even the most extreme
# outcome could not reach the conventional 0.05 level
# ((1-p0)^n >= 0.05, i.e. the test has no power at this mass) ->
# INSUFFICIENT DATA note, never FAIL; else FAIL iff p_down >= 0.05
# (the fire rate is not demonstrably falling -- the original clause's
# semantics at honest statistical mass). 0.05 is the conventional
# significance level of the standard test, not a tuned domain threshold.


def _binom_cdf(n: int, k: int, p0: float) -> float:
    """P(X <= k), X ~ Binomial(n, p0); exact via lgamma."""
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    from math import lgamma as _lg
    total = 0.0
    lp = math.log(p0)
    lq = math.log(1.0 - p0)
    for i in range(k + 1):
        total += math.exp(_lg(n + 1.0) - _lg(i + 1.0) - _lg(n - i + 1.0)
                          + i * lp + (n - i) * lq)
    return min(total, 1.0)


def _fire_rate_clause(windows: list[dict], key: str, label: str,
                      reasons: list[str], notes: list[str]) -> None:
    """AN-2 exact two-quarter Poisson rate comparison for a windowed
    fire-count series (see block comment above). Appends a FAIL reason
    or an INSUFFICIENT DATA note in place."""
    if len(windows) < 2:
        return
    q = max(len(windows) // 4, 1)
    early, late = windows[:q], windows[-q:]
    n_e = sum(w[key] for w in early)
    n_l = sum(w[key] for w in late)
    t_e = sum(w["tick_hi"] - w["tick_lo"] + 1 for w in early)
    t_l = sum(w["tick_hi"] - w["tick_lo"] + 1 for w in late)
    if n_l == 0 or t_e <= 0 or t_l <= 0:
        return  # no late fires (or no exposure): OK, nothing to test
    p0 = t_l / float(t_e + t_l)
    n = n_e + n_l
    detail = ("{} fires early quarter {} in {} ticks vs late quarter "
              "{} in {} ticks".format(label, n_e, t_e, n_l, t_l))
    min_p = math.exp(n * math.log(1.0 - p0))
    if min_p >= 0.05:
        notes.append("{} clause INSUFFICIENT DATA ({}; {} total fires "
                     "cannot reach the 0.05 level)".format(
                         label, detail, n))
        return
    p_down = _binom_cdf(n, n_l, p0)
    if p_down >= 0.05:
        reasons.append("{} fire rate not falling ({}; exact conditional "
                       "binomial P(X <= {}) = {} >= 0.05)".format(
                           label, detail, n_l, _fmt(p_down)))


def _verdicts(windows: list[dict], cum: dict, n_windows: int) -> list[str]:
    lines = []
    kinds = cum["true_kind_count"]
    m = cum["matching"]
    q1 = max(n_windows // 4, 1)
    complete = cum["coverage_complete"]
    # BUG-4(i): coverage printed on EVERY verdict line; verdicts whose
    # defining span is unobserved emit INSUFFICIENT DATA, not OK/FAIL.
    cov = "[ticks 1-{} of {}{}]".format(
        cum["observed_last_tick"], cum["configured_ticks"],
        "" if complete else ", RUN INCOMPLETE")

    # COLLAPSE (BUG-4(ii): top-concept share dominance ONLY; the old
    # inverse-purity clause detected fragmentation and moved below)
    if m["n"] == 0:
        lines.append("COLLAPSE: INSUFFICIENT DATA (no committed "
                     "matches) " + cov)
    else:
        share = m["top_cluster_share"]
        hit = share is not None and share > 0.8 and kinds >= 3
        lines.append(
            "COLLAPSE: {} (top concept share {}, true kinds {}) {}"
            .format("FAIL" if hit else "OK", _fmt(share), kinds, cov))

    # FRAGMENTATION (BUG-4(ii): its own verdict; high purity + low
    # inverse purity = kinds shattered across many pure concepts)
    if m["n"] == 0:
        lines.append("FRAGMENTATION: INSUFFICIENT DATA (no committed "
                     "matches) " + cov)
    else:
        pur, inv = m["purity"], m["inverse_purity"]
        hit = (pur is not None and inv is not None
               and pur > 0.8 and inv < 0.5 * pur)
        lines.append(
            "FRAGMENTATION: {} (purity {}, inverse purity {}, "
            "{} concepts for {} true kinds) {}".format(
                "FAIL" if hit else "OK", _fmt(pur), _fmt(inv),
                m["n_clusters"], kinds, cov))

    # EXPLOSION (BUG-4(iii) / OD-1 ruling: primary denominator =
    # distinct individuals attended; true kinds as secondary
    # abstraction-target reference; rate clause = last-quarter vs
    # first-quarter mean over NONEMPTY windows, gated on full coverage)
    n_concepts = cum["final_n_concepts"]
    n_ind = cum["distinct_individuals_attended"]
    nonempty = [w for w in windows if w["matching"]["n"] > 0]
    firstq = [w["concept_creation"] for w in nonempty
              if w["window"] < q1]
    lastq = [w["concept_creation"] for w in nonempty
             if w["window"] >= n_windows - q1]
    first_rate = float(np.mean(firstq)) if firstq else None
    last_rate = float(np.mean(lastq)) if lastq else None
    ratio = _safe_div(float(n_concepts), n_ind) \
        if n_concepts is not None else None
    kind_ratio = _safe_div(float(n_concepts), kinds) \
        if n_concepts is not None else None
    count_txt = ("final concepts {} vs {} distinct individuals "
                 "attended (ratio {}); true-kind reference {} "
                 "({}x)".format(n_concepts, n_ind, _fmt(ratio), kinds,
                                _fmt(kind_ratio)))
    rate_txt = ("creation rate last-quarter mean {} vs first-quarter "
                "mean {} per {}-tick nonempty window".format(
                    _fmt(last_rate), _fmt(first_rate), WINDOW))
    if n_concepts is None:
        lines.append("EXPLOSION: INSUFFICIENT DATA (no tick_summary) "
                     + cov)
    elif not complete:
        lines.append(
            "EXPLOSION: INSUFFICIENT DATA (rate clause gated on full "
            "coverage; observed: {}; observed {}) {}".format(
                count_txt, rate_txt, cov))
    elif first_rate is None or last_rate is None:
        lines.append("EXPLOSION: INSUFFICIENT DATA (no nonempty "
                     "windows in a quarter; {}) {}".format(
                         count_txt, cov))
    else:
        hit = (n_ind > 0 and n_concepts > n_ind
               and last_rate >= first_rate)
        lines.append("EXPLOSION: {} ({}; {}) {}".format(
            "FAIL" if hit else "OK", count_txt, rate_txt, cov))

    # PREDICTION FAILURE (vs per-channel persistence baseline on MOVING
    # channels, arch 3.4 / I4). Final quarter is defined on the
    # CONFIGURED span -> unobserved on a truncated run.
    base = cum["baselines"]["persistence"]["per_channel"]
    moving = cum["baselines"]["persistence"]["moving_channels"]
    pf = cum["prediction_final_quarter"]["by_type"]
    p1 = cum["prediction_first_quarter"]["success"]
    pfin = cum["prediction_final_quarter"]["success"]
    if not complete:
        lines.append("PREDICTION FAILURE: INSUFFICIENT DATA (final "
                     "quarter of configured span unobserved) " + cov)
    elif cum["prediction_final_quarter"]["n_scored"] == 0:
        lines.append("PREDICTION FAILURE: INSUFFICIENT DATA "
                     "(no resolved predictions in final quarter) "
                     + cov)
    else:
        # AN-3 (round 9): the clause was blind to EMISSION COVERAGE --
        # a channel the learner stops predicting shows n/a and cannot
        # lose (mule strict speed: 3,507 Q1 emissions, zero after,
        # scored OK by absence). A MOVING channel whose emissions DIED
        # (emitted earlier, zero final-quarter emissions) now counts as
        # below-baseline (not emitting at all cannot beat persistence)
        # and is named on the verdict line. Moving channels never
        # emitted in ANY quarter are noted, verdict-neutral (recorded
        # choice R9-AN3-1).
        cov_map = (cum.get("emission_coverage") or {}).get(
            "per_channel_quarters", {})
        below = []
        died = []
        never_emitted = []
        for c in moving:
            b = base[c].get("success_final_quarter")
            if b is None:
                b = base[c].get("success")
            lc = pf.get(c, {}).get("success")
            qc = cov_map.get(c, [0, 0, 0, 0])
            if qc[3] == 0:
                if sum(qc[:3]) > 0:
                    died.append("{} {}".format(c, qc))
                    below.append(c)
                else:
                    never_emitted.append(c)
                continue
            if lc is not None and b is not None and lc < b:
                below.append(c)
        majority_below = (len(moving) > 0
                          and len(below) > len(moving) / 2.0)
        not_improving = (p1 is not None and pfin is not None
                         and pfin <= p1 and len(below) > 0)
        hit = majority_below or not_improving
        cov_bits = []
        if died:
            cov_bits.append("moving-channel emissions DIED (emitted "
                            "by quarter): " + "; ".join(died))
        if never_emitted:
            cov_bits.append("never emitted (verdict-neutral): "
                            + ", ".join(never_emitted))
        if not cov_bits:
            cov_bits.append("all moving channels emitted in the final "
                            "quarter")
        lines.append(
            "PREDICTION FAILURE: {} (below persistence baseline on "
            "{}/{} moving channels {}; final-quarter success {} vs "
            "first-quarter {}; EMISSION COVERAGE (AN-3): {}) {}".format(
                "FAIL" if hit else "OK", len(below), len(moving),
                below, _fmt(pfin), _fmt(p1),
                "; ".join(cov_bits), cov))

    # UNUSABILITY (trend clauses need >= 2 windows to mean anything)
    reasons = []
    an2_notes: list[str] = []
    # AN-2 (round 9): both fire clauses (concept monitors; round-4
    # context-detector extension) now use the exact two-quarter Poisson
    # rate comparison -- see the block comment above _binom_cdf. The
    # old raw comparison (last window vs first-quarter mean) FAILed on
    # statistically meaningless counts.
    _fire_rate_clause(windows, "monitor_fired", "monitor",
                      reasons, an2_notes)
    _fire_rate_clause(windows, "context_monitor_fired",
                      "context detector", reasons, an2_notes)
    costs = [w["mean_candidates_scored"] for w in windows
             if w["mean_candidates_scored"] is not None]
    if len(costs) >= 2 and costs[0] and costs[-1] > 2.0 * np.mean(
            costs[:max(len(costs) // 4, 1)]):
        reasons.append("mean candidates scored growing ({} -> {})".format(
            _fmt(costs[0]), _fmt(costs[-1])))
    lr = cum["late_context_rematch_rate"]
    if lr is not None and lr < 0.05:
        reasons.append("late context re-match rate ~0 ({})".format(
            _fmt(lr)))
    # Trend clauses run over OBSERVED windows only (BUG-4(i)); with a
    # single observed window there is no trend to judge.
    if len(windows) < 2:
        lines.append("UNUSABILITY: INSUFFICIENT DATA (fewer than 2 "
                     "observed windows) " + cov)
    else:
        lines.append("UNUSABILITY: {}{}{} {}".format(
            "FAIL" if reasons else "OK",
            " (" + "; ".join(reasons) + ")" if reasons else
            " (concept and context monitor fires falling or zero; "
            "matching cost stable; contexts re-match)",
            " [" + "; ".join(an2_notes) + "]" if an2_notes else "",
            cov))
    # AN-1 (round 7): information lines beside the UNUSABILITY verdict.
    # REPORTING ONLY -- no thresholds, never OK/FAIL, no verdict change.
    # Motivation: the clause read candidates-scored only and missed mule
    # s1's 39,704-transform registry and 19.8 -> 2.2 t/s decay.
    sm = cum.get("structure_mass") or {}
    if sm.get("available"):
        lines.append(
            "UNUSABILITY-INFO (AN-1, reporting only): structure mass -- "
            "live transforms {}, transforms in dump incl. absorbed {}, "
            "relationship nodes {}, timeline entries {}".format(
                sm["live_transforms"], sm["total_transforms_in_dump"],
                sm["relationship_nodes"], sm["timeline_entries"]))
    else:
        lines.append("UNUSABILITY-INFO (AN-1, reporting only): structure "
                     "mass unavailable (no ontology.json yet)")
    lcost = cum.get("learner_cost") or {}
    if lcost.get("available"):
        lines.append(
            "UNUSABILITY-INFO (AN-1, reporting only): learner cost -- "
            "windowed ticks/sec first {} -> last {} (min {}, {} timing "
            "windows; wall-clock, box-contention-confounded)".format(
                _fmt(lcost["ticks_per_sec_first"]),
                _fmt(lcost["ticks_per_sec_last"]),
                _fmt(lcost["ticks_per_sec_min"]),
                lcost["n_timing_windows"]))
    else:
        lines.append("UNUSABILITY-INFO (AN-1, reporting only): learner "
                     "cost unavailable (no timing.jsonl)")

    # CONTEXT IN-SCOPE (round 5; fidelity-audit Q-C / ruling #10):
    # purity + re-match + bounded growth, threshold-free trend clauses
    # in the style above; context-ARI-vs-types is DESCRIPTIVE only
    # (situation-KINDS form by the out-of-scope abstraction tier).
    ci = cum["context_inscope"]
    descr = ("[descriptive: ctx ARI vs situation TYPES {} -- "
             "situation-KINDS out of experiment scope (abstraction; "
             "ruling #10 / F2 closure)]".format(
                 _fmt(ci["ari_vs_types_descriptive"])))
    if ci["n_headline"] == 0 or len(windows) < 2:
        lines.append("CONTEXT IN-SCOPE: INSUFFICIENT DATA (no matched "
                     "context ticks or fewer than 2 observed windows) "
                     + descr + " " + cov)
    else:
        reasons = []
        pw = [p for p in ci["purity_by_window"] if p is not None]
        if len(pw) >= 2:
            first_q = pw[:max(len(pw) // 4, 1)]
            if pw[-1] < float(np.mean(first_q)):
                reasons.append(
                    "context purity falling (last window {} vs "
                    "first-quarter mean {})".format(
                        _fmt(pw[-1]), _fmt(float(np.mean(first_q)))))
        rw = [r for r in ci["rematch_by_window"] if r is not None]
        if len(rw) >= 2:
            first_q = rw[:max(len(rw) // 4, 1)]
            if rw[-1] < float(np.mean(first_q)):
                reasons.append(
                    "re-match consistency falling (last window {} vs "
                    "first-quarter mean {})".format(
                        _fmt(rw[-1]), _fmt(float(np.mean(first_q)))))
        nw = [x for x in ci["net_context_additions_by_window"]
              if x is not None]
        if len(nw) >= 2:
            qn = max(len(nw) // 4, 1)
            first_rate = float(np.mean(nw[:qn]))
            last_rate = float(np.mean(nw[-qn:]))
            if last_rate > first_rate and last_rate > 0.0:
                reasons.append(
                    "context growth accelerating (net additions "
                    "last-quarter mean {} vs first-quarter mean {} "
                    "per window)".format(_fmt(last_rate),
                                         _fmt(first_rate)))
        lines.append(
            "CONTEXT IN-SCOPE: {} (purity {} over {} ticks, {} "
            "effective contexts / {} labels; re-match consistency {} "
            "over {} re-visited label runs{}) {} {}".format(
                "FAIL" if reasons else "OK",
                _fmt(ci["purity_resolved"]), ci["n_headline"],
                ci["n_effective_contexts"], ci["n_labels"],
                _fmt(ci["rematch_consistency"]),
                ci["rematch_n_runs_scored"],
                "; " + "; ".join(reasons) if reasons else "",
                descr, cov))

    # BASELINE NOT BEATEN (I4). ARI is the deciding matching statistic
    # (purity alone is gameable, arch 3.3); prediction compares
    # final-quarter success on moving channels vs the baseline (IC-32).
    km = cum["baselines"]["appearance_only"].get("kmeans", {})
    reasons = []
    if (m["ari"] is not None and km.get("ari") is not None
            and m["ari"] <= km["ari"]):
        reasons.append("cumulative ARI {} <= appearance k-means ARI {}"
                       .format(_fmt(m["ari"]), _fmt(km["ari"])))
    notes = []
    if not complete:
        notes.append("prediction clause INSUFFICIENT DATA (final "
                     "quarter unobserved)")
    elif moving and cum["prediction_final_quarter"]["n_scored"] > 0:
        # BUG-9 fix (IC-32 rev, round 3): the old aggregate summed the
        # learner over its RESOLVED-channel mix but persistence over ALL
        # truth transitions on the moving channels -- mismatched channel
        # mixes (I-R2-a). Both sides are now weighted by the learner's
        # final-quarter resolved count per channel (the SAME
        # resolved-channel population); persistence contributes its
        # PER-CHANNEL final-quarter rate. Channels the learner never
        # resolved carry zero weight on both sides. Channels won/lost
        # over the same matched set are printed either way.
        weight = lsum = bsum = 0.0
        won = lost = tied = 0
        for c in moving:
            l_ch = pf.get(c, {})
            l_rate = l_ch.get("success")
            n_c = l_ch.get("n", 0)
            b_rate = base[c].get("success_final_quarter")
            if b_rate is None:
                b_rate = base[c].get("success")
            if l_rate is None or b_rate is None or not n_c:
                continue
            weight += n_c
            lsum += n_c * l_rate
            bsum += n_c * b_rate
            if l_rate > b_rate:
                won += 1
            elif l_rate < b_rate:
                lost += 1
            else:
                tied += 1
        lsucc = _safe_div(lsum, weight)
        bsucc = _safe_div(bsum, weight)
        matched_txt = ("channel-matched persistence (learner-resolved "
                       "weights): learner {} vs baseline {}; channels "
                       "won {} / lost {} / tied {}".format(
                           _fmt(lsucc), _fmt(bsucc), won, lost, tied))
        if lsucc is not None and bsucc is not None and lsucc <= bsucc:
            reasons.append("final-quarter " + matched_txt)
        else:
            notes.append(matched_txt)
    lines.append("BASELINE NOT BEATEN: {}{}{} {}".format(
        "FAIL" if reasons else "OK",
        " (" + "; ".join(reasons) + ")" if reasons else "",
        " [" + "; ".join(notes) + "]" if notes else "", cov))
    return lines


def _fmt(x: Any) -> str:
    if x is None:
        return "n/a"
    if isinstance(x, float):
        return "{:.3f}".format(x)
    return str(x)


# =========================================================================
# report.md
# =========================================================================


def _report(config: dict, windows: list[dict], cum: dict,
            verdicts: list[str]) -> str:
    m = cum["matching"]
    c = cum["context_matching"]
    p = cum["prediction"]
    pf = cum["prediction_final_quarter"]
    tr = cum["tracking"]
    base_a = cum["baselines"]["appearance_only"]
    base_p = cum["baselines"]["persistence"]

    out = []
    out.append("# Run report: {}".format(config.get("gym_name", "?")))
    out.append("")
    if not cum["coverage_complete"]:
        out.append("**RUN INCOMPLETE: observed ticks 1-{} of {} "
                   "configured. All spans below cover only the "
                   "observed prefix.**".format(
                       cum["observed_last_tick"],
                       cum["configured_ticks"]))
        out.append("")
    out.append("gym seed {}, harness seed {}, configured ticks {}, "
               "observed last event tick {}, stage tag "
               "'{}'.".format(config.get("gym_seed"),
                              config.get("harness_seed"),
                              cum["configured_ticks"],
                              cum["observed_last_tick"],
                              config.get("stage_tag", "")))
    out.append("Metrics window = {} ticks (IC-17). Confirm rule = IC-2; "
               "persistence-baseline predictive per IC-29; G4 "
               "transition-tick exclusion per IC-28.".format(WINDOW))
    out.append("")
    out.append("## Failure-mode verdicts (arch 3.4)")
    out.append("")
    for v in verdicts:
        out.append("- " + v)
    out.append("")

    out.append("## Cumulative matching (vs ground-truth kinds)")
    out.append("")
    out.append("| metric | learner | appearance k-means | "
               "nearest-centroid |")
    out.append("|---|---|---|---|")
    km = base_a.get("kmeans", {})
    nc = base_a.get("nearest_centroid", {})
    for key in ("purity", "inverse_purity", "ari"):
        out.append("| {} | {} | {} | {} |".format(
            key, _fmt(m.get(key)), _fmt(km.get(key)), _fmt(nc.get(key))))
    out.append("| n matched / samples | {} | {} | {} |".format(
        m.get("n"), base_a.get("n_samples"), base_a.get("n_samples")))
    out.append("| clusters used | {} | {} | {} |".format(
        m.get("n_clusters"), base_a.get("true_kind_count"),
        base_a.get("true_kind_count")))
    out.append("")
    seps = base_a.get("channel_separations_sigma", {})
    if seps:
        out.append("Between-kind channel separations (sigma_f units, "
                   "min/mean over kind pairs): "
                   + "; ".join("{} {}/{}".format(
                       k, _fmt(v["min_pair_sep_sigma"]),
                       _fmt(v["mean_pair_sep_sigma"]))
                       for k, v in sorted(seps.items())))
        out.append("")

    out.append("## Context matching (G4 headline excludes transition "
               "ticks)")
    out.append("")
    out.append("- headline rate: {} over {} ticks ({} contexts, ARI {})"
               .format(_fmt(c.get("rate")), c.get("n"),
                       c.get("n_contexts"), _fmt(c.get("ari"))))
    out.append("- transition ticks (scored separately): {} over {}"
               .format(_fmt(c.get("transition_rate")),
                       c.get("n_transition")))
    out.append("- late context re-match rate: {}".format(
        _fmt(cum["late_context_rematch_rate"])))
    ci = cum.get("context_inscope")
    if ci:
        out.append("- IN-SCOPE (round 5, ruling #10): purity over "
                   "situation labels (alias-resolved) {} over {} ticks; "
                   "{} effective contexts / {} labels".format(
                       _fmt(ci["purity_resolved"]), ci["n_headline"],
                       ci["n_effective_contexts"], ci["n_labels"]))
        out.append("- IN-SCOPE re-match consistency (label-run modal "
                   "context vs previous run of the same label): {} over "
                   "{} re-visited runs ({} label runs total)".format(
                       _fmt(ci["rematch_consistency"]),
                       ci["rematch_n_runs_scored"], ci["n_label_runs"]))
        nw = [x for x in ci["net_context_additions_by_window"]
              if x is not None]
        qn = max(len(nw) // 4, 1) if nw else 1
        out.append("- IN-SCOPE growth: net live-context additions per "
                   "window first-quarter mean {} vs last-quarter mean "
                   "{}; context merges {}".format(
                       _fmt(float(np.mean(nw[:qn]))) if nw else "n/a",
                       _fmt(float(np.mean(nw[-qn:]))) if nw else "n/a",
                       cum["counts"].get("context_merge", 0)))
        out.append("- DESCRIPTIVE: context ARI vs situation TYPES {} "
                   "(situation-KINDS need the out-of-scope abstraction "
                   "tier; ruling #10 / F2 closure)".format(
                       _fmt(ci["ari_vs_types_descriptive"])))
    out.append("")

    out.append("## Prediction (IC-2 confirm; expired excluded per IC-18)")
    out.append("")
    out.append("- cumulative success {} over {} scored channels "
               "(expired fraction {}; within-noise-floor diagnostic {})"
               .format(_fmt(p.get("success")), p.get("n_scored"),
                       _fmt(p.get("expired_fraction")),
                       _fmt(p.get("within_noise_floor"))))
    out.append("- final-quarter success {} over {} scored channels"
               .format(_fmt(pf.get("success")), pf.get("n_scored")))
    out.append("")
    # AN-3 (round 9): the table carries EMISSION COVERAGE -- emitted
    # predictions per channel per quarter (Q4 = the verdict's final
    # quarter); a channel with zero final-quarter emissions renders as
    # NOT EMITTED (coverage 0) instead of a success number.
    cov_map = (cum.get("emission_coverage") or {}).get(
        "per_channel_quarters", {})
    out.append("| channel | learner (final qtr) | persistence baseline "
               "(final qtr) | emitted by quarter (AN-3) | moving | "
               "quantization waiver |")
    out.append("|---|---|---|---|---|---|")
    for ch, b in sorted(base_p["per_channel"].items()):
        lc = pf.get("by_type", {}).get(ch, {})
        qc = cov_map.get(ch, [0, 0, 0, 0])
        learner_cell = (_fmt(lc.get("success")) if qc[3] > 0
                        else "NOT EMITTED (coverage 0)")
        out.append("| {} | {} | {} | {} | {} | {} |".format(
            ch, learner_cell,
            _fmt(b.get("success_final_quarter")),
            qc,
            "yes" if b["moving"] else "no",
            b["quantization_step"] if b["quantization_step"]
            is not None else "-"))
    out.append("")
    mt = cum.get("merge_tests") or {}
    if mt:
        out.append("Merge tests evaluated (round 9, T-7 logging; route: "
                   "merged/refused/deferred): " + "; ".join(
                       "{}: {}/{}/{}".format(
                           r, d.get("merged", 0), d.get("refused", 0),
                           d.get("deferred", 0))
                       for r, d in sorted(mt.items())))
        out.append("")

    # Round-4 (round-3 audit 4b): steady vs moving (phase-transition)
    # split by NOISELESS ground-truth delta. The rows above mix both
    # populations; on channels whose steady baseline saturates at 1.000
    # (GC light, OW lum) the mixed contest is decided by the handful of
    # ticks the channel actually moves.
    split = cum.get("prediction_final_quarter_split", {})
    split_rows = []
    for ch, b in sorted(base_p["per_channel"].items()):
        lch = split.get(ch, {})
        n_mv = b.get("n_moving_final", 0) + lch.get("n_moving", 0)
        if n_mv == 0:
            continue
        split_rows.append("| {} | {} | {} | {} | {} | {}/{} | {}/{} |"
                          .format(
            ch,
            _fmt(lch.get("success_steady")),
            _fmt(b.get("success_steady_final_quarter")),
            _fmt(lch.get("success_moving")),
            _fmt(b.get("success_moving_final_quarter")),
            lch.get("n_steady", 0), lch.get("n_moving", 0),
            b.get("n_steady_final", 0), b.get("n_moving_final", 0)))
    if split_rows:
        out.append("### Steady vs moving (phase-transition) ticks, "
                   "final quarter (round-4 split by noiseless truth "
                   "delta)")
        out.append("")
        out.append("| channel | learner steady | persistence steady | "
                   "learner moving | persistence moving | "
                   "learner n s/m | baseline n s/m |")
        out.append("|---|---|---|---|---|---|---|")
        out.extend(split_rows)
        unj = sum(v.get("n_unjoined", 0) for v in split.values())
        if unj:
            out.append("")
            out.append("({} resolved learner channels unjoined to "
                       "truth at the emission tick; excluded from "
                       "both populations.)".format(unj))
        out.append("")
    # Round 6 (author directive 6): phase-conditioned prediction rows,
    # final quarter. Threshold-free reporting only: quantifies the
    # night-tick loss on motion channels when the context tier is
    # pooled/locked (kinds with phase-dependent dynamics show it; the
    # phase-independent kind is the control). Phase = situation-label
    # prefix at the emission tick (R6-T-2).
    ph = cum.get("prediction_final_quarter_phase_split", {})
    phases = sorted({p_ for chans in ph.get("by_channel_phase", {})
                     .values() for p_ in chans})
    if len(phases) >= 2:
        out.append("### Phase-conditioned prediction, final quarter "
                   "(round 6, directive 6)")
        out.append("")
        out.append("| channel | " + " | ".join(
            "{} success (n)".format(p_) for p_ in phases) + " |")
        out.append("|---|" + "---|" * len(phases))
        for chn, chans in sorted(ph["by_channel_phase"].items()):
            cells = []
            for p_ in phases:
                d = chans.get(p_)
                cells.append("{} ({})".format(_fmt(d["success"]), d["n"])
                             if d else "-")
            out.append("| {} | {} |".format(chn, " | ".join(cells)))
        out.append("")
        out.append("Per true kind x channel (final quarter):")
        out.append("")
        out.append("| kind | channel | " + " | ".join(
            "{} success (n)".format(p_) for p_ in phases) + " |")
        out.append("|---|---|" + "---|" * len(phases))
        for kind, kp in sorted(ph.get("by_kind_phase_channel",
                                      {}).items()):
            chan_names = sorted({c for chans in kp.values()
                                 for c in chans})
            for chn in chan_names:
                cells = []
                for p_ in phases:
                    d = kp.get(p_, {}).get(chn)
                    cells.append("{} ({})".format(_fmt(d["success"]),
                                                  d["n"]) if d else "-")
                out.append("| {} | {} | {} |".format(
                    kind, chn, " | ".join(cells)))
        out.append("")
        if ph.get("n_unjoined"):
            out.append("({} resolved channels unjoined to phase or kind "
                       "at the emission tick; excluded row-wise.)"
                       .format(ph["n_unjoined"]))
            out.append("")
    if p.get("by_rung"):
        out.append("Per rung (cumulative): " + "; ".join(
            "{} {} (n={})".format(r, _fmt(v["success"]), v["n"])
            for r, v in sorted(p["by_rung"].items())))
        out.append("")
    if base_p.get("per_kind"):
        out.append("Persistence baseline per kind: " + "; ".join(
            "{} {}".format(k, _fmt(v["success"]))
            for k, v in sorted(base_p["per_kind"].items())))
        out.append("")

    out.append("## Tracking (arch 4.3)")
    out.append("")
    out.append("- continuity accuracy {}; chain purity {}; chains {}; "
               "swaps by window {}".format(
                   _fmt(tr["continuity_accuracy"]),
                   _fmt(tr["chain_purity"]), tr["n_chains"],
                   tr["swap_count_by_window"]))
    out.append("")

    out.append("## Structure counts (cumulative)")
    out.append("")
    out.append("- " + "; ".join("{} {}".format(k, v)
                                for k, v in sorted(cum["counts"].items())))
    out.append("- quantization waivers: {}".format(
        cum["quantization_waivers"] or "none"))
    out.append("")

    out.append("## Per-window trend")
    out.append("")
    out.append("| w | ticks | new concepts | new contexts | n_concepts | "
               "n_contexts | purity | ARI | ctx rate | pred success | "
               "monitor fires | merges | mean cand | max cand |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for w in windows:
        out.append(
            "| {} | {}-{} | {} | {} | {} | {} | {} | {} | {} | {} | {} "
            "| {} | {} |".format(
                w["window"], w["tick_lo"], w["tick_hi"],
                w["concept_creation"], w["context_creation"],
                _fmt(w["n_concepts"]), _fmt(w["n_contexts"]),
                _fmt(w["matching"]["purity"]), _fmt(w["matching"]["ari"]),
                _fmt(w["context_matching"]["rate"]),
                _fmt(w["prediction"]["success"]),
                w["monitor_fired"], w["merge"],
                _fmt(w["mean_candidates_scored"]),
                _fmt(w["max_candidates_scored"])))
    out.append("")
    return "\n".join(out)


# =========================================================================
# CLI
# =========================================================================


def main(argv: Optional[list[str]] = None) -> dict:
    parser = argparse.ArgumentParser(
        description="Offline metrics for a gym-experiment run "
                    "(arch analysis.py).")
    parser.add_argument("run_dir", help="runs/<run-id> directory")
    args = parser.parse_args(argv)
    result = analyze_run(args.run_dir)
    print(os.path.join(args.run_dir, "report.md"))
    return result


if __name__ == "__main__":
    main()
