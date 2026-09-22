# Run 2026-10-02-masa-thin-exception

| | |
|---|---|
| opened | 2026-09-22T16:47:14+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-thin-exception` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T17:05:08+08:00 |

## The question, verbatim

> For the variable-field Ising chain, whose reduced vertex functional at the parameter point p = (J^2, h_1^2, ..., h_n^2) is W(S) = p_0 adj(S) - sum_{i in S} p_i, prove at kernel grade (Lean 4/Mathlib, no sorry, no custom axiom) that the coincidence locus of any two distinct subsets is closed, that the parameter points where all the W(S) are pairwise distinct are dense in the nonnegative quadrant (every point and every neighbourhood contains such a point, with the difference broken by an explicit perturbation), and that at such a point exactly one subset attains the maximum. This is the reduced-level kernel version of the note's claim that the exceptional set of the variable-field chain is contained in a finite union of hyperplanes, hence thin, and it is the shape of the program's final goal (unique selection off an explicit exceptional set) in a family where it does not depend on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: V1,V2,V3,V4
- gates and the evidence cited for each: G0..G7 true

## What the run established

The exceptional set of the variable-field chain is thin, at the reduced level and at kernel grade: it is contained in the coincidence loci of distinct subsets (V1), each such locus is closed (V2), the pairwise-distinct locus is dense in the nonnegative quadrant with a constructed perturbation (V3), and at such a point exactly one subset attains the maximum (V4). This is the shape of the program's final goal -- unique selection off an explicit thin exceptional set -- in a family where it does not depend on (RH). The passage to unique MASA maximisers is an input (vertex layer plus maxima-maximiser relation, both kernel elsewhere, the latter needing nonzero fields); the general two-local V remains conditional on (RH).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
