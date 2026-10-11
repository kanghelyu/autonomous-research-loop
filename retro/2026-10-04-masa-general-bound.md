# Retrospective: run 2026-10-04-masa-general-bound

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the deliverable, the audit

## 1. What the run established

The general per-term-maximum bound `R ≤ U` for the axis objective and the **exact** tightness criterion
for a two-term chain: `max R ≤ U` with equality **iff the top eigenspaces of `J₁ᵀJ₁` and `J₂J₂ᵀ`
intersect**, decided exactly by `gap := λ_max(C)−λ_max(A₁)−λ_max(A₂) = 0` (a real algebraic number,
always `≤0`). A misaligned pair has `U=13/4`, `max R=3` (`gap=−1/4`). **Would the claims answer the
criterion as written before they existed?** Yes — the predecessor runs named the general bound/tightness
as the open piece.

## 2. Where the workflow cost time

A probe step before committing: the bound constant `U` is a sum of algebraic eigenvalues, so I first
tested whether SymPy can decide `gap==0` exactly (it can: the probe returned `−1`, `−49/8+5√73/8`, and `0`
for aligned cases) before writing the instrument. That avoided designing a run whose decision could not
be made exactly.

## 3. What the run got wrong

1. **The contract mis-stated the arithmetic.** It said "floats only in S5", but the eigenvalue argmax uses
   a 30-digit `sp.N` key and S1/S2 carry `1e-25`/`1e-20` real-part guards. False verdict it would have
   produced: a reader would take every step as exactly decided, when the *decision* (gap==0) is exact but
   two auxiliary devices are float-keyed. Fixed (contract corrected; §5 honesty note).
2. **S1 omits field terms.** The grid bound exercises chains without fields; the field part is elementary
   and was verified independently by the audit (119 100 axes with fields). Recorded rather than hidden.

No mathematical statement was wrong; the defects are documentation/coverage.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a contract over-stating "exact arithmetic" when auxiliary float keys are used | brief | yes (contract + §5) |
| a grid check narrower than the stated claim | brief | yes (§5, audit-covered) |

## 5. Would the amendment have been right *before* this run?

- "State which steps are exact decisions and which are high-precision auxiliary keys": **yes** — generic
  and recurring (the corner-criterion note had the same shape).
- "A grid check must cover every term type in its claim, or say which it omits": **yes**.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/general-bound/verify-general-contract.json` | coefficient-domain wording corrected | run artifact |
| `records/general-bound/REPORT.md` | §5 honesty notes; §7 audit outcome | run artifact |

## Deliberately not landed

| finding | why not |
|---|---|
| a skill rule "distinguish exact decisions from high-precision auxiliary keys in every contract" | a skill change; weekly job batches it |

## For the weekly job

Add to the session's **brief** cluster: contracts must separate exact decisions from high-precision
auxiliary keys, and every check must cover the term types its claim mentions. (Q2 F9, Q5 F1–F3, K=3 F1,
ladder F1/F2, corner-criterion F, chain-criterion F1/F2, ladder-2to3 F1/F2, this F1/F2.)
