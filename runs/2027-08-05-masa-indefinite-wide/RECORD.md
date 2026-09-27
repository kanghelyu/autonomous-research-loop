# Run 2027-08-05-masa-indefinite-wide

| | |
|---|---|
| opened | 2026-09-25T10:47:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-indefinite-box-widening` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:56:00+08:00 |

## The question, verbatim

> FROZEN QUESTION — indefinite-box-widening
id: 2027-08-05-masa-indefinite-wide
Lane: symbolic (frozen 2026-09-25 15:25, 15H WAVE 17).
Source: residue of run 2027-07-28-masa-indefinite (note row (KH)).

WHY: row (KH) confirmed row (KA)'s law SURVIVES indefinite planar blocks with sigma the operator norm, on a
declared box of blocks with RATIONAL eigenvalues, and corrected the split to 707/5377/41. An indefinite block
can have its operator norm attained on the NEGATIVE eigenvalue (max(|lam1|,|lam2|)), a case a rational-
eigenvalue box exercises only partly, and the boundary's behaviour when the two eigenvalues are equal in
MODULUS but opposite in sign is not examined.

DELIVERABLES:
(1) The law on a declared box that includes blocks with lam1 = -lam2 (operator norm attained on the negative
    eigenvalue) and blocks with a ZERO eigenvalue, or the exact datum where it fails.
(2) Say whether the boundary is still a function of (operator norm, beta, lambda_a^2 + lambda_b^2) alone there.
(3) MANDATORY CONTROLS: row (KH)'s corrected split 707/5377/41 and its 784 changed data on the delta = -1/2
    slice; the witness gamma=0, delta=-1/2, beta=1, a=b=0 with corners 1/4 and 9/4; chord slack exactly 0.

HONEST BOUNDARY: a declared box; the law is claimed only where proved; report min_i rho_i <= 0 never as a
failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the law and the boundary dependence both survive the widening: the exact reduction test holds at 627750 + 433500 declared cells with 0 violations on 7750 data split 707/7002/41, the box contains 875 lam1=-lam2 and 1750 zero-eigenvalue data, and 1980 groups by (sigma_op, beta, a+b) carry no two-class group
- the criterion discharged by: T1, T2, T3, T4, T5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 T1,T2,T3,T4,T5 frozen; G3 artifacts/out/IWB.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 T1-T5; G7 ar anchor --met

## What the run established

the (KA)/(KH) operator-norm law survives a box widened exactly to blocks with lam1 = -lam2 and zero eigenvalues: 7750 data split 707/7002/41, 1061250 exact cells with 0 violations, the boundary still a function of (operator norm, beta, a+b) alone, and all five controls reproduced
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
