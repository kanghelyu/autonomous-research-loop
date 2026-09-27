# Run 2027-05-26-masa-n4-general

| | |
|---|---|
| opened | 2026-09-25T07:33:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-n4-general-pair-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:38:24+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-n4-general-pair-coupling
id: 2027-05-26-masa-n4-general
Lane: symbolic.

WHY: Row (HT) decided the off-locus drop at four sites on a declared box (M0 on the pair (1,2), declared
field patterns on sites 3 and 4) with the verdict that adding the sites leaves the n = 2 verdict UNCHANGED
(modulus 0 at every datum). Its own stated boundary is that the box is the declared one only: a GENERAL
coupling on the pair, or fields on sites 1 and 2, are not censused. That is the widening and it is unclaimed.

DELIVERABLES:
(1) Declare a box with a GENERAL coupling on the pair (1,2) (for example M in SVD normal form, or the
    one-parameter families of the off-locus census) with fields on sites 3 and 4, and decide the drop at
    every datum with the exact modulus and maximiser set, or the exact datum where the n = 2 verdict changes.
(2) Decide whether the "unchanged" verdict of (HT) survives the general pair coupling; if it does not, give
    the exact datum and the exact witness for the change.
(3) MANDATORY CONTROLS: (HT)'s six declared data and its modulus-0 verdict reproduced as the M0 slice; the
    n = 2 control (both extra fields off -> modulus 0, F4 = 1 at the maximiser, row (FW)'s value); the
    free-direction fact for a zero-field site; row (HR)'s general bound cited, not re-derived.
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; the dimension counts must state the
convention for a zero-field site; a box statement is a box statement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the four claims passed every channel (verified=4 failed=0 open=0) and the anchored criterion is discharged: the exact assembly law for a general pair coupling, the change of row (HT) verdict with its witness, the exact counts and the four controls
- the criterion discharged by: T1, T2, T3, T4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 T1,T2,T3,T4 frozen; G3 artifacts/out/N4GP.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 T1,T2,T3,T4; G7 ar anchor --met

## What the run established

with a general coupling M = diag(s1,s2,s3) on the pair and declared fields on the two extra sites the four-site modulus is min((s1^2-s2^2)/2, |h3|^2, |h4|^2); row (HT) box is the bisector s1 = s2, so its unchanged reading does not survive a non-degenerate pair
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
