# Run 2027-07-28-masa-indefinite

| | |
|---|---|
| opened | 2026-09-25T10:19:01+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-indefinite-planar-boundary` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:28:55+08:00 |

## The question, verbatim

> FROZEN QUESTION — indefinite-planar-boundary
id: 2027-07-28-masa-indefinite
Lane: symbolic (frozen 2026-09-25 14:05, 15H WAVE 16).
Source: residue of run 2027-07-21-masa-planar-block (note row (KB)).

WHY: row (KB) showed sigma in the planar-block boundary is the block's OPERATOR NORM -- for an indefinite
2x2 block that is max(|lambda_1|,|lambda_2|), NOT the larger eigenvalue that rows (JR)/(JW)/(KA) had named --
and it verified the reduction on 315 general blocks including indefinite ones. What is NOT decided is whether
the REST of the boundary formula survives on indefinite blocks: (KA)'s beta^2 + 2 lambda^2 = sigma^2 was
derived for the declared families, and the flat-block slices of rows (JT)/(KA) were all positive-semidefinite.

DELIVERABLES:
(1) The exact maximum, boundary and modulus for a general INDEFINITE planar block with unequal per-site
    weights, or the exact datum where the (KA) formula fails.
(2) Say whether the boundary is still a function of (operator norm, beta, lambda_a^2 + lambda_b^2) alone.
(3) MANDATORY CONTROLS: row (KB)'s 315-block box and its witness at gamma = 0, delta = -1/2 (operator norm
    3/2 against the larger eigenvalue 1/2, with the pair (1,-1,0)/sqrt2 giving F = 9/4 against the axis 1);
    row (KA)'s 6125-data split 1484/4598/43 and its sigma-form as the PSD slice.

HONEST BOUNDARY: a declared box; each cited law is a CONTROL, not a result; report min_i rho_i <= 0 never as a
failure of the drop; thm:generic stays conditional on (RH).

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
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/IPB.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

row (KA)'s 6125-data split is reproduced under its own scalar (1484/4598/43) and corrected with the operator norm to 707/5377/41, all 784 changes on the indefinite delta=-1/2 slice; the law max(sigma^2,a+b+beta^2) survives indefinite blocks and the weights enter only through their sum
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
