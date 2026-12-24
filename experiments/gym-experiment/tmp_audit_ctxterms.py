"""Audit probe: decompose the context argmax margin (OD-3).

Runs the real learner on gridcreatures (default) and, per tick, records
each term of S(K_incumbent) and S(nu_K) so the +200..+350-nat margin can
be attributed to a specific quantity in spec 4.1's equation:

  S(K) = prior + transition + sum_C w_count(k_C) + sum relation LLRs
  S(nu_K) = log p_new|prev + log(1+|v|/v0) + escape transition

Usage: python3 tmp_audit_ctxterms.py [gym] [ticks]
"""
from __future__ import annotations

import math
import statistics
import sys

import numpy as np

from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.interfaces import LearnerConfig
from src.learner import Learner
from src import contexts as ctx_mod


def main() -> None:
    gym_name = sys.argv[1] if len(sys.argv) > 1 else "gridcreatures"
    ticks = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    gym = build_gym(gym_name, ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(1)
    scene = gym.reset(1)

    cm = learner.ctx_matcher
    rows = []

    real_argmax = cm.argmax_context.__func__

    def instrumented(self, verdicts, relations, previous_context,
                     previous_action, valence):
        ledger = self.ontology.context_ledger
        p_new_global = ledger.p_new()
        if previous_context is not None:
            p_new_prev = ledger.p_new_in_context(
                self.ontology.resolve(previous_context))
        else:
            p_new_prev = p_new_global
        counts, tok2c = self._member_counts(verdicts)
        obs_rel = self._observed_relations(relations, tok2c)
        trans, escape = self._transition_terms(previous_context,
                                               previous_action)
        best = None
        for kid, node in self.ontology.contexts.items():
            if node.alias_of is not None:
                continue
            prior = self._prior(kid, p_new_prev)
            tterm = trans.get(kid, escape)
            cterm = 0.0
            n_ladders = 0
            n_present = 0
            for cid in node.member_ladders:
                n_ladders += 1
                k = counts.get(cid, 0)
                if k > 0:
                    n_present += 1
                cterm += self._w_count(node, cid, k)
            rterm = self._relation_terms(node, obs_rel, counts)
            total = prior + tterm + cterm + rterm
            if best is None or total > best[0]:
                best = (total, kid, prior, tterm, cterm, rterm,
                        n_ladders, n_present, len(obs_rel))
        s_nu = (math.log(p_new_prev)
                + math.log(1.0 + abs(valence) / self.v0) + escape)
        if best is not None:
            rows.append(best + (s_nu, len(counts)))
        return real_argmax(self, verdicts, relations, previous_context,
                           previous_action, valence)

    cm.argmax_context = instrumented.__get__(cm, type(cm))

    for i in range(ticks):
        lscene, _t = strip_and_shuffle(scene, rng)
        out = learner.tick(lscene)
        scene = gym.step(out.action)

    def seg(name, lo, hi):
        part = rows[lo:hi]
        if not part:
            return
        cols = list(zip(*part))
        print(f"{name}: n={len(part)}")
        labels = ["total", "kid", "prior", "transition", "count_ladder",
                  "relations", "n_ladders", "n_present", "n_rel_obs",
                  "s_nu", "n_member_concepts"]
        for j, lab in enumerate(labels):
            if lab == "kid":
                continue
            vals = cols[j]
            print(f"  {lab:18s} mean {statistics.mean(vals):9.2f} "
                  f"min {min(vals):9.2f} max {max(vals):9.2f}")

    n = len(rows)
    seg("first tenth", 0, n // 10)
    seg("mid", 4 * n // 10, 5 * n // 10)
    seg("last tenth", 9 * n // 10, n)


if __name__ == "__main__":
    main()
