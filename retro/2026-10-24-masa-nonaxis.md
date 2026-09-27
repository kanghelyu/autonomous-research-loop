# Retrospective: run 2026-10-24-masa-nonaxis

- run closed: 2026-09-23T13:30:39+08:00
- terminal state: SOLVED
- written by: the orchestrator of the run, unless stated otherwise
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

Run 27's kernel-proved "general two-body corner reduction" is a theorem about the **sum-of-squares**
reading of the reduced functional, and that reading equals `Φ_V/2^n` only when each site pair carries
one Pauli product. For a general `3×3` coupling the square of the bilinear form carries cross terms, and
the reduction is **false**: at the explicit two-site witness `J = [[1,1,0],[1,1,0],[0,0,0]]`, `h = 0`,
`n₁ = n₂ = (1,1,0)/√2`, every axis assignment is strictly dominated (axis maximum `1`, attained at
`4` of the `9` assignments, against the true `4`); the sum-of-squares reading of the same data, summed
over all `four` nonzero Pauli products, is at most `1` over admissible `u`; and the obstruction is
exactly the cross term of the square of the bilinear form, which at the witness is `3`, the gap between
`4` and `1`. 3/3 at kernel grade, 0 errors, 0 warnings. The numeric channel builds `V` as an explicit
`4×4` Hermitian matrix, measures `Φ_V/2^n` from the **definition**, and carries a constructed tooth
(a single Pauli product) where the reduction *does* hold.

**Would the claims answer the criterion as it was written before those claims existed?** Yes. The
criterion was written at SCOPE, before any claim, and names exactly N1, N2, N3 at kernel grade plus the
measuring numeric channel. The run kept to it. The one thing that *is* declared — and it is the run's
ISSUE-2, not a narrowing of the criterion — is the honest boundary: this refutes the **route** through
the `3^#sites` axis assignments, **not** the hypothesis `(RH)` of the note's `thm:generic`.

## 2. Where the workflow cost time

* **SCOPE → DONE was 6.8 minutes**, with the Lean file, the numeric channel and the claim set authored
  before the run was opened, so the engine's own work was one battery pass.
* **Three Lean proof iterations**, all reported by the compiler in full. Two were API facts worth
  recording because they cost the most: `simp only [Jc]` unfolds an `if`-on-`Fin`-literals definition
  but does **not** decide `(0 : Fin 3) = 2` — the condition is reduced to `False` and the `if` is left
  standing, so the `decide`-powered simplifier plus `reduceIte` was needed
  (`simp (config := { decide := true }) only [Jc, reduceIte, …]`); and `mul_le_one` does not exist in
  this Mathlib, `mul_le_mul … zero_le_one` does. Both substitutions were checked against the goal state
  at the failing line (`lean_goal`) rather than guessed.
* **One real claim correction**, before the freeze — see §3. It cost nothing because it was caught at
  authoring time by re-reading the claim against what the Lean statement actually contained.
* **The numeric channel ran in `0.06 s`** and needed no repair; its first version already carried the
  tooth `T3`: a single Pauli product where the cross terms vanish and the reduction holds.

## 3. What the run got wrong

* **The first draft of N2's Lean statement was `u 0 0 * u 1 0 ≤ 1`** — a single product, a trivial
  corner bound, and crucially **not the content of the claim**: it did not mention the four couplings,
  so it was not the identification failure the paper would cite it as, and a statement quantified over
  one product would still be true when the reading is false. It was rewritten to the sum over the four
  coupling indices, `Σ_k (Jw k)^2 u (aw k) (pw k) * u (bw k) (qw k) ≤ 1`, and the claim's prose and
  `anchors` were changed with it. **The false verdict it would have produced:** "the sum-of-squares
  reading over the couplings of a general two-body V is at most one, kernel-checked" — a paper
  sentence citing N2 as the machine-checked form of the identification failure while the extracted Lean
  statement contained no sum over couplings at all. Caught and fixed before the criteria freeze, and
  recorded in `review/REVIEW.md` §4 rather than hidden.
* **The engine's weak-tactic probe replicates the last declaration only.** For this three-claim file
  that is N3 `cross_term_is_the_obstruction`; N1 and N2 would have been covered by a probe that tested
  the *wrong* statement, and a probe of the wrong statement passes silently. Mitigation: the local
  `scripts/weak_probe.py` builds one replica file per registered name and reports `closed_by=[]` for all
  three, and `review/EXECUTE.md` says so. **The false verdict it would have produced:** "none of the 14
  weak tactics closes N1" — a statement about N3's statement, reported as a statement about N1's.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the note's line 2375 reads run 27's Lean as a reduction for a general two-local `V`; it is false | question | ISSUE-1 (the note has one writer; this run does not touch the `.tex`) |
| `(RH)` at a general `V` is open again, and its finiteness half is not a finite-assignment statement | question | ISSUE-2 |
| the engine's weak probe replicates the last declaration only, so earlier claims in a multi-claim file get a probe of the wrong statement | workflow | no — recorded here; the run's local `weak_probe.py` is the supplement, and this is the same limitation `ar-run-masa-poly` recorded |
| `simp only [def]` does not decide `Fin`/`Nat` literal equalities inside an `if`; `decide`-enabled `simp` plus `reduceIte` does | brief | no — it belongs in the formalizer's brief, not in one run |

## 5. Would the amendment have been right *before* this run?

* **The N2 statement correction: yes.** The claim is the identification failure, and a statement about
  a single product is not that, before or after this run.
* **A formalizer's-brief note on `decide`-powered `simp`: yes.** The failure is not specific to this
  witness; any definition that branches on `Fin`/`Nat` literal equality has it.
* **An engine change to the weak probe: not from this run alone.** The run's local probe is a
  workaround, not a measurement of the engine's cost, and the same limitation was already recorded by
  `ar-run-masa-poly`; a second observation is data for the weekly job, not a fix.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | the run's findings are ledger entries and a workaround, not engine edits | — |

## Deliberately not landed

| finding | why not |
|---|---|
| the engine's single-declaration weak probe | an engine change; this run may not land it, and one more observation belongs with the existing record |
| editing the note's line 2375 | the note has one writer (a later run); this run files ISSUE-1 instead |

## For the weekly job

* `2026-10-24-masa-nonaxis` ISSUE-1 and ISSUE-2 (layer `question`): the overclaiming status sentence
  and the open `(RH)` boundary; cluster with the note-revision run that owns the `.tex`.
* the multi-claim weak-probe limitation (layer `workflow`): cluster with `2026-10-21-masa-poly`, which
  recorded the same thing, and with the engine proposal for per-claim probe files.