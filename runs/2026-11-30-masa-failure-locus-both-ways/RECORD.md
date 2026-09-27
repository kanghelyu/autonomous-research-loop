# Run 2026-11-30-masa-failure-locus-both-ways

| | |
|---|---|
| opened | 2026-09-24T15:29:06+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-failure-locus-both-ways` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T15:32:14+08:00 |

## The question, verbatim

> On the declared classes, does `min_i ρ_i ≤ 0` hold at a point if and only if the drop fails there — i.e. is the failure set exactly `{min_i ρ_i ≤ 0}` (the reverse inclusion, proved rather than checked on a finite grid) — and is that set thin in the sense of `2026-11-18-masa-failure-set-thin` at every family of the certified ladder?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all four claims verified at kernel scope and every item of the anchored criterion reached
- the criterion discharged by: F1,F2,F3,F4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

The failure locus both ways: a positive per-site margin CERTIFIES the drop (F1, so the forward inclusion is a theorem); on the certified datum the margin is at most c* exactly at the sites of degree at least the average (F2); c* = -(25/384) P with P = 12 beta^2 - 25 alpha beta - 12 alpha^2, so the failure region is {P > 0} (F3) and it is open and nonempty (F4), hence NOT thin -- the thin object is the degeneracy locus Z(P). The reverse inclusion therefore fails, structurally: on the non-regular side the drop question is vacuous (no finite conditional gap at the certified tilt, row (BJ) G6) and on the certified regular side the measured drop constant is positive (rows (BL), (BK), (BQ)). Row (BF) of the note states the direction backwards and this run corrects it.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
