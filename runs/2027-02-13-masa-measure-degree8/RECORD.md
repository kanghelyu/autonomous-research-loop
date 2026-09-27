# Run 2027-02-13-masa-measure-degree8

| | |
|---|---|
| opened | 2026-09-24T21:03:30+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-measure-degree8-factors` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:19:58+08:00 |

## The question, verbatim

> Row (DV) (run `ar-run-masa-failure-measure-general-coupling`) proves the general-coupling measure on row (CZ)'s box is `20 - 2(t_2 - t_1)` with `t_{1,2}` the positive roots of `f(t) = 144t^4 + 168t^3 - 271t^2 - 168t + 144`, that `(12w+7)^2 = 32` for `w = t - 1/t`, and that the measure's minimal polynomial over `Q` has degree 8, hence is not in `Q(sqrt 1201)`. Factor that minimal polynomial exactly over `Q`; give its exact Galois group or its resolvent; and state the exact field `Q(t_2 - t_1)` as an extension of `Q(sqrt 2)`. Then decide whether the same degree-8 obstruction holds on every box that meets both cones, or only on this one.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4/4 claims verified at symbolic scope: the measure's minimal polynomial factored and irreducible over Q, the resolvent cubic and Gal(f)=D_4 exact, the field Q(t2-t1)=Q(sqrt2)(theta) with degree 4, and all twelve declared boxes at degree 8
- the criterion discharged by: N1, N2, N3, N4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (N1..N4); G3 artifacts/out/M8.json (+M8.probe); G4 ar verify verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 N1..N4; G7 anchor --met N1..N4

## What the run established

row (DV)'s degree-8 obstruction is exact and belongs to the cone pair, not to the declared box: m_mu irreducible of degree 8, Q(t2-t1) a quartic extension of Q(sqrt2), Gal(f)=D4, and 12/12 declared boxes at degree 8
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
