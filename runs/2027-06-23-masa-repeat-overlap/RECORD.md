# Run 2027-06-23-masa-repeat-overlap

| | |
|---|---|
| opened | 2026-09-25T08:17:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-repeat-overlap-classes` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:21:30+08:00 |

## The question, verbatim

> FROZEN QUESTION — repeat-overlap-classes
id: 2027-06-23-masa-repeat-overlap
Lane: symbolic (trust line).

WHY: run 2027-06-14-masa-bottom-repeat (note row (IU)) closed the bottom-repeat inventory and closed the box
with the inclusion-exclusion identity 2259 = 867 + 1441 - 49. The FIRST two terms are certified class lists;
the 49 is the overlap of the top-repeat and bottom-repeat populations and is recorded only as a NUMBER. An
unlisted term in an identity that closes a count is the weakest link in it, and the campaign has already been
burned twice by counts whose class inventory was incomplete.

DELIVERABLES:
(1) Enumerate the 49 overlap data: the spectrum classes and data counts that are counted by BOTH the
    top-repeat predicate (lambda_1 = lambda_2) and the bottom-repeat predicate (the repeated root is the
    smallest), with the class invariants (t, s, d) and the data count of each.
(2) State for each such class whether c* = 0 or c* > 0, so a reader can see exactly which of the 49 the
    discriminant predicate wrongly reports as vanishing.
(3) MANDATORY CONTROLS: the identity 2259 = 867 + 1441 - 49 reproduced with all three terms recomputed from
    the definitions; the 10 bottom-repeat classes (867 data, of which 3 at rank >= 2 carrying 528) and the
    corrected vanishing count 1441 = 1 + 0 + 480 + 960 reproduced; and the rank split 1/338/7536/11808.

HONEST BOUNDARY: recompute from the definitions and import no audited run's script or artefact; a class list
is not a theorem -- state the box; if the 49 cannot be resolved into classes, say exactly why rather than
leaving the term unexplained; min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays
conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the 49-term overlap of the identity 2259 = 867 + 1441 - 49 is enumerated and identified: it is the TRIPLE-ROOT set, exactly two spectrum classes -- (0,0,0,0) with 1 datum (the zero matrix) and (3,3,3,1) with 48 data (the signed permutation matrices, M M^T = I). Every overlap datum has c* = 0, so the discriminant predicate is correct on all 49; the wrongly reported data are 818 = 338 (rank 1, c* = t/2) + 288 (class (3,8,20,16), c* = 1) + 192 (class (3,6,9,4), c* = 3/2), and 2259 - 818 = 1441. All three terms of the identity are recomputed from the definitions.
- the criterion discharged by: P1, P2, P3 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1-P3 frozen; G3 artifacts/out/REPEATOVL.json; G4 ar verify 3/3 verified, 0 failed; G5 review/REVIEW.md; G6 P1-P3; G7 ar anchor --met

## What the run established

The lone numeral 49 in the identity 2259 = 867 + 1441 - 49 is a class list: the overlap of the top-repeat and bottom-repeat predicates is exactly the triple-root set = the zero matrix plus the 48 signed permutation matrices, all with c* = 0; the discriminant predicate's over-count 818 sits entirely outside the overlap.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
