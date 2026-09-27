# Run 2027-10-18-masa-f3-covariant

| | |
|---|---|
| opened | 2026-09-25T22:45:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-f3-covariant-replacement` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T23:10:11+08:00 |

## The question, verbatim

> FROZEN QUESTION — f3-covariant-replacement
id: 2027-10-18-masa-f3-covariant
Lane: symbolic, with a kernel escalation on the replacement's arithmetic.
Frozen 2026-09-25 22:4x CST by the orchestrator. This is the REPAIR PATH of `2027-10-17-masa-class-forcing`,
which closed `PARTIAL` because its criterion is a conjunction and its item (1a) was not produced -- and could
not be, on the current text.
Scope: structural with exact arithmetic on declared boxes.
Moves: **item (1) of `ULTIMATE-GOAL-2026-09-25.md` §4** and the precondition of the theorem.

WHY. `2027-10-17-masa-class-forcing` settled `(i)` on the freeze's own three-way edge: `F3` read literally
**excludes every `p /= 2`**, because on the theorem's own datum `J = 3, h = 2` one has
`Tr(V^2) = 68` while `Phi^5(C_x) = 2048` (already `128` at `p = 3`), so `F3`'s inequality fails with
residuals `+60` and `+1980`. The obstruction is structural and was named by the attack: `Phi^p / Tr(V^2)`
scales as `lambda^{p-2}`, so `F3`'s inequality is **not scale-invariant for any `p /= 2`**. Two of the axiom
table's tags are therefore unsupported: `F1`'s FORCED tag (its stated reason does not imply its content --
witness `Psi_pair = sum_{s<t} |d_s||d_t|`, which is excluded by `F3`, not by `F1`) and `F3`'s FORCED tag
(it cannot hold for the members `F4` admits).

But the failure is a failure of **one axiom's formulation**, not yet a proof that no formulation works. This
run asks the only question that decides whether item (1) is recoverable.

DELIVERABLES:
(1) A **SCALE-COVARIANT REPLACEMENT** for `F3`, stated as an axiom with the same role (it must identify the
    calibrating member and it must permit the `p`-family). Three requirements, none optional:
    (a) it is **scale-covariant**: invariant under `V -> lambda V` for every lambda > 0, at every `p`;
    (b) at `p = 2` it **reduces exactly** to the identification `Phi_V(C) <= Tr(V^2)` with equality iff
        `V in C` -- i.e. it must not weaken the calibrating member;
    (c) under it the `p`-family's membership is **re-derived**, not asserted: give the derivation and its
        exact verification on a declared box that **contains the point where the old `F3` failed**
        (`C_x` at `J = 3, h = 2`, `p = 5`).
    A replacement that satisfies only two of the three is a finding, not a repair -- say which one it fails.
(2) THE REPAIRED AXIOM TABLE, one version per reading of the old `F3`, with a tag for every axiom:
    - reading `(i)` (old `F3` literal) -- then `F` is the singleton `{t^2}` on the declared box and
      "class-internal non-uniqueness" is void. State that consequence explicitly.
    - reading `(iii)` (the equality clause is a *reading* of `prop:notachoice`, not a requirement) -- then
      **`F3`'s tag must change from FORCED to CHOSEN or READING** and `F` is a reading. Write it; do not
      soften it.
    In both readings, `F1`'s tag must be re-assigned (it is UNSUPPORTED as written, witness `Psi_pair`) and
    `F4`'s tag must remain CHOSEN.
(3) THE DECIDING VERDICT, stated as one sentence with the quantifiers written out: under the repaired axiom
    set, does the class contain **two members that are not positive multiples of each other on the declared
    datum** (so the theorem's precondition holds), or does every repair either collapse the class or become
    a reading? Either answer is an acceptable outcome; asserting "the class is repaired" without naming which
    is not.
(4) KERNEL ESCALATION. This host has Lean 4.35.0-rc2 and a built Mathlib and `lake env lean` compiles
    `import Mathlib` with exit 0 (measured). Put the replacement's arithmetic consequence at kernel strength
    exactly as the previous run did for `F3` (`lean/F3Edge.lean -> literal_F3_box_forces_exp_two`,
    `lean/MUWitness.lean -> mu_witness_separation`), and report which part is **not** raisable and why.

MANDATORY CONTROLS:
(a) reproduce the failure the repair removes: on `J = 3, h = 2`, `Tr(V^2) = 68`, `Phi^2(C_x) = 32`,
    `Phi^3(C_x) = 128`, `Phi^5(C_x) = 2048`, `Phi^2(C_z) = 36`, `Phi^5(C_z) = 972`;
(b) reproduce the `(MU)` separation `R_2 = 9/8` (max at `C_z`) and `R_5 = 243/512` (max at `C_x`);
(c) reproduce the axis-box equality clause failure `4*2^p - 16 = -8, 0, +16, +48, +112` at `p = 1..5`;
(d) exhibit at least one natural functional **outside** the repaired class, with the axiom it violates --
    and it must not be one of `E1--E4` (priced by `2027-09-30-masa-functional-class`) nor `Psi_pair`
    (priced by `2027-10-17`).

HONEST BOUNDARY: a formulation of one axiom, a re-derivation, and declared boxes. It does NOT say that no
selection principle exists -- the goal's own §5 forbids that wording. It does not derive `F3` from a
programme requirement (the previous run's A6 shows there is no such requirement in the current text), so a
successful repair recovers the class as a **declared** object and not as a consequence of the programme. It
does not touch `(RH)`, does not widen beyond the declared dimension, and does not edit the note.
`min_i rho_i <= 0` is never reported as a failure of the drop. Three Lean channels report `SKIP` unless a
part is genuinely raised to kernel scope, and a `SKIP` is never a pass.

CRITERION-ORDER RULE, in force for this run. The run's criterion must NOT embed any count, so that the
ordering guard's blind spot (registered as `2027-10-02 / ISSUE-4`) cannot be exploited: state the criterion
as a property to be exhibited, and let the counts be produced by the run's own script afterwards.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the anchored criterion is a conjunction; its clauses (1)(3)(4) and the four controls are carried by verified claims (C2/C4 symbolic, C3 kernel, C1 symbolic), but clause (2) (the repaired axiom table) is a structural judgement carried only by a context claim (C5), so no verified claim carries the criterion; G7 is unmet and no ar anchor --met was recorded
- the criterion discharged by: (nothing recorded) -- clause (2) has no battery channel, so the criterion is NOT fully discharged. Had C1,C2,C3,C4 been cited at ar anchor --met, G7 would have closed and the terminal would read SOLVED while clause (2) was carried by no verified claim.
- gates and the evidence cited for each: G0 review/SCOPE.md+READING.md+anchor.json; G1 review/LITERATURE.md; G2 review/HYPOTHESIS.md+workstreams; G3 artifacts/out+F3Covariant.lean+review/EXECUTE.md; G4 ar verify: verified=4 failed=0 open=0; G5 review/ATTACK-B1B2.md+review/REVIEW.md; G6 paper/REPORT.md+paper.html+paper.tex; G7 UNMET

## What the run established

A scale-covariant replacement for the broken calibration F3 exists and meets all three freeze requirements: R_p bounds the p-th diagonal mass by the p-th power of the Schatten p-norm, is p-homogeneous (invariant under V -> sV at every p), reduces exactly at p = 2 to Phi(V,C) <= Tr(V^2) with equality iff V in C, and admits the p-family by a re-derivation (Schur majorization + Karamata) verified exactly at the old failure point (C_x, J = 3, h = 2, p = 5: 2048 <= 6736). The deciding verdict is YES: the repaired class contains t^2 and t^5, not positive multiples of one another on the declared datum (c = t^-3 gives 1/8, 1/27, 1/64). The replacement's arithmetic is at kernel scope (lean/F3Covariant.lean, f3_covariant_replacement_arithmetic, lean_kernel = PASS). The class is recovered as a DECLARED object, not as a consequence of the programme: the replacement is a classical theorem, and goal item (1) stays FAILED. What was NOT produced: a discharge of the whole criterion -- clause (2), the repaired axiom table, is a structural judgement with no battery channel and is carried only by a context claim.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
