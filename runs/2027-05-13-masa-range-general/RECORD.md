# Run 2027-05-13-masa-range-general

| | |
|---|---|
| opened | 2026-09-25T06:12:08+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-range-general-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:21:43+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-range-general-coupling
id: 2027-05-13-masa-range-general
Lane: symbolic.

WHY: The range [0,2) of the ratio is proved at M0 only. Whether an arbitrary off-locus M has the same
range, or the range depends on the spectrum, is the general form of the campaign's first exact datum off
the rank-one locus, and it is what makes the M0 value more than a single point.

DELIVERABLES:
(1) For a general coupling matrix M on a declared box, decide the exact range of the ratio R at
    maximisers, as a function of M.
(2) Decide whether sup R = 2 is attained or only approached, and give the exact datum and displacement.
(3) MANDATORY CONTROLS: the M0 value 32/25; the rank-1 stratum where the pair route holds; the
    unequal-magnitude boundary of row (FV).
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; if the range is decided only per
spectrum stratum, give each stratum separately.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: in the SVD normal form of a general coupling M with s_1 >= s_2 >= s_3, the ratio at the leading maximiser satisfies R <= s_1(s_1+s_2) with equality only on D = 0, inf R = 0 is attained iff s_1 = s_2, and sup R = s_1(s_1+s_2) is attained iff s_2 = 0 and approached at the puncture otherwise: the campaign's 2 at M0 is the degenerate case s_1 = s_2 = 1
- the criterion discharged by: E1, E2, E3, E4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 E1,E2,E3,E4 frozen; G3 artifacts/out/RANGE.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 E1,E2,E3,E4; G7 ar anchor --met

## What the run established

For a general two-site coupling M the ratio at a maximiser has inf R = 0 (attained iff s_1 = s_2) and sup R = s_1(s_1+s_2) (attained iff s_2 = 0, then s_1^2; approached at the puncture otherwise), so the range is a function of the coupling's spectrum and the campaign's 2 is its degenerate case
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
