# Run 2027-04-21-masa-eliminant-table

| | |
|---|---|
| opened | 2026-09-25T01:29:48+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-eliminant-degree-table-nine-entries` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:03:40+08:00 |

## The question, verbatim

> Run ar-run-masa-eliminant-degree-general-coupling (this window, row (FP)) made the elimination explicit and answered the degree question negatively -- the eliminant Phi = g^3 - 8(T^2-2D)g^2 + 64(D^2-2T E_G)g - 512 E_G^2 is monic of degree three in gamma^2 and of total degree 12 in the nine entries, there is NO single degree in the coupling (12 in the nine entries, 6 in J on the rank-one zz slice, 8 against 12 along two declared scaling rays), and it left row (BT)'s coefficient-by-coefficient degree table over the nine entries NAMED AS OPEN rather than implied. Close that gap with the table itself. Build the FULL coefficient-by-coefficient degree table of the eliminant Phi over the nine entries of G: for each monomial of Phi in the entries, its coefficient as a polynomial in (T, D, E_G) (equivalently in the symmetric functions), its degree in each of the nine entries separately, and its total degree; deliver the table in machine-readable form together with the script that produces it from the elimination (the script must re-derive Phi, not read it from the previous run's artifact). Then decide the table's structure symbolically rather than by inspection: which of the nine entries can occur in which coefficient, the exact vanishing pattern (which coefficients are identically zero and why), and the two facts this window established, used as mandatory controls -- total degree 12, and the two declared scaling rays on which the degree drops to 8, the degenerate one having G_0 u = 0 with G_0 = [[0,0,0],[0,1,0],[4,0,-3]]. Do the same table for the rank-one zz slice (where the degree in J is 6), so that row (BT)'s gap is closed by a table and not by a sentence. Deliverable: the machine-readable degree table for the general class and for the slice, the script that re-derives the eliminant, the structural verdict on the vanishing pattern, and the two controls reproduced.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: row (BT) named gap is closed with the table itself: the eliminant is re-derived from the resultant, the invariant block table and the exact degree distribution over the nine entries are delivered (19372 monomials, all even degrees), the per-entry degrees show the three second-column entries reach only 4 with a proved structural cause, and the two mandatory controls are reproduced on this run own rays with a slice table alongside
- the criterion discharged by: E1, E2, E3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 E1,E2,E3 frozen; G3 artifacts/out/ELIMINANT_TABLE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 E1,E2,E3; G7 ar anchor --met

## What the run established

Closes row (BT) gap: the full coefficient-by-coefficient degree table of the eliminant over the nine entries and on the rank-one zz slice, with the parity and second-column vanishing patterns decided symbolically and the two mandatory controls reproduced.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
