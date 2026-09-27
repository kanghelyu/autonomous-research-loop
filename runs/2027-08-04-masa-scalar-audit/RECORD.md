# Run 2027-08-04-masa-scalar-audit

| | |
|---|---|
| opened | 2026-09-25T11:51:15+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-scalar-name-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:55:46+08:00 |

## The question, verbatim

> FROZEN QUESTION — scalar-name-audit
id: 2027-08-04-masa-scalar-audit
Lane: symbolic (frozen 2026-09-25 15:25, 15H WAVE 17).
Source: residue of the sigma misnaming (rows (JR)/(JW)/(KA)/(KH)) and of row (KI)'s orientation defect.

WHY: two named quantities in this window were wrong in NAME and BOTH propagated into counts before being
caught. `sigma` was called the planar block's operator norm when it was the larger eigenvalue: the name fix
required THREE rows (JR)/(JW)/(KA), and the counts computed with it moved TWICE ((JW) 392/1067/11 ->
267/1195/8; (KA) 1484/4598/43 -> 707/5377/41, all changed data on the delta = -1/2 slice). Separately the
cross-field canonicalisation's docstring promises an orientation its code discards. Nothing sweeps for this
class of defect.

DELIVERABLES:
(1) For EVERY named scalar, invariant or normalisation of this window, compare its DEFINING FORMULA in the note
    with the FORMULA IN THE CODE that produced its numerals, and report each mismatch with the file and line.
(2) For each mismatch, say whether any recorded numeral was computed with the wrong object, and give the
    corrected numeral if it can be recomputed from the run's own record.
(3) MANDATORY CONTROLS: reproduce the sigma instance (gamma=0, delta=-1/2: larger eigenvalue 1/2 against
    operator norm 3/2) and the orientation instance (1204/1204 unoriented against 2408/2408 oriented).

HONEST BOUNDARY: an audit of NAMES against CODE, not a new theorem; "the name and the code agree everywhere
else" is an acceptable and useful verdict; do NOT edit the note -- report to the orchestrator.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact delivers the note-vs-code audit on a declared six-object list with every quoted code site rechecked on disk and hash-recorded, prices both mismatches with the corrected numerals recomputed from the runs' own declared boxes (sigma: 707/5377/41; orientation: 2408/2408), reproduces both 6125 splits with all 784 changed data on the delta=-1/2 slice, the exact witness at gamma=0 delta=-1/2, and the R3Q doubling
- the criterion discharged by: C1,C2,C3,C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C4 frozen; G3 artifacts/out/SNA.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 C1-C4; G7 ar anchor --met

## What the run established

the window's two named-quantity defects are priced and site-verified: sigma was the planar block's larger eigenvalue (6125 box: 1484/4598/43) while the law's scalar is the operator norm (707/5377/41, all 784 changed data on the delta=-1/2 slice); the cross-field canonicalisation's docstring promises lambda>0 orientation while the code discards it (R3Q: 1204/1204 unoriented against 2408/2408 oriented); on the declared six-object list the name and the code agree everywhere else
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
