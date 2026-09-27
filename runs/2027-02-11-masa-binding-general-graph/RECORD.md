# Run 2027-02-11-masa-binding-general-graph

| | |
|---|---|
| opened | 2026-09-24T21:20:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-binding-criterion-general-graph` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:24:44+08:00 |

## The question, verbatim

> Row (DT) (run `ar-run-masa-ladder-n-general-couplings`) gives the exact binding-site criterion for the PATH with arbitrary positive couplings: `argmin_i rho_i = argmax_i[K S_i - A_i^2]` with binding set `{i : A_i^2 <= K S_i}`. Extend it to an arbitrary graph: with `rho_i = A_i^2 - K S_i` and `S_i = sum_{e contains i} c_e^2`, give the exact binding-set criterion as a function of the incident coupling sums and the `A_i`, the exact count of binding sites, and the exact condition under which the binding set is a maximal-coupling-degree set. Give the exact datum on a declared graph at which the degree-based reading fails, if one exists, or the theorem that it cannot.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4/4 claims verified at symbolic: the exact integer binding test, the exact comparison rule, the census with its exact condition, and the exact counterexamples on P4 and K13
- the criterion discharged by: B1, B2, B3, B4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (B1..B4); G3 artifacts/out/BIND.json (+BIND.probe); G4 ar verify verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 B1..B4; G7 anchor --met B1..B4

## What the run established

row (BQ)'s reading 'binding site = maximal coupling degree' is refuted by exact data on two n=4 graphs: the binding set is exactly the low-degree leaves (disjoint from MaxDeg in 63 of 4374 data), and the binding set and the argmin set of rho coincide in only 189 of 4374
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
