# Run 2027-08-27-masa-properness-one-bond

| | |
|---|---|
| opened | 2026-09-25T12:23:26+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-properness-proof-one-bond-box` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:27:08+08:00 |

## The question, verbatim

> FROZEN QUESTION — properness-proof-one-bond-box
id: 2027-08-27-masa-properness-one-bond
Lane: symbolic (frozen 2026-09-25 12:28 local, 15H WAVE 21 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: the NAMED OBSTRUCTION of run 2027-08-20-masa-rh-exceptional (note row (LG)) -- not a landed row's residue.

Moves distance row: 1 (the drop half and, through it, the ONLY unproved input of thm:generic). Expected delta
+4 to +8, because this is a NAMED OBSTRUCTION of an aimed run rather than a new direction, and settling it
either closes the per-family properness step or produces a refutation of the device.

WHY: run 2027-08-20-masa-rh-exceptional (note row (LG)) answered the assembly question AFFIRMATIVELY but with an
exact seam. The landed per-family density verdicts share ONE DEVICE -- "name a PROPER algebraic Z containing the
degeneracy, and conclude the complement is dense" -- under exactly three hypotheses: a declared semialgebraic
family; maximiser and non-degeneracy conditions polynomial in (V,n), by Tarski-Seidenberg; and Z PROPER. What
they do NOT share is the step proving Z proper -- the graph family spends 351 pair certificates and an 864-data
census, the third family exhibits the degeneracy as the hyperplane s1 = s2 in SVD form, and the
failure-set-measure line computes an algebraic measure of degree 4. The run names the exact obstruction and the
family that fails to supply it: the ONE-BOND AXIS-ALIGNED box, where no chain for pair certificates and no SVD
normal form exist. That named step is this question. It is NOT a residue: it is the unshared hypothesis of an
aimed result, and it is the one place where (RH)'s non-degeneracy half is currently blocked.

DELIVERABLES:
(1) Prove Z PROPER for the one-bond axis-aligned family -- or exhibit an exact point of Z that is a limit of
    non-degenerate points, which refutes properness and is a first-class outcome.
(2) State the per-family device that plays the role of pair certificates / SVD normal form there, exactly, or
    prove that no such device can exist for that family and say what that implies for the shared statement.
(3) MANDATORY CONTROLS (reproduce, do not re-derive): the 186624-member one-bond box with E = 41472 = 2/9
    exactly, ALL of them adjacent ties, and ZERO finite members with a vanishing Hessian entry; the field-only
    family's E = EMPTY with second variation identically -2 sum_i ||h_i||^2 |xi_i|^2 < 0; and the third family's
    degeneracy as the single hyperplane s1 = s2 in SVD form.

HONEST BOUNDARY: a declared family; "Z is not proper and here is the exact limit point" is a COMPLETE and
acceptable answer, and it must carry the point and the approximating sequence; do not identify Z with the
exceptional set E; a NEGATIVE result must carry its box and exact counts; never report min_i rho_i <= 0 as a
failure of the drop; thm:generic stays conditional on (RH); do not write thm:generic unconditional.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope and the NAMED OBSTRUCTION of run 2027-08-20 is CLOSED, not opened. In the one-bond axis-aligned family the parameters are the field Gram diagonals f_1, f_2, f_3 and the squared coupling c^2 (ten real coordinates); the two degeneracy conditions -- an ADJACENT TIE phi(b) = phi(b) and a VANISHING HESSIAN ENTRY rho_{i,alpha} = rho_{i,b_i} at a maximiser -- are EQUALITIES LINEAR in those ten parameters. (The inequality rho_{i,alpha} >= rho_{i,b_i} reduces to the EQUALITY by optimality: the strict case is excluded at a maximiser, and without that reduction the failure set would be an open half-space.) Enumerating the 3 bonds x 9 axis pairs and all 27 axis triples gives 54 DISTINCT NON-ZERO linear forms, so Z is contained in a finite union of PROPER hyperplanes of R^10: empty interior, codimension at least 1, Z PROPER. The refutation alternative does NOT arise: refuting properness would need Z to contain an OPEN set, and every form is non-zero. The device that plays the role of the graph family pair certificates and the third family SVD normal form is the FINITE UNION OF LINEAR EQUALITIES -- no certificate is needed because the vertex structure is explicit -- so the shared statement is now unbroken across the four families. Controls reproduced: the 186624-member box with E = 41472 = 2/9 exactly, all adjacent ties and zero finite members with a vanishing Hessian entry; the field-only family E = EMPTY with second variation -2 sum_i ||h_i||^2 |xi_i|^2 < 0; and the third family degeneracy as the single hyperplane s1 = s2 cited. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/POB.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

Z is PROPER for the one-bond axis-aligned family: the degeneracy conditions are 54 non-zero LINEAR forms in the ten parameters, so Z lies in a finite union of proper hyperplanes; the refutation alternative does not arise, and the device (finite linear equalities) closes the seam that run 2027-08-20 named so the shared density statement is unbroken across the four families
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
