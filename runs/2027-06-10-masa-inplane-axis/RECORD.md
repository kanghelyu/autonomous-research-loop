# Run 2027-06-10-masa-inplane-axis

| | |
|---|---|
| opened | 2026-09-25T08:29:06+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-traceless-field-inplane-axis` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:43:16+08:00 |

## The question, verbatim

> FROZEN QUESTION — traceless-field-inplane-axis
id: 2027-06-10-masa-inplane-axis
Lane: symbolic.

WHY: run 2027-05-27-masa-traceless-field (row (IE)) settled the e_z axis: with a uniform field lambda e_z
along J_t(t) = M0 + t(e1 e1^T - e2 e2^T) the maximum is max(2 lambda^2, 1 + t^2), the drop fails iff
2 lambda^2 <= 1 + t^2 and holds with c* = lambda^2 - (1+t^2)/2 above the HYPERBOLA 2 lambda^2 - t^2 = 1.
But row (IA)'s mechanism gives a field component IN THE PLANE of the perturbation, and an in-plane axis is
the sharper half -- it can act on the very directions the traceless deformation moves. The e_z answer alone
therefore does not say whether a field can repair the traceless drop.

DELIVERABLES:
(1) For J_t(t) with a uniform field along e1 (and separately along e1 + e2), decide the EXACT maximum of
    F = lambda^2((n1.e1)^2 + (n2.e1)^2) + (n1^T J_t n2)^2 on a declared exact (t, lambda) box, with the
    maximiser set and the extremal datum named by the artifact's own key.
(2) Decide with an exact datum whether the failure is KILLED for every lambda > 0, or only above a
    threshold -- and if a threshold, give its exact equation and compare it with (IE)'s hyperbola
    2 lambda^2 - t^2 = 1, saying whether the in-plane axis repairs strictly more of the box.
(3) MANDATORY CONTROLS: the (IE) e_z answers reproduced on the e_z slice of the same box (max
    max(2 lambda^2, 1+t^2), threshold hyperbola, c* = (2 lambda^2 - 1 - t^2)/2 above it); and the M0 datum
    at lambda = 0 reproducing the circle and c* = 0 for every declared t.

HONEST BOUNDARY: a declared (t, lambda) grid and a declared axis family only -- general field patterns and
fields along e2 stay named residues, not claims; report min_i rho_i <= 0 never as a drop failure; do not
write thm:generic unconditional.

STARTING POINT -- ADDED BY THE ORCHESTRATOR 2026-09-25 07:56, AFTER THE QUESTION WAS FROZEN. Run
`2027-06-03-masa-traceless-pattern` (note row (IM), claims T1--T4) landed on the declared 140-data box of
field patterns and already decided part of this question. DO NOT RE-DERIVE IT; start from it:
  * the (HV) circle's value is exactly 1 + t^2 and the e_z aligned value exactly 2 lambda^2, so (IE)'s
    hyperbola 2 lambda^2 - t^2 = 1 is exactly the crossing of the two candidates and IS the axis-aligned
    slice (integer form 32 lambda^2 = 16 + t_4^2, t_4 = 4t);
  * for an in-plane axis the aligned value is (u^T J_t u)^2 + 2 lambda^2 and beats the circle at 28 of 35
    declared data on each of e_x and e_y, and 27 on the diagonal (3/5,4/5,0), against the balanced
    16 aligned / 17 circle / 2 tie on e_z;
  * BOTH candidate values are lower bounds: the matching upper bound exists only on the uniform e_z slice.
THEREFORE THE DELIVERABLE IS NARROWED, not duplicated: produce the MATCHING UPPER BOUND in plane (or the
exact (t, lambda) locus where it fails to exist), and only then the threshold. Reproducing the 28/35 and
27/35 counts is a CONTROL, not a result. The per-datum verdict is the COMPARISON of the candidates, never
the drop's status off e_z.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the matching upper bound for an in-plane field exists and is exact: the two-site maximum collapses to max over |n|=1 of (n^T J_t n)^2 + 2 lambda^2 (n.u)^2, attained at n2 = +- n1, and on the declared rational box the value is exactly g(gamma) with the interior critical point the unique root of the declared quartic in (0,1); 4/4 claims verified, gates G0--G7 closed, anchor discharged
- the criterion discharged by: J1, J4 (symbolic scope); J2, J3 (finite exact recompute on the declared box)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 J1--J4 frozen; G3 artifacts/out/EIPA.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 J1--J4; G7 ar anchor --met

## What the run established

decided the exact in-plane-fielded traceless two-site maximum on a declared exact rational box (31 e1 + 29 diagonal data): it collapses to a single-vector maximum and dominates row (IE)'s e_z maximum strictly at every datum, removing row (IM)'s recorded boundary that no matching upper bound exists in plane
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
