# Run 2026-10-04-masa-chain-3term

| | |
|---|---|
| opened | 2026-10-04T05:08:00+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/chain-3term` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T05:52:20+08:00 |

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
- terminal reason: The one-sphere reduction and the exact mixed-alignment criterion for the three-term chain are proved and certified, and pairwise alignment is shown insufficient. It is PARTIAL, not SOLVED: no closed form for the exact maximum of the three-term chain is given (only the reduction to one sphere), and the K>=4 / general-graph analogue of the criterion and the general-graph tightness of U are not characterised. Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: The three-term chain: exact one-sphere reduction max R = max_{|n2|=1}[n2^T J1^T J1 n2 + lam_max(J3 J3^T + (J2^T n2)(J2^T n2)^T)]; exact mixed-alignment attainment criterion max R = U iff exists unit n2 in TRS(J1) cap TLS(J2) with J2^T n2/smax(J2) in TLS(J3) (automatic when smax(J2)=0); pairwise alignment of both adjacent two-term sub-chains is insufficient (exact witness J1=diag(2,0,0), J2=diag(3,3,1), J3=diag(0,5,0): both pairs sharp 13 and 34 but criterion fails, U=38, 34 <= max R < 38).
- gates and the evidence cited for each: S1 R<=U on 622080 exact grid tuples (0 violations); S2 one-sphere reduction upper bound on 248832 exact tuples (0 violations); S3 criterion on 400 designed triples holds 100/fails 300, all 100 attain R=U exactly; S4 pairwise-insufficiency witness; S5 controls (cyclic aligned triple attains U=38; J2=0 automatic); S6 float calibration ~34; certified bounded run verify-run1 manifest valid ALL PASS 6/6; independent audit PASS-WITH-CAVEATS (reduction 96040 cases 0 viol, criterion 206/206 construct R=U and 394 no counterexample, witness 13/34/38/R=34 exact; S2/S3 coverage caveat folded)

## What the run established

Closed the K=3 case of the >=3-term-chain obligation (plan 4.4, card M4). Proved and exactly certified: (A) the four-site path objective reduces to a one-sphere optimisation n2^T A n2 + lam_max(B + c c^T); (B) max R = U iff the top singular subspaces align along the chain (mixed left/right condition), automatic when J2=0; (C) both adjacent pairs can be individually aligned yet the chain misses U (exact witness U=38, criterion fails, 34 <= max R < 38). Exact rational Sylvester/PSD decisions only. Instrument 6/6 PASS, run verify-run1, independent audit PASS-WITH-CAVEATS with the S2/S3 one-direction coverage caveat folded. No product edited; no push, no submission. Open: exact maximum for K=3 and the K>=4 / general-graph analogue.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
