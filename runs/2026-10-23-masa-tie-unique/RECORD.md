# Run 2026-10-23-masa-tie-unique

| | |
|---|---|
| opened | 2026-09-23T14:28:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-tie-unique` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T14:39:38+08:00 |

## The question, verbatim

> In the axis model -- single-axis fields m_i along alpha_i, one Pauli product per coupling, at most one coupling per site pair -- is the maximising product MASA unique, with the exceptional set exhibited as a finite union of hyperplanes in the trace-factorised squared data? Concretely: is the reduced functional at an admissible point the interpolation of its vertex values (Z1); does replacing an inactive label by the field axis weakly, and strictly when m_i is nonzero, increase the vertex value (Z2); does a tie-free vertex spectrum force the maximiser to be a single vertex point (Z3); do two distinct maximisers force two distinct assignments to tie (Z4); and is the union, over all pairs of assignments, of the tie sets in the squared-data coordinates of empty interior with dense complement (Z5)?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5 assertions passed every verification channel
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Z1-Z5; G3 artifacts/out/TIE.json,lean/round1/C1.lean; G4 Z1-Z5; G5 review/REVIEW.md; G6 Z1-Z5

## What the run established

The five statements Z1-Z5 of the axis model are kernel-verified (0 errors, 0 warnings in lean/round1/C1.lean) and corroborated by artifacts/out/TIE.json: the uniform Ising chain's maximum is attained exactly twice at the critical ratio h^2 n = J^2 (n-1) with the tie set equal to that critical hyperplane, the vanishing-field-strength model's maximiser set is a continuum of dimension 2, and a tie strictly below the maximum with a unique maximiser is exhibited. The exceptional set is contained in a finite union of hyperplanes in the squared data, which has empty interior with dense complement.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
