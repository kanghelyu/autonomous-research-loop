# Run 2026-11-05-masa-rh-n3-probe

| | |
|---|---|
| opened | 2026-09-23T19:59:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rh-n3-probe` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T20:25:06+08:00 |

## The question, verbatim

> At n = 3, does there exist a K-local traceless Hermitian V whose maximiser set on (RP^2)^3 is not the finite sign-orbit locus -- a positive-dimensional maximiser set, or a degenerate maximiser -- outside the known degenerate loci (c = 0, some field zero)?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1,C2,C3
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 + freeze; G3 RHPROBE.json/RHPROBE_WIT.json/RHPROBE_TEETH.json; G4 ar verify: verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 paper rendered from C1-C3

## What the run established

A witness exists at n = 3 outside the two known degenerate loci: the member V = sigma_x(1) + sigma_x(2) + sigma_z(3) + sigma_y(1) sigma_x(2) (nonzero coupling, all fields nonzero) has the maximiser set {n_1z = 0, n_2 = +-e_x, n_3 = +-e_z} --- four circles --- with the exact certificate 3 - F = (1-a-b) + (1-m)(1+b) + (1-d), degenerate Hessians and a failing drop; and the exhaustive box of 186624 one-bond integer members splits exactly into 41472 positive-dimensional (a coefficient tie, the graph family's vanishing margin) and 145152 finite non-degenerate.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
