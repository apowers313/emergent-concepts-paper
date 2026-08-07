"""SCR-MOD-1 worked example (SCREEN-1 PREP-1(a) documentation probe).

Before/after table for the three-way comparison's placement scoring at
FOUNDING GRAIN (n = 1 record per side) and at MATURITY (n = 100 records
per side), on the AMD 2.3 worked constants (R_f/sigma_f = 50, p_new =
0.05 so price = log 20 ~ 3.0 nats, neutral valence).

BEFORE = the DECISION-2 uniform (1/2, 1/2) placement prior:
    s_part_ml = sum_c [logsumexp(ml_pool(c), ml_sep(c)) - log 2]
AFTER  = SCR-MOD-1 pricing-consistent placement prior:
    (override : shared) prior odds = e^-price : 1
    s_part_ml = sum_c logsumexp(ml_pool(c) + log w_s,
                                ml_sep(c) + log w_o)

The exhibit pair shares ONE channel exactly (f:hue, identical constant
0.50 both sides) and disagrees violently on THREE (f:size 1.0 vs 3.0 at
sigma 0.1; f:hair 0.2 vs 0.8 at sigma 0.1; f:curl 0.1 vs 0.9 at sigma
0.057). Run from the experiment root:
    PYTHONHASHSEED=0 python3 tmp/scr-mod1-worked-example.py
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))

from src import merge as mg          # noqa: E402
from src import edges as ed          # noqa: E402
from src.graph import Concept, InstanceRecord, Ontology  # noqa: E402


class BG:
    """The merge self-test's background stub (worked constants)."""

    def __init__(self, sigmas):
        self._s = dict(sigmas)

    def sigma_f(self, f):
        if f not in self._s:
            raise KeyError(f)
        return self._s[f]

    def log_p0(self, f):
        return -math.log(50.0 * self.sigma_f(f))

    def log_p0_delta(self, f):
        return -math.log(100.0 * self.sigma_f(f))

    def q_f(self, f):
        return 0.5


BGX = BG({"hue": 0.1, "size": 0.1, "hair": 0.1,
          "curl": 0.08 / math.sqrt(2.0)})


def rec(t, ch, fe):
    return InstanceRecord(tick=t, chain_id=ch,
                          features={k: (True, v) for k, v in fe.items()})


def mk(ont, recs, edges_on):
    c = Concept(concept_id=ont.new_concept_id())
    ont.concepts[c.concept_id] = c
    c.instances = list(recs)
    for ft, vals in edges_on.items():
        c.feature_edges[ft] = ed.ValueEdge(
            presence=ed.BetaCount(1.0 + len(recs), 1.0),
            ng=mg.sequential_floored_replay(vals, BGX.sigma_f(ft)),
            w_e=0.8)
    return c


def verdict_of(scores):
    """The bare argmax (eta dead zones are zero on a fresh pair)."""
    return max(scores, key=lambda k: scores[k])


def table(n):
    ont = Ontology()
    ont.concept_ledger._n_raw = 38.0   # p_new = 0.05 exactly
    ont.concept_ledger._n1_raw = 1.0
    ra = [rec(i, 1, {"hue": 0.50, "size": 1.00, "hair": 0.20,
                     "curl": 0.10}) for i in range(n)]
    rb = [rec(500 + i, 2, {"hue": 0.50, "size": 3.00, "hair": 0.80,
                           "curl": 0.90}) for i in range(n)]
    a = mk(ont, ra, {"hue": [0.5], "size": [1.0], "hair": [0.2],
                     "curl": [0.1]})
    b = mk(ont, rb, {"hue": [0.5], "size": [3.0], "hair": [0.8],
                     "curl": [0.9]})
    st = mg.PairComparisonState(a_id=a.concept_id, b_id=b.concept_id)
    res = mg.three_way_comparison(a.concept_id, b.concept_id, ont, BGX,
                                  st, 0.0, 1.0)
    lw_s, lw_o = mg._placement_log_weights(res.price)
    print("n = %d records/side   price = %.3f   log w_shared = %.3f"
          "   log w_override = %.3f" % (n, res.price, lw_s, lw_o))
    print("  %-8s %10s %10s %9s | %16s %16s"
          % ("channel", "ml_sep", "ml_pool", "gain",
             "part-sep BEFORE", "part-sep AFTER"))
    old_ml = 0.0
    for cm in res.channels:
        contrib_old = (mg._log2sumexp(cm.ml_pool, cm.ml_sep)
                       - math.log(2.0) - cm.ml_sep)
        contrib_new = (mg._log2sumexp(cm.ml_pool + lw_s,
                                      cm.ml_sep + lw_o) - cm.ml_sep)
        old_ml += mg._log2sumexp(cm.ml_pool, cm.ml_sep) - math.log(2.0)
        print("  %-8s %10.2f %10.2f %9.2f | %16.2f %16.2f"
              % (cm.channel, cm.ml_sep, cm.ml_pool,
                 cm.ml_pool - cm.ml_sep, contrib_old, contrib_new))
    s_part_old = old_ml - res.price
    v_old = verdict_of({"sep": res.s_sep, "pool": res.s_pool,
                        "part": s_part_old})
    v_new = verdict_of({"sep": res.s_sep, "pool": res.s_pool,
                        "part": res.s_part})
    print("  totals: s_sep = %.2f  s_pool = %.2f" % (res.s_sep,
                                                     res.s_pool))
    print("  BEFORE: s_part = %.2f  (part - sep = %+.2f)  verdict = %s"
          % (s_part_old, s_part_old - res.s_sep, v_old))
    print("  AFTER : s_part = %.2f  (part - sep = %+.2f)  verdict = %s"
          % (res.s_part, res.s_part - res.s_sep, v_new))
    print()
    return v_old, v_new


print("SCR-MOD-1 worked example: 1 exactly-shared channel vs 3"
      " violently divergent channels")
print("=" * 74)
vo1, vn1 = table(1)
vo100, vn100 = table(100)
print("READING")
print("-------")
print("At founding grain the placement prior barely matters: neither")
print("form makes H_part competitive (one observation per side cannot")
print("fund a parent), and the pool/sep corner is untouched by the")
print("fix (S_sep and S_pool are unchanged by construction).")
print()
print("At maturity (n=100) the shared channel's pooling gain has grown")
print("to ~9.7 nats and keeps growing ~ (1/2) log n, while under the")
print("uniform prior each divergent channel costs a FLAT 0.69 nats:")
print("BEFORE the fix H_part wins (%s) and a parent is founded over a"
      % vo100)
print("pair that disagrees on 3 of its 4 channels -- the final-report")
print("3.5 fabrication shape. AFTER the fix each override escape is")
print("priced as the child-unique structure it retains (~price = 3.0")
print("nats/channel), the three escapes cost ~9.1 nats + the parent's")
print("own 3.0, and the verdict stays %s. A pair whose SHARED gain"
      % vn100)
print("funds its overrides' structural price (a genuine kind: many")
print("shared channels, few overrides) still founds exactly as the")
print("guard case (merge self-test 4) shows: part verdict retained.")
