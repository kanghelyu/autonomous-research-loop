# Run 2026-12-02-masa-margin-true-maximiser

| | |
|---|---|
| opened | 2026-09-24T15:48:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-margin-at-true-maximiser` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:16:08+08:00 |

## The question, verbatim

> For the non-regular certified families (the chain and the star at the certified datum) the certified tilt is not a maximiser, so the per-site margin has never been evaluated at the object the certificates live on. Locate that maximiser — is it the off-diagonal two-class root of `2026-11-14-masa-maximiser-two-degree`? — and at that point: does the conditional gap exist finitely (row (BJ) G6 says it does not at the certified tilt), and is the margin positive, where the margin is `ρ_i = γ_i − (1/2) Σ_{e∋i} c_e²` and row (BQ) gives `ρ(d) = c* − (c₂/2)(d − 2|E|/N)` as a function of the site degree `d`?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: six kernel claims P1..P6 all verified at kernel scope by the battery (verified=6 failed=0), each with an exact-rational decision and its own tooth; the run answers all three parts of the frozen question, locating the maximiser by citation plus the stationarity criterion, reading the gap's finiteness from the same criterion, and reporting the margin's positivity as an evaluated inequality rather than a blanket yes
- the criterion discharged by: P1, P2, P3, P4, P5, P6 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1..P6 frozen; G3 artifacts/out/MAXIM.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 P1..P6; G7 ar anchor --met

## What the run established

the certified tilt is stationary exactly in the REGULAR case (row (R57)'s compatibility value vanishes iff the degrees agree or 4 beta = 3 alpha), so for every non-regular certified family the diagonal certificates live on a point that is not the maximiser -- which is (BJ) G6's non-existence of a finite gap seen spectrally -- and the gap is finite at the two-class root R57 locates; the mechanism is W_i = W* iff d_i = 2|E|/N (regular cycle as control); the margin at the true maximiser is row (BQ)'s degree law, affine and decreasing, so its sign is the single inequality (c2/2)(d_max - 2|E|/N) < c*, evaluated on the declared chain and star as 61 positive of 72
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
