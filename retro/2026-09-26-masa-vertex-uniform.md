# Retrospective: run 2026-09-26-masa-vertex-uniform

- run closed: 2026-09-26
- terminal state: SOLVED
- written by: the orchestrator of the run
- written: 2026-09-26
- material read: `RECORD.md`, decisions ledger, `claims.jsonl`, the deliverable

## 1. What the run established

The uniform-field collapse of `thm:varfield` to `thm:isingchain`, at kernel grade for arbitrary
`n` and real `J`, `h`: the **path forest bound** `adj(S) + 1 ≤ |S|` for nonempty `S` (C1), the
collapse `max_S (J^2 adj(S) - h^2 |S|) = max 0 ((J^2-h^2)n - J^2)` (C2), and `thm:isingchain`'s
vertex maximum `h^2 n + max_S (...) = max (h^2 n) (J^2 (n-1))` (C3). 3/3 kernel verified.

**Would the claims answer the criterion as written before they existed?** Yes; the criterion named
C1--C3 and `anchor_moved = false`.

## 2. Where the workflow cost time

- **`simp` cannot prove `0 ≤ J^2`.** At `n = 0` the goals reduce to `-J^2 ≤ 0`, which `simp`
  normalises to `0 ≤ J^2` and then cannot close, because `sq_nonneg` is not a simp lemma. This cost
  three compile cycles. It is a real trap worth naming: a goal that *looks* like a numeral fact is
  actually a nonlinearity fact.
- **The anchor `Finset.univ.sup'` misfired again** (the type ascription sits inside it), costing one
  re-freeze and one re-verify. This is the *second* run in a row with the identical misfire, and it
  is now clearly the dominant recurring defect of the whole programme (see §3).
- **A signature-collapse script silently did nothing**, leaving three multi-line signatures; caught
  by re-extracting before the battery, so no false FAIL.
- Total ~0.9 minutes of wall clock against a 240-minute budget.

## 3. What the run got wrong

1. **The `Finset.univ.sup'` anchor, copied by hand rather than from `extract_statement`.**
   **False verdict it would have produced**: `lean_statement_fidelity` reports "missing required
   anchors" -- a *silently weakened goal* -- against two faithful statements. This is the fourth
   occurrence of one defect across the programme (abbreviation; multi-line signature; type
   ascription; now the same type ascription again).
   **What was done**: the anchors were replaced with the substring `sup'`, which does occur; no
   criterion and no statement was touched.
2. **`simp` left a `sq_nonneg`-shaped goal.** Compile error, no false verdict.
3. **A silent no-op script.** Caught before the battery.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| anchor literalness, fourth instance | engine / brief | no -- the weekly job |
| `simp` vs `sq_nonneg` | none (a Lean fact, not a workflow defect) | -- |
| silent no-op script | orchestrator | -- |

## 5. Would the amendment have been right *before* this run?

**Yes**, and this run makes the case conclusive: the anchor check is a literal substring test against
`extract_statement`, four runs have now been bitten by four different *shapes* of the same problem,
and in every case the false verdict was the same and severe ("silently weakened goal"). The
amendment -- normalise the statement before matching, and have the brief require anchors copied
verbatim from `extract_statement` -- would have been right before the first of the four runs.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | engine/brief layer: the run may not land it | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| anchor normalisation / verbatim-anchor brief | engine layer, `scripts/arlib/roundtrip.py`: frozen to the run; the weekly job |

## For the weekly job

- **One issue, four runs, layer `engine`:** `2026-09-22-masa-tracefactor` ISSUE-1 (abbreviation),
  `2026-09-23-masa-tracefactor-graph` (multi-line signature), `2026-09-24-masa-vertex-graph` (type
  ascription), `2026-09-26-masa-vertex-uniform` (type ascription again). All four are
  `anchor_check`'s literal substring test against `extract_statement`, all four produce the false
  verdict "silently weakened goal", and one run (`2026-09-25-masa-vertex-chain`) is the positive
  control in which anchors were copied from `extract_statement` and no false FAIL occurred.
