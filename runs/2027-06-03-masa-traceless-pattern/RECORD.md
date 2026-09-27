# Run 2027-06-03-masa-traceless-pattern

| | |
|---|---|
| opened | 2026-09-25T07:31:44+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-traceless-field-general-pattern` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:34:28+08:00 |

## The question, verbatim

> FROZEN QUESTION — traceless-field-general-pattern
id: 2027-06-03-masa-traceless-pattern
Lane: symbolic.

WHY: Row (IE) decided the traceless deformation with a uniform field lambda e_z (threshold the hyperbola
2 lambda^2 - t^2 = 1, exact modulus above it) and its own stated boundary names two residues: a GENERAL field
pattern, and a field along e1 or e2. The axis dependence is the sharper half, since (IA) already showed an
in-plane axis beats the circle at every tau > 0.

DELIVERABLES:
(1) Declare a box of field patterns (for example h_a, h_b along e1, e2, or with independent axes and
    strengths) for J_t(t) = M0 + t(e1 e1^T - e2 e2^T), and decide the drop at every datum with the exact
    maximum, maximiser set and modulus, or the exact datum where the verdict differs from (IE).
(2) Decide the exact threshold locus in (t, lambda, axis), and state whether (IE)'s hyperbola is its
    axis-aligned slice; if an in-plane axis kills the failure at every tau, say so with the datum.
(3) MANDATORY CONTROLS: (IE)'s hyperbola and exact modulus reproduced at the e_z axis; (HV)'s field-free
    verdict at lambda = 0; (IA)'s collapse to the four axis points reproduced on the e_z slice.
HONEST BOUNDARY: min_i rho_i <= 0 is never a drop failure; a box statement is a box statement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the two candidate configurations are computed exactly on the declared box, (IE) hyperbola is located as their crossing and shown to be the axis-aligned slice, and the in-plane axes beat the circle at 27-28 of 35 declared data each, with the residue named
- the criterion discharged by: T1, T2, T3, T4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 T1,T2,T3,T4 frozen; G3 artifacts/out/TF.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 T1,T2,T3,T4; G7 ar anchor --met

## What the run established

for J_t(t) = M0 + t(e1e1^T - e2e2^T) with a field pattern, the (HV) circle value is exactly 1+t^2 and the e_z aligned value exactly 2 lambda^2, so (IE) hyperbola 2 lambda^2 - t^2 = 1 is their crossing and IS the axis-aligned slice; for an in-plane axis the aligned value is (u^T J_t u)^2 + 2 lambda^2 and strictly beats the circle at 28 of 35 declared data on e_x and e_y and 27 on the in-plane diagonal, against the balanced 16/17/2 on e_z; the maximum formula is verified from below with (IE) upper bound cited
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
