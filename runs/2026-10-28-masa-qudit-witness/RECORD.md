# Run 2026-10-28-masa-qudit-witness

| | |
|---|---|
| opened | 2026-09-23T14:17:29+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-qudit-witness` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T14:49:22+08:00 |

## The question, verbatim

> At local dimension d=3, does the corner reduction of the note's Ising-chain result fail exactly, with an explicit closed-form instance? Three sentences: is there an explicit Hermitian V on C^3 tensor C^3 and an explicit member C of the note's interpolation family (the orthonormal basis of eigenvectors of cos(theta) Zhat + sin(theta) Xhat, with Zhat = diag(0,1,2) and Xhat = F Zhat F-dagger, F the d=3 discrete Fourier transform) such that Phi_V(C tensor C) exceeds the value at both corners of that family in exact arithmetic; is that same V consistent with the section's numerical paragraph (an interior point beats the corners, and the maximiser is not a coordinate MASA); and what is the exact rational margin and ratio by which the interior point beats the corner?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1,C2,C3
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3; G3 artifacts/out/QWITNESS.json; G4 C1,C2,C3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 anchor

## What the run established

An exact witness that the corner reduction of the note's Ising-chain result fails at d=3. On C^3 (x) C^3 with Zhat=diag(0,1,2) and Xhat=F Zhat F^dagger, V = Zhat(x)Zhat + (Xhat(x)1 + 1(x)Xhat) and the family member C(3/4) = eig(4 Zhat + 3 Xhat) satisfy Phi_V(C(3/4)(x)C(3/4)) = 66349/625 > 97, the corner maximum, computed from the definition in exact arithmetic; the margin is the rational 5724/625 (ratio 5724/60625, 9.4416%), and the same V reproduces the note's numerical paragraph.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
