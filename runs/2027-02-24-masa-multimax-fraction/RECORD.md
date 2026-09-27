# Run 2027-02-24-masa-multimax-fraction

| | |
|---|---|
| opened | 2026-09-24T22:12:01+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-multimax-fraction-regular` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:18:44+08:00 |

## The question, verbatim

> Row (EQ) (run `ar-run-masa-multi-max-census-general-graphs`) finds the multi-maximiser fraction FALLING as the graph becomes more regular on its shrunken box: `0.3756` (star) > `0.3602` (path) > `0.3344` (4-cycle). Decide whether that ordering is a theorem on the graph family: give the exact multi-maximiser fraction for the regular family (all degrees equal) at general `N` and `d`, and for at least one non-regular family, and decide the sign of the difference exactly. If a closed form is out of reach, give the exact fraction on a declared larger box and the exact crossing point (if any) at which the ordering inverts; a named obstruction is a complete answer.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the two independent reproductions of row (EQ)'s fractions, and the 13-graph census with the five same-N ordering pairs, the structural explanation of the zeros and the named (N,d) obstruction
- the criterion discharged by: R1, R2, R3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (R1..R3); G3 artifacts/out/MMR.json (+MMR.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 R1..R3; G7 anchor --met R1..R3

## What the run established

on the three declared boxes the regular-family fractions are C_3 425/1728, C_4 3467/10368, C_5 8461/20736, K_4 9629/46656 and 0 for every graph whose fields all lie on the coupling axis; row (EQ)'s ordering holds on all five same-N pairs and its two fractions are reproduced exactly; the (N,d)-determination question is left undecided with the exact obstruction (mixed-axis (6,3) needs 4^6*3^9 = 80621568 data)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
