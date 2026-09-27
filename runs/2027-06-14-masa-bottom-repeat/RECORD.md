# Run 2027-06-14-masa-bottom-repeat

| | |
|---|---|
| opened | 2026-09-25T07:59:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-bottom-repeat-class-census` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:02:01+08:00 |

## The question, verbatim

> FROZEN QUESTION — bottom-repeat-class-census
id: 2027-06-14-masa-bottom-repeat
Lane: symbolic (trust / V-line).

WHY: the V-line audit of run 2027-06-08-masa-vanishing-audit (note row (IN)) named TWO classes whose cubic
has a repeated root that is the SMALLEST --- (t,s,d) = (8,20,16), 288 data, eigenvalues 4,2,2, c* = 1; and
(6,9,4), 192 data, eigenvalues 4,1,1, c* = 3/2 --- and its own stated boundary is that those two are NOT
claimed to be exhaustive of bottom repeats. Every count in the campaign that uses a discriminant-style or
eigenvalue-style vanishing test is exposed to the same error: the test fires whenever the repeated root is
the smallest, but c* = (lambda_1 - lambda_2)/2 vanishes only when the TOP TWO eigenvalues coincide. Three
note rows have already been corrected this way ((HZ), (GC), and (IB) in the family census). This question
closes the class of errors rather than one instance.

DELIVERABLES:
(1) Enumerate EVERY spectrum class on D = {-1,0,1}^{3x3} whose characteristic polynomial has a repeated root
    that is the SMALLEST of its roots, with its data count and its exact c*.
(2) For each class so found, say which recorded counts in the note it would corrupt, and give the corrected
    numeral where a count changes; if a class corrupts no recorded count, say so explicitly.
(3) MANDATORY CONTROLS: the two classes above reproduced (288 data / eigenvalues 4,2,2 / c* = 1; and 192
    data / eigenvalues 4,1,1 / c* = 3/2); the vanishing count 1441 = 1 + 0 + 480 + 960 and positive 18242;
    and the reading 1921 = 2259 - 338 reproduced as the discriminant test WITH the rank-one data excluded.

HONEST BOUNDARY: this is an audit of TESTS and RECORDED NUMERALS, not a new theorem; recompute from the
definitions and import no audited run's script, artifact or report; classification is not refutation -- do
not assert an audited row false beyond its own words; a count on a declared box is a box statement;
min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the bottom-repeat error class is enumerated exactly: 10 classes and 867 data, of which 3 rank >= 2 classes carry 528 data including a third class beyond the two named, and the discriminant-style count decomposes by inclusion-exclusion
- the criterion discharged by: B1, B2, B3, B4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 B1,B2,B3,B4 frozen; G3 artifacts/out/BR.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 B1,B2,B3,B4; G7 ar anchor --met

## What the run established

on D = {-1,0,1}^{3x3} exactly 10 spectrum classes carry a repeated SMALLEST root (867 data); 3 of them have rank >= 2 (528 data) -- the two named (8,20,16) 288 data c* = 1 and (6,9,4) 192 data c* = 3/2, PLUS a third class of 48 data -- and the rest are the rank <= 1 population of 339 data (the pattern (sigma^2,0,0) plus the zero coupling x^3); the discriminant-style predicate fires exactly on the union of the top- and bottom-repeat data, so inclusion-exclusion closes as 2259 = 867 + 1441 - 49; the corrected numerals are the V-line audit's 1441 and 18242
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
