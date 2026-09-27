# Run 2027-06-31-masa-n4-assembly

| | |
|---|---|
| opened | 2026-09-25T12:27:43+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-n4-assembly-law-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:31:36+08:00 |

## The question, verbatim

> FROZEN QUESTION — n4-assembly-law-general
id: 2027-06-31-masa-n4-assembly
Lane: symbolic.

WHY: two landed rows state the four-site assembly law c*_4 = min over the decoupled block moduli -- row (IO)
for a general symmetric pair coupling with declared fields on sites 3 and 4 and ZERO fields on the pair, and
row (IS) for the degenerate all-equal corner -- and BOTH say so as BOX statements. Row (IO)'s own stated
boundary is a declared box, and the mechanism it supplies (a field block satisfies dF_i = |h_i|^2 D_i
identically, and a ratio of sums is a displacement-weighted average) is an ARGUMENT, not a box fact. So the
question is whether the argument lifts: no landed row claims the law as a general theorem.

DELIVERABLES:
(1) Decide whether c*_4 = min over the decoupled blocks holds for ALL four-site couplings of a DECLARED
    general class (state the class precisely -- e.g. arbitrary symmetric M with fields on any sites), or give
    the exact datum where it fails.
(2) If it holds, state the proof obligation explicitly (which term of the displacement-weighted average is
    needed at which step) and say what the argument does NOT cover; if it fails, give the exact witness and
    its counts.
(3) MANDATORY CONTROLS: row (IO)'s law reproduced on its own box (fields on 3,4, zero on the pair); row (IS)'s
    all-equal corner reproduced (21 declared data, all vanishing, maximisers (u,u) and (w,w) with u.w = 0);
    the witness spectrum (2,1,0) with h3 = h4 = e_z reproduced at c*_4 = 1; and row (IA)'s pair threshold
    reproduced on the pair.

HONEST BOUNDARY: state the class and the field convention (row (HA)'s) explicitly -- the campaign has been
bitten once by an undeclared convention; a general law and a box statement must not be blurred, so if the law
holds only on a sub-box, name the sub-box; min_i rho_i <= 0 is never reported as a drop failure; thm:generic
stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope with an explicitly OPEN decision for the declared general class. The four-site assembly law s mechanism is written as two EXACT identities -- (I) a field block satisfies F_block(x) - F_block(y) = |h|^2 D_block identically, so its ratio is exactly |h|^2 and displacement-independent; (II) the ratio of sums is the D-WEIGHTED AVERAGE of the block ratios, a convex combination, so c*_4 >= min over the decoupled blocks with equality exactly when the minimising block modulus is simultaneously attainable (THE OBLIGATION, named) -- so the law is an ARGUMENT rather than a box fact. It is PROVED for row (IO) sub-class (ZERO fields on the pair), where each field block ratio is constant. For the DECLARED GENERAL CLASS (M = diag(s1,s2,s3) on the pair, fields on ALL FOUR sites) the first term must become the FIELDED pair modulus B of rows (JN)/(JL), because there the pair term is REPLACED and not rescaled, and the simultaneity obligation is NOT discharged: that decision is left OPEN and the shrink is filed as ISSUE-1 (layer question, medium). Controls: row (IO) box arithmetic (10 spectra x 7 patterns = 70 data, 30 positive, cited), row (IS) corner (21 data all vanishing, maximisers (u,u) and (w,w) with u.w = 0 and displacement 2, cited counts), the witness spectrum (2,1,0) with h3 = h4 = e_z giving min(3/2,1,1) = 1, and row (IA) pair threshold 2 tau^2 <= 1 cited. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/N4A.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The assembly law is an ARGUMENT (two exact identities plus one named obligation), PROVED for row (IO) zero-pair-field sub-class; for fields on all four sites the first term must be the fielded modulus B and the simultaneity obligation is undischarged, so the general class is left OPEN with ISSUE-1
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
