# Run 2027-05-04-masa-family-spectrum

| | |
|---|---|
| opened | 2026-09-25T06:09:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-family-spectrum-determinacy` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:11:56+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-family-spectrum-determinacy
id: 2027-05-04-masa-family-spectrum
Lane: symbolic. Derived from row (GX)'s B1 (the third instance of (FU)'s T3) and lane-l1's handoff item 1.

WHY THIS IS NEXT: EVERY control in the off-locus cluster names a SPECTRUM (rows (FT), (FV), (GY), (GX), (HA)).
If the spectrum does not determine the maximiser FAMILY, then those controls are sound only for the values they
compare and not for the geometry they describe. `diag(s,s,0)` has family {(a,a) : a in the coupling 2-plane};
`M0 = [[0,1,0],[1,0,0],[0,0,0]]` has family {(a, sigma_x a)} -- SAME spectrum (1,1,0), same dimension, DIFFERENT
sets. Lane-l1 reports its own first draft made exactly this error.

DELIVERABLES:
(1) On a declared box of exact rational couplings, exhibit pairs with EQUAL spectra and DIFFERENT maximiser
    families, with the families written down explicitly (not merely "different").
(2) State the invariant: what data DO determine the maximiser family? (Candidate: the pair (U,V) of singular
    frames modulo the stabiliser, or the eigendecomposition of MM^T and M^T M jointly -- test it.)
(3) State exactly what a "control by spectrum" can inherit: for which statements is naming a spectrum
    sufficient, and for which is it not. This is the deliverable that makes the campaign's control practice
    either sound or explicitly limited.
(4) MANDATORY CONTROLS: `diag(s,s,0)` -> {(a,a)}; `M0` -> {(a, sigma_x a)}; the (FU) T3 pair `M0`/`M1`
    (both spectrum (1,1,0), one closing and one not); and the multiplicity law `dim = k-1` (row (GU)) must be
    reproduced for every exhibited coupling.
HONEST BOUNDARY: a family not determined by the spectrum is NOT automatically a failure of any landed row --
state which rows' conclusions are unaffected and which would need re-reading.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 claims verified at symbolic scope: the spectrum does not determine the maximiser family, with 72 distinct families on one spectrum
- the criterion discharged by: E1,E2,E3,E4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 E1-E4 frozen; G3 artifacts/out/FAMILY_SPECTRUM.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 E1-E4; G7 ar anchor --met

## What the run established

The family is exactly {(Mb,b): b in rowspace(M)}; on D1 (72 matrices, singular values (1,1,0)) there are 72 distinct families, so the spectrum does not determine it; the invariant is the row/col space pair with the isometry; dim = k-1; a spectrum-only control inherits only sigma_1, k and dim
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
