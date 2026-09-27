# Run 2027-08-13-masa-fingerprint-337

| | |
|---|---|
| opened | 2026-09-25T11:31:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fingerprint-whole-key-337` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:39:49+08:00 |

## The question, verbatim

> FROZEN QUESTION — fingerprint-whole-key-337
id: 2027-08-13-masa-fingerprint-337
Lane: symbolic (frozen 2026-09-25 16:35, 15H WAVE 18).
Source: residue of run 2027-07-08-masa-field-aware-fp (note row (KO)).

WHY: row (KO) measured that fingerprinting the WHOLE KEY reaches 328 at every tau -- exactly the exact
sigma1-free real count -- and stays 9 SHORT of the field-canonical 337 because that reading carries (d, lambda),
which no fingerprint of the line and ray carries. The run named the route to close the 9 ("a numeric route to
337 would have to fingerprint (d, lambda) too") but did not walk it.

DELIVERABLES:
(1) Build the fingerprint that ALSO carries (d, lambda) and report its count at every tau in {3,4,5,6,8}: does
    it reach 337, overshoot, or stay short, and by how much exactly.
(2) If it does not reach 337, name exactly which key datum is still missing, or state as the answer that the
    9 is irreducible under fingerprinting.
(3) MANDATORY CONTROLS: reproduce 328 at every tau, the line alone 34, the ray alone 79, and the recorded
    audited counts 337/328; reproduce the exact exclusion of field-blindness (Q(sqrt d1) cap Q(sqrt d2) = Q).

HONEST BOUNDARY: a fingerprint is a HEURISTIC -- no count of it may be promoted to a verdict, and the exact
counts remain the verdict; the exact side stays the recorded AUDITED key so the corrected scalar numerals are
not mixed in; report min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered positively at symbolic scope: the (d, lambda)-carrying fingerprint REACHES the exact field-canonical 337 at every declared tau (F3x exact datum and F3r tau-rounded lambda), with no overshoot; the whole-key fingerprint reaches the exact sigma1-free real 328, the field tag alone removes no merge, and the 9-class residue is exactly the lambda datum rather than irreducible; all five claims passed every channel (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/FPK.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

On R3Q (6048 = 1440+4608, key box 5088) the whole-key fingerprint is 328 and a fingerprint that also carries (d, lambda) reaches the exact field-canonical 337 at every tau in {3,4,5,6,8}: the 9-class residue is the lambda datum, not an irreducible blindness
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
