# Run 2027-08-20-masa-rh-exceptional

| | |
|---|---|
| opened | 2026-09-25T12:15:06+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rh-exceptional-set-empty-interior` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:18:57+08:00 |

## The question, verbatim

> FROZEN QUESTION — rh-exceptional-set-empty-interior
id: 2027-08-20-masa-rh-exceptional
Lane: symbolic (frozen 2026-09-25 12:20, 15H WAVE 20 -- the AIMED wave, `CAMPAIGN-15H.md` section 11).
Scope: symbolic. A kernel-grade certificate is a bonus, not a requirement; declare in the anchor the scope the
claims actually reach, and do not declare kernel unless every claim will be carried there.
Moves distance row: 1 (the drop half, and through it the ONLY unproved input of `thm:generic`). Expected delta
+8 to +18, the campaign's own range for this item.
Source: `op:RH` and its remark; `thm:generic`'s own proof sketch in `rem:RHstatus`; rows (FA), (FQ), (FW), (CW),
(EM), (EV), (JY), and the landed density verdicts `failure-set-measure`, `opRH-density-graph-family`,
`density-third-family`.

WHY: `(RH)` is the only unproved input of `thm:generic`, and the campaign's route to it was the *drop* -- a
positive drop modulus at every maximiser. That route is now dead off the rank-one locus: row (FQ) decided the
drop conjunct FALSE at the campaign's own off-locus datum `M0`, with the maximal modulus exactly zero, and (FW)
carried it at kernel grade. `(RH)` does not need the drop. It needs the exceptional set
`E = {V : the maximiser set of Phi_V is infinite, or some maximiser is degenerate}` to have empty interior --
which, `E` being closed, is the same as its complement being dense, the form row (CW) records. The note already
sketches that `E` is semialgebraic (Tarski-Seidenberg: the maximiser conditions are polynomial in `V` and in
`n_i`, Bezout bounds their number, and "two of them are distinct maximisers" is a first-order formula over real
closed fields); what is missing is the empty interior, and the density verdicts landed so far are per-FAMILY
verdicts. So the question is not another family verdict: it is whether the verdicts can be **assembled into a
device**, or what exactly obstructs that.

DELIVERABLES:
(1) Decide, in a declared family of `K`-local traceless Hermitian `V` (name its dimension, and its box if
    finite), whether `E` has non-empty interior, EXACTLY: if it does, exhibit an explicit open set of `V`
    inside `E` by its defining inequalities, and report that as a refutation of that family's density claim --
    a headline result, written as a family refutation and never as "thm:generic is false". If it does not,
    exhibit the proper subvariety `Z` containing `E` by its defining equations, with its codimension.
(2) THE ASSEMBLY QUESTION, the deliverable that matters: state whether the already-landed per-family density
    verdicts share a device -- one argument yielding the verdict for every family of a declared shape -- or
    whether each family needs its own verdict. If they share one, name it, state its hypotheses exactly, and
    say which families it does NOT cover. If they do not, exhibit the exact obstruction: the family for which
    the other arguments fail, and the step at which it fails.
(3) MANDATORY CONTROLS: reproduce the (FQ) verdict at `M0` with the maximal modulus exactly zero and the (FW)
    kernel-grade certificate; reproduce the `rh-n3-probe` box datum `41472` positive-dimensional against
    `145152` finite with negative-definite Hessians in `186624` integer one-bond members; reproduce `eq:RH`'s
    own non-necessity example (`V = sum_i h_i sigma^(i)`, every `h_i != 0`: the maximiser set is exactly the
    `2^n` sign points and each is non-degenerate, run `2026-10-03-masa-onebody`); and reproduce row (CW)'s
    result that `(RH)` is the only numbered hypothesis of `thm:generic`.

HONEST BOUNDARY: a declared family, not `(RH)`. A positive verdict inside a family does not discharge `(RH)`,
and a refutation inside a family says that family's density claim is false -- it is NOT "`thm:generic` is
false" and must never be written as such. `thm:generic` stays conditional on `(RH)`. Report
`min_i rho_i <= 0` never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope in TWO declared families, both in the empty-interior branch so NO refutation is claimed. F1 (field-only, no coupling, fields h_i != 0): the maximiser set is exactly the 2^n sign points (finite) and the second variation there is identically -2 sum_i ||h_i||^2 |xi_i|^2 < 0, so every maximiser is non-degenerate and E is EMPTY -- Z = empty, the whole family is good, with the explicit margin. F2 (one bond, axis-aligned, the rh-n3-probe box): E is contained in Z, the union of the equality conditions (adjacent vertex ties, and zero Hessian entries), each ONE polynomial equation, so Z is a codimension-1 union of hypersurfaces and E has EMPTY INTERIOR; on the 186624-member box E has 41472 members = 2/9 exactly, all adjacent ties, and ZERO finite members have a zero Hessian entry. THE ASSEMBLY ANSWER: the landed per-family density verdicts share ONE device -- name a PROPER algebraic Z containing the degeneracy and conclude the complement is dense -- with exactly three hypotheses (a declared semialgebraic family; maximiser and non-degeneracy conditions polynomial in (V,n); Z proper). What they do NOT share is the step proving Z proper (pair certificates plus a census, versus an explicit hyperplane s1 = s2, versus an algebraic measure of degree 4), and the EXACT OBSTRUCTION is that step, witnessed by the one-bond axis-aligned box where the graph family pair certificates have no chain to walk and the third family SVD normal form does not exist. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/RHE.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

In both declared families the exceptional set E of (RH) has EMPTY interior (F1: E empty with margin -2||h_i||^2; F2: E inside a codimension-1 union of hypersurfaces, 2/9 of the probe box), so no refutation is claimed; and the landed density verdicts share one device whose non-shared step -- proving Z proper -- is the exact obstruction
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
