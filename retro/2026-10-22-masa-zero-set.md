# Retrospective: run 2026-10-22-masa-zero-set

- run closed: 2026-09-23T13:28+08:00
- terminal state: SOLVED
- written by: the orchestrator of the run, inline
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The counting half of the thinness of the tie set is closed **in its multivariate form**, which is the
form the genericity argument consumes. Y1 `poly_zero_set_interior_empty`: the zero set of a nonzero
real polynomial in finitely many variables has empty interior. Y2 `poly_nonvanishing_dense`:
equivalently its complement is dense. Y3 `family_nonvanishing_dense`: for a finite family of nonzero
polynomials the set where every member is nonzero is dense, because the union of the zero sets is the
zero set of the product and the product is nonzero in a domain. 3/3 at kernel grade, 0 errors,
0 warnings, no `sorry`, no custom axiom.

**Would the claims answer the criterion as written before those claims existed?** Yes, with one
declared narrowing. The criterion asks for the three statements at kernel grade plus a run-level
numeric channel with a constructed tooth; all three verified at `kernel` and the artifact exists with
its tooth firing. The narrowing relative to the *question* is codimension — the question's phrase
"the last named obstruction" is answered by saying that the obstruction was wider than the need, and
the part of it that is not needed is named as ISSUE-1 rather than proved. That decision was written
into the anchor at SCOPE, before any claim existed.

## 2. Where the workflow cost time

* **Open → DONE was about 4.2 minutes**, and the Lean file, the numeric channel and the claim
  generator were authored before the run was opened. The engine's own compile of the file was a
  cache hit (3.3 s) on every one of the three Lean channels, because the file had been compiled during
  authoring; the warm LSP session was opened once and answered `lean_diagnostic_messages`,
  `lean_multi_attempt` and `lean_verify` from that one server.
