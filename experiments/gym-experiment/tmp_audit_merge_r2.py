"""Round-2 audit probe (BUG-1 fix validation): are merge-eligible
near-spawn tests still suppressed by eta?

Round-1 evidence (tmp_audit_merge.py, audits/audit-mechanism.md 1.1):
391 near-spawn Lambda tests on a 1200-tick OW run; 68 were merge-eligible
before eta (Lambda < theta_m, theta_m <= 1.05) and 0 after, because the
single global Hysteresis measured cross-pair Lambda dispersion (eta
median 160.6 nats). After the per-pair fix, fresh spawn/runner-up pairs
carry eta = 0, so merge-eligible tests should actually merge.

Instruments merge.merge_verdict to record every (Lambda, theta_m, eta,
p_new, verdict) with the eta ACTUALLY USED, and counts MergeEvents and
redundant spawns from the learner's event stream, joined to ground truth.

Usage: PYTHONPATH=. python3 tmp_audit_merge_r2.py [ticks] [gym]
"""
from __future__ import annotations

import math
import statistics
import sys

import numpy as np

from src import merge as merge_mod
from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.interfaces import LearnerConfig
from src.learner import Learner


def main() -> None:
    ticks = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    gym_name = sys.argv[2] if len(sys.argv) > 2 else "objectworld"
    gym = build_gym(gym_name, ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(1)
    scene = gym.reset(1)

    rows = []
    real_verdict = merge_mod.merge_verdict

    def verdict_probe(lam, p_new, valence, v0, eta):
        v = real_verdict(lam, p_new, valence, v0, eta)
        theta = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
        rows.append((lam, theta, eta, p_new, v))
        return v

    merge_mod.merge_verdict = verdict_probe

    concept_obj = {}
    obj_concept = {}
    spawn_redundant = [0, 0]  # [redundant, new-object]
    n_merges = 0
    n_spawns = 0

    for i in range(ticks):
        lscene, truth = strip_and_shuffle(scene, rng)
        out = learner.tick(lscene)
        idx2obj = {t.idx: t.object_id for t in truth}
        for ev in out.events:
            name = type(ev).__name__
            if name == "MatchCommitted":
                oid = idx2obj.get(ev.token_idx)
                if oid is not None:
                    concept_obj.setdefault(ev.concept_id, set()).add(oid)
                    obj_concept.setdefault(oid, set()).add(ev.concept_id)
            elif name == "NoveltyWon":
                n_spawns += 1
                oid = idx2obj.get(ev.token_idx)
                if oid is not None:
                    if oid in obj_concept:
                        spawn_redundant[0] += 1
                    else:
                        spawn_redundant[1] += 1
                    obj_concept.setdefault(oid, set()).add(
                        ev.new_concept_id)
            elif name == "MergeEvent":
                n_merges += 1
        scene = gym.step(out.action)

    print("gym %s  ticks %d" % (gym_name, ticks))
    print("merge tests (all merge_verdict calls): %d" % len(rows))
    if rows:
        lams = [r[0] for r in rows]
        etas = [r[2] for r in rows]
        print("Lambda:  mean %8.2f min %8.2f p10 %8.2f median %8.2f"
              % (statistics.mean(lams), min(lams),
                 sorted(lams)[len(lams) // 10], statistics.median(lams)))
        print("eta used: mean %8.3f median %8.3f max %8.3f  zero-eta %d"
              % (statistics.mean(etas), statistics.median(etas),
                 max(etas), sum(1 for e in etas if e == 0.0)))
        eligible = sum(1 for lam, th, _e, _p, _v in rows if lam < th)
        merged = sum(1 for r in rows if r[4] == "merge")
        supp = sum(1 for lam, th, e, _p, v in rows
                   if lam < th and v != "merge")
        print("merge-eligible before eta (Lambda < theta_m): %d" % eligible)
        print("verdict = merge: %d   eligible-but-suppressed-by-eta: %d"
              % (merged, supp))
    print("MergeEvents applied: %d   spawns: %d" % (n_merges, n_spawns))
    print("redundant spawns (object already conceptized): %d; "
          "new-object spawns: %d" % tuple(spawn_redundant))
    n_multi = sum(1 for s in obj_concept.values() if len(s) > 1)
    print("objects with >1 concept: %d / %d" % (n_multi, len(obj_concept)))
    live = len(learner.ontology.live_concepts())
    print("final p_new %.3f, live concepts %d (nodes incl. aliases %d)"
          % (learner.ontology.concept_ledger.p_new(), live,
             len(learner.ontology.concepts)))


if __name__ == "__main__":
    main()
