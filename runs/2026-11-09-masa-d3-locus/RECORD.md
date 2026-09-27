# Run 2026-11-09-masa-d3-locus

| | |
|---|---|
| opened | 2026-09-23T19:59:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-d3-locus` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T20:30:18+08:00 |

## The question, verbatim

> At local dimension d = 3, on what set of instances does the corner reduction fail, and how does the failure scale with d and n — exact witnesses in at least two further structured families, and an explicit inequality description of the failure locus on a parametrised domain?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel at symbolic strength
- the criterion discharged by: L1, L2, L3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1,L2,L3; G3 artifacts/out/D3LOCUS.json; G4 ar verify 3/3 symbolic; G5 review/REVIEW.md; G6 L1,L2,L3; G7 ar anchor --met

## What the run established

On the declared box B=[0,2]^2 the d=3 corner reduction fails exactly when alpha>0 and holds exactly on the line alpha=0, with exact witnesses in the anchor (1,0), the rank-two same-direction family (1,1) and the rank-two cross-direction family Zhat(x)Xhat+Xhat(x)Zhat, plus the d=2 holding and the n=3 persistence.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
