# Run 2027-04-30-masa-dim-law-d3

| | |
|---|---|
| opened | 2026-09-25T02:07:09+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-maximiser-dimension-d3` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:11:07+08:00 |

## The question, verbatim

> Row (GP) proves a dimension law for the off-locus maximiser set on the declared diagonal box at coupling dimension 2: dim(maximiser set) = 2 on the rank-one locus, 1 on the bisector {sigma_1 = sigma_2 > 0}, and 0 (an isolated pair) exactly when sigma_1 > sigma_2, with the counts 6 degenerate against 4 isolated of 10; the rank-one locus being uniformly degenerate is why off-locus maximisers are isolated more often but not always. Question: DOES THAT LAW SURVIVE COUPLING DIMENSION 3? Declare the box explicitly -- diagonal couplings diag(s_1,s_2,s_3) over a declared exact set of spectra with declared orderings, unit Bloch axes, field data declared -- and decide dim(maximiser set) per datum, then state the law in terms of the MULTIPLICITY PATTERN of the singular values: the generic case (all distinct, dim 0 with an isolated pair), the two-fold cases (s_1 = s_2 != s_3, s_2 = s_3, s_1 = s_3), the fully degenerate case, and the rank-one and rank-two loci, with the exact dimension in each case. If some multiplicity pattern does NOT have a single dimension across the box, say so and exhibit two data with the same multiplicity pattern and different dimensions -- that is the finding. Mandatory controls: the d = 2 law must be reproduced as the restriction s_3 = 0; the rank-one locus must be uniformly degenerate; and the per-stratum counts must be exact integers. Deliverable: the declared box, the per-datum dimensions, the law in terms of the multiplicity pattern (or the exhibited obstruction), the exact counts, and the controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the d=2 dimension law survives and generalises: dim(maximiser set) = k - 1 with k the multiplicity of sigma_max, in every dimension, with the zero matrix the single exception (dim 4); the rank-one locus is ISOLATED (k=1, dimension 0, the four points (+-u,+-v)) which REFUTES the sibling run rank-one sentence and this freeze own mandatory control, both corrected with exact witnesses and an erratum filed on the sibling; the d=2 bisector and generic sentences are reproduced; 3/3 claims verified
- the criterion discharged by: V1, V2, V3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3 frozen; G3 artifacts/out/DIMLAW3.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 V1,V2,V3; G7 ar anchor --met

## What the run established

dimension-free law dim = k-1 with the zero matrix as the single exception; the rank-one control refuted and corrected; exact per-stratum counts
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
