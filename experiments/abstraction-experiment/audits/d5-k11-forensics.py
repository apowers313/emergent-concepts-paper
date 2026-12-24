"""D-5 forensics: root-cause the growing K11 unlawful multi-holder states
(wave1-evaluation.md D-5; gate-r3-final.md OBS-2 named the edge_acquired
sanction gap as prime suspect).

Method: stream events.jsonl (structural + edge species only), rebuild the
FILL-29 sanctioned-origin set EXACTLY as kpi.k11_exactly_once does, re-run
the holder audit against ontology.json + hierarchy_truth.json, and for
every UNSANCTIONED top (the states K11 counts unlawful) reconstruct the
producing event sequence by a time-ordered provenance replay that ALSO
tracks the two executor routes FILL-29 does not enumerate:

  ADOPTION-MOVE   merge.apply_adoption moves the adopted root's edge onto
                  the parent when the parent does not hold the channel
                  (merge.py apply_adoption, feature branch); the adoption
                  event logs NO channels, so the parent's new edge has no
                  journaled origin the audit can see.
  EVICTION-REFOUND merge.apply_eviction refounds every ancestor-held,
                  record-exercised channel as an OWN edge on the evicted
                  child (merge.py apply_eviction); the eviction event
                  logs NO channels either.

(dissolution and merge folds are covered by C7 aliasing: the retired id
resolves INTO the receiving node, so the receiver inherits the child's
sanctioned origins; adoption and eviction preserve identity -- no alias,
no provenance flow -- which is exactly the gap under test.)

Usage: PYTHONHASHSEED=0 python3 audits/d5-k11-forensics.py <run_dir> ...
ASCII only; numpy-free; artifacts-only (charter 2.4).
"""

import json
import os
import sys

STRUCTURAL = {"merge", "dissolution", "devolve", "hoist", "adoption",
              "eviction", "fresh_child_born", "override_born",
              "override_retired", "channel_hoisted", "edge_acquired"}


def bare(ch):
    return ch.split(":", 1)[1] if ch.startswith(("f:", "t:")) else ch


def load_events(run_dir):
    evs = []
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for line in f:
            if not any('"' + s + '"' in line for s in STRUCTURAL):
                continue
            ev = json.loads(line)
            if ev["ev"] in STRUCTURAL:
                evs.append(ev)
    return evs


def make_resolver(events):
    parent = {}
    for ev in events:
        if ev["ev"] == "merge":
            parent[ev["absorbed_id"]] = ev["survivor_id"]
        elif ev["ev"] == "dissolution" \
                and ev.get("tier", "concept") == "concept":
            parent[ev["child_id"]] = ev["parent_id"]

    def resolve(nid):
        seen = set()
        while nid in parent and nid not in seen:
            seen.add(nid)
            nid = parent[nid]
        return nid
    return resolve


def sanctioned_set(events, resolve):
    """EXACT copy of kpi.k11_exactly_once's FILL-29 enumeration, with
    the producing event retained per (node, channel)."""
    sanc = {}

    def add(node, ch, ev, role):
        sanc.setdefault((node, ch), []).append((ev["tick"], ev["ev"], role))

    for ev in events:
        if ev.get("tier", "concept") != "concept":
            continue
        name = ev["ev"]
        if name == "devolve":
            ch = bare(ev.get("channel", ""))
            for c in ev.get("receiving_children", []):
                add(resolve(c), ch, ev, "devolve-receiver")
        elif name == "hoist":
            for ch in ev.get("override_channels", []):
                add(resolve(ev["child_a"]), bare(ch), ev, "hoist-override")
                add(resolve(ev["child_b"]), bare(ch), ev, "hoist-override")
            for ch in ev.get("shared_channels", []):
                add(resolve(ev["parent_id"]), bare(ch), ev, "hoist-shared")
        elif name == "edge_acquired":
            if ev.get("edge_kind") == "feature":
                add(resolve(ev["concept_id"]), ev.get("type", ""), ev,
                    "edge-acquired")
        elif name == "fresh_child_born":
            for ch in ev.get("overrides_at_birth", []):
                add(resolve(ev["child_id"]), bare(ch), ev, "birth-override")
        elif name == "override_born":
            add(resolve(ev["child_id"]), bare(ev.get("channel", "")), ev,
                "override-born")
        elif name == "channel_hoisted":
            ch = bare(ev.get("channel", ""))
            for c in ev.get("overrides_founded", []):
                add(resolve(c), ch, ev, "channel-hoist-override")
    return sanc


