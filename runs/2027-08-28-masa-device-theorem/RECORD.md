# Run 2027-08-28-masa-device-theorem

| | |
|---|---|
| opened | 2026-09-25T12:32:18+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-device-as-theorem` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:35:57+08:00 |

## The question, verbatim

> FROZEN QUESTION — assembly-device-as-theorem
id: 2027-08-28-masa-device-theorem
Lane: symbolic (frozen 2026-09-25 12:44 local, 15H WAVE 21 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: the NAMED OBSTRUCTION of runs 2027-08-20-masa-rh-exceptional (LG), 2027-08-23-masa-drop-replacement (LI) and 2027-08-27-masa-properness-one-bond (LK) -- not a landed row's residue.

Moves distance row: 1 (the drop half and, through it, the ONLY unproved input of thm:generic). Expected delta
+5 to +10, because the four per-family instances are already proved and what is missing is the single statement
they are instances OF -- CAMPAIGN-15H.md section 10 asks for exactly this: a route to (RH) that does NOT need
coefficient-space genericity.

WHY: three landed runs of this window have assembled the pieces and none has stated the theorem.
  (LG) 2027-08-20-masa-rh-exceptional: the landed per-family density verdicts share ONE DEVICE -- "name a
       PROPER algebraic Z containing the degeneracy, and conclude the complement is dense" -- under exactly
       THREE hypotheses (declared semialgebraic family; maximiser and non-degeneracy conditions polynomial in
       (V,n) by Tarski-Seidenberg; Z proper), and it named the ONE unshared step: proving Z proper.
  (LB) 2027-08-23-masa-drop-replacement: the corrected drop statement is a CHANGE OF QUANTIFIER, not a
       weakened inequality -- c*(x) > 0 IFF the second variation at x is negative definite -- so (DROP-R)
       (the drop-failure set is a proper algebraic subvariety per declared family) IS (RH)'s non-degeneracy
       half. It is proved in one family and open in general.
  (LK) 2027-08-27-masa-properness-one-bond: the family that could not supply properness now CAN, by a finite
       union of LINEAR equalities (54 distinct non-zero forms on R^10), and it names the organising rule: the
       properness step is CHEAP exactly when the family's maximiser structure is EXPLICIT, and EXPENSIVE
       exactly when the maximisers must first be identified COMBINATORIALLY -- which is why the graph family
       spends 351 certificates.
So the device now holds across FOUR families, and what has never been done is to state it ONCE as a theorem
with properness as a HYPOTHESIS, rather than four times as an argument.

DELIVERABLES:
(1) State the device as a single theorem: its hypotheses exactly, and its conclusion -- that the drop holds on a
    dense open set, equivalently the maximiser set is finite and non-degenerate off a proper subvariety.
(2) Prove it, or exhibit the exact declared family satisfying every hypothesis where the conclusion FAILS. A
    failure is a first-class outcome here and must carry the family, the datum and the counts.
(3) For each of the four landed families, say WHICH hypothesis it satisfies and which it spends work to verify,
    using (LK)'s cheap-vs-expensive rule as the organising observation -- and say whether that rule is a
    theorem or a heuristic.
(4) MANDATORY CONTROLS (reproduce, do not re-derive): (LG)'s three hypotheses and its E = 41472/186624 = 2/9
    with zero finite members carrying a vanishing Hessian entry; (LB)'s f1/f2 locus of codimension 1 with no
    declared datum on it; (LK)'s 54 distinct non-zero linear forms; and the field-only family's E = EMPTY with
    second variation identically -2 sum_i ||h_i||^2 |xi_i|^2 < 0.

HONEST BOUNDARY: a declared class of families; state the scope the claims actually reach and do not declare
kernel unless every claim is carried there; "the theorem holds with properness as a hypothesis, and here is a
family that satisfies the hypotheses but violates the conclusion" is a COMPLETE and valuable answer; do NOT
identify Z with the exceptional set E; never report min_i rho_i <= 0 as a failure of the drop; thm:generic
stays conditional on (RH); do not write thm:generic unconditional.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope. THE DEVICE IS STATED ONCE as a single statement: HYPOTHESES (a) F is a declared semialgebraic family of V; (b) the maximiser conditions and the non-degeneracy condition are polynomial in (V,n); (c) some algebraic Z contained in F satisfies E contained in Z with Z PROPER, where E is the set of V whose maximiser set is infinite or has a degenerate member. CONCLUSION: E has empty interior -- the drop conjunct holds on a dense open subset of F and every V outside Z has a finite maximiser set all of whose members are non-degenerate. PROOF (elementary, and the run says the content is in (c)): (b) makes E semialgebraic by Tarski-Seidenberg and closed; E inside a proper algebraic Z gives E empty interior, and a subset of a set of empty interior has empty interior; a closed set of empty interior has dense complement. PROPERNESS CANNOT BE DROPPED: the ALL-EQUAL CORNER family (row (IS)) satisfies (a) and (b) and VIOLATES the conclusion -- on M = sI the pair term s^2 (n1.n2)^2 has the 2-dimensional maximiser set {n1 = +- n2} for EVERY datum, so E is the WHOLE family, no proper Z exists, and there is no dense open good set; the exact zero-ratio witness is (u,u) against (w,w) with u = (1,1,0)/sqrt2, w = (1,-1,0)/sqrt2, u.w = 0, displacement 2, at all 21 declared data. Hence (c) is INDEPENDENT of (a) and (b) and the statement is not vacuous. THE FOUR FAMILIES ACCOUNTED: field-only (c costs NOTHING, the margin -2||h_i||^2 is the witness), one-bond axis-aligned (54 linear forms), third family SVD (the explicit hyperplane s1 = s2) are CHEAP; the graph family (351 pair certificates plus an 864-data census) is EXPENSIVE -- and the organising rule is declared a HEURISTIC supported by four instances, NOT a general result. Controls reproduced: (LG) box 186624 with E = 41472 = 2/9 and zero finite members carrying a vanishing Hessian entry; (LB) f1/f2 locus of codimension 1 with no declared datum on it; (LK) 54 distinct non-zero linear forms; the field-only second variation -2 sum_i ||h_i||^2 |xi_i|^2 < 0. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/ADT.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The density device is one statement: semialgebraic family plus polynomial conditions plus a proper algebraic container imply the exceptional set has empty interior; the all-equal corner shows the properness hypothesis is necessary and independent of the other two, and the cheap-versus-expensive rule is a heuristic
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
