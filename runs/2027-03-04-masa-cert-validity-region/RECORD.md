# Run 2027-03-04-masa-cert-validity-region

| | |
|---|---|
| opened | 2026-09-24T22:47:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-certificate-validity-region` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:51:15+08:00 |

## The question, verbatim

> Row (FC) (run `ar-run-masa-per-site-uniform-n`) proves that on the two-degree class represented by the star `K_{1,3}` and the path `P_4` (axes `{x,z}`, magnitudes `{1,2}`, `zz` couplings `{0,1,2}`, 13824 data, 8480 certified) the condition `min_i rho_i > 0` at every certified maximiser is FALSE in every reading of the constant: naive `864/8480`, unit constant `69`, row (DT)'s `2 sqrt 2 - 1` gives `68`, rows (BK)/(BL)'s `2 sqrt 2` gives `57`. Decide the SUFFICIENT side exactly: give the exact set of certified maximisers on which `min_i rho_i > 0` holds in row (DT)'s reading (as a set in the data, not as a count), describe it as a semialgebraic condition, and decide whether it is contained in the single-maximiser stratum or meets the multi-maximiser one. If a closed description is out of reach, give the exact description on a declared sub-box and the named obstruction.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the frozen question's criterion is discharged by M1-M3: the (DT)-positive set is given as 32 strata (68 members), its semialgebraic description is exact, and it is contained in the single-maximiser stratum over the whole box
- the criterion discharged by: M1, M2, M3 (finite scope, exact integers)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 M1,M2,M3 frozen; G3 artifacts/out/CVR.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 M1,M2,M3; G7 ar anchor --met

## What the run established

the sufficient side of row (DT)'s certificate is the exact set of 68 certified data (34 star + 34 path, 32 strata) with sigma=(z,z,z,z) and per-site (A_i^2,S_i) in {(4,0),(4,1),(4,2),(1,0)}; over the whole box all 68 have a unique maximiser, so the set is contained in the single-maximiser stratum
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
