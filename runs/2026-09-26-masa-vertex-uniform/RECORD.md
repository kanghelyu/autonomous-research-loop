# Run 2026-09-26-masa-vertex-uniform

| | |
|---|---|
| opened | 2026-09-22T02:05:01+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vertex-uniform` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T02:05:25+08:00 |

## The question, verbatim

> For the constant-field Ising chain V = J sum_{i=1}^{n-1} sigma_z^(i) sigma_z^(i+1) + h sum_{i=1}^n sigma_x^(i) on n qubits, with arbitrary real J and h: prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the vertex layer of Theorem thm:isingchain and its derivation from thm:varfield -- a nonempty subset of the path has at most |S| - 1 internal bonds, the vertex maximum max_S (J^2 adj(S) - h^2 |S|) equals max(0, (J^2-h^2) n - J^2), and hence h^2 n + max_S (J^2 adj(S) - h^2 |S|) = max(h^2 n, J^2 (n-1)).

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
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

Formalized at kernel grade, for arbitrary n and real J, h, the uniform-field collapse of thm:varfield to thm:isingchain: the path forest bound adj(S) + 1 <= |S| for nonempty S (C1), the collapse max_S (J^2 adj(S) - h^2 |S|) = max 0 ((J^2-h^2)n - J^2) (C2), and thm:isingchain's vertex maximum h^2 n + max_S (...) = max (h^2 n) (J^2 (n-1)) (C3). This exhibits thm:isingchain as the constant-field slice of thm:varfield, as the note's rem:varcount says, and formalizes the note's stated forest-bound item for the path.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
