# Run 2027-01-08-masa-adversary-boxc-n4

| | |
|---|---|
| opened | 2026-09-24T17:42:25+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-boxc-n4` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:49:11+08:00 |

## The question, verbatim

> Attack row (BU)'s sharp separation formula `c_adm(x) >= delta/3`, `delta = min_{b != x}(U - F(b)) >= 1`, on a NEW declared box where it has not been tested: `n = 4` sites, axis fields of magnitude `{1,2,3,4}`, rank-one Pauli couplings `c e_alpha e_beta^T` on the star and the path with `c in {0,1,2}`, exactly certified maximisers, exact rational arithmetic. Report: the box, the number of data, the exact stratification (unique-maximiser vs multi-maximiser, `min_i rho_i` sign, drop holds or not), the exact smallest admissible pool constant, and whether it equals `delta/3` or is strictly smaller. A witness that the formula is not sharp on the new box is a complete result.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the separation formula c_adm >= delta/3 was decided at every datum of the new n=4 box and is not sharp there: it fails at 1392 unique-maximiser data with the exact smallest pool constant 1/4, and the failure mode is characterised exactly as the all-different-vertex case m_n = delta, so the sharp constant is delta/n; 2/2 claims verified
- the criterion discharged by: B1, B2 (finite exact integer scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 B1,B2 frozen; G3 artifacts/out/C4C.json,C4W.json; G4 ar verify 2/2; G5 review/REVIEW.md; G6 B1,B2; G7 ar anchor --met

## What the run established

Box C4 (n=4, star edges 12/13/14 and path edges 12/23/34, axis fields of magnitude {1,2,3,4}, one rank-one Pauli coupling class per datum with c in {1,2,0}, 787968 data decided at all 81 axis triples = 63825408 vertex evaluations): the exact stratification is 605664 unique-maximiser data and 182304 multi, with margin signs 506805/98859/182304/0; the formula c_pool >= delta/3 FAILS at exactly 1392 unique-maximiser data; the exact smallest admissible pool constant on the unique stratum is 1/4 (0 over the whole box, only where the vertex gap vanishes); the witness is the star datum with magnitudes (1,1,1,1), axes (y,y,y,y), coupling e_x e_x^T, maximiser (y,y,y,y), U=4, and the all-four-sites-different vertex at gap m4 = delta = 1 giving c_pool = 1/4; the sharp constant is delta/n
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
