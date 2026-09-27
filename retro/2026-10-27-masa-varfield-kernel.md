# Retrospective: run 2026-10-27-masa-varfield-kernel

- run closed: 2026-09-23T14:03:51+08:00
- terminal state: SOLVED
- written by: the orchestrator of the run, inline
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

`thm:varfield` of the note is now one end-to-end kernel statement at the reduced level, in one file.
V1 `varfield_max_closed_form`: the reduced function `g` of the variable-field Ising chain is bounded
on the cube by `H + max_S W(S)`, with `W(S) = J² adj(S) − Σ_{i∈S} h_i²`, and that value is attained at
the vertex of a maximising subset. V2 `varfield_maximiser_off_hyperplanes`: if the vertex values are
pairwise distinct then the maximising subset is unique and every cube maximiser is its vertex, so the
failure of uniqueness is exactly a tie of two vertex values — and the claim needs no positivity of the
fields, because the chain's assignments are the subsets and the inactive `y`-label never occurs (the
paper's step (3)). V3 `varfield_exception_meager`: in the trace-factorised coordinates `X_i = h_i²`,
`Y = J²` the union of the ties `W(S) = W(S')` is the zero set of one explicit **nonzero** polynomial,
the product of the linear forms `W(S) − W(S')`, hence of empty interior with dense complement. 3/3 at
kernel grade, 0 errors, 0 warnings, no `sorry`, no custom axiom.

**Would the claims answer the criterion as written before those claims existed?** Yes, with three
declared narrowings, all written at SCOPE before any claim existed. The criterion demands the three
statements at kernel grade plus a run-level numeric channel with constructed teeth: the three
verified at `kernel` and `artifacts/out/VARFIELD.json` exists with all 60 teeth refuted, including the
two structural ones that would have called a tie a failure. The narrowings relative to the *question*
are (i) the identification `Φ_V / 2^n = g` is cited from the trace-factorisation runs rather than
re-proved, (ii) the density is proved in the trace-factorised coordinates and the pullback to `(h, J)`
is not formalised, and (iii) the family is the chain of the axis model, not a general two-local `V`.
Each is an ISSUE with its false verdict, and none is a surprise found later.

## 2. Where the workflow cost time

* **Open → DONE was 9.63 minutes of engine time** (13:53:04 → 14:02:42), with the Lean file, the
  numeric channel, `mkclaims.py` and the five review files all authored before the run was opened.
  The engine's first compile of the 1757-line cumulative file took 8.1 s and every later channel was a
  cache hit, so the phase machine itself — anchor, fourteen literature passes, eight dispatch entries,
  seven gates, the battery, the render — was the whole of the cost, and it was seconds per command.
* **One repair round, in VERIFY, and it was caught by a channel rather than by a reader.** V1's
  `lean_statement_fidelity` came back `FAIL  [roundtrip] back-translation dropped numbers from the
  original: ['2']`, because the back-translation field carried boilerplate that did not mention the
  square, while V1's statement prose does. The fix used the engine's own `ar roundtrip` subcommand to
  write a genuine back-translation for each of the three claims; the hashed `statement`/`latex`/`lean`
  fields were **not** touched, and `ar dispatch --check` confirmed the criteria had not moved
  (`criteria unchanged since the freeze`). Cost: one extra battery run.
* **No lemma-name guessing, and three mechanical misses on the first build**, each reported by the
  compiler in one line and each fixed in place: `Finset.exists_mem_eq_sup'` returns
  `f b = s.sup' H f` and not the reverse, so the two places that needed `Wvf S₀ = sup'` needed
  `.symm`; `Whyp` had to be `noncomputable` because it depends on the noncomputable `adj`; and
  `if_pos` / `if_neg` are **deprecated** in this Mathlib in favour of `ite_eq_left` /
  `ite_eq_right`, which the 0-warning requirement catches.
* **The object was assembled by slicing, not by retyping.** The cumulative file is
  `masa-zero-set/C1.lean` lines 35–632, then `masa-chain-kernel/C1.lean` lines 42–924, then the new
  section, concatenated by a script with assertions on the slice boundaries. Zero naming collisions
  and zero transcription risk; the two source files were already compiling, so the layers arrived
  already kernel.
* **The weak-tactic probe was run with absolute paths from the start**, which is the fix for the
  defect `ar-run-masa-zero-set` recorded as its ISSUE-2 (a relative path made every weak tactic look
  as if it had closed every statement). No false pass was produced here.

## 3. What the run got wrong

* **The first registration of the claims carried a boilerplate back-translation.** V1's prose states
  the squared fields and the back-translation did not, so the roundtrip channel refused it. *False
  verdict it would have produced:* if the channel had defaulted to pass on an uninformative
  back-translation, the claim would have shipped with its English reading unexamined — exactly the
  silent weakening the field exists to catch. It was caught, and it took the `ar roundtrip` subcommand
  to fix without moving the freeze.
