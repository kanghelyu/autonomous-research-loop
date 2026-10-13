# Run 2026-10-04-masa-q6-fixed-algebra

| | |
|---|---|
| opened | 2026-10-04T08:21:12+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q6-fixed-algebra` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T08:25:21+08:00 |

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
- terminal reason: The full conserved algebras ker(L*) are certified for the three environments, including the scalar (CI) case for Z-dephasing that the plan requested. It is PARTIAL, not SOLVED: restricted to this two-qubit H and the two axes; not a general noise-selection theorem; P5/P6 and the program's general goal remain open.
- the criterion discharged by: Q6/P3: for H=h(X1+X2)+JZ1Z2 (h,J nonzero), ker(ad_H) has dimension 4 = span{I,XX,YY-(h/J)(X1+X2),(h/J)(X1+X2)+ZZ}; X-dephasing: ker(L*)=span{I,XX} (dim 2) though the dephasing-only fixed algebra is the commutant of {X1,X2} (dim 4), so the exact MASA is not H-invariant but XX is conserved; Z-dephasing: ker(L*)=span{I} (dim 1, scalar CI), no nontrivial conserved observable.
- gates and the evidence cited for each: S1 dim ker(ad_H)=4 with four verified spanning vectors; S2 dim ker(L*_X)=2, dephasing-only kernel dim 4 computed, X1 in it but not in the full kernel; S3 dim ker(L*_Z)=1 (scalar); S4 zero-rate collapse + separation teeth (positive-rate kernels 2 and 1); S5 XX in ker(X) not in ker(Z); certified run verify-run1 valid ALL PASS 5/5; independent audit PASS-WITH-CAVEATS (all claims reproduced; AOA-O=[A,O]A and trace-adjoint identity on 256 pairs verified)

## What the run established

Q6/P3: exact full conserved algebras for the two-qubit dephasing model. Same H, noise along X leaves a 2-dim conserved algebra span{I,XX} while noise along Z leaves only scalars (CI) -- so the fate of the exact MASA depends on both H and the noise axis, the plan's P3 boundary; the exact MASA fails to be H-invariant under X-dephasing yet XX survives. Exact symbolic; certified 5/5; independent audit PASS-WITH-CAVEATS with certificate-strength caveats folded. Restricted result; no general selection; P5/P6 open. No product edited; no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
