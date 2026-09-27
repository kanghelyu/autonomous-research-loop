# Run 2027-09-02-masa-zariski-dense

| | |
|---|---|
| opened | 2026-09-25T12:44:46+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-zariski-dense-null-exceptional-set` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:46:49+08:00 |

## The question, verbatim

> FROZEN QUESTION — zariski-dense-null-exceptional-set
id: 2027-09-02-masa-zariski-dense
Lane: symbolic (frozen 2026-09-25 13:46 local, 15H WAVE 22 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: the named gap left by run 2027-08-31-masa-device-sharpness (note row (LR)) -- (c) is sufficient but not necessary, so the route can miss a Zariski-dense null E.

Moves distance row: 1 (the device IS the route to (RH), and this question decides whether that route can
MISS a family that satisfies the goal). Expected delta +2 to +5.

WHY: run 2027-08-31-masa-device-sharpness (note row (LR)) sharpened the device theorem and left exactly one
named gap. It showed (c) -- a PROPER algebraic container Z for E -- is SUFFICIENT BUT NOT NECESSARY, because a
ZARISKI-DENSE Lebesgue-NULL set has empty interior and yet admits NO proper algebraic container. So a declared
family whose E is Zariski-dense and null would SATISFY the goal (empty interior, drop on a dense open set) while
the device DOES NOT APPLY to it. Whether such a family exists is the question, and it is the only way the
campaign's main route can silently miss a case. The run states this contrast itself and names it as the reason
(c) must be declared per family.

DELIVERABLES:
(1) Exhibit a declared family whose exceptional set E is ZARISKI-DENSE and Lebesgue-NULL in its parameter
    space -- which would show the device theorem's hypothesis is not merely non-necessary but can miss a family
    that satisfies the goal -- or prove on a declared class that no semialgebraic E of this kind arises.
(2) If such a family exists, say what supplies the goal there in place of the device (the empty-interior or
    dense-open property proved by another route), since the goal rather than the device is what (RH) needs.
(3) MANDATORY CONTROLS (reproduce): the corner family's failure of the CONCLUSION (the all-equal corner, exact
    (u,u) vs (w,w) witness, u.w = 0, displacement 2, at all 21 declared data); the field-only family's E empty
    with the exact identity Phi(t) = |h|^2/(1+t^2|xi|^2) and Phi''(0) = -2|h|^2|xi|^2 < 0; and the proper
    container Z = {s1 = s2} inside row (KA)'s 6125-data box holding 875 of 6125.

HONEST BOUNDARY: a declared family class; "no such family arises on this class, and here is why the structure
prevents it" is a COMPLETE answer and is the likely one -- do not manufacture a pathological family to have a
positive answer; a family given must be declared BEFORE its verdict; never report min_i rho_i <= 0 as a failure
of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze's likely and COMPLETE branch is delivered: NO semialgebraic exceptional set E is both Zariski-dense and Lebesgue-null, because a semialgebraic set is a finite union of cells each diffeomorphic to an open box, so its Zariski closure has dimension at most the largest cell's, at most N; Zariski-density therefore forces a full-dimensional cell, hence nonempty interior, hence non-nullity. Checked on a declared class of seven instances with the closure dimension computed exactly as N minus rank(J) at declared rational points: Zariski-density agrees with nonempty interior in every semialgebraic case (0 violations) and 0 semialgebraic instances are both dense and null, the only dense-and-null instance being the non-semialgebraic one. So inside the device's declared class hypothesis (c) is EQUIVALENT to the conclusion, and row (LR)'s strictness is real only OUTSIDE the class: the frontier is semialgebraicity exactly, and a family the device misses is one whose conditions are not polynomial. No pathological family was manufactured. The three controls reproduce: the corner family 21/21 with the (u,u) vs (w,w) witness (u.w = 0, displacement 2); the field-only E empty via the exact identity Phi(t) = |h|^2/(1+t^2|xi|^2) with Phi''(0) = -2|h|^2|xi|^2 < 0; and Z = {s1 = s2} holding 875 of row (KA)'s 6125 data
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/ZDN.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the one way the campaign main route to (RH) could silently miss a family is closed structurally: no SEMIALGEBRAIC E can be both Zariski-dense and null, so inside the device's declared class its properness hypothesis is equivalent to the conclusion, the strictness row (LR) found is real only outside the class, and the frontier is semialgebraicity exactly
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
