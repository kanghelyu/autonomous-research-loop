# Run 2027-07-06-masa-inplane-locus

| | |
|---|---|
| opened | 2026-09-25T09:15:01+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-inplane-threshold-locus` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:18:59+08:00 |

## The question, verbatim

> FROZEN QUESTION — inplane-threshold-locus
id: 2027-07-06-masa-inplane-locus
Lane: symbolic.

WHY: run 2027-06-10-masa-inplane-axis (note row (JG)) decided the in-plane maximum exactly -- max F =
max_{|n|=1}[(n^T J_t n)^2 + 2 lambda^2 (n.u)^2] with the value g(gamma*) at the unique root gamma* of an
explicit equation -- and showed it dominates row (IE)'s e_z maximum at all 60 declared data. What it did NOT
give is the threshold LOCUS: row (IE)'s aligned slice has the clean hyperbola 2 lambda^2 - t^2 = 1, but the
in-plane case has only a per-datum comparison, so the question "at which (t, lambda) does the in-plane field
repair the drop" is answered per datum rather than by a curve.

DELIVERABLES:
(1) Derive the exact threshold locus in (t, lambda) for an in-plane axis -- the curve on which the maximum
    crosses 1 (the circle's value) -- or give the exact obstruction to a closed curve, with the per-datum
    values that bracket it.
(2) State whether the locus is a single curve for both declared in-plane axes (e1 and (e1+e2)/sqrt2) or
    axis-dependent, and compare it with row (IE)'s hyperbola and row (IA)'s threshold 2 tau^2 = 1.
(3) MANDATORY CONTROLS: row (JG)'s g(gamma*) reproduced at the 60 declared data, with the strict dominance
    over (IE)'s max(2 lambda^2, 1+t^2) reproduced; the defining equation
    (2(t^2-1)gamma + lambda^2)^2 (1-gamma^2) = 4 t^2 (2 gamma^2 - 1)^2 reproduced with its unique root in
    (0,1); and row (IA)'s threshold reproduced as a control.

HONEST BOUNDARY: if the locus is only decidable on a declared (t, lambda) grid, say so and give the bracketing
data rather than an interpolated curve; a per-datum comparison is not a curve; no numeric agreement may be
promoted to a verdict; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the in-plane threshold is NOT a curve, and it is axis-dependent: against the (HV) circle's field-free value 1+t^2 the locus is EMPTY for every lambda > 0 on both axes (the strict inequality M >= 1+t^2+lambda^2(1+gamma_t) is the exact obstruction), while against row (IE)'s e_z maximum max(2 lambda^2, 1+t^2) it degenerates to the RAY {t = 0, lambda^2 >= 2} on u = e1 (from the exact endpoint value g(1) = t^2 + 2 lambda^2) and is EMPTY on u = (e1+e2)/sqrt2 (from g_d(1) = 1 + 2 lambda^2 strictly above 2 lambda^2); the eliminated tangency polynomial carries t as an explicit factor, confirming the degeneration; the defining quartic reproduced with its unique root in (0,1); 4/4 claims verified at symbolic scope, gates G0--G7 closed, anchor discharged
- the criterion discharged by: V1, V2, V3, V4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1--V4 frozen; G3 artifacts/out/LOC.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 V1--V4; G7 ar anchor --met

## What the run established

the in-plane threshold is a ray on one axis and empty on the other, never a curve: the locus against the (HV) circle value is empty for every positive strength, and against row (IE)'s maximum it is the ray {t = 0, lambda^2 >= 2} on e1 and empty on the diagonal, both from the exact endpoint values
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
