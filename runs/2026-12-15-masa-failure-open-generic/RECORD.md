# Run 2026-12-15-masa-failure-open-generic

| | |
|---|---|
| opened | 2026-09-24T16:40:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-failure-region-open-generic` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:41:21+08:00 |

## The question, verbatim

> Is the failure set `{ min_i rho_i <= 0 }` OPEN in the interaction data for the general two-site coupling `J` of row (BK), as it is for the certified families (row (BR) F4: `{P > 0}` with `P = 12 beta^2 - 25 alpha beta - 12 alpha^2` is open in kernel scope)? Prove openness in kernel scope, or exhibit the exact boundary point at which openness fails and the direction in which it fails. Give the exact interior, boundary and closure of the failure set in the declared data coordinates, and state the exact statement that `op:RH` may cite.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (O1,O2,O3) passed every verification channel at symbolic strength; the frozen question's clauses are answered: the non-strict failure set is closed with interior {E<0} and boundary {E=0}, openness holds for the strict set only, a rational boundary datum is exhibited with an explicit one-sided failing direction, and the citable statement is given with the warning that row (BR) F4's locus is a different set
- the criterion discharged by: O1, O2, O3 (symbolic scope; exact-rational channel scripts/open_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 O1,O2,O3 frozen; G3 artifacts/out/OPEN.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 O1,O2,O3; G7 ar anchor --met

## What the run established

In the declared coordinates (alpha,beta,g1,g3) on the chamber |g3| >= |g1| of G = diag(g1,0,g3) at row (BK)'s modulus: {min_i rho_i <= 0} = {E <= 0} with E = gamma^2 - 8 sigma_max(G)^4 is CLOSED, not open; interior {E < 0}, boundary {E = 0}, closure itself; the open object is the strict set {E < 0}. Openness fails at the rational datum (33/2,18,5/2,15) (E = 0, grad E = (51300,35100,17820,-101520)) in the one-sided direction of decreasing g3 (E = 60298567/1250 at g3 = 29/2). Row (BR) F4's {P > 0} belongs to the different constant kappa = 1/2: the open/closed shape is shared, the loci are different sets
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
