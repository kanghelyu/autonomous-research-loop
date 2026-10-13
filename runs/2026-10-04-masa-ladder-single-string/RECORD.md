# Run 2026-10-04-masa-ladder-single-string

| | |
|---|---|
| opened | 2026-10-04T03:33:21+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/ladder-single-string` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T03:44:47+08:00 |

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
- terminal reason: The 4.4 obstruction clause is answered with a corrected, certified statement. It is PARTIAL, not SOLVED: the condition is sufficient, not necessary (a complete characterisation of which multi-string terms obstruct is open); the ladder 2->3 passage and rung 5's full phase diagram remain open; Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: Plan 4.4 obstruction clause: a SUFFICIENT condition for the corner reduction of the axis model (every term a single Pauli string, fields included => R multilinear in (u_i,y_i) => maximum at coordinate axes) and the OBSTRUCTION (a multi-string term on a support; counterexamples: off-axis field V=X1+Y1, two-body X1X2+X1Z2, three-body Z1Z2Z3+X1Z2Z3), with a finite calibration of both sides
- gates and the evidence cited for each: S1 prop:nclosed direct 4x4; S2 multilinearity 6760 points 0 residuals; S2b off-axis field obstruction; S3 two/three-body counterexamples; S4 sufficient-not-iff (163 single-entry 0 violations; 237 multi-entry 58 obstruct/179 not); S5 controls; certified bounded run verify-run1 manifest valid ALL PASS 7/7; independent audit PASS-WITH-CAVEATS whose two major defects (field hypothesis; false iff) are folded and re-certified

## What the run established

Answered plan 4.4's obstruction obligation for the axis model. Theorem A (sufficient): if every term of V is a single Pauli string (each interaction a single nonzero entry AND each field along a single coordinate axis), R=Phi/2^n is multilinear in (u_i,y_i) on {u_i+y_i<=1}, so the maximum is at coordinate axes (corner reduction), value 2^n[H+max_S W(S)]. Theorem B (obstruction): a term that is a sum of >=2 Pauli strings on a support can break multilinearity and the corner reduction, with minimal witnesses V=X1+Y1 (off-axis field, interior Phi=8>4), X1X2+X1Z2 (interior 8>4), Z1Z2Z3+X1Z2Z3 (interior 16>8). It is NOT an iff: 179/237 multi-entry J do not obstruct. This corrects the ladder's framing (obstruction keyed to multi-string terms, not degree/off-axis-ness). Instrument 7/7 PASS, certified bounded run verify-run1, independent audit PASS-WITH-CAVEATS with two major defects folded. No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
