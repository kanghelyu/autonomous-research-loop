# Run 2026-10-22-masa-zero-set

| | |
|---|---|
| opened | 2026-09-23T13:23:56+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-zero-set` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T13:28:48+08:00 |

## The question, verbatim

> Run 32 kernel-proved that a nonzero univariate real polynomial has no interval inside its zero set. Is the multivariate form of that the general statement the genericity argument consumes: does the zero set of a nonzero real polynomial in finitely many variables have empty interior; is its complement therefore dense, so that every nonempty open set of variables contains a point at which the polynomial does not vanish; and does the same statement hold for a finite family of nonzero polynomials, so that the finite union of their zero sets has empty interior?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: Y1,Y2,Y3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

Y1 poly_zero_set_interior_empty, Y2 poly_nonvanishing_dense and Y3 family_nonvanishing_dense kernel-proved: the zero set of a nonzero MvPolynomial over R in finitely many variables has empty interior, its complement is dense, and for a finite family the set where every member is nonzero is dense -- the multivariate form of run 32's univariate result, and the statement the genericity argument consumes, with no semialgebraic dimension theory. 3/3 verified at kernel scope, 0 errors, 0 warnings, no sorry, no custom axiom.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
