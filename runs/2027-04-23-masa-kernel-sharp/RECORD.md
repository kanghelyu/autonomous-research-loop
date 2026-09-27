# Run 2027-04-23-masa-kernel-sharp

| | |
|---|---|
| opened | 2026-09-25T01:41:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-kernel-sharp-modulus` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:50:03+08:00 |

## The question, verbatim

> Run ar-run-masa-offlocus-kernel-simplest-rank2 (this window, note row (FW)) carried the off-locus drop to KERNEL grade on the degenerate class and REFUTED the positive modulus there: at M0 = [[0,1,0],[1,0,0],[0,0,0]] with unit axes the maximiser set is positive-dimensional and no c > 0 exists (Lean theorem `no_positive_modulus_at_M0`; witness (e0,e1) against its site exchange (e1,e0), both value 1, displacement exactly 2). That run's own question-layer issue says the class the frozen question should have named is sigma_1 > sigma_2 with the sharp modulus (sigma_1^2-sigma_2^2)/2 -- which is exactly the upper end of row (FT)'s census enclosure and the value that census records in its REVIEW beyond its verified claims.

Question: prove in Lean/Mathlib, at KERNEL grade, the SHARP POSITIVE modulus on a declared non-degenerate class. Declare the class explicitly -- begin with the two-site pure coupling Phi = (u^T M v)^2 for a DIAGONAL coupling M = diag(s1,s2,0) with s1 > s2 >= 0 on unit Bloch axes, which is the normal form of row (FV) -- and prove the sharp statement: the maximal modulus is exactly c* = (s1^2-s2^2)/2, attained, with (i) the upper bound c <= (s1^2-s2^2)/2 for every pair of distinct site data, and (ii) ATTAINMENT, by exhibiting an exact rational (or algebraic, with its minimal polynomial) witness pair attaining equality. If the general diagonal class resists, shrink to the smallest non-degenerate datum with an integer spectrum (e.g. diag(2,1,0)) and NAME the missing lemma as a question-layer issue rather than widening. Mandatory controls: the degenerate case must reproduce row (FW)'s c* = 0 (no positive modulus when s1 = s2), and the rank-one case must give c* = s1^2/2 (row (FT)'s rank-one control, where the enclosure's two ends coincide). One-line signatures ending in `:= by`, import Mathlib (plus earlier campaign files only if named), no sorry, no axiom, compiles inside flock /tmp/masa-lean.lock with MAX=2, and the file's LAST declaration must be one the weak tactic cannot close. Deliverable: the Lean file, its compile record with the import line verbatim, the exact modulus, the declared class, and either the sharp bound together with its attainment witness or the named gap.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the sharp positive off-locus modulus c* = (s1^2-s2^2)/2 is established in Lean/Mathlib at kernel grade for ARBITRARY s1 >= s2 >= 0 on the diagonal class: the bound holds for all unit axes and is attained at u = v = e1; the degenerate (c* = 0) and rank-one (c* = s1^2/2) controls hold in kernel scope; exit 0, 0 errors, 0 warnings; no shrink was needed; 3/3 claims verified
- the criterion discharged by: K1, K2, K3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3 frozen; G3 artifacts/out/SHARPMOD.json + lean/compile-record.txt; G4 ar verify 3/3 (lean_kernel PASS); G5 review/REVIEW.md; G6 K1,K2,K3; G7 ar anchor --met

## What the run established

sharp positive off-locus modulus at kernel grade: bound for all unit axes, attained at u=v=e1, so c* = (s1^2-s2^2)/2; degenerate and rank-one controls included
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
