# Run 2027-07-22-masa-canon-sweep

| | |
|---|---|
| opened | 2026-09-25T10:09:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-canonicalisation-defect-sweep` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:15:35+08:00 |

## The question, verbatim

> FROZEN QUESTION — canonicalisation-defect-sweep
id: 2027-07-22-masa-canon-sweep
Lane: symbolic (frozen 2026-09-25 12:35, 15H WAVE 15).
Source: residue of run 2027-07-16-masa-crossfield-key (note row (JX)).

WHY: row (JX) showed the canonicalisation used by the audited cross-field run is NOT a scalar normalisation:
it sends M w to the ZERO vector on 504 of the 7056 data. Any other recorded count or key of this campaign that
uses the same construction is therefore suspect, and the note currently carries several cross-field numerals
(5570, 4611, 5571, 1954/1922/32, 1955/1923/32, 218/145) that two independent lines already disagree about.

DELIVERABLES:
(1) Identify EVERY recorded key or count in the campaign that uses the same canonicalisation (or one that can
    send M w to zero), by reading the defining formulas rather than the numbers, and list them by run id.
(2) For each, state whether the recorded numeral CHANGES under the scalar-normalised key of row (JX), and give
    the corrected numeral with its exact class certificate -- or state that it is unchanged.
(3) MANDATORY CONTROLS: reproduce 504 zeroed of 7056, 7056 - 504 = 6552, S = 7536 = 7056 + 480 and
    19683 = 1 + 338 + 7536 + 11808; reproduce row (JX)'s 218/145 with gap 73.

HONEST BOUNDARY: an audit of RECORDED KEYS AND NUMERALS, not a new theorem; where a numeral cannot be
recomputed from a record, say so rather than guessing; do NOT edit the note -- report to the orchestrator;
report min_i rho_i <= 0 never as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all four mandatory controls are reproduced exactly from the defining formulas, the runs sharing the audited construction are identified by their defining formulas with file and line, and the audited rule s own counts on the same data (166/107) are shown to differ from the corrected 218/145
- the criterion discharged by: D1, D2, D3, D4, D5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1,D2,D3,D4,D5 frozen; G3 artifacts/out/CDS.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 D1,D2,D3,D4,D5; G7 ar anchor --met

## What the run established

canonicalisation defect swept: 19683 = 1+338+7536+11808, S = 7536 = 7056+480, the audited per-component rule zeroes the ray on 504 of 7056 (6552 kept) while the corrected scalar rule loses none, the corrected key gives 218/145 gap 73, the audited rule s own counts are 166/107, and two runs share the construction (two refuse instead, one is the repair)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
