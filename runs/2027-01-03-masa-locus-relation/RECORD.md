# Run 2027-01-03-masa-locus-relation

| | |
|---|---|
| opened | 2026-09-24T17:37:27+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-locus-relation-P-E` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:43:27+08:00 |

## The question, verbatim

> Row (BV) (run `ar-run-masa-failure-region-open-generic`) records the caution that row (BR)'s `{P > 0}` is the strict failure set of the KAPPA = 1/2 margin while the general-coupling locus `{E <= 0}`, `E = gamma^2 - 8 sigma_max(G)^4`, belongs to (BK)'s `2 sqrt 2`, that the two have the same open/closed SHAPE but are DIFFERENT SETS (at `(alpha,beta) = (3,4)` on the slice at `J = C` the (BK) modulus already fails while `P = -216 < 0` does not), and that `E` restricted to the slice is degree 4 in `alpha` against `P`'s degree 2. Decide the exact relation: is one locus contained in the other on any declared domain, is their intersection thin, and what is the exact set on which they disagree in sign? Give the exact comparison and the exact rational witnesses, or the theorem that no containment holds.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (L1,L2,L3) passed every verification channel at symbolic strength; the exact relation is decided: the (BR) failure set is contained in the (BK) failure locus on alpha,beta > 0, the converse fails with six exact witnesses, the disagreement set is {E<=0,P<=0} with non-empty interior, and the two zero loci are disjoint
- the criterion discharged by: L1, L2, L3 (symbolic scope; exact-rational channel scripts/lpe_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1,L2,L3 frozen; G3 artifacts/out/LPE.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 L1,L2,L3; G7 ar anchor --met

## What the run established

Exact relation between the two failure loci on the rank-one zz slice at J = C: {P > 0} is CONTAINED in {E <= 0} on alpha,beta > 0 (the (BK) 2 sqrt2 test is uniformly stricter than the (BR) kappa = 1/2 test), certified by E|_(J=C) = -(625/4608)Q, the reduction to t = beta/alpha with P>0 <=> t > lambda_+ = (25+sqrt(1201))/24 and E<=0 <=> f(t) >= 0 where f = 144t^4+168t^3-271t^2-168t+144 = (12t^2+39t+212/3)(12t^2-25t-12)+6200t/3+992, f(lambda_+) = (775 sqrt 1201 + 28303)/9 > 0, and every critical point of f strictly below lambda_+ (rational isolating intervals), so f is increasing on [lambda_+, inf); the converse fails at the six witnesses (3,4),(1,1),(2,3),(5,2),(1,2),(3,1) with (Q,P) = (23616,-216),(17,-25),(9252,-90),(29924,-502),(2372,-14),(5337,-171); the sign-disagreement set is exactly {E<=0,P<=0} = {t <= lambda_+ : f(t) >= 0}, non-empty with non-empty interior; and the two zero loci are DISJOINT because 12t^2-25t-12 = (24t^2-19t-24)/2 - 31t/2 forces t = 0, where g1 = -12 (equivalently res = -138384)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
