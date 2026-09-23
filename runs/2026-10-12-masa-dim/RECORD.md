# Run 2026-10-12-masa-dim

| | |
|---|---|
| opened | 2026-09-23T08:47:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-dim` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T08:47:54+08:00 |

## The question, verbatim

> Does the trace-preserving conditional expectation onto the product MASA determine that MASA exactly up to the site-wise sign, so that each pair of distinct product MASAs is separated by some interaction, and the pair kernel is a proper subspace -- the per-pair half of the obstruction dim L < dim V?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: (not yet fixed)
- the criterion discharged by: D1,D2,D3,D4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The per-pair half of the obstruction dim L < dim V is kernel: D1 proj_eq_iff (the projection at a direction determines the direction exactly up to sign), D2 proj_separates (distinct directions are separated by some traceless operator), D3 pair_kernel_dim_lt (the pair kernel is a proper subspace, so dim ker(P x - P x') < dim of the ambient space), D4 prod_proj_eq_iff (assembled over sites, the ambiguity is exactly the site-wise sign). Four claims, 4/4 at kernel grade in the first round, 0 errors and 0 warnings. The union over pairs remains open and the numeric channel DIMELL.json records the overshoot as a constructed tooth.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
