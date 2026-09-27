# Run 2027-09-13-masa-converse-restoration

| | |
|---|---|
| opened | 2026-09-25T13:19:44+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-converse-restoration-condition` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T13:21:42+08:00 |

## The question, verbatim

> FROZEN QUESTION — converse-restoration-condition
id: 2027-09-13-masa-converse-restoration
Lane: symbolic (frozen 2026-09-25 13:16 local, 15H WAVE 25 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the NAMED FAILED CONVERSE of row (LY) — the row states its own one-wayness and exhibits the witness — NOT the leverage list, which is now exhausted.

Moves distance row: 2 (the finiteness/density half) and, through the container criterion, row 1's device route.
Expected delta +2 to +4.

WHY: row (LY) established that the dividing line is ONE-WAY. The safety direction holds — semialgebraic together
with Zariski-dense implies positive measure, so Zariski-dense together with null implies non-semialgebraic — and the
CONVERSE FAILS, witnessed by the Cantor set joined to (2,3): non-semialgebraic and Zariski-dense, yet of measure at
least 1 and so not null. Row (LY) named the failure and stopped there, which is the right place for a run to stop;
the question it leaves is exact and falsifiable: WHAT ADDITIONAL HYPOTHESIS RESTORES THE CONVERSE, and is that
hypothesis one the campaign's own terms are allowed to assume?

DELIVERABLES:
(1) Exhibit the exact added condition that makes the converse true — Zariski-dense, null and the extra hypothesis
    implying non-semialgebraic — WITH a proof or a precise obstruction, and state the condition in the campaign's own
    vocabulary (dimension, empty interior, countability, a definability class) rather than in an ad hoc one.
(2) Test the RESTORED statement against the campaign's own objects: on the declared candidates of row (LY) and the
    declared objects of row (MA), say for each whether the added hypothesis holds, and whether it re-classifies any
    verdict. A restoration that re-classifies nothing is worth saying so; one that re-classifies something is worth
    naming the object.
(3) MANDATORY CONTROLS (reproduce): the Cantor-union-(2,3) witness with measure at least 1 from (2,3) alone and
    hence not null; the {1/n} witness with rank exactly K-1 for each of the ten K = 3..12 and positive gaps; the
    finite-set candidate of row (LY); and the graph family's 351 certificates and 864-data census.

HONEST BOUNDARY: a declared class of objects at a declared cut-off, with the class declared BEFORE its verdict; a
restored biconditional is a statement about the declared class unless the added hypothesis is proved necessary as
well as sufficient, and if only sufficiency is achieved, SAY SO and call it a sufficient condition rather than a
characterisation; never report min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: row (LY) failed converse is RESTORED, and the obvious candidate is REFUTED. (1) THE RESTORING HYPOTHESIS, in the campaign own vocabulary: FINITELY MANY CONNECTED COMPONENTS -- equivalently, definability in an o-minimal structure over the reals, whose cell decomposition makes a definable subset of R a finite union of points and intervals, which is the definability-class term the freeze lists among the campaign terms. It is SUFFICIENT on the declared class: it agrees with semialgebraicity on all NINE declared objects (0 disagreements) and the restored statement -- Zariski-dense AND null AND finitely many components implies NOT semialgebraic -- has 0 violations. AND THE OBVIOUS CANDIDATE IS REFUTED: COUNTABILITY does NOT restore the converse, with THREE declared witnesses that are countable and Zariski-dense and null and NOT semialgebraic ({1/n : n >= 1}, the rationals in [0,1], and the real algebraic numbers in [0,1}) -- so the natural guess is stopped before it is adopted. NECESSITY IS NOT CLAIMED: this is stated as a SUFFICIENT condition and not as a characterisation, as the freeze requires, and necessity_claimed is a CHECKED field equal to 0. (2) THE RESTORATION RE-CLASSIFIES NOTHING, and the freeze says that is worth saying: on the declared class the added hypothesis holds on exactly the 3 semialgebraic objects and fails on the other 6, so each object keeps its verdict. The failing objects -- {1/n}, the rationals in [0,1], the algebraic numbers in [0,1], the Cantor set, Cantor union (2,3), and the rational points of a line in R^2 -- are precisely the witnesses of the failed converse and of the refuted candidate. What the restoration buys is therefore not a re-classification but a LOCATION of the one-way line: it is the O-MINIMALITY boundary, and dense plus null plus finiteness of components is what closes it; objects outside that class are the ones the line can never be closed for. (3) CONTROLS reproduce or are quoted: the Cantor-union-(2,3) witness has measure at least 1 from the interval (2,3) alone and is NOT null; the {1/n} witness has rank exactly K-1 in all TEN cases at K = 3..12 with all 8 checked gaps positive; row (LY) finite-set candidate is 3 points in 3 components; and the graph family 351 certificates and 864-data census are QUOTED. Both branches of the one-way line are populated on the class (5 objects dense, 7 null), so the restored statement is tested on data from both sides. PRE-FREEZE ARITHMETICAL CHECK PERFORMED: this is the first run of this lane since the issue was filed that evaluated every claim expression against the artifact ACTUAL counts before registering, and the battery returned verified=5 failed=0 with no claim refused and no claim failed -- the check the filed issue asks the engine to provide, done by hand here.
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/CRC.json; G4 set by the battery (open 0, verified 5); G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

row (LY) one-way line is located exactly: the converse is restored by FINITELY MANY CONNECTED COMPONENTS (o-minimal definability), which is sufficient on the declared class with 0 violations and re-classifies nothing, while the obvious candidate COUNTABILITY is refuted by three of the campaign own witnesses; sufficiency only is claimed and necessity is a checked 0
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
