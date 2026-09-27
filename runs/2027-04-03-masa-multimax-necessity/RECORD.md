# Run 2027-04-03-masa-multimax-necessity

| | |
|---|---|
| opened | 2026-09-25T01:26:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-multimax-general-n-necessity` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:34:18+08:00 |

## The question, verbatim

> Run ar-run-masa-multimax-zero-kernel carried the sufficiency half of the multi-maximiser zero criterion as a KERNEL theorem for arbitrary N and arbitrary edge set (AR.unique_maximiser_univ), but the NECESSITY half only at the declared N = 2 (AR.witness_two_maximisers) plus the arbitrary-N value tie (sympy). Question: prove in kernel scope, for the declared witness data (endpoint a off-axis so w_a = -1, all other w_i = +1, unit magnitude, the single edge {a,b} with c = 1 and all other couplings 0) and ARBITRARY N >= 2 with b != a, the maximality for all S of G(S) <= G([N]), so that [N] and [N] \ {a} are BOTH maximisers at arbitrary N. The natural route is an inclusion-exclusion bound over the single edge; if it resists kernel scope, shrink to N <= 4 and NAME the missing lemma as a question-layer issue (never widen the claim). One-line signatures ending in `:= by`, import Mathlib plus the run's own earlier file only if it is named and readable, no sorry, no axiom, compile inside flock /tmp/masa-lean.lock with MAX=2, and the file's last declaration must be one the weak tactic cannot close. Deliverable: the Lean file, the compile record, the arbitrary-N maximality statement, and the missing lemma if the general case resists.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the necessity half of the multi-maximiser zero criterion holds in kernel scope at arbitrary N: for the declared witness data the full set dominates every subset and [N] and [N] minus the off-axis endpoint are distinct maximisers with equal value; exit 0 with 0 errors and 0 warnings; census N=2..8 agrees; 3/3 claims verified
- the criterion discharged by: M1, M2, M3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 M1,M2,M3 frozen; G3 artifacts/out/MULTIMAX.json + lean/compile-record.txt; G4 ar verify 3/3 (lean_kernel PASS on all three); G5 review/REVIEW.md; G6 M1,M2,M3; G7 ar anchor --met

## What the run established

arbitrary-N necessity: G(S) <= G([N]) for every S; G([N]\{a}) = G([N]); the two are distinct maximisers
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
