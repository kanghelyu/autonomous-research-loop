# Run 2026-10-27-masa-varfield-kernel

| | |
|---|---|
| opened | 2026-09-23T13:53:04+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-varfield-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T14:03:51+08:00 |

## The question, verbatim

> Assemble the paper's variable-field chain theorem of thm:varfield end to end at kernel grade, including its exceptional set as an explicit finite union of hyperplanes. On the n-site chain V = J sum_{i=1}^{n-1} sigma_z^(i) sigma_z^(i+1) + sum_{i=1}^{n} h_i sigma_x^(i), with reduced function g(u) = sum_i h_i^2 (1 - u_i) + J^2 sum_{i=1}^{n-1} u_i u_{i+1} on the cube [0,1]^n, W(S) = J^2 adj(S) - sum_{i in S} h_i^2 and H = sum_i h_i^2: does every cube point satisfy g(u) <= H + max_{S subset [n]} W(S), with the maximum attained at the vertex of some subset? If the vertex values W(S) are pairwise distinct, is the maximising subset unique and is the cube maximiser the vertex of that subset? And in the trace-factorised coordinates X_i = h_i^2, Y = J^2, is the exceptional set -- the union of the ties W(S) = W(S') over the pairs S != S' -- the zero set of a nonzero polynomial, and therefore of empty interior with dense complement?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: V1,V2,V3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

V1 varfield_max_closed_form, V2 varfield_maximiser_off_hyperplanes and V3 varfield_exception_meager kernel-proved for the variable-field Ising chain on n sites: the reduced function is bounded on the cube by H + max_S W(S) with that value attained at a vertex, the maximising subset is unique and the cube maximiser is its vertex whenever the vertex values are pairwise distinct, and in the trace-factorised coordinates the exceptional set is the zero set of an explicit nonzero polynomial (the product of the linear forms W(S) - W(S')), hence of empty interior with dense complement. 3/3 verified at kernel scope, 0 errors, 0 warnings, no sorry, no custom axiom; corroborated by run-level artifact artifacts/out/VARFIELD.json (6108 vertices, 496 interior points, 60 teeth refuted).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
