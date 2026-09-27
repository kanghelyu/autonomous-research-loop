# Run 2027-04-14-masa-zp-general

| | |
|---|---|
| opened | 2026-09-25T02:13:51+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-zP-rational-general-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:26:06+08:00 |

## The question, verbatim

> Row (BR) fixes the failure region of the certified graph family as {P > 0} with P = 12 b^2 - 25 a b - 12 a^2, whose zero set has the two branches b/a = (25 +- sqrt(1201))/24 -- so the degeneracy locus is cut out by an irreducible quadratic with no rational roots, and the campaign has examined its rational points only on that slice. Question: decide the rational points of the degeneracy locus for a GENERAL declared two-body coupling. For a declared box of couplings, give the defining polynomial of the degeneracy locus (or the eliminant that cuts it out), factor it over the rationals, and decide whether the locus has any rational point that is not on the rank-one locus -- giving the exact point with its certificate if one exists, and if none exists in the box, the box's exact counts and the factorisation that forbids it. This connects the thinness half to the campaign's arithmetic: state whether the failure region's boundary meets any declared datum exactly, and whether it can be met after a declared rational rescaling (a scaling family, with the exact parameter values that meet it, is the sharpest positive answer). Deliverable: the locus's polynomial with its rational factorisation, the rational-point verdict with exact coordinates or the boxed negative, and the scaling family's exact meeting parameters.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the general-coupling degeneracy locus is the rank-one variety cut out by nine irreducible 2x2 minors with dense rational points, and the failure boundary carries the exact rational point (13/10, 2/5, 3/2, 1) off the rank-one locus (residual 0, coupling rank 2) while the rescaling route is closed by homogeneity of degree four; the declared datum has E = 16504/25
- the criterion discharged by: Z1, Z2, Z3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Z1,Z2,Z3 frozen; G3 artifacts/out/ZP_RATIONAL.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 Z1,Z2,Z3; G7 ar anchor --met

## What the run established

Arithmetic verdict for the general-coupling degeneracy locus: nine irreducible minors with dense rational points, an exact rational boundary point off the factorising locus, and a homogeneity negative closing the rescaling route.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
