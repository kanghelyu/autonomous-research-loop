# Run 2026-10-01-masa-critical-tie

| | |
|---|---|
| opened | 2026-09-22T16:18:25+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-critical-tie` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T16:27:24+08:00 |

## The question, verbatim

> For the constant-field Ising chain on n qubits with nonzero real couplings J and h, prove at kernel grade (Lean 4/Mathlib, no sorry, no custom axiom) the critical-ratio tie of Theorem thm:isingchain: when h^2 n = J^2 (n-1) the maximiser set of the vertex functional W(S) = J^2 adj(S) - h^2 |S| is exactly the two extremes {empty, full}, and the tie condition is equivalent to |J|/|h| = sqrt(n/(n-1)). This is the last piece of thm:isingchain that is not yet kernel.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: T1,T2,T3,T4
- gates and the evidence cited for each: G0..G7 true

## What the run established

The critical-ratio tie of thm:isingchain is kernel: at h^2 n = J^2 (n-1) both extremes attain the maximum (T1), the maximisers are exactly the empty and full sets (T2), the tie is equivalent to |J|/|h| = sqrt(n/(n-1)) (T3), and the count is exactly two (T4). With this, thm:isingchain is kernel in every part; the only remaining item on rem:leancoverage's list is W = E_C(V). The numeric channel's first version had the ratio inverted and failed, which is the run's evidence that the check has teeth.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
