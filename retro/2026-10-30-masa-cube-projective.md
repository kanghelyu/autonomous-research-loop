# Retrospective: run 2026-10-30-masa-cube-projective

- run closed: (see RECORD.md)
- terminal state: SOLVED
- written by: arl-linux-subagent
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, `progress.log`, `claims.jsonl`, the deliverable

## 1. What the run established

The passage from the reduced (cube) maximiser set of the uniform anisotropic Ising chain to the
maximiser set on the product-MASA space `(RP^2)^n` — the step the note's two chain-level runs cited
rather than proved (the note's ISSUE-1) — is now kernel-proved in `lean/round1/C1.lean` (3/3 claims,
0 errors, 0 warnings), corroborated by an exact numeric channel that rebuilds `Phi_V` from its matrix
definition. The claims answer the criterion as written at SCOPE: the criterion named exactly these
three statements and the critical-ratio tooth, and both were delivered.

## 2. Where the workflow cost time

The Lean file was already kernel-clean, so no Lean phase cost time. The one cost was the numeric
script: it was delivered "complete" but its check `all_teeth_refuted` was unsatisfiable, so the first
standalone run failed (`pass=false`); diagnosing and repairing the two mislabeled teeth cost one
iteration in EXECUTE. Total run 9.6 min against a 240 min budget.

## 3. What the run got wrong

The delivered `scripts/cubeproj_check.py` had two teeth mislabeled (`false`/`refuted` inconsistent
with the script's own check). The **false verdict it would have produced**: `CUBEPROJ.json` would
carry `all_teeth_refuted=false`, the numeric channel would not corroborate, and a reader would believe
the constructive teeth were sound when they could not fire. Repaired in-run (ISSUE-3).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `Phi_V / 2^n = PhiRed` cited, not re-proved (ISSUE-1) | question | no — named in every claim's `gaps` |
| `(RH)` for general K-local `V` at `n ≥ 3` open (ISSUE-2) | question | no — different gap, `ar-run-masa-nonaxis` |
| numeric-script tooth labels inconsistent (ISSUE-3) | workflow | yes — repaired in this run's script |

## 5. Would the amendment have been right *before* this run?

Only ISSUE-3 had an amendment (fix the tooth labels): **yes** — the convention "`false` = the false
statement's condition, `refuted = not false`" is the one every other tooth in the file already
follows, so it is a correction to a stated invariant, not a fit to this run. ISSUE-1 and ISSUE-2 have
no amendment; they are hard questions.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `scripts/cubeproj_check.py` | C1 `false`/`refuted` swapped to the file's convention; C3 `refuted` set to `vtilt != vmax` | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| re-proving the trace factorisation and sign sum | it is the earlier runs' kernel; ISSUE-1 |
| a unit self-check that `all_teeth_refuted` is satisfiable | useful, but a run must not edit the engine; ISSUE-3 (workflow) |

## For the weekly job

Cluster ISSUE-1 and ISSUE-2 (both `question`, the honest boundaries) with the same citation boundaries
recorded by `2026-10-26-masa-chain-kernel` and `2026-10-27-masa-varfield-kernel`. ISSUE-3 (`workflow`):
a delivered numeric script can pass a visual read while its own aggregate check is unsatisfiable — a
"run the script once before registering it" step would catch it.