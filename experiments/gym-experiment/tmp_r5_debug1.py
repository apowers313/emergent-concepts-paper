"""Debug: fresh vs full lambda per channel. ASCII only."""
from src.graph import Ontology, Concept, ContextNode
from src.edges import BetaCount, NGSummary, ValueEdge
from src import merge as mg
from src.background import Background
from src.interfaces import ExtractorSpec, RelationSpec

bg = Background([ExtractorSpec(name="lum", lo=0.0, hi=1.0, sigma_f=0.05)],
                [RelationSpec(name="dist", lo=0.0, hi=10.0, sigma_f=0.1)])


def mk_edge(mu, n, sigma=0.05):
    ng = NGSummary.birth(mu, sigma)
    for _ in range(n - 1):
        ng.update(mu, sigma)
    return ValueEdge(presence=BetaCount(1.0 + n, 1.0), ng=ng, w_e=0.9)


o = Ontology()
for j in (1, 2):
    o.concepts[j] = Concept(concept_id=j)
inc = ContextNode(context_id=o.new_context_id())
o.contexts[inc.context_id] = inc
inc.scene_edges["lum"] = mk_edge(0.90, 2000)
inc.member_ladders[1] = [BetaCount(2001.0, 501.0)]
new = ContextNode(context_id=o.new_context_id())
o.contexts[new.context_id] = new
new.provenance = "split"
new.provenance_tick = 500
ng_mix = NGSummary.birth(0.85, 0.05)
for _ in range(14):
    ng_mix.update(0.85, 0.05)
for _ in range(5):
    ng_mix.update(0.10, 0.05)
new.scene_edges["lum"] = ValueEdge(presence=BetaCount(21.0, 1.0),
                                   ng=ng_mix, w_e=0.9)
new.member_ladders[1] = [BetaCount(21.0, 6.0)]

lam_full = mg.lambda_context_split_vs_pooled(o, inc, new, bg)
snap = mg.snapshot_context_basis(o, inc)
lam_fresh = mg.lambda_context_split_vs_pooled(o, inc, new, bg, snap, None)
print("full ", lam_full)
print("fresh", lam_fresh)

# per-channel decomposition
ea, eb = inc.scene_edges["lum"], new.scene_edges["lum"]
print("scene full ",
      mg._lambda_value_edge_pair(ea, eb, 0.05 ** 2, bg.log_p0("lum")))
print("scene fresh",
      mg._lambda_value_fresh(ea, eb, snap["scene"]["lum"], None,
                             0.05 ** 2, bg.log_p0("lum")))
la, lb = inc.member_ladders[1][0], new.member_ladders[1][0]
print("ladder full ", mg._lambda_beta_pair(la, lb))
print("ladder fresh", mg._lambda_beta_fresh(la, lb,
                                            snap["ladders"][1][0], None))
