# Run 2027-03-11-masa-multimax-zero-kernel

| | |
|---|---|
| opened | 2026-09-24T23:00:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-multimax-zero-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T23:07:33+08:00 |

## The question, verbatim

> Row (FI) (run `ar-run-masa-multimax-zero-criterion`) proves the two-direction criterion: the multi-maximiser fraction is zero IF AND ONLY IF the box has no off-axis field (`sigma = z`) or the graph has no coupling (`E` empty). Lift it to KERNEL scope: state the criterion for arbitrary `N` and arbitrary edge set as a Lean theorem over the declared functional `F(v) = C + G(S)`, `G(S) = sum_{i in S} w_i + sum_{e subset S} c_e^2`, `w_i = +- m_i^2`, with the sufficiency direction (all `w_i > 0` forces the unique maximiser `S = [N]`) and the constructive necessity direction (the endpoint construction giving equal values on `[N]` and `[N] \ {a}`). If the general `N` statement resists kernel scope, prove the two directions for a declared `N` in kernel scope and name the missing generalisation as a `question`-layer issue rather than widening the claim.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: two kernel declarations compile with 0 warnings and all three claims pass every channel; necessity generalised only to declared N=2 with ISSUE-1 filed
- the criterion discharged by: C1, C2, C3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/MMZK.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

multi-maximiser zero criterion lifted to kernel scope: sufficiency for arbitrary N and arbitrary edge set, necessity at declared N=2, census with zero exceptions
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
