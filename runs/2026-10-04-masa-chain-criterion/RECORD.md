# Run 2026-10-04-masa-chain-criterion

| | |
|---|---|
| opened | 2026-10-04T04:01:23+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/chain-criterion` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T04:18:27+08:00 |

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
- terminal reason: The two-term chain criterion is exact and certified. It is PARTIAL, not SOLVED: chains of >=3 terms (the fixed-site reduction does not iterate to a single eigenvalue), general graphs, K>=3 single terms, general K-local V, q4/Phi4 (Q3), complex d3 (Q4) and RH remain untouched.
- the criterion discharged by: Exact corner-reduction criterion for a two-term chain (the smallest overlapping-support case, open after records/corner-criterion): max over continuous axes = lam_max(J1^T J1 + J2 J2^T), corner max c = max_{a,b,c}[(J1)_ab^2+(J2)_bc^2], and the corner reduction holds IFF lam_max=c IFF c*I-(J1^T J1+J2 J2^T) is PSD; J2=0 recovers the single-term criterion
- gates and the evidence cited for each: S1 chain criterion 400 pairs (150 holding all gridmax==cornermax; 250 obstructing by PSD certificate); S2 J2=0 recovery 0 mismatches; S3 overlapping obstruction characterised with witness (both terms pass individually, c=9/4, best rational axis 74/25); S4 controls; S5 calibration; certified bounded run verify-run1 manifest valid ALL PASS 5/5; independent audit PASS-WITH-CAVEATS (iff confirmed over 6000 matrices, 0 mismatches; two caveats folded)

## What the run established

Extended the exact corner-reduction criterion to the smallest overlapping case: a two-term chain. For V=(sigma^1)^T J1 sigma^2+(sigma^2)^T J2 sigma^3, fixing the shared site n2 gives max over continuous axes R=lam_max(J1^T J1+J2 J2^T) while the corner max is c=max_{a,b,c}[(J1)_ab^2+(J2)_bc^2]; the corner reduction holds IFF lam_max=c IFF c*I-(J1^T J1+J2 J2^T) is PSD (exact rational test). J2=0 recovers the single-term criterion sigma_max=max|J_ab|. The predecessor's overlapping counterexample is characterised: two terms each passing individually with c=9/4 yet lam_max=3 (best rational axis R=74/25>c). Instrument 5/5 PASS, certified bounded run verify-run1, independent audit PASS-WITH-CAVEATS (iff confirmed, 0 mismatches over 6000 matrices). No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
