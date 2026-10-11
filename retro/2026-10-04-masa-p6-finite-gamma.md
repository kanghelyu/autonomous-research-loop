# Retrospective: run 2026-10-04-masa-p6-finite-gamma

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- material read: `ISSUES.md`, `RECORD.md`, `records/q6-noise-finite-gamma/` (START-NOTE, FINITE-GAMMA,
  CHECKPOINTS, verify_finite_gamma.py, verify-finite-gamma-run), `review/ATTACK-FINITE-GAMMA.md`

## 1. What the run established

The P6 finite-resolution interface of the P5 slow structure: the exact fixed algebra `ker L` is strictly
inside `ker D`; the alive modes drift at the exact P5 rates and the frozen modes leak **exactly zero**; and
a finite-resolution experiment's identifiable fixed set is `ker L` (a non-maximal commutative subalgebra),
so the product MASA `ker D` is not identifiable as a fixed MASA at any finite `Gamma`, with an explicit
threshold `Gamma >= J^2 T/eps`. **Would the claims answer the criterion as written before the claims
existed?** They answer the P6 card's "slow subspace / not automatically a MASA" requirement for the declared
model, closing the `P3->P4->P5->P6` loop; they do not address the original conjunction or Q3/M3. Terminal
state PARTIAL.

## 2. Where the workflow cost time

- Two dry-run instrument defects: G4's pass condition had the resolvability direction inverted (small
  `Gamma` is resolvable), and G5 compared the drift at a `Gamma`-scaled time, which makes it
  `Gamma`-independent. Both fixed before the official run.
- One prose mislabel survived to the audit (see §3).

## 3. What the run got wrong

- **Prose datum mislabel (found by the auditor).** `FINITE-GAMMA.md` §2(c) attached the leakage `0.3902` to
  "`t = 5`" and `1-e^{-0.225}=0.3935`; the code actually uses `t = 2.222` with `1-e^{-0.5}=0.3935`.
  **The false verdict it would have produced:** a reader would reproduce a different number at `t = 5`
  (`0.6737`), distrusting a formula that is in fact correct. The formula and code were right; the prose is
  corrected.
- **Root cause (workflow):** the displayed datum was copied from an earlier exploratory value rather than
  read back from the executed check. Remedy applied as practice: quote a boundary/datum number only with the
  evaluation point read from the run output.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| §2(c) datum mislabel | workflow (prose vs executed-check correspondence) | yes — §2(c) corrected |
| G4 resolvability direction, G5 scaled time | workflow (check logic) | fixed in the dry run |

## 5. Would the amendment have been right *before* this run?

- "Read every quoted datum back from the executed check, not from an earlier exploratory value." **Yes.**
  It is the same class as the two previous runs' prose/computation defects and is generic.
- "State the resolution criterion with its direction (drift below `eps`)." **Yes** — G4's inversion was a
  direction error caught in the dry run.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/q6-noise-finite-gamma/FINITE-GAMMA.md` §2(c), §2(d) | datum label corrected; threshold linearisation noted | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| a workflow-wide "quote-from-run-output" rule | three runs now show the same class; it is a candidate for the weekly job rather than a unilateral edit here |

## For the weekly job

- issue id: **ISSUE-1** (severity low, layer `workflow`): "`FINITE-GAMMA.md` §2(c) mislabelled its datum
  (`t=5` and `1-e^{-0.225}`); formula/code correct". **Cluster** with the two previous runs' prose/computation
  defects (run 2's 3D formula, run 3's eigenvalue label, run 4's F4 sign) — a recurring *prose-to-computation
  correspondence* pattern that a single workflow amendment (quote the evaluation point from the executed
  output) would address.
