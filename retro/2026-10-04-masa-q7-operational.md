# Retrospective: run 2026-10-04-masa-q7-operational

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- material read: `RECORD.md`, `records/q7-operational-synthesis/` (START-NOTE, CLAIM-MAP, REPORT,
  review/CHECK-CLAIM-MAP.md), the four cited source records

## 1. What the run established

The operational (noise-determination) paper's claim map, thesis, structure and scope: ten source-bound claims
N1–N10 covering the completed `P3→P4→P5→P6` chain, each carrying its exact model scope and an explicit
absence list (no universal noise-selection theorem, no `n>2`, no MASA claim for the slow structure, no
thermal/error-exponent claim), plus the submission gates. **Would the claims answer the criterion as written
before the claims existed?** The map answers *what the completed physics half asserts and under which
hypotheses*; it is not itself a proof and does not substitute for the nearest-literature comparison or the
product build. Terminal state PARTIAL (a synthesis deliverable, no product).

## 2. Where the workflow cost time

- The pass needed the exact scope of four prior records re-read rather than paraphrased; that is the
  substantive cost of an honest claim map and it was paid deliberately (the independent check confirmed no
  claim exceeds its source).
- No wasted phase: no build was attempted (there is no operational product), so no failed compile.

## 3. What the run got wrong

- One cosmetic notation truncation in `CLAIM-MAP.md` N8 (`2h²/γ_i …` for the Z-noise rates) was flagged by the
  independent check. **The false verdict it would have produced:** a reader could not reconstruct the `ZZ`
  rate `2h²(1/γ₁+1/γ₂)`. No number was overstated; the entry now states all three rates in full.
- Root cause: compressing a table row while the detail lived one record away.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| N8 rate truncation | workflow (prose completeness in a summary table) | yes — fixed |

## 5. Would the amendment have been right *before* this run?

- "In a claim map, do not elide a quantitative statement a later reader must reconstruct." **Yes** — generic,
  and it is the same prose-completeness class as the previous runs' defects.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/q7-operational-synthesis/CLAIM-MAP.md` N8 | full Z-noise rates stated | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| none | — |

## For the weekly job

- no issue recorded (the defect is cosmetic and fixed in-run). Cluster with the recurring
  *prose-to-computation / prose-completeness* pattern (runs `masa-below-wall`, `masa-wall-boundary`,
  `masa-p5-slow-zeno`, `masa-p6-finite-gamma`); a single workflow rule — quote the evaluation point and
  complete any number a later reader needs — would address all of them. Layer: `workflow`.
