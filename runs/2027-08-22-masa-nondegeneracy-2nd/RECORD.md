# Run 2027-08-22-masa-nondegeneracy-2nd

| | |
|---|---|
| opened | 2026-09-25T12:09:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-nondegeneracy-second-order-criterion` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:14:35+08:00 |

## The question, verbatim

> FROZEN QUESTION — nondegeneracy-second-order-criterion
id: 2027-08-22-masa-nondegeneracy-2nd
Lane: symbolic (frozen 2026-09-25 12:20, 15H WAVE 20 -- the AIMED wave, `CAMPAIGN-15H.md` section 11).
Scope: symbolic. Kernel grade is a bonus, not a requirement; declare what the claims actually reach.
Moves distance row: 1. Expected delta +4 to +8.
Source: `rem:RHstatus`; `thm:generic`'s proof sketch; rows (FQ)/(FW); the datum `ar-run-masa-rh-n3-probe`
cited in `op:RH`'s remark. No landed run and no frozen question asks for a second-order device -- no freeze
file in this campaign mentions a Hessian -- so this is not a re-run of anything.

WHY: `(RH)` has two halves -- finiteness and non-degeneracy -- and the drop was the campaign's ONLY device for
the second. With the drop dead off the rank-one locus, that half has no device at all. A second-order criterion
is the right shape rather than a new estimate: strict non-degeneracy at a maximiser is a condition on the
Hessian of the reduced functional on the tangent space, hence a polynomial condition in `V`, so its failure set
is Zariski-closed by construction instead of by a proof -- which is what `(RH)` needs and what the drop, being
a modulus inequality, could only supply where the coupling factorises.

DELIVERABLES:
(1) An explicit second-order criterion for a strict local maximum at a maximiser of `Phi_V` on `X = (RP^2)^n`:
    the tangential decomposition at a product point, the reduced functional's Hessian there, and the reduction
    to the quotient (it is used that `Phi_V` is even in each `n_i`, so the tangents descend). State its
    failure set as a polynomial system in `V`.
(2) Decide, in a declared family, whether that failure set is a proper subvariety, exactly; if it is not,
    exhibit the open set on which the criterion fails.
(3) MANDATORY CONTROLS: reproduce from `rem:RHstatus` the field-only family's exact second derivative
    `-2||h_i||^2 < 0` and its maximiser set as exactly the `2^n` sign points; reproduce the `rh-n3-probe`
    degenerate-Hessian datum exactly; and state where the criterion agrees with the drop on the rank-one locus
    and where it does not.

HONEST BOUNDARY: a criterion and a declared family, not `(RH)`. A criterion that fails on a proper subvariety
is an input to `(RH)`, not a proof of it, and the criterion's failure set is not the same object as `E` unless
that equivalence is proved. `thm:generic` stays conditional on `(RH)`. Report `min_i rho_i <= 0` never as a
failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope: an explicit SECOND-ORDER criterion for a strict local maximum at a maximiser of Phi_V on X = (RP^2)^n -- the tangential decomposition at a product point, the reduction to the quotient direct-sum_i (n_i^perp / R n_i) using that Phi_V is even in each n_i, and the second variation Q_V(n;xi) derived from the UNIT-SPEED sphere parametrisation and verified to equal its quadratic form identically. Its failure (-Q_V not positive definite) is a determinant plus leading-minor non-negativity, a POLYNOMIAL SYSTEM in (V,n) and so Zariski-closed BY CONSTRUCTION. Controls: the field-only second derivative is exactly -2||h_i||^2|xi_i|^2 with the maximiser set exactly the 2^n = 8 sign points (failure set empty there); and the rh-n3-probe one-bond box is reproduced EXACTLY -- 186624 members, 41472 positive-dimensional against 145152 finite with negative-definite Hessians and ZERO finite failures, the degenerate members splitting evenly 13824 per site. The failure set is 41472 of 186624 = 2/9 exactly: PROPER, hence an input to (RH) and not a proof of it. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/ND2.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

A second-order non-degeneracy device for (RH): the second variation on the tangent quotient of (RP^2)^n is a polynomial system in V and hence Zariski-closed by construction; its failure set is a proper 2/9 of the rh-n3-probe box (41472 of 186624), the degenerate members being segments in exactly one site, and it holds on every isolated maximiser of the box
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
