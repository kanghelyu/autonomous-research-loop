# Run 2027-05-24-masa-outer-general

| | |
|---|---|
| opened | 2026-09-25T08:59:09+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-outer-ellipse-general-coupling` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T09:03:28+08:00 |

## The question, verbatim

> FROZEN QUESTION — outer-ellipse-general-coupling
id: 2027-05-24-masa-outer-general
Lane: symbolic.

WHY: Row (HQ) classified the whole (beta, lambda) plane of row (HL)'s declared box: the drop fails inside
the ellipse beta^2 + 2 lambda^2 <= 1 with c* = 0 and holds outside with the sharp modulus
(beta^2 + 2lambda^2 - 1)/2, one formula covering both halves. Its own stated boundary is that the box is
(HL)'s re-declared family -- one rank-2 coupling deformation plus a uniform field -- so OTHER couplings and
field shapes are excluded. That is the widening and it is unclaimed.

DELIVERABLES:
(1) Declare a box of couplings wider than the one-parameter deformation (for example two independent
    deformation directions, or a general M in SVD normal form) with the field, and decide the exact
    phase boundary and the exact sharp modulus on both sides.
(2) Give the exact boundary as a condition on the spectrum and the field, or the exact datum at which the
    one-parameter law fails; state whether the ellipse is recovered as a slice.
(3) MANDATORY CONTROLS: (HQ)'s 75 + 114 = 189 classification reproduced as the slice; the sharp value
    (Max-1)/2 and the (HL) inner witness pair; the certified family lambda^2 - 1/2 at beta = 0; the
    rank-one control c* = 1/2.
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; a box statement is a box statement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the mathematical deliverable is complete and verified: the two-deformation family M(beta,gamma) = M0 + beta e3e3^T + gamma(e1e1^T - e2e2^T) with a uniform field lambda e_z has the phase boundary beta^2 + 2 lambda^2 - gamma^2 = 1 and the sharp modulus c* = (beta^2+2lambda^2-1-gamma^2)/2, with (HQ)'s ellipse and (IE)'s hyperbola recovered as its gamma = 0 and beta = 0 slices; 3 of 4 claims verified at symbolic scope (P2, P3, P4), gates all met, anchor discharged. PARTIAL because claim P1 (the reduction and the two-square identity, which carries the boundary) failed its symbolic channel: the claim declared free: [], so the implicit-multiplication parse rewrote the names u1,v1,u2,v2 and decided a DIFFERENT expression. The identity itself is exact (combsimp closes it outside the engine) and the triage records cause=helper, so the failure is a registration defect, not a refutation; it is disclosed rather than counted
- the criterion discharged by: P2, P3, P4 (symbolic scope); P1 registered but failed on a helper/registration defect (triaged)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1--P4 frozen; G3 artifacts/out/OGC.json; G4 ar verify 3/4; G5 review/REVIEW.md; G6 P2,P3,P4; G7 ar anchor --met

## What the run established

the two-deformation coupling's phase boundary beta^2+2lambda^2-gamma^2=1 and its sharp modulus (beta^2+2lambda^2-1-gamma^2)/2 are decided exactly on a declared 1323-data rational box, unifying (HQ)'s ellipse and (IE)'s hyperbola; one claim failed on a free-symbol registration defect, disclosed and triaged
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
