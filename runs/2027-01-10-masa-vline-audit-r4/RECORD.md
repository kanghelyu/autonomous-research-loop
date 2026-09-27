# Run 2027-01-10-masa-vline-audit-r4

| | |
|---|---|
| opened | 2026-09-24T18:22:27+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-audit-r4` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:32:03+08:00 |

## The question, verbatim

> Independent recomputation (V line, fourth instalment; NO script of any earlier run may be imported, copied, executed or read). From the definitions alone, in exact rational arithmetic, recompute: (a) `P(1,3) = 21` and `c*(1,3) = -175/128` (rows (BZ)/(BR)); (b) `E(x_0) = 0` and `grad E(x_0) = (51300, 35100, 17820, -101520)` at `x_0 = (33/2, 18, 5/2, 15)` of row (BV), and `E(x_1) = 60298567/1250` at `x_1 = (33/2,18,5/2,29/2)`; (c) `Phi = -172922084807303/488281250` at the row (BT) rational coupling with `G_13 = 1/2`, `G_33 = 2`, `(alpha,beta) = (1,3)`; (d) the row (BU) counts `204147`, `59022`, `247698`, `188676` and the pool constants `1399/950` (chain) and `239/950` (star). For (d), recompute at least the chain constant from the definition and the `delta/3` formula; for the counts, state clearly which you recomputed independently and which you only verified arithmetically. Report each number against its row with the exact arithmetic, and state every disagreement as the deliverable.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (V1,V2,V3) passed every verification channel in exact rational arithmetic; the four rows' numerals and both Box B pool constants are reproduced from the definitions, the Box A maximiser dichotomy is reproduced by an independent re-enumeration, and the Box A margin stratum disagrees by exactly 108 -- reported as the deliverable
- the criterion discharged by: V1, V2, V3 (symbolic/exact-rational scope; channel scripts/var4_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3 frozen; G3 artifacts/out/VAR4.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 V1,V2,V3; G7 ar anchor --met

## What the run established

Independent recomputation (V line, fourth instalment), from the definitions alone, with no earlier run's script imported, copied, executed or read. REPRODUCED: P(1,3) = 21 and c*(1,3) = -175/128 (rows (BZ)/(BR)); E(x_0) = 0 with grad E(x_0) = (51300,35100,17820,-101520) at x_0 = (33/2,18,5/2,15) and E(x_1) = 60298567/1250 at x_1 = (33/2,18,5/2,29/2) (row (BV)); Phi = -172922084807303/488281250 at G = [[1,0,1/2],[0,0,0],[0,0,2]] with (alpha,beta) = (1,3), checked both from the closed form and as the eigenvalue product (row (BT)); the Box B pool maximisers 6237/625 and 1779847/133225 and the pool constants 1399/950 (chain) and 239/950 (star), recomputed as the pool infimum of the drop ratios (row (BU) Box B). DISAGREEMENT: the Box A census RE-ENUMERATED over the frozen class J (18 rank-one Pauli matrices with c in {1,2} plus the single zero coupling, |J| = 19; 729 field triples; |A| = 729*19^2 = 263169, all 27 axis triples per datum) reproduces |A|, the unique-maximiser count 204147, the multi-maximiser count 59022 and ITS HISTOGRAM {2:51570,3:6156,4:1296} exactly -- but gives min_i rho_i <= 0 at 247590 data against the row's 247698, and 188568 with a unique maximiser against the row's 188676: EXACTLY 108 APART IN BOTH, confined to the unique-maximiser stratum. Separately, the row's prose describes the coupling class as 'c in {0,1,2}', which would give 729*27^2 = 531441 and not 263169; the frozen class is c in {1,2} plus the single zero coupling, which is where the 19^2 comes from
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
