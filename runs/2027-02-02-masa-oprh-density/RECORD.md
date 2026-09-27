# Run 2027-02-02-masa-oprh-density

| | |
|---|---|
| opened | 2026-09-24T21:55:59+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-opRH-density-class` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:00:25+08:00 |

## The question, verbatim

> Row (CW) (run `ar-run-masa-opRH-thinness-minimal`) establishes that the only numbered hypothesis of `thm:generic` is `(RH)`, the DENSITY of the set of `V` with a finite, fully non-degenerate maximiser set. Decide the hypothesis itself on a declared class: for a declared family of `V`, is the set of `V` whose maximiser set is finite and fully non-degenerate a dense open subset (give an explicit dense open set and its complement), or exhibit the exact `V` at which density fails and the direction of failure? A proof on a declared class and a named counterexample are both complete results; state which you achieved and the exact class.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic scope; the anchored density criterion is discharged with BOTH a proof on the declared class and the exact failing V
- the criterion discharged by: D1,D2,D3 (density proof, the failing V, the explicit witness)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1..D3 frozen; G3 artifacts/out/DENSITY.json; G4 ar verify 3/3 verified; G5 review/REVIEW.md; G6 D1..D3; G7 ar anchor --met

## What the run established

On the declared five-parameter path slice the (RH) density hypothesis HOLDS: the degeneracy conditions reduce to 22 proper hyperplanes, so the fully non-degenerate set is dense open with that explicit complement; and density FAILS at the exact V x=(1,1,1), y=(1,2) whose maximiser set has three vertices.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
