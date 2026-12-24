"""gym_api: the gym-learner interface, implemented (arch Section 2).

CONTRACT STATEMENT (critic I5, IC-2): gyms MUST NOT define verification
tolerances or prediction confirm rules of their own. The single confirm
rule for the whole experiment is IC-2 (the used transform's Student-t
predictive vs the delta background, LLR > 0, threshold-free), applied by
the learner and by analysis.py -- never by a gym. A gym whose channel
violates the endowment assumption Delta_f <= sigma_f must declare the
actual step in ExtractorSpec/RelationSpec.quantization_step (None =
compliant); that field is the only sanctioned way to waive the
assumption, and analysis.py reports prediction success per channel so
waived channels stay auditable.

strip_and_shuffle below is the ONLY constructor of LearnerScene
(arch Section 6 guardrail): learner modules never import this module,
gyms/, harness, or analysis.

ASCII only. Python 3.10.
"""

from __future__ import annotations

from typing import Any

from .interfaces import (
    ExtractorSpec,
    GymScene,
    LearnerScene,
    LearnerToken,
    RelationObs,
    RelationSpec,
    TokenTruth,
)

NO_GYM_VERIFICATION_TOLERANCES = (
    "Gyms define no verification tolerances; IC-2 is the single confirm "
    "rule. Quantization waivers of Delta_f <= sigma_f are declared only "
    "via the machine-readable quantization_step registry field."
)


def strip_and_shuffle(
    scene: GymScene, rng: Any
) -> tuple[LearnerScene, list[TokenTruth]]:
    """GymScene -> (LearnerScene, shuffled ground-truth records).

    Removes ALL ground truth: object_id, kind, occlusion_level,
    context_label, events, lineage, true_state never reach the learner.
    Shuffles token order with the harness run RNG (rng is a seeded
    numpy.random.Generator) and remaps relation indices to the shuffled
    order, so positional order cannot leak identity across ticks
    (arch 2.4; the learner must do its own instance tracking).

    The returned TokenTruth list is aligned with the shuffled tokens
    (truth[k].idx == k) and is what the harness writes into truth.jsonl;
    true_next_features is left None here -- the harness fills it one
    tick later from the following GymScene.true_state (I2).
    """
    n = len(scene.objects)
    order = [int(k) for k in rng.permutation(n)] if n > 0 else []

    tokens: list[LearnerToken] = []
    truth: list[TokenTruth] = []
    for new_idx, old_idx in enumerate(order):
        obj = scene.objects[old_idx]
        tokens.append(LearnerToken(features=dict(obj.features)))
        truth.append(
            TokenTruth(
                idx=new_idx,
                object_id=obj.object_id,
                kind=obj.kind,
                occlusion_level=obj.occlusion_level,
                true_features=dict(scene.true_state.get(obj.object_id, {})),
                true_next_features=None,
            )
        )

    old_to_new = {old: new for new, old in enumerate(order)}
    relations = [
        RelationObs(i=old_to_new[r.i], j=old_to_new[r.j], name=r.name,
                    value=r.value)
        for r in scene.relations
    ]

    return LearnerScene(tokens=tokens, relations=relations,
                        valence=scene.valence), truth


def registry_by_name(
    specs: list[ExtractorSpec] | list[RelationSpec],
) -> dict[str, ExtractorSpec | RelationSpec]:
    """Name -> spec lookup; duplicate names are a gym defect."""
    out: dict[str, ExtractorSpec | RelationSpec] = {}
    for s in specs:
        if s.name in out:
            raise ValueError("duplicate registry name: " + s.name)
        out[s.name] = s
    return out


def range_of(spec: ExtractorSpec | RelationSpec) -> float:
    """R_f = hi - lo, the calibrated range (spec E1)."""
    return spec.hi - spec.lo


def quantization_waivers(
    specs: list[ExtractorSpec] | list[RelationSpec],
) -> list[str]:
    """Channels declaring Delta_f > sigma_f (I5 machine-readable
    waivers): these must be reported per channel by analysis.py and can
    never silently dominate a prediction verdict (IC-2, critic G2)."""
    return [
        s.name
        for s in specs
        if s.quantization_step is not None and s.quantization_step > s.sigma_f
    ]
