# Run 2027-10-03-masa-lemma-514e

| | |
|---|---|
| opened | 2026-09-25T16:29:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-lemma-5-14e-repair` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T17:02:04+08:00 |

## The question, verbatim

> FROZEN QUESTION — lemma-5-14e-repair
id: 2027-10-03-masa-lemma-514e
Lane: symbolic (a kernel-grade Lean statement is welcome if the repaired step is formalisable; declare what
the claims actually reach, and a `SKIP` is not a pass).
Moves: **companion A's core claim, and it is a recorded PRECONDITION rather than an assignment.**
`assessments/PLAN-normal-article-2026-09-25.md` §7.1: "**§5.3 must not move into companion B until Lemma
5.14(e) is repaired.** A companion is a paper; moving a section with a known defective lemma into it exports
the defect into a second submission." Expected delta: it unblocks a companion whose §5.3 has been held back,
and it is cheap relative to what it protects.

WHY the first deliverable is IDENTIFICATION. The plan names the lemma by its **rendered** number, which is not
a literal in the source. Two disk facts, with the commands that produced them, so the run starts from the disk
and not from the plan's prose:

```sh
grep -nE '^\\(section|subsection)\{' note/masa-selection-first-example.tex | head -30
#   -> \section{Generic uniqueness}\label{sec:generic} at line 900 is the FIFTH numbered section
awk 'NR>900 && NR<1988 && /\\begin\{(lemma|proposition|theorem|corollary)\}/ {print NR": "$0}' \
    note/masa-selection-first-example.tex
#   -> TEN theorem-like environments in section 5: 1026, 1069, 1162, 1196, 1292, 1305, 1310, 1325, 1876, 1930
```
**Ten environments cannot produce a "5.14" under a per-section counter over theorem-like environments alone.**
So the counter scheme is itself part of the question: which environment types share the counter, and are
definitions, remarks and examples numbered in it? The campaign has already paid once for a wrong pointer (row
(KA)), and "the plan's numbering may be stale" is a legitimate outcome of this run rather than a failure.

DELIVERABLES:
(1) **Identify and MOVE the identification.** State the environment, its `\label{}`, the number the note
    actually renders for it (compile and read it, or count with the counter scheme stated), and its part (e)
    **verbatim**. If the plan's rendered number and the disk disagree, report both and say which the reader
    sees; if the identification lands on a different environment than the plan's author had in mind, record the
    disagreement as the result and do not resolve it silently in either direction.
(2) **Decide.** Is part (e) defective as the plan says? State the claim it makes, the step that fails, and —
    mandatory, per this campaign's rule — the **false verdict that step would have produced** had nobody looked.
(3) **Repair it**, with the corrected statement and a one-line check that the repair is not vacuous (an
    instance where the hypotheses hold and the conclusion is not automatic); **or**, if the repair needs an
    assumption the programme does not have, say so and **price the assumption with the axiom it costs**
    (the discipline WAVE 38's class derivation uses).
(4) **Re-check the dependents.** Name the statements that depend on the lemma — `§5.3` is the plan's candidate
    — and report whether either changes verdict after the repair.

MANDATORY CONTROLS:
(a) The label-to-number check on **at least two other** environments in section 5, so the numbering scheme is
    demonstrated rather than asserted.
(b) The defective step's failure is **exhibited, not asserted**: an explicit datum or algebraic substitution on
    which the hypotheses hold and the step's conclusion is false. If no such datum exists, that is a finding and
    is reported as one — the plan's "defective" claim would then be wrong rather than the lemma.

HONEST BOUNDARY: the target is the lemma the plan NAMES; identification is part of the answer, and a
disagreement with the plan is a result. This run does not edit a closed run's files and does not edit
`note/*.tex`; the repaired statement is reported to the orchestrator, who owns the note.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 of 3 claims verified at symbolic scope; the anchored criterion is discharged by them
- the criterion discharged by: A1, A2, A3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1,A2,A3 frozen; G3 artifacts/out/LEM514E_IDENT.json,LEM514E_DEFECT.json,LEM514E_REPAIR.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 A1,A2,A3; G7 ar anchor --met

## What the run established

The plan's Lemma 5.14(e) is the environment labelled lem:separating, rendered 5.14 by the shared eight-kind counter, and its naming of the second-order coefficients d_i = Phi_W(x_i) is FALSE: the coefficient of eps^2 in the branch value is Phi_W(x_i) - (1/2)<a_i,H_i^{-1}a_i>, exhibited exactly at the declared datum alpha=beta=2*lam*e_z, Gamma=2*diag(1,1,0), lam^2=1/2 (H=-I, det=1, discrepancy=(ap1^2+ap2^2+bp1^2+bp2^2)/4). The datum is not a full-hypothesis witness (its maximiser set contains the flat circle Phi_{V0}(n,n)=z^4-z^2+1 at n_z=0) and the pair level is therefore not exercised. The repair consumes no assumption; the properness of the corrected cell needs one extra hypothesis, named; the dependent thm:generic keeps its statement; and a second defect (step (a) cites compactness for the finiteness of the maximiser set) is recorded.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
