# Run 2027-08-18-masa-sigma-half

| | |
|---|---|
| opened | 2026-09-25T12:10:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-sigma-half-optimality-claims` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:13:08+08:00 |

## The question, verbatim

> FROZEN QUESTION — sigma-half-optimality-claims
id: 2027-08-18-masa-sigma-half
Lane: symbolic (frozen 2026-09-25 17:45, 15H WAVE 19).
Source: row (KK)'s inventory: the 18 unrepaired targets concentrate in sigma-half-optimality (V1--V6) and independent-lean-audit (A1--A4)..

WHY: row (KK) swept the campaign for records with no verified form of their own and found 18 that have no
sympy-matched repair anywhere on disk, concentrating in two runs: sigma-half-optimality's V1--V6 and
independent-lean-audit's A1--A4 (the latter frozen separately as `lean-audit-claims`). The six V1--V6 are the
larger block and have never been examined.

DELIVERABLES:
(1) Read V1--V6 from that run's own claim records and decide each: TRUE, FALSE, or not decidable -- re-deriving
    the mathematics from the claim's statement, not by re-running the original's channels.
(2) For each that is TRUE, give the repaired sympy block (every identifier of sympy.lhs/rhs listed in
    sympy.free; params/columns names repeated there) and show BOTH channels passing.
(3) MANDATORY CONTROLS: reproduce row (KK)'s inventory numerals that touch this run (25 targets, 7 with a
    locator, 18 without) and the LEXISTING locator rows for the other block.

HONEST BOUNDARY: the deliverable is the STATUS of six named claims; 'not decidable from the record' is an
acceptable verdict for any of them; do NOT edit the note -- report to the orchestrator.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact re-derives each of the six V1-V6 records from its own statement (all TRUE: 0 violations over the declared 120 pairs for V1/V2, 0 over the 11 pool points for V3, the margin exactly 1 at the pair (1,2) for V4, the Rayleigh supremum 2 unrestricted against 1 on the cone for V5, and the V6 closure), supplies a repaired sympy block for each with every identifier in sympy.free and the params/columns names repeated, and reproduces row (KK) inventory arithmetic 25 = 7 + 18
- the criterion discharged by: C1,C2,C3,C4,C5,C6,C7 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C7 frozen; G3 artifacts/out/SHC.json; G4 ar verify 7/7; G5 review/REVIEW.md; G6 C1-C7; G7 ar anchor --met

## What the run established

the six V1-V6 records of the EXHAUSTED run sigma-half-optimality are re-derived TRUE from their own statements and each gains a verified sympy block (a wiring fix with no numeral changed); V6 is named TRUE but empty, being V2 conjoined with V5, and its check is strengthened from the original PAIRS[:20] to all 120 declared pairs; row (KK) inventory numerals satisfy 25 = 7 + 18
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
