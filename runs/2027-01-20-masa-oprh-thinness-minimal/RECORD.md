# Run 2027-01-20-masa-oprh-thinness-minimal

| | |
|---|---|
| opened | 2026-09-24T17:43:43+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-opRH-thinness-minimal` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:48:39+08:00 |

## The question, verbatim

> Row (CL) (run `ar-run-masa-thinness-general-J`) concludes that `op:RH` must hypothesise thinness of the degeneracy locus `Z(Phi)` and must NOT assert thinness of the failure set. Decide whether that hypothesis is MINIMAL for Theorem `thm:generic`: (a) is thinness of `Z(Phi)` actually used, i.e. does the theorem's conclusion fail if one only assumes the failure set's boundary is thin but not `Z(Phi)`? (b) is there a strictly weaker hypothesis (e.g. a codimension count, or the non-vanishing of one named polynomial) that suffices? (c) if thinness of `Z(Phi)` is not sufficient as stated, name the exact additional conjunct. Give the exact sentence `op:RH` should carry after this decision, with every hypothesis named, and file as a `question`-layer issue anything you could not decide rather than widening the statement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (P1,P2,P3) passed every verification channel at symbolic strength; the minimality question is decided: thinness of Z(Phi) is NOT a hypothesis of thm:generic (zero occurrences in its hypothesis window, whose only numbered hypothesis is eq. (RH)), the minimal unproved input is (RH) which is a DENSITY statement, and no strictly weaker sufficient hypothesis is exhibited
- the criterion discharged by: P1, P2, P3 (symbolic scope; exact dependency channel scripts/oprh_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1,P2,P3 frozen; G3 artifacts/out/OPRH.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 P1,P2,P3; G7 ar anchor --met

## What the run established

On declared windows of note/masa-selection-first-example.tex: thm:generic's hypothesis block names exactly ONE numbered hypothesis, eq. (RH) -- the density of the set of V with a finite fully non-degenerate maximiser set -- and the strings Z(Phi), rho, failure and thin occur ZERO times in the theorem window (exact counts, per line and per substring), so thinness of Z(Phi) is NOT USED by thm:generic and is not a minimal hypothesis because it is not a hypothesis at all; the op:RH environment states verbatim that (RH) 'is the only unproved input in Theorem thm:generic'; (RH) is a DENSITY statement and thinness (int E = empty for E the multiple-maximiser locus) is the CONCLUSION; the natural local weakening (ast) is refuted by the note's machine-checked cone counterexample E = {|x| >= |y|}, so no strictly weaker sufficient hypothesis is exhibited; and the two objects (E and Z(Phi)) are separated by an exact witness -- the census datum with a certified unique maximiser whose margin fails (2^2 - 8*1^2 = -4)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
