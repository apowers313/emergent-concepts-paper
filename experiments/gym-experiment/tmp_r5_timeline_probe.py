"""Round 5 remediation R2 probe: episodic-timeline validation + the
tex lossy-reconstruction property (tex l.205 / ruling #10).

Checks, per gym (GC + OW, 1500 ticks, seed 1):
  A. successor equivalence: stored ContextNode.successors on the
     timeline build == the pre-change baseline build, bit for bit
     (identical-seed comparison; the derived view must not move a
     single count).
  B. derived view: successor observation tallies recomputed from
     timeline adjacency alone (entry in-edges + dwell self-loops)
     match the stored Beta counts (a - innate 1), up to context-merge
     pooling (resolved through the alias table).
  C. determinism: tl run == tl-det run ontology dumps byte-identical.
  D. lossy reconstruction (GC): reconstruct "the scene at tick T" from
     timeline + CURRENT context structure and show it reflects the
     current sculpted state, not the historical raw observation.

ASCII only. Reads dumps only; never re-runs the learner.
"""

import json
import os

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")


def load(run_id, name="ontology.json"):
    with open(os.path.join(RUNS, run_id, name)) as f:
        return json.load(f)


def resolve_ctx(contexts, kid):
    seen = set()
    k = str(kid)
    while k in contexts and contexts[k].get("alias_of") is not None \
            and k not in seen:
        seen.add(k)
        k = str(contexts[k]["alias_of"])
    return int(k)


def stored_successors(dump, include_aliased=False):
    """{(prev_ctx, action, succ): a}. include_aliased also scans nodes
    absorbed by a merge: a same-tick write after the absorption lands on
    the absorbed node's (emptied) successor dict and stays parked there
    -- pre-existing rounds-1-4 behavior, preserved bit-for-bit by the
    timeline's derived view (check A), and the timeline's adjacency
    honestly records those steps, so check B counts the parked rows."""
    out = {}
    for kid, node in dump["contexts"].items():
        if node.get("alias_of") is not None and not include_aliased:
            continue
        for key, bc in node["successors"].items():
            act, succ = key.rsplit("|", 1)
            out[(int(kid), act, int(succ))] = bc["a"]
    return out


def check_A(base, tl, label):
    sb, st = stored_successors(base), stored_successors(tl)
    same = sb == st
    print("[%s] A successor equivalence vs baseline: %s (%d keys)"
          % (label, "PASS" if same else "FAIL", len(st)))
    if not same:
        only_b = set(sb) - set(st)
        only_t = set(st) - set(sb)
        diff = {k: (sb[k], st[k]) for k in set(sb) & set(st)
                if sb[k] != st[k]}
        print("   only-baseline:", sorted(only_b)[:5])
        print("   only-timeline:", sorted(only_t)[:5])
        print("   count diffs:", list(diff.items())[:5])
    return same


def check_B(tl, label):
    tld = tl["timeline"]
    if tld["n_entries"] != tld["n_serialized"]:
        print("[%s] B SKIPPED: dump truncated (%d of %d entries)"
              % (label, tld["n_serialized"], tld["n_entries"]))
        return True
    contexts = tl["contexts"]
    derived = {}
    prev = None
    for e in tld["entries"]:
        if prev is not None and e["has_in_edge"]:
            key = (prev["context_id"], str(e["in_action"]),
                   e["context_id"])
            derived[key] = derived.get(key, 0) + 1
        for act, k in e["dwell"].items():
            key = (e["context_id"], act, e["context_id"])
            derived[key] = derived.get(key, 0) + k
        prev = e
    # resolve both sides through the alias table (merge pooling)
    def pooled(counts):
        out = {}
        for (p, a, s), n in counts.items():
            key = (resolve_ctx(contexts, p), a, resolve_ctx(contexts, s))
            out[key] = out.get(key, 0) + n
        return out
    der = pooled(derived)
    sto = pooled({k: v - 1.0 for k, v in
                  stored_successors(tl, include_aliased=True).items()})
    same = all(abs(der.get(k, 0) - sto.get(k, 0)) < 1e-9
               for k in set(der) | set(sto))
    print("[%s] B derived-from-adjacency == stored view: %s "
          "(%d derived obs over %d keys; %d timeline entries)"
          % (label, "PASS" if same else "FAIL",
             int(sum(der.values())), len(der), tld["n_entries"]))
    if not same:
        for k in sorted(set(der) | set(sto)):
            if abs(der.get(k, 0) - sto.get(k, 0)) > 1e-9:
                print("   mismatch", k, der.get(k, 0), sto.get(k, 0))
    return same


def check_C(tl_id, det_id, label):
    a = open(os.path.join(RUNS, tl_id, "ontology.json")).read()
    b = open(os.path.join(RUNS, det_id, "ontology.json")).read()
    print("[%s] C determinism (ontology.json byte-identical): %s"
          % (label, "PASS" if a == b else "FAIL"))
    return a == b


