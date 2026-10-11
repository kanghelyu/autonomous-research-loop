# Retrospective: run 2026-10-04-masa-ladder-2to3

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the deliverable, the audit

## 1. What the run established

Carried the **rung 2 → rung 3 passage** of the two-body ladder — the sole remaining prose-only item of
`records/ladder-4-4`: the graph closure `W(S)` factorises over components (atomic unit = the single
bond), the bond's exact solution with drop modulus `J*²=h_i²+h_j²` and tilt, and the earliest graph (a
length-2 path) on which the passage is not additive. **Would the claims answer the criterion as written
before they existed?** Yes for the criterion as stated there ("the passage is not carried anywhere"); the
content is elementary and labelled as an organisational closure, not new theory.

## 2. Where the workflow cost time

One fold round: the bond's argmax was first over-stated for zero fields and at the
`J²=h_i²+h_j²` boundary (36 violations on the former; the latter was an under-described case the audit
caught). Both fixed.

## 3. What the run got wrong

1. **Bond argmax over-stated.** "∅ is the maximiser iff `J² ≤ h_i²+h_j²`" is false when a field vanishes
   (`h_i=0` makes `{i}` tie at `0`) — 36 violations — and at equality both `∅` and `{i,j}` are maximisers
   even with nonzero fields. False verdict it would have produced: a wrong uniqueness/threshold statement
   for the rung-3 bond.
2. **A non-defect control example.** S5's first path example (`c=(0,9,0)`) factorised
   (`full=parts=0`), so the control did not fire; replaced by `c=(0,1,0)` (`7` vs `6`).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a uniqueness/threshold claim ignoring degenerate cases (zero fields; equality boundary) | brief | yes (§1(2), START-NOTE, S2) |
| a control example that does not exercise the intended failure | workflow | yes (S5 example) |

## 5. Would the amendment have been right *before* this run?

- "Threshold/uniqueness statements must enumerate the degenerate boundary and zero-parameter ties":
  **yes** — generic, and the same shape as the K=3 zero-field and Q5 zero-field findings earlier.
- "A must-fail control must be verified to actually fail on its declared example": **yes** — recurring.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/ladder-2to3/verify_ladder_passage.py` | S2 corrected for zero fields; S5 defect example fixed | run artifact |
| `records/ladder-2to3/REPORT.md` | §1(2) boundary/ties stated; §1(1) coverage; §4 reworded; §6 audit outcome | run artifact |
| `records/ladder-2to3/START-NOTE.md` | boundary corrected | run artifact |

## Deliberately not landed

| finding | why not |
|---|---|
| a skill rule "enumerate degenerate boundaries in threshold claims" | a skill change; weekly job batches it |

## For the weekly job

The session's recurring **brief** defect is now: *statements must enumerate degenerate boundaries and
degenerate parameters (zero fields, equality cases), and controls must be verified to fail on their
declared example.* Cluster with Q2 F9, Q5 F1–F3, K=3 F1, ladder F1/F2, corner-criterion F, chain-criterion
F1/F2, and this run's F1/F2.
