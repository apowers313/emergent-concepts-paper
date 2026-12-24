"""Integration probe 2: where does track continuity actually go wrong?

Harness-side diagnostic. Wraps SceneLayer.close_snapshot so every tick's
verdicts are observed with ground truth attached.

Usage: python3 tmp_track_probe2.py [gym] [ticks]
"""
from __future__ import annotations

import collections
import sys

import numpy as np

from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.interfaces import LearnerConfig
from src.learner import Learner


def main() -> None:
    gym_name = sys.argv[1] if len(sys.argv) > 1 else "gridcreatures"
    ticks = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    gym = build_gym(gym_name, ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(1)
    scene = gym.reset(1)

    chain_obj: dict[int, str] = {}
    kinds = collections.Counter()
    outcome = collections.Counter()
    real_close = learner.scene_layer.close_snapshot
    state = {"idx_to_obj": {}}

    def wrapped(tracks):
        verdicts = real_close(tracks)
        i2o = state["idx_to_obj"]
        for v in verdicts:
            k = v.interpretation.kind
            kinds[k] += 1
            oid = i2o.get(v.token_idx)
            if k == "track":
                prev = chain_obj.get(v.interpretation.track_id)
                if prev is None:
                    outcome["track-no-prev"] += 1
                elif prev == oid:
                    outcome["track-correct"] += 1
                else:
                    outcome["track-wrong"] += 1
                    # was a correct option available at all?
                    if any(cid for cid, o in chain_obj.items() if o == oid):
                        outcome["  (correct option existed)"] += 1
        return verdicts

    learner.scene_layer.close_snapshot = wrapped

    live_obj_hist = []
    for _ in range(ticks):
        lscene, truth_toks = strip_and_shuffle(scene, rng)
        state["idx_to_obj"] = {t.idx: t.object_id for t in truth_toks}
        out = learner.tick(lscene)
        live_obj_hist.append(len(learner.tracks))
        # chain_obj must be updated AFTER the verdicts were scored
        for tok_idx, chain_id, _cid in out.assignments:
            if tok_idx in state["idx_to_obj"]:
                chain_obj[chain_id] = state["idx_to_obj"][tok_idx]
        scene = gym.step(out.action)

    print("gym=%s ticks=%d" % (gym_name, ticks))
    print("verdict kinds:", dict(kinds))
    for k, v in sorted(outcome.items()):
        print("  %-28s %d" % (k, v))
    print("mean live tracks: %.2f" % (sum(live_obj_hist) / len(live_obj_hist)))


if __name__ == "__main__":
    main()
