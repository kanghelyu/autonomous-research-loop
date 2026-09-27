# Run 2027-05-06-masa-extremal-bound

| | |
|---|---|
| opened | 2026-09-25T03:33:08+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-extremal-ratio-global-bound` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:11:32+08:00 |

## The question, verbatim

> FROZEN QUESTION — extremal-ratio-global-bound
id: 2027-05-06-masa-extremal-bound
Lane: symbolic. The residue row (HD) names: non-attainment of 2 is established on a declared grid, a declared
family and a local identity only -- NO global certificate for R < 2 was claimed.

DELIVERABLES:
(1) A GLOBAL certificate (or a refutation) for `R < 2` over admissible pairs at M0: R = [F(x)-F(y)]/D with
    x on the maximiser circle C = {(a, swap(a))}. A refutation would be a pair with R >= 2 -- that would be
    the deliverable.
(2) Whether the supremum 2 is attained at the puncture (the local identity gives max 2 there -- decide the
    exact status of that point, which is a limit of the declared family and not in it).
(3) MANDATORY CONTROLS: the exact identity R = 2cos^2(theta - pi/4) with the separating sequence; the largest
    declared-grid value 2819041/1609441 < 2; R >= 0 with equality exactly on pairs of distinct maximisers
    (D = 32/25 at the minimum); and OFF the maximiser restriction the unboundedness with exact coefficient
    504/2125 -- which is why the restriction is essential and why a global bound must name its set.
HONEST BOUNDARY: if only a conditional certificate is reachable, state the condition and name the missing
input rather than the standard.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the global certificate R < 2 at M0 is the exact identity H = 2D + W^2 - 1 > 0 on D > 0, with max_a(U^2+V^2) = (X+Y+sqrt((X-Y)^2+4W^2))/2 from trace X+Y and Lagrange's identity det = XY - W^2; row (HD)'s named residue (no global certificate for R < 2) is closed on the whole maximiser circle, not only on the declared grid
- the criterion discharged by: C1, C2, C3, C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4 frozen; G3 artifacts/out/CERT.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 C1,C2,C3,C4; G7 ar anchor --met

## What the run established

At the exact off-locus datum M0 the extremal ratio obeys R = 2 - H/D with H = 2D + W^2 - 1 = 3 - 2U^2 - 2V^2 + W^2 > 0 on D > 0 identically, so R < 2 at every admissible pair with x on the maximiser circle
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
