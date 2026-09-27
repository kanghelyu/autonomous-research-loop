# Run 2027-08-02-masa-direction-exact

| | |
|---|---|
| opened | 2026-09-25T10:51:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-exact-direction-maxima` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:56:28+08:00 |

## The question, verbatim

> FROZEN QUESTION — exact-direction-maxima
id: 2027-08-02-masa-direction-exact
Lane: symbolic (frozen 2026-09-25 15:25, 15H WAVE 17).
Source: residue of run 2027-08-01-masa-offaxis-family (note row (KJ)).

WHY: row (KJ) gives the six per-direction grid maxima as 12 (aligned) and ~11.4469, ~10.5927, ~9.3343,
~8.4314, 33/4 -- five of them NUMERICALLY. The machinery for an exact certificate already exists in row (JZ)
(elimination identity, Q' > 0, rational bracket, Sturm count) and in (KJ)'s quartic, so the five are decidable
exactly.

DELIVERABLES:
(1) Each of the five non-aligned maxima as an exact algebraic number, with its defining polynomial and a
    certificate of maximality (elimination identity plus a Sturm count or an isolating bracket).
(2) State whether the five are attained at u = -v and whether their defining polynomials are irreducible.
(3) MANDATORY CONTROLS: reproduce 12 aligned; reproduce the quartic W(r) with vanishing r^2 coefficient and
    its relation -(1/25) Q at row (JZ)'s witness; reproduce F(v,v) = F(-v,v) identically.

HONEST BOUNDARY: the six declared directions and the declared grid only; a numerical value may never be
reported as exact; report min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5/5 claims verified by the battery (verified=5 failed=0 open=0); the anchored criterion is discharged at symbolic strength
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/DEM.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

row (KJ)'s five non-aligned per-direction maxima are exact: 33/4 is rational and the four off-axis maxima are algebraic of degree 4, each named by its irreducible minimal polynomial in primitive integer form and pinned by a Sturm-unique rational bracket inside the value bracket of the unique positive root of the direction's quartic W; the minimiser is u = -v in every direction
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
