# Retrospective: run 2027-10-18-masa-f3-covariant

- run closed: 2026-09-25 (ledger `close`)
- terminal state: **PARTIAL**
- written by: formalization-engineer (the orchestrator of the run, unless stated otherwise)
- written: 2026-09-25
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger (`decisions.md`, D1–D8),
  `progress.log`, `archive/failures.jsonl`, `claims.jsonl`, `paper/REPORT.md`,
  `review/ATTACK-B1B2.md`, `review/REVIEW.md`

## 1. What the run established

A **scale-covariant replacement for the broken calibration `F3` exists and satisfies all
three of the freeze's requirements**: `R_p : Phi^p(V,C) = sum_s |d_s|^p <= sum_i |lambda_i(V)|^p`,
which is `p`-homogeneous (so invariant under `V -> sV` at every `p`), reduces **exactly** at
`p = 2` to `Phi(V,C) <= Tr(V^2)` with equality iff `V in C`, and admits the `p`-family by a
**re-derivation** (Schur majorization + Karamata) that was verified exactly on a box
containing the old failure point (`C_x`, `J = 3`, `h = 2`, `p = 5`: `2048 <= 6736`). The
deciding verdict is YES: the repaired class contains `t^2` and `t^5`, which are **not**
positive multiples of one another on the declared datum (`c = t^{-3}` gives `1/8`, `1/27`,
`1/64` at `t = 2, 3, 4`). The replacement's arithmetic is at **kernel** scope
(`lean/F3Covariant.lean`, `f3_covariant_replacement_arithmetic`, `lean_kernel = PASS`).

**The question that matters — would the claims the run verified answer the criterion as it
was written before those claims existed? NO, not entirely, and this is the retrospective's
most important line.** Conjunct (2) of the criterion (the repaired axiom table, every axiom
tagged, `F1` re-assigned off `FORCED`) is a **structural judgement with no computational
content**. It is delivered (`workstreams/C5.json`, `paper/REPORT.md` §3) but only as a
`kind: context` claim, which the battery gives **no verdict**, so it carries strength
`none` — strictly below the `symbolic` strength the criterion demands. No verified claim
carries the whole criterion, so **`G7` is unmet and the run closed `PARTIAL`** with no
`ar anchor --met` recorded. Three of the four conjuncts (1)(3)(4) and all four mandatory
controls are carried by verified claims; conjunct (2) is not.

## 2. Where the workflow cost time

Durations from `progress.log` (elapsed minutes at each beat).

| phase | cost | note |
|---|---|---|
| SCOPE | 22:45 → 22:57, ~12 min | mostly *reading*: the freeze, the previous run's claims/Lean/artifacts, `anchor.py`/`state.py`/`verify.py`/`roundtrip.py`/`lean.py`/`dispatch.py`, and the note's `prop:notachoice`. No dead end. |
| LITERATURE | ~1 min | the targeted/question shape was already settled by the SCOPE reading; the pass is one screen of Schur/Karamata/Horn. |
| HYPOTHESIS | ~1 min | five claim JSONs. |
| EXECUTE | ~2 min of compute | three `ar exec` runs, each ~0.2 s; the Lean file was written and compiled in the pre-flight. |
| VERIFY | 21.40 → 21.55 min beat, ~9 s wall | the three Lean channels cost **2.8 s** for the target file (Mathlib oleans warm) plus one weak-probe compile; `verified=4 failed=0 open=0 context=1`, no FAIL, no repair round. |
| REVIEW | ~1 min | reading the auditor's file; no re-entry. |
| PAPER | ~2 min | `paper/REPORT.md` + `ar render`. |

Real cost was **not** compute (≈15 s of battery) but **reading the engine** so that the
claims would pass the *first* battery run: the two things that would have cost a round were
found by reading, not by running — (i) `PROOF_WORDS` matches the bare word `theorem`, which
`C4`'s statement contained (see §3), and (ii) the anchor must be written before any claim
exists. Both were avoided; the battery ran once, green.

## 3. What the run got wrong

1. **`C4`'s statement contained the word `theorem`** ("So the theorem's precondition
   HOLDS"). `verify.PROOF_WORDS` matches `\btheorem\b` over `statement`/`comment`/`gaps`/
   `latex`, and `ar add-claim` **refuses registration** on it. *False verdict it would have
   produced:* none on its own, but the refusal would have been read as "the claim asserts a
   proof", pushing the author toward registering a genuine numeric claim as `kind: formal`
   — a mislabelled claim, i.e. exactly the defect the screen exists to prevent, produced by
   the screen. Fixed by rewording to "the premise the anchored statement needs", recorded as
   **D6** in `decisions.md` and disclosed in `paper/REPORT.md` §8, because rewording to pass
   a screen is available and must be a decision in the open.
2. **The axis-box columns were asserted, not computed.** `artifacts/scripts/f3c_controls.py`
   wrote the axis box's Schatten column, margin and hold flag as `str(phi)`, `"0"`, `True`,
   and `old_f3_fails_at` as a literal string; `f3c_replacement.py` and `f3c_verdict.py` had
   the all-`x` diagonal and the axis value typed in. Found by the **counterexample auditor**
   (`review/ATTACK-B1B2.md` §A9.4), fixed by the producer before the freeze. *False verdict
   it would have produced:* a reader could have believed the control *tested* the axis box
   when it only *restated* the freeze's formula. The values were correct
   (`[-8, 0, 16, 48, 112]`), so no number moved; the fix replaces an assertion by a
   computation. Recorded as **D7**.
