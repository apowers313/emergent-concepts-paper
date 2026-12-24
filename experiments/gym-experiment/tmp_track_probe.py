"""Integration probe: is track continuation discriminative?

Harness-side diagnostic (imports gyms; NOT learner-side). Runs the real
learner over a gym, and at each tick asks: for each token, among the
"track" interpretations, does the track whose ground-truth object_id
matches the token carry the highest w_id / the highest total weight?

Usage: python3 tmp_track_probe.py [gym] [ticks]
"""
from __future__ import annotations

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

    chain_obj: dict[int, str] = {}   # chain_id -> last bound object_id
    n_probe = 0
    n_wid_best = 0
    n_total_best = 0
    n_has_correct = 0
    wid_correct = []
    wid_wrong = []

    for _ in range(ticks):
        lscene, truth_toks = strip_and_shuffle(scene, rng)
        idx_to_obj = {t.idx: t.object_id for t in truth_toks}

        live = list(learner.tracks)
        weights = [learner.background.token_weights(
            {f for f, (p, _v) in tok.features.items() if p})
            for tok in lscene.tokens]
        for idx, tok in enumerate(lscene.tokens):
            interps, _ = learner.matcher.interpretations(
                tok, weights[idx], live, [], [], lscene.relations,
                lscene.valence)
            tracks = [i for i in interps if i.kind == "track"]
            if not tracks:
                continue
            oid = idx_to_obj.get(idx)
            correct = [i for i in tracks
                       if chain_obj.get(i.track_id) == oid]
            if not correct:
                continue
            n_has_correct += 1
            n_probe += 1
            best_wid = max(tracks, key=lambda i: i.components.get("w_id", 0.0))
            best_tot = max(tracks, key=lambda i: i.weight)
            if best_wid in correct:
                n_wid_best += 1
            if best_tot in correct:
                n_total_best += 1
            for i in tracks:
                (wid_correct if i in correct else wid_wrong).append(
                    i.components.get("w_id", 0.0))

        out = learner.tick(lscene)
        for tok_idx, chain_id, _cid in out.assignments:
            if tok_idx in idx_to_obj:
                chain_obj[chain_id] = idx_to_obj[tok_idx]
        scene = gym.step(out.action)

    print("gym=%s ticks=%d" % (gym_name, ticks))
    print("probes with a correct-track option: %d" % n_has_correct)
    if n_probe:
        print("w_id argmax picks correct track:   %.3f" % (n_wid_best / n_probe))
        print("total argmax picks correct track:  %.3f" % (n_total_best / n_probe))
    if wid_correct:
        print("mean w_id correct: %+.3f  (n=%d)"
              % (sum(wid_correct) / len(wid_correct), len(wid_correct)))
    if wid_wrong:
        print("mean w_id wrong:   %+.3f  (n=%d)"
              % (sum(wid_wrong) / len(wid_wrong), len(wid_wrong)))


if __name__ == "__main__":
    main()
