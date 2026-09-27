# Run 2027-07-15-masa-unequal-weights

| | |
|---|---|
| opened | 2026-09-25T09:31:45+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-range-unequal-weights` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:35:53+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-range-unequal-weights
id: 2027-07-15-masa-unequal-weights
Lane: symbolic (frozen 2026-09-25 12:05, 15H WAVE 14).
Source: lane L2 draft 3.

WHY: the named residue of 2027-06-02-masa-fielded-range, whose general formula is for a UNIFORM field
lambda e_z on both sites. With site weights lambda_a != lambda_b the field term becomes lambda_a^2 p +
lambda_b^2 q (asymmetric), so the chord bound acquires two coefficients and the single modulus splits.

DELIVERABLES:
(1) The exact maximum, boundary and modulus for M = diag(s1,s2,s3) in SVD normal form with UNEQUAL per-site
    field weights on the third singular direction.
(2) The exact locus where the maximiser set collapses, and whether it is still a quadric.
(3) MANDATORY CONTROLS: the equal-weight formula of 2027-06-02-masa-fielded-range as the lambda_a = lambda_b
    slice; row (IA)'s 2 tau^2 <= 1; and the freeze's (3/5,1) datum with epsilon = 4/5, which has D = 16/41 and
    lives precisely here.

HONEST BOUNDARY: a declared box and a declared weight range only; the symmetric case is a control, not a
result; report min_i rho_i <= 0 never as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5/5 claims verified at symbolic scope, the criterion discharged; the asymmetric fielded range is decided exactly on the declared 567-data box by a convexity argument, with the quadric boundary and the collapse locus separated into its quadric and degeneracy parts
- the criterion discharged by: V1--V5 (symbolic scope): the reduction identity and the corner formula max(s1^2, a+b+s3^2) verified by 36855 exact rational inequalities; the quadric boundary and the modulus (a+b+s3^2-s1^2)/2 with its competitor; the equal-weight slice reproducing rows (HQ)/(IA); the collapse locus with 36 above-quadric degeneracy data; and the box arithmetic
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1--V5 frozen; G3 artifacts/out/UNEQ.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 V1--V5; G7 ar anchor --met

## What the run established

M = diag(s1,s2,s3) with unequal per-site field weights: F_max = max(s1^2, a+b+s3^2) by convexity, the boundary is the quadric lambda_a^2+lambda_b^2 = s1^2-s3^2, the modulus above it is (a+b+s3^2-s1^2)/2, and the collapse locus is that quadric's inside plus the s1 = s2 degeneracy set -- rows (HQ)/(IA) are its equal-weight slice.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
