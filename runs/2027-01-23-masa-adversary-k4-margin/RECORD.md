# Run 2027-01-23-masa-adversary-k4-margin

| | |
|---|---|
| opened | 2026-09-24T21:30:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-k4-margin` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:33:01+08:00 |

## The question, verbatim

> Attack row (CK)'s cross-tabulation on a wider box: `K = 3` with a three-site term whose entries range over `{0,1,2}` rather than `{0,1}`, and the field over `m e_sigma` with `m in {1,2,3}`. Decide exactly at the 27 axis tuples in integer arithmetic: the exact number of data admitting no positive modulus, the exact number with a non-positive declared margin, the exact cross-tabulation against unique/multi attaining triples, and whether the control (coefficient switched off) still has zero non-positive margins. Report the box, the exact counts, and every witness with its exact margin; a stratification that contradicts row (CK)'s pattern is the valuable outcome.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4/4 claims verified at symbolic: the vertex-expansion identity, the cleared margin identity, the tie certificate, and the 729-data census with the convention check on every contradiction
- the criterion discharged by: K1, K2, K3, K4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (K1..K4); G3 artifacts/out/K4M.json (+K4M.probe); G4 ar verify verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 K1..K4; G7 anchor --met K1..K4

## What the run established

row (CK)'s cross-tabulation pattern fails on the wider K=3 box: (multi, rho>0) = 18 of 729, but all 18 are convention artifacts -- another attaining triple witnesses rho<=0 at every one, and none has a positive margin at every attaining triple
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
