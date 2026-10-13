# Run 2026-10-04-masa-graph-multicycle

| | |
|---|---|
| opened | 2026-10-04T07:29:21+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/graph-multicycle` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T07:39:44+08:00 |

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
- terminal reason: The theta graph (cycle rank 2) global-agreement criterion and its multi-path disagreement witness are certified. It is PARTIAL, not SOLVED: no criterion for arbitrary cycle rank (the general condition is a coupled constraint system), no closed-form theta maximum, and higher-dimensional top spaces are not claimed. Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: Theta graph: max R = U iff S=[TLS(J_AC) cap TLS(J_AD) cap TLS(J_AE)] cap the three internal preimages is nonzero and, for nA in S, the forced deliveries B_p=J_{pB}^T J_{Ap}^T nA (p=C,D,E) are pairwise proportional. Clean integer witness J_AC=2XY^T,J_CB=3YZ^T,J_AD=4XZ^T,J_DB=5ZY^T,J_AE=6XY^T,J_EB=7YZ^T: all three 2-edge paths individually aligned yet deliveries disagree (Z,Y,Z), criterion fails, U=139, common tuple R=114.
- gates and the evidence cited for each: S1 bound R<=U on 15360 exact grid pairs; S2 400 constructed rank-one thetas (200 consistent attain R=U, 200 disagreeing fail); S3 clean witness (paths aligned, deliveries disagree, U=139, R=114); S4 agreeing control attains U=139 + non-vacuous relabelling invariance (60 constructed, 30 true); S5 no float device; certified run verify-run1 valid ALL PASS 5/5; independent audit PASS-WITH-CAVEATS (criterion 640/640 own-vs-shipped, 260/260 sufficiency R=U, no necessity refutation, witness maxR=114.0<139)

## What the run established

Extended 4.4 to the smallest multi-cycle graph (theta, cycle rank 2): U-attainment requires the three internally-disjoint paths to deliver the SAME axis at the hub, so individually-aligned paths need not agree (clean integer witness, U=139, common tuple R=114). Exact rational throughout. Independent audit PASS-WITH-CAVEATS found a vacuous relabelling control (fixed to a non-vacuous one); no claim falsified. No product edited; no push, no submission. Open: arbitrary cycle rank and closed-form maxima.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
