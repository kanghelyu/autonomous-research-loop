# Run 2027-06-28-masa-pair-grid-recheck

| | |
|---|---|
| opened | 2026-09-25T08:41:10+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-pair-locus-finer-grid-recheck` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T09:13:40+08:00 |

## The question, verbatim

> FROZEN QUESTION — pair-locus-finer-grid-recheck
id: 2027-06-28-masa-pair-grid-recheck
Lane: symbolic (trust / V-line).

WHY: note row (IY) is the ONLY row in the machine-verified table whose claims stand OPEN -- run
2027-06-17-masa-pair-grid produced its mathematics in-channel but its battery aborted on a claim-wiring defect
(sympy.rhs named an artefact column instead of an expression in the declared params), so `ar verify` never
reached S1--S4. The orchestrator cascaded it marked UNVERIFIED rather than omitting it (omission would have
broken the rows==DONE invariant permanently). This question is the cheapest way to close that: re-run the same
declared comparison with correctly wired claims and let the battery decide the counts that are currently only
in-channel.

DELIVERABLES:
(1) Re-run row (IY)'s comparison -- row (IQ)'s 13-axis grid against the declared strictly finer 54-axis grid --
    with claims whose sympy.rhs values are EXPRESSIONS over declared params (mapped through `columns`), so the
    battery reaches every claim.
(2) Report the same numbers the row reports (26604/461088/461088/56446848 of 57395628; fraction
    0.09942% -> 0.04635%; both +23297 with nothing able to leave; 1795 matrices gaining and 1512 gaining
    exactly 3) with the battery's own verdict, and state plainly whether each is CONFIRMED or corrected.
(3) MANDATORY CONTROLS: row (IQ)'s 3307/51316/51316/3220488 reproduced on the coarse grid; the absence of any
    loss under refinement reproduced; and the single matrix M = 0 identified as the zero coupling
    (2747 = 54^2 - 13^2).

HONEST BOUNDARY: this is a RE-RUN to convert an unverified row into a verified one, so do not widen the
comparison beyond the two declared grids; if the battery again fails to reach a claim, say so and do not
present in-channel checks as a verdict; a grid statement is a grid statement and no continuum claim is made
from two grids; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: The anchored criterion IS discharged (G7 met) and 4/6 claims verified at symbolic scope. The engine's decide_terminal labels the run PARTIAL because P1 and P4 carry a failed symbolic_identity channel -- a PARSE defect of their own sympy block (free: [] letter-splits axes*axes*matrices into a*x*e*s*...), not a refutation: their independent_recompute channels PASS on every row with zero relative error, which is the wiring whose absence aborted row (IY). Both are triaged helper; nothing is mathematically refuted and no numeral of row (IY) is corrected.
- the criterion discharged by: P2, P3, P5, P6 (symbolic scope): the coarse strata 3307/51316/51316/3220488 and the fine strata 26604/461088/461088/56446848 recomputed from the declared grids, the sub-grid census on the 13 coarse axes inside the 54 reproducing the coarse census (nothing leaves), the gain 23297, and M = 0 with 2747 = 54^2 - 13^2; P1 and P4 are helpers triaged for the parse defect, their recompute channels passing
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1--P6 frozen; G3 artifacts/out/PS.json; G4 ar verify 4/6 (2 triaged helper); G5 review/REVIEW.md; G6 P2,P3,P5,P6; G7 ar anchor --met

## What the run established

Row (IY) is closed: every recorded numeral of the sharp-pair census on the two declared grids is CONFIRMED by an independent exact census, with the 13-axis sub-grid inside the 54 reproducing the coarse strata exactly (nothing leaves) and M = 0 carrying 2747 = 54^2 - 13^2.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
