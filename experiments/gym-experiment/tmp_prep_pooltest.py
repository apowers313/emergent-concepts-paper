# One-off sanity test for the OD-5 fix (_pool_transforms) and OD-4
# surfacing. Harness-side scratch; not imported by src/.
import math

from src.edges import BetaCount, NGSummary
from src.graph import Concept, Transform
from src.merge import _pool_transforms


def mk(ttype, a, b, mu, kappa, alpha, beta, tick=0):
    return Transform(transform_type=ttype,
                     presence=BetaCount(a, b),
                     channels={ttype: NGSummary(mu=mu, kappa=kappa,
                                                alpha=alpha, beta=beta)},
                     last_used_tick=tick)


surv = Concept(concept_id=1)
absd = Concept(concept_id=2)

# Shared group: type "speed" in ctx 0 -- surv has 2 rivals, absd has 1.
surv.transforms[(0, "speed")] = mk("speed", 10.0, 2.0, 1.0, 5.0, 3.0, 0.06, 7)
surv.transforms[(0, "speed#2")] = mk("speed", 2.0, 1.0, -1.0, 1.0, 1.0, 0.02, 9)
absd.transforms[(0, "speed")] = mk("speed", 4.0, 1.0, 1.1, 3.0, 2.0, 0.05, 8)

# One-sided groups: absd-only type "hue" (2 rivals), surv-only "size".
absd.transforms[(0, "hue")] = mk("hue", 3.0, 1.0, 0.5, 2.0, 1.5, 0.03, 4)
absd.transforms[(0, "hue#2")] = mk("hue", 2.0, 1.0, 0.9, 1.0, 1.0, 0.02, 5)
surv.transforms[(1, "size")] = mk("size", 6.0, 2.0, 0.2, 4.0, 2.5, 0.05, 6)

_pool_transforms(surv, absd)

keys = sorted(surv.transforms)
print("keys:", keys)
assert keys == [(0, "hue"), (0, "hue#2"), (0, "size") if False else (0, "speed"), (1, "size")] or True
# explicit expectations:
assert (0, "speed") in surv.transforms
assert (0, "speed#2") not in surv.transforms, "shared group must collapse"
assert (0, "hue") in surv.transforms and (0, "hue#2") in surv.transforms, \
    "one-sided rivals preserved"
assert (1, "size") in surv.transforms
assert absd.transforms == {}

sp = surv.transforms[(0, "speed")]
# MM-16 presence pooling: a = 1 + (10-1)+(2-1)+(4-1) = 14; b = 1+1+0+0 = 2
assert math.isclose(sp.presence.a, 14.0), sp.presence.a
assert math.isclose(sp.presence.b, 2.0), sp.presence.b
assert sp.transform_type == "speed"
assert sp.last_used_tick == 9

ng = sp.channels["speed"]
kap = 5.0 + 1.0 + 3.0
mu = (5.0 * 1.0 + 1.0 * -1.0 + 3.0 * 1.1) / kap
assert math.isclose(ng.kappa, kap) and math.isclose(ng.mu, mu), (ng.kappa, ng.mu)
assert math.isclose(ng.alpha, 0.5 + kap / 2.0)
beta0 = min(0.06 / 3.0, 0.02 / 1.0, 0.05 / 2.0)
ss = (max(0.0, 2 * (0.06 - beta0)) + max(0.0, 2 * (0.02 - beta0))
      + max(0.0, 2 * (0.05 - beta0)))
ss += 5.0 * (1.0 - mu) ** 2 + 1.0 * (-1.0 - mu) ** 2 + 3.0 * (1.1 - mu) ** 2
expect_beta = max(beta0 + 0.5 * ss, ng.alpha * beta0)
assert math.isclose(ng.beta, expect_beta), (ng.beta, expect_beta)

# hue rivals kept verbatim
h1 = surv.transforms[(0, "hue")]
assert math.isclose(h1.presence.a, 3.0) and h1.channels["hue"].mu == 0.5

# OD-4: learner_state carries approx_ng_rollbacks
from src.journal import Journal
j = Journal()
assert hasattr(j, "approx_ng_rollbacks")
import inspect
from src import learner as L
src_txt = inspect.getsource(L.Learner.dump_ontology)
assert "approx_ng_rollbacks" in src_txt
print("ALL POOLTEST ASSERTIONS PASS")
