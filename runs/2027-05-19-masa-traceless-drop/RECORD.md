# Run 2027-05-19-masa-traceless-drop

| | |
|---|---|
| opened | 2026-09-25T06:27:45+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-traceless-direction-drop` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:32:53+08:00 |

## The question, verbatim

> FROZEN QUESTION — traceless-direction-drop
id: 2027-05-19-masa-traceless-drop
Lane: symbolic.

WHY: Row (HK) showed the M0 mechanism is DEAD in the traceless direction Jt(t) = M0 + t(e1 e1^T - e2 e2^T)
at every declared t (F = 25/16, 25/9, 289/64 > 1, from max|s + t d| = sqrt(1 + t^2)) and named the drop
there UNDECIDED — the 5 data of that run's box census 14 = 9 + 5. Undecided is not decided, and this is the
second of the two directions the widening question has.

DELIVERABLES:
(1) Decide the drop at the five undecided traceless data (and at the declared traceless grid generally).
(2) Give the exact maximiser set and the exact c* there — or the exact obstruction with its datum and counts.
(3) MANDATORY CONTROLS: the 9 e3 e3^T witnesses reproduced (F = 1, displacement 32/25, ratio 0); the
    traceless values 25/16, 25/9, 289/64; the box census 14 = 9 + 5; the note's (FQ) two-site witness.
HONEST BOUNDARY: a box statement is a box statement; the run must not read "the mechanism is dead" as "the
drop holds" — the two are different propositions and the traceless case may be a genuine failure.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: Jt(t) = M0 + t(e1e1^T - e2e2^T) has trace 0 and determinant -(1+t^2) on its 2x2 block, so its singular values are (sqrt(1+t^2), sqrt(1+t^2), 0): the top one is repeated for every t != 0, the maximiser set is the circle through the eigenvectors, and the exact witness x = (w,w), y = (w',-w') gives F(x) = F(y) = 1+t^2, D = 2 and R = 0, so c* = 0 and the drop FAILS at every traceless datum; the two e3e3^T beyond-data t = +-2 have spectrum (2,1,1) and c* = 3/2 > 0, so (HK)'s five undecided data split 2 + 3 and all five are decided
- the criterion discharged by: G1, G2, G3, G4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 G1,G2,G3,G4 frozen; G3 artifacts/out/TRACELESS.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 G1,G2,G3,G4; G7 ar anchor --met

## What the run established

The traceless direction is a genuine DROP FAILURE, not the undecided case row (HK) named: the top singular value of Jt(t) is repeated, the maximiser set is a circle and c* = 0 with the exact witness x = (w,w), y = (w',-w') (D = 2, ratio 0); the two e3e3^T beyond-data (t = +-2) carry c* = 3/2 > 0, so the five undecided data split 2 + 3
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
