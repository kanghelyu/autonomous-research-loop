# Run 2027-07-05-masa-fielded-direction

| | |
|---|---|
| opened | 2026-09-25T09:36:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-range-general-direction` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:39:51+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-range-general-direction
id: 2027-07-05-masa-fielded-direction
Lane: symbolic.

WHY: run 2027-06-02-masa-fielded-range-general-formula (note row (JL)) obtained the general (spectrum, field
weights) formula that row (IA) had recorded as not obtained -- max F bounded by s1^2 + B(p+q) with
B = (s3^2 + 2 lambda^2 - s1^2)/2, boundary s3^2 + 2 lambda^2 = s1^2, modulus (s3^2 + 2 lambda^2 - s1^2)/2 above
it -- and unified rows (IE), (HQ), (IA) and (HR) as SLICES of it. Its own stated boundary is narrow in exactly
one respect: the field lies ALONG THE THIRD SINGULAR DIRECTION. Every slice it unifies inherits that
restriction, so the general field DIRECTION is the one variable the new formula does not carry.

DELIVERABLES:
(1) Extend the general formula to a field direction not aligned with the third singular direction (declare the
    direction family), and give the exact maximum, or the exact datum where the aligned formula fails.
(2) State whether the aligned boundary s3^2 + 2 lambda^2 = s1^2 survives as a slice of the wider boundary, and
    whether the Lagrange-identity argument that carried the planar bound still applies off-axis.
(3) MANDATORY CONTROLS: row (JL)'s aligned formula reproduced (120 data, 46 outer / 70 inner / 4 boundary,
    boundary s3^2 + 2 lambda^2 = s1^2); row (IA)'s tau = 0 reduction reproduced (the pair values 2, 3/2,
    273/100); row (IE)'s e_z hyperbola and row (HQ)'s ellipse reproduced as slices; and row (JG)'s in-plane
    maximum cited as the competing in-plane result.

HONEST BOUNDARY: state the direction family explicitly -- the campaign has been bitten once by an undeclared
convention and once by an undeclared key, so an undeclared direction family is the same class of error; a
declared box is a declared box; min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays
conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5/5 claims verified at symbolic scope, the criterion discharged; the aligned chord bound is refuted off-axis by an exact rational witness, with the structural reason (loss of the (p,q) factorisation) and the aligned direction recovered exactly
- the criterion discharged by: W1--W5 (symbolic scope): row (JL)'s box and 46/70/4 split recomputed; the off-axis witness M = diag(1,1,0), lambda^2 = 4, g = h = (4/5,0,3/5) with F(g,g) = 5256/625 against the bound 88/25 (violation 3056/625) and 540 of 720 grid data violated; the (p,q) non-factorisation; the aligned recovery; and the box arithmetic
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1--W5 frozen; G3 artifacts/out/GDIR.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 W1--W5; G7 ar anchor --met

## What the run established

Row (JL)'s aligned chord bound does not survive a general field direction: M = diag(1,1,0), lambda^2 = 4, g = (4/5,0,3/5) gives F(g,g) = 5256/625 against the bound 88/25, because off-axis the reduced objective is no longer a function of (p,q) -- the aligned case is the s = 1 slice and no wider chord form contains it.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
