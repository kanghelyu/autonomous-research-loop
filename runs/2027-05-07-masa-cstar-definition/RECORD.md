# Run 2027-05-07-masa-cstar-definition

| | |
|---|---|
| opened | 2026-09-25T02:32:16+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-kernel-c-star-definition` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T03:35:37+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-kernel-c-star-definition
id: 2027-05-07-masa-cstar-definition
Lane: symbolic (kernel scope if reachable). Named NOT-DECIDED by the audit behind row (HC).

WHY: c* is used throughout the campaign as a ratio AT A MAXIMISER -- but (FU)'s T1 shows the same ratio is
UNBOUNDED at a centre that is not a maximiser (lim R = +oo, coefficient 504/2125). So the restriction to
maximisers is load-bearing for the definition, and that has never been stated as a definition-level claim.

DELIVERABLES:
(1) State the definition exactly: the quantifier order (inf_y at a maximiser x, versus inf over all pairs),
    and prove the two are or are not equal on the declared data.
(2) Prove that the ratio at a NON-maximiser is unbounded (or exhibit the exact bound) -- i.e. that the
    restriction in the definition is necessary rather than stylistic.
(3) Reconcile the definition with the rows that use it: (FT)'s dichotomy (positive modulus iff sigma_1 != sigma_2),
    (HD)'s attained minimum 0 and range [0,2) on C, and (GX)'s identically-zero modulus on the bisector.
(4) MANDATORY CONTROLS: (FU) T1's divergence at the non-maximiser centre with coefficient 504/2125; (HD)'s
    D = 32/25 at the attained minimum; (FT)'s box-A counts 64/17.
HONEST BOUNDARY: if the definition-level statement is only reachable at symbolic strength, say so and name the
kernel gap; the campaign's thm:generic line stays conditional throughout.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the definition-level statement is decided at symbolic strength: the two readings of the modulus differ by an infinite amount on the declared box, with exact witnesses and exact coefficients for both divergence directions
- the criterion discharged by: Q1, Q2, Q3, Q5 (symbolic scope); Q4 (finite, census recompute)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1-Q5 frozen; G3 artifacts/out/C_STAR_RATIO.json + C_STAR_RANGE.json + C_STAR_CENSUS.json; G4 ar verify verified=5 failed=0; G5 review/REVIEW.md; G6 Q1-Q5; G7 ar anchor --met (Q1,Q2,Q3,Q5)

## What the run established

the maximiser restriction in the definition of c* is load-bearing: on the declared M0 box reading (A) gives 0 attained while reading (B) gives -infinity; the (FU) T1 coefficient 504/2125 is reproduced and the numeral in row (FU) is identified as R(1/1000)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
