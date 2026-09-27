# Run 2027-06-30-masa-br-header

| | |
|---|---|
| opened | 2026-09-25T08:32:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-bottom-repeat-header-repair` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:35:30+08:00 |

## The question, verbatim

> FROZEN QUESTION — bottom-repeat-header-repair
id: 2027-06-30-masa-br-header
Lane: symbolic (record hygiene, re-verifying after a repair).

WHY: run 2027-06-24-masa-resolvent-audit (note row (JC)) found a real defect it could not repair from outside:
the bottom-repeat class table (row (IU)'s artefact, BR.json) declares a SHIFTED column header -- the field
labelled `c_star` holds delta = 2c*, and `minpoly` holds c*, so every row satisfies field5 = 2 * field6. The
values are consistent and the row (IU) numerals are unaffected, which is why it was recorded as HARMLESS; but a
header that misnames its own columns is exactly what a later reader mis-quotes, and the campaign has already
paid for one over-counted numeral quoted from a badly labelled column.

DELIVERABLES:
(1) Re-derive the bottom-repeat class table from the definitions (10 classes, 867 data; 3 at rank >= 2
    carrying 528) and emit a corrected artefact whose declared `columns` match what each field actually holds.
(2) Verify that the corrected header changes NO numeral in row (IU) or row (JA) -- state the comparison
    explicitly, since the whole point is that the repair is cosmetic.
(3) MANDATORY CONTROLS: row (IU)'s numbers reproduced from the corrected artefact (10 classes; 867 =
    1 + 338 + 0 + 528; the three rank >= 2 classes (8,20,16) 288 data c* = 1, (6,9,4) 192 data c* = 3/2, and
    the third class of 48); row (JA)'s 49-term overlap reproduced as the triple-root set (the zero matrix plus
    the 48 signed permutation matrices); and the identity 2259 = 867 + 1441 - 49 reproduced.

HONEST BOUNDARY: this is a RECORD repair, not new mathematics -- if the re-derivation disagrees with row (IU)
or (JA) beyond the header, STOP and report a correction to the orchestrator instead of silently re-emitting;
never edit a closed run's own files; state which artefact you emitted and where; thm:generic stays conditional
on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the bottom-repeat class table is re-derived from the definitions and re-emitted with a header that matches its fields (t, s, d, data, rank, delta = 2c*, c*, minpoly_of_c_star); every one of its 10 rows agrees with row (IU)'s own artefact in ALL value fields, so the repair is cosmetic -- the only difference between the two artefacts is the header, whose last three names pointed at (delta, c*, minpoly). Controls: 867 = 1 + 338 + 0 + 528 with the three rank >= 2 classes carrying 48, 192 and 288 data (c* = 0, 3/2, 1); the discriminant predicate 2259 = 1 + 338 + 480 + 1440; the top-repeat predicate 1441 = 1 + 0 + 480 + 960; row (JA)'s 49-term overlap as the triple-root set (the zero matrix plus the 48 signed permutation matrices); and 2259 = 867 + 1441 - 49.
- the criterion discharged by: H1, H2, H3 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 H1-H3 frozen; G3 artifacts/out/BRHEADER.json; G4 ar verify 3/3 verified, 0 failed; G5 review/REVIEW.md; G6 H1-H3; G7 ar anchor --met

## What the run established

The bottom-repeat class table's shifted header is repaired by re-emitting the table with columns that match its fields; the repair is verified cosmetic row by row against row (IU)'s artefact, and row (IU)'s 867 and row (JA)'s 49-term overlap are reproduced from the corrected artefact.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
