# Retrospective: run 2027-10-05-masa-hook-existence

- run closed: 2026-09-26 (the night session)
- terminal state: PARTIAL
- written by: the night orchestrator, **on behalf of the light-process lead 郑判明**, because this
  question was answered under the light process (`lwp/hook-object-existence/`), not by an ARL run
  and not by a heavy-apparatus session. The ARL phase names of §2 do not apply to it, and saying so
  is the point of this paragraph.
- written: 2026-09-26
- material read: `lwp/hook-object-existence/{Q,R,A}.md`, its `STATE`, its `lead/ADJUDICATION.md`,
  `tooling/LWP-DISPATCH-hook-object-existence.md`, `tooling/freeze/hook-object-existence.txt`,
  `HANDOFF-2026-09-26-LWP.md`, and the members' own scripts under `scripts/` and `attacker/`

## 1. What the run established

Five per-family verdicts, each with an exact certificate: **depolarising** `OBJECT EMPTY` (the 16
operators span `B(H)`, so the commutant is `C·I`; gap `3/4`, exact); **amplitude damping
`γ = 1/2`** `OBJECT EMPTY` (`[E_0, E_1] ≠ 0`; gap `(2−√2)/4 = 0.146446609407`); **collective
dephasing** `OBJECT EXISTS` (`Φ_{J_z}(C) = 4(n_{1z}² + n_{2z}²)`, max `8 = Tr(J_z²)`, unique
`C(z,z)`); **the Ising chain's own interaction term** `OBJECT EXISTS` (`W = JΣZ_iZ_{i+1} ∈ C(zⁿ)`,
gap `0`, at `n = 2` and `n = 3`); **random 3-Kraus** `OBJECT EMPTY` (a per-sample nonzero commutator,
exact). Controls: `(a)` the value `8` *and* uniqueness; `(c)` the all-`z` basis is measure-zero,
`0` hits in `10⁶` samples, so every extremal claim is criterion-certified and none is sampled.

**Would the claims answer the criterion as it was written before those claims existed? NO.** This is
the most important thing this retrospective reports. Two conjuncts of the frozen criterion are
**not dischargeable as frozen**, and the run discharged declared repairs of them instead:

- **§2 item (4)'s numerator `Σ_k Tr(E_k²)`** is the squared Hilbert–Schmidt norm only when every
  `E_k` is Hermitian. On amplitude damping it reads `3` against the correct `4`; at `γ = 1` it reads
  **exactly `0` while the commutant contains no product MASA at all**; on the random family it is
  **complex in every trial**. So the frozen criterion, taken literally, decides *the opposite* of the
  truth on one declared family and has no real value on another.
- **Control (b)'s containment is polarity-reversed.** "Every MASA is in the commutant" is written
  where the question asks the other direction. For the declared depolarising set the commutant is
  one-dimensional and contains no MASA at all, so the control the criterion offers as corroboration
  corroborates nothing.

## 2. Where the workflow cost time

The light process has no `progress.log` and no ARL phases, so the costs are named by artefact rather
than by phase:

- **The criterion's own defect was found only after all five families had been run** — the check that
  would have found it (evaluate the numerator on a non-Hermitian `E_k` and compare with a known
  exact answer) is a two-minute test and was not in the process.
- **The family-5 gap interval cost three separate corrections** before it converged to the band
  `51.5–69.7%` (lead, 30 draws) / `52.4–62.4%` (attacker, full `2`-sphere grid) / `52.58–60.85%`
  (producer, trace-preserving draw). Three implementations, three instrument errors, one band.
- **The dispatch brief was written once and was adequate** — no member needed a re-brief, and the
  attacker correctly did **not** wait for the producer's `R.md`, which is what made the two routes
  independent.

## 3. What the run got wrong

Each defect with the false verdict it would have produced; all four are instrument errors, none is
mathematics. (From `lead/ADJUDICATION.md`, §"Instrument errors, all four".)

