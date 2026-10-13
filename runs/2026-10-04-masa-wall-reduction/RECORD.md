# Run 2026-10-04-masa-wall-reduction

| | |
|---|---|
| opened | 2026-10-04T02:36:25+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q3-chain-q4/trae-wall-reduction` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T02:46:00+08:00 |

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
- terminal reason: Reduction, not closure. The n>=14 wall slice is now equivalent to one sign-free inequality (5) on [0,1]^n, and the two exact structural propositions around it are proved and independently audited, but the slice itself is not proved; S8 is float calibration. Q3/M3 therefore remains OPEN.
- the criterion discharged by: Q3/M3 sign elimination: Theorem 1 (the axis-sign maximum in closed form, general moduli), the Corollary identifying the full product-MASA domain with the cube [0,1]^n for the wall question, Prop. 2 (C<=(S1+S2)/2<=Q plus the AM-GM no-go, worst slack +3.4705 at n=14), Prop. 3 (the exact two-corner identity)
- gates and the evidence cited for each: Instrument 9/9 PASS (S1-S9) under the bounded runner, manifest valid ('valid evidence record'); exact arithmetic in every verdict (SymPy identity S6, Fraction rationals S1-S3,S5,S7); floats confined to the labelled calibration S8/S9; mutation teeth S7 fire; independent audit overall PASS with one wording defect fixed and the run re-certified as verify-se-run3

## What the run established

Attacked the last open implication of the M3 route with a new method: exact elimination of the axis-sign degeneracy. Proved that at fixed moduli the quartic is affine in the n-2 independent products eps_i=sigma_i sigma_(i+2), so the sign maximum is a closed-form sum of absolute values; consequently the open wall slice E(.,w_n)<=A_n for n>=14 is EQUIVALENT to one even inequality on [0,1]^n with no discrete variables. Added two exact propositions (C<=(S1+S2)/2<=Q with a calibrated no-go for that relaxation; the two-corner identity for E-A_n). Honest outcome: the slice remains OPEN; this run narrows it and removes its 2^{n-2} sign degeneracy.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
