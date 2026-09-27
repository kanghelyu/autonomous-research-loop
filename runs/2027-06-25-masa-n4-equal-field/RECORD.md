# Run 2027-06-25-masa-n4-equal-field

| | |
|---|---|
| opened | 2026-09-25T08:29:19+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-n4-equal-corner-with-field` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:32:00+08:00 |

## The question, verbatim

> FROZEN QUESTION — n4-equal-corner-with-field
id: 2027-06-25-masa-n4-equal-field
Lane: symbolic.

WHY: run 2027-06-18-masa-n4-equal-spectra (note row (IS)) decided the all-equal corner s1 = s2 = s3 of row
(IO)'s declared n4 box and found the pair block's own modulus is 0 for every axis pair, so the drop ALWAYS
fails there and "no field can repair it" -- but only with the fields on sites 3 and 4 and ZERO fields on the
pair, which is row (IO)'s declared field pattern inherited unchanged. That exclusion is what makes the phrase
"no field can repair it" narrower than it sounds: row (IA) shows a field on a PAIR site is precisely the
mechanism that can repair a pair block.

DELIVERABLES:
(1) On the all-equal corner with non-zero fields ALLOWED on the pair sites as well, decide again whether the
    drop fails at every declared datum, or exhibit the exact datum where a field repairs it.
(2) If a field can repair the corner, give the exact threshold in the field strength on both declared
    corrections, and compare it with row (IA)'s threshold 2 tau^2 <= 1 for the circle.
(3) MANDATORY CONTROLS: row (IS) reproduced on its own box (21 declared data, all vanishing, the maximisers
    (u,u) and (w,w) with u.w = 0 giving displacement 2 and ratio 0); row (IO)'s assembly law reproduced on
    the non-degenerate spectra; and row (IA)'s circle-survival threshold reproduced on the pair.

HONEST BOUNDARY: a declared box of spectra and field patterns only; the corner is a DEGENERATE case and must
be reported as its own row rather than merged into the general one, so state explicitly which of (IS)'s and
(IO)'s counts change; state the field convention (row (HA)'s) explicitly; min_i rho_i <= 0 is never reported
as a drop failure; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the all-equal corner of row (IO)'s four-site box IS repaired by a field -- but only on the pair sites: with a uniform field h = lambda uhat on both pair sites the pair block's maximum is exactly s^2 + 2 lambda^2, the difference identity F_pair(x) - F_pair(y) = s^2 (1-e^2) + lambda^2 D gives R = lambda^2 + s^2 (1-e^2)/D >= lambda^2, and the diagonal family n1 = n2 = w (w.uhat = 0) has e = 1 exactly, so the infimum is attained and c*_pair = lambda^2 for every scale s and every direction. The threshold is therefore lambda^2 > 0 (any non-zero pair-site field repairs the block, no threshold), against row (IA)'s circle threshold 2 tau^2 > 1; and through row (IO)'s assembly law the corner's modulus is min(lambda^2, |h3|^2, |h4|^2). Row (IS)'s 'no field can repair it' is correct for its own box (zero pair fields) and is the lambda = 0 slice of the same formula, reproduced here with the maximisers (u,u), (w,w) at displacement 2 and ratio 0 for s in {1,2,3}.
- the criterion discharged by: Q1, Q2, Q3 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1-Q3 frozen; G3 artifacts/out/N4EQFIELD.json; G4 ar verify 3/3 verified, 0 failed; G5 review/REVIEW.md; G6 Q1-Q3; G7 ar anchor --met

## What the run established

Row (IS)'s 'no field can repair the all-equal corner' holds only while the pair sites carry no field: with a uniform non-zero field on the pair sites the pair block's modulus is exactly lambda^2 for every scale and every direction (threshold lambda^2 > 0, versus row (IA)'s circle threshold 2 tau^2 > 1), so the corner is repaired by any non-zero pair-site field, and through row (IO)'s assembly law its modulus is min(lambda^2, |h3|^2, |h4|^2).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
