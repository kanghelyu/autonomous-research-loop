# Run 2027-02-27-masa-chamber-union

| | |
|---|---|
| opened | 2026-09-24T22:06:16+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-chamber-union-boundary` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:08:35+08:00 |

## The question, verbatim

> Row (EP) (run `ar-run-masa-adversary-chamber-boundary`) proves that at the nineteen chamber-boundary data of its box the failure boundary is the UNION of the maximal components rather than one component, because a traceless diagonal triple with a zero entry has opposite remaining entries so the absolute values tie. Give the exact union as a set in the invariants `(T,D,E,gamma)`, decide its dimension and whether it is still codimension one, and decide whether the same union phenomenon can occur strictly INSIDE the chamber (which would refute the chamber's role rather than bound it) or is provably confined to the boundary. Exact witnesses for every new component.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the discriminant tie criterion, the Vandermonde rank giving codimension one, and the 37-data census showing the union phenomenon is equivalent to the boundary and invisible in the invariants
- the criterion discharged by: U1, U2, U3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (U1..U3); G3 artifacts/out/CHU.json (+CHU.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 U1..U3; G7 anchor --met U1..U3

## What the run established

the failure boundary's union is a single set in (T,D,E,gamma) (tied maxima share gamma^2 = 8 s_max, no sub-maximal component is glued in) and still codimension one (Jacobian = Vandermonde, rank 3 at (-3,1,2)); the union phenomenon occurs at exactly the 19 boundary data, so it is equivalent to the boundary and never occurs strictly inside the chamber
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