* **`mkclaims.py` was first written with the boilerplate back-translation baked in**, so re-running it
  would have regressed the fix. Corrected: the script now carries the three real back-translations,
  and the claim JSONs it produces match the recorded ones. *False verdict it would have produced:* a
  regenerated claim set that no longer agrees with the frozen, verified one while every hash still
  matched, since `roundtrip` is not in the criteria projection.
* **An `ar outputs` entry for the `review/` directory was recorded with no hash.** The tool warned
  that `check` would not accept it for a closed run; a file entry (`review/REVIEW.md`, with its hash)
  was added, and `check` now reports all records complete. *False verdict it would have produced:* none
  for the mathematics — but a directory in the deliverable table whose digest column is empty is a
  deliverable that cannot be shown to be the one the run rendered; better not to list it.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the identification `Φ_V / 2^n = g` is cited, not re-proved (ISSUE-1) | question | no — named in anchor, claims, SCOPE, REVIEW |
| the density is in trace-factorised coordinates, pullback not formalised (ISSUE-2) | question | no — named everywhere |
| the family is the axis model chain, not a general two-local `V` (ISSUE-3) | question | no — named everywhere, counterexample cited from `2026-10-24-masa-nonaxis` |
| the claims declare no `script`/`artifact`, so the numeric channel is run-level (ISSUE-4) | workflow | no — same arrangement as `ar-run-masa-zero-set`'s ISSUE-3 |
| a boilerplate back-translation is accepted by `mkclaims.py` and refused only by the battery | workflow | landed in this run: the script now carries real back-translations |
| `if_pos` / `if_neg` are deprecated in this Mathlib | engine (Mathlib drift) | landed in this run: the file uses `ite_eq_left` / `ite_eq_right` |
| an `ar outputs` entry for a directory has no hash | ledger | no — the file entry was added instead |

Default is *question*; three of the four recorded ISSUEs are.

## 5. Would the amendment have been right *before* this run?

* **Real back-translations in `mkclaims.py`, written at the same time as the statement prose.** Yes.
  The generator should never have shipped a field whose content is boilerplate: the roundtrip channel
  compares the original with the back-translation, so a constant string there makes the channel's
  number check fire on any prose that says anything about a square. The right rule is that
  `roundtrip.informal` is a genuine reading of the extracted signature, and the next run that copies
  this template inherits a script that does that.
* **`ite_eq_left` / `ite_eq_right` in the project's Lean convention.** Yes, and it is a drift, not a
  preference: `if_pos` / `if_neg` are deprecated in this Mathlib, so any run that uses them fails the
  0-warning requirement. Worth stating in the runbook rather than re-discovering per run.
* **Run-level numeric artifacts, with the two structural channels skipped for the claims.** Yes, as a
  workflow decision it is right — the criteria freeze would otherwise freeze a claim-level promise
  about a script the run does not intend to attach — but it should be a *declared* arrangement rather
  than an absence, which is what ISSUE-4 asks for.
* **NOT landed: declaring the run-level artifact on each claim.** No — that would put a claim-level
  promise about determinism and probe sensitivity into the frozen criteria, which this run's evidence
  does not support at claim level. It stays in the issue ledger.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `ar-run-masa-varfield-kernel/mkclaims.py` | the three real back-translations are baked into the generator instead of boilerplate | this run |
| `ar-run-masa-varfield-kernel/lean/round1/C1.lean` | the new section uses `ite_eq_left` / `ite_eq_right`, not the deprecated `if_pos` / `if_neg` | this run |
| `ar-run-masa-varfield-kernel/scripts/weak_probe.py` | copied from `ar-run-masa-zero-set` with absolute-path resolution kept and this run's three names | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| a claim-level numeric channel for these three claims | the criteria freeze would freeze a promise the run does not make; ISSUE-4 |
| the pullback of the density to `(h, J)` | a following run's task, not a boundary this one can close; ISSUE-2 |
| re-proving the trace factorisation for the chain | it is the earlier runs' kernel; ISSUE-1 |

## For the weekly job

Cluster ISSUE-1, ISSUE-2 and ISSUE-3 (layer `question`) with the same three boundaries in
`ar-run-masa-zero-set`, `ar-run-masa-chain-kernel` and `ar-run-masa-thin-exception`: they are three
runs of one lineage naming the same three cited inputs, and the weekly job should treat them as one
finding, not three. Cluster ISSUE-4 (layer `workflow`) with `ar-run-masa-zero-set`'s ISSUE-3: the same
arrangement, the same absence of a claim-level numeric channel.