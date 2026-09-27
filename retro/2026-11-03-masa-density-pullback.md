# Retrospective: run 2026-11-03-masa-density-pullback

- run closed: 2026-09-23 (see the ledger)
- terminal state: SOLVED
- written by: the orchestrator of the run (all roles were done inline, in this context)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, and the base run's
  `ar-run-masa-varfield-kernel/review/{SCOPE,REVIEW}.md` (its ISSUE-2 is the gap this run closes)

## 1. What the run established

The coordinate gap of the base run's ISSUE-2 is closed: the squaring map `(h, J) ↦ (h², J²)` is a
homeomorphism of the non-negative orthant onto itself with the componentwise square root as
continuous inverse (C1), the base file's density of the non-vanishing set is pulled back to the
interaction data (C2), and empty interior is transferred to the preimage (C3) — all three
kernel-checked, 0 errors and 0 warnings, corroborated by an exact-rational numeric channel whose
load-bearing tooth shows the map is two-to-one on all of the line.

**Would the claims answer the criterion as written before they existed?** Yes, and the reason is
that the criterion was deliberately narrow. The anchored criterion names the three statements and the
numeric channel, and nothing about `Φ_V`, the thinness theorem's own proof, or `(RH)`. The criterion
fits the *question* ("does the thinness/density statement survive the change of coordinates") and the
three claims answer it in the only way the map allows: on the orthant, where the inverse exists.
What the criterion does **not** ask for — and the claims do not provide — is the composition of this
coordinate step with the base run's thinness theorem into a single end-to-end statement about the
note's `(h_i, J)`. That composition is now mechanical (cite `varfield_exception_meager`, then C2), but
it is not itself written down, and it is not claimed.

## 2. Where the workflow cost time

* **Compile-fix loop on the Lean section (about four rounds, ~35 min of the run).** All four errors
  were API-shape mistakes, not mathematics: `Set.pi` membership simplifies to a Pi-order inequality
  (`(fun i => 0) ≤ x`, so `Pi.le_def` is needed, not `Set.mem_pi`); an unused simp argument is a
  *warning* and 0 warnings is the bar, so each `simp [...]` list had to be trimmed to exactly what
  fires; `Dense.open_subset_closure_inter` is stated as `t ⊆ closure (t ∩ s)`, not `s ∩ t`; and
  `Subtype.range_coe` had already fired inside `rw`, leaving the intersection in `orthant ι ∩ s` order.
  Each was found from the diagnostic on the first compile after the change — the loop is cheap, but
  four rounds of it is the dominant wall-clock cost of the run.
* **The `EXECUTE` numeric script's one defect (see §3) cost one extra run of the probe** because the
  script had to be re-run to confirm the repair; the script itself is 5 s (base) and 26 s (probe).
* Nothing else: `ar verify` ran first time, `ar render` ran first time, no gate was closed twice, no
  phase had to be re-entered.

## 3. What the run got wrong

* **The tie forms in `scripts/pullback_check.py` were built with the X-coefficient's sign flipped.**
  `W(S) - W(S')` has `X_j`-coefficient `[j ∈ S'] - [j ∈ S]`; the first draft wrote
  `[j ∈ S] - [j ∈ S']`. **The false verdict it would have produced:** the channel would have
  corroborated a product of forms whose zero set is *not* the chain's tie union — a run whose numbers
  agree with the wrong polynomial, which is exactly the failure mode the artifact is supposed to
  exclude. It was caught because a constructed on-locus point (on `Y = X_1`) came out non-degenerate,
  `on_locus_all_degenerate` printed `false`, and tooth `T4` was not refuted, so `pass` was `false`.
  This is ISSUE-4.
* **The first version of C1's and C3's signatures was wrapped over four lines.** The engine's
  `extract_statement` cuts a declaration at its first continuation line, so the anchor check would
  have been handed `theorem coord_homeo_transfer (m : ℕ) :` and nothing else. **The false verdict it
  would have produced:** undetected if every declared anchor happened to sit on the first line, the
  registered statement would have been a fragment of the theorem rather than the theorem, and a
  reader of the deliverable would have seen the fragment. It was caught by `mkclaims.py` refusing to
  extract the expected anchors; both signatures were put on one line, which is also what the hard rule
  already required. This is ISSUE-5.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| ISSUE-1 the thinness theorem stays in the base run, `(RH)` untouched | question | no — it is a boundary of the result, not a defect |
| ISSUE-2 the density is on the orthant; the squares do not carry the sign of a field | question | no — stated in every claim, in SCOPE, in REVIEW |
| ISSUE-3 the family is the chain of the axis model | question | no — same |
| ISSUE-4 the sign-flipped tie forms in the numeric script | workflow | yes — repaired in `scripts/pullback_check.py` before delivery |
| ISSUE-5 `extract_statement` truncates a wrapped signature | engine | no — this run may not land an engine change; the weekly job does |

## 5. Would the amendment have been right *before* this run?

* *Oblige the whole signature onto one line in `mkclaims.py`* — **yes.** It is already the stated hard
  rule, and the base run's registered theorems already obey it; the rule was written because a
  `Homeomorph`-valued statement is naturally long. Making `mkclaims.py` refuse a statement that does
  not end at `:= by` would have caught it at registration rather than after a compile.
* *Build the numeric check around a point constructed exactly ON the locus* — **yes.** That
  construction is what made the sign error visible; it is a general pattern (a check that can only
  confirm is worth less than one that must locate the locus exactly), and it is the pattern the
  runbook already asks for as "constructive teeth".
* *Cut `extract_statement` at the `:= by` line instead of at the first `\n  `* — **yes**, but it is an
  engine change and is left to the weekly job under ISSUE-5.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `scripts/pullback_check.py` | the X-coefficients of the tie forms flipped to `[j ∈ S'] - [j ∈ S]`; re-run, `pass = true` | the delivered script |
| `lean/round1/C1.lean` (and the scratch source) | the C1 and C3 signatures put on one line each | the delivered file |

## Deliberately not landed

| finding | why not |
|---|---|
| ISSUE-5's engine change to `extract_statement` | this run may not edit `$WS/scripts/arlib/**`; the weekly job lands engine findings |
| a single end-to-end statement composing the base run's thinness with C2 | that is a further run's claim, and this run's criterion does not name it |

## For the weekly job

* `ISSUE-5` (**engine**) is the one that clusters: the same truncation is latent in every run whose
  registered statement is not a single line, and the failure is silent whenever the declared anchors
  happen to sit in the truncated fragment.
* `ISSUE-4` (**workflow**) is the pattern to cluster with `2026-10-30-masa-cube-projective`'s
  ISSUE-3 and the chain-identification run's ISSUE-4: all three are numeric-channel defects that a
  self-check on the channel's own teeth would have caught, and all three were caught by the teeth.
* `ISSUE-1..3` (**question**) belong with the base run's ISSUE-1..3; they are boundaries of one
  family of results and should be read together.