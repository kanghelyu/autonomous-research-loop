# Run 2026-12-07-masa-adversary-drop-failure

| | |
|---|---|
| opened | 2026-09-24T16:03:51+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-drop-failure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:40:26+08:00 |

## The question, verbatim

> Declare the box first, then search for one thing only: a drop-failure witness — a datum together with a point `y` at which `F(y) > F(x) − c Σ_i (1 − (x_i·y_i)²)` for a maximiser `x` and the largest constant `c` that datum admits. Box A: `n = 3` sites, general traceless couplings with entries in `{0,1,2}`, field components in `{0,1,2,3}`, exact rational arithmetic. Box B: the true maximisers of the non-regular certified families (the chain and the star). Report, for each box: the box itself, the exact number of maximisers inspected, the largest `c` attained at each, and every witness with its exact rational margin. A negative result is a result: state the box and the counts, and do not write "no counterexample exists" beyond them.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the declared Box A census closed exactly with the vertex tie criterion (59022 drop-failure witnesses, 0 data below the delta/3 separation) and the declared Box B rational pool closed exactly; 3/3 claims verified
- the criterion discharged by: S1, S2, S3 (finite and symbolic scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1,S2,S3 frozen; G3 artifacts/out/BOXA.json,artifacts/out/BOXASEP.json,artifacts/out/BOXB.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 S1,S2,S3; G7 ar anchor --met

## What the run established

Exact census of the declared n=3 Box A (263169 data): 204147 unique-maximiser data carry the drop with exact pool constant in [1/3,35/3] and 59022 have two or more maximising axis triples with the largest admitted modulus exactly 0 and an exact rational witness each; the two strata are cross-tabulated and 188676 data have min rho <= 0 while carrying the drop; Box B (chain and star, declared rational pool) has no drop failure
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
