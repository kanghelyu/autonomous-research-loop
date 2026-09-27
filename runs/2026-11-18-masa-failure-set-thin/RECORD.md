# Run 2026-11-18-masa-failure-set-thin

| | |
|---|---|
| opened | 2026-09-24T05:24:25+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-failure-set-thin` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T05:28:49+08:00 |

## The question, verbatim

> For each of the six certified families, is the set of data at which the family certificate's modulus fails contained in an explicit proper algebraic set, with the containment strict and the codimension computed?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: C1, C2, C3 (kernel scope), N1 (exact rational identification)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,N1 frozen; G3 artifacts/out/RH61.json; G4 ar verify: verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 C1,C2,C3,N1; G7 ar anchor --met

## What the run established

All six certified families state their drop with the same modulus c* = -(25/384)(12b^2 - 25ab - 12a^2), so one explicit polynomial governs their modulus-zero locus: it is one codimension-one curve with exactly the two branches b/a = (25 +- sqrt 1201)/24 (proper, strictly contained -- the containment the question asks for holds for the DEGENERACY LOCUS), while the FAILURE REGION {c* <= 0} is not thin: its interior {P < 0} is open and nonempty and contains the certified-domain point (1,3) with c* < 0. R47's other two factors are named as separate loci
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
