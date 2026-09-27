# Run 2027-05-27-masa-traceless-field

| | |
|---|---|
| opened | 2026-09-25T06:51:20+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-traceless-with-field` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:01:36+08:00 |

## The question, verbatim

> FROZEN QUESTION — traceless-with-field
id: 2027-05-27-masa-traceless-field
Lane: symbolic.

WHY: Row (HV) decided the traceless direction (singular values (sqrt(1+t^2), sqrt(1+t^2), 0), so every
traceless datum lies on the failure locus {sigma_1 = sigma_2} and c* = 0), and its own stated residue is the
SAME question WITH A FIELD -- which is exactly the case row (HX) shows is delicate, because a field direction
is what makes R unbounded off the unit magnitudes.

DELIVERABLES:
(1) Declare a box: J_t(t) = M0 + t(e1 e1^T - e2 e2^T) with a field h = lambda e_z on the two sites (or a
    declared field pattern), and decide the drop at every datum with the exact modulus and maximiser set, or
    the exact datum where the verdict changes from (HV)'s c* = 0.
(2) If the field restores positivity, give the exact threshold as a function of t and lambda, and say whether
    it is the ellipse of row (HL)/(HQ) in a new coordinate or a different locus.
(3) MANDATORY CONTROLS: (HV)'s field-free verdict reproduced as lambda = 0; the traceless values
    25/16, 25/9, 289/64; the e3e3^T half with c* = 3/2; the census 14 = 9 + 5.
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; a box statement is a box statement;
if the field is only decidable on a sub-box, name it.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the fielded traceless family is decided in closed form: max F = max(2 lambda^2, 1+t^2), the verdict changes on the hyperbola 2 lambda^2 = 1+t^2, c* = max(0,(2 lambda^2-1-t^2)/2) with the infimum attained on the (HV) circle, and the five mandatory controls reproduce
- the criterion discharged by: G1, G2, G3, G4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 G1,G2,G3,G4 frozen; G3 artifacts/out/TRACELESS_FIELD.json; G4 ar verify verified=4 failed=0; G5 review/REVIEW.md; G6 G1,G2,G3,G4; G7 ar anchor --met (derived)

## What the run established

For J_t(t)=M0+t(e1e1^T-e2e2^T) with a uniform field h=lambda e_z, max F = max(2 lambda^2, 1+t^2); the drop fails with c*=0 iff 2 lambda^2 <= 1+t^2 and holds with c*=(2 lambda^2-1-t^2)/2 iff 2 lambda^2 >= 1+t^2; the threshold is the hyperbola 2 lambda^2-t^2=1, not the (HQ) ellipse.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
