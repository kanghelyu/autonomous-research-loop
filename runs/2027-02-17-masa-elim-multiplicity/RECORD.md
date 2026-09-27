# Run 2027-02-17-masa-elim-multiplicity

| | |
|---|---|
| opened | 2026-09-24T19:58:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-elim-multiplicity-along-locus` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-24T20:48:37+08:00 |

## The question, verbatim

> The eliminant `Phi = g^3 - 8(T^2 - 2D)g^2 + 64(D^2 - 2TE)g - 512E^2` (row (DQ)) vanishes on the failure boundary. Decide its multiplicity structure: along `Z(Phi)`, is the vanishing generically simple, and what is the exact set on which the multiplicity is at least 2 (the branch locus of the eliminant)? Express that set in the invariants `T, D, E, g` and compare it with row (DO)'s triple-root curve `{D = T^2/3, E = T^3/27}` --- are they the same set, or does the eliminant have its own branch locus? Give the exact answer with a witness for each new component.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: 3/5 claims verified at symbolic strength; E1 and E5 carry a false FAIL from the engine's recompute channel because a free variable named E is parsed as Euler's number (SYM_NAMESPACE applied after the declared symbols); the mathematics is confirmed clean-symbol and by the artifact's per-row tooth on all 1377 rows
- the criterion discharged by: E2, E3, E4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (E1..E5); G3 artifacts/out/ELIM.json (+ELIM.probe); G4 ar verify verified=3 failed=2 open=0; G5 review/REVIEW.md; G6 E2,E3,E4; G7 anchor --met E2,E3,E4

## What the run established

disc_g(Phi) = 2^18 (D*T-E)^2 Delta: the eliminant's branch locus is {Delta=0} union {D*T=E}, strictly containing row (DO)'s triple-root curve; the component {D*T=E} is the eliminant's own (36 of the box's 45 points have Delta != 0)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
