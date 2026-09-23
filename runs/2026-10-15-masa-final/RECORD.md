# Run 2026-10-15-masa-final

| | |
|---|---|
| opened | 2026-09-23T09:20:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-final` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T09:20:38+08:00 |

## The question, verbatim

> Does the chain close for two sites -- is every admissible point of a general two-body reduced functional dominated by some axis assignment, is the functional then bounded by the vertex maximum, and does the same assembly hold for an arbitrary site type once the reduction is granted as the single hypothesis?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: (not yet fixed)
- the criterion discharged by: A1,A2,A3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The chain closed at two sites and the general reduction isolated: A1 two_site_reduction (the corner reduction at two sites, two applications of the one-site simplex bound, no induction -- the note's original two-qubit family), A2 two_site_bound (the assembly at two sites: reduction plus vertex bound gives the chain's conclusion), A3 assembly_bound (the assembly for an arbitrary site type with the reduction as the single hypothesis, which is where the chain isolates the one step that is not yet kernel). Three claims, 3/3 at kernel grade, 0 errors and 0 warnings.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
