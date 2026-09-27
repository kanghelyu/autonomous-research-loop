# Run 2027-05-05-masa-per-site-general

| | |
|---|---|
| opened | 2026-09-25T02:32:22+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-per-site-general-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T03:32:23+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-per-site-general-coupling
id: 2027-05-05-masa-per-site-general
Lane: symbolic. Derived from row (HA)'s own named boundary and lane-l1's handoff item 2.

WHY: (HA) proves the per-site moduli are exact CONSTANTS -- `|h_a|^2 + 1` and `|h_b|^2 + 1` -- but only for the
declared zz coupling. For a general coupling the two sites are not interchangeable and the field axes are not
the coupling axes, so the per-site share should become direction-dependent.

DELIVERABLES:
(1) For a declared family of GENERAL couplings with declared UNEQUAL field strengths, compute the per-site
    moduli exactly and decide the SHAPE of the sharp object: a pair, a per-site-per-direction matrix, or
    neither. Exhibit the exact datum that separates the candidates.
(2) The weighted identity of (HA) -- F(x)-F(y) = sum_i |h_i|^2 d_i + Psi(x)-Psi(y), arbitrary h_a, h_b -- must
    be used as the general frame, since it carries no equal-magnitude hypothesis.
(3) MANDATORY CONTROLS: the zz values (26,10) at (|h_a|^2,|h_b|^2) = (25,9); the equal-magnitude slice
    reducing to c* = sigma - S_centred (rows (FV)/(FX)/(GJ)); and the single-c modulus that EXISTS at the
    weaker site's value 10 while its SHARPNESS fails by exactly 16 -- the distinction (HA) records.
HONEST BOUNDARY: name which couplings are covered and which are not; if the sharp object is not a pair, that
changes how (HA) should be read -- say so explicitly.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: P1-P4 verified at symbolic strength: the per-site modulus for a general coupling is an exact Rayleigh-like quotient of M and the sharp object is a pair iff M x_b is parallel to x_a, strictly stronger than rank M at most 1, with an exact separating datum giving two distinct values 25 and 26 at rank 1
- the criterion discharged by: P1, P2, P3, P4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1-P4 frozen; G3 artifacts/out/PERSITE.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 P1-P4; G7 ar anchor --met

## What the run established

for a general two-site coupling the per-site object is an exact quotient of M, a pair iff M x_b is parallel to x_a (a block-diagonality condition, not a rank condition), and direction-dependent otherwise
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
