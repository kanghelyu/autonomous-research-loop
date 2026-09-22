# Retrospective: run 2026-09-23-masa-tracefactor-graph

- run closed: 2026-09-23
- terminal state: SOLVED
- written by: the orchestrator of the run
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

`prop:matrixcheck(3)` for an **arbitrary finite edge set** `E` with no self-loop, at kernel grade
for arbitrary site count: `Tr(p_s V) = sum_{(ij) in E} J_ij s_i s_j n_{i,z} n_{j,z} + sum_i h_i s_i n_{i,x}`
(C3), assembled from the one-bond trace (C1) and the one-field trace (C2). This is the proposition
as the note writes it; the companion run `ar-run-masa-tracefactor` proved only the chain, recording
that restriction as its decision D4. Independent numeric cross-check: 57 rows over path, cycle,
complete, star and random edge sets, worst residual 9.93e-16.

**Would the claims answer the criterion as written before they existed?** Yes. The criterion named
the general-`E` identity and C3 *is* it. The freeze check reports `anchor_moved = false`,
`added = []`, `removed = []`.

## 2. Where the workflow cost time

- **EXECUTE (one signature-length defect, one open goal).** C1 and C2 were first written with
  multi-line signatures, so `extract_statement` truncated them at the first `\n  ` and the anchors
  were read off a fragment; and C3's field-sum branch left one `h i • (...) = h i * (...)`. Both
  were caught before any battery ran, at a cost of two compile cycles. The signature layout
  requirement is the same one the companion run recorded; it is a **layout** property of the
  extractor, not of the mathematics.
- **PAPER (the G6 ordering, again).** The same render/finish ordering tension the companion run
  filed as its ISSUE-2: `G6` was closed with the paper files, then `finish`, then the final
  `render`. No new issue filed -- it is the same finding, and filing it twice would be noise.

Everything else was one pass. Total ~3.3 minutes of wall clock against a 240-minute budget.

## 3. What the run got wrong

1. **Multi-line claim signatures (the extractor truncates at `\n  `).**
   **False verdict it would have produced**: `lean_statement_fidelity` would have read a truncated
   statement -- the argument list without the conclusion -- and could have reported either missing
   anchors or dropped numbers against a claim that is perfectly faithful. It is the same
   false-FAIL class as the companion run's anchor-vs-abbrev finding, one step earlier in the
   pipeline (layout rather than abbreviation).
   **What was done**: every claim signature put on one line; no criterion was touched.
2. **A `smul`/`mul` goal left open in C3.** Caught by the compiler (an unsolved goal is not a
   verdict); fixed with `smul_eq_mul`. No false verdict possible.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| multi-line signatures truncated by the extractor | workflow / brief | no -- same class as the companion run's ISSUE-1; belongs with it |
| G6 closable with a placeholder deliverable | workflow | no -- already filed by the companion run (its ISSUE-2) |

No question-layer finding: the mathematics needed nothing beyond a different index type.

## 5. Would the amendment have been right *before* this run?

- **"The extractor requires a one-line signature; a brief should say so."** **Yes** -- it is a
  property of `extract_statement`, not of this question, and two runs have now been bitten by the
  same family of layout assumptions (abbreviation, then line break). It strengthens the companion
  run's ISSUE-1 rather than adding a new issue.
- **The G6 ordering.** Already in the ledger; nothing to add.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | no workflow-layer amendment: the findings strengthen an existing engine finding (companion ISSUE-1) or duplicate one (companion ISSUE-2) | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| one-line-signature requirement | engine/brief layer: `scripts/arlib/roundtrip.py` is frozen to the run; cluster with the companion run's ISSUE-1 at the weekly job |
| G6 placeholder | duplicate of the companion run's ISSUE-2; no second entry |

## For the weekly job

- **Cluster with `2026-09-22-masa-tracefactor` ISSUE-1** (layer `engine`): the anchor/fidelity
  pipeline's assumptions about the *shape* of the statement line -- abbreviation bodies (companion)
  and multi-line signatures (this run) are the same defect seen twice. A single amendment
  (resolve abbrevs; require or join continuation lines) closes both.
- **Do not re-file the G6 ordering**: already `2026-09-22-masa-tracefactor` ISSUE-2.