* **The drafting cost was in retrieval, not in proof search.** Every non-obvious Mathlib name
  (`MvPolynomial.funext`, `MvPolynomial.comp_aeval_apply`, `Polynomial.eq_zero_of_infinite_isRoot`,
  `interior_eq_empty_iff_dense_compl`, `mem_nhds_iff_exists_Ioo_subset`, `map_prod`'s argument order)
  was looked up in the Mathlib source tree before being written down, and the one place that cost a
  round was `map_prod`: recent Mathlib takes `(f) (g) (s)`, not `(f) (s) (g)`, and the compiler said so
  in one line. So the run had **no lemma-name guessing and no failed retrieval**, which is the
  difference between this drafting loop and the one the record describes for earlier runs.
* **Three mechanical misses, all found and all cheap to fix:** `MvPolynomial.funext` and
  `comp_aeval_apply` needed explicit named arguments because `rw` does not match `Polynomial.eval t`
  against `↑(Polynomial.aeval t)` (definitionally equal but not syntactically); `mkclaims.py` was
  written without the line that copies the Lean file into the run, which would have failed
  `lean_kernel` with "Lean source file missing"; and the `ar exec --probe` run was issued last, which
  left the probe's output on disk as the recorded artifact until the baseline was re-run.
* **The `record` call needed a second run.** The first used `--run-dir` and omitted `--terminal`, so
  the run was closed with no terminal state recorded and `ledger.py check` said so. The re-record fixed
  it. (The runbook writes the flag as `--terminal-dir`, which is not an option of `ledger.py record`;
  `--run-dir` is.)

## 3. What the run got wrong

* **The weak-tactic probe reported that all fourteen weak tactics closed all three statements.** The
  probe file's path was passed relative to the caller while `lake env lean` runs with
  `cwd = $AR_MATHLIB`, so the compiler was handed a file that did not exist, produced no per-line
  diagnostics, and the line-range attribution then counted every tactic as unrefuted. **The false
  verdict it would have produced**: that Y1, Y2 and Y3 are trivialities provable by `trivial` and
  `rfl` — three FAILs on the three statements the run exists to establish. This is the sixth
  occurrence of the record's recurring family (a check that cannot fire), and the second time this
  **same script** has produced a false all-closed result: the template's own comment records the first,
  where errors were searched for by declaration name instead of attributed by line range. Filed as
  ISSUE-2. The fix is `.resolve()` on both paths, plus the general rule that any path handed to a
  subprocess running under a different `cwd` must be resolved first.
* **The three claims declare no `script`, so no structural channel ran for them.** The run-level
  numeric artifact was checked by hand for reproducibility, hardcoding and probe sensitivity
  (`942d69cda5f1a644` twice; zero six-significant-digit literals; `942d69cda5f1a644 → 4ef0b2e10e5664d6`
  under `AR_PROBE=1`) but the engine checked none of the three. **The false verdict it would have
  produced**: `verified` at kernel scope with every numeric channel `SKIP`, which a reader can take as
  "nothing numeric was checked" or, worse, as "the numbers were fine because the claims are verified".
  Filed as ISSUE-3; the fix is one line in `mkclaims.py` (attach the run-level script to at least one
  claim before the freeze).
* **Two ledger texts were corrupted by shell quoting.** Backticked words inside a double-quoted
  argument to `ledger.py issue` were executed as command substitutions, so ISSUE-2 lost two tactic
  names and ISSUE-3 lost one verdict word; the registry is append-only, so ISSUE-4 records the
  corruption and the intended sentences. **The false verdict it would have produced**: a reader of
  `ISSUES.md` sees two sentences with a hole in them and cannot tell whether something was omitted or
  lost — and the vocabulary this ledger is made of is exactly tactic names and verdict words.
* **What the run got right, and is worth keeping.** The claims' statements are extracted from the file
  and the anchors checked against the extracted text at claim-generation time; the numeric channel's
  teeth are load-bearing in its own `pass`; the codimension boundary is stated in the anchor, in every
  claim's `gaps`, in SCOPE, in HYPOTHESIS, in REVIEW and in the ledger, and it was decided before the
  freeze rather than discovered at review.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| codimension is open: empty interior is not codimension one, and the semialgebraic dimension statement is neither implied nor consumed | question | no — ISSUE-1, and it is now narrowed to exactly the codimension question |
| a path handed to a subprocess that runs under a different `cwd` must be resolved | workflow | yes — one line in this run's probe, and the runbook's helper could carry it |
| a run-level artifact is not checked by any channel, so its reproducibility and probe sensitivity are hand-measured | workflow | no — ISSUE-3, one line in `mkclaims.py` away |
| backticks inside a double-quoted argument to a shell command are command substitutions | workflow | yes — and it is the ledger-side twin of the union run's mistyped-hash issue |
| `--terminal-dir` is not an option of `ledger.py record` | workflow | yes — the flag is `--run-dir`, and the omission is silent until `check` |

## 5. Would the amendment have been right *before* this run?

* **"Any path handed to a subprocess that runs with a different working directory must be resolved
  first."** Yes, and it is not fitted to this run: the failure mode is that the subprocess reports
  nothing, which is indistinguishable from success everywhere in the engine. It is the same shape as
  the union run's `files_in` helper and as the runbook's own warning about `AR_LAKE`/`AR_MATHLIB`
  being invisible to a process.
* **"A helper that reports total success on a non-trivial statement is a defect signature, not a
  result."** Yes. This is the positive form of the record's recurring rule, and it would have caught
  this failure on the first invocation rather than after a compile by hand.
* **"`--terminal-dir`"** — no, that is a runbook typo, not a rule; corrected to `--run-dir --terminal
  <STATE>`.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| this file | the three defects and the two workflow rules | — |

## Deliberately not landed

| finding | why not |
|---|---|
| the semialgebraic dimension statement | it is a *question* (ISSUE-1) and a substantial new development, not an amendment; it is now known to be needed only for codimension |
| attaching the run-level script to a claim | the engine's own field set already allows it (the freeze hashes `script`/`artifact`), so ISSUE-3 is a one-line change to a run's `mkclaims.py` rather than a rule; it is recorded for the next run to take |
| the general statement that Y1–Y3 hold for arbitrary `σ` | it is *proved* (the helper has no finiteness hypothesis) and deliberately not claimed: the claim is stated for the finite case because that is what the interaction data is, and the asymmetry is recorded in each claim's `gaps` rather than turned into a wider claim |

## For the weekly job

Cluster with run `2026-10-21-masa-poly` (whose X1 this run takes to several variables), with
`2026-10-20-masa-thin` and `2026-10-19-masa-generic` (whose ISSUE-1 named the dimension obstruction
this run shows to be wider than the need), and with `2026-10-18-masa-union` (whose ISSUE-2 is the
mistyped-hash version of the same shell-quoting family as ISSUE-4 here). The check-vacuity family is
now six occurrences and remains the strongest candidate for a workflow-layer change; the new
observation this run adds is that the *positive* form — a helper that reports total success where
success is not expected — is the cheapest detector of it, and would have fired here before any other
signal.