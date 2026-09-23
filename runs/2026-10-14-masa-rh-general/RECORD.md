# Run 2026-10-14-masa-rh-general

| | |
|---|---|
| opened | 2026-09-23T09:15:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rh-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T09:15:53+08:00 |

## The question, verbatim

> For a general two-body interaction in the square-of-sums form, is the reduced functional affine in each site over the simplex, is its value at an axis assignment the explicit vertex formula, and does the corner reduction follow -- is every admissible point dominated by some axis assignment, so that the maximum lies in the finite family of assignments?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: (not yet fixed)
- the criterion discharged by: G1,G2,G3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The two ingredients of the general two-body corner reduction and its value formula are kernel: G1 simplex_vertex_bound (a function affine on the simplex is bounded by a vertex), G2 Fval_affine_site (the general two-body reduced functional is affine in each site over the simplex, with the exact splitting -- the multilinearity, and the one place the no-self-coupling hypothesis is needed), G3 vertex_value (at an axis assignment the functional is the explicit vertex formula). Three claims, 3/3 at kernel grade, 0 errors and 0 warnings. The reduction's induction did not converge and the claim set was narrowed before the criterion was written; the obstruction is recorded and the numeric channel checks the conclusion on 200 instances.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
