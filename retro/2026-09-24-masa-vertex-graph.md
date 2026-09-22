# Retrospective: run 2026-09-24-masa-vertex-graph

- run closed: 2026-09-24
- terminal state: SOLVED
- written by: the orchestrator of the run
- written: 2026-09-24
- material read: `RECORD.md`, decisions ledger, `progress.log`, `claims.jsonl`, the deliverable

## 1. What the run established

The multilinear vertex layer shared by `thm:varfield` and `thm:anygraph`, at kernel grade for an
arbitrary edge set `E` with no self-loop and non-uniform `J_ij`, `h_i`: `g` is multilinear (C1),
`g(1_S) = H + W(S)` (C2), the cube maximum is `H + max_S W(S)` (C3), and `S` attains it iff
`W(S)` is maximal (C4). Independent numeric check: three disjoint routes over random graphs
(`n = 2..6`), worst residual `1.8e-15`.

**Would the claims answer the criterion as written before they existed?** Yes: the criterion named
C1--C4 exactly, and the freeze check reports `anchor_moved = false`.

## 2. Where the workflow cost time

- **The `ar exec` path.** The driver `cd`-ed into the run directory and then invoked `ar` by a
  **relative** path (`sh ARL/scripts/ar`), which no longer resolved -- so the numeric artifact did
  not run on the first pass and the run's independent channel was missing. Re-run with an absolute
  path; the artifact then recorded `out_sha 59597e7c6ba40276`. This is a defect in the
  *orchestrator's own driver script*, not in the engine; recorded here because a reader of the
  first battery would see no artifact.
- **Two anchor defects, caught by the battery.** C3 and C4 first FAILed `lean_statement_fidelity`
  on the anchor `Finset.univ.sup'`, which does not occur in the statement because a type ascription
  sits inside it (`(Finset.univ : Finset (Finset (Fin n))).sup'`). Fixed by using the substring
  `sup'`, which does occur. See §3.
- Everything else was one pass; ~1.1 minutes of wall clock against a 240-minute budget.

## 3. What the run got wrong

1. **An anchor chosen from memory rather than from the extracted statement.**
   **False verdict it would have produced**: `lean_statement_fidelity` reports "Lean statement is
   missing required anchors", i.e. a *silently weakened goal*, against four statements that are
   faithful. This is the third instance of the same family as the two earlier runs (abbreviation,
   line break, now a type ascription): the anchor check is a literal substring test on the
   extracted statement, and any anchor not copied from that exact text can misfire.
   **What was done**: the anchors were taken from the extracted statement itself; no criterion and
   no statement was touched.
2. **A relative path in the orchestrator's driver.** Caught by the run itself (the artifact output
   was absent); fixed and re-run.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| anchor must be copied from the extracted statement (type-ascription case) | engine / brief | no -- strengthens the existing ISSUE-1 cluster; the weekly job |
| relative `ar` path after `cd` in a driver | orchestrator (not a ledger layer) | no -- recorded here only; it is the run's own script, not the engine |

## 5. Would the amendment have been right *before* this run?

- **"Take every anchor from the extracted statement."** **Yes.** Three runs have now been bitten by
  literal-substring anchors (abbreviation, multi-line signature, type ascription). It is a property
  of the check and the brief, not of this question.
- **The driver path.** Not an amendment to anything shared.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | no workflow-layer amendment: the anchor finding strengthens the existing engine ISSUE-1 cluster | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| anchor literalness (third instance) | engine/brief layer: `scripts/arlib/roundtrip.py` is frozen to the run; cluster at the weekly job with the two earlier runs |

## For the weekly job

- **Cluster (layer `engine`):** `2026-09-22-masa-tracefactor` ISSUE-1 (abbreviation),
  `2026-09-23-masa-tracefactor-graph` (multi-line signature) and this run (type ascription) are one
  defect: the anchor check is a literal substring test against `extract_statement`, and every
  *shape* assumption about the statement line produces the same false verdict ("silently weakened
  goal"). A single amendment -- normalise the statement before matching, and/or have the brief
  require anchors copied verbatim from `extract_statement` -- closes all three.
