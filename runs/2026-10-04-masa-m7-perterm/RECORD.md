# Run 2026-10-04-masa-m7-perterm

| | |
|---|---|
| opened | 2026-10-04T07:42:18+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/m7-perterm` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T07:53:12+08:00 |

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
- terminal reason: One M7 carrier (the per-term bound of the axis objective) is kernel-certified with diagnostics, sharpness input, a bad-hypothesis control and independent semantic rereading. It is PARTIAL, not SOLVED: it is one shared lemma, not the 34 items; the Matrix/singularValues route and the sigma_max=operator-norm identification are asserted, not formalised; and the rest of the M7 queue is open.
- the criterion discharged by: Lean carrier lean/lean/ar-run-masa-perterm/C1.lean, namespace AR, import Mathlib: (1) inner_sq_le_norm_sq_mul_norm_sq; (2) perterm_bound (unit u,v): (inner u (T v))^2 <= ||T||^2 = sigma_max(T)^2; (3) perterm_bound_general; (4) inner_sq_eq_of_parallel (Cauchy-Schwarz equality case); (5) axis_term_le on EuclideanSpace (Fin 3); (6) control_unit_hypothesis_needed (the unit hypotheses are necessary).
- gates and the evidence cited for each: kernel compile via 'cd /home/andy-lyu/lean-mathlib4 && lake env lean <carrier>' EXIT=0 with 0 warnings/errors/sorry (transcript compile.out.txt, self-check grep -c warning: = 0); #print axioms (audit) only propext/Classical.choice/Quot.sound and NO added axiom; no sorry/axiom/native_decide/heartbeat override; bad-hypothesis control non-vacuous (16>1); independent audit PASS-WITH-CAVEATS (faithful type, non-vacuous, recompile clean, no restatement); caveats folded

## What the run established

Advanced M7 by one kernel-certified carrier: the per-term bound (n1^T J n2)^2 <= sigma_max(J)^2 for unit axes -- the shared lemma of every 4.4 criterion run (eight records bound via the 'claims carried' header). Lean 4/Mathlib v4.35.0-rc2, import Mathlib, no sorry/axiom. Includes the un-normalised form, the Cauchy-Schwarz equality case, the EuclideanSpace(Fin 3) corollary and a bad-hypothesis control. Independent semantic rereading PASS-WITH-CAVEATS; the overstated 'sharpness' prose and the asserted sigma_max=||T|| identification are folded. No product edited; no push, no submission. Open: the Matrix/singularValues route and the other M7 items.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
