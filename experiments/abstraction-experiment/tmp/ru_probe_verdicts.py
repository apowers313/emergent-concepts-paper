"""Trace RU-VAR-1 three-way verdicts per evaluation on supplyproven."""
import sys
sys.path.insert(0, ".")
from src.harness import build_gym, strip_and_shuffle
from src.interfaces import LearnerConfig
from src.learner import Learner
import src.merge as merge
import numpy as np

TICKS = 200
gym = build_gym("supplyproven", TICKS)
cfg = LearnerConfig(routes="abcde", consolidation="runnerup")
ln = Learner(gym.extractor_registry(), gym.relation_registry(), cfg)

orig = merge.three_way_prequential
log = []
def traced(a_id, b_id, tier, klass, marginals, ledger, state, valence, v0):
    res = orig(a_id, b_id, tier, klass, marginals, ledger, state, valence, v0)
    log.append((ln._tick_no, a_id, b_id, klass, res.verdict,
                round(res.s_sep, 2), round(res.s_pool, 2),
                round(res.s_part, 2), round(res.price, 2),
                len(res.shared), len(res.override)))
    return res
merge.three_way_prequential = traced
ln._merge.three_way_prequential = traced

rng = np.random.default_rng(1)
scene = gym.reset(1)
for t in range(TICKS):
    ls, _ = strip_and_shuffle(scene, rng)
    out = ln.tick(ls)
    scene = gym.step(out.action)
for row in log[:60]:
    print(row)
print("...")
for row in log[-10:]:
    print(row)
