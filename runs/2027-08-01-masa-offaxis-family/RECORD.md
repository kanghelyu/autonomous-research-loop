# Run 2027-08-01-masa-offaxis-family

| | |
|---|---|
| opened | 2026-09-25T10:29:43+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offaxis-optimum-family` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:43:51+08:00 |

## The question, verbatim

> FROZEN QUESTION — offaxis-optimum-family
id: 2027-08-01-masa-offaxis-family
Lane: symbolic (frozen 2026-09-25 14:05, 15H WAVE 16).
Source: residue of run 2027-07-20-masa-offaxis-max (note row (JZ)).

WHY: row (JZ) decided the off-axis maximum at ONE witness datum (an irreducible quartic root in (8,9), with
an elimination identity, a rational bracket and a Sturm count of 1) and on the 720-data grid (maximum 12), and
it built a repaired bound R(p,q) valid off-axis. The certificate machinery exists; what is NOT done is the
maximum over the whole declared DIRECTION family.

DELIVERABLES:
(1) The exact maximum for EACH of the six declared rational e1--e3 directions, on the declared grid, with the
    attaining datum named -- or the exact obstruction for a direction where the machinery does not close.
(2) Say whether the maximum is attained at u = -v in every direction, or name a direction where it is not.
(3) MANDATORY CONTROLS: reproduce row (JZ)'s grid maximum 12 at s = (2,1,1/3); its witness value, the unique
    root in (8,9) of 390625 t^4 - 16305625 t^3 + 278515000 t^2 - 1445169600 t + 164602368; the repaired
    bound's attainment at 5256/625 (excess 3056/625 over 88/25); and its reduction to the aligned reduction at
    c = 0.

HONEST BOUNDARY: the declared six directions and the declared grid only; an admissible pair's value is a LOWER
bound and may never be reported as the maximum; report min_i rho_i <= 0 never as a failure of the drop.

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
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/OAF.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

for each of the six declared rational e1-e3 directions the exact maximum of row (JZ)'s reduction over its declared 120-data box is certified (12 aligned; 33/4 at (0,1); four algebraic values at s=(2,1,1/3), lambda^2=4 from the unique positive root of a quartic); the maximum is attained at u=-v in every direction; 0 of 233280 declared rational pairs beats the plane-family maximum
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