def sanctioned_set_fixed(events, resolve):
    """Fix candidate 2: additionally sanction the PARENT edge that
    merge.apply_channel_hoist founds at every channel_hoisted event
    (AMD 7.1 re-hoist; journaled with parent_id + channel, but absent
    from kpi.k11_exactly_once's enumeration)."""
    sanc = sanctioned_set(events, resolve)
    for ev in events:
        if ev.get("tier", "concept") != "concept":
            continue
        if ev["ev"] == "channel_hoisted":
            ch = bare(ev.get("channel", ""))
            sanc.setdefault((resolve(ev["parent_id"]), ch), []).append(
                (ev["tick"], "channel_hoisted", "channel-hoist-parent"))
    return sanc


def provenance_replay(events, resolve, sanc):
    """Time-ordered replay extending FILL-29 provenance through the two
    un-enumerated executor routes. Returns extended provenance with
    origin chains: (node, ch) -> list of (tick, route, via-node)."""
    ext = {}
    for (node, ch), evs in sanc.items():
        ext.setdefault((node, ch), []).extend(
            [(t, r, None) for (t, e, r) in evs])
    # live parent map (raw resolved ids) for eviction ancestor walks
    parent_of = {}

    def holds_prov(node, ch, tick):
        return any(t < tick for (t, _r, _v) in ext.get((node, ch), []))

    def chans_of(node, tick):
        return {c for (n, c), lst in ext.items()
                if n == node and any(t < tick for (t, _r, _v) in lst)}

    for ev in events:
        if ev.get("tier", "concept") != "concept":
            continue
        name, tick = ev["ev"], ev["tick"]
        if name == "fresh_child_born":
            parent_of[resolve(ev["child_id"])] = resolve(ev["parent_id"])
        elif name == "hoist":
            p = resolve(ev["parent_id"])
            parent_of[resolve(ev["child_a"])] = p
            parent_of[resolve(ev["child_b"])] = p
        elif name == "adoption":
            p, i = resolve(ev["parent_id"]), resolve(ev["child_id"])
            parent_of[i] = p
            # apply_adoption moves I's edge onto P where P lacks it
            for ch in chans_of(i, tick):
                ext.setdefault((p, ch), []).append(
                    (tick, "ADOPTION-MOVE", i))
        elif name == "eviction":
            c, p = resolve(ev["child_id"]), resolve(ev["parent_id"])
            # apply_eviction refounds ancestor-held channels on C
            chain, cur, seen = [], p, set()
            while cur is not None and cur not in seen:
                chain.append(cur)
                seen.add(cur)
                cur = parent_of.get(cur)
            for anc in chain:
                for ch in chans_of(anc, tick):
                    ext.setdefault((c, ch), []).append(
                        (tick, "EVICTION-REFOUND", anc))
            parent_of.pop(c, None)
        elif name == "dissolution":
            parent_of.pop(resolve(ev["child_id"]), None)
    return ext


