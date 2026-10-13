# Run 2026-10-04-masa-q5-continuous-equality

| | |
|---|---|
| opened | 2026-10-04T03:11:39+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q5-continuous-equality` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T03:21:00+08:00 |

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
- terminal reason: M4's acceptance conjuncts are covered and certified. It is PARTIAL, not SOLVED, because the independent audit showed the corner reduction, the equality condition and the mincut/complexity boundary were ALREADY in the note (thm:varfield, thm:anygraph's proof, rem:graphdp, rem:varcount); this run's genuine increment is the explicit (Z,O) face classification with its dimension and the union/intersection lattice closure of the optimal set. No literature/positioning gate was run for this object, so no contribution claim is made. Q3/M3 wall slice, Q4 (deferred), Q8/P7 (exhausted, kept closed), the 34 formalisation items and long-term A/B/C are untouched.
- the criterion discharged by: Q5/M4 acceptance items: the model iff for ALL maximisers of the graph axis-subset objective, the zero-field/flat-face equality classification as (Z,O) faces with dimension n-|Z|-|O|, the graph encoding, and the algorithm/complexity boundary (cited)
- gates and the evidence cited for each: S1-S3 symbolic identities exact; S4 exhaustive 11808 axes / 28 graphs, 0 mismatches; S5 zero-field free axes + face dimensions; S6 exact Dinic closure 300 graphs; S7 OPT union/intersection lattice 300 graphs; S8 controls fail as required; certified bounded run verify-run1 manifest valid, ALL PASS 9/9; independent audit PASS-WITH-CAVEATS (1.03M + 3.72M independent exact tests, 0 mismatches; no unsupported claim)

## What the run established

Certified M4: for the axis-subset objective of the graph family V=sum_e J_e Z_iZ_j + sum_i h_i X_i, proved for all real weights and all product axes that R=Phi_V/2^n=sum_e J_e^2 u_iu_j + sum_i h_i^2 x_i <= H+max_S W(S) with equality iff (all i: c_i y_i=0) and (every S with omega_S(u)>0 is optimal); the maximiser set is a union of (Z,O)-faces of [0,1]^n of dimension n-|Z|-|O|; the optimal subset family is a lattice under union/intersection (W supermodular + optimality); value/one optimum by maximum-closure mincut (Picard, cited). Instrument 9/9 PASS, certified bounded run verify-run1 (manifest valid), independent audit PASS-WITH-CAVEATS (no counterexample; it correctly flagged that the note already contained the corner reduction, the equality condition and the mincut boundary, so the increment is the face classification and the lattice). No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
