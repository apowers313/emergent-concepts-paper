"""Round-5 SMALL-RUN CHECKER probe (author directive 1).

Runs the health checks over the r5s-* 1500-tick matrix (gc/ow/mule x
seeds 1,2 + one determinism twin per gym):

  1. end-to-end completion (tick coverage 1..1500; no truncation flag);
  2. zero phantom-context commits (temporal census: minted-before,
     not-yet-absorbed; plus dump-set membership);
  3. zero stale keys (member-ladder keys, relation-edge endpoint keys
     vs concept alias table, relation-edge key == canonical node args,
     zero dangling rel_id references, successor key contexts minted);
  4. zero NaN/Inf (ontology.json + metrics.jsonl + events.jsonl);
  5. determinism: sha256 byte-compare events.jsonl + ontology.json of
     the twin pair, one per gym;
  6. GC: day/night contexts present and SURVIVING at 1500 (round-4
     re-lock signature = detector newborn absorbed at its first
     deferred test / one live blob at dump);
  7. OW: context growth on the backstop trajectory (births bounded,
     merges active, live count not exploding vs prior-build 1500-tick
     evidence: r5r1b-ow-1500-s9 18 births / 10 merges);
  8. mule: chain length census (median > 100 commits) + glider kind
     pooled (share of glider commits on the top glider concept);
  9. events well-formed for EVERY event type (schema extracted from
     src.interfaces dataclasses; lam -> lambda rename honored) +
     timeline dump well-formed (contiguous entry_index, span ordering,
     derived-successor == stored view) + relationships registry
     well-formed (args are concepts, aggregation rel_id round-trip);
 10. analysis report renders the new context rows (CONTEXT IN-SCOPE
     verdict line + in-scope purity / re-match / bounded-growth /
     descriptive ARI bullets).

Usage: python3 tmp_r5s_checker.py
ASCII only. Reads run artifacts only; never re-runs the learner.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
import math
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")
sys.path.insert(0, HERE)

from src import interfaces  # noqa: E402

TICKS = 1500

FAILS = []


def fail(run, msg):
    FAILS.append("%s: %s" % (run, msg))
    print("    FAIL %s" % msg)


def ok(msg):
    print("    ok   %s" % msg)


def load_jsonl(run, name):
    out = []
    with open(os.path.join(RUNS, run, name)) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def load_dump(run):
    with open(os.path.join(RUNS, run, "ontology.json")) as f:
        return json.load(f)


def nan_scan(obj, path=""):
    hits = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            hits += nan_scan(v, path + "/" + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits += nan_scan(v, path + "[%d]" % i)
    elif isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
        hits.append(path)
    return hits


def alias_map(dump, tier):
    out = {}
    for sid, node in dump.get(tier, {}).items():
        if node.get("alias_of") is not None:
            out[int(sid)] = node["alias_of"]
    return out


def resolve(aliases, i):
    seen = set()
    while i in aliases and i not in seen:
        seen.add(i)
        i = aliases[i]
    return i


# --- event schema extracted from src.interfaces ---------------------------

def event_schemas():
    schemas = {}
    for name in dir(interfaces):
        cls = getattr(interfaces, name)
        if (isinstance(cls, type)
                and issubclass(cls, interfaces.EventRecord)
                and cls is not interfaces.EventRecord
                and dataclasses.is_dataclass(cls)):
            fields = set()
            for f in dataclasses.fields(cls):
                fields.add("lambda" if f.name == "lam" else f.name)
            schemas[cls.ev] = fields
    return schemas


SCHEMAS = event_schemas()


# --- per-run checks -------------------------------------------------------

def check_completion(run, evs, dump):
    ticks = sorted({e["tick"] for e in evs if "tick" in e})
    if not ticks or ticks[0] != 1 or ticks[-1] != TICKS:
        fail(run, "tick coverage %s..%s (want 1..%d)"
             % (ticks[0] if ticks else "?", ticks[-1] if ticks else "?",
                TICKS))
    elif len(ticks) != TICKS:
        fail(run, "tick gaps: %d distinct of %d" % (len(ticks), TICKS))
    else:
        ok("completion: ticks 1..%d, no gaps" % TICKS)
    if "harness_truncated_at_tick" in dump:
        fail(run, "harness_truncated_at_tick present")
    n_sum = sum(1 for e in evs if e["ev"] == "tick_summary")
    if n_sum != TICKS:
        fail(run, "tick_summary count %d != %d" % (n_sum, TICKS))


def check_phantom(run, evs, dump):
    minted, absorbed = set(), set()
    phantom_never, phantom_dead = 0, 0
    commits = 0
    for e in evs:
        ev = e["ev"]
        if ev == "context_acquired":
            minted.add(e["context_id"])
        elif ev == "context_merge":
            absorbed.add(e["absorbed_id"])
        elif ev == "context_matched":
            commits += 1
            cid = e["context_id"]
            if cid not in minted:
                phantom_never += 1
            elif cid in absorbed:
                phantom_dead += 1
    ctx_ids = {int(k) for k in dump.get("contexts", {})}
    dump_missing = sum(1 for e in evs if e["ev"] == "context_matched"
                       and e["context_id"] not in ctx_ids)
    if phantom_never or phantom_dead or dump_missing:
        fail(run, "phantom contexts: never=%d dead=%d dump-missing=%d"
             % (phantom_never, phantom_dead, dump_missing))
    else:
        ok("phantom-context commits: 0 of %d commits" % commits)


def check_stale_keys(run, dump):
    con_alias = alias_map(dump, "concepts")
    ctx_alias = alias_map(dump, "contexts")
    rels = dump.get("relationships", {})
    stale_ladder = stale_rel = args_mismatch = dangling = stale_succ = 0
    total = 0
    rel_ids_seen = set()
    for kid, node in dump.get("contexts", {}).items():
        if node.get("alias_of") is not None:
            continue
        for cid in node.get("member_ladders", {}):
            total += 1
            if resolve(con_alias, int(cid)) != int(cid):
                stale_ladder += 1
        for key, agg in node.get("relation_edges", {}).items():
            total += 1
            ca, cb, rt = key.split("|", 2)
            ca, cb = int(ca), int(cb)
            if (resolve(con_alias, ca) != ca or resolve(con_alias, cb) != cb):
                stale_rel += 1
            rid = agg.get("rel_id")
            rel_ids_seen.add(rid)
            rel = rels.get(str(rid))
            if rel is None:
                dangling += 1
            else:
                a, b = rel["args"]
                if ((min(a, b), max(a, b)) != (min(ca, cb), max(ca, cb))
                        or rel["relation_type"] != rt):
                    args_mismatch += 1
        for key in node.get("successors", {}):
            total += 1
            succ = int(key.rsplit("|", 1)[1])
            # successor ids may be absorbed later (parked rows are the
            # recorded-at-write-time convention, R5-R2-5); only ids that
            # never existed are defects.
            if str(succ) not in dump.get("contexts", {}) \
                    and resolve(ctx_alias, succ) == succ:
                stale_succ += 1
    bad = stale_ladder + stale_rel + args_mismatch + dangling + stale_succ
    if bad:
        fail(run, "stale keys: ladder=%d rel-endpoint=%d args-mismatch=%d "
             "dangling-rel=%d succ-unknown=%d (of %d keys)"
             % (stale_ladder, stale_rel, args_mismatch, dangling,
                stale_succ, total))
    else:
        ok("stale keys: 0 of %d keys (ladders, rel edges, successors)"
           % total)


def check_nan(run, evs, dump):
    hits = nan_scan(dump)
    try:
        hits += nan_scan(load_jsonl(run, "metrics.jsonl"))
    except FileNotFoundError:
        pass
    hits_e = nan_scan(evs)
    if hits or hits_e:
        fail(run, "NaN/Inf: dump+metrics=%d events=%d sample=%s"
             % (len(hits), len(hits_e), (hits + hits_e)[:3]))
    else:
        ok("NaN/Inf: none in dump, metrics, events")


def check_events_wellformed(run, evs):
    unknown = Counter()
    missing = Counter()
    nulltick = 0
    seen = Counter()
    for e in evs:
        tag = e.get("ev")
        if tag not in SCHEMAS:
            unknown[tag] += 1
            continue
        seen[tag] += 1
        want = SCHEMAS[tag]
        got = set(e.keys()) - {"ev"}
        if got != want:
            missing["%s: missing=%s extra=%s"
                    % (tag, sorted(want - got), sorted(got - want))] += 1
        t = e.get("tick")
        if t is None or not isinstance(t, int):
            nulltick += 1
    if unknown or missing or nulltick:
        fail(run, "event well-formedness: unknown=%s field-mismatch=%s "
             "bad-tick=%d" % (dict(unknown), dict(missing), nulltick))
    else:
        ok("events well-formed: %d events, %d types, exact field match"
           % (sum(seen.values()), len(seen)))
    return seen


def check_timeline(run, dump):
    tld = dump.get("timeline")
    if not tld:
        fail(run, "timeline missing from dump")
        return
    ents = tld["entries"]
    if tld["n_serialized"] != len(ents):
        fail(run, "timeline n_serialized %d != len(entries) %d"
             % (tld["n_serialized"], len(ents)))
    if tld["n_entries"] <= 2000 and tld["n_entries"] != len(ents):
        fail(run, "timeline truncated below DUMP_TAIL: %d of %d"
             % (len(ents), tld["n_entries"]))
    bad_idx = bad_span = bad_order = bad_reason = 0
    reasons = Counter()
    prev_end = None
    for i, e in enumerate(ents):
        if e["entry_index"] != tld["first_serialized_index"] + i:
            bad_idx += 1
        if not (1 <= e["tick_start"] <= e["tick_end"] <= TICKS):
            bad_span += 1
        if prev_end is not None and e["tick_start"] < prev_end - 0:
            # overlapping spans allowed only for same-tick
            # re-arbitration double entries (R5-R2-2b)
            if not (e["reason"] == "rearbitration"
                    and e["tick_start"] >= prev_end - 1):
                bad_order += 1
        if e["reason"] not in ("start", "context_transition",
                               "relationship_change", "rearbitration"):
            bad_reason += 1
        reasons[e["reason"]] += 1
        prev_end = e["tick_end"]
    # derived successor view == stored (alias-resolved, parked included)
    ctxs = dump["contexts"]

    def resolve_ctx(kid):
        seen_ = set()
        k = str(kid)
        while k in ctxs and ctxs[k].get("alias_of") is not None \
                and k not in seen_:
            seen_.add(k)
            k = str(ctxs[k]["alias_of"])
        return int(k)

    derived = {}
    prev = None
    for e in ents:
        if prev is not None and e["has_in_edge"]:
            key = (prev["context_id"], str(e["in_action"]), e["context_id"])
            derived[key] = derived.get(key, 0) + 1
        for act, k in e["dwell"].items():
            key = (e["context_id"], act, e["context_id"])
            derived[key] = derived.get(key, 0) + k
        prev = e
    stored = {}
    for kid, node in ctxs.items():
        for key, bc in node.get("successors", {}).items():
            act, succ = key.rsplit("|", 1)
            stored[(int(kid), act, int(succ))] = bc["a"] - 1.0

    def pooled(counts):
        out = {}
        for (p, a, s), n in counts.items():
            key = (resolve_ctx(p), a, resolve_ctx(s))
            out[key] = out.get(key, 0) + n
        return out

    der, sto = pooled(derived), pooled(stored)
    succ_ok = (tld["n_entries"] > len(ents)) or all(
        abs(der.get(k, 0) - sto.get(k, 0)) < 1e-9
        for k in set(der) | set(sto))
    if bad_idx or bad_span or bad_order or bad_reason or not succ_ok:
        fail(run, "timeline: bad_idx=%d bad_span=%d bad_order=%d "
             "bad_reason=%d derived==stored=%s"
             % (bad_idx, bad_span, bad_order, bad_reason, succ_ok))
    else:
        ok("timeline: %d entries well-formed (%s); derived successor "
           "view == stored" % (tld["n_entries"], dict(reasons)))


def check_relationships(run, dump):
    rels = dump.get("relationships", {})
    con_ids = set(dump.get("concepts", {}).keys())
    bad_args = bad_fields = 0
    for rid, r in rels.items():
        want = {"args", "birth_S", "m_meas", "ng", "rel_id",
                "relation_type"}
        if set(r.keys()) != want:
            bad_fields += 1
            continue
        a, b = r["args"]
        if str(a) not in con_ids or str(b) not in con_ids:
            bad_args += 1
        if int(rid) != r["rel_id"]:
            bad_fields += 1
    # orphan census: aggregation-referenced ids all exist (checked in
    # stale-keys); here the reverse direction is informational only
    # (nodes may outlive aggregations until dropped).
    if bad_args or bad_fields:
        fail(run, "relationships: bad_args=%d bad_fields=%d of %d"
             % (bad_args, bad_fields, len(rels)))
    else:
        ok("relationships registry: %d nodes well-formed, args are "
           "known concepts" % len(rels))


def check_report(run):
    path = os.path.join(RUNS, run, "report.md")
    try:
        text = open(path).read()
    except FileNotFoundError:
        fail(run, "report.md missing")
        return
    needles = [
        "CONTEXT IN-SCOPE",
        "IN-SCOPE (round 5",
        "re-match consistency",
        "IN-SCOPE growth",
        "DESCRIPTIVE: context ARI",
    ]
    missing = [n for n in needles if n.lower() not in text.lower()]
    if missing:
        fail(run, "report.md missing context rows: %s" % missing)
    else:
        ok("report.md renders CONTEXT IN-SCOPE verdict + context rows")


# --- gym-specific checks --------------------------------------------------

def truth_tokens_by_tick(run):
    out = {}
    for t in load_jsonl(run, "truth.jsonl"):
        out[t["tick"]] = t
    return out


def check_gc_daynight(run, evs, dump):
    truth = truth_tokens_by_tick(run)
    ctx_alias = alias_map(dump, "contexts")
    per_ctx = defaultdict(Counter)          # resolved ctx -> label counts
    per_ctx_last = defaultdict(Counter)     # last-quarter only
    label_ticks = Counter()
    for e in evs:
        if e["ev"] != "context_matched":
            continue
        t = truth.get(e["tick"])
        if t is None:
            continue
        lab = t.get("context_label")
        # GC labels are phase-terrain compounds ("day-meadow"); the
        # day/night check aggregates by PHASE prefix.
        phase = lab.split("-")[0] if lab else lab
        label_ticks[lab] += 1
        cid = resolve(ctx_alias, e["context_id"])
        per_ctx[cid][phase] += 1
        if e["tick"] > TICKS * 3 // 4:
            per_ctx_last[cid][phase] += 1
    live = {int(k) for k, v in dump["contexts"].items()
            if v.get("alias_of") is None}
    print("    gc truth labels seen: %s" % dict(label_ticks))
    day_ctx = [c for c in live
               if per_ctx[c].get("day", 0) > sum(per_ctx[c].values()) / 2]
    night_ctx = [c for c in live
                 if per_ctx[c].get("night", 0) > sum(per_ctx[c].values()) / 2]
    print("    live contexts: %s" % sorted(live))
    for c in sorted(live):
        print("      ctx %d: all %s | last-quarter %s"
              % (c, dict(per_ctx[c]), dict(per_ctx_last[c])))
    surviving_night = [c for c in night_ctx
                       if sum(per_ctx_last[c].values()) > 0]
    surviving_day = [c for c in day_ctx
                     if sum(per_ctx_last[c].values()) > 0]
    births = [e for e in evs if e["ev"] == "context_acquired"]
    merges = [e for e in evs if e["ev"] == "context_merge"]
    print("    context births=%d merges=%d" % (len(births), len(merges)))
    if not day_ctx or not night_ctx:
        fail(run, "day/night split ABSENT at dump (day-majority=%s "
             "night-majority=%s live=%s)"
             % (day_ctx, night_ctx, sorted(live)))
    elif not surviving_night or not surviving_day:
        fail(run, "day/night contexts present but NOT surviving "
             "(last-quarter commits: day=%s night=%s)"
             % ({c: sum(per_ctx_last[c].values()) for c in day_ctx},
                {c: sum(per_ctx_last[c].values()) for c in night_ctx}))
    else:
        ok("day/night present and surviving: day ctx %s, night ctx %s "
           "(both committing in last quarter)"
           % (surviving_day, surviving_night))


def check_ow_contexts(run, evs, dump):
    births = sum(1 for e in evs if e["ev"] == "context_acquired")
    merges = sum(1 for e in evs if e["ev"] == "context_merge")
    live = sum(1 for v in dump["contexts"].values()
               if v.get("alias_of") is None)
    traj = [(e["tick"], e["n_contexts"]) for e in evs
            if e["ev"] == "tick_summary" and e["tick"] % 500 == 0]
    print("    ow context births=%d merges=%d live=%d traj=%s"
          % (births, merges, live, traj))
    # Backstop trajectory: prior-build 1500-tick OW evidence is 18
    # births / 10 merges (r5r1b-ow-1500-s9, IC R5-R1-7); the round-3
    # explosion signature was ~130+ per 3k with no merges. Explosion =
    # births far beyond that family AND merges not engaging AND live
    # count still climbing at the end.
    exploding = (births > 60 and merges < births // 4)
    monotone_runaway = (len(traj) >= 3 and traj[-1][1] > traj[-2][1] >
                        traj[-3][1] and traj[-1][1] > 40)
    if exploding or monotone_runaway:
        fail(run, "OW context growth off the backstop trajectory: "
             "births=%d merges=%d live=%d traj=%s"
             % (births, merges, live, traj))
    else:
        ok("OW context growth on backstop trajectory "
           "(births=%d merges=%d live=%d)" % (births, merges, live))


def check_mule(run, evs, dump):
    truth = truth_tokens_by_tick(run)
    chain_commits = Counter()
    chain_objs = defaultdict(Counter)
    concept_by_obj = defaultdict(Counter)
    for e in evs:
        if e["ev"] != "match_committed":
            continue
        chain_commits[e["chain_id"]] += 1
        t = truth.get(e["tick"])
        if t is None:
            continue
        toks = {tok["idx"]: tok for tok in t["tokens"]}
        tok = toks.get(e["token_idx"])
        if tok is None:
            continue
        chain_objs[e["chain_id"]][tok["object_id"]] += 1
        concept_by_obj[tok["object_id"]][e["concept_id"]] += 1
    lens = sorted(chain_commits.values())
    med = lens[len(lens) // 2] if lens else 0
    # glider pooling: share of glider commits on the top concept
    con_alias = alias_map(dump, "concepts")
    glider_con = Counter()
    for oid, ctr in concept_by_obj.items():
        if oid.startswith("glider"):
            for cid, n in ctr.items():
                glider_con[resolve(con_alias, cid)] += n
    tot = sum(glider_con.values())
    top_share = (glider_con.most_common(1)[0][1] / tot) if tot else 0.0
    live_glider_cons = len(glider_con)
    print("    mule chains: n=%d median=%d p90=%d max=%d"
          % (len(lens), med,
             lens[int(len(lens) * 0.9)] if lens else 0,
             lens[-1] if lens else 0))
    print("    glider commits=%d over %d concepts; top share %.3f (%s)"
          % (tot, live_glider_cons, top_share,
             glider_con.most_common(3)))
    if med <= 100:
        fail(run, "mule chain median %d <= 100 commits" % med)
    else:
        ok("mule chain median %d > 100 commits" % med)
    if top_share <= 0.5:
        fail(run, "glider kind NOT pooled: top concept share %.3f over "
             "%d concepts" % (top_share, live_glider_cons))
    else:
        ok("glider kind pooled: top concept holds %.1f%% of glider "
           "commits" % (100 * top_share))


# --- determinism ----------------------------------------------------------

def check_det(a, b):
    same = True
    for name in ("events.jsonl", "ontology.json"):
        ha = hashlib.sha256(
            open(os.path.join(RUNS, a, name), "rb").read()).hexdigest()
        hb = hashlib.sha256(
            open(os.path.join(RUNS, b, name), "rb").read()).hexdigest()
        s = ha == hb
        same &= s
        print("    %s: %s (%s)" % (name, "identical" if s else "DIFFERS",
                                   ha[:16]))
    if not same:
        fail(a, "determinism twin %s differs" % b)
    else:
        ok("twin %s byte-identical" % b)


# --- driver ---------------------------------------------------------------

def main():
    matrix = [
        ("gc", "r5s-gc-1500-s1"), ("gc", "r5s-gc-1500-s2"),
        ("ow", "r5s-ow-1500-s1"), ("ow", "r5s-ow-1500-s2"),
        ("mule", "r5s-mule-1500-s1"), ("mule", "r5s-mule-1500-s2"),
    ]
    all_seen = Counter()
    for gym, run in matrix:
        print("=" * 68)
        print("RUN %s (%s)" % (run, gym))
        evs = load_jsonl(run, "events.jsonl")
        dump = load_dump(run)
        check_completion(run, evs, dump)
        check_phantom(run, evs, dump)
        check_stale_keys(run, dump)
        check_nan(run, evs, dump)
        all_seen += check_events_wellformed(run, evs)
        check_timeline(run, dump)
        check_relationships(run, dump)
        check_report(run)
        if gym == "gc":
            check_gc_daynight(run, evs, dump)
        elif gym == "ow":
            check_ow_contexts(run, evs, dump)
        else:
            check_mule(run, evs, dump)
    print("=" * 68)
    print("DETERMINISM TWINS")
    for a, b in (("r5s-gc-1500-s1", "r5s-gc-1500-s1-det"),
                 ("r5s-ow-1500-s1", "r5s-ow-1500-s1-det"),
                 ("r5s-mule-1500-s1", "r5s-mule-1500-s1-det")):
        print("  %s vs %s" % (a, b))
        check_det(a, b)
    print("=" * 68)
    print("event types seen across matrix: %s" % dict(all_seen))
    unseen = set(SCHEMAS) - set(all_seen)
    if unseen:
        print("event types NEVER emitted in matrix (informational): %s"
              % sorted(unseen))
    print("=" * 68)
    if FAILS:
        print("OVERALL: FAIL (%d)" % len(FAILS))
        for f in FAILS:
            print("  - %s" % f)
    else:
        print("OVERALL: PASS")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
