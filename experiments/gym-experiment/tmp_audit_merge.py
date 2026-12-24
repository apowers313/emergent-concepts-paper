"""Audit probe: why does the near-spawn merge test never absorb the
ObjectWorld redundant respawns?

Instruments merge.near_spawn_test to record (Lambda, theta_m, eta,
p_new, same-object?) for every test, joining the spawned concept's
founding token to ground truth. Also records, per spawn, whether the
runner-up concept had previously bound the SAME object_id (i.e. the
spawn is a redundant respawn of a known individual).

Usage: python3 tmp_audit_merge.py [ticks]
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
    gym = build_gym("objectworld", ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(1)
    scene = gym.reset(1)

    rows = []
    real = merge_mod.lambda_split_vs_pooled

    def lam_probe(a, b, background):
        lam = real(a, b, background)
        p_new = learner.ontology.concept_ledger.p_new()
        theta = math.log(1.0 / p_new)
        rows.append((lam, theta, p_new,
                     len(a.instances), len(b.instances)))
        return lam

    merge_mod.lambda_split_vs_pooled = lam_probe

    # concept -> set of object ids it has bound (harness-side join)
    concept_obj = {}
    spawn_redundant = [0, 0]  # [redundant (object already conceptized), new]
    obj_concept = {}

    for i in range(ticks):
        lscene, truth = strip_and_shuffle(scene, rng)
        out = learner.tick(lscene)
        # join events to truth tokens
        idx2obj = {t.idx: t.object_id for t in truth}
        for ev in out.events:
            name = type(ev).__name__
            if name == "MatchCommitted":
                oid = idx2obj.get(ev.token_idx)
                if oid is not None:
                    concept_obj.setdefault(ev.concept_id, set()).add(oid)
                    obj_concept.setdefault(oid, set()).add(ev.concept_id)
            elif name == "NoveltyWon":
                oid = idx2obj.get(ev.token_idx)
                if oid is not None:
                    if oid in obj_concept:
                        spawn_redundant[0] += 1
                    else:
                        spawn_redundant[1] += 1
                    obj_concept.setdefault(oid, set()).add(ev.new_concept_id)
        scene = gym.step(out.action)

    print(f"near-spawn lambda tests: {len(rows)}")
    if rows:
        lams = [r[0] for r in rows]
        thetas = [r[1] for r in rows]
        print(f"Lambda:  mean {statistics.mean(lams):8.2f} "
              f"min {min(lams):8.2f} p10 {sorted(lams)[len(lams)//10]:8.2f} "
              f"median {statistics.median(lams):8.2f}")
        print(f"theta_m: mean {statistics.mean(thetas):8.3f} "
              f"max {max(thetas):8.3f}")
        below = sum(1 for l, t, *_ in rows if l < t)
        print(f"tests with Lambda < theta_m (merge-eligible before eta): "
              f"{below}")
        print("sample rows (lam, theta_m, p_new, n_inst_a, n_inst_b):")
        for r in rows[:5] + rows[-5:]:
            print("  ", tuple(round(x, 3) if isinstance(x, float) else x
                              for x in r))
    # eta trajectory as the shared global Hysteresis saw it
    if len(rows) > 1:
        lams_seq = [r[0] for r in rows]
        s = 0.0
        etas = []
        for i in range(1, len(lams_seq)):
            s += abs(lams_seq[i] - lams_seq[i - 1])
            etas.append(s / i)
        print(f"global-hysteresis eta: after 10 tests {etas[9]:.1f}, "
              f"median {statistics.median(etas):.1f}, final {etas[-1]:.1f}")
        merge_after_eta = sum(
            1 for i, (l, t, *_r) in enumerate(rows)
            if i > 0 and l < t - etas[min(i - 1, len(etas) - 1)])
        print(f"tests merge-eligible AFTER the global eta band: "
              f"{merge_after_eta}")
    print(f"spawns on objects ALREADY bound to some concept (redundant): "
          f"{spawn_redundant[0]}; spawns on never-seen objects: "
          f"{spawn_redundant[1]}")
    n_multi = sum(1 for s in obj_concept.values() if len(s) > 1)
    print(f"objects with >1 concept: {n_multi} / {len(obj_concept)}")
    print(f"final p_new {learner.ontology.concept_ledger.p_new():.3f}, "
          f"n_concepts {len(learner.ontology.concepts)}")


if __name__ == "__main__":
    main()
