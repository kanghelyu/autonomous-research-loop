# Run 2027-04-01-masa-degeneracy-degree

| | |
|---|---|
| opened | 2026-09-25T01:15:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-degeneracy-locus-degree-two-degree` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:19:17+08:00 |

## The question, verbatim

> Row (CH) proved the drop half for the non-regular families at their TRUE maximisers, and the two-degree class (row (DG), run ar-run-masa-degeneracy-locus-two-degree) carries the degeneracy locus in a one-parameter reduction whose factors enter through the two-degree compatibility factorisation (d_2 - d_1)(4 beta - 3 alpha). Question: compute the degeneracy locus's DEGREE on the two-degree class -- i.e. for the two-degree class's own polynomial system (state it), the degree of the locus cut out by the degeneracy conditions, its factorisation into irreducible components with the degree of each, and the component that is the binding locus for the drop modulus. Test the result against the campaign's known objects: the failure region {P > 0} with P = 12 b^2 - 25 a b - 12 a^2, whose zero set has the two branches b/a = (25 +- sqrt(1201))/24, and the zz slice's degree-one eliminant. Report exact factorisations, exact degrees and the declared box. If the locus is reducible with a component that is not a hypersurface, say so with its dimension. Deliverable: the polynomial system, the exact factorisation with per-component degrees, the binding component, and the two consistency checks against P and the zz slice.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the two-degree degeneracy locus has an exact degree and factorisation: a degree-3 stability divisor with three hyperplane components (intersections of dimensions 3,3,3,2 not components, so no component fails to be a hypersurface) and the degree-2 margin quadric Z(P) irreducible over Q and splitting over Q(sqrt(1201)) into two lines; the drop modulus binds on Z(P) and not on the rational branch 4b=3a, and both consistency checks pass
- the criterion discharged by: G1, G2, G3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 G1,G2,G3 frozen; G3 artifacts/out/DEGENERACY_DEGREE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 G1,G2,G3; G7 ar anchor --met

## What the run established

Computes the degree and per-component factorisation of the two-degree degeneracy locus, names the binding component for the drop modulus as the quadric Z(P) rather than the rational branch, and reconciles the printed constants of rows (BB)/(BO) as a normalisation factor.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
