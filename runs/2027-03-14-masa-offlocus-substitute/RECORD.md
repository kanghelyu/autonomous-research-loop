# Run 2027-03-14-masa-offlocus-substitute

| | |
|---|---|
| opened | 2026-09-25T00:50:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-substitute-sharp` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:59:27+08:00 |

## The question, verbatim

> The factorising route's substitute constant ||M||_F^2/2 = 1 fails by the exact factor 32/25 at the off-locus datum M0 = [[0,1,0],[1,0,0],[0,0,0]] (row (FG), run ar-run-masa-oprh-drop-conjunct-named). Question: what is the SHARP substitute -- the best constant valid on the off-locus class, as an explicit function of the interaction matrix rather than a failed guess? For a two-site coupling matrix M in a declared box, decide symbolically which function of M's singular values (sigma_1, sigma_2) and of the field data bounds the reduced functional's drop along the tangential displacements, derive that bound, and state the exact set of (sigma_1, sigma_2) on which the route closes. Test the sharp constant at M0 against the known 18/25 and 32/25, and give a second exact datum just off the rank-one locus failing at a different minor to test the formula. A refutation -- an exact datum where no function of the singular values alone can close the route -- is as complete as a positive answer, and must carry the datum and the exact failure factor. Deliverable: the sharp substitute with its derivation, the exact success set in the singular values, and the failure factor at every datum examined.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the Frobenius substitute is refuted exactly (no finite constant closes the route; the exact closure set in (sigma_1,sigma_2) is EMPTY) and replaced: at the field tuple the sharp substitute is exactly the field strength sigma; 3/3 claims verified
- the criterion discharged by: T1, T2, T3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 T1,T2,T3 frozen; G3 artifacts/out/SUBSTITUTE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 T1,T2,T3; G7 ar anchor --met

## What the run established

refutation with exact failure factors + the replacement substitute = the field strength
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
