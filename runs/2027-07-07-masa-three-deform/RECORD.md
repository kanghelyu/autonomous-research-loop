# Run 2027-07-07-masa-three-deform

| | |
|---|---|
| opened | 2026-09-25T09:19:26+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-three-deformation-boundary` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:21:42+08:00 |

## The question, verbatim

> FROZEN QUESTION — three-deformation-boundary
id: 2027-07-07-masa-three-deform
Lane: symbolic.

WHY: run 2027-05-24-masa-outer-general (note row (JJ)) found the two-deformation boundary
beta^2 + 2 lambda^2 - gamma^2 = 1, which unifies row (HQ)'s ellipse and row (IE)'s hyperbola as slices of one
surface -- so the campaign now has ONE boundary carrying an ellipse and a hyperbola as its sections. That
immediately raises the question the unification invites: what does a third independent deformation direction
do, and is the family of boundaries a single indexed family (in which case the campaign can state the general
law) or does it break? The unification is the most structurally interesting result of this window and nothing
has yet tested it beyond two directions.

DELIVERABLES:
(1) Add a THIRD independent deformation direction to row (JJ)'s box and decide the exact phase boundary, or
    give the exact datum at which the two-direction form beta^2 + 2 lambda^2 - gamma^2 = 1 fails.
(2) State whether the boundary is a function of the deformation directions' joint invariants (say which) or
    direction-dependent; if it is a one-parameter family, name the parameter's meaning.
(3) MANDATORY CONTROLS: row (JJ)'s two-deformation boundary reproduced exactly, with row (HQ)'s ellipse and
    row (IE)'s hyperbola recovered as its slices; row (HQ)'s sharp modulus (Max-1)/2 reproduced on its slice;
    row (IE)'s c* = (2 lambda^2 - 1 - t^2)/2 reproduced above its threshold; and row (IA)'s threshold
    2 tau^2 = 1 reproduced as the field-only slice.

HONEST BOUNDARY: a declared box of deformation directions and field strengths -- a box statement is not a
general law, so if the boundary holds only on the declared family, say so and name the family; note that the
sibling row (JJ) is itself PARTIAL with one claim failed on a registration defect, so do NOT inherit its failed
claim as established; min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays conditional on
(RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: a THIRD independent deformation direction delta(e1e1^T + e2e2^T) does not break row (JJ)'s unification: making the planar block general, B(a,b) = [[a,1],[1,b]] with a = gamma+delta, b = -gamma+delta, replaces sqrt(1+gamma^2) by the block's OPERATOR NORM sigma = ((a+b)+sqrt((a-b)^2+4))/2 = delta + sqrt(1+gamma^2) in the reduction and in the chord bound, so the phase boundary is beta^2 + 2 lambda^2 = sigma^2 with the sharp modulus c* = (beta^2+2lambda^2-sigma^2)/2 -- a function of the JOINT INVARIANT sigma and beta alone; row (JJ)'s two-direction form beta^2+2lambda^2-gamma^2 = 1 is the delta = 0 slice and fails at 159 of the 750 declared data, the smallest witness being gamma = 0 (delta = 0 gives sigma^2 = 1, delta = 1/2 gives sigma^2 = 9/4); the delta = 0 slice reproduces row (JJ), its gamma = 0 sub-slice (HQ)'s ellipse and its beta = 0 sub-slice (IE)'s hyperbola; 4/4 claims verified at symbolic scope, gates G0--G7 closed, anchor discharged
- the criterion discharged by: W1, W2, W3, W4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1--W4 frozen; G3 artifacts/out/THR.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 W1--W4; G7 ar anchor --met

## What the run established

the three-direction phase boundary is beta^2 + 2 lambda^2 = sigma^2 with c* = (beta^2+2lambda^2-sigma^2)/2, sigma the planar block's operator norm -- a one-parameter statement in the joint invariant, of which row (JJ)'s gamma-form is the delta = 0 slice
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