def make_resolver_with_state(events, onto):
    """FIX-CANDIDATE resolver: event aliases PLUS the ontology's
    state-recorded alias_of entries (the DECISION-10 devolve-to-last-
    child aliases merge._devolve_parent_to_last_child sets WITHOUT
    emitting any event -- the D-5 producing gap). Returns (resolve,
    n_state_only)."""
    parent = {}
    for ev in events:
        if ev["ev"] == "merge":
            parent[ev["absorbed_id"]] = ev["survivor_id"]
        elif ev["ev"] == "dissolution" \
                and ev.get("tier", "concept") == "concept":
            parent[ev["child_id"]] = ev["parent_id"]
    n_state_only = 0
    for cid, c in onto.get("concepts", {}).items():
        a = c.get("alias_of")
        if a is not None and int(cid) not in parent:
            parent[int(cid)] = a
            n_state_only += 1

    def resolve(nid):
        seen = set()
        while nid in parent and nid not in seen:
            seen.add(nid)
            nid = parent[nid]
        return nid
    return resolve, n_state_only


def run_holder_audit(concepts, ht, resolve, sanc_events, events):
    """The k11 holder audit, parameterized by resolver + sanction set."""
    parent_of = {int(cid): (c.get("parent_link") or {}).get("parent_id")
                 for cid, c in concepts.items()}
    holders_of = {}
    for cid, c in concepts.items():
        if c.get("alias_of") is not None:
            continue
        for ch in c.get("feature_edges", {}):
            holders_of.setdefault(ch, set()).add(int(cid))

    def is_anc(a, b):
        cur, seen = b, set()
        while parent_of.get(cur) is not None and cur not in seen:
            seen.add(cur)
            cur = parent_of[cur]
            if cur == a:
                return True
        return False

    checked = unlawful = prov_lawful = 0
    unl_records = []
    for lvl in ht.get("levels", []):
        for ch in lvl.get("shared_channels", {}):
            hs = holders_of.get(ch, set())
            by_root = {}
            for h in hs:
                cur, seen = h, set()
                while parent_of.get(cur) is not None and cur not in seen:
                    seen.add(cur)
                    cur = parent_of[cur]
                by_root.setdefault(cur, []).append(h)
            for root, nodes in by_root.items():
                if len(nodes) < 2:
                    continue
                checked += 1
                tops = [n for n in nodes
                        if not any(is_anc(m, n) for m in nodes if m != n)]
                if len(tops) > 1:
                    unsanc = [n for n in tops
                              if (n, ch) not in sanc_events]
                    if unsanc:
                        unlawful += 1
                        unl_records.append((ch, root, tops, unsanc))
                    else:
                        prov_lawful += 1
    return checked, unlawful, prov_lawful, unl_records


