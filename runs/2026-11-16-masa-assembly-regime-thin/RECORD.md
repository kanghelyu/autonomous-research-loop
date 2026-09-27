# Run 2026-11-16-masa-assembly-regime-thin

| | |
|---|---|
| opened | 2026-09-24T02:50:29+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-regime-thin` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T03:01:11+08:00 |

## The question, verbatim

> For the assembly regime of Problem op:RH (the coupling part psi vanishes at the field tuple and is dominated by the summed tangential displacements with coefficient A, with every squared field strength dominating A+c), on the certified rank-one zz graph family where psi = sum_e c_e^2 (n_{e1}^z n_{e2}^z)^2 and A = sum_k ||c_k||^2 ||d_k||^2: does the regime contain a nonempty open set of the data, and is its complement contained in a proper algebraic subset -- or is there an exact datum at which the regime fails with nonempty interior?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel (all three Lean channels PASS on each of A1-A4)
- the criterion discharged by: A1, A2, A3, A4 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1-A4 frozen, freeze 432e87436f3c6632; G3 artifacts/out/ASSTHIN.json (47 exact-rational checks, teeth T1-T6 fired); G4 ar verify 4/4 verified, kernel; G5 review/REVIEW.md; G6 A1,A2,A3,A4 + review/POSITIONING-RECHECK.md; G7 ar anchor --met

## What the run established

On the certified rank-one zz graph family the assembly regime's domination hypothesis fails at the field tuple for EVERY coefficient A (the coupling part there is C (al^2/(al^2+be^2))^2 > 0 against a vanishing displacement), so the regime is empty on the certified domain and its failure set has nonempty interior; the regime is nonempty exactly on the transverse slice, with A = C. Four claims kernel-verified.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
