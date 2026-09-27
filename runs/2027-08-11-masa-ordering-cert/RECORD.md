# Run 2027-08-11-masa-ordering-cert

| | |
|---|---|
| opened | 2026-09-25T11:40:51+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-maxima-ordering-certificate` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:48:35+08:00 |

## The question, verbatim

> FROZEN QUESTION — maxima-ordering-certificate
id: 2027-08-11-masa-ordering-cert
Lane: symbolic (frozen 2026-09-25 16:35, 15H WAVE 18).
Source: residue of runs 2027-08-01-masa-offaxis-family (row (KJ)) and 2027-08-02-masa-direction-exact (row (KN)).

WHY: row (KN) certified each of the six per-direction maxima EXACTLY (12 and 33/4 rational; four algebraic of
degree 4, each with an irreducible minimal polynomial and a Sturm bracket), and row (KJ) states they are
STRICTLY ordered -- but no run has certified the ORDER as a chain of exact inequalities. Decimal comparison
cannot separate the two closest, and a strict ordering asserted from decimals is exactly the kind of claim this
campaign's apparatus exists to replace.

DELIVERABLES:
(1) Each strict inequality of the chain 12 > (max over (4/5,3/5),(3/5,4/5),(5/13,12/13),(12/13,5/13)) > 33/4,
    as an exact certificate -- a resultant, a Sturm count, or an isolating interval pair.
(2) The full ordering of ALL SIX values with the certificate for each adjacent pair.
(3) MANDATORY CONTROLS: reproduce the four minimal polynomials of row (KN) verbatim and their brackets;
    reproduce 12 and 33/4; reproduce the quartic W(r) and its -(1/25) Q relation at row (JZ)'s witness.

HONEST BOUNDARY: the six declared directions and the declared grid; a decimal comparison is NEVER a
certificate; report min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope: the six per-direction grid maxima are certified as the exact chain 12 > (12/13,5/13) > (4/5,3/5) > (3/5,4/5) > (5/13,12/13) > 33/4, with all five adjacent pairs certified by disjoint rational isolating brackets and exact Sturm counts, and zero decimal comparisons; the four recorded minimal polynomials are reproduced verbatim and tied to the recorded brackets exactly by Res_r(W,N)=0. All five claims passed the final battery (verified=5 failed=0 open=0); an earlier battery of this run failed on its own artifact defect (recorded decimal literals echoed into the output, caught by hardcode_scan and removed) and that failed battery remains archived
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/MOC.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The six declared per-direction grid maxima are strictly ordered 12 > 11.4468... > 10.5926... > 9.3342... > 8.4314... > 33/4, each adjacent pair certified by disjoint rational brackets with exact Sturm counts; row (KJ) decimal-level ordering claim is replaced by exact inequalities and no decimal comparison is used
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
