# Run 2026-10-03-masa-onebody

| | |
|---|---|
| opened | 2026-09-22T18:07:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-onebody` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T18:14:54+08:00 |

## The question, verbatim

> For the one-body (K=1) interaction V = sum_i h_i . sigma^(i) on n qubits, whose reduced functional over a product maximal commutative subalgebra with unit axes n_i is Phi_V / 2^n = sum_i (h_i . n_i)^2, prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axiom), for every n and over any real inner product space: (O1) the bound sum_i (h_i . n_i)^2 <= sum_i ||h_i||^2 for every family of axes with ||n_i|| <= 1 (no normalisation needed, the reduced functional being homogeneous of degree two in each axis); (O2) the maximiser classification on the all-fields-nonzero locus: equality holds if and only if every site is one of the two unit vectors along its field, n_i = +- h_i / ||h_i||, so the maximiser set there is exactly the 2^n sign points, i.e. one product MASA modulo the per-site sign; (O3) the exceptional set is exactly the zero-field locus: at a site with h_j = 0 the functional does not see n_j at all, and every unit vector is the j-th axis of a maximiser; (O4) non-degeneracy in the sharp form: whenever c <= ||h_i||^2 for every site, c * sum_i (1 - (hhat_i . n_i)^2) <= sum_i ||h_i||^2 - sum_i (h_i . n_i)^2, i.e. the drop dominates 2c times the squared tangent displacement, so the maximisers are strictly non-degenerate. Together this is the generic-finiteness-and-nondegeneracy hypothesis (RH) of the note, proved for the K=1 family at every n and with its exceptional set classified rather than merely contained: the second family after the twelve-parameter family in which the exceptional set is fully classified.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: O1,O2,O4,O3
- gates and the evidence cited for each: G0..G7 true

## What the run established

The K=1 one-body family is closed in the shape of the final goal, at the reduced level and at kernel grade (Lean 4/Mathlib, 0 sorry, no user axiom; 4/4 claims verified in the first battery pass): the reduced functional is bounded by sum_i ||h_i||^2 for sub-unit axes (O1); on the all-fields-nonzero locus equality holds iff every axis is one of the two unit vectors along its field, so the maximiser set is exactly the 2^n sign points, i.e. one product MASA modulo the per-site sign (O2); at a zero-field site every unit vector occurs as that site's axis of a maximiser, so the exceptional set is EXACTLY the zero-field locus, classified rather than merely contained (O3); and with c <= ||h_i||^2 the drop dominates c times the summed squared tangent displacement, i.e. non-degeneracy with modulus 2c (O4). Hence the note's (RH) is a theorem for the K=1 family at every n, and this is the second family whose exceptional set is fully classified. Independent numeric channel in explicit R^3 coordinates with four teeth (300/300 exact tangent drops, flatness visible only at zero field, sharp constant, load-bearing nonzero-field hypothesis). Boundary: reduced level; the passage to a unique MASA needs the vertex layer and the maximiser relation (kernel elsewhere); the general two-local V remains conditional on (RH).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
