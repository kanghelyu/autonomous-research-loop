# Run 2026-12-12-masa-modulus-optimality

| | |
|---|---|
| opened | 2026-09-24T17:23:55+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-modulus-optimality-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:28:09+08:00 |

## The question, verbatim

> Row (BM) proves, for the all-axes one-bond family, that `c*` is the EXACT optimal modulus of `eq:drop` and not merely a valid one. Is `c* = 25 alpha^2/32 + 625 alpha beta/384 - 25 beta^2/32` the exact optimal modulus for the uniform graph family at arbitrary `N` and edge set `E` at the certified maximiser -- i.e. is `sup{ c : eq:drop holds at x with modulus c } = c*` -- and if not, give the exact optimal modulus and the datum that attains it? Give the exact maximiser `y` (or the exact infimum sequence) realising the supremum; a strict inequality with an explicit gap is as complete as the identity.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: five kernel claims K1..K5 all verified at kernel scope by the battery (verified=5 failed=0), each with exact-arithmetic decisions and its own tooth; the run answers the frozen question with a scoping dichotomy (regular vs non-regular) for the per-site route's constant, gives the explicit gap the question accepts as complete, and brackets the true supremum instead of identifying it
- the criterion discharged by: K1, K2, K3, K4, K5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1..K5 frozen; G3 artifacts/out/OPTMOD.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 K1..K5; G7 ar anchor --met

## What the run established

the per-site route certifies min_i rho_i = c* - (c2/2)(d_max - 2|E|/N): it EQUALS c* exactly on the regular subfamily (so (BM)'s exactness extends to every regular graph and is a property of regularity) and is STRICTLY below c* on every non-regular family with the explicit positive gap (c2/2)(d_max - 2|E|/N); the binding site is the maximal-degree site, K1 gives the one-point shape as an IsGreatest, and the channel counts the dichotomy (36 zero gaps, 108 strictly positive) and reports the box optimum of a declared model with its arginf y as an upper bound, leaving the true supremum bracketed rather than identified
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
