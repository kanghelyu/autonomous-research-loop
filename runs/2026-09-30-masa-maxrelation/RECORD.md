# Run 2026-09-30-masa-maxrelation

| | |
|---|---|
| opened | 2026-09-22T15:46:03+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-maxrelation` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T16:12:15+08:00 |

## The question, verbatim

> For the product-MASA reduction of the qubit interaction V = sum over the edge set E of J_ij sigma_z^i sigma_z^j + sum_i h_i sigma_x^i, prove at kernel grade (Lean 4/Mathlib, no sorry, no custom axiom) that at any maximiser of the reduced functional Phi_V / 2^N = sum over e in E of J_e^2 (z_{e1} z_{e2})^2 + sum_i h_i^2 x_i^2 over the product of unit spheres (each site a unit Bloch vector in R^3): every site with nonzero transverse field has n_{i,y} = 0 and n_{i,x}^2 = 1 - n_{i,z}^2. This is the maximiser relation of Theorem thm:isingchain and Theorem thm:varfield, the remaining step listed in rem:leancoverage.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: M1,M2,M3,M4
- gates and the evidence cited for each: G0..G7 true

## What the run established

The maximiser relation of the MASA reduction is kernel: pointwise x^2 <= 1 - z^2 with equality iff y = 0; summed against nonnegative weights; and at any maximiser of F(z) + sum c_i x_i^2 over the product of unit spheres every site with c_i > 0 has y_i = 0 and x_i^2 = 1 - z_i^2; instantiated to Phi_V/2^N with c_i = h_i^2 at every site with h_i != 0. One item of rem:leancoverage's not-kernel list discharged; the h_i != 0 restriction is a correction to the note's phrasing, recorded in D1 and restated in every claim's gaps.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
