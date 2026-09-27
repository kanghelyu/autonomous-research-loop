# Run 2027-07-27-masa-audited-repair

| | |
|---|---|
| opened | 2026-09-25T10:24:56+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-audited-rule-count-repair` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:38:03+08:00 |

## The question, verbatim

> FROZEN QUESTION — audited-rule-count-repair
id: 2027-07-27-masa-audited-repair
Lane: symbolic (frozen 2026-09-25 14:05, 15H WAVE 16).
Source: named residue of run 2027-07-22-masa-canon-sweep (note row (KE)).

WHY: row (KE) proved the audited cross-field canonicalisation is a DIAGONAL +/-1 action rather than a scalar
one, named the two runs carrying it verbatim, and left ONE numeral as a named residue: the rank-3 sibling's
337/328 is a count under the AUDITED rule, and its corrected value needs that run's own reading definitions.
Row (JI) now carries a key-dependence flag; this question supplies the numeral that removes it.

DELIVERABLES:
(1) Recompute the rank-3 sibling's counts under the CORRECTED scalar key, from that run's own reading
    definitions, and give the corrected field-canonical and sigma1-free real numerals.
(2) Do the same for the other affected run (the cross-field real-equality test), stating which of its quoted
    numerals change and which do not.
(3) MANDATORY CONTROLS: reproduce 218/145 (gap 73) on the 7056 and the audited rule's 166/107 on the SAME
    7056; reproduce S = 7536 = 7056 + 480 and 19683 = 1 + 338 + 7536 + 11808; reproduce the 504 zeroed of 7056.

HONEST BOUNDARY: a key-dependent recount, not a new theorem; where a numeral cannot be recomputed from that
run's own definitions, say so rather than substituting one; do NOT edit the note -- report to the
orchestrator; report min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: both deliverables delivered and all controls reproduced: the two affected runs own counting code, with only the canonicalisation replaced, gives 1204/1204 on R3Q and 2376/2304 on S, while the audited 337/328 and 594/519 are reproduced on the same boxes
- the criterion discharged by: E1, E2, E3, E4, E5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 E1,E2,E3,E4,E5 frozen; G3 artifacts/out/ARCR.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 E1-E5; G7 ar anchor --met

## What the run established

the cross-field census corrected: the audited numerals become 1204/1204 on R3Q and 2376/2304 on S under the scalar key, audited 337/328 and 594/519 reproduced, seven controls and the 4320/7056 off-line mechanism count in the artifact
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
