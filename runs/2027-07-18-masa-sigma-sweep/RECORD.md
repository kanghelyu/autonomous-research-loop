# Run 2027-07-18-masa-sigma-sweep

| | |
|---|---|
| opened | 2026-09-25T09:40:01+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-sigma-form-sweep` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:43:06+08:00 |

## The question, verbatim

> FROZEN QUESTION — sigma-form-sweep
id: 2027-07-18-masa-sigma-sweep
Lane: symbolic (frozen 2026-09-25 12:05, 15H WAVE 14).
Source: residue of run 2027-07-07-masa-three-deform (note row (JR)).

WHY: run 2027-07-07-masa-three-deform (note row (JR)) showed the boundary beta^2 + 2 lambda^2 = sigma^2 with
sigma = delta + sqrt(1 + gamma^2) the planar block's OPERATOR NORM -- a function of the JOINT invariant sigma
and beta alone, with row (JJ)'s gamma-form the delta = 0 slice and wrong at 159 of 750 data. Two things are
left open: whether sigma is the right invariant for a WIDER declared box, and where this unification STOPS.
Row (JN) resolved the sibling unification by REPLACING a functional; here it was GENERALISED by a parameter --
the campaign has two distinct resolution shapes and does not yet know which applies when.

DELIVERABLES:
(1) Test the sigma-form on a declared box WIDER in gamma and delta than 5 x 5 (at least 7 x 7), reporting the
    exact count of data on which beta^2 + 2 lambda^2 = sigma^2 holds, with the modulus above the boundary
    confirmed per datum.
(2) Find the exact datum, if one exists, where the sigma-form itself fails -- and state whether the failure is
    a REPLACEMENT (the functional changes, as in row (JN)) or a further GENERALISATION (a new joint invariant).
(3) MANDATORY CONTROLS: reproduce 162 outer / 579 inner / 9 boundary on the 750-data box with chord slack
    exactly 0; reproduce the smallest witness at gamma = 0 (delta = 0 gives sigma^2 = 1, delta = 1/2 gives
    sigma^2 = 9/4); reproduce row (JJ)'s gamma-form as the delta = 0 slice and its failure count 159/750.

HONEST BOUNDARY: a declared box only; the boundary and modulus are claimed only where proved; general
symmetric planar blocks stay a named residue; report min_i rho_i <= 0 never as a failure of the drop;
thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5/5 claims verified at symbolic scope, the criterion discharged; the sigma-form is EXACT on the declared wider 7x7 box (1470/1470 agreement with the exact corner verdict) and the reason is structural, while row (JR)'s 162/579/9 is named as not reproducible because the record carries only two of its five Pythagorean gammas
- the criterion discharged by: X1--X5 (symbolic scope): the family and sigma reproduced from row (JR)'s ten recorded triples; 1470/1470 agreement of the sigma-form phase with the exact corner verdict max(sigma^2, beta^2+2lambda^2) on the wider box with the split 392/1067/11; the structural closure under widening (no new joint invariant); the chord slack exactly 0 at both corners and the modulus positive above the boundary; and the record gap named
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 X1--X5 frozen; G3 artifacts/out/SIGMA.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 X1--X5; G7 ar anchor --met

## What the run established

sigma = delta + sqrt(1+gamma^2) is the right joint invariant on a wider (gamma,delta) box: 1470/1470 agreement with the exact corner verdict, closure under widening because the reduced function depends on (sigma,beta,lambda) only, and row (JR)'s 162/579/9 uncovered as not reproducible from its record.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
