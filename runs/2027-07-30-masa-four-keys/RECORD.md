# Run 2027-07-30-masa-four-keys

| | |
|---|---|
| opened | 2026-09-25T10:24:47+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-crossfield-four-keys` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:30:26+08:00 |

## The question, verbatim

> FROZEN QUESTION — crossfield-four-keys
id: 2027-07-30-masa-four-keys
Lane: symbolic (frozen 2026-09-25 14:05, 15H WAVE 16).
Source: residue of run 2027-07-22-masa-canon-sweep (note row (KE)).

WHY: rows (JB), (JX) and (KE) all deal with the cross-field key, and the audited run is recorded as having
FOUR constructible keys, one of which produces the pair 166/107 -- which is why row (KE) can use it as a
consistency check. No row states WHICH of the four keys the note's recorded numerals were computed under, and
the candidate lists in row (JB) were retired on one reading while four still exist on paper.

DELIVERABLES:
(1) State the four keys exactly, as defining formulas, and give each one's field-canonical and sigma1-free real
    counts on the 7056 data, so the four numbers can be compared side by side.
(2) Say which key (if any) reproduces row (JB)'s recorded 412/290, and which reproduces 166/107; if none
    reproduces 412/290, say so as the answer.
(3) MANDATORY CONTROLS: reproduce row (KE)'s corrected 218/145 (gap 73) and audited 166/107; reproduce
    S = 7536 = 7056 + 480 and the 504 zeroed of 7056.

HONEST BOUNDARY: a key-classification question; "none of the four reproduces the recorded numeral" is an
acceptable and useful answer; do NOT edit the note -- report to the orchestrator; report min_i rho_i <= 0 never
as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is fully answered at symbolic scope: the four constructible keys are three readings counted twice, and NO reading reproduces row (JB) 412/290 on either declared box; the 480 degenerate data contribute no key, so the box is not the explanation; all four claims passed every channel (verified=4 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4 frozen; G3 artifacts/out/FKX.json; G4 ar verify verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 C1,C2,C3,C4; G7 ar anchor --met

## What the run established

The audited cross-field four keys are three readings counted twice (audited 594/519, 166/107, 77/49 twice; corrected 2376/2304, 218/145, 218/145); row (JB) 412/290 is reproduced by none and the 480-box is not the explanation
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
