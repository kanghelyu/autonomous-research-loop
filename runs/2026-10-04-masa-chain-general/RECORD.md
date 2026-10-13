# Run 2026-10-04-masa-chain-general

| | |
|---|---|
| opened | 2026-10-04T05:53:45+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/chain-general` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T06:26:04+08:00 |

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
- terminal reason: The iterated alignment criterion for the general K-term chain is proved and certified, and the pairwise-alignment obstruction is shown to hold at every K>=3. It is PARTIAL, not SOLVED: no closed form for the exact maximum of a K>=3 chain is given, and the general-graph (cycle) case is not characterised. Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: The general K-term chain: max R = U iff the forced iterates from a unit n2 in TRS(J1) cap TLS(J2), namely n_{k+1}=J_k^T n_k/smax(J_k) (k=2..K-1), all lie in TLS(J_{k+1}); zero terms decouple into maximal nonzero blocks. The K=3 form equals the run-2026-10-04-masa-chain-3term criterion. For every K>=3 the family J1=diag(2,0,0),J2=diag(3,3,1),J3=diag(0,5,0),J_k=diag(0,c_k,0) has all adjacent pairs aligned yet the criterion fails, so max R<U.
- gates and the evidence cited for each: S1 per-term bound on 11520 exact grid pairs (0 violations); S2 K=4,5 criterion-holds 157/157 attain R=U exactly (150 aligned+150 random); S3 K=3 = predecessor criterion 300/300; S4 strictness family K=3,4,5 (U=38/87/208); S5 controls incl. the audit zero-term false positive (criterion False, maxR=25<U=34); S6 float calibration 34; certified run verify-run1 manifest valid ALL PASS 6/6; independent audit PASS-WITH-CAVEATS (necessity hand-proof, sufficiency 180/180+55/55, K=3 500/500, no necessity counterexample; zero-term branch fixed)

## What the run established

Closed the general-K chain criterion (plan 4.4, card M4): max R = U iff the forced alignment iterates along the chain land in the successive top left singular spaces, with the K=3 case recovering the predecessor's criterion (300/300), and pairwise alignment shown insufficient at every length K>=3 (exact family, U=38/87/208). Exact rational Sylvester/PSD decisions only; designed top-singular data verified. Independent audit PASS-WITH-CAVEATS found and we fixed an unsound zero-term branch (exact false positive, now control S5c); the one-direction coverage caveat is folded. No product edited; no push, no submission. Open: closed-form maximum for K>=3 and the general-graph/cycle case.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
