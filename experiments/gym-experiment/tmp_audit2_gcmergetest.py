"""Round-2 probe (A-3): instrumented GridCreatures run recording EVERY
merge test (near-spawn and episode-commit confusion), with pair
identities, Lambda, theta_m, eta used, verdict, and the pair's true-kind
composition. Also counts confusion pairs recorded per episode.

Usage: PYTHONPATH=. python3 tmp_audit2_gcmergetest.py [ticks] [gym]
"""
from __future__ import annotations

import math
import sys
from collections import Counter

import numpy as np

from src import merge as merge_mod
from src.gym_api import strip_and_shuffle
from src.harness import build_gym
from src.interfaces import LearnerConfig
from src.learner import Learner


def main() -> None:
    ticks = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    gym_name = sys.argv[2] if len(sys.argv) > 2 else "gridcreatures"
    gym = build_gym(gym_name, ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(1)
    scene = gym.reset(1)

    # ---- instrumentation ----------------------------------------------
    pending_pair = []          # set by lambda_split_vs_pooled
    tests = []                 # (tick, a_id, b_id, lam, theta, eta, verdict)
    real_lam = merge_mod.lambda_split_vs_pooled
    real_verdict = merge_mod.merge_verdict
    tick_now = [0]

    def lam_probe(a, b, background):
        pending_pair.append((a.concept_id, b.concept_id))
        return real_lam(a, b, background)

    def verdict_probe(lam, p_new, valence, v0, eta):
        v = real_verdict(lam, p_new, valence, v0, eta)
        theta = math.log(1.0 / p_new) - math.log(1.0 + abs(valence) / v0)
        pair = pending_pair.pop() if pending_pair else (None, None)
        tests.append((tick_now[0], pair[0], pair[1], lam, theta, eta, v))
        return v

    merge_mod.lambda_split_vs_pooled = lam_probe
    merge_mod.merge_verdict = verdict_probe

    confusion_sizes = []
    real_commit = learner._commit_episode

    def commit_probe(t, valence, events):
        confusion_sizes.append(len(learner._confusions))
        return real_commit(t, valence, events)

    learner._commit_episode = commit_probe

    # concept -> kind at spawn/binding (majority over matched tokens)
    concept_kind_votes = {}

    for i in range(ticks):
        tick_now[0] = i + 1
        lscene, truth = strip_and_shuffle(scene, rng)
        out = learner.tick(lscene)
        idx_kind = {tk.idx: tk.kind for tk in truth}
        for ev in out.events:
            nm = type(ev).__name__
            if nm == "MatchCommitted":
                k = idx_kind.get(ev.token_idx)
                if k is not None:
                    cid = learner.ontology.resolve(ev.concept_id)
                    concept_kind_votes.setdefault(cid, Counter())[k] += 1
            elif nm == "NoveltyWon":
                k = idx_kind.get(ev.token_idx)
                if k is not None:
                    concept_kind_votes.setdefault(
                        ev.new_concept_id, Counter())[k] += 1
        scene = gym.step(out.action)

    def kind_of(cid):
        if cid is None:
            return "?"
        cid = learner.ontology.resolve(cid)
        votes = concept_kind_votes.get(cid)
        return votes.most_common(1)[0][0] if votes else "?"

    print("gym %s ticks %d" % (gym_name, ticks))
    print("merge tests total: %d" % len(tests))
    print("episode commits: %d  confusion pairs per commit: %s ... "
          "(sum %d, max %d)"
          % (len(confusion_sizes), confusion_sizes[:10],
             sum(confusion_sizes), max(confusion_sizes or [0])))
    n_merge = sum(1 for t in tests if t[6].upper() == "MERGE")
    print("verdict MERGE: %d" % n_merge)
    supp = [t for t in tests if t[3] < t[4] and not t[3] < t[4] - t[5]]
    print("merge-eligible before eta (Lambda < theta_m): %d; "
          "suppressed by eta: %d"
          % (sum(1 for t in tests if t[3] < t[4]), len(supp)))
    same_kind_tests = [t for t in tests if kind_of(t[1]) == kind_of(t[2])]
    print("tests on same-kind pairs: %d; of those MERGE: %d"
          % (len(same_kind_tests),
             sum(1 for t in same_kind_tests if t[6].upper() == "MERGE")))
    print("\nper-test detail (tick, kinds, Lambda, theta_m, eta, verdict):")
    for t, a, b, lam, th, eta, v in tests[:80]:
        print("  t%5d  %-10s %-10s  Lam %9.2f  th %6.3f  eta %8.2f  %s"
              % (t, kind_of(a), kind_of(b), lam, th, eta, v))
    if len(tests) > 80:
        print("  ... (%d more)" % (len(tests) - 80))

    # distribution of Lambda on same-kind non-merged tests
    sk = [t[3] for t in same_kind_tests if t[6].upper() != "MERGE"]
    if sk:
        sk.sort()
        print("\nsame-kind NON-merged Lambda: n %d min %.1f p25 %.1f "
              "median %.1f p75 %.1f max %.1f"
              % (len(sk), sk[0], sk[len(sk)//4], sk[len(sk)//2],
                 sk[3*len(sk)//4], sk[-1]))
    # final concept-per-kind census
    live = [cid for cid in learner.ontology.concepts
            if not getattr(learner.ontology.concepts[cid], "alias_of", None)]
    census = Counter(kind_of(c) for c in live)
    print("\nlive concepts per kind: %s (total %d)" %
          (dict(census.most_common()), len(live)))


if __name__ == "__main__":
    main()
