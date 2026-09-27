# Run 2027-03-10-masa-cert-region-general

| | |
|---|---|
| opened | 2026-09-24T23:08:06+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cert-region-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T23:10:42+08:00 |

## The question, verbatim

> Row (FH) (run `ar-run-masa-certificate-validity-region`) gives the validity region of the sufficient certificate of row (DT) as an exact set of 68 certified data on one box, with the semialgebraic description `min_i rho_i > 0 <=> per site (A_i^2, S_i) in {(4,0),(4,1),(4,2),(1,0)}`, and finds every member has all fields on the coupling axis. Decide whether that description is the general one: derive the general solution of the strict inequality `(A^2 + S)^2 > 8 S^2` in the two integers-and-reals variables `(A, S)` with `A` a squared field magnitude and `S` an incident squared-coupling sum, decide whether the solution set is always a finite union of such pairs when `A` is bounded, and state the general criterion for a declared box. Give the exact solution set on a second, larger declared box to test the general form.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: both declared boxes enumerated exactly, the general solution is the half-plane, and the four-pair description is judged box-specific with an issue filed
- the criterion discharged by: R1, R2, R3 (symbolic scope, exact enumeration)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3 frozen; G3 artifacts/out/CRG.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 R1,R2,R3; G7 ar anchor --met

## What the run established

general validity region of the sufficient certificate is the half-plane A^2 > (2sqrt2-1)S; row (FH)'s four-pair per-site description is its box-1 instance, not general
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
