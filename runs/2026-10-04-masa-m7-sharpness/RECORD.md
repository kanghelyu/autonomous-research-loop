# Run 2026-10-04-masa-m7-sharpness

| | |
|---|---|
| opened | 2026-10-04T07:59:54+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/m7-sharpness` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T08:05:30+08:00 |

## The question, verbatim

> Use Skill: autonomous-research-loop continue researching according to plan

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: The attainment (sharpness) of the fixed-site reduction and the single-string bound, plus the unit-axis lemma, are kernel-certified and independently re-read, closing the sharpness boundary of the sibling carriers. It is PARTIAL, not SOLVED: the operator-norm identifications (sigma_max=||T||, ||x y^T||=||x||||y||) remain asserted not formalised, and the other M7 items are open.
- the criterion discharged by: Lean carrier lean/lean/ar-run-masa-sharpness/C1.lean, namespace AR, import Mathlib: (1) norm_smul_inv_norm_self: || ||v||^{-1} • v || = 1 for v != 0; (2) inner_fixed_site_sharp: for T v != 0, (inner (||T v||^{-1} • T v) (T v))^2 = ||T v||^2 (attainment of the fixed-site reduction); (3) rank_one_perterm_sharp: for x,y != 0, (inner (||x||^{-1} • x) ((inner y (||y||^{-1} • y)) • x))^2 = ||x||^2 ||y||^2 (attainment of the single-string bound).
- gates and the evidence cited for each: kernel compile via 'cd /home/andy-lyu/lean-mathlib4 && lake env lean <carrier>' EXIT=0 with 0 warnings/errors/sorry (transcript compile.out.txt, self-check grep -c warning: = 0); #print axioms (audit) only propext/Classical.choice/Quot.sound, no added axiom; no sorry/axiom/native_decide/heartbeat override; independent audit PASS-WITH-CAVEATS (faithful, set-ups match the sibling <= halves, non-vacuous x=3,y=5 gives 225=225); unit-axis caveat folded by adding norm_smul_inv_norm_self

## What the run established

Third M7 carrier: attainment/sharpness of the per-term bounds, closing the boundary flagged by the audits of m7-perterm and m7-singlestring. Proves the normalised vector is a unit axis, that the fixed-site reduction is attained at u ∥ Tv, and that the single-string (rank-one) bound is attained at n1 ∥ x, n2 ∥ y. Lean 4/Mathlib v4.35.0-rc2, import Mathlib, no sorry/axiom. Independent semantic rereading PASS-WITH-CAVEATS; the unit-axis caveat is folded. No product edited; no push, no submission. Open: operator-norm identifications and the other M7 items.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
