# Run 2026-10-04-masa-q6-dephasing-pilot

| | |
|---|---|
| opened | 2026-10-04T08:16:40+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q6-dephasing-pilot` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T08:20:31+08:00 |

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
- terminal reason: The exact same-H/different-environment predictions in the XX readout and the P3 fixed-algebra result are certified. It is PARTIAL, not SOLVED: it is a restricted exact statement about one observable at one H, not a general noise-selection theorem; no experimental protocol (P6) or slow/Zeno extension (P5); and it does not establish the program's general goal.
- the criterion discharged by: Q6/P4: H=h(X1+X2)+JZ1Z2, prepare |++>, read XX=X1X2. Exact: no noise => <XX>=1; local X-dephasing => <XX>=1 (indistinguishable from no noise by XX); local Z-dephasing => <XX>(t)=exp(-2(g1+g2)t). P3: the pure-X-dephasing fixed algebra is the commutant of {X1,X2} (dim 4), not H-invariant, yet XX is in it and conserved.
- gates and the evidence cited for each: S1 [H,XX]=0 exactly; S2 L*_X(XX)=0 exactly; S3 L*_Z(XX)=-2(g1+g2)XX exactly; S4 fixed algebra dim 4, non-vacuous annihilation of the four commutant vectors, Z1 not fixed, [H,X1]!=0, XX conserved; S5 zero-rate generators coincide + separation teeth (X vs Z actions differ at positive rates) + Y-dephasing -2(g1+g2) + exact eigenvalue; certified run verify-run1 manifest valid ALL PASS 5/5; independent audit PASS-WITH-CAVEATS (all claims reproduced; Lindblad adjoint verified on 256 basis pairs; two vacuous sub-checks folded)

## What the run established

Q6 physics pilot (plan §3/P4): exact, same-H/different-environment predictions for calibrated two-qubit dephasing in the product-X parity readout. At H=h(X1+X2)+JZ1Z2, X-dephasing is indistinguishable from no noise in XX while Z-dephasing decays it as exp(-2(g1+g2)t); the pure-X-dephasing fixed algebra (commutant of {X1,X2}) is not H-invariant yet XX is conserved. Exact symbolic; certified 5/5; independent audit PASS-WITH-CAVEATS with two vacuous sub-checks found and fixed. Restricted result: not a general noise-selection theorem; no experiment (P6), no Zeno (P5). No product edited; no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
