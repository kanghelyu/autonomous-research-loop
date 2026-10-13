# Run 2026-10-04-masa-ladder-2to3

| | |
|---|---|
| opened | 2026-10-04T04:19:12+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/ladder-2to3` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T04:24:02+08:00 |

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
- terminal reason: The passage is carried and certified. It is PARTIAL, not SOLVED, because it is an organisational/structural closure of a prose gap, not new theory: it fixes the level at which the passage is exact (a single component) and where it first fails (a length-2 path), but the general graph criterion is the territory of records/corner-criterion and records/chain-criterion, and Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: The rung 2 -> rung 3 passage of the two-body ladder (recorded by records/ladder-4-4 as the sole remaining prose-only item): the graph closure factorises over components (whose atomic unit is the single bond), the bond's exact solution with drop modulus J*^2=h_i^2+h_j^2 and tilt, and the earliest graph (a two-edge path) on which the passage is not additive
- gates and the evidence cited for each: S1 component factorisation over all subsets on 200 disjoint two-bond graphs (0 violations); S2 bond solution/drop modulus/threshold on 300 bonds (0 violations); S3 exact two-edge-path defect (full 32 vs parts 127/4); S4 single-bond zz is single-string (corner reduction holds); S5 checks/controls; S6 calibration; certified bounded run verify-run1 manifest valid ALL PASS 6/6; independent audit PASS-WITH-CAVEATS (900 disjoint graphs, 20000 bonds reproduced; boundary-tie caveat folded)

## What the run established

Carried the last prose-only item of the two-body ladder (rung 2 -> rung 3). Rung 2 objective W(S)=sum_{e subset S}J_e^2 - sum_{i in S}h_i^2 factorises over connected components: W(S)=sum_k W_k(S cap V_k) and max W = sum_k max W_k, so a component is the atomic rung-3 unit. The bond's exact solution: W(empty)=0, W(singletons)=-h_i^2, W({i,j})=J^2-h_i^2-h_j^2, max W=max(0,J^2-h_i^2-h_j^2), maximiser {i,j} iff J^2>h_i^2+h_j^2 (drop modulus J*^2=h_i^2+h_j^2), both at the boundary; tilt = W({i})!=W({j}). Earliest non-additivity is a two-edge path (exact defect examples). Verified exactly; 6/6 PASS; certified bounded run verify-run1; independent audit PASS-WITH-CAVEATS. Honest labelling: organisational/structural closure, not new theory. No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
