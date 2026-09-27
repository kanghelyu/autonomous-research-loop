# Retrospective: run 2026-10-26-masa-chain-kernel

- run closed: 2026-09-23T13:38+08:00
- terminal state: SOLVED
- written by: the orchestrator of the run (unknown)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, `artifacts/provenance.jsonl`

## 1. What the run established

The note's `thm:isingchain` is now one end-to-end kernel statement for every `n`, inside the axis
model: **C1** `chain_max_closed_form` (the reduced function `g(u) = h²(n − Σu) + J²Σu_iu_(i+1)` is
bounded by `max(h²n, J²(n−1))` with **both** bounds attained), **C2**
`chain_maximiser_classification` (the maximising subsets are the empty set alone, the full set alone,
and exactly both at the critical ratio), **C3** `chain_Phi_max` (`Φ_max/2^n = max(h²n, J²(n−1))`).
3/3 verified at kernel grade, 0 errors, 0 warnings, no `sorry`, no `axiom`. The earlier runs' layers
are carried verbatim below the three statements, so nothing is cited that is not in the file except
the trace-factorisation identification, which C3 restates from its runs.

**Would the claims answer the criterion as written before those claims existed?** Yes, with the two
narrowings declared at SCOPE: the cube-to-`(ℝP²)^n` passage is *not* formalised beyond the
identification of C3 (ISSUE-1), and the family is the axis model with a uniform field, with C3's
`Φ_V` identification carried by citation (ISSUE-2). Both were written into the claims' `gaps` while
authoring and into the anchor's "not formalised" sentence before any claim existed, so nothing had to
be weakened once the proofs came out.

## 2. Where the workflow cost time

* SCOPE → DONE was under **16 minutes** wall clock, because the Lean file, the numeric channel, the
  claim set and every review file were authored before the run was opened.
* **Four compile-round repairs**, each reported by the compiler in full: two `if_pos` deprecations in
  the inherited layers (→ `ite_eq_left`, they would have been warnings), one `rw` with a metavariable
  in the `fun` argument of `Finset.sum_congr` (→ `simp only [show … from …]`), one `one_mul` where the
  goal had `↑n * 1` (→ `mul_one`), and one `ring` after a `rw` that already closed the goal.
* **The engine's first `ar verify` cache-hit** on `C1.lean` and `C1.weak.lean` means the file had
  already been compiled by the channel during `add-claim`; nothing changed between them.

## 3. What the run got wrong

* **The `--probe` exec overwrote the baseline artifact.** `ar exec --artifact CHAIN --probe` writes
  the *same* `artifacts/out/CHAIN.json`, so after following the runbook's two `exec` lines the
  recorded artifact was the perturbed table (sha `2c64befd…`) with the baseline's sha only in an
  earlier provenance record. Caught by reading `artifacts/provenance.jsonl` before `ar verify`; fixed
  by re-running the baseline exec last, which is what the earlier `masa-poly` run did too. **False
  verdict it would have produced:** the ledger's `OUTPUTS` sha would point at the probe table while
  its note described the baseline. Filed as ISSUE-3 (layer workflow).
* **A vacuous weak-probe is possible, and was avoided on purpose.** The engine's `too_weak` probe
  keeps only what precedes the **last** `:= by` in the file and appends one weak tactic. If the last
  declaration's own proof body contains a `have … := by`, that inner `:= by` is the last one, so each
  replica becomes "signature + a fragment of the real proof + one weak tactic" — a file that cannot
  elaborate at all, with the error sitting inside the replica's line range, and a replica whose range
  carries an error is counted as *not* closed. The probe then reports PASS without ever testing the
  statement. Measured on `masa-poly`: its probe file ends inside a `have`. Here the last declaration
  (`chain_Phi_max`) has no `:= by` in its body, so every replica is the full signature plus a single
  weak tactic, the errors land exactly on the tactic lines, and the probe is real —
  `scripts/weak_probe.py` runs the same replicas for all three registered names.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| cube → `(ℝP²)^n` not formalised (ISSUE-1) | question | no — needs a new claim |
| axis model + cited `Φ_V` identification (ISSUE-2) | question | no — needs the matrix layer in the same file |
| `--probe` exec overwrites the baseline artifact (ISSUE-3) | workflow | no — engine/runbook change |
| the vacuous `too_weak` probe when the last body contains `:= by` | engine | no — engine-layer observation |

## 5. Would the amendment have been right *before* this run?

* **Re-run the baseline exec last** (ISSUE-3): **yes**. The collision is a property of `run_script`,
  not of this run's script, and the runbook's two lines are exactly what produces it.
* **Take the cube-to-`(ℝP²)^n` step** (ISSUE-1): **yes** as the next target — it is what the note's
  "maximiser" language needs, and it was named as the boundary at SCOPE rather than fitted afterwards.
* **Carry the trace-factorisation identification into the same file** (ISSUE-2): **yes** for a future
  variable-field or general-graph assembly; **no** for this run, where citing it keeps the file on the
  chain's own cube picture.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| — | nothing landed outside the run's own deliverable | — |

## Deliberately not landed

| finding | why not |
|---|---|
| ISSUE-1, ISSUE-2 | both are new mathematical targets (a further claim, a further layer), not engine defects |
| ISSUE-3, the probe observation | engine/workflow layer; this run may not edit the engine, so they stay in the issue ledger |

## For the weekly job

Cluster ISSUE-3 with the other `ar exec` provenance findings (the same collision is visible in
`runs/2026-10-21-masa-poly`), and the probe observation with the `roundtrip.py` fidelity findings: both
are about a check whose *shape* makes it capable of a vacuous pass, which is the failure mode the
battery exists to prevent.