# Run 2027-08-30-masa-simultaneity

| | |
|---|---|
| opened | 2026-09-25T12:37:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-simultaneity-obligation` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:39:33+08:00 |

## The question, verbatim

> FROZEN QUESTION — assembly-simultaneity-obligation
id: 2027-08-30-masa-simultaneity
Lane: symbolic (frozen 2026-09-25 13:00 local, 15H WAVE 22 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: ISSUE-1 of run ar-run-masa-n4-assembly-law-general (note row (LN)) -- the NAMED simultaneity obligation -- not a landed row's residue.

Moves distance row: 2 (the finiteness/density half, 15% weight, 80% complete), with a secondary effect on the
four-site line. Expected delta +2 to +4. Stated honestly: this is the best currently available AIMED question
and its row is 2, not 1 -- the aimed reserve is exhausted (see Source).

WHY: run ar-run-masa-n4-assembly-law-general (note row (LN)) proved the four-site assembly law as an argument
from two exact identities -- a field block's ratio is exactly |h|^2 at every displacement, and the total ratio is
the displacement-weighted average of the block ratios, a convex combination -- so c*_4 >= min over blocks with
equality EXACTLY when the minimising block's modulus is SIMULTANEOUSLY ATTAINABLE. That last clause is THE
OBLIGATION, and the run says plainly that for the DECLARED GENERAL CLASS (fields on all four sites) it is NOT
DISCHARGED, because the pair term is replaced and not rescaled there. It filed that as ISSUE-1 (layer question,
medium) naming the step a follow-up must supply. This question supplies that step.

DELIVERABLES:
(1) Decide whether the simultaneity obligation HOLDS for the declared general class, or exhibit the exact datum
    where the minimising block's modulus is not simultaneously attainable and say what c*_4 is there.
(2) If it fails, state the repaired assembly law for that class -- the corrected equality condition -- or the
    exact obstruction to one.
(3) MANDATORY CONTROLS (reproduce, do not re-derive): row (IO)'s box arithmetic (70 data, 30 positive); row
    (IS)'s corner (21 data all vanishing, with the exact (u,u) vs (w,w) witness, u.w = 0, displacement 2); the
    witness spectrum (2,1,0) at c*_4 = 1; and the two mechanism identities themselves, including that a field
    block's ratio is |h|^2 for EVERY displacement.

HONEST BOUNDARY: the declared general class with h_i in {0,e_x,e_y,e_z} and the declared box only; a NEGATIVE
result is first-class and must carry its datum, its box and its counts; do NOT blur a box statement into a
general law -- that is the failure this line's own freeze warns against; never report min_i rho_i <= 0 as a
failure of the drop; thm:generic stays conditional on (RH).

SOURCE NOTE (recorded because section 11 asks questions to be aimed): the distance table's leverage items are
exercised or already run, and the one aimed object of this window -- the properness step of the shared device --
is held by lane L1 (`assembly-device-as-theorem`). This question comes from a NAMED OBSTRUCTION of an aimed
neighbour (the simultaneity obligation of (LN)) rather than from the distance table, and it moves row 2. It is
frozen because a lane with nothing to claim is a worse use of twenty hours than a lane working the best
available question, and because the obstruction is named rather than invented.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope and the OBLIGATION IS SUPPLIED. THE OBLIGATION HOLDS for the declared general class (M = diag(s1,s2,s3) on the pair (1,2), axis-aligned fields h_i in {0,e_x,e_y,e_z} on all four sites), by INDEPENDENCE: (i) a field block with h_i != 0 is maximised at n_i = +- e_z with second variation exactly -2|h_i|^2 < 0, so it is non-degenerate, and SITES 3 AND 4 APPEAR IN NO OTHER BLOCK and are free to sit at their own maximiser; (ii) a site with h_i = 0 appears in NO BLOCK AT ALL, so its coordinate is free, the maximiser set is POSITIVE-DIMENSIONAL and c*_4 = 0 -- exactly the min formula value since |h_i|^2 = 0 (the free-site failure mode, isolated); (iii) the PAIR BLOCK IS INTERNAL to sites 1 and 2, so its own maximiser configuration co-optimises the coupling and its own two fields. Hence a composite maximiser attaining every block modulus simultaneously EXISTS. On the declared box (10 spectra x 16 patterns = 160 data) 120 data have a zero field on site 3 or 4 and c*_4 = 0, and 40 are fully fielded with every non-minimising block non-degenerate. THE REPAIRED EQUALITY CONDITION is c*_4 = min(B, |h_3|^2, |h_4|^2) with B the PAIR BLOCK OWN modulus of rows (JN)/(JL) -- THREE terms, NOT min((s1^2-s2^2)/2, |h_1|^2, |h_2|^2, |h_3|^2, |h_4|^2): the pair own fields sit INSIDE B rather than as separate terms, and the unfielded (s1^2-s2^2)/2 is the zero-pair-field specialisation. Controls reproduced: the two mechanism identities, row (IO) box arithmetic (70 data, 30 positive, cited), row (IS) corner (21 data, exact (u,u) vs (w,w) witness with u.w = 0 and displacement 2, cited) and the witness spectrum (2,1,0) at c*_4 = min(3/2,1,1) = 1. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/SML.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The simultaneity obligation HOLDS in the declared class by the independence of the blocks (the pair block is internal to sites 1,2; the field blocks on sites 3,4 touch nothing else; a zero-field site is free and gives c*_4 = 0, matching the min formula), and the repaired equality condition is c*_4 = min(B, |h_3|^2, |h_4|^2) with B the pair block own fielded modulus -- three terms, not five
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
