# Terminology cleanup: "co-activation" vs "spreading activation"

Status: PENDING -- flagged for a later cleanup pass (see author-rulings #9).
This is the worklist; the prose sources are NOT edited yet.

## The distinction

- SPREADING ACTIVATION = the mechanism. A shared node (feature, transform,
  context) sends activation to every concept with an edge to it, weighted by
  edge precision. It is part of recognition (MATCH), not a separate mechanism.
- CO-ACTIVATION = the resulting STATE: two or more concepts active at once.
  It arises in two settings:
  - GATHER: spread from ONE already-shared node to collect its sharers
    (used by reification -- e.g. all concepts with a red-edge).
  - COMPETITION: spread from an INPUT so several concepts light up and compete
    to explain it (the multi-match during recognition that abstraction reads;
    the activation gap below the winners = the Rosch discontinuity).

Rule of thumb: if a NODE does it ("the node co-activates its fillers", "gather
via co-activation", "co-activation from the shared node") it is the MECHANISM
-> should read "spreading activation". If a SET of concepts is in it ("the
co-activation set", "co-activate and compete") it is the RESULT -> "co-activation"
is correct.

## state doc (emergent-concepts-state-v3.8.md) -- the conflation lives here

### MECHANISM sense -- currently "co-activation", should be "spreading activation"
- 4.3A l.126 -- "answered by co-activation (spreading activation from the
  shared node lights up ... concepts with strong edges to it)". Prime case:
  the word is literally DEFINED as spreading activation here.
- 6B l.230 -- "the reified deliver-sanction node then co-activates exactly the
  enforcers" (a node spreading to its fillers).
- 9 l.278 -- "gather via co-activation".
- 9A l.295 -- "gather-set from co-activation".
- 12.16 l.518 -- "The reified transform node co-activates exactly its
  role-fillers".
- 13 l.552 -- "Depends on co-activation (not scanning) to supply the gather
  step".
- A10 l.69 -- "co-activation instead of search".
- A14 l.73 -- "co-activation over ontology search".

### RESULT sense -- "co-activation" is correct, leave as is
- 6A l.200 -- "tight, gapped co-activating set".
- 6A l.202 -- "tight+gapped co-activation".
- 6A l.204 -- "multiple existing concepts co-activate and compete ... that
  co-activation set is the candidate parent ... co-active set" (canonical).
- 6A l.217 -- "feature-based co-activation is available early".
- changelog l.28 / derived l.75 -- "parent discovery by co-activation",
  "co-activation discovery".
- 13 l.558 -- "Multiple co-active affordances".

### CHANNEL sense -- Commitment #1's coined term "co-activation channel"
Decide whether to rename to "spreading-activation channel" (it names a shared
node that spreads) or keep the coined term as-is.
- l.5, 6B l.228, 7 l.252, 12.17 l.520, 13 l.545, glossary l.564.

### MIXED / ambiguous -- reread in context when aligning
- 6A l.206 -- "which channel co-activates a group".
- 6B l.229 -- "ordinary co-activation abstraction".
- 6B l.235 -- "co-activate through those shared nodes".
- 12.11 l.508 -- "co-activation for parent discovery runs on shared features".

### Already correct ("spreading activation" = mechanism) -- no change
- 3 l.85, 4.6 l.140, 6A l.217, changelog l.28.

## emergent-concepts.tex -- clean

Uses "spreading activation" for the mechanism and does not overload
"co-activation": l.330 (Prediction), l.493 (Conceptual Recall). No change
needed unless we want to introduce "co-activation" for the result state
explicitly where the paper discusses abstraction.

## emergent architecture v9.py -- consistent with the result sense

Uses "co-activate / co-activating" for the RESULT (individuals competing for
one input during abstraction): l.16, l.253, l.768, and l.1050-1061
(maybe_acquire_abstraction), l.1211. Matches "co-activation = result"; keep.
