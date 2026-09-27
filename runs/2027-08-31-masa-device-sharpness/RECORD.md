# Run 2027-08-31-masa-device-sharpness

| | |
|---|---|
| opened | 2026-09-25T12:39:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-device-properness-hypothesis-sharpness` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:42:23+08:00 |

## The question, verbatim

> FROZEN QUESTION — device-properness-hypothesis-sharpness
id: 2027-08-31-masa-device-sharpness
Lane: symbolic (frozen 2026-09-25 13:20 local, 15H WAVE 22 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: the untested SUFFICIENCY and the declared HEURISTIC of run 2027-08-28-masa-device-theorem (note row (LP)) -- named gaps of an aimed result, not residues.

Moves distance row: 1 (the device IS the route to (RH) that CAMPAIGN-15H.md section 10 requires). Expected delta
+2 to +5.

WHY: run 2027-08-28-masa-device-theorem (note row (LP)) proved the shared density device as ONE theorem --
hypotheses (a) a declared semialgebraic family, (b) maximiser and non-degeneracy conditions polynomial in (V,n),
(c) a PROPER algebraic container Z for E; conclusion E has empty interior, so the drop holds on a dense open set
-- and it showed (c) is NECESSARY, because the all-equal corner family of row (IS) satisfies (a) and (b) and
VIOLATES the conclusion. What has NOT been tested is SUFFICIENCY. The theorem is now the campaign's main route,
so the first thing to do with a route is try to break it.

DELIVERABLES:
(1) Exhibit a declared family satisfying (a), (b) AND (c) where the drop nevertheless fails on a set of POSITIVE
    MEASURE -- which REFUTES the theorem -- or establish, on a declared box, that no such family exists. A
    refutation here is a first-class outcome, not a failure.
(2) For each of the four landed families, say which of (a), (b), (c) is VERIFIED by a landed run and which is
    only ASSERTED, so that the theorem's actual support is visible per family.
(3) MANDATORY CONTROLS (reproduce): (LP)'s four -- (LG)'s 186624 box with E = 2/9 and no vanishing Hessian
    entry, (LB)'s codimension-1 locus with no declared datum on it, (LK)'s 54 non-zero linear forms, and the
    field-only margin -2 sum_i ||h_i||^2 |xi_i|^2 < 0; and the corner family's violation of the conclusion with
    its exact (u,u) vs (w,w) witness at all 21 declared data.

HONEST BOUNDARY: a declared class of families; REFUTING the theorem is a complete and valuable answer and must
carry the family, the datum and the counts; do NOT identify Z with E; never report min_i rho_i <= 0 as a
failure of the drop; thm:generic stays conditional on (RH); do not write thm:generic unconditional.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact decides the refutation branch EMPTY with its reason (a proper algebraic Z has empty interior; a subset of an empty-interior set has empty interior; and E is the drop-failure set) and checks the chain instance on row (KA)'s 6125-data box (875 data on the proper algebraic Z = {s1 = s2}); records the sharpness finding that hypothesis (c) is STRICTLY STRONGER than the conclusion (a Zariski-dense null E has empty interior and no proper Z), so (c) is sufficient and not necessary; accounts for five families hypothesis by hypothesis; and reproduces three controls exactly (the 186624 box with E = 2/9 and 145152 finite; the field-only margin as the exact identity Phi(t) = |h|^2/(1+t^2|xi|^2) with E empty; the corner family violation with the (u,u) vs (w,w) witness, u.w = 0, displacement 2, at all 21 data) with two controls (LK 54 forms, LB locus) marked QUOTED
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/DPS.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the device theorem sufficiency is decided: no family with (a),(b),(c) can fail the drop on positive measure, the refutation branch is empty for a stated reason and checked on a declared instance, and (c) is shown STRICTLY STRONGER than the conclusion (a Zariski-dense null E satisfies the conclusion and admits no proper Z), so (c) is a genuine hypothesis and never a restatement of the goal
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
