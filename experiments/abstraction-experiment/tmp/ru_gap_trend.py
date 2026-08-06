"""Gap trend for the blip pair (1,3) under decayed perf records."""
import sys
sys.path.insert(0, ".")
from src.harness import build_gym, strip_and_shuffle
from src.interfaces import LearnerConfig
from src.learner import Learner
import src.merge as merge
import numpy as np

TICKS = 1500
gym = build_gym("supplyproven", TICKS)
cfg = LearnerConfig(routes="abcde", consolidation="runnerup")
ln = Learner(gym.extractor_registry(), gym.relation_registry(), cfg)

orig = merge.three_way_prequential
def traced(a_id, b_id, tier, klass, marginals, ledger, state, valence, v0):
    res = orig(a_id, b_id, tier, klass, marginals, ledger, state,
               valence, v0)
    if {a_id, b_id} == {1, 3} and ln._tick_no % 100 < 2:
        print(ln._tick_no, res.verdict,
              "sep=%.2f pool=%.2f part=%.2f price=%.2f gap=%.2f"
              % (res.s_sep, res.s_pool, res.s_part, res.price,
                 res.s_sep - res.s_pool))
    return res
merge.three_way_prequential = traced
ln._merge.three_way_prequential = traced

rng = np.random.default_rng(1)
scene = gym.reset(1)
for t in range(TICKS):
    ls, _ = strip_and_shuffle(scene, rng)
    out = ln.tick(ls)
    scene = gym.step(out.action)
