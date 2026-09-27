# Run 2027-03-18-masa-offlocus-kernel

| | |
|---|---|
| opened | 2026-09-25T01:00:11+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-kernel-simplest-rank2` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:07:21+08:00 |

## The question, verbatim

> The campaign's drop half is kernel on the rank-one locus of the two-site coupling matrix; off that locus the campaign has no Lean statement at all (row (FG), run ar-run-masa-oprh-drop-conjunct-named). Question: prove in Lean/Mathlib, at kernel grade, the drop inequality for the SIMPLEST off-locus class. Declare the class explicitly and start from the smallest: the pure two-site coupling functional F = n_a^T M0 n_b with M0 = [[0,1,0],[1,0,0],[0,0,0]] on unit axes, at the maximiser(s) of F, with an explicit positive modulus c in F(y) <= F(x) - c * sum_i (1 - (x_i . y_i)^2). If the pure-coupling statement resists, shrink to the one-parameter sub-class (the two axes in a declared plane, or the symmetric sub-class x_a = x_b) and NAME the missing lemma as a question-layer issue rather than widening. Add the field terms only if the pure statement closes. One-line signatures ending in `:= by`, import Mathlib (plus earlier campaign files only if named), no sorry, no axiom, compiles inside flock /tmp/masa-lean.lock with MAX=2, and the file's LAST declaration must be one the weak tactic cannot close. Deliverable: the Lean file, its compile record, the exact modulus and the declared class.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the Lean file proves, at kernel grade with 0 errors and 0 warnings, that the M0 datum has a positive-dimensional maximiser family and NO positive drop modulus; ar verify: verified=4 failed=0 open=0, all four claims at kernel scope
- the criterion discharged by: K1, K2, K3, K4 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3,K4 frozen; G3 lean/round1/C1.lean; G4 ar verify: verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 K1,K2,K3,K4; G7 ar anchor --met

## What the run established

At the campaign's smallest off-locus datum M0 there is NO positive drop modulus, at kernel grade: the maximiser set is the circle n1 theta = (cos,sin,0), n2 theta = (sin,cos,0) on which Phi = 1, the site exchange (e1,e0) is a distinct second maximiser at displacement 2, so the drop inequality reads 1 <= 1 - 2c; the frozen question's requested positive modulus is refuted, not shrunk
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
