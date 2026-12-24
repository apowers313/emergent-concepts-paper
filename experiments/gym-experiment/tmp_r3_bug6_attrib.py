"""Round-3 BUG-6 attribution probe: which score term drives wrong-kind
absorption after prior localization? Instrumented in-process OW run
(pattern of tmp_audit2_owspawnview.py): captures every token's full
interpretation list (with components) by wrapping Matcher.interpretations,
then classifies committed matches by end-of-run concept kind labels.

Usage: PYTHONPATH=. python3 tmp_r3_bug6_attrib.py [ticks] [seed]
ASCII only.
"""
from __future__ import annotations

import statistics
import sys
from collections import Counter, defaultdict

import numpy as np

from src.harness import build_gym
from src.gym_api import strip_and_shuffle
from src.interfaces import LearnerConfig
from src.learner import Learner


def n_present(tok) -> int:
    return sum(1 for (p, _v) in tok.features.values() if p)


def main() -> None:
    ticks = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    gym = build_gym("objectworld", ticks)
    learner = Learner(gym.extractor_registry(), gym.relation_registry(),
                      LearnerConfig())
    rng = np.random.default_rng(seed)
    scene = gym.reset(seed)

    # wrap the matcher to capture per-call interpretation lists
    real_interp = learner.matcher.interpretations
    captured = []  # one entry per call this tick, in token order

    def wrapped(*a, **kw):
        interps, n = real_interp(*a, **kw)
        captured.append(interps)
        return interps, n

    learner.matcher.interpretations = wrapped

    commits = []  # (tick, token_idx, kind, oid, concept_id, interp_kind,
                  #  n_feat, winner_interp, all_interps)
    for i in range(ticks):
        lscene, truth = strip_and_shuffle(scene, rng)
        captured.clear()
        toks = dict(enumerate(lscene.tokens))
        out = learner.tick(lscene)
        idx_obj = {t.idx: t.object_id for t in truth}
        idx_kind = {t.idx: t.kind for t in truth}
        percall = list(captured)
        for ev in out.events:
            if type(ev).__name__ == "MatchCommitted":
                ti = ev.token_idx
                interps = percall[ti] if ti < len(percall) else []
                win = None
                for it in interps:
                    rid = learner.ontology.resolve(it.concept_id) \
                        if it.concept_id is not None else None
                    if rid == ev.concept_id and it.weight == ev.score:
                        win = it
                        break
                if win is None:
                    for it in interps:
                        rid = learner.ontology.resolve(it.concept_id) \
                            if it.concept_id is not None else None
                        if rid == ev.concept_id:
                            win = it
                            break
                commits.append((ev.tick, ti, idx_kind.get(ti),
                                idx_obj.get(ti), ev.concept_id,
                                win.kind if win else "?",
                                n_present(toks[ti]) if ti in toks else -1,
                                win, interps))
        scene = gym.step(out.action)

    # end-of-run concept kind labels (majority over commits)
    ck = defaultdict(Counter)
    for (_t, _ti, kind, _o, cid, _ik, _nf, _w, _al) in commits:
        if kind is not None:
            ck[cid][kind] += 1
    label = {cid: cnt.most_common(1)[0][0] for cid, cnt in ck.items()}

    resolve = learner.ontology.resolve
    wrong = [c for c in commits if c[2] is not None
             and label.get(c[4]) != c[2]]
    right = [c for c in commits if c[2] is not None
             and label.get(c[4]) == c[2]]
    print("ticks %d seed %d: commits %d, wrong-kind %d (%.1f%%)"
          % (ticks, seed, len(commits), len(wrong),
             100.0 * len(wrong) / max(1, len(commits))))

    for name, rows in (("wrong", wrong), ("right", right)):
        nf = sorted(r[6] for r in rows)
        ik = Counter(r[5] for r in rows)
        if nf:
            print("%s: n_feat median %d p90 %d mean %.2f | interp kinds %s"
                  % (name, nf[len(nf) // 2], nf[9 * len(nf) // 10],
                     statistics.mean(nf), dict(ik)))

    # first WRONG binding per object: the absorption event
    first_binding = {}
    for c in sorted(commits, key=lambda c: c[0]):
        if c[3] is not None and c[3] not in first_binding:
            first_binding[c[3]] = c
    fw = [c for c in first_binding.values()
          if c[2] is not None and label.get(c[4]) != c[2]]
    print("objects whose FIRST binding was wrong-kind: %d of %d"
          % (len(fw), len(first_binding)))

    # attribution on wrong-kind FRESH-CONCEPT commits: winner components
    # vs best same-kind candidate vs novelty
    diffs = defaultdict(list)
    n_nocand = 0
    examples = 0
    for (t, ti, kind, oid, cid, ikind, nfeat, win, interps) in wrong:
        if win is None or win.kind != "concept":
            continue
        best_same = None
        nov_w = None
        for it in interps:
            if it.kind == "novelty":
                nov_w = it.weight
            elif it.kind == "concept" and it.concept_id is not None:
                if label.get(it.concept_id) == kind:
                    if best_same is None or it.weight > best_same.weight:
                        best_same = it
        if best_same is None:
            n_nocand += 1
            continue
        for term in ("prior", "priming", "llr", "count", "relations"):
            diffs[term].append(win.components.get(term, 0.0)
                               - best_same.components.get(term, 0.0))
        diffs["total"].append(win.weight - best_same.weight)
        if nov_w is not None:
            diffs["win_minus_novelty"].append(win.weight - nov_w)
        if examples < 5:
            examples += 1
            print("EX tick %d kind %s nfeat %d win c%d(%s) %.2f "
                  "[pri %.2f prm %.2f llr %.2f cnt %.2f rel %.2f] "
                  "best-same c%d %.2f [pri %.2f prm %.2f llr %.2f "
                  "cnt %.2f rel %.2f] nov %.2f"
                  % (t, kind, nfeat, cid, label.get(cid), win.weight,
                     win.components.get("prior", 0.0),
                     win.components.get("priming", 0.0),
                     win.components.get("llr", 0.0),
                     win.components.get("count", 0.0),
                     win.components.get("relations", 0.0),
                     best_same.concept_id, best_same.weight,
                     best_same.components.get("prior", 0.0),
                     best_same.components.get("priming", 0.0),
                     best_same.components.get("llr", 0.0),
                     best_same.components.get("count", 0.0),
                     best_same.components.get("relations", 0.0),
                     nov_w if nov_w is not None else float("nan")))
    print("wrong-kind fresh commits with a same-kind candidate: %d "
          "(no candidate existed: %d)" % (len(diffs.get("total", [])),
                                          n_nocand))
    for term in ("prior", "priming", "llr", "count", "relations", "total",
                 "win_minus_novelty"):
        rows = sorted(diffs.get(term, []))
        if rows:
            print("  %-18s median %+7.2f  p10 %+7.2f  p90 %+7.2f"
                  % (term, rows[len(rows) // 2], rows[len(rows) // 10],
                     rows[9 * len(rows) // 10]))


if __name__ == "__main__":
    main()
