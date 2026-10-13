# Run 2026-10-04-masa-q2-full-parameter

| | |
|---|---|
| opened | 2026-10-04T02:56:00+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q2-full-parameter-t2` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T03:09:48+08:00 |

## The question, verbatim

> Use Skill: autonomous-research-loop continue researching according to plan

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: The argmax/classification sub-obligation of Q2 is closed for all real parameters with controls. It is PARTIAL, not SOLVED, because Q2's acceptance also names rank/minimality and the expectation/full-MASA parametrization as separate obligations (still open), and the full-parameter Hessian classification still inherits the prior candidate branch list rather than being re-proved. Q4 (complex d3), Q3/M3 wall slice, Q5/M4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: Q2 full-parameter T2 maximiser theorem: for all L,M>=0, g in R^3 and unit a,b, F(a,b)=K <=> W_b a = (K-M b_z^2) a, plus the u-table/azimuth corollaries; the residue records/m1-t2-argmax section 6 named open and the Q2 acceptance row asked for
- gates and the evidence cited for each: symbolic identities S1-S4 (12/12 exact, independently re-derived 12/12); exhaustive 3600 pairs over 16 branch samples + 8000 random exact pairs, 0 mismatches, 0 certificate violations; controls S8 fail as required; certified bounded run verify-run1 manifest valid, results ALL PASS 9/9; independent audit PASS-WITH-CAVEATS with 3.24M independent exact pairs and no counterexample

## What the run established

Proved the full-parameter T2 maximiser theorem: the maximiser set of F(a,b)=L a_z^2+M b_z^2+(a^T D b)^2 (L,M>=0, D=diag(g1,g2,g3), |a|=|b|=1) is exactly {(a,b) : |a|=|b|=1, W_b a = (K-M b_z^2) a}, with W_b=L e_z e_z^T+qq^T, q=Db, K=max(max(g1^2,g2^2),L+M+g3^2); degenerate boundaries inside the quantifier; the clause k>=(L+A)/2 is a theorem. Proof: exact structural identities + each factor nonnegative on its branch gives k>=max(L,A) and delta>=0; the exact completing-square scalar lemma gives lambda_max(W_b)<=k; equality in Rayleigh then gives the eigen-relation. Exact instrument 9/9 PASS, certified bounded run verify-run1 (manifest valid), independent audit PASS-WITH-CAVEATS (no counterexample). Closes the Q2 residue named open by records/m1-t2-argmax section 6. No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
