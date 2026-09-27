# Run 2027-06-05-masa-level-crossing

| | |
|---|---|
| opened | 2026-09-25T07:25:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-level-crossing-general-theorem` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:31:06+08:00 |

## The question, verbatim

> FROZEN QUESTION — level-crossing-general-theorem
id: 2027-06-05-masa-level-crossing
Lane: symbolic (kernel only if the discriminant statement is reachable in Lean; declare which).

WHY: Row (IC) proved that for M(t) = M + t(e1 e1^T - e2 e2^T) the drop fails exactly at the level crossing
t = (s2 - s1)/2 when (s1+s2)/2 >= |s3|, and that on its box the failure test COINCIDES with the
repeated-top-singular-value test (20 fail / 149 hold). Its own stated boundary is that the coincidence is a
box statement rather than a general theorem.

DELIVERABLES:
(1) Decide whether the coincidence of the two tests is a THEOREM for all couplings M and all t, or give the
    exact separating datum (a coupling and a t where one test fires and the other does not).
(2) Decide the general level-crossing statement: for which deformations D does the drop fail exactly at the
    crossing of the two largest singular values, and what plays |s3|'s role in general.
(3) MANDATORY CONTROLS: (IC)'s 169-data census and its 20/149 split reproduced; the M0 case (fails for every
    t) and the aligned-frame case (fails only at t = 0); (HV)'s field-free verdict.
HONEST BOUNDARY: min_i rho_i <= 0 is never a drop failure; if the theorem holds only for traceless
deformations, say so; do not state a coincidence as a theorem without the separating-datum search.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the two tests agree on the declared 169-data box with the sufficiency direction structural and certified by an exact rational witness at every failing datum, the failing strength is exactly t* = (s2-s1)/2 under the criterion (s1+s2)/2 >= |s3|, and no separating datum exists on the box
- the criterion discharged by: L1, L2, L3, L4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1,L2,L3,L4 frozen; G3 artifacts/out/LC.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 L1,L2,L3,L4; G7 ar anchor --met

## What the run established

the drop-failure test and the repeated-top-singular-value test agree at all 169 declared data (20 fail / 149 hold; A 6/72, B 1/77, C 13/0); the sufficiency direction is structural (a repeated top singular value gives a rational 2-dimensional top eigenspace, hence two maximisers with equal value and displacement 2, so c* = 0) and is certified by an exact rational witness at every failing datum; the failing strength on the diagonal class is exactly t* = (s2-s1)/2 exactly when (s1+s2)/2 >= |s3|; and the separating-datum search on the box is empty, with the converse cited from rows (FT)/(GA)/(GM)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