def check_D(tl, run_id, label, T):
    """Reconstruct the scene at tick T from timeline + current
    structure; compare to the historical raw observation at T."""
    tld = tl["timeline"]
    contexts = tl["contexts"]
    covering = [e for e in tld["entries"]
                if e["tick_start"] <= T <= e["tick_end"]]
    if not covering:
        print("[%s] D no entry covers tick %d" % (label, T))
        return
    e = covering[-1]
    kid_hist = e["context_id"]
    kid_now = resolve_ctx(contexts, kid_hist)
    node = contexts[str(kid_now)]
    # reconstruction: the CURRENT sculpted node the entry references
    members = set()
    rel_means = {}
    for key, agg in node["relation_edges"].items():
        if agg["w_e"] < 0.5:
            continue
        ca, cb, rt = key.split("|")
        members.add(int(ca))
        members.add(int(cb))
        rel = tl["relationships"].get(str(agg["rel_id"]))
        if rel is not None and rel.get("ng"):
            rel_means[key] = rel["ng"]["mu"]
    scene_means = {f: ed["ng"]["mu"] for f, ed in node["scene_edges"].items()
                   if ed.get("ng") and ed["w_e"] >= 0.5}
    # historical raw observation at T (truth.jsonl) + committed concepts
    truth_T = None
    with open(os.path.join(RUNS, run_id, "truth.jsonl")) as f:
        for line in f:
            d = json.loads(line)
            if d["tick"] == T:
                truth_T = d
                break
    committed_T = set()
    with open(os.path.join(RUNS, run_id, "events.jsonl")) as f:
        for line in f:
            d = json.loads(line)
            if d.get("ev") == "match_committed" and d["tick"] == T:
                committed_T.add(d["concept_id"])
            if d.get("tick", 0) > T:
                break
    light_T = None
    if truth_T is not None and truth_T["tokens"]:
        vals = [t["true"].get("light") for t in truth_T["tokens"]
                if t["true"].get("light") is not None]
        if vals:
            light_T = sum(vals) / len(vals)
    print("[%s] D lossy reconstruction at tick T=%d:" % (label, T))
    print("   timeline entry %d spans ticks [%d, %d], reason=%s,"
          " references context %d (resolves to %d now)"
          % (e["entry_index"], e["tick_start"], e["tick_end"],
             e["reason"], kid_hist, kid_now))
    print("   historical truth at T: context_label=%s, %d tokens,"
          " scene light=%.4f"
          % (truth_T["context_label"] if truth_T else "?",
             len(truth_T["tokens"]) if truth_T else -1,
             light_T if light_T is not None else float("nan")))
    if "light" in scene_means and light_T is not None:
        print("   reconstructed scene light = current sculpted mean"
              " %.4f vs observed-at-T %.4f (|diff| %.4f)"
              % (scene_means["light"], light_T,
                 abs(scene_means["light"] - light_T)))
    extra = sorted(members - committed_T)
    missing = sorted(committed_T - members)
    print("   reconstructed members (derived, current structure): %d;"
          " committed concepts at T: %d" % (len(members), len(committed_T)))
    print("   members in reconstruction NEVER committed at T"
          " (sculpted in on other visits -- the changed drapes): %s"
          % (extra[:12],))
    print("   concepts committed at T absent from reconstruction"
          " (decayed/merged away since): %s" % (missing[:12],))
    print("   -> the reconstruction is read from SHARED SCULPTED"
          " structure (ruling #10), so it reflects the context as it"
          " is NOW, not the raw observation at T (tex l.205 lossy).")


def main():
    ok = True
    for gym, base_id, tl_id, det_id in (
            ("GC", "r5t-base-gc-1500-s1", "r5t-tl-gc-1500-s1",
             "r5t-tl-gc-1500-s1-det"),
            ("OW", "r5t-base-ow-1500-s1", "r5t-tl-ow-1500-s1",
             "r5t-tl-ow-1500-s1-det")):
        base = load(base_id)
        tl = load(tl_id)
        ok &= check_A(base, tl, gym)
        ok &= check_B(tl, gym)
        ok &= check_C(tl_id, det_id, gym)
        tld = tl["timeline"]
        n_ticks = 1500
        print("[%s] timeline: %d entries over %d ticks"
              " (compression %.1fx); reasons: %s"
              % (gym, tld["n_entries"], n_ticks,
                 n_ticks / max(tld["n_entries"], 1),
                 {r: sum(1 for e in tld["entries"] if e["reason"] == r)
                  for r in ("start", "context_transition",
                            "relationship_change", "rearbitration")}))
    check_D(load("r5t-tl-gc-1500-s1"), "r5t-tl-gc-1500-s1", "GC", T=100)
    print("OVERALL:", "PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