def audit(run_dir):
    print("=" * 74)
    print("RUN:", run_dir)
    with open(os.path.join(run_dir, "ontology.json")) as f:
        onto = json.load(f)
    with open(os.path.join(run_dir, "hierarchy_truth.json")) as f:
        ht = json.load(f)
    events = load_events(run_dir)
    resolve = make_resolver(events)
    concepts = onto.get("concepts", {})
    sanc = sanctioned_set(events, resolve)
    ext = provenance_replay(events, resolve, sanc)
    checked, unlawful, prov_lawful, unl_records = run_holder_audit(
        concepts, ht, resolve, sanc, events)
    print("k11 reproduction: {} unlawful / {} multi-holder audited / {} "
          "provenance-lawful".format(unlawful, checked, prov_lawful))

    # state-only aliases: ontology alias_of entries with NO producing
    # event (the DECISION-10 devolve-to-last-child signature)
    ev_alias = set()
    for ev in events:
        if ev["ev"] == "merge":
            ev_alias.add(ev["absorbed_id"])
        elif ev["ev"] == "dissolution" \
                and ev.get("tier", "concept") == "concept":
            ev_alias.add(ev["child_id"])
    state_only = {int(cid): c.get("alias_of")
                  for cid, c in concepts.items()
                  if c.get("alias_of") is not None
                  and int(cid) not in ev_alias}
    print("ontology aliases: {} total, {} STATE-ONLY (no producing "
          "event in events.jsonl)".format(
              sum(1 for c in concepts.values()
                  if c.get("alias_of") is not None), len(state_only)))

    # forensic classification of every unsanctioned top
    chp = {}   # channel_hoisted PARENT foundings: (parent, ch) -> ticks
    for ev in events:
        if ev["ev"] == "channel_hoisted" \
                and ev.get("tier", "concept") == "concept":
            chp.setdefault((resolve(ev["parent_id"]),
                            bare(ev.get("channel", ""))),
                           []).append(ev["tick"])
    class_counts = {}
    explained = 0
    for idx, (ch, root, tops, unsanc) in enumerate(unl_records):
        print("-" * 74)
        print("UNLAWFUL STATE {}: channel '{}' root {} tops {} "
              "unsanctioned {}".format(idx + 1, ch, root, tops, unsanc))
        for n in unsanc:
            chain = ext.get((n, ch), [])
            routes = sorted({r for (_t, r, _v) in chain
                             if r in ("ADOPTION-MOVE", "EVICTION-REFOUND")})
            feeders = sorted(p for p, tgt in state_only.items()
                             if tgt == n)
            if feeders:
                routes.append("DECISION10-DEVOLVE-TO-LAST-CHILD"
                              "(state-only alias from {})".format(feeders))
            if (n, ch) in chp:
                routes.append("CHANNEL-HOIST-PARENT-FOUNDING"
                              "(channel_hoisted at ticks {})".format(
                                  chp[(n, ch)][:4]))
            key = ("+".join(r.split("(")[0] for r in routes)
                   if routes else "UNEXPLAINED")
            class_counts[key] = class_counts.get(key, 0) + 1
            if routes:
                explained += 1
            print("  top {} ({}): provenance chain {}".format(
                n, key, (chain, routes) if (chain or routes) else "NONE"))
            # producing sequence: every structural event touching n
            hist = []
            for ev in events:
                if ev.get("tier", "concept") != "concept":
                    continue
                ids = [ev.get(k) for k in
                       ("concept_id", "parent_id", "child_id", "child_a",
                        "child_b", "survivor_id", "absorbed_id")
                       if ev.get(k) is not None]
                ids += list(ev.get("receiving_children", []))
                if any(resolve(i) == n for i in ids):
                    evch = bare(ev.get("channel", "")) or ev.get("type", "")
                    if ev["ev"] in ("adoption", "eviction", "hoist",
                                    "dissolution", "fresh_child_born",
                                    "merge") or evch == ch:
                        hist.append(ev)
            for ev in hist[:14]:
                print("    t{:>6} {}".format(ev["tick"], json.dumps(
                    {k: v for k, v in ev.items()
                     if k not in ("tick",)})[:150]))
            if len(hist) > 14:
                print("    ... ({} more events)".format(len(hist) - 14))
    print("-" * 74)
    print("CLASSIFICATION of unsanctioned tops:", class_counts,
          "explained {} / {}".format(
              explained, sum(len(u) for _c, _r, _t, u in unl_records)))

    # FIX-CANDIDATE verification: resolver extended by the state-
    # recorded aliases (what an emitted devolve-to-last-child event
    # would supply), sanctions recomputed through it.
    resolve2, n_so = make_resolver_with_state(events, onto)
    sanc2 = sanctioned_set_fixed(events, resolve2)
    checked2, unlawful2, lawful2, unl2 = run_holder_audit(
        concepts, ht, resolve2, sanc2, events)
    print("FIX-CANDIDATE re-audit (aliases extended by {} state-only "
          "entries + channel_hoisted parent founding sanctioned): "
          "{} unlawful / {} audited / {} provenance-lawful"
          .format(n_so, unlawful2, checked2, lawful2))
    for ch, root, tops, unsanc in unl2[:10]:
        print("  residual: channel '{}' root {} tops {} unsanctioned {}"
              .format(ch, root, tops, unsanc))
    return class_counts


def main():
    totals = {}
    for run_dir in sys.argv[1:]:
        for k, v in audit(run_dir).items():
            totals[k] = totals.get(k, 0) + v
    print("=" * 74)
    print("TOTAL unsanctioned-top classification:", totals)


if __name__ == "__main__":
    main()
