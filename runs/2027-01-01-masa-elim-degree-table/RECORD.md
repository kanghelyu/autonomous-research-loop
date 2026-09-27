# Run 2027-01-01-masa-elim-degree-table

| | |
|---|---|
| opened | 2026-09-24T17:20:06+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-elim-degree-table` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:37:12+08:00 |

## The question, verbatim

> Row (BT) (run `ar-run-masa-elimination-generic-twosite`) exhibits the eliminant `Phi = prod_i (gamma^2 - 8 s_i^2) = 8^3[(g/8)(g/8+D)^2 - (Tg/8+E)^2]` as a universal closed form in the invariants `T, D, E` of `G^T G`, of degree 3 in `gamma^2` and 12 in the entries of the coupling, and records as its own ISSUE that the per-entry degree table over all nine entries of a general traceless `J` is NOT enumerated. Enumerate it: for a general real traceless 3x3 coupling, the exact degree of `Phi` in each of the nine entries (or in a declared linear basis of the traceless space, including the antisymmetric part), the exact coefficient of the top monomial in each entry, and the exact locus on which that degree drops. Clear denominators before declaring any identity.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (E1,E2,E3) passed every verification channel at symbolic strength; the per-entry degree table of the eliminant is enumerated: exactly 12 in each of the eight traceless directions with non-zero rational constant top coefficients, 12,4,12 per row in the nine entries of a general G, and the drop locus is empty
- the criterion discharged by: E1, E2, E3 (symbolic scope; exact-rational channel scripts/ed_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 E1,E2,E3 frozen; G3 artifacts/out/ED.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 E1,E2,E3; G7 ar anchor --met

## What the run established

Per-entry degree table of the eliminant Phi = 8^3[(g/8)(g/8+D)^2 - (Tg/8+E)^2] in cleared form g^3 + 16g^2D + 64gD^2 - 8T^2g^2 - 128TgE - 512E^2: in the declared eight-parameter traceless basis the degree is EXACTLY 12 in every direction with non-zero rational constant top coefficients (1959921441/244140625, -8082463711/244140625, 1959921441/244140625, 49, 5761417216/244140625, 1959921441/244140625, 49, 5761417216/244140625); the degree-12 homogeneous part Phi12 = g4^3 + 16g4^2D + 64g4D^2 - 8T^2g4^2 - 128Tg4E - 512E^2 with g4 = (v.v)^2 contains no local fields and is homogeneous of degree 12 in the couplings, so the only monomial of x_k-degree 12 is x_k^12 and the DROP LOCUS IS EMPTY; the nine-entry table of a general G is NOT uniform -- 12,4,12 per row, the entries G12,G22,G32 of the second column carrying only degree 4 because u and a annihilate that column
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
