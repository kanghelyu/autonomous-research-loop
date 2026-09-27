# Run 2027-08-14-masa-verify-audit

| | |
|---|---|
| opened | 2026-09-25T11:57:02+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-verification-apparatus-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:02:23+08:00 |

## The question, verbatim

> FROZEN QUESTION — verification-apparatus-audit
id: 2027-08-14-masa-verify-audit
Lane: symbolic (frozen 2026-09-25 17:45, 15H WAVE 19).
Source: FIVE varieties seen in this window: ar gate G3 true with a nonexistent evidence path (row (KR)'s ISSUE); a vacuous check that cannot fire (row (KT)'s lane self-caught); a control built from the object it tests, i.e. circular (row (KB)); constants copied from a recorded numeral so the hardcode scan refuses the claim (row (KT)); and a proof-word pre-screen refusing a NEGATED phrase such as 'not a general theorem' in a `gaps` field (row (KU))..

WHY: five distinct times in this window a piece of verification apparatus behaved so that it could be satisfied WITHOUT doing the work, or refused work that was correct. Four were caught by LANES, none by the orchestrator. Each was fixed ad hoc; no sweep has looked at the apparatus as a whole.

DELIVERABLES:
(1) Enumerate every verification mechanism the campaign uses -- the gates G0-G7, the battery channels, the
    proof-word pre-screen, the hardcode scan, independent_recompute, the Lean channels -- and for EACH give a
    concrete case in which it returns a PASSING verdict while nothing has been verified, or a REFUSING verdict
    while the mathematics is correct -- or state that no such case exists and why.
(2) For each mechanism that CAN pass vacuously, propose the smallest check that would close it (e.g. an
    existence test on the evidence path before --ok is honoured), and say whether the check is implementable
    without changing the engine.
(3) MANDATORY CONTROLS: reproduce the five recorded instances -- G3 true with no scripts/ dir and three exec
    calls exiting 2; the dict-length check that cannot fire; the circular corner verdict built from the same
    sigma (row (KB)); 8/8 output literals appearing verbatim in a recorded numeral; and the pre-screen refusing
    a negated 'theorem' in gaps.

HONEST BOUNDARY: an audit of APPARATUS, not a mathematics result; 'this mechanism cannot pass vacuously' is an
acceptable and useful verdict for any of them; do NOT edit the engine or the note -- report to the
orchestrator.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the apparatus is audited at symbolic scope: 19 mechanisms tabulated with a citation and a verdict each; SEVEN can pass vacuously (G3 whose evidence path is never stat-ed; determinism on a constant output; hardcode_scan whose extractor needs a decimal point so integers of any size are invisible; probe_sensitivity satisfied by the emitted probe flag; symbolic_identity vacuous on textually identical lhs and rhs; independent_recompute comparing params with the same artifact it checks; prose_vs_scope returning PASS without reading the prose at symbolic or above) and TWELVE cannot, each with a refusal or SKIP path; THREE can refuse correct work (hardcode_scan, prose_vs_scope, and the proof-word pre-screen, which refused THREE OF THIS RUN OWN CLAIMS at registration because the phrase the proof-word pre-screen matches the regex alternative the proof). The five recorded instances are reproduced with their evidence paths. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen (re-frozen after the pre-screen refused three claims); G3 artifacts/out/VAP.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The verification apparatus has 19 mechanisms: 7 can pass vacuously, 12 cannot, 3 can refuse correct work, and 4 gates are form-only; the pre-screen refused three of this audit own claims for naming it, all closed by re-derivation
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
