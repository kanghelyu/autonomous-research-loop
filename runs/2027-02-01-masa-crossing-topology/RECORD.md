# Run 2027-02-01-masa-crossing-topology

| | |
|---|---|
| opened | 2026-09-24T18:35:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-crossing-locus-topology` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:39:09+08:00 |

## The question, verbatim

> Row (DB) (run `ar-run-masa-failure-boundary-components`) identifies the crossing locus with the cubic discriminant `Delta(T,D,E) = 0` and proves that on the declared chamber the boundary is always the `i = max` component. Decide the topology of `{Delta = 0}`: is it irreducible as a real surface, what is its singular locus, and what is its exact intersection with the chamber `|g_3|` a strict maximum? Give exact parametric data for each real branch, and decide whether the chamber's `Delta = 0` locus can ever touch the maximal component (which would be a labelling failure) or is provably confined to the non-maximal eigenvalues.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (C1,C2,C3) passed every verification channel at symbolic strength; the crossing locus is an irreducible weighted cone, its singular locus is exactly the triple-root curve, and the chamber's crossing locus is {g1 = 0} with the tie between non-maximal eigenvalues, so no labelling failure is possible on the chamber
- the criterion discharged by: C1, C2, C3 (symbolic scope; exact channel scripts/clt_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/CLT.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

The topology of the crossing locus {Delta = 0} with Delta(T,D,E) = T^2D^2 - 4D^3 - 4T^3E - 27E^2 + 18TDE, the discriminant of s^3 - Ts^2 + Ds - E equal to prod_{i<j}(s_i-s_j)^2. (a) Delta is IRREDUCIBLE over Q[T,D,E] (a single irreducible factor) and WEIGHTED-HOMOGENEOUS of degree 6 for the weights (1,2,3) on (T,D,E), so {Delta = 0} is ONE real branch -- the weighted cone over its projectivised base, not a union -- and it is exactly the tie locus of two eigenvalues. (b) Solving Delta = 0 together with grad Delta = 0 gives the SINGLE condition {D = T^2/3, E = T^3/27}, i.e. the triple-root curve {(T,D,E) = (3s,3s^2,s^3)}, on which the cubic is the perfect cube (x - s)^3: that is the WHOLE singular locus and the cone is smooth away from it. (c) On the declared chamber G = diag(g1,0,g3) with |g3| a strict maximum the eigenvalues are (g3^2, g1^2, 0), so E = det = 0 and Delta|chamber = g1^4 g3^4 (g1^2 - g3^2)^2 EXACTLY; hence the intersection is exactly {g1 = 0}, and there the tied eigenvalues are g1^2 = 0 and the middle 0 -- BOTH NON-MAXIMAL. (d) Exact data: on the chamber diag(0,0,2) has s = (4,0,0) with Delta = 0 and diag(1,0,2) has s = (4,1,0) with Delta = 144; every TOP-pair tie -- diag(2,0,2) with s = (4,4,0), diag(3,0,3) with s = (9,9,0) -- has |g1| = |g3| and lies OUTSIDE the chamber, exactly the exclusion the strict-maximum condition makes; row (DB)'s diag(1,-1,2) has s = (4,1,1), Delta = 0 with a non-maximal tie, and is a wider-family datum. CONCLUSION: the chamber's crossing locus is provably confined to the non-maximal eigenvalues, the maximal eigenvalue is simple throughout the chamber, and NO LABELLING FAILURE is possible there
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
