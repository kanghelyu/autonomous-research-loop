# Retrospective: run 2026-10-03-masa-nonlocal-repair

- run closed: 2026-10-03T23:26:17+08:00
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-03
- material read: `ISSUES.md`, `RECORD.md`, `records/q3-chain-q4/trae-nonlocal-repair/{START-NOTE.md,CHECKPOINTS.md,REPORT.md}`,
  the four bounded-run manifests, `analytic/FAMILY-EXCLUSIONS.md`, `review/ATTACK.md`.
  Note: this run used the campaign's ledger-level practice (no `ar init` engine directory); there is no `progress.log`,
  `claims.jsonl` or `archive/failures.jsonl` for it — checkpoints live in `CHECKPOINTS.md` and provenance in the
  computation-audit bounded-run manifests.

## 1. What the run established

Two restricted family-exclusion propositions with exact certificates and a disjoint-session audit
("proved as written"), plus two finite negative searches on declared domains (no n>=14 candidate),
and the validated receiving-side integration (17 skills, Lean MCP stage 3).

**Would those claims answer the criterion as it was written before they existed?** No. The ledger question
("install all the related skills and mcps, then start research program according to plan") pointed at the
Q3/M3 missing implication; the claims do not answer it — they exclude two families, and the known-winning
decaying-parity mechanism lies outside both. The run's own report says this in the first paragraph of §5 and
§7; the honest terminal state is PARTIAL.

## 2. Where the workflow cost time

- One extra bounded run: the first certification attempt died on a producer-script defect (`sp.Poly` given a
  distinct equal-named symbol). Cost ~1 minute; caught by the runner's exit status, not by reading the code.
- Two `pgrep` self-match false alarms (the wrapping shell's own command line) before switching to the
  character-class pattern; each cost a verification round.
- The independent audit was a single large sub-agent job; it returned precise findings (equality parenthetical,
  P3 discrimination, wiring note) and was worth its wall time.
- Engine-loop cost: none — the engine was not exercised, so none of the phase/gate machinery was available to
  catch anything; all evidence discipline came from the plan's execution agreement and the computation-audit runner.

## 3. What the run got wrong

| defect | what happened | the false verdict it would have produced |
|---|---|---|
| equality parenthetical in `FAMILY-EXCLUSIONS.md` (draft) | "equality only at u=0 (also u=1 for k<=w)" is literally true only for k>=w; for 0<k<w, u=0 is strict | a reader could cite u=0 as an envelope attainer at 0<k<w, overstating the equality set; corrected in place after the audit, inequality unchanged |
| certification instrument wiring (draft) | P2/P3 re-encode the closed forms independently of the shared `C_A()/C_B()` definitions, so a drift between the two encodings was caught only by the P1 samples (n<=12) | "the certified polynomials are the ones the definitions give" would have been true only by coincidence, and unverified for n>12; closed by the run3 drift guard with its own teeth check |
| `sp.Poly` symbol-object defect | first certification run aborted (TypeError) | none — it failed loudly and produced no result; filed as ISSUE-1 (workflow, observation) |

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| equality parenthetical | question | yes — corrected in the claim text after the audit |
| P2/P3 constant-encoding drift | brief (instrument wiring) | yes — drift guard added to the instrument and certified (run3) |
| `sp.Poly` distinct symbol | workflow | issue filed (ISSUE-1), no workflow edit (single-run observation) |
| engine loop not exercised for this run (ledger-level practice) | ledger/question | observed only; not edited — see "For the weekly job" |

## 5. Would the amendment have been right *before* this run?

- Equality parenthetical: yes — the proof's own algebra (strict negativity of the bracket for 0<u<1) already
  implied the correct statement; only the summary sentence was wrong.
- Drift guard: yes — it is a property of the instrument's construction (two independent encodings), visible
  before any result existed, and it fails in the state it is meant to catch (demonstrated with a mutated definition).
- `sp.Poly` filing: yes as an issue; not as a workflow amendment (no measurable cost beyond one run minute).

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none — no workflow-layer file was amended; the corrections are producer artifacts and the issue ledger) | | |

## Deliberately not landed

| finding | why not |
|---|---|
| engine-loop absence as a workflow violation | every recent masa run in this campaign used the ledger-level practice; a single run's evidence is a thin basis for changing the workflow, and the campaign's own plan prescribes the local start-note practice for these delegated sub-runs |

## For the weekly job

Cluster for the weekly review: **ISSUE-1** (workflow layer, SymPy instrument trap: distinct equal-named symbols
silently keep an expression as a coefficient). Also cross-run pattern worth clustering: ledger-level runs with no
engine directory — `runs/registry.jsonl` lines whose `run_dir` has no `run.json`/`anchor.json`; decide whether the
WORKFLOW's "engine run" language or the campaign practice should move.