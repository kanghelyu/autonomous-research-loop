# Run 2027-07-31-masa-convention-sweep

| | |
|---|---|
| opened | 2026-09-25T10:44:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-convention-degeneracy-sweep` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:51:11+08:00 |

## The question, verbatim

> FROZEN QUESTION — convention-degeneracy-sweep
id: 2027-07-31-masa-convention-sweep
Lane: symbolic (frozen 2026-09-25 14:05, 15H WAVE 16).
Source: residue of run 2027-07-26-masa-record-gap (note row (KC)).

WHY: row (KC) decided the window's oldest disagreement by finding that 5570 and 5571 are TWO CONVENTIONS ON
ONE DEGENERATE DATUM -- the same test admits 5571 matrices and exactly one has W = 0 (no first non-zero
entry), which the recorded convention skips. That is a general failure mode: a normalisation that needs a
"first non-zero entry" or a positive ray silently DROPS data at a degeneracy, and the dropped datum is
invisible in the count.

DELIVERABLES:
(1) Sweep the campaign's recorded census rules for this failure mode: any key or normalisation with a
    "first non-zero entry", a positive-ray flip, or a similar non-vanishing precondition, and for each state
    the exact datum the convention drops and its count.
(2) Say whether any OTHER recorded numeral of the window is convention-dependent in this way -- and if so,
    give both conventions' numerals.
(3) MANDATORY CONTROLS: reproduce the (KC) instance (5571 admitted, exactly one with W = 0, recorded
    convention 5570; and 4611 as a different scalar-normalisation key); reproduce row (KE)'s 504 zeroed of
    7056 as the same failure mode under an audited rule.

HONEST BOUNDARY: an audit of RECORDED CONVENTIONS, not a new theorem; "no other numeral is convention-dependent"
is an acceptable answer; do NOT edit the note or any freeze -- report to the orchestrator; report
min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5/5 claims verified by the battery (verified=5 failed=0 open=0); the anchored criterion is discharged at symbolic strength
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/CDS.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the (KC) instance is re-derived (D2^rat admits 5571, exactly one datum with W=0, recorded convention 5570, keys 1954/1922/32) and the (KE) instance is re-derived (19683=1+338+7536+11808, 7536=7056+480, the audited per-component positive-ray rule zeroes the image on 504 of 7056 while the corrected scalar rule loses it on 0, corrected 218/145 against audited 166/107); a declared sha256-pinned population of 18 campaign files yields 75 matched sites, all classified, exactly two of them dropping data (1 and 504), plus two further census keys named as carrying the same non-scalar action
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
