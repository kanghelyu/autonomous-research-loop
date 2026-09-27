# Run 2027-03-03-masa-drop-char-k-kernel

| | |
|---|---|
| opened | 2026-09-24T22:16:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-char-k-site-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:24:15+08:00 |

## The question, verbatim

> Row (DE) and its successor prove the `k`-site characterisation: the admissible set is an `IsGreatest` with greatest element `(25 + tau)/k` for the declared normalised `k`-site functional, and the openness radius is `k`-independent so the single-site radius law holds only at `k = 1`. Lift the `k`-site statement to general `k` in KERNEL scope rather than for each declared `k`: state the theorem for arbitrary `k >= 2` with `tau >= 0`, prove the two halves (the modulus `(25+tau)/k` as an `IsGreatest`, and the radius `(25+tau)/2`), and state exactly which part resists general `k` if any --- naming the missing lemma as a `question`-layer issue rather than widening the claim.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified, the two halves at kernel scope; the anchored kernel criterion is discharged and nothing resists general k
- the criterion discharged by: K1,K2 (kernel), K3 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1..K3 frozen; G3 artifacts/out/KSITEKERNEL.json + lean/round1/C1.lean; G4 ar verify 2 kernel + 1 symbolic; G5 review/REVIEW.md; G6 K1..K3; G7 ar anchor --met

## What the run established

The k-site characterisation is at kernel scope for an arbitrary natural number of sites: full_support_copt gives (25+tau)/k as an IsGreatest and radius_sign gives the (25+tau)/2 threshold, both under the site-number binder, the file re-compiles with 0 errors and 0 warnings, and no declaration instantiates a site number, so NOTHING resists general k.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
