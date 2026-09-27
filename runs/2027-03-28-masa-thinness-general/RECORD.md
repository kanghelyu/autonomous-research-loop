# Run 2027-03-28-masa-thinness-general

| | |
|---|---|
| opened | 2026-09-25T00:24:03+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-thinness-general-coupling-statement` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:36:17+08:00 |

## The question, verbatim

> The thinness half of (RH) is decided only on the zz slice of the certified graph family, at a datum whose maximiser status is CITED rather than re-proved (row (CL)), and the campaign's corrected reading is that the thin object is the DEGENERACY locus Z(Phi) -- while the failure set {min_i rho_i <= 0} is closed with non-empty interior and therefore not thin at all (rows (BY), (BV), (BR)). Question: state the corrected thinness half for a GENERAL traceless two-body coupling and prove it on a declared class, with the statement's quantifiers explicit. The deliverable is the statement itself (what is thin: the degeneracy locus, the critical locus, or the maximiser-degeneracy locus; over which parameter space; in which topology or measure sense), its proof on the declared class, and a counterexample showing the statement is false for at least one nearby reading that a reader would naturally assume (the campaign has had to correct this reading twice, so a named false neighbour is part of the delivery). If the general statement resists, the deliverable is the sharpest true statement on the declared class plus the exact obstruction as a question-layer issue. Never state that the failure set is thin, and never report min_i rho_i <= 0 as a drop failure. Deliverable: the corrected statement with quantifiers, its proof on a declared class, the false neighbouring reading with its counterexample, and the residual obstruction named.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the corrected thinness statement is assembled and decided on the declared class: the degeneracy locus Z(Phi) is a proper algebraic hypersurface and therefore thin, the failure set is closed and contains an explicit open ball so it is NOT thin, and the natural neighbour Z(Phi) = Z(E) is refuted by an exact rational point on the eliminants non-maximal component
- the criterion discharged by: S1, S2, S3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1,S2,S3 frozen; G3 artifacts/out/THINNESS_GENERAL.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 S1,S2,S3; G7 ar anchor --met

## What the run established

States the corrected thinness half with explicit quantifiers, proves the thin object is the degeneracy locus, and upgrades the interior witness from a point to an explicit open ball; the residual obstruction (the cited maximiser status of the certified tilt) is filed, not widened.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
