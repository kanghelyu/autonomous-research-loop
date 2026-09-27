# Run 2027-05-25-masa-connected-class

| | |
|---|---|
| opened | 2026-09-25T07:22:18+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-connected-graph-class` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:32:05+08:00 |

## The question, verbatim

> FROZEN QUESTION — connected-graph-class
id: 2027-05-25-masa-connected-class
Lane: symbolic.

WHY: Row (HP) decided the campaign's first CONNECTED four-site box (the path 1-2-3-4 with l_i M0 couplings,
J_23 != 0, 64 declared data): witnesses exist at all 64 data, the product identity c* = min_k c*_k holds IN
VALUE but fails IN STRUCTURE (diagonal circle dim 1 versus decoupled 2-torus dim 2). Its own stated boundary
is that other connected graphs, other couplings and fields are excluded. That class is the widening and it is
unclaimed.

DELIVERABLES:
(1) Declare a class of connected graphs (for example all trees on four sites, or the path with a different
    coupling placement) with the M0-type couplings, and decide for each graph whether the plateau witness
    exists, with exact counts per graph.
(2) Decide the VALUE/STRUCTURE split for the class: for which graphs the product identity holds in value,
    for which it fails in structure, with the exact witnessing datum in each case.
(3) MANDATORY CONTROLS: the path box's 64/64 witnesses and F = (l1+l2+l3)^2 reproduced; the decoupled
    box's 192 = 140 + 52 cited; the circle (dim 1) versus 2-torus (dim 2) structural witness; row (FQ)'s
    two-site M0 witness reproduced from the definitions.
HONEST BOUNDARY: a box statement is a box statement; name the graph class explicitly and do not generalise
past it.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the four claims passed every channel (verified=4 failed=0 open=0) and the anchored criterion is discharged: exact maximiser sets for the six declared graphs, the bipartite plateau criterion, the value/structure split with exact counts, and the four controls
- the criterion discharged by: Q1, Q2, Q3, Q4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1,Q2,Q3,Q4 frozen; G3 artifacts/out/CONNECTED_CLASS.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 Q1,Q2,Q3,Q4; G7 ar anchor --met

## What the run established

on the six connected four-site graphs with the uniform M0 coupling the drop conjunct fails at every declared datum (c*=0) by the two-point tie U,W, and the maximiser set is a positive-dimensional plateau exactly for the bipartite members: the plateau criterion is bipartiteness
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
