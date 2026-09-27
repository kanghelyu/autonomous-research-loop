# Run 2027-04-19-masa-tilt-maximiser

| | |
|---|---|
| opened | 2026-09-25T02:02:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-tilt-maximiser-status` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:06:33+08:00 |

## The question, verbatim

> Run ar-run-masa-thinness-general-coupling-statement (this window, row (FN)) assembled the corrected thinness half on a declared class whose datum a = b = (beta,0,alpha) is taken AT the certified tilt u = (3/5,0,4/5), and filed the issue that this tilt's MAXIMISER STATUS is cited in every row of the thinness line and proved in none — so a reader takes the thinness and failure-set sentences as statements about (RH) at a certified maximiser. Question: decide the tilt's status rather than citing it. On the declared class (general real 3x3 coupling G; margin rho = gamma - 2 sqrt2 sigma_max(G)^2, E = gamma^2 - 8 sigma_max(G)^4; begin with the chamber G = diag(g1,0,g3) with |g3| a strict maximum, then widen if it closes), decide by exact symbolic means whether u = (3/5,0,4/5) is a maximiser of F on the domain: state the stationarity conditions and Legendre's inequality at u, decide whether they hold, and report the exact value of F(u) against the exact maximum if u is not a maximiser (with the true maximiser and the exact displacement). A REFUTATION is the more valuable outcome and must carry the exact datum and the exact maximiser: it would make every sentence of the thinness line conditional, which is the honest reading the issue proposes. Do not widen: if the general class resists, decide the chamber case and name the missing step as a question-layer issue. Deliverable: the stationarity and Legendre verdicts at u, the exact comparison against the maximum, the true maximiser (or a proof that u is one), and the declared class.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the certified tilt is REFUTED: on the chamber its tangential gradient at (u,u) is 96(9g1+16g3)(g1-g3)/3125 in the first component, so it is stationary exactly on the two loci g1 = g3 and 9g1+16g3 = 0; at the chamber datum (1,2) with a = (3,0,4) the exact witness y = (-2/sqrt13,0,-3/sqrt13) on both sites gives F(y) - F(u,u) = 2161/105625 > 0, so the tilt is not a maximiser there and every sentence of the thinness line is CONDITIONAL on the two loci; 3/3 claims verified
- the criterion discharged by: U1, U2, U3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 U1,U2,U3 frozen; G3 artifacts/out/TILTSTATUS.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 U1,U2,U3; G7 ar anchor --met

## What the run established

REFUTATION: the tilt is stationary iff (9g1+16g3)(g1-g3) = 0; off those two loci an exact witness beats it, so the thinness line is conditional
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
