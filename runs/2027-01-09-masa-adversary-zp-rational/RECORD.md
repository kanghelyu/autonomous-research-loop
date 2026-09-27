# Run 2027-01-09-masa-adversary-zp-rational

| | |
|---|---|
| opened | 2026-09-24T21:45:44+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-zP-rational` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:46:41+08:00 |

## The question, verbatim

> Attack row (BY)'s rational-point statement on a DIFFERENT locus: for the general-coupling locus `Z(Phi)` of rows (BT)/(BV), declare a box of rational couplings and search for a rational datum at which `Phi = 0` identically (i.e. a rational point of the hypersurface), using exact rational arithmetic and exact polynomial arithmetic only. Report the box, the exact number of couplings inspected, and every rational point found with the exact identities that certify it. If the search returns nothing, state the box, the counts, and the exact dimension argument you used in place of exhaustion -- do not write 'there is no rational point' beyond the box.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the product identity at gamma=0, the classification of the rational points of Z(Phi), and the exact search counts
- the criterion discharged by: Z1, Z2, Z3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (Z1..Z3); G3 artifacts/out/ZPR.json (+ZPR.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 Z1..Z3; G7 anchor --met Z1..Z3

## What the run established

on the declared traceless diagonal box (37 couplings) Z(Phi) has exactly 19 rational points, all of the form (G,0) with a zero eigenvalue and certified by -512E^2 = 0; none with a non-zero rational gamma, and Phi is never identically zero (leading coefficient 1)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
