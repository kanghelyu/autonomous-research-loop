# Run 2027-07-29-masa-repair-locate

| | |
|---|---|
| opened | 2026-09-25T10:39:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-repair-provenance-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:46:53+08:00 |

## The question, verbatim

> FROZEN QUESTION — repair-provenance-audit
id: 2027-07-29-masa-repair-locate
Lane: symbolic (frozen 2026-09-25 14:05, 15H WAVE 16).
Source: residue of run 2027-07-23-masa-axisgrid-rest (note row (KD)).

WHY: row (KD) found that the repair for a failed claim lives in a DIFFERENT run entirely -- the target's own
claim file contains no passing form, and the fixed sympy block exists only as C10 of the at-risk rescreen.
That makes the note's repair lore UNLOCATABLE for a reader: a row can say "repaired" while the repair is in
another run's claims. Nothing in the campaign sweeps for this.

DELIVERABLES:
(1) Sweep the runs for claims that FAILED or stood OPEN as recorded but whose repaired form exists in another
    run (the (KD) pattern), and list each by target run id, claim id, and the LOCATOR of the repair (run id +
    claim id where the passing form lives).
(2) For each, state whether the repair is mathematically complete (the statement is true) or only a wiring
    fix, and whether any numeral changed.
(3) MANDATORY CONTROLS: reproduce the (KD) instance exactly (six records for four statements, three S1 records,
    none passing as recorded, the repair as free = [axes, matrices]); and reproduce row (JS)'s 983/951/32.

HONEST BOUNDARY: a PROVENANCE audit, not a mathematics result; an empty sweep is an acceptable answer; do NOT
edit the note or the queues -- report to the orchestrator; report min_i rho_i <= 0 never as a failure of the
drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the sweep is complete and both controls reproduce from the frozen population: 25 targets, 7 with a sympy-matched repair in another run, 18 with none, all 8 locator rows classified as wiring fixes with 0 numeral changes, and row (JS) 983/951/32 and 991/959/32 recomputed
- the criterion discharged by: Q1, Q2, Q3, Q4, Q5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1,Q2,Q3,Q4,Q5 frozen; G3 artifacts/out/RPAA.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 Q1-Q5; G7 ar anchor --met

## What the run established

a provenance sweep for the (KD) pattern: 25 claims have no verified record of their own, 7 have a sympy-matched repair in another run, 18 have none; all located repairs are wiring fixes with no numeral change; row (JS) 983/951/32 and 991/959/32 reproduced
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
