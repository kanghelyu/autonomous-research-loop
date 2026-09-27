# Run 2027-01-02-masa-boundary-components

| | |
|---|---|
| opened | 2026-09-24T17:53:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-failure-boundary-components` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:58:05+08:00 |

## The question, verbatim

> Row (BT) proves that the root locus of the eliminant `Phi` is `Phi = 0 <=> gamma^2 = 8 s_i^2` and that only its `i = max` component is the failure boundary, the other two belonging to the non-maximal eigenvalues. Decide the component structure exactly: is `i = max` always the failure boundary on the whole declared domain, or is there a declared datum at which the maximal eigenvalue switches component along the failure set? Give the exact discriminant locus on which two eigenvalues cross (it is a condition on the invariants `T, D, E`), the exact criterion separating the components, and the exact datum where the switch happens if it does.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (C1,C2,C3) passed every verification channel at symbolic strength; the component structure is decided: the switch locus is the cubic discriminant Delta(T,D,E) = T^2D^2 - 4D^3 - 4T^3E - 27E^2 + 18TDE (the Vandermonde square), non-negative for G^T G and zero exactly at a tie; on the declared chamber the maximum is never tied so the failure boundary is always the i = max component; and off the chamber the maximum can be tied without changing the boundary set
- the criterion discharged by: C1, C2, C3 (symbolic scope; exact-rational channel scripts/fbc_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/FBC.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

Component structure of the eliminant's root locus Phi = prod_i (gamma^2 - 8 s_i^2), s_i the eigenvalues of G^T G with invariants T,D,E: the components cross exactly on the cubic discriminant locus Delta(T,D,E) = T^2 D^2 - 4 D^3 - 4 T^3 E - 27 E^2 + 18 T D E = 0, identified with prod_{i<j}(s_i - s_j)^2 and hence non-negative for a semidefinite G^T G with Delta = 0 exactly at a tie; on the declared chamber (|g3| a strict maximum) s_max is simple, so the failure boundary is ALWAYS the i = max component, uniquely labelled, even though Delta = 0 occurs there among NON-maximal eigenvalues (exact datum G = diag(1,-1,2), GtG = diag(1,1,4), (T,D,E) = (6,9,4), Delta = 0, spectrum {4,1,1}); off the chamber the maximum itself can be tied (G = diag(g,g,0), GtG = diag(g^2,g^2,0), Delta = 0 identically in g, spectrum {g^2,g^2,0}), merging the two maximal components, but the failure boundary set {gamma^2 = 8 s_max^2} is UNCHANGED because s_max is continuous -- only the LABEL switches
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
