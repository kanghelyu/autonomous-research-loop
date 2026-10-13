# Retrospective: run 2026-10-04-masa-k3-minimal

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the deliverable, the audit

## 1. What the run established

The minimal `K=3` model at `n=3` (`V=Σ h_i X_i + g Z₁Z₂Z₃`): its exact optimum `8·max(H,g²)`, the
all-maximiser equality condition, the maximiser set (including zero-field free directions), a **direct
`8×8`** verification of the note's closed form for a three-body term, and a corrected §4.4 finding — the
`K=3` obstruction is keyed to the number of **Pauli strings sharing a support**, not to the degree
(a single-string term is unobstructed; `Z₁Z₂Z₃+X₁Z₂Z₃` has an interior maximiser beating all corners).
**Would the claims answer the criterion as written before they existed?** Yes for §4.2 (the specified
instance and its exact optimum), and for §4.4 it *corrects* the ladder's "new obstruction per level"
reading rather than confirming it — recorded as such.

## 2. Where the workflow cost time

One full correction round: the first REPORT headline claimed "a three-body term introduces no new
selection-level obstruction", and the independent audit produced a counterexample to the general claim.
The fix was to split single-string from multi-string terms, add check `S5b`, and re-certify. A faster
route would have been to test a **multi-string** three-body term in the instrument from the start — the
single-string instance I chose was exactly the case where the corner reduction is easiest.

## 3. What the run got wrong

1. **An over-broad headline (found by the audit).** "A three-body term introduces no new selection-level
   obstruction" is false in general; it holds only for a single-Pauli-string term. False verdict it would
   have produced: a general `K=3` no-obstruction theorem, refuted by `V=Z₁Z₂Z₃+X₁Z₂Z₃`. Fixed: §4
   rewritten; the counterexample carried as `S5b`; re-certified.
2. **An over-strong S4 claim.** "No maximiser has an interior `u`" was asserted for all data and reported
   129 violations; the violations are the zero-field free directions, which are correct. Fixed to
   "all fields nonzero", with the freedom moved to `S4b`.
3. **A `y`-predicate bug** (`all(y)==F(0)`) and **a bad mutation datum** (`g²<H`, so the mutation did not
   fire). Both fixed.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a general headline from a single special case | brief | yes (§4 corrected; `S5b` added) |
| a claim quantified over all data when a degenerate subfamily behaves differently | brief | yes (S4/S4b) |
| scale/edge case in a mutation control | workflow | yes (S6 datum) |

## 5. Would the amendment have been right *before* this run?

- "For a new model, test the *worst-case* member of the family (here: a multi-string term), not the
  easiest": **yes** — the multi-string case is a generic feature, not fitted to this run.
- "State degenerate subfamilies (zero fields) as a separate case before quantifying a claim over all
  data": **yes** — the same pattern as the Q5 run's zero-field fibres earlier this session.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/k3-minimal-model/REPORT.md` | §4 rewritten (single- vs multi-string); §7 defect 4; §8 corrected scope; §9 audit outcome | run artifact |
| `records/k3-minimal-model/verify_k3_minimal.py` | check `S5b` (multi-string counterexample); corrected `S4` and `S6` | run artifact |

## Deliberately not landed

| finding | why not |
|---|---|
| a skill rule "test the worst-case family member, not the easiest" | a skill change; the weekly job should batch it with the Q2/Q5 novelty findings |

## For the weekly job

Cluster with the Q5 run's novelty-framing finding and the Q2 F9 finding: layer **brief** — claims about a
family must be tested on a worst-case member and degenerate subfamilies stated before quantification.
