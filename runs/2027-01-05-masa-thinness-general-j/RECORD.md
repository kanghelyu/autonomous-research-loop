# Run 2027-01-05-masa-thinness-general-j

| | |
|---|---|
| opened | 2026-09-24T17:15:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-thinness-general-J` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:19:57+08:00 |

## The question, verbatim

> Assemble the corrected thinness statement for the GENERAL traceless coupling, which no run has yet stated as one theorem. Using row (BT)'s eliminant `Phi`, row (BV)'s topology (`{min_i rho_i <= 0} = {E <= 0}` is closed, with interior `{E < 0}` and boundary `{E = 0}`), row (BY)'s reading table and row (CA)'s rationality criterion, state and prove the strongest version that holds: (i) `Z(Phi)` is a proper algebraic hypersurface (exact non-vanishing datum), (ii) the failure set has non-empty interior (exact witness) and closed complement, (iii) the exact sentence `op:RH` must carry. Name every hypothesis of the declared class, and file the exact statement you could NOT prove as a `question`-layer issue rather than widening it.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (W1,W2,W3) passed every verification channel at symbolic strength; the assembled statement holds on the declared class with every hypothesis named and every part carried by an exact rational datum, and the unproved part is filed as a question-layer issue rather than widened
- the criterion discharged by: W1, W2, W3 (symbolic scope; exact-rational channel scripts/tg_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3 frozen; G3 artifacts/out/TG.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

Assembled corrected thinness statement for the general traceless two-site coupling on the declared class (H1) general real 3x3 G with the antisymmetric part included, (H2) the datum a = b = (beta,0,alpha) at the certified tilt with maximiser status cited, (H3) the margin rho = gamma - 2 sqrt2 sigma_max^2 with E = gamma^2 - 8 sigma_max^4, (H4) the chamber diag(g1,g2,g3) with |g3| a strict maximum: (i) the eliminant Phi = prod_i (gamma^2 - 8 s_i^2) is a NON-ZERO polynomial (exact non-vanishing datum -172922084807303/488281250 at G = [[1,0,1/2],[0,0,0],[0,0,2]], (alpha,beta) = (1,3)), so Z(Phi) is a proper algebraic hypersurface whose i = max component is the failure boundary Z(E); (ii) {min_i rho_i <= 0} = {E <= 0} is closed with interior exactly {E < 0}, which is non-empty (E(1,8,0,10) = -79743) and whose complement is open and non-empty (E(3,4,1,1) = 16504/25), with the boundary non-empty at the rational datum (33/2,18,5/2,15) and outward datum (33/2,18,5/2,29/2) carrying 60298567/1250; (iii) so the thin object is Z(Phi) and NOT the failure set, and the statement is tied to the certified case by 384c* = -25P
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
