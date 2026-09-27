# Run 2027-07-25-masa-sigma-unequal

| | |
|---|---|
| opened | 2026-09-25T09:46:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-sigma-form-unequal-weights` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:02:31+08:00 |

## The question, verbatim

> FROZEN QUESTION — sigma-form-unequal-weights
id: 2027-07-25-masa-sigma-unequal
Lane: symbolic (frozen 2026-09-25 12:35, 15H WAVE 15).
Source: residue combining runs 2027-07-07-masa-three-deform (row (JR)), 2027-07-15-masa-unequal-weights (row (JT)) and 2027-07-18-masa-sigma-sweep (row (JW)).

WHY: three landed results of this window meet here and nothing has joined them. Row (JR)/(JW): the boundary
is beta^2 + 2 lambda^2 = sigma^2 with sigma the planar block's operator norm, a function of the JOINT
invariant sigma and beta alone. Row (JT): with UNEQUAL per-site field weights the boundary becomes the quadric
lambda_a^2 + lambda_b^2 = s1^2 - s3^2 and the modulus depends on the weights only through their SUM. Whether
the two survive TOGETHER -- an unequal-weight field on a general planar block -- is undecided.

DELIVERABLES:
(1) The exact boundary and modulus for UNEQUAL per-site weights on the three-deformation planar block, or the
    exact datum showing the two structures cannot be combined.
(2) Say whether the boundary is still a function of (sigma, beta, lambda_a^2 + lambda_b^2) alone.
(3) MANDATORY CONTROLS: row (JR)'s sigma-form and row (JW)'s 392/1067/11 as the equal-weight slices; row
    (JT)'s quadric and its s1 = s2 degeneracy set as the flat-block slice; chord slack exactly 0.

HONEST BOUNDARY: a declared box in all four parameters; each of the three cited laws is a CONTROL, not a
result; report min_i rho_i <= 0 never as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the unequal-weight law F_max = max(sigma^2, a+b+beta^2) is exact on the declared 6125-data box and reproduces rows (JR), (JW) and (JT) as controls on their own boxes
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4,C5 frozen; G3 artifacts/out/SGU.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1,C2,C3,C4,C5; G7 ar anchor --met

## What the run established

unequal per-site field weights on the three-deformation planar block: boundary a+b+beta^2 = sigma^2 (lambda_a^2+lambda_b^2 = sigma^2-beta^2), modulus (a+b+beta^2-sigma^2)/2, boundary a function of (sigma, beta, weight sum) alone; 1484/4598/43 on 6125 data; row (JW) 392/1067/11, row (JT) 72/18/477 with degeneracy 36 and the chord slack 0 reproduced
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
