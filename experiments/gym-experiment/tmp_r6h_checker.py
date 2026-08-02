"""Round-6 SMALL-RUN HEALTH CHECKER (author directive 1; round-6 brief).

Matrix: 1000-tick --config as-written runs, seeds 1 and 2, of
gridcreatures / objectworld / mule / mule-insight, plus one determinism
twin per gym (twin of seed 1): runs r6h-<short>-1000-s<seed>[-det].

HARD checks (any failure -> overall FAIL):
  1. completion (ticks 1..1000 contiguous; no truncation flag);
  2. zero phantom-context commits (temporal census + dump membership);
  3. zero stale keys (member ladders, relation-edge endpoints/args,
     dangling rel_ids, successor keys);
  4. zero NaN/Inf (ontology.json + metrics.jsonl + events.jsonl);
  5. determinism twins byte-identical (events.jsonl + ontology.json);
  6. event schemas exact (fields == src.interfaces dataclasses,
     lam -> lambda rename honored; no unknown event types);
  7. no invented-mechanism events (R6-C-2..4): zero scene/scene_delta
     edge_acquired, zero context_rearbitration, zero context_merge,
     zero scene edges in dumped contexts, config_mode recorded
     as-written at both levels;
  8. analysis renders: report.md present with the round-5 context
     rows AND the new round-6 phase-conditioned section (required for
     gc/ow where >= 2 phases exist; for mule/mi the section is
     correctly absent by the >= 2-phase rendering rule and the
     prediction_phase_split key must still exist in metrics.jsonl);
  9. timeline + relationships dumps well-formed (round-5 fidelity
     structures still live).

EXPECTED AS-WRITTEN BEHAVIOR, reported INFORMATIONALLY (per the
round-6 brief these are NOT failures): GC context re-lock (day/night
blob, birth rate not falling); OW context accumulation without merges
(spec 4.2: "contexts currently have no merge machinery"); mule kind
not pooled after absence (R5-S-4 re-encounter regime, decision D3);
mule-insight long chains / 8 live concepts.

Usage: python3 tmp_r6h_checker.py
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

TICKS = 1000

FORBIDDEN_EDGE_KINDS = {"scene", "scene_delta"}
FORBIDDEN_EVS = {"context_rearbitration", "context_merge"}

FAILS = []


def fail(run, msg):
    FAILS.append("%s: %s" % (run, msg))
    print("    FAIL %s" % msg)


def ok(msg):
    print("    ok   %s" % msg)


def info(msg):
    print("    INFO %s" % msg)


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


# --- hard checks ----------------------------------------------------------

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


def check_config_mode(run):
    cfg = json.load(open(os.path.join(RUNS, run, "config.json")))
    good = (cfg.get("config_mode") == "as-written"
            and cfg.get("learner", {}).get("mode") == "as-written")
    if good:
        ok("config_mode recorded as-written (top-level + learner.mode)")
    else:
        fail(run, "config_mode not as-written: top=%r learner=%r"
             % (cfg.get("config_mode"), cfg.get("learner", {}).get("mode")))


def check_phantom(run, evs, dump):
    minted, absorbed = set(), set()
    phantom_never = phantom_dead = 0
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
        fail(run, "metrics.jsonl missing")
    hits_e = nan_scan(evs)
    if hits or hits_e:
        fail(run, "NaN/Inf: dump+metrics=%d events=%d sample=%s"
             % (len(hits), len(hits_e), (hits + hits_e)[:3]))
    else:
        ok("NaN/Inf: none in dump, metrics, events")


def check_events_wellformed(run, evs):
    unknown = Counter()
    mismatch = Counter()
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
            mismatch["%s: missing=%s extra=%s"
                     % (tag, sorted(want - got), sorted(got - want))] += 1
        t = e.get("tick")
        if t is None or not isinstance(t, int):
            nulltick += 1
    if unknown or mismatch or nulltick:
        fail(run, "event well-formedness: unknown=%s field-mismatch=%s "
             "bad-tick=%d" % (dict(unknown), dict(mismatch), nulltick))
    else:
        ok("events well-formed: %d events, %d types, exact field match"
           % (sum(seen.values()), len(seen)))
    return seen


def check_no_invented(run, evs, dump):
    forb = Counter()
    for e in evs:
        tag = e["ev"]
        if tag in FORBIDDEN_EVS:
            forb[tag] += 1
        if (tag == "edge_acquired"
                and e.get("edge_kind") in FORBIDDEN_EDGE_KINDS):
            forb["scene_edge_acquired"] += 1
    n_scene = 0
    for k, node in (dump.get("contexts") or {}).items():
        if isinstance(node, dict):
            n_scene += len(node.get("scene_edges") or {})
            n_scene += len(node.get("scene_delta_edges") or {})
    if forb or n_scene:
        fail(run, "invented-mechanism traces: events=%s scene-edges-in-"
             "dump=%d" % (dict(forb), n_scene))
    else:
        ok("no invented-mechanism events; no scene edges in dump")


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
            if not (e["reason"] == "rearbitration"
                    and e["tick_start"] >= prev_end - 1):
                bad_order += 1
        if e["reason"] not in ("start", "context_transition",
                               "relationship_change", "rearbitration"):
            bad_reason += 1
        reasons[e["reason"]] += 1
        prev_end = e["tick_end"]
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
    if bad_args or bad_fields:
        fail(run, "relationships: bad_args=%d bad_fields=%d of %d"
             % (bad_args, bad_fields, len(rels)))
    else:
        ok("relationships registry: %d nodes well-formed, args are "
           "known concepts" % len(rels))


def check_analysis(run, needs_phase_table):
    path = os.path.join(RUNS, run, "report.md")
    try:
        text = open(path).read()
    except FileNotFoundError:
        fail(run, "report.md missing")
        return
    needles = [
        "CONTEXT IN-SCOPE",
        "re-match consistency",
        "DESCRIPTIVE: context ARI",
    ]
    missing = [n for n in needles if n.lower() not in text.lower()]
    if missing:
        fail(run, "report.md missing round-5 context rows: %s" % missing)
    else:
        ok("report.md renders round-5 context rows")
    has_table = "Phase-conditioned prediction, final quarter" in text
    # metrics key must exist regardless of table rendering
    key_seen = False
    n_phases = None
    try:
        for row in load_jsonl(run, "metrics.jsonl"):
            ps = row.get("prediction_phase_split")
            if ps is not None:
                key_seen = True
                chans = ps.get("by_channel_phase") or ps
                phs = set()
                for k, v in (chans.items()
                             if isinstance(chans, dict) else []):
                    if isinstance(v, dict):
                        phs.update(v.keys())
                    else:
                        phs.add(k)
                n_phases = len(phs)
    except FileNotFoundError:
        pass
    if not key_seen:
        fail(run, "prediction_phase_split absent from metrics.jsonl")
    else:
        ok("prediction_phase_split present in metrics.jsonl")
    if needs_phase_table and not has_table:
        fail(run, "phase-conditioned table missing from report.md "
             "(gym has >= 2 phases)")
    elif needs_phase_table:
        ok("phase-conditioned prediction table rendered")
    else:
        if has_table:
            info("phase table rendered (single-label gym grew >= 2 "
                 "phases?)")
        else:
            ok("phase table correctly absent (single-phase gym, "
               ">= 2-phase rendering rule)")


# --- informational (expected as-written behavior) -------------------------

def truth_tokens_by_tick(run):
    out = {}
    for t in load_jsonl(run, "truth.jsonl"):
        out[t["tick"]] = t
    return out


def info_gc_context(run, evs, dump):
    truth = truth_tokens_by_tick(run)
    ctx_alias = alias_map(dump, "contexts")
    per_ctx = defaultdict(Counter)
    for e in evs:
        if e["ev"] != "context_matched":
            continue
        t = truth.get(e["tick"])
        if t is None:
            continue
        lab = t.get("context_label")
        phase = lab.split("-")[0] if lab else lab
        per_ctx[resolve(ctx_alias, e["context_id"])][phase] += 1
    births = [e["tick"] for e in evs if e["ev"] == "context_acquired"]
    win = Counter(t // 250 for t in births)
    live = sorted(int(k) for k, v in dump["contexts"].items()
                  if v.get("alias_of") is None)
    heavy = sorted(per_ctx.items(), key=lambda kv: -sum(kv[1].values()))[:4]
    info("EXPECTED GC re-lock face: %d live contexts; births per "
         "250-tick window %s" % (len(live), [win.get(i, 0)
                                             for i in range(4)]))
    for cid, ctr in heavy:
        info("  ctx %d census %s" % (cid, dict(ctr)))


def info_ow_context(run, evs, dump):
    births = sum(1 for e in evs if e["ev"] == "context_acquired")
    merges = sum(1 for e in evs if e["ev"] == "context_merge")
    live = sum(1 for v in dump["contexts"].values()
               if v.get("alias_of") is None)
    traj = [(e["tick"], e["n_contexts"]) for e in evs
            if e["ev"] == "tick_summary" and e["tick"] % 250 == 0]
    info("EXPECTED OW accumulation (no merge machinery as written): "
         "births=%d merges=%d live=%d traj=%s"
         % (births, merges, live, traj))


def info_mule(run, evs, dump, gym):
    truth = truth_tokens_by_tick(run)
    chain_commits = Counter()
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
        concept_by_obj[tok["object_id"]][e["concept_id"]] += 1
    lens = sorted(chain_commits.values())
    med = lens[len(lens) // 2] if lens else 0
    con_alias = alias_map(dump, "concepts")
    glider_con = Counter()
    for oid, ctr in concept_by_obj.items():
        if oid.startswith("glider"):
            for cid, n in ctr.items():
                glider_con[resolve(con_alias, cid)] += n
    tot = sum(glider_con.values())
    top = (glider_con.most_common(1)[0][1] / tot) if tot else 0.0
    live = sum(1 for v in dump["concepts"].values()
               if v.get("alias_of") is None)
    info("%s: chains n=%d median=%d max=%d; live concepts=%d; "
         "glider top-concept share %.3f over %d concepts"
         % (gym, len(lens), med, lens[-1] if lens else 0, live, top,
            len(glider_con)))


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


def main():
    matrix = [
        ("gc", "r6h-gc-1000-s1"), ("gc", "r6h-gc-1000-s2"),
        ("ow", "r6h-ow-1000-s1"), ("ow", "r6h-ow-1000-s2"),
        ("mule", "r6h-mule-1000-s1"), ("mule", "r6h-mule-1000-s2"),
        ("mi", "r6h-mi-1000-s1"), ("mi", "r6h-mi-1000-s2"),
    ]
    all_seen = Counter()
    for gym, run in matrix:
        print("=" * 68)
        print("RUN %s (%s)" % (run, gym))
        evs = load_jsonl(run, "events.jsonl")
        dump = load_dump(run)
        check_completion(run, evs, dump)
        check_config_mode(run)
        check_phantom(run, evs, dump)
        check_stale_keys(run, dump)
        check_nan(run, evs, dump)
        all_seen += check_events_wellformed(run, evs)
        check_no_invented(run, evs, dump)
        check_timeline(run, dump)
        check_relationships(run, dump)
        check_analysis(run, needs_phase_table=(gym in ("gc", "ow")))
        if gym == "gc":
            info_gc_context(run, evs, dump)
        elif gym == "ow":
            info_ow_context(run, evs, dump)
        else:
            info_mule(run, evs, dump, gym)
    print("=" * 68)
    print("DETERMINISM TWINS")
    for a in ("r6h-gc-1000-s1", "r6h-ow-1000-s1", "r6h-mule-1000-s1",
              "r6h-mi-1000-s1"):
        b = a + "-det"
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
