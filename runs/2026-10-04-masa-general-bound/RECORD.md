# Run 2026-10-04-masa-general-bound

| | |
|---|---|
| opened | 2026-10-04T04:24:48+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/general-bound` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T05:04:43+08:00 |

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
- terminal reason: The bound and its two-term-chain tightness are certified. It is PARTIAL, not SOLVED: the EXACT maximum of a general graph or of a chain of >=3 terms is not given in closed form (the fixed-site reduction does not iterate; sites couple through Segre/rank-one constraints), and the general-graph tightness of U is not characterised. Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: The general per-term-maximum bound R <= U for the axis objective and the exact tightness (alignment) criterion for a two-term chain: max R <= U with equality iff the top eigenspaces of J1^T J1 and J2 J2^T intersect, tested exactly by gap := lam_max(J1^T J1+J2 J2^T)-lam_max(J1^T J1)-lam_max(J2 J2^T)=0 (always <=0, exact algebraic decision)
- gates and the evidence cited for each: S1 R<=U on 65910 exact grid axes / 30 chains (0 violations); S2 alignment gap<=0 always and gap==0 iff aligned (300 pairs, 49/251/0 undecided); S3 misaligned defect U=13/4, max R=3, gap=-1/4; S4 controls (J2=0 aligned; 2xx/3xx aligned); S5 calibration; certified bounded run verify-run1 manifest valid ALL PASS 5/5; independent audit PASS-WITH-CAVEATS (claims reproduced incl. 119100 axes with fields and degeneracy cases; contract-wording caveat folded)

## What the run established

Closed the general-bound question for the axis objective. R=sum_{i<j}(n_i^T J_ij n_j)^2+sum_i(h_i.n_i)^2 <= U=sum_{i<j} sigma_max(J_ij)^2+sum_i|h_i|^2. For a two-term chain, max continuous R=lam_max(J1^T J1+J2 J2^T) and U=sigma_max(J1)^2+sigma_max(J2)^2, so max R<=U with equality IFF the top eigenspaces of J1^T J1 and J2 J2^T intersect, tested exactly by gap=lam_max(C)-lam_max(A1)-lam_max(A2)=0 (real algebraic, always <=0). Misaligned terms make it strict (exact defect U=13/4, max R=3, gap=-1/4). Instrument 5/5 PASS, certified bounded run verify-run1, independent audit PASS-WITH-CAVEATS (119100 axes with fields, degeneracy cases; contract wording corrected). No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
