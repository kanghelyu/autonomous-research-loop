# Run 2026-10-04-masa-corner-criterion

| | |
|---|---|
| opened | 2026-10-04T03:45:43+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/corner-criterion` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T04:00:30+08:00 |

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
- terminal reason: The single-term criterion is exact and certified. It is PARTIAL, not SOLVED: no criterion is claimed for K>=3 single terms (tensor spectral norm) or overlapping-support sums (the audit's exact counterexample shows the per-term criterion genuinely fails there); general K-local V, q4/Phi4 (Q3), complex d3 (Q4) and RH are untouched.
- the criterion discharged by: The exact per-term criterion for the corner reduction of the axis model (single one-body and two-body terms), closing the scope item left open by records/ladder-single-string: a single two-body term satisfies the corner reduction IFF sigma_max(J)=max_ab|J_ab| (exact rational PSD test (max entry^2)I - J^T J >= 0); a single one-body term iff h is single-axis; disjoint-support sums iff every term's criterion holds
- gates and the evidence cited for each: S1 two-body criterion 400 J (241 non-obstructing all gridmax==cornermax; 159 obstructing by PSD certificate); S2 one-body 400 h 0 violations; S3 disjoint additivity 300 sums 0 violations; S4 explicit singular pair (e_x,(1,0,1)/sqrt2) value^2=2>1; S5 controls; S6 calibration; certified bounded run verify-run1 manifest valid ALL PASS 6/6; independent audit PASS-WITH-CAVEATS (iff confirmed over 3000 J with 0 disagreements; overlapping-sum counterexample; one START-NOTE test defect fixed)

## What the run established

Closed the exact-criterion gap for the axis model's corner reduction. For a single two-body term V=(sigma^1)^T J sigma^2 the continuous max of R=(n1^T J n2)^2 is sigma_max(J)^2 and the corner max is max_ab J_ab^2, so the corner reduction holds IFF sigma_max(J)=max_ab|J_ab|, decided exactly by the rational PSD test (max entry^2)I - J^T J >= 0 (all principal minors >= 0). One-body term iff h single-axis. Disjoint-support sums iff each term's criterion holds (verified). This refines records/ladder-single-string's 'sufficient not iff' to an exact iff for these cases and recovers its witnesses. Instrument 6/6 PASS, certified bounded run verify-run1 (manifest valid), independent audit PASS-WITH-CAVEATS (iff confirmed, 0 disagreements over 3000 J; the audit's overlapping-support counterexample proves the disjoint hypothesis necessary). No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
