# Run 2027-10-17-masa-class-forcing

| | |
|---|---|
| opened | 2026-09-25T21:51:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-class-forcing-audit` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T22:29:54+08:00 |

## The question, verbatim

> FROZEN QUESTION — class-forcing-audit
id: 2027-10-17-masa-class-forcing
Lane: symbolic, with a kernel escalation on the implication chain. Frozen 2026-09-25 22:0x CST by the
orchestrator, on the ground of `assessments/UG-LEAD-RECON-2026-09-25.md` §4--§6 and of
`assessments/UG-SCOPE-2026-09-25.md` §2--§6 (the criterion this run is anchored to, frozen before this
run existed). **Revision at 22:2x, before launch and therefore before anything was frozen**: the F3/F4
edge of deliverable (1)(b) is named below as an explicit attack target, because the reconnaissance
found it while reading the run's own axiom table and it is the edge that decides the theorem. Nothing
had been frozen at the time of the revision; no criterion was relaxed, and none may be.
Scope: structural. A verdict on an axiom table, not a computation. Its risk is the mirror of the risk
`functional-class-characterisation` named for itself: that the class is *read* and the reading is then
reported as a derivation.
Moves: **the letter** (the thesis sentence, part 7) and goal item (1). Expected delta: it converts
"the functional is forced onto us" from an assertion into either a derived statement or a reported
failure.

WHY, in the goal's own words. `assessments/ULTIMATE-GOAL-2026-09-25.md` §1 states the thesis as

    "The functional is forced onto us (it is an operational quantity, not a modelling choice), the
     algebra is not, and the criterion that does determine it is operational."

Against that, the closed run `ar-run-masa-functional-class-characterisation` (id
`2027-09-30-masa-functional-class`, terminal `SOLVED` at symbolic strength) records an axiom table whose
own tags are:

    F1 diagonal form  Phi_f(V,C) = sum_s f(|d_s|)      tag FORCED  -- forcing given as "the programme's
                                                                    own *reading* of the criterion"
    F2 equivariance under local unitaries               tag FORCED
    F3 calibration Phi(V,C) <= Tr(V^2), eq iff V in C   tag FORCED
    F4 the one-parameter family f_p(t) = t^p, f_2 = t^2 tag CHOSEN, priced
    F5 dimension-independence                           tag FORCED
    F6 maximiser-blindness                              tag FORCED

and whose own honest boundary reads

    "The class is **defined**, not derived from a converse; the axiom table is a **reading** of the
     programme's own wording, and the author must ratify it."

So the first clause of the thesis sentence -- *not a modelling choice* -- is exactly what the run's own
table does not establish. F4 is a choice by its own tag; F1 does the narrowing and is tagged FORCED on
the strength of a reading. The run's `Next hand` already names the question and stops short of it:
*"Whether the calibration axiom F3 can be derived rather than read -- i.e. whether 'maximised exactly
when the data lie in C' follows from basis-independence plus the diagonal form alone."*

DELIVERABLES:
(1) AN AXIOM AUDIT, one verdict per axiom F1--F6 in {FORCED, CHOSEN, UNDECIDED}, each carrying either a
    derivation chain or an exact witness. Two of them are load-bearing and must be answered explicitly:
    (a) **F1's stated reason is not sufficient for F1.** The reason given for F1 is that the functional
        sees `V` only through the `|d_s|`. A symmetric functional of the diagonal multiset that is not of
        the form `sum_s f(|d_s|)` -- the first family to try is `sum_{s<t} g(|d_s|, |d_t|)` -- satisfies
        that reason and lies outside the class. Either exhibit such a functional and say what that does
        to F1's tag, or prove that no such functional satisfies F1's stated reason together with
        F2/F3/F5/F6. An axiom tagged FORCED whose stated forcing reason admits members outside the class
        is an axiom doing no work, and the freeze of `functional-class-characterisation` said so:
        "an axiom with no witness is an axiom that is doing no work".
    (b) **F4 is the only tagged CHOSEN axiom, and it is the axiom non-uniqueness needs.** Decide whether
        the one-parameter family is forced by the programme (in which case derive it, and say from what)
        or is a modelling choice (in which case state the exact axiom that would have to change for the
        disagreement to disappear, which is what the goal file demands the deliverable be written so it
        can be rejected).
(2) THE WIDENED-CLASS TEST, stated with the logic of the quantifier made explicit. Non-uniqueness is
    existential in the class: `exists f /= g in F, argmax_f(V) /= argmax_g(V)`. Widening `F` cannot
    remove an existing witness, so widening is expected to *preserve* the row (MU) witness rather than
    destroy it. Prove or refute that expectation on a declared class: either exhibit the same separating
    invariant inside the widest class you can justify, or exhibit an exact step at which the widening
    loses it. If the expectation is correct, say plainly that the ad-hoc-narrowing risk does not threaten
    the theorem and does threaten the thesis sentence -- and that these are two different statements.
(2b) THE F3/F4 EDGE, named as an attack target and not as a finding. `F3` is tagged FORCED and reads
    "`Phi(V,C) <= Tr(V^2)` **with equality iff `V in C`**". At a `V in C` the two sides are
    `sum_s f(|d_s|)` and `sum_s d_s^2`. Read literally, the equality clause therefore requires
    `f(t) = t^2` on every `|d_s|` attained in the declared box -- which is in **tension with F4**, whose
    tag is CHOSEN and whose content is the one-parameter family `f_p(t) = t^p` for `p >= 1`, and with the
    membership claim that the `p`-family lies **in** `F` for `p >= 1`. Note that the closed run's own
    control `C2` checks the identity only at the `p = 2` member. Settle this edge exactly, and settle it
    on a declared box rather than in prose: either
      (i) `F3` as written excludes every `p /= 2` member, in which case the axiom table is **not
          simultaneously satisfiable by the two members the theorem uses**, the membership exhibit and
          the theorem's precondition both need restating, and that restatement is the deliverable; or
      (ii) `F3` as written admits `p /= 2` on the declared box, in which case exhibit the box and the
          exact reason the equality clause does not bite there, and say what that does to a claim whose
          quantifier is read off the paper rather than off the box; or
      (iii) `F3`'s equality clause is a *reading* of `prop:notachoice` and not a requirement.
    Any of the three is an acceptable outcome. Asserting "F3 holds" without naming which of the three you
    returned is not. This edge is offered as a hypothesis to be destroyed, not as the run's conclusion.
(3) THE NEGATIVE DIRECTION, which is the only one that can fail the goal in the direction that matters.
    Search for a hidden constraint that forces a canonical member: is there a further requirement --
    calibration F3 together with equivariance F2, together with the demand that the maximiser be a
    product MASA rather than merely a basis -- that forces `f = t^2` uniquely, or forces the maximiser
    set to be a singleton? Report either an exact uniqueness result on a declared box (which would be
    the *larger* paper, and the goal file says so) or an exact reason none exists there. Do not answer
    this by exhibiting the t^2/t^5 disagreement: that refutes uniqueness of the *member*, not the
    existence of a *hidden constraint*, and the two must not be conflated.
(4) KERNEL ESCALATION, stated as a decision rather than a hope. This host has Lean 4.35.0-rc2 and a
    built Mathlib, and `lake env lean` compiles `import Mathlib` with exit 0 (measured; see the recon
    file §0). So for each part of (1)--(3) the run must say whether it is raisable to kernel strength,
    and raise at least the F3 calibration implication chain if that chain is a finite statement about
    the axiom set. If a part is not raisable, name the exact obstruction rather than declaring
    `symbolic` by convenience.

MANDATORY CONTROLS:
(a) reproduce `prop:notachoice`, the identity `tau_s^{-1}(V,C)^2 = Tr(V^2) - Phi_V(C)`;
(b) reproduce the `p`-norm corner ratio `2^{(p-1)/p}` and the threshold
    `p* = 3.76897425990998...` on the declared box;
(c) reproduce the row (MU) witness exactly: `R_p = 2 (J/(2h))^p = 9/8` at the member `f(t) = t^2` and
    `243/512` at `f(t) = t^5`, at the declared datum `J = 3`, `h = 2`, with `C_z` a maximiser of one
    member (`36` against `32`) and not of the other (`972` against `2048`);
(d) at least one functional that is **outside** the class while looking natural, with the axiom it
    violates -- and it must not be one of E1--E4 already exhibited by
    `ar-run-masa-functional-class-characterisation`, because those price F6 / F2 / F5+F1 / F3 and the
    gap this question is about is F1's *stated reason* versus F1's *content*.

HONEST BOUNDARY: a verdict on an axiom table and a declared class, on declared boxes. This does NOT say
that no selection principle exists and must never be written that way; the goal's own §5 forbids it.
It does not touch `(RH)`, it does not widen beyond the declared dimension, and it does not edit the note.
`thm:generic` stays conditional on `(RH)`; the letter does not rest on it. Report `min_i rho_i <= 0`
never as a failure of the drop. Three Lean channels report `SKIP` unless a part is genuinely raised to
kernel scope, and a `SKIP` is never a pass.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

Copied verbatim from the engine run directory's `anchor.json` (stamp `4f14a0a4b933cc32`); not paraphrased, because a paraphrase is the drift the anchor exists to detect. Written at SCOPE, before any claim existed.

**Sharpened question**

> The goal is reached iff all four of the following reviewable facts hold, each checkable without trusting campaign prose. (1) DERIVATION: the class F the goal names -- the basis-independent, K-local functions of (V,C) on product MASAs of a fixed factorisation -- is accompanied, for every axiom A_i, by a derived-from edge (R_i, R_i => A_i) where R_i is a sentence already in the programme (a named note/campaign line), not by a forced/chosen tag. F3 (calibration) is the named test case: either F3 is derived from F1+F2, or an explicit functional satisfying F1+F2 and violating F3 is exhibited (which makes F a reading). (2) NON-UNIQUENESS over F: one declared datum V and two members f /= g in F (not positive multiples of each other on that datum) with argmax_C f(V) /= argmax_C g(V) as sets of product MASAs, the separating invariant exact; and F not narrowed below the goal's class (a natural basis-independent, K-local functional outside F must be shown to violate a programme requirement, not merely a stated axiom). (3) QUANTIFIER: the selection claim printed with family, dimension and class in one sentence a referee reads first, the dimension verdict exact. (4) OPERATIONAL PARTNER: Theorem B per-operator identity verified on a declared channel family. Reached is the conjunction of (1),(2),(3),(4) -- NOT 'the campaign was run to exhaustion'. Frozen verbatim from assessments/UG-SCOPE-2026-09-25.md sections 2-5, sha256 66bbcee531090ee51525df0eb61d2d0bd70faf08f2b2145ba6b97ef351d16e62, written before this run existed.

**Criterion**

> Must be exhibited. (1a) For each axiom A_i, the programme sentence R_i with file:line AND the one-step implication R_i => A_i written out -- a derived-from chain, auditable. A FORCED tag is not enough, and 'the programme own reading of the criterion' is not a requirement. (1b) Either a proof that no natural basis-independent K-local functional lies outside F, or an explicit such functional plus the programme requirement it violates. (1c) The F3 test: F3 derived from F1+F2, or an F1+F2-satisfying F3-violator. (2) Datum + f,g + exact invariant + the two argmax sets over the whole product-MASA manifold, or the exact lifting reduction. (3) The one sentence, printed, with the d>=3 verdict exact. (4) Phi_{V_int}(C(V)) = Tr(V_int^2) on a declared channel family, exact per-operator identity. DECISIVE TEST for derived versus read: F is derived iff for every axiom the forcing sentence is a programme requirement already on record and the implication is exhibited; it is read iff any axiom forcing clause is 'the programme reading'. Settled by ONE of three exhibits, any one sufficing: (i) a derived-from edge for F3, the axiom the closed run own next-hand names as undertivable; (ii) an explicit basis-independent K-local functional outside F whose violating clause is a programme requirement and not a stated axiom; (iii) an axiom of F overturned by an exact counterexample. VERIFIED CLAIMS IS NOT THE TEST. The honest tier for (1) is kernel-or-documented-implication: a finite table shows membership of specific functionals, not that an axiom follows from a requirement; and a symbolic identity decides equations, not implications whose left side is a paper sentence. The criterion additionally demands the F3/F4 edge of the freeze be settled exactly on a declared box, with which of (i)/(ii)/(iii) was returned named.

**Strength demanded**: `symbolic`.

**Discharge**: EMPTY. See the terminal section below.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: 5 assertion(s) passed every verification channel, but the anchored success criterion was not discharged: the criterion is a conjunction and (1a) a derived-from edge for F3, (2) whole-manifold argmax sets, (3) the one printed sentence with the exact d>=3 verdict, and (4) the per-operator identity on a declared channel family were not produced
- the criterion discharged by: none -- no discharge recorded
- gates and the evidence cited for each: G0-G6 true (evidence: review/SCOPE.md, review/LITERATURE.md, review/HYPOTHESIS.md, review/EXECUTE.md, ar verify verified=5 failed=0 open=0, review/ATTACK-CLASS-FORCING.md + review/REVIEW.md, paper/REPORT.md); G7 FALSE -- derived from anchor.json, no discharge recorded

## What the run established

A negative verdict on the closed run's axiom table, kernel-grade in its load-bearing half: read literally, the calibration axiom F3 (Phi(V,C) <= Tr(V^2), equality iff V in C) excludes every p != 2 member of the one-parameter family F4 on the declared box J=3,h=2, so the two members the closed theorem uses (t^2, t^5) cannot both lie in F as the table is written and 'class-internal non-uniqueness' is void as stated. Separately, F1's stated reason (sees V only through the |d_s|) does not determine F1's content: Psi_pair = sum_{s<t}|d_s||d_t| satisfies the reason and lies outside the class, excluded by F3 not F1. No hidden constraint beyond F3 exists in {F1,F2,F5,F6}. The claims the run verified do NOT answer the criterion as written before they existed: item (1)'s derived-from edge is not produced (C2 settles it in the opposite direction), item (2)'s argmax sets are corner-only, item (3) is not produced, and item (4) is the scalar identity on four rational data -- so the engine's terminal is PARTIAL, not SOLVED.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The authority is the engine run directory's `decisions.md`. The five entries, each with the risk it carried:

- **D1** — The declared box is the two-site anisotropic Ising chain at J=3, h=2 (ratio 3/2), whose in-C corner data attain absolute C-basis diagonal values |d_s| = 3 (all-z MASA) and |d_s| in {0,4} (all-x MASA); every F3/F4 statement is made on this box, not in prose.
  - risk: If the author intends a different box (e.g. data with |d_s| <= 1 only), the literal F3 may not bite and the edge reverts to option (iii); the deliverable names the box so the reading can be rejected.
- **D2** — Both readings are audited; the literal reading is the one that decides option (i)/(ii)/(iii), and the report names which was returned. The literal reading is the frozen question's own reading ('Read literally, the equality clause therefore requires f(t)=t^2').
  - risk: If the author only ever meant the reading, then the p-family membership claim for p /= 2 is loose wording rather than an inconsistency, and the correct verdict is (iii); the deliverable must then restate the membership exhibit.
- **D3** — The generic instance is the tensor-product spelling for fixed factorisation: the selection functional is Phi_f(V,C) = sum_s f(|d_s|), f continuous strictly increasing with f(0)=0, evaluated at product MASAs C of a fixed factorisation; every claim declares its box and its separability assumptions.
  - risk: If the intended instance is the abstract non-factorisable regime, the self-adjoint projection identities used for the diagonal mass are false in general (the compact-operator fallacy), and the whole computation has to be re-derived; the deliverable names this as a hypothesis.
- **D4** — No: 'F3 should be read literally' is a modelling judgement about a paper sentence. What is formalisable is the arithmetic chain it implies, and that chain is raised to kernel scope (the exponent forced to 2; the p=5 member's failure). The reading judgement is reported as a documentary call, not as a kernel fact.
  - risk: If the reading is treated as formal, the run claims a kernel result it does not have; the deliverable therefore states explicitly which half is kernel and which is documentary.
- **D5** — The pairwise functional Psi_pair(V,C) = sum_{s<t} |d_s||d_t|, which satisfies F1's stated reason (it sees V only through the |d_s|), violates F1's content (it is not sum_s f(|d_s|)) and violates F3's equality; it is distinct from E1 (F6), E2 (F2), E3 (F5/F1), E4 (F3 concave).
  - risk: If a reader holds that control (d) must violate a *programme requirement* rather than a stated axiom, then this exhibit is only a counterexample to F1's stated reason and the decisive test (ii) is not met by it; the deliverable reports exactly that and does not overclaim.

A recovery round (the 22:09:35 comment-only rewrite of `lean/F3Edge.lean`) is recorded in `decisions.md` and in the run's `ISSUES.md`; it is not an assumption.
