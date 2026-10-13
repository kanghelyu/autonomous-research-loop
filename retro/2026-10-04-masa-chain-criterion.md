# Retrospective: run 2026-10-04-masa-chain-criterion

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the deliverable, the audit

## 1. What the run established

The exact corner-reduction criterion for a **two-term chain** (the smallest overlapping-support case):
`max continuous = λ_max(J₁ᵀJ₁ + J₂J₂ᵀ)`, corner max `c = max_{a,b,c}[(J₁)_ab²+(J₂)_bc²]`, and the corner
reduction holds iff `λ_max = c` iff `cI−(J₁ᵀJ₁+J₂J₂ᵀ)` is PSD (exact rational test). `J₂=0` recovers the
single-term criterion. **Would the claims answer the criterion as written before they existed?** Yes —
`records/corner-criterion` §4 named overlapping supports as the open case.

## 2. Where the workflow cost time

One fold round: S3's witness was the last grid point found rather than the maximum, and the boundary
rationale used a loose "rank-one perturbation" phrase. Neither is mathematical; both were corrected
after the audit.

## 3. What the run got wrong

1. **S3 reported a non-maximal witness** (`541/225`) while the grid maximum was `74/25`. False verdict it
   would have produced: a *weaker* exhibit than available, and a witness number that a reader recomputing
   the grid would not recognise as the max.
2. **A heuristic boundary rationale** ("rank-one perturbation") in §2; the accurate statement is that the
   shared site couples `n₂,n₃` through a squared bilinear form (Segre/rank-one constraint).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| an exhibit reported as "a witness" without taking the maximum over the search | workflow | yes (S3 takes the grid max) |
| a boundary rationale stated as fact when it is a sketch | brief | yes (§2 reworded) |

## 5. Would the amendment have been right *before* this run?

- "When a check finds witnesses by search, assert on the extremum, not the last hit": **yes** — generic.
- "State boundaries as what is not claimed, not as a mechanism you have not proved": **yes** — recurring
  across this session.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/chain-criterion/verify_chain_criterion.py` | S3 now reports the grid-maximum witness | run artifact |
| `records/chain-criterion/REPORT.md` | §1/§3 witness numbers updated; §2 boundary reworded; §6 audit outcome | run artifact |

## Deliberately not landed

| finding | why not |
|---|---|
| a skill rule "search-based checks must assert on the extremum" | a skill change; the weekly job batches it |

## For the weekly job

Extend the session's scope/honesty cluster (**brief**) with: "search-based exhibits must report the
extremum" and "boundaries must be stated as non-claims, not sketched mechanisms" (Q2 F9, Q5 F1–F3,
K=3 F1, ladder F1/F2, corner-criterion note F, chain-criterion F1/F2).
