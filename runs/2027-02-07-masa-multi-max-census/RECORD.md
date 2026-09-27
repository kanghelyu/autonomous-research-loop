# Run 2027-02-07-masa-multi-max-census

| | |
|---|---|
| opened | 2026-09-24T18:54:22+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-multi-maximiser-census` |
| status | closed |
| terminal state | **EXHAUSTED** |
| closed | 2026-09-24T20:55:09+08:00 |

## The question, verbatim

> Extend the multiplicity census of row (BU) to a new box: `n = 3`, rank-one `zz` couplings with entries in `{1,2,3}`, axis-aligned fields of magnitude in `{1,2,3}`, exact rational arithmetic. Report the exact number of data, the exact multiplicity histogram of the maximiser set (how many data have 1, 2, 3, ... attaining axis triples), the exact number with `min_i rho_i <= 0`, and the exact number admitting no positive modulus. Compare with row (BU)'s histogram `204147 / 51570 / 6156 / 1296` and say exactly whether the multi-maximiser fraction grows, shrinks, or vanishes as the coupling magnitudes spread; give the exact counts supporting your answer.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **EXHAUSTED**
- terminal reason: wall-clock budget exhausted with 4/4 claims open: the frozen claim set is a pure census (no closed form, no Lean statement) and declares no independent channel, so the battery's _aggregate cannot verify it; the post-freeze repair was written, tested and correctly refused by the freeze guard (tamper_check), and reverted
- the criterion discharged by: none (0 verified, 4 open)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (M1..M4); G3 artifacts/out/MMA3.json,MMSWEEP.json; G4 UNMET (battery: verified=0 failed=0 open=4); G5-G7 unmet

## What the run established

the n=3 {1,2,3} multiplicity census is complete and its control box reproduces row (BU) 204147/51570/6156/1296 and 59022 digit for digit, but all four claims stay open for want of an independent channel declared before the freeze
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
