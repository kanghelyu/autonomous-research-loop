# Retrospective: run 2026-10-02-masa-thin-exception

- run closed: 2026-10-02
- terminal state: SOLVED (4 claims, all `kernel`; 0 refuted, 0 open; first battery pass)
- written by: the orchestrator of the run
- material read: `ISSUES.md`, `RECORD.md`, `claims.jsonl`, `lean/round1/C1.lean`,
  `artifacts/out/THINTEST.json`, `note` `rem:varcount` and `thm:varfield`

## 1. What the run established

At the **reduced level**, the note's closing clause for the variable-field chain is kernel: the
exceptional set is contained in the coincidence loci (V1), each coincidence locus is closed (V2),
the pairwise-distinct locus is **dense** in the nonnegative quadrant with a constructed perturbation
(V3), and at such a point **exactly one** subset maximises (V4). This is the *shape* of the
program's final goal — unique selection off an explicit thin exceptional set — in the one family
where it does not rest on `(RH)`.

**Would the claims answer the criterion as it was written before they existed?** Yes: the anchor's
V1–V4 are the claims, the criteria projection is unmoved (`ar dispatch --check`), and no claim was
added, dropped or reworded after the freeze.

## 2. Where the workflow cost time

Seventeen minutes wall clock, of which the Lean work was **nine compile rounds** — the most of any
run in this project, and all of them Lean-level:

1. `Finset.induction_on` with a hypothesis carried through `revert`, and the distinctness fact that
   the induction cannot supply on its own (hence `break_all` takes `∀ pr ∈ P, pr.1 ≠ pr.2`).
2. `Finset.min'` vs an arbitrary element extracted from `Nonempty` — replaced by a finite-set
   avoidance lemma built on `Set.Ioo_infinite`, which is both shorter and more general.
3. `push Not` rewriting `¬(A ∨ B)` into implications, so `p.1 h` rather than `⟨h₁, h₂⟩`.
4. Rewriting **inside a `≠` goal**: `rw [lemma] at h` needs `h` to be the *difference* form; going
   through `sub_eq_zero` first is what makes it work (three separate places).
5. The sign of the forbidden value differs between the two perturbation arguments (one moves by
   `-s·c`, the collision term moves by `+t·L`), which produced two wrong-sign rounds.
6. `neg_div`'s orientation (`-a/b = -(a/b)`, not the reverse) and `lt_div_iff₀` vs `div_lt_iff₀`.

## 3. What the run got wrong

**Two wrong signs in the forbidden-value sets**, each of which would have produced a *false PASS*
rather than a failure: a forbidden set with the wrong sign is still finite, the avoidance lemma
still returns an `s` outside it, and the "pair stays broken" step would then have been unprovable —
so the compiler, not the mathematics, caught both. **False verdict it could have produced**: had the
sign error been paired with a matching sign error in the collision computation (which is how a
plausible-looking proof gets written), V3 would have been unprovable while the file looked
consistent; the numeric channel would not have caught it either, because the channel checks the
*conclusion* (density, uniqueness), not the proof's internal signs.

**A first `hcoef` that used the deprecated `if_pos`/`if_neg`** and, more importantly, was stated for
the wrong orientation — replaced by `simp [h1, h2]`.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| rewriting inside a `≠` goal requires going through `sub_eq_zero` | brief (Lean hints) | no — weekly job |
| `Finset.min'`'s proof argument is not interchangeable with a membership witness; a finite-set avoidance lemma is the robust tool | brief (Lean hints) | no — weekly job |
| `Set.Ioo_infinite` + `Set.Finite.subset` is the one-line way to "avoid finitely many values" | brief (Lean hints) | no — weekly job |
| the two perturbation arguments differ in the sign of the forbidden value | question-specific | artifact fixed; recorded here |
| nine compile rounds for a genuinely new file | process expectation, not a defect | — |

## 5. Would the amendment have been right *before* this run?

* **The `sub_eq_zero` route for `≠` goals** — yes, it is a tactic property and it cost three
  separate rounds here; it belongs in the hints list.
* **The avoidance lemma over `Set.Ioo_infinite`** — yes, and it is now *in the file* as
  `exists_pos_lt_notMem`, so future runs in this project can copy it (the project's convention is
  that each run's file is self-contained, so it will be copied rather than imported).
* **The sign of a forbidden value** — no, that is this question's arithmetic, not a reusable fact.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | one method bullet: rewriting inside a `≠` goal; avoiding finitely many values via `Set.Ioo_infinite`; `min'`'s proof argument | working copy (engine v3.2.3) |

## For the weekly job

* **Brief (Lean hints), three additions** as in §5; the list now has items for integrality, for
  `linarith`-cannot-multiply, and for the `≠`-goal rewrite — all three have cost a compile round in
  the last three runs.
* **No engine or workflow-layer defect** was found in this run: the two workflow issues from
  `2026-09-30-masa-maxrelation` (discharge before `finish`) and the machine-layer issue
  (`AR_MATHLIB`) did not recur, and the archive ran with the same one-line path redirect.
* **Distance to the final goal**, for the brief's running assessment: functional (kernel), solvable
  families including the tie (kernel), thinness of the exceptional set at the reduced level (kernel,
  this run); remaining: the general `V` (`(RH)` + the soft argument), the classification beyond one
  family, and `dim L < dim V`.