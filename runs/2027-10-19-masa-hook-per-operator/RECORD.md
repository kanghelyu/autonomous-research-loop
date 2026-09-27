# Run 2027-10-19-masa-hook-per-operator

| | |
|---|---|
| opened | 2026-09-25T22:45:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-hook-per-operator-identity` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T23:38:35+08:00 |

## The question, verbatim

> FROZEN QUESTION — hook-per-operator-identity
id: 2027-10-19-masa-hook-per-operator
Lane: symbolic, with a kernel escalation on the per-operator identity.
Frozen 2026-09-25 22:4x CST by the orchestrator. This is criterion item (4) of
`2027-10-17-masa-class-forcing`, which closed `PARTIAL` with it **unproduced**: that run reproduced only the
**scalar** form of `prop:notachoice` on four rational `4x4` data, not a per-operator identity on a declared
channel family.
Scope: symbolic on declared channel families.
Moves: **the surviving leg of `ULTIMATE-GOAL-2026-09-25.md`** -- the half the literature audit did NOT find
pre-empted.

WHY, and why this leg matters more than the others. Of the goal's two halves, "selection is operational" is
pre-empted by Zanardi--Lidar--Lloyd (PRL **92**, 060402 (2004), Prop 1) and the parenthetical "two admissible
functionals disagree" is empty (the project licenses exactly one criterion: `def:phi` stipulates `Phi_V`, and
`prop:notachoice` is a definition plus an identification). **Theorem B is not pre-empted**: ZLL's operational
objects are *controllable observables*; it has no Kraus/channel form, no criterion optimisation and no
coincidence statement -- its Example 2 mentions the error algebra only as an instance of the accessible
algebra. So this is the part of the programme with an uncontested claim, and it is the part whose criterion
item is still missing.

DELIVERABLES:
(1) A **DECLARED CHANNEL FAMILY**, stated exactly before anything is computed: the channel(s), their Kraus
    decompositions, the reading `V -> E_V` that connects the interaction data to the channel, and the
    certified class over which the verdict is counted. The reading must be declared, not chosen after the
    result.
(2) THE PER-OPERATOR IDENTITY, **per Kraus operator and not in scalar form**: for the selected product MASA
    `C(V)` and every Kraus operator `E_k`, the noiseless test is
        `Phi_{E_k}(C(V)) = Tr(E_k^2)`,
    and it must be exhibited as an identity at each `k` (with `C' = C` for a MASA, so `C subset {E_k}'`
    exactly when `E_k in C`). A scalar aggregate, or an identity asserted only for one `k`, does not
    discharge this.
(3) THE EXACT FAILURE WITNESS: at least one declared member where the identity **fails** per operator, with
    the deciding `k`, the exact value of either side, and the basis on which `C(V)` was selected -- so the
    reader can see that the failure is not an artefact of the selection rule.
(4) THE VERDICT MAP on the declared certified class, with counts produced by the run's own script, and the
    third value (`UNDEFINED`) resting on **exhibited** maximisers rather than on a failed computation.
(5) KERNEL ESCALATION. Lean 4.35.0-rc2 + a built Mathlib are on this host and `lake env lean` compiles
    `import Mathlib` with exit 0 (measured). Put the **per-operator identity itself** at kernel strength on a
    declared finite channel family if it is a finite arithmetic statement, and report which part is not
    raisable and why. Do not substitute the scalar form.

MANDATORY CONTROLS:
(a) the collective-dephasing channel: the identity **passes** on the all-`z` basis and **fails** on the
    all-`x` basis, with both computed exactly;
(b) the two independent routes -- the linear per-operator test, and the definition-level test that
    `V_int` is diagonal in the selected basis -- must **agree at every member** of the declared class, with
    the disagreement count printed;
(c) at least one **teeth** test: a nearby false statement on which the same test must fail, constructed
    **exactly** (not sampled) -- and its non-firing sibling, printed, so that the check is shown to move in
    both directions;
(d) reproduce `prop:notachoice`'s scalar identity, so that the relation to the previous run's C6 is legible.

HONEST BOUNDARY: a declared family, a declared reading, a declared certified class -- **not** "any noise" and
not general `V`. A YES to the noiseless question is not evidence for a YES to the correctable question (the
gap is non-empty and was already counted); do not blur the two. This run does not touch `(RH)`, does not
widen beyond the declared dimension, and does not edit the note. It does not claim that the selected MASA is
the correctable one -- that is a separate, nested question with its own boundary.

CRITERION-ORDER RULE, in force for this run. The run's criterion must NOT embed any count, so that the
ordering guard's blind spot (registered as `2027-10-02 / ISSUE-4`) cannot be exploited: state the criterion
as a property to be exhibited, and let the counts be produced by the run's own script afterwards.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

Copied verbatim from `anchor.json` (sha16 `be1441a11b08f65f`), written at SCOPE before any claim existed.

- **Evidence it demands:** `kernel`

**Sharpened (one sentence).** On a declared channel family with a declared reading V -> E_V, exhibit the noiseless test as a per-Kraus-operator identity Phi_{E_k}(C(V)) = Tr(E_k^2) at EACH k (not a scalar aggregate), give an exact per-operator failure witness with its deciding k and the selection basis, count the three-valued verdict map on the declared certified class, and raise the PER-OPERATOR IDENTITY ITSELF to kernel strength; if it is not raisable, that is the reported result and the run then has no increment over row (MV).

**Operational criterion.** MUST BE EXHIBITED. (1) A declared channel family stated before anything is computed: the channels, their Kraus decompositions, the reading V -> E_V, and the certified class over which the verdict is counted; the reading must be declared and hashed BEFORE any computation and must not be chosen after the answer. (2) The per-operator identity, per Kraus operator and NOT in scalar form: for the selected product MASA C(V) and EVERY Kraus operator E_k, Phi_{E_k}(C(V)) = Tr(E_k^2), exhibited at each k, with the number of k reported; a scalar aggregate or an identity for one k does not discharge this. (3) An exact failure witness: at least one declared member where the identity fails per operator, with the deciding k, the exact value of either side, and the basis on which C(V) was selected -- so the failure is shown not to be an artefact of the selection rule. (4) The three-valued verdict map on the declared certified class, with counts produced by the run own script, and UNDEFINED resting on EXHIBITED maximisers rather than on a failed computation. (5) KERNEL ESCALATION OF THE PER-OPERATOR IDENTITY ITSELF on a declared finite channel family, with the file and theorem named; the scalar form may not be substituted. This run is anchored at criterion_scope KERNEL: the engine refuses a discharge that does not reach kernel strength, so if the Lean channels report SKIP the run cannot be marked discharged and must be reported as PARTIAL with no increment over row (MV). CONTROLS: (a) the collective-dephasing channel, where the identity PASSES on the all-z basis and FAILS on the all-x basis, both computed exactly; (b) the two independent routes -- the linear per-operator test and the definition-level test that V_int is diagonal in the selected basis -- agree at EVERY member of the declared class, with the disagreement count printed; (c) at least one teeth test, the failing configuration constructed EXACTLY rather than sampled, and its non-firing sibling printed so that the check is shown to move in both directions; (d) reproduce the scalar form of prop:notachoice so the relation to 2027-10-17 C6 is legible. S1 non-triviality, load-bearing: the nearest INTERNAL prior is rows (MV)/(MW), which ALREADY contain the same identity Phi_{V_int}(C(V)) = Tr(V_int^2), the per-Kraus collective-dephasing PASS on all-z and FAIL on all-x, and the three-valued verdict map (axis box 1458 -> 878/444/136; Ising chain 288 -> 132/156/0 and 140/148/0), all at symbolic strength with all three Lean channels SKIP; the nearest EXTERNAL prior is ZLL PRL 92 060402, which has no Kraus or channel form. The gap is therefore the KERNEL-GRADE per-operator identity plus explicit both-direction teeth: a yes at kernel upgrades (MV), whereas a yes at symbolic only is a re-derivation of (MV) and is repetition. S2 depth: the mechanism -- a MASA is noiseless iff every Kraus operator lies in it iff the per-operator equality holds, a linearity reducing a search to an identity -- is real and ZLL lacks it, but it is already established at symbolic in (MV); the only new depth is the kernel formalisation. S3 completeness: quantifier over a declared channel family, a declared reading and a declared certified class; grade is a theorem at kernel if landed, and a symbolic re-derivation if not. S4 consequence: at kernel, the letter surviving leg carries a machine-checked identity uncontested in the literature; at symbolic only, there is no change over (MV). FAILURE MODES: (1) a scalar aggregate passed off as per-operator -- caught by requiring each k; (2) Lean SKIPs yet the run reports a kernel upgrade -- caught by the channel verdicts against criterion_scope, and a SKIP is not a pass; (3) the reading V -> E_V chosen after the answer -- caught by declaring and hashing it before any computation; (4) the failure witness being an artefact of the selection rule -- caught by naming the selection basis; (5) teeth that cannot fire -- caught by printing the non-firing sibling. KILL CRITERION, enforced structurally by the kernel scope: if the per-operator identity is not raised to kernel, this run has no increment over row (MV) and must be reported as such, as PARTIAL. CRITERION-ORDER RULE v2: (R3) the criterion embeds no count; (R1) the criterion must contain at least one checkable prediction absent from the T0 reconnaissance artefact review/ATTACK-CLASS-FORCING.md, sha256 5348d2b8cc8d06c8d196e0a58ebb70f9ace1e0d942256eca36e7cad792d5687a -- here that prediction is a per-operator KERNEL identity, which the attack contains no computation for; the run must emit at PAPER the list of criterion predictions absent from T0; (R2) the REFUTING shape for (5) is that the per-operator identity is not expressible as a kernel-checkable statement over the declared finite family, or the Lean channels report SKIP; (R4) the criterion author is not the reconnaissance author and the T0 log is hashed. Honest limit: no textual rule fully closes ISSUE-4; R1+R2+R4 is the enforceable maximum. A YES to the noiseless question is not evidence for a YES to the correctable question: the gap is non-empty and already counted, and the two must not be blurred. It does not touch (RH), does not widen beyond the declared dimension, and does not edit the note. The criterion must NOT be relaxed after the freeze.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all gates met; the anchored criterion (kernel) is discharged by C5 (kernel, lean/PerOperator.lean per_operator_identity_declared_family) for the clause that demands kernel and by C1-C4 for the exhibition clauses; battery verified=5 failed=0 open=0
- the criterion discharged by: C1,C2,C3,C4,C5 (C5 kernel; C1 symbolic; C2,C3,C4 exact-rational)
- gates and the evidence cited for each: G0 review/SCOPE.md+review/READING.md+anchor.json; G1 review/LIT.md; G2 claims.jsonl; G3 artifacts/out/PEROP_TABLE.json; G4 ar verify verified=5 failed=0 open=0; G5 review/ATTACK-B3B4.md+review/REVIEW.md; G6 paper/paper.html+review/POSITIONING-RECHECK.md; G7 discharged by C1,C2,C3,C4,C5

## Caveats carried with the terminal state `SOLVED`

The terminal is `SOLVED` and stays so. These three caveats travel with it -- they are part of
the outcome, not a qualification added afterwards. They were adopted by the orchestrator at
acceptance and are reproduced in the conclusion table
(`assessments/UG-HOOK-PER-OPERATOR-2026-09-25.md`).

1. **The kernel escalation covers the DECLARED family, not the census family.** `machine-verified`
   covers the per-operator identity on **that declared finite family** -- the z-dephasing and
   x-dephasing channels (4 rank-1 Kraus each) plus the collective-dephasing channel (3 Kraus),
   `lean/PerOperator.lean`, `per_operator_identity_declared_family`. The census's Box I/II
   **spectral-projection** family (2 rank-2 Kraus per member) was **not** kernel-checked. A reader
   must not conclude that the whole census was checked by a proof assistant. (Recorded as ISSUE-4.)

2. **C2-C4 are "finite content recorded as `symbolic`".** The strength grading is: **kernel 1 (C5);
   finite-content-recorded-as-`symbolic` 3 (C2, C3, C4); `symbolic` 1 (C1)**. The `symbolic` label on
   C2-C4 is earned by each claim's small algebraic `sympy` sidecar, **not** by the count/witness
   content itself, which is exact-rational (finite). No battery channel recomputed C2's counts
   (`independent_recompute` skipped for want of declared params/columns). (Recorded as ISSUE-3.)

3. **Lean coverage is 1/5, and the formalised theorem is the headline object.** `lean/PerOperator.lean`
   -> `per_operator_identity_declared_family` (sha16 `3d59ccdff34628f2`) is the per-operator identity
   **itself**. NOT formalised: the census counts (C2), the exact witness values (C3), the scalar
   reproduction (C4). Therefore **"machine-verified" does not mean the whole deliverable was checked
   by a proof assistant** -- only the per-operator identity, on the declared finite family, reached kernel.

Boundary, unchanged: **YES-noiseless != YES-correctable.** The run answers the noiseless question
only; it does not claim the selected MASA is the correctable one. The gap is non-empty and already
counted.

## What the run established

On a declared two-qubit channel family (nine product MASAs over {x,y,z}; reading V -> E_V = the spectral dephasing of the coupling part V_int), the PER-OPERATOR noiseless identity Phi_{E_k}(C(V)) = Tr(E_k^2) is exhibited at EACH Kraus operator and not as a scalar aggregate; the three-valued verdict map is 878 YES / 444 NO / 136 UNDEFINED on the 1458-member axis box (reproducing the prior rows (MV)/(MW) exactly) and 116 / 172 / 0 on the 288-member two-site Ising box, with UNDEFINED resting on 24 exhibited maximiser sets; an exact per-operator failure witness is given at Box I (J,h)=(1,1), selected C=(x,x), deciding k=P_+ and P_-, Phi=1 against Tr=2, difference -1, with the nine selection values printed; the four mandatory controls hold (collective dephasing passes at all-z and fails at all-x with the exact spectral values; the two routes agree at every member, 0 disagreements; three exact teeth move both ways; the scalar prop:notachoice identity is reproduced, 4=4). The per-operator identity ITSELF is raised to Lean kernel strength on a declared finite family in lean/PerOperator.lean, theorem per_operator_identity_declared_family (all three Lean channels PASS). NOT produced / NOT claimed: the arbitrary-channel statement (any dimension, any Kraus decomposition) is not raised; the kernel file's family (the single-MASA dephasing channels + the collective channel) is not Box I's two-Kraus spectral instance; and a YES to the noiseless question is not evidence for a YES to the correctable question.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; the four decisions a reader of the result needs, with the risk each carried:

1. **Reading.** `V -> E_V` = the spectral dephasing of the coupling part `V_int` (Kraus = the spectral projections of `V_int`). *Risk:* a declared modelling choice, not derived; another admissible reading could change the channel and the verdict map.
2. **Degenerate subfamily.** Box I's `J = 0` members (`V_int = 0`) are inside the class, with the dephasing taken as the identity channel (single Kraus `I`). *Risk:* those 16 members contribute 16 YES through a trivial channel; a reader expecting the distinct-eigenvalue clause to exclude them reads Box I's YES as 100 not 116.
3. **Kernel family.** The kernel escalation formalises the single-MASA dephasing channels plus the collective-dephasing channel. *Risk:* the kernel file does not formalise Box I's two-Kraus spectral instance; the two families must not be conflated.
4. **Prior Ising rows.** Treated as a different object (n=3/n=4 chains), not the two-site Box I. *Risk:* if the prior intended a chain, the two-site box is not comparable.
