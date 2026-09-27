# Run 2027-02-12-masa-assembly-tie

| | |
|---|---|
| opened | 2026-09-24T21:25:47+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-tie-degenerate` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:28:15+08:00 |

## The question, verbatim

> Row (DU) (run `ar-run-masa-assembly-offproduct-optimal`) proves the off-product constant is `|m_1 - m_2|/3`, attained at `y = x_v`, and is `0` at the tie `m_1 = m_2`, which it identifies with row (DG)'s infeasibility optimum. Decide the tie exactly: on the class `m_1 = m_2 = m`, is the drop inequality satisfiable with any positive constant at all, and what is the exact set of `y` attaining `F(y) = F(x)`? Give the exact maximiser set's dimension at the tie, the exact certificate that no positive modulus exists if that is the case, and decide whether the tie is an isolated value of `(m_1, m_2)` or the whole diagonal.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the vanishing-numerator certificate at the tie, the eight-point maximiser set (dimension 0), and the exact moduli |m1-m2|/3 off the tie and 0 on the whole diagonal
- the criterion discharged by: T1, T2, T3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (T1..T3); G3 artifacts/out/TIE.json (+TIE.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 T1..T3; G7 anchor --met T1..T3

## What the run established

at the tie m1=m2 the drop inequality admits no positive constant (explicit pair x_u,x_v with numerator 0 and displacement 3) while the maximiser set is only 8 points (dimension 0): a vanishing modulus does not require a positive-dimensional maximiser set in the off-product class
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
