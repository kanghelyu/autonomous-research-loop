# Run 2027-07-14-masa-n4-fielded-pair

| | |
|---|---|
| opened | 2026-09-25T12:28:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-n4-fielded-pair-modulus-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:30:23+08:00 |

## The question, verbatim

> FROZEN QUESTION — n4-fielded-pair-modulus-general
id: 2027-07-14-masa-n4-fielded-pair
Lane: symbolic (frozen 2026-09-25 12:05, 15H WAVE 14).
Source: lane L2 draft 2.

WHY: the sibling question `n4-general-field-pattern` was ANSWERED by run 2027-06-19-masa-n4-field (note row
(JN)): the pair term (s1^2-s2^2)/2 is the ratio at the SECOND singular pair and is REPLACED, not rescaled,
when fields act on the pair -- the fielded pair modulus is B = (s3^2 + 2 lambda^2 - s1^2)/2 of row (JL),
measured at the axis maximiser with the TOP planar pair as sharp competitor. What is NOT decided is the
FOUR-SITE assembly law with the fielded pair term when fields act on ALL FOUR sites.

DELIVERABLES:
(1) The four-site assembly law c*_4 = min over the decoupled blocks WITH the fielded pair term, on a declared
    box with fields on all four sites, or the exact datum where it fails.
(2) The exact locus where the maximiser set collapses, and whether that locus is still a quadric.
(3) MANDATORY CONTROLS (reproduce, do not re-derive): row (IO)'s law on its own box; row (IA)'s pair threshold
    2 tau^2 <= 1; the witness spectrum (2,1,0) with h3 = h4 = e_z at c*_4 = 1; row (IS)'s all-equal corner
    (21 declared data, all vanishing); and the lambda = 0 slice, where B clamps to 0 and must reproduce (JN).

HONEST BOUNDARY: a declared box only; general field patterns stay a named residue; report min_i rho_i <= 0
never as a failure of the drop; thm:generic stays conditional on (RH); a negative result must carry its box
and its exact counts.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact reproduces all five mandatory controls from the record declared lists (row IO 70 = 40 + 30 with 40 = 28 + 12 and the inf reading at 0 positive; row IS corner 21 of 21 vanishing; the witness spectrum (2,1,0) at c*_4 = 1 with F_4 = 6; row JL B clamping at lambda 0), builds the all-four-sites box of 7680 declared data with the fielded pair term 7356/324 against the field-free pair term 6222/1458 and exhibits the exact 1782 data on which they disagree, and writes the collapse locus as the bisector hyperplane s1 = s2 -- a degenerate quadric with 4 declared members
- the criterion discharged by: C1,C2,C3,C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C4 frozen; G3 artifacts/out/NFP.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 C1-C4; G7 ar anchor --met

## What the run established

the four-site assembly law with the FIELDED pair term is built on an all-four-sites box for the first time: the fielded and field-free pair terms disagree on exactly 1782 of 7680 declared data, so the replacement is priced rather than asserted; the collapse locus is the bisector hyperplane s1 = s2, a degenerate quadric; and all five controls reproduce
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
