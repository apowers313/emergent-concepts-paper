"""Round-5 probe: per-family decomposition of every context-merge-test
Lambda in a deterministic GC replay (monkey-patch around
merge.lambda_context_split_vs_pooled; learner untouched). Usage:
    python3 tmp_r5_lamdecomp_probe.py <seed> <ticks>
ASCII only."""

import os
import sys

# Pre-pin the hash seed so harness._pin_hash_seed does NOT re-exec the
# interpreter (which would discard the monkey-patch below).
from src.harness import PINNED_HASH_SEED  # noqa: E402
if os.environ.get("PYTHONHASHSEED") != PINNED_HASH_SEED:
    os.environ["PYTHONHASHSEED"] = PINNED_HASH_SEED
    os.execv(sys.executable, [sys.executable] + sys.argv)

from src import merge as mg


def decompose(ontology, ka, kb, background, snap_a, snap_b):
    sa = mg._resolve_snapshot(ontology, snap_a)
    sb = mg._resolve_snapshot(ontology, snap_b)
    fam = {"ladder": [0.0, 0], "relation": [0.0, 0], "scene": {},
           "scene_delta": [0.0, 0], "transform": [0.0, 0]}

    def then_of(snap, section, key):
        return None if snap is None else snap[section].get(key)

    for cid in sorted(set(ka.member_ladders) & set(kb.member_ladders)):
        la, lb = ka.member_ladders[cid], kb.member_ladders[cid]
        ta_l = then_of(sa, "ladders", cid) or []
        tb_l = then_of(sb, "ladders", cid) or []
        for j in range(min(len(la), len(lb))):
            fa = mg._fresh_beta(la[j], ta_l[j] if sa is not None
                                and j < len(ta_l) else None)
            fb = mg._fresh_beta(lb[j], tb_l[j] if sb is not None
                                and j < len(tb_l) else None)
            if fa is None or fb is None:
                continue
            fam["ladder"][0] += mg._lambda_beta_counts(fa, fb)
            fam["ladder"][1] += 1
    for key in sorted(set(ka.relation_edges) & set(kb.relation_edges)):
        rtype = key[2]
        try:
            sigma = background.sigma_f(rtype)
            lp0 = background.log_p0(rtype)
        except KeyError:
            continue
        lam_c, scored = mg._lambda_value_edge_fresh(
            ka.relation_edges[key], kb.relation_edges[key],
            then_of(sa, "relation", key), then_of(sb, "relation", key),
            sigma * sigma, lp0)
        if scored:
            fam["relation"][0] += lam_c
            fam["relation"][1] += 1
    for ftype in sorted(set(ka.scene_edges) & set(kb.scene_edges)):
        try:
            sigma = background.sigma_f(ftype)
            lp0 = background.log_p0(ftype)
        except KeyError:
            continue
        lam_c, scored = mg._lambda_value_edge_fresh(
            ka.scene_edges[ftype], kb.scene_edges[ftype],
            then_of(sa, "scene", ftype), then_of(sb, "scene", ftype),
            sigma * sigma, lp0)
        if scored:
            fam["scene"][ftype] = round(lam_c, 2)
    for ftype in sorted(set(ka.scene_delta_edges)
                        & set(kb.scene_delta_edges)):
        try:
            sigma = background.sigma_f(ftype)
            lp0 = background.log_p0_delta(ftype)
        except KeyError:
            continue
        lam_c, scored = mg._lambda_value_edge_fresh(
            ka.scene_delta_edges[ftype], kb.scene_delta_edges[ftype],
            then_of(sa, "scene_delta", ftype),
            then_of(sb, "scene_delta", ftype),
            2.0 * sigma * sigma, lp0)
        if scored:
            fam["scene_delta"][0] += lam_c
            fam["scene_delta"][1] += 1
    return fam


_orig = mg.lambda_context_split_vs_pooled
_onto_holder = {}


def wrapped(ontology, ka, kb, background, snap_a=None, snap_b=None):
    lam = _orig(ontology, ka, kb, background, snap_a, snap_b)
    fam = decompose(ontology, ka, kb, background, snap_a, snap_b)
    reg = "REG" if (snap_a is not None or snap_b is not None) else "std"
    print("LAMDECOMP pair=(%d,%d) %s lam=%s prov=(%s@%s, %s@%s)" % (
        ka.context_id, kb.context_id, reg,
        "None" if lam is None else "%.2f" % lam,
        ka.provenance, ka.provenance_tick,
        kb.provenance, kb.provenance_tick))
    print("   ladder %.2f (%d)  relation %.2f (%d)  scene %s  "
          "scene_delta %.2f (%d)" % (
              fam["ladder"][0], fam["ladder"][1],
              fam["relation"][0], fam["relation"][1],
              fam["scene"], fam["scene_delta"][0],
              fam["scene_delta"][1]))
    return lam


mg.lambda_context_split_vs_pooled = wrapped

from src import harness  # noqa: E402

seed = sys.argv[1] if len(sys.argv) > 1 else "1"
ticks = sys.argv[2] if len(sys.argv) > 2 else "400"
harness.main(["--gym", "gridcreatures", "--ticks", ticks, "--seed", seed,
              "--run-id", "r5-lamdecomp-gc-s%s-t%s" % (seed, ticks)])
