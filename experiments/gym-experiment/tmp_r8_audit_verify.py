# Round-8 adversarial audit: independent re-derivation of D5-table numbers
# from run artifacts (events.jsonl + report.md + ontology.json). Artifact
# reads only -- no learner replay (BUG-16 does not bite; PYTHONHASHSEED=0
# exported in the parent env anyway per discipline). ASCII only.
import json, os, re, sys
from collections import Counter, defaultdict

RUNS = {
    "gc-s1-pb": "runs/gridcreatures-s1-t20000-20260802-184242",
    "gc-s2-pb": "runs/r8-gridcreatures-s2-per-bucket",
    "gc-s3-pb": "runs/gridcreatures-s3-t20000-20260802-184301",
    "gc-s1-strict": "runs/r8-strict-gc-20k-s1",
    "mi-s1-strict": "runs/r8-strict-mi-20k-s1",
    "mi-s1-pb(r7)": "runs/r7-mi-20k-s1",
    "mule-s1-pb(r7)": "runs/r7-mule-20k-s1",
    "gc-s4-pb-50k(r7)": "runs/r7-gc-50k-s4-solo",
    "gc-s1-r6": "runs/r6-gridcreatures-s1",
    "gc-s2-r6": "runs/r6-gridcreatures-s2",
    "gc-s3-r6": "runs/gridcreatures-s3-t20000-20260802-094502",
    "mi-s1-r6": "runs/mule-insight-s1-t20000-20260802-094516",
}

def scan(tag, d):
    out = {"tag": tag, "dir": d}
    cfg = json.load(open(os.path.join(d, "config.json")))
    out["gym"] = cfg.get("gym_name")
    out["seed"] = cfg.get("gym_seed")
    out["ticks"] = cfg.get("ticks")
    out["mode"] = cfg.get("config_mode")
    out["dedup"] = cfg.get("dedup_mode", "(pre-switch=per-bucket)")
    ticks = cfg.get("ticks") or 20000
    q = ticks // 4
    ev_counts = Counter()
    fires = []
    ctx_fires = 0
    verdicts = Counter()
    bif_ticks = []
    merges = 0
    nov_ticks = []
    last_tick = 0
    with open(os.path.join(d, "events.jsonl")) as f:
        for line in f:
            try:
                e = json.loads(line)
            except Exception:
                continue
            k = e.get("ev") or e.get("kind") or e.get("event") or e.get("type")
            t = e.get("tick", 0)
            if t and t > last_tick:
                last_tick = t
            if k is None:
                continue
            ev_counts[k] += 1
            if k == "monitor_fired":
                fires.append(t)
            elif k == "context_monitor_fired":
                ctx_fires += 1
            elif k == "rearbitration":
                verdicts[e.get("verdict", e.get("outcome", "?"))] += 1
            elif k == "bifurcation":
                bif_ticks.append(t)
            elif k == "merge":
                merges += 1
            elif k == "novelty_won":
                nov_ticks.append(t)
    out["last_tick"] = last_tick
    out["fires"] = len(fires)
    out["fires_by_quarter"] = [sum(1 for t in fires if q*i < t <= q*(i+1)) for i in range(4)]
    out["ctx_detector_fires"] = ctx_fires
    out["rearb"] = dict(verdicts)
    out["bifurcations"] = len(bif_ticks)
    out["merges"] = merges
    out["novelty_won"] = len(nov_ticks)
    # ontology
    op = os.path.join(d, "ontology.json")
    if os.path.exists(op):
        try:
            onto = json.load(open(op))
            cs = onto.get("concepts", [])
            xs = onto.get("contexts", [])
            def alive(n):
                if isinstance(n, dict):
                    return n.get("alive", n.get("live", True)) and not n.get("absorbed_into")
                return True
            out["live_concepts"] = sum(1 for c in cs if alive(c))
            out["live_contexts"] = sum(1 for c in xs if alive(c))
        except Exception as ex:
            out["onto_err"] = str(ex)
    else:
        out["live_concepts"] = None
    # report verdicts
    rp = os.path.join(d, "report.md")
    if os.path.exists(rp):
        txt = open(rp).read()
        vs = {}
        for m in re.finditer(r"^- ([A-Z -]+(?:IN-SCOPE|NOT BEATEN|FAILURE|[A-Z]+)?): (OK|FAIL)", txt, re.M):
            vs[m.group(1).strip()] = m.group(2)
        out["verdict_rows"] = vs
        m = re.search(r"\| ari \| ([0-9.]+) \| ([0-9.]+) \| ([0-9.]+) \|", txt)
        if m:
            out["ari"] = float(m.group(1)); out["kmeans_ari"] = float(m.group(2))
        m = re.search(r"\| purity \| ([0-9.]+) \| ", txt)
        if m: out["purity"] = float(m.group(1))
        m = re.search(r"\| inverse_purity \| ([0-9.]+) \| ", txt)
        if m: out["inv_purity"] = float(m.group(1))
        m = re.search(r"final-quarter success ([0-9.]+)", txt)
        if m: out["pred_final_q"] = float(m.group(1))
        m = re.search(r"cumulative success ([0-9.]+)", txt)
        if m: out["pred_cum"] = float(m.group(1))
        m = re.search(r"(\d+) concepts for (\d+) true kinds", txt)
        if m: out["n_concepts_rpt"] = int(m.group(1))
        m = re.search(r"speed \| ([0-9.]+) \| ([0-9.]+) \| yes", txt)
        if m: out["speed_final_q"] = (float(m.group(1)), float(m.group(2)))
        m = re.search(r"channels won (\d+) / lost (\d+) / tied (\d+)", txt)
        if m: out["chan_wlt"] = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        m = re.search(r"(\d+) effective contexts / (\d+) labels", txt)
        if m: out["eff_contexts"] = (int(m.group(1)), int(m.group(2)))
    return out

def main():
    only = sys.argv[1:] or list(RUNS)
    for tag in only:
        d = RUNS[tag]
        if not os.path.isdir(d):
            print(tag, "MISSING DIR", d); continue
        r = scan(tag, d)
        print(json.dumps(r, indent=1))

if __name__ == "__main__":
    main()
