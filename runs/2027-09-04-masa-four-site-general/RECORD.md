# Run 2027-09-04-masa-four-site-general

| | |
|---|---|
| opened | 2026-09-25T12:47:32+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-four-site-law-general-field-directions` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:56:34+08:00 |

## The question, verbatim

> FROZEN QUESTION — four-site-law-general-field-directions
id: 2027-09-04-masa-four-site-general
Lane: symbolic (frozen 2026-09-25 13:48 local, 15H WAVE 22 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: named gaps of lane L1's own results -- the FALSIFIABLE COUNTEREXAMPLE SHAPE stated by run 2027-09-01 (row (LS)) and the AXIS-ALIGNED restriction declared by run 2027-08-30 (row (LQ)).

Moves distance row: 2 (the finiteness/density half), with a secondary effect on the (RH) assembly line.
Expected delta +3 to +5.

WHY: run 2027-08-30-masa-simultaneity (note row (LQ)) supplied the four-site assembly law's simultaneity
obligation and gave the repaired condition c*_4 = min(B, |h_3|^2, |h_4|^2) -- but for a DECLARED class whose
fields are AXIS-ALIGNED (h_i in {0,e_x,e_y,e_z}), and it says so. Two things are therefore open and both are
named by the run itself: whether the obligation survives GENERAL FIELD DIRECTIONS, and whether the three-term
min survives when the pair's own fields are not axis-aligned. Row (LM) has already shown the fielded-pair
replacement is load-bearing (1782 of 7680 data), so the general-direction case is where the law is most likely
to change shape.

DELIVERABLES:
(1) Decide whether c*_4 = min(B, |h_3|^2, |h_4|^2) survives GENERAL field directions on the pair and on the
    fielded sites, or exhibit the exact datum where the three-term form fails, with its value.
(2) If it fails, state the repaired law -- in particular whether the pair's own fields still sit inside B alone.
(3) MANDATORY CONTROLS (reproduce): the 160-data box of row (LQ) (120 zero-field-site with c*_4 = 0, 40 fully
    fielded); the witness spectrum (2,1,0) at min(3/2,1,1) = 1; row (LM)'s 1782-of-7680 disagreement; and the
    two mechanism identities of row (LN), including that a field block's ratio is |h|^2 for EVERY displacement.

HONEST BOUNDARY: a declared class and box; the axis-aligned result is a CONTROL and not a result; a datum where
the three-term form fails is a complete and valuable answer and must carry its value and counts; never report
min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope and the answer is the OPPOSITE of what the freeze expected: THE THREE-TERM FORM SURVIVES GENERAL FIELD DIRECTIONS, AND NO FAILING DATUM EXISTS ON THE DECLARED CLASS. The mechanism is that the two identities of row (LN) are DIRECTION-FREE: the field block ratio is exactly |h|^2 for every displacement and every direction (h enters only through |h|^2), and the total ratio is the D-weighted average of the block ratios, a convex combination, so c*_4 >= min over the decoupled blocks. Equality needs the minimising modulus to be SIMULTANEOUSLY ATTAINABLE, and that holds for ANY directions because the blocks are SITE-DISJOINT: sites 3 and 4 appear in no other block and their maximisers are n_i = +-h_i/|h_i| (located by the Lagrange identity |h|^2|n|^2-(h.n)^2 = sum over i<j of (h_i n_j-h_j n_i)^2 for EVERY direction), non-degenerate with second variation exactly -2|h_i|^2|xi|^2, while the pair block is internal to sites 1 and 2 so B does not depend on (n_3,n_4). THE DECLARED GENERAL-DIRECTION INSTANCE is all-non-axis and rational, h_1 = (2,2,1), h_2 = (1,0,2), h_3 = (3,4,0), h_4 = (1,2,2), with outer terms |h_3|^2 = 25 and |h_4|^2 = 9. The counterexample SEARCH the freeze asks for is declared and counted: a box of 320 data (5 spectra x 8 non-axis h_3 x 8 non-axis h_4) with 640 exact rational identity checks and failure count 0, plus teeth (three nearby FALSE statements the same search does refute). CONTROLS recomputed: the row (LQ) box 160 = 120 + 40 = 10 x 16, the witness spectrum (2,1,0) at min(3/2,1,1) = 1, row (LM) s 7680 - 5898 = 1782, and the field-only family as the h_3 = h_4 = 0 specialisation of identity (I). BOUNDARY: B is the pair block s own modulus of rows (JN)/(JL), USED not re-derived, so this decides the FORM of the law and NOT B s VALUE for general pair fields (row (LM) s 1782-of-7680 already shows B s value is form-sensitive inside the axis-aligned class). APPARATUS DISCLOSURE: the FIRST battery attempt failed all five claims on probe_sensitivity because the engine sets AR_PROBE to the STRING 0 on ordinary runs and the script tested it for truthiness, so every run was treated as a probe; the fix is an equality test against 1 plus a perturbation that moves a NUMBER (the declared box grows from 320 to 384 data), and the re-run gives verified=5 failed=0 open=0. The run keeps that failure on disk (progress.log, and review/REVIEW.md F5) rather than smoothing it. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/FSG.json; G4 ar verify verified=5 failed=0 open=0 (re-run after the probe fix); G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The three-term assembly law c*_4 = min(B, |h_3|^2, |h_4|^2) SURVIVES general field directions: the two mechanism identities are direction-free and site-disjointness makes the minimising block modulus simultaneously attainable, so the general-direction case is NOT where the law changes shape and no failing datum exists on the declared class (320 data, 640 checks, 0 failures); only B s VALUE can move
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
