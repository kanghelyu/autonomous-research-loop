# Run 2027-05-15-masa-nonunit-field

| | |
|---|---|
| opened | 2026-09-25T06:23:01+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-extremal-ratio-nonunit-field` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:26:48+08:00 |

## The question, verbatim

> FROZEN QUESTION — extremal-ratio-nonunit-field
id: 2027-05-15-masa-nonunit-field
Lane: symbolic (kernel only if an inequality is reachable in Lean; declare which).

WHY: Row (HN) closed row (HD)'s residue by proving R < 2 at every admissible pair — but its own stated
boundary is that the proof uses |p_xy|, |q_xy| <= 1, i.e. UNIT field terms, and that the certificate is
sigma_x-specific. A non-unit field is therefore the exact widening the certificate does not cover, and it is
unclaimed.

DELIVERABLES:
(1) Declare a box of field magnitudes (|p|, |q|, and their non-unit values) and decide whether R < 2
    survives there; give the exact bound as a function of the magnitudes, or the exact datum attaining 2.
(2) Decide whether sup R = 2 is ATTAINED or only approached, and give the exact datum and displacement.
(3) MANDATORY CONTROLS: (HN)'s unit-field certificate reproduced as the |p| = |q| = 1 slice; the grid
    maximum 2819041/1609441; the off-restriction coefficient 504/2125; the minimum 0 at D = 32/25.
HONEST BOUNDARY: min_i rho_i <= 0 must never be reported as a drop failure; a bound proved on a declared
box is a box statement; if only the sigma_x reduction extends, say which direction the widening fails in.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: on the declared magnitude box the ratio obeys the exact law R(eps) = s_1^2[(1+eps^2)-rho_a^2 rho_b^2]/eps^2 on the family x_1 = u_1, x_2 = (v_1+eps b)/|v_1+eps b|, so R is unbounded for every rho_a rho_b < 1 with coefficient s_1^2(1-rho_a^2 rho_b^2), the finite bound survives exactly at rho_a rho_b = 1, and the value 2 is attained exactly at (3/5, 1) with eps = 4/5 and displacement 16/41: the unit-field hypothesis of row (HN) is load-bearing and its failure direction is named
- the criterion discharged by: F1, F2, F3, F4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1,F2,F3,F4 frozen; G3 artifacts/out/NONUNIT.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 F1,F2,F3,F4; G7 ar anchor --met

## What the run established

The unit-field certificate does NOT survive a non-unit magnitude box: R = s_1^2 + s_1^2(1-rho^2)/eps^2 on an exact family, hence unbounded for every rho < 1 with exact coefficient s_1^2(1-rho^2), finite exactly at rho_a rho_b = 1, with 2 attained at rho_a = 3/5, rho_b = 1, eps = 4/5 (D = 16/41)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
