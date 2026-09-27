# Run 2027-10-10-masa-rh-finiteness

| | |
|---|---|
| opened | 2026-09-25T19:45:48+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-rh-finiteness` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T20:10:36+08:00 |

## The question, verbatim

> FROZEN QUESTION — math-rh-finiteness
id: 2027-10-10-masa-rh-finiteness
Lane: symbolic.  Scope: symbolic.
Moves: **companion A, its largest hole, and the letter's honesty**: `eq:RH` is the ONE unproved input of
`thm:generic` (note `2485-2511`), and its finiteness half is what a referee will attack first.
Ledger check (§11.5): `grep math-rh-finiteness $ARL/runs/registry.jsonl` -> 0 hits.

THE QUESTION. For a general traceless two-local `V` on `k` sites, decide the finiteness half of `eq:RH`:
is the maximiser set of `Phi_V` over product MASAs finite OUTSIDE a proper algebraic subset of the
coupling space — i.e. does `{V : #argmax = infinity}` have empty interior? Deliver either a theorem on a
NAMED class (strictly larger than the two already done: the axis model, and the rank-one `zz` graph family
of row (BD)) or an EXACT counterexample family: a positive-dimensional set of `V` whose maximiser set is
infinite, with its declared box, its defining equations and exact counts.

WHY IT IS NOT RESOLVED BY WHAT IS LANDED. Row (BD) shows the assembly regime of `(RH)` is EMPTY on the
certified rank-one `zz` graph family, and `prop:nonaxis` (note `1883-1936`) CLOSES NEGATIVELY the route
that would have discharged finiteness from a finite family of axis assignments. What remains is a
genericity statement about a polynomial system with no such description (note `2506-2511`).

DELIVERABLES. (1) The target statement as a proposition over its declared class, with the genericity device
named (resultant? discriminant? a Tarski-Seidenberg consequence? a constructive argument?). (2) A criterion
route AND a definition-level route agreeing at every member of the declared box. (3) Either the class
theorem, or the counterexample family with its exact counts. (4) A control showing the device DETECTS a
known infinite-maximiser datum (the flat circle `Phi_V0(n,n) = z^4-z^2+1` at `n_z = 0`, recorded by run
ar-run-masa-lemma-5-14e-repair) — a device that cannot see a known instance of the phenomenon it is meant
to exclude is not a device.

BOUNDARY. `(RH)` is never asserted unconditionally for general `V`: if the finiteness half is delivered on a
class, say which class and under which hypotheses, and say what is still missing for general `V`.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: P is an explicit polynomial, the containment {M infinite} subset of Z(P) is the case analysis of R1-R4, and Z(P) is proper because P(1,1,2,3,1) = -1680; the declared box and the census box carry both routes with 0 disagreements and 0 infinite members outside Z(P)
- the criterion discharged by: R1,R2,R3,R4,R5,R6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1-R6 frozen; G3 artifacts/out/RHFIN.json; G4 ar verify verified=6 failed=0 open=0; G5 review/REVIEW.md; G6 R1-R6; G7 ar anchor --met

## What the run established

the finiteness half of eq:RH holds on the five-parameter two-site class (lam,mu,g1,g2,g3) outside a union of eight named hypersurfaces: the container is P = lam*g3*(g1^2-g2^2)*(lam^2-g1^2)*(lam^2-g2^2)*(g1^2-lam^2-g3^2)*(g2^2-lam^2-g3^2) and it is proper; the outer problem reduces to one variable, which is the step earlier runs recorded as the obstruction
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
