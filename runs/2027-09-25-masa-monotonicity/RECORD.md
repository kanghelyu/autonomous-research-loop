# Run 2027-09-25-masa-monotonicity

| | |
|---|---|
| opened | 2026-09-25T14:58:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-monotonicity-not-claimed` |
| status | open |
| terminal state | (not yet fixed) |
| closed | (not yet closed) |

## The question, verbatim

> FROZEN QUESTION — monotonicity-not-claimed
id: 2027-09-25-masa-monotonicity
Lane: symbolic (frozen 2026-09-25 15:02 local, 15H WAVE 36 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Scope: symbolic. Kernel grade is a bonus, not a requirement; declare what the claims actually reach.
Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus". Expected delta +3 to +6.
Source: rows (MF) and (MI), which say it in their own words -- "the endpoint method certifies a SIGN and not a
monotonicity" and "the SIGN is certified, MONOTONICITY is not claimed" -- and the region certificate's
attempts. Drafted by lane L2 with its row and delta; frozen as drafted.

WHY: two consecutive rows explicitly REFUSED to claim monotonicity, and a monotonicity result is what would
let a sign at four data extend to a region -- which is exactly what the region certificate has been attempting
numerically. The property is the difference between a sampled statement and a structural one, and it is the
one thing standing between row (MI)'s declared region and a region argument that does not depend on sampling.

DELIVERABLES:
(1) On a declared box, decide whether the modulus is monotone in each parameter -- exactly, either a monotonicity
    theorem with its hypotheses and its domain stated, or a DECLARED LOCUS of non-monotonicity with the exact
    data on it. A demonstrated non-monotonicity is a result: it names the obstruction to the extension, and it
    must be reported as the answer rather than as a failure to prove.
(2) Say exactly which of rows (MF)/(MI)'s certified data are consistent with the verdict, and whether the
    region they certify can be enlarged under it -- with the enlarged region's boundary if so.
(3) MANDATORY CONTROLS: reproduce row (MF)'s certified moduli inside the obstruction; reproduce row (MI)'s
    positivity region with the sign certified at its four data; and reproduce row (MM)'s structural obstruction
    (the declared rectangle strictly contains the drop-failure region, so no positive re[gion] statement can be
    read off it).

HONEST BOUNDARY: a declared box, and monotonicity in a declared parameterisation -- not monotonicity of the
modulus in general, and not `(RH)`. `thm:generic` stays conditional on `(RH)`. Report `min_i rho_i <= 0`
never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **(not yet fixed)**
- terminal reason: (not yet fixed)
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: (to be filled in)

## What the run established

One paragraph, in the run's own words, stating what the verified claims show -- and, if
the terminal state is `PARTIAL`, which part of the criterion was never discharged.

## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
