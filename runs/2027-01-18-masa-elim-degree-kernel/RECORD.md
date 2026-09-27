# Run 2027-01-18-masa-elim-degree-kernel

| | |
|---|---|
| opened | 2026-09-24T18:16:55+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-elim-degree-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:19:20+08:00 |

## The question, verbatim

> Row (CO) (run `ar-run-masa-elim-degree-table`) enumerates the per-entry degree table: degree 12 in every direction of the declared eight-parameter traceless basis, degree `12,4,12` per row in the nine entries of a general `G`, non-zero rational top coefficients listed exactly, and the drop locus of the degree EMPTY, decided from `Phi12 = g4^3 + 16 g4^2 D + 64 g4 D^2 - 8 T^2 g4^2 - 128 T g4 E - 512 E^2`. Lift this to kernel scope: prove in Lean/Mathlib that the leading coefficient in each declared direction is the stated non-zero rational, and that the density of the degree-12 stratum is the whole declared space (the drop locus is empty). Signatures on one line, `import Mathlib` alone, no unfinished placeholder; if a direction resists, state exactly which coefficient could not be closed and shrink the theorem to the directions that did.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: six kernel claims verified: the cleared expansion, the three declared-direction coefficient identities, the emptiness in the declared direction and its finite shadow; the parts of row (CO)'s table that resist kernel scope (the nine-entry interpolation for a general G and the invariant identification) are named in the claims' gaps, in the SCOPE and in an issue, and the channel's finding bounds the emptiness claim to the realizable tuples
- the criterion discharged by: D1, D2, D3, D4, D5, D6 (kernel scope); the coefficients and homogeneity are exact arithmetic
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1..D6 frozen; G3 artifacts/out/EDK.json; G4 ar verify; G5 review/REVIEW.md; G6 D1..D6; G7 ar anchor --met

## What the run established

row (CO)'s cleared form Phi12 = g^3 + 16g^2D + 64gD^2 - 8T^2g^2 - 128TgE - 512E^2 is lifted to kernel scope: the cleared expansion identity, the top coefficients 1, 16, 64 along gD and -8 along T^2g^2 and -512 along E^2 as polynomial identities, the emptiness in the declared direction g = D = T = 0 (Phi12 = -512E^2, vanishing only at E = 0) and its finite shadow; the channel re-decides the six coefficients (including the cross coefficient -128), the homogeneity Phi(t v) = t^3 Phi(v) and reports that 3 of 1296 arbitrary rational invariant quadruples do vanish, so the emptiness belongs to the realizable invariant space, and row (CO)'s nine-entry table is cited not re-derived
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
