# Retrospective: run 2026-09-25-masa-vertex-chain

- run closed: 2026-09-25
- terminal state: SOLVED
- written by: the orchestrator of the run
- written: 2026-09-25
- material read: `RECORD.md`, decisions ledger, `progress.log`, `claims.jsonl`, the deliverable

## 1. What the run established

The vertex layer of `thm:varfield` in the `adj` form the note writes, at kernel grade for arbitrary
`n`, real `J` and non-uniform `h_i`: the chain functional is multilinear (C1), `g(1_S) = H +
(J^2 adj(S) - sum_{i in S} h_i^2)` (C2), the cube maximum is `H + max_S (J^2 adj(S) - sum_{i in S}
h_i^2)` (C3), and `S` attains it iff its `W`-value is maximal (C4). First battery pass, 4/4.

**Would the claims answer the criterion as written before they existed?** Yes; the criterion named
C1--C4 and `ar dispatch --check` reports `anchor_moved = false`.

## 2. Where the workflow cost time

- **One design change before writing any proof.** The first design defined the chain edge set as
  `(Finset.univ : Finset (Fin (n-1))).image chainEdge` and summed over it; `Finset.sum_image` does
  not exist under that name in this Mathlib, so the design was changed to state the chain
  functional **directly** on the index `Fin (n-1)`. Cost: one compile cycle. This is a *design*
  change, not a workaround -- no statement was weakened (see §3).
- **Multi-line signatures again**, collapsed before the battery ran (the third run in a row to hit
  the layout requirement; this time it cost nothing because the anchors were taken from
  `extract_statement`).
- Everything else was one pass; ~0.4 minutes of wall clock against a 240-minute budget.

## 3. What the run got wrong

1. **A first design that depended on a lemma whose name was assumed, not checked.**
   `Finset.sum_image` was assumed to exist. It does not.
   **False verdict it would have produced**: none -- the compiler rejected the definition, so no
   claim was ever registered against it. But the *risk* is worth naming: had the lemma existed under
   a different name and the design been bent to fit, the run could have ended up stating a weaker
   chain functional than the note's.
   **What was done**: the design was changed to state `gchain` directly (which is *closer* to the
   note, since `adj` is then in the statement itself), rather than hunting for a renamed lemma.
2. **`Fin.ext` applied to an already-`Fin` equality** in `chainEdge_inj`; the compiler caught it.
3. **Multi-line signatures** (see §2).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| multi-line signatures (third instance) | engine / brief | no -- strengthens the existing ISSUE-1 cluster |
| `Finset.sum_image` assumption | orchestrator's own habit, not a ledger layer | no -- recorded here only |

## 5. Would the amendment have been right *before* this run?

- **"Copy claim anchors from `extract_statement`"** (and the related layout normalisation): **yes**,
  and this run is the *control* -- doing it produced no false FAIL, where the companion run's
  hand-written anchor did. The amendment is confirmed from both directions now.
- **The `sum_image` habit**: not an amendment to anything shared; it is a reminder to check a
  Mathlib name before designing around it.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | no workflow-layer amendment: the layout finding strengthens the existing engine ISSUE-1 cluster | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| layout / anchor normalisation | engine/brief layer: `scripts/arlib/roundtrip.py` is frozen to the run; cluster at the weekly job |

## For the weekly job

- **Cluster (layer `engine`), now four runs deep:** `2026-09-22-masa-tracefactor` ISSUE-1
  (abbreviation), `2026-09-23-masa-tracefactor-graph` (multi-line signature),
  `2026-09-24-masa-vertex-graph` (type ascription in an anchor) and this run (multi-line again) are
  one defect: `anchor_check` is a literal substring test against `extract_statement`, and every
  assumption about the statement's *shape* yields the same false verdict. This run is the positive
  control: taking anchors from `extract_statement` produced none.
