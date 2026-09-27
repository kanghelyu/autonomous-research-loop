# Run 2027-07-21-masa-planar-block

| | |
|---|---|
| opened | 2026-09-25T10:00:21+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-planar-block-general-boundary` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:05:43+08:00 |

## The question, verbatim

> FROZEN QUESTION — planar-block-general-boundary
id: 2027-07-21-masa-planar-block
Lane: symbolic (frozen 2026-09-25 12:35, 15H WAVE 15).
Source: named residue of runs 2027-07-07-masa-three-deform (row (JR)) and 2027-07-18-masa-sigma-sweep (row (JW)).

WHY: rows (JR)/(JW) prove the boundary beta^2 + 2 lambda^2 = sigma^2 with sigma the OPERATOR NORM of the
planar block, and (JW) proves widending the two deformation parameters among the DECLARED families cannot
introduce a new invariant -- but BOTH leave GENERAL symmetric planar blocks a named residue. That residue is
the question.

DELIVERABLES:
(1) For a general symmetric 2x2 planar block B (both diagonal entries and the off-diagonal ALL free), decide
    whether the boundary is still a function of (operator norm, beta, lambda) alone, or exhibit the exact
    datum where a second invariant is required.
(2) If a second invariant is needed, name it exactly and give the repaired boundary.
(3) MANDATORY CONTROLS: row (JR)'s sigma-form as the declared slice; row (JW)'s 392/1067/11 on the 7x7 box;
    and the chord slack exactly 0 on both.

HONEST BOUNDARY: a declared box only; "the sigma-form is the right invariant" is a claim about the DECLARED
families and must not be extended silently; report min_i rho_i <= 0 never as a failure of the drop;
thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the planar block enters the reduction only through its operator norm, so no second invariant is required (315-data general-block box); rows (JR)/(JW)'s sigma = delta + sqrt(1+gamma^2) is the larger eigenvalue and is not the operator norm for delta < 0, with the exact witness F = 9/4 against the axis value 1 at gamma = 0, delta = -1/2, beta = 1, lambda^2 = 0, and the corrected split 267/1195/8 on row (JW)'s box with all 129 changed data on the delta = -1/2 slice
- the criterion discharged by: W1, W2, W3, W4, W5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1-W5 frozen; G3 artifacts/out/PBLK.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 W1-W5; G7 ar anchor --met

## What the run established

The general symmetric planar block needs no second invariant: the boundary is a function of (operator norm, beta, lambda) alone. Rows (JR)/(JW)'s sigma is the larger eigenvalue, not the operator norm; on row (JW)'s 1470-data box 129 verdicts change, all on the delta = -1/2 slice, and the exact witness is F = 9/4 against the axis value 1.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
