# Run 2027-04-09-masa-offlocus-radius

| | |
|---|---|
| opened | 2026-09-25T01:55:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-perturbation-radius` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:58:06+08:00 |

## The question, verbatim

> Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) made the determinant variety the boundary of the factorising class: the per-term charge exists if and only if every 2x2 minor of the coupling matrix vanishes. Question: how far off that locus does the DROP survive -- i.e. is there an explicit radius in the coupling-matrix space within which the drop conjunct of equation (eq:drop) still holds at the maximiser, even though the per-term charge is unavailable? For a declared box of couplings containing both rank-one and rank-two matrices, compute for each datum the exact quantity that measures the distance from the rank-one locus (state it precisely: the largest 2x2 minor, the second singular value, or a declared norm of the antisymmetric part) and the exact maximal drop modulus, then state the largest radius r such that every datum with that distance below r admits a positive modulus. If no positive radius exists in the box, the deliverable is the exact datum witnessing it (two data at the same distance with opposite verdicts, or a sequence approaching the locus whose moduli tend to zero, with its rate). Report the exact radius (or its absence) and the box. Deliverable: the distance measure, the exact radius or the refuting sequence, the per-datum table, and the modulus's behaviour along the sequence.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the radius question is decided in the NEGATIVE: no positive radius exists in the rank-one (largest 2x2 minor) distance, because the failure locus is the repeated-top-singular-value variety which meets the rank-one locus only at the origin; refuted by a same-distance pair with opposite verdicts (diag(c,c,0) vs diag(2c,c/2,0), both largest minor c^2) and by a sequence whose moduli are identically 0 (rate 0); the per-datum census is 9 positive against 4 zero; 3/3 claims verified
- the criterion discharged by: P1, P2, P3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1,P2,P3 frozen; G3 artifacts/out/RADIUS.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 P1,P2,P3; G7 ar anchor --met

## What the run established

no positive radius in the rank-one distance; same-distance pair and rate-0 sequence; the verdict is decided by the top singular value multiplicity, not the distance
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
