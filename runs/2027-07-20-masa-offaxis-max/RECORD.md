# Run 2027-07-20-masa-offaxis-max

| | |
|---|---|
| opened | 2026-09-25T09:48:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offaxis-field-maximum` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:00:10+08:00 |

## The question, verbatim

> FROZEN QUESTION — offaxis-field-maximum
id: 2027-07-20-masa-offaxis-max
Lane: symbolic (frozen 2026-09-25 12:35, 15H WAVE 15).
Source: residue of run 2027-07-05-masa-fielded-direction (note row (JV)).

WHY: row (JV) gave a NEGATIVE result with an exact witness -- row (JL)'s aligned chord bound fails off-axis
(violated on 540 of 720 grid data, exact witness M = diag(1,1,0), lambda^2 = 4, g = h = (4/5,0,3/5),
F = 5256/625 against the bound 88/25) -- because off-axis the objective stops being a function of (p,q). It
claimed NO exact maximum off-axis. That maximum is the question.

DELIVERABLES:
(1) The exact off-axis maximum, or the exact datum showing the maximum is not attained, on the declared grid.
(2) A REPAIRED bound (if any) that is valid off-axis, together with the exact improvement over (JL)'s bound at
    the witness datum.
(3) MANDATORY CONTROLS: reproduce the witness F = 5256/625 against 88/25 (violation 3056/625) and the two
    pairs with p = q = 9/25 giving 5256/625 and 2824/625; reproduce 540 violated of 720 and NONE at the
    aligned direction; reproduce row (JL)'s 120-data box and its 46/70/4 split.

HONEST BOUNDARY: a declared grid; an admissible pair's value is only a LOWER bound and may never be reported
as the maximum; report min_i rho_i <= 0 never as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the Rayleigh reduction plus the elimination identity P(Phi(r)) = Q(r) S(r) decide the off-axis maximum exactly: 12 on the declared grid, and the unique root in (8,9) of the irreducible quartic at the witness datum; the repaired bound R(p,q) is valid off-axis and attained at the witness slice with excess 3056/625
- the criterion discharged by: W1, W2, W3, W4, W5, W6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1-W6 frozen; G3 artifacts/out/OAM.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 W1-W6; G7 ar anchor --met

## What the run established

The exact off-axis maximum row (JV) refused to claim: 12 on the declared 720-data grid, and the unique root in (8,9) of 390625t^4-16305625t^3+278515000t^2-1445169600t+164602368 at the witness datum; the repaired bound R(p,q) is valid off-axis and attained at the witness slice.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
