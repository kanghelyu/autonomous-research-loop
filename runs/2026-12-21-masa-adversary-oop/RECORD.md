# Run 2026-12-21-masa-adversary-oop

| | |
|---|---|
| opened | 2026-09-24T16:40:43+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-out-of-plane` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:02:07+08:00 |

## The question, verbatim

> Declare the box first, then search for a datum on which the maximiser `x` of the certified graph family has a genuinely out-of-plane component (a non-zero `y`-component at some site) TOGETHER WITH a point `y` at which `eq:drop` fails. Box: `N in {2,3}`, uniform field `(beta, 0, alpha)` with `alpha, beta` rational on a declared grid with `beta/alpha > 3/4`, edge couplings rational on a declared grid; exact arithmetic; each candidate maximiser must be CERTIFIED exactly before drop is tested at the exact optimal modulus. Report the box, the number of maximisers whose tilt is out of plane, the number at which drop fails, and every witness with its exact margin. Out-of-plane scans are evidence only until a witness exists.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the structural in-plane statement for the certified zz family, the exact pool census and the exact decoupling reduction all closed over their declared boxes; 3/3 claims verified
- the criterion discharged by: O1, O2, O3 (symbolic identity and finite exact rational scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 O1,O2,O3 frozen; G3 artifacts/out/OOPA.json,OOPB.json,OOPC.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 O1,O2,O3; G7 ar anchor --met

## What the run established

No out-of-plane maximiser with a failing drop is exhibited: the certified zz family has an empty out-of-plane stratum by an exact transverse identity, and the declared rational pool (19 directions, 216 data, exact) produced two apparent out-of-plane pool drop failures with exact witnesses (sum_t = 59/25) which the decoupling reduction then certified as artefacts, a certified family value beating the pool maximum at 13 data and (111+5 sqrt 97)/18 > 77/9 at the named datum
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
