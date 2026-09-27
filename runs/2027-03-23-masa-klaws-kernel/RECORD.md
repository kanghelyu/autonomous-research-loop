# Run 2027-03-23-masa-klaws-kernel

| | |
|---|---|
| opened | 2026-09-25T01:10:51+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-k-laws-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:25:11+08:00 |

## The question, verbatim

> Row (FH)'s question and run ar-run-masa-klocal-k-laws-proof state the two laws of the K-ladder: the number of data admitting no positive modulus, and the number with a non-positive declared margin, on the declared box (one K-site term coef * sigma_{a_1} tensor ... tensor sigma_{a_K}, coef in {0,1}, a_i in {x,y,z}, plus the uniform axis-aligned field m e_sigma, m in {1,2}, decided at the 3^K axis tuples by F(v) = m^2 * #{i : v_i = sigma} + coef * [v = a]). The machine evidence covers K = 1..7 by exact census; the arbitrary-K quantifier rests on an analytic count only, and that run's own criterion demanded kernel evidence no claim of it could reach (it declared ar anchor --scope kernel for a finite-census lane and closed PARTIAL). Question: state and prove in Lean/Mathlib, for arbitrary K, the two counting theorems over Fin K -> Fin 3 -- the tie set is exactly {v : v = all-sigma or (v = a and #{i : a_i = sigma} = K-1)} under coef = 1 and m = 1, and the margin test is decidable from (coef, m) alone. A kernel theorem at fixed K first and then the general K is acceptable if the general statement resists; if it resists, NAME the missing generalisation as a question-layer issue rather than widening. The criterion must be declared --scope kernel, and the file's last declaration must be one the weak tactic cannot close. Deliverable: the Lean file with arbitrary-K counting theorems, the compile record, the two exact laws with their K-dependence, and the census agreement at K = 1..7.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the two K-ladder laws are established in Lean/Mathlib for arbitrary K at kernel scope: the tie set is exactly the all-aligned tuple plus the word with one exceptional coordinate, and the margin is non-positive exactly for (coef,m) = (1,1); compile exit 0 with 0 errors and 0 warnings; census K=1..7 agrees exactly with the sibling run; 3/3 claims verified
- the criterion discharged by: L1, L2, L3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1,L2,L3 frozen; G3 artifacts/out/KLAWS.json + lean/compile-record.txt; G4 ar verify 3/3 (lean_kernel PASS on all three); G5 review/REVIEW.md; G6 L1,L2,L3; G7 ar anchor --met

## What the run established

arbitrary-K kernel laws: tie set {all-sigma, a} iff one exceptional coordinate; margin test decidable from (coef,m) alone; census 6K and 3^(K+1) at K=1..7
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
