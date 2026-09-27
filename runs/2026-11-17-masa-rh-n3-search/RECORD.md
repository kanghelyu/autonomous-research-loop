# Run 2026-11-17-masa-rh-n3-search

| | |
|---|---|
| opened | 2026-09-24T04:11:11+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rh-n3-search` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T04:19:15+08:00 |

## The question, verbatim

> At n = 3, over a declared exact box of rank-one zz graph data with nonzero fields and nonzero couplings, is there a member whose EVERY maximiser fails eq:drop for every positive modulus -- or is the box split exactly into the strata where the drop holds (report the exact counts and the strata), with names for the strata that contain the known exceptional loci?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: N1, N2 (kernel scope), B1 (finite exact enumeration), B2 (symbolic identity)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,B1,B2 frozen; G3 artifacts/out/RHN3.json; G4 ar verify: verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 N1,N2,B1,B2; G7 ar anchor --met

## What the run established

The declared n = 3 rank-one zz box of 5832 members splits exactly into P = 1528 (positive-dimensional maximiser sets, where the drop fails at every maximiser for every positive modulus), H = 4304 (a unique vertex maximiser with a strictly positive optimal modulus) and Z = 0 (a unique maximiser never fails on this box), with the 216 pure-field members all in H at modulus exactly min_k a_k^2 and 1344 of the P members carrying the coefficient tie
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
