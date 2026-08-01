"""Round-2 probe (A-1 residual): live OW run capturing, for every
novelty_won token, how many features the VIEW carried, and for every
committed match, the same count -- to test whether redundant spawns are
feature-poor (occluded) views losing to the scale-honesty bar.

Usage: PYTHONPATH=. python3 tmp_audit2_owspawnview.py [ticks]
"""
from __future__ import annotations

import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.interfaces import LearnerConfig
from src.learner import Learner


def n_present(tok) -> int:
    feats = tok.features
    if isinstance(feats, dict):
        return sum(1 for v in feats.values() if v is not None)
    return len(feats)


def main() -> None:
    ticks = int(sys.argv[1]) if len(sys.argv) > 1 else 2500
    gym = build_gym("objectworld", ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(1)
    scene = gym.reset(1)

    spawn_nfeat = {"redundant": [], "new": []}
    match_nfeat = []
    seen = set()
    for i in range(ticks):
        lscene, truth = strip_and_shuffle(scene, rng)
        toks = dict(enumerate(lscene.tokens))
        out = learner.tick(lscene)
        idx_obj = {t.idx: t.object_id for t in truth}
        for ev in out.events:
            nm = type(ev).__name__
            if nm == "NoveltyWon":
                oid = idx_obj.get(ev.token_idx)
                tok = toks.get(ev.token_idx)
                if tok is None:
                    continue
                cls = "redundant" if oid in seen else "new"
                spawn_nfeat[cls].append(n_present(tok))
                if oid is not None:
                    seen.add(oid)
            elif nm == "MatchCommitted":
                oid = idx_obj.get(ev.token_idx)
                if oid is not None:
                    seen.add(oid)
                tok = toks.get(ev.token_idx)
                if tok is not None and len(match_nfeat) < 200000:
                    match_nfeat.append(n_present(tok))
        scene = gym.step(out.action)

    print("ticks %d" % ticks)
    for cls in ("new", "redundant"):
        rows = sorted(spawn_nfeat[cls])
        if rows:
            print("spawn views [%s]: n %5d  median %d  p10 %d  p90 %d  mean %.2f"
                  % (cls, len(rows), rows[len(rows)//2], rows[len(rows)//10],
                     rows[9*len(rows)//10], statistics.mean(rows)))
            print("  histogram: %s" % dict(sorted(Counter(rows).items())))
    rows = sorted(match_nfeat)
    print("matched views:      n %5d  median %d  p10 %d  p90 %d  mean %.2f"
          % (len(rows), rows[len(rows)//2], rows[len(rows)//10],
             rows[9*len(rows)//10], statistics.mean(rows)))


if __name__ == "__main__":
    main()
