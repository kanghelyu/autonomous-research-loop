# Run 2027-07-26-masa-record-gap

| | |
|---|---|
| opened | 2026-09-25T10:03:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-record-gap-recovery` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:09:05+08:00 |

## The question, verbatim

> FROZEN QUESTION — record-gap-recovery
id: 2027-07-26-masa-record-gap
Lane: symbolic (trust/V-line; frozen 2026-09-25 12:55).
Source: three record gaps reported by lane-l1-6 on standing down: rows (IR) and (JR) and the unequal-weights freeze.

WHY: three MANDATORY CONTROLS of this window cannot be recomputed because a numeral was recorded without the
data that defines it. (a) Row (IR)'s sub-box D2^rat: its 5570 / 1954 / 1922 needs the key it was counted
under, and two independent lines of this window give 4611 and 5571 for the SIZE itself. (b) Row (JR)'s split
162 / 579 / 9: only two of its five Pythagorean gammas appear in the record (the lists (237,504,9) and
(121,620,9) both fit), so the control is unrecomputable. (c) The unequal-weights freeze's (3/5,1) datum with
D = 16/41: its vectors are not recorded, and the run that used the freeze named the control ABSENT. A control
that cannot be recomputed is not a control, and every future run that cites these rows inherits the gap.

DELIVERABLES:
(1) For each of the three gaps, recover the defining data FROM THE RUN DIRECTORIES ON DISK (artefacts, channel
    scripts, records) and state it exactly -- or prove from those artefacts that it is NOT recoverable.
(2) Specifically: for (IR) say which constructible key the recorded numerals were computed under; for (JR)
    list all five gamma; for the unequal-weights control give the two vectors.
(3) MANDATORY CONTROLS, each recomputed from the recovered data ALONE: (IR)'s merge count 32; (JR)'s
    162/579/9 with chord slack exactly 0; and the (3/5,1) datum's D = 16/41.

HONEST BOUNDARY: a record-recovery question, NOT a new theorem; "not recoverable from disk" is an acceptable
and useful verdict for any of the three -- say it rather than guessing; do NOT edit the note or the freeze
files -- report to the orchestrator; report min_i rho_i <= 0 never as a failure of the drop; thm:generic
stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all three named record gaps are recovered from the run directories on disk and the three mandatory controls are recomputed from the recovered definitions alone
- the criterion discharged by: R1, R2, R3, R4, R5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3,R4,R5 frozen; G3 artifacts/out/RGR.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 R1,R2,R3,R4,R5; G7 ar anchor --met

## What the run established

record gaps recovered: row (IR) key (5570/1954/1922/32, and 5571 = the W=0 convention), row (JR) five gammas (162/579/9, chord slack 0), the (3/5,1) datum directions (D = 16/41, ratio 2); no numeral unrecoverable
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