3. **`rec` in the criterion demanded `symbolic` strength and conjunct (2) cannot reach it.**
   This is not a mistake in the work but a mismatch between a criterion clause that is
   *structural* and an evidence ladder that is *computational*. It is reported, not
   papered over: §7 of `paper/REPORT.md` and §1 of `review/REVIEW.md` name it.
   *False verdict it would have produced:* had the run cited `C1,C2,C3,C4` at
   `ar anchor --met`, `G7` would have closed, `decide_terminal` would have returned
   `SOLVED`, and the record would have read "the anchored criterion is discharged by claims
   that passed the battery" while clause (2) was carried by no verified claim — a green
   terminal over an overstated result.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a numeric claim stating a *premise* is refused because the word `theorem` appears in its prose | **engine** (`PROOF_WORDS` is comment-blind and matches the noun, not a proof assertion) | **no** — issue ledger entry with the false verdict; a targeted fix is a predicate change and belongs to the weekly job |
| a control script may hardcode the columns it is supposed to compute, and no channel catches it | **workflow** (the auditor caught it; `hardcode_scan` only looks for ≥6-digit decimal literals, and the axis values are small integers) | **no** — fixed in *this* run's script only |
| a criterion clause that is structural (a tag table) cannot be carried by the `symbolic`-strength ladder | **question** | **no** — it is a property of the anchored criterion for this run |
| the checklist phrase "the theorem's precondition" in the freeze leaks into a claim's prose | **brief** | **no** — the freeze is frozen; noted for future briefs |

## 5. Would the amendment have been right *before* this run?

* *"Do not write `theorem` in a non-`formal` claim's prose"* — **no.** That is fitted to
  this run: the screen is doing its job on the claims it was designed for, and a global
  prohibition would push authors to drop the word where it is correct. The right amendment
  is to `PROOF_WORDS` (drop the bare nouns, keep the verbs: `is proved`, `the proof of`,
  `formaliz*`), and that is an engine change with its own blast radius.
* *"Every control script must compute, not restate, its columns"* — **yes, and it would
  have been right before this run**, which is why it was applied here. It is a general
  property of the provenance layer: a column that restates the freeze's formula is not
  evidence for the formula.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `artifacts/scripts/f3c_controls.py` | the axis-box operator `V_axis = 2*(Z (x) Z)` is built, and its spectrum, diagonal, Frobenius mass, margin and hold flag are computed from the matrix; `old_f3_fails_at` is derived from the table | run-local |
| `artifacts/scripts/f3c_replacement.py` | same axis-box computation in the box table | run-local |
| `artifacts/scripts/f3c_verdict.py` | the all-`x` absolute diagonal and the axis value are computed from the operators instead of typed in | run-local |
| `workstreams/C4.json` | "the theorem's precondition" → "the premise the anchored statement needs" | run-local |
| `decisions.md` | D6 (the reword) and D7 (the compute-not-assert fix) recorded with their risks | run-local |
| `paper/REPORT.md` §9 | the seven things the product does **not** establish | — |

## Deliberately not landed

| finding | why not |
|---|---|
| a `PROOF_WORDS` amendment (drop the bare nouns) | engine layer; a run may not edit the engine, and the fix's blast radius spans every run. Registered for the weekly job instead. |
| a `hardcode_scan` extension to small-integer columns | engine layer, and the general form ("did the script compute the column it reports?") is not decidable by a literal scan; the working check is the independent auditor. |
| re-tagging conjunct (2) as a criterion that demands `finite` rather than `symbolic` | the criterion is hash-frozen; a run may not lower it. It is reported as the reason `G7` is unmet, and the orchestrator may read it differently. |

## For the weekly job

Cluster with `2027-10-17-masa-class-forcing` (the same axiom-table problem, one formulation
earlier) and with `2027-10-02` (`ISSUE-4`, the ordering guard's blind spot, which the
CRITERION-ORDER RULE v2 here addressed but did not close).

* **`PROOF_WORDS` is comment-blind and matches bare nouns** — layer `engine`. Evidence:
  `arlib/verify.py` `PROOF_WORDS`; `arlib/cli.py` `cmd_add_claim`; this run's `C4` refusal
  avoided by rewording. False verdict: a numeric claim's incidental use of the word
  "theorem" is read as a proof assertion, and the cheapest route past it is to mislabel the
  claim `formal`.
* **a control that restates its criterion is not evidence for it** — layer `workflow`.
  Evidence: `review/ATTACK-B1B2.md` §A9.4 (independently found); `ch_hardcode` in
  `arlib/verify.py` only flags ≥6-significant-digit decimal literals. False verdict: the
  axis-box control passes `hardcode_scan` while testifying to itself.
* **a structural criterion clause cannot be discharged on a computational ladder** — layer
  `workflow`/`question`. Evidence: this run's `PARTIAL` and `paper/REPORT.md` §7. False
  verdict: `SOLVED` recorded for a criterion one conjunct of which no verified claim carries.
