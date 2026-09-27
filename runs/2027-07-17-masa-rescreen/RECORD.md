# Run 2027-07-17-masa-rescreen

| | |
|---|---|
| opened | 2026-09-25T09:29:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-at-risk-claim-rescreen` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:38:09+08:00 |

## The question, verbatim

> FROZEN QUESTION — at-risk-claim-rescreen
id: 2027-07-17-masa-rescreen
Lane: symbolic (frozen 2026-09-25 12:05, 15H WAVE 14).
Source: residue of run 2027-07-01-masa-param-audit (note row (JO)).

WHY: run 2027-07-01-masa-param-audit (note row (JO)) audited the engine's identity-check parse trap: of 983
claim records, 32 are AT RISK, and of those 32 only 26 verified -- 3 FAILED and 3 stand OPEN. That run audited
the POPULATION; it did not repair the six claims. This question closes the loop.

DELIVERABLES:
(1) List the 3 failed and the 3 open at-risk claims by run id and claim id, with the exact names the parser
    mis-resolved, and for each state whether the claim is TRUE, FALSE, or not decidable from its own artifact --
    re-deriving the mathematics from the claim's own statement, not from its identity check.
(2) For every at-risk claim that is TRUE, rewrite its sympy block in the repaired form (every identifier of
    sympy.lhs/rhs listed in sympy.free; a claim carrying params/columns repeating exactly those names in
    sympy.free) and show BOTH channels passing. Do not edit the note; report corrections to the orchestrator.
(3) MANDATORY CONTROLS: reproduce the audit's 983 / 951 / 32 and the 48 offending names (41 letter-split,
    7 sympy-object); reproduce the three recorded cases u1 -> u*1, axes -> a*e*s*x, and S (the sympy
    singleton, which declaring does NOT repair).

HONEST BOUNDARY: a declared cutoff population; the deliverable is the STATUS of six named claims, and "not
decidable" is an acceptable verdict for any of them; never turn a parse artefact into a mathematical verdict;
report min_i rho_i <= 0 never as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the anchored criterion is discharged by C1-C10, all ten verified at symbolic scope by the engine battery, with the audit population controls reproduced at its declared cutoff and the six at-risk records decided
- the criterion discharged by: C1, C2, C3, C4, C5, C6, C7, C8, C9, C10 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C10 frozen; G3 artifacts/out/RESCREEN.json,RESCREEN_ID.json,RESCREEN_GRID.json,RESCREEN_CE.json; G4 ar verify 10/10; G5 review/REVIEW.md; G6 C1-C10; G7 ar anchor --met

## What the run established

Six at-risk identity-check records of three PARTIAL runs decided from their own statements; four repaired sympy forms exhibited with symbolic_identity and independent_recompute agreeing; the audit census reproduced 983/951/32 (cutoff) and 991/959/32 (no cutoff), name split 48=41+7, three parse cases re-observed
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