| # | defect | false verdict it would have produced |
|---|---|---|
| 1 | producer: family 2's maximum **sampled** over three symmetry points instead of maximised, reporting `3` at `n_{1z} = ±1` where the truth is `2+√2` at `n_{1z} = 0` | a false gap `1/4`, and a false `gap_frozen = 0` |
| 2 | producer: family 5 maximised over the `160 000` individual projectors instead of the `40 000` product MASAs | every gap inflated by roughly a factor `4` |
| 3 | attacker: first `Φ` used the ordinary square instead of the modulus squared; then `maxPhi` confined `n_1` to the `x–z` plane and `n_2` to the `z`-axis; then over-called `R.md`'s `Φ_{J_z}` as the family total | a gap above `1` (refuted by the bound `0 ≤ gap ≤ 1`), then `64.9–75.8%` |
| 4 | **lead**: a vectorised `Φ` carried a spurious transpose on the reshaped `4×4` — invisible on site-symmetric operators, halving `max_C Σ_k Φ` on `A ⊗ I` | a halved maximum, i.e. a systematically inflated gap, in the very instrument used to adjudicate the others |

**And the process caught none of the four.** The bound `0 ≤ gap ≤ 1` caught #3's first form; the
lead's independent re-derivation caught #1 and #2; validating an instrument against three exact
answers caught the lead's own #4. That is the finding of this retrospective, and it is why §5 below
does not propose an amendment to the mathematics.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the frozen numerator `Σ_k Tr(E_k²)` is not well-posed for non-Hermitian Kraus operators | **question** | filed as `ISSUE-1` with its false verdict |
| control (b)'s containment is polarity-reversed | **question** | filed as `ISSUE-2` with its false verdict |
| a criterion may embed a quantity whose well-posedness is never checked at the freeze | **workflow** | filed with the process change of §5; **not** applied to `tooling/LIGHTWEIGHT-PROCESS.md` (the author's file) |
| the four instrument errors | **question** (member-side) | recorded in the adjudication; no engine change is implied |
| the family-5 completeness argument is empirical, not proven | **question** | recorded as a declared-resolution numeric quantity with its budget `≲ 0.03` |

Default is *question*, and it is the right default here: these findings are about a hard question
whose criterion was mis-specified, not about a wrong workflow.

## 5. Would the amendment have been right *before* this run?

**Yes, and it is the only transferable check this run produced.** The proposed kept discipline is:

> *Any instrument that computes a maximum over a continuous space must first reproduce at least one
> declared case whose exact answer is known. A control that passes on a broken evaluation is the
> worst outcome available.*

It would have been right before this run because it is exactly what caught the lead's own transpose
error — an error that reproduced **every** symmetric control exactly while halving the maximum on
`A ⊗ I`. A check that catches the adjudicator's own instrument, using a case whose answer is known
independently of the instrument, is not fitted to this run; it is a property of maximising.

**Not applied, by design.** `tooling/LIGHTWEIGHT-PROCESS.md` is the author's file and a process
document edited by the session it criticises is indistinguishable from a document fitted to its
result. The recommendation is recorded here and in the adjudication; the decision is the author's.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `ARL/runs/2027-10-05-masa-hook-existence/RECORD.md` | the run's identity, terminal `PARTIAL`, the reason, and the five outputs | — |
| `ARL/runs/2027-10-05-masa-hook-existence/ISSUES.md` | `ISSUE-1`, `ISSUE-2` with their false verdicts | — |
| `ARL/runs/2027-10-05-masa-hook-existence/OUTPUTS.md` | `Q.md`, `R.md`, `A.md`, `STATE`, `lead/ADJUDICATION.md` with their sha256 | — |

## Deliberately not landed

| finding | why not |
|---|---|
| the §5 process change into `tooling/LIGHTWEIGHT-PROCESS.md` | the author's file; a session must not edit the process it is being measured against |
| a repair to `Q.md` | a criterion edited after the fact is indistinguishable from one fitted to the result; the repair is **documented** in the adjudication and in `STATE`, never applied |
| any change to the engine | the four instrument errors are member-side instrument faults with known-exact-answer validation as the remedy; no engine defect is implied |

## For the weekly job

Cluster with other runs touching the light process. The issue ids and the layer that must land them:

- `2027-10-05-masa-hook-existence / ISSUE-1` — **question** layer, `high`
- `2027-10-05-masa-hook-existence / ISSUE-2` — **question** layer, `high`
- the §5 process change — **workflow** layer, `high`, **for the author to accept or refuse**;
  it is the same check as the one the light-process spec should carry, and it is not in the spec.
