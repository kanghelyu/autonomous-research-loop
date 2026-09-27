# Run 2027-05-11-masa-pair-axes

| | |
|---|---|
| opened | 2026-09-25T07:02:30+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-pair-locus-axes` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:11:20+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-pair-locus-axes
id: 2027-05-11-masa-pair-axes
Lane: symbolic.

WHY: Run `2027-05-05-masa-per-site-general` proved the per-site modulus exact for a general coupling and
characterised the sharp object as a PAIR iff `M x_b` is parallel to `x_a` (dually `M^T x_a` parallel to
`x_b`) — a block-diagonality condition about the FIELD AXIS, not a rank condition — but only for fields
both along e_z. Whether that condition CHARACTERISES the class where the pair survives for ARBITRARY
field axes is the question the run itself hands over, and it decides how wide row (HA)'s pair really is.

DELIVERABLES:
(1) For arbitrary field axes x_a, x_b on a declared rational box, decide exactly whether
    (M x_b parallel x_a) AND (M^T x_a parallel x_b) is EQUIVALENT to the pair being the sharp object.
(2) If it is not equivalent, give the exact separating datum and the corrected condition.
(3) MANDATORY CONTROLS: the e_z slice reproduced with the run's own values — (25,9) at the rank-1
    separating datum and (26,10) at diag(2,3,-1) — and the equal-magnitude slice c* = sigma - S_centred.
HONEST BOUNDARY: state whether the verdict is for ALL axes or for a declared grid of rational
directions; the (HA)/(FG) pairwise criterion is the object under test, not a redefinition of it.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: for arbitrary field axes the per-site modulus identity and both constancy criteria are decided exactly, so the pair object (|h_a|^2+|Mx_b|^2, |h_b|^2+|M^x_a|^2) is the sharp object iff BOTH conjuncts hold -- site-wise; the declared box splits into four strata with an exact half-pair separating datum, and the four mandatory controls reproduce
- the criterion discharged by: H1, H2, H3, H4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 H1,H2,H3,H4 frozen; G3 artifacts/out/PAIR_AXES.json; G4 ar verify verified=4 failed=0; G5 review/REVIEW.md; G6 H1,H2,H3,H4; G7 ar anchor --met (derived)

## What the run established

The per-site modulus c_a(n_a) = m_a + [(x_a.Mx_b)^2-(n_a.Mx_b)^2]/(1-(x_a.n_a)^2) is constant iff M x_b is parallel to x_a (dual for site b), for ARBITRARY field axes; hence the pair is sharp iff both conjuncts hold, the declared box splits into four strata (both/only-a/only-b/neither) with half-pairs, and the criterion is not rank<=1.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
