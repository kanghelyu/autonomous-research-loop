# Run 2027-04-06-masa-cert-cone

| | |
|---|---|
| opened | 2026-09-25T00:52:15+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cert-region-continuous-cone` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:56:08+08:00 |

## The question, verbatim

> Run ar-run-masa-cert-region-general proved the certificate's validity region is the half-plane A^2 > (2*sqrt(2) - 1) S on two DECLARED FINITE boxes; the boundary curve met no declared pair because sqrt(2) is irrational, so the continuous statement was never made. Question: state the region for the CONTINUOUS quarter-plane A >= 0, S >= 0 exactly, characterise the boundary slope 2*sqrt(2) - 1 as the positive root of x^2 + 2x - 7 = 0, and decide (a) whether the region is a CONVEX CONE (closed under positive scaling) and (b) whether every (A,S) with S > 0 and A^2 > (2*sqrt(2)-1) S is the limit of declared-box points. Both questions must be decided by exact algebra, not by sampling: for (a) give the scaling argument in the algebraic form and for (b) give the explicit approximating sequence for a general point with its rate, or an exact obstruction. A negative answer about the cone property is as complete as a positive one, and must carry the two points witnessing it. Keep the exact identity (x+s)^2 - 8 s^2 = (x - (2*sqrt(2)-1) s)(x + (2*sqrt(2)+1) s) as the route and reproduce the two declared boxes' positive sets (cardinalities 4 and 16) as specialisations. Deliverable: the continuous region, the cone verdict with a proof or witnesses, the density verdict with the approximating sequence, and the two box specialisations.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the continuous region is stated and both new questions are decided negatively with exact witnesses: R is neither a cone nor convex, and the declared finite boxes are not approximants of R but its specialisations; the boundary slope is the positive root of x^2+2x-7 and irrational, so no rational pair with S>0 lies on the boundary
- the criterion discharged by: C1, C2, C3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/CERT_CONE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

States the certificates validity region on the continuous quarter-plane as A^2 > (2sqrt2-1)S, decides that it is neither a cone nor convex and that the declared finite boxes do not approximate it (exact obstruction plus the exact boundary gaps 6-4sqrt2 and 14-10sqrt2), and reproduces the box positive sets of cardinality 4 and 16 as specialisations.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
