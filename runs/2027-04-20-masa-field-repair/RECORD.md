# Run 2027-04-20-masa-field-repair

| | |
|---|---|
| opened | 2026-09-25T01:05:40+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-field-repair-threshold` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:09:56+08:00 |

## The question, verbatim

> At the campaign's off-locus datum M0 = [[0,1,0],[1,0,0],[0,0,0]] the reduced functional is F = (n1^T M0 n2)^2, whose maximiser set is the positive-dimensional circle {(a, sigma_x a)}, and the drop conjunct fails there with maximal modulus c* = 0 exactly (run ar-run-masa-offlocus-drop-witness-modulus, this window) -- the campaign's first drop-failure witness. An independent derivation made in this window (lane L1's successor, exact sympy plus numerics) reports a repair threshold on the field box: with a uniform axis-aligned field h = lambda e_z the maximal modulus is c* = max(0, lambda^2 - 1/2), so the drop is REPAIRED exactly when |lambda| > 1/sqrt2, while the rank-one control gives c* = 1/2. Question: decide the repair threshold exactly rather than numerically. On the declared field box (the two-site datum M0 plus a uniform axis-aligned field of magnitude lambda along e_z; then a general declared field direction), derive the exact maximal modulus c*(lambda) at the maximiser, decide the exact threshold lambda_0 with its minimal polynomial, and decide whether c* is monotone in |lambda| (a refuting pair of declared values is the deliverable if it is not). Then decide the same for a general field direction h (not axis-aligned) on the declared box: state c*(h) exactly or give the exact threshold surface. The derivation must be exact arithmetic throughout and must reproduce, as controls, c* = 0 at lambda = 0 and c* = 1/2 on the rank-one coupling class. Deliverable: the exact c*(lambda) with its threshold, the monotonicity verdict, the general-direction statement or its obstruction, and the two controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the repair threshold is decided exactly: c*(lambda) = max(0, lambda^2 - 1/2) with threshold the positive root of 2x^2-1, certified without a grid by Cauchy-Schwarz and 2pq<=p+q; the general repair domain is the two stopping loci of field direction with exact obstruction certificates; 3/3 claims verified
- the criterion discharged by: V1, V2, V3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3 frozen; G3 artifacts/out/REPAIR.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 V1,V2,V3; G7 ar anchor --met

## What the run established

exact repair threshold 1/sqrt2 with c*=lambda^2-1/2, monotonicity verdict, threshold surface in field direction, both controls
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
