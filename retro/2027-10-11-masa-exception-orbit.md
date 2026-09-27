# Retrospective: run 2027-10-11-masa-exception-orbit

- run closed: 2026-09-25 (terminal PARTIAL recorded, phase DONE, all gates met including G7)
- terminal state: PARTIAL
- written by: the orchestrator of the run (inline; the roles were declared inline in `dispatch.jsonl`)
- written: 2026-09-25
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, `anchor.json`, `criteria.freeze.json`, the deliverable,
  and the engine's `arlib/verify.py` and `arlib/state.py` for section 4

## 1. What the run established

At the critical ratio of the constant-field transverse Ising chain, for `n` in `{2,3,4,5}`: the
maximiser set of the reduced functional on the cube is exactly the two extremes, exhibited as an
object by two routes that agree (O2); the stabiliser of `V` in the local unitary group modulo phases
together with the site permutations is `{1, P, rho, P rho}` of order 4, every element fixes both
maximisers, and the orbit count is 2 (O3); the exceptional set in `r = |J|/|h|` is exactly the
criterion `(n-1) r^2 = n`, whose unique positive root is `sqrt(n/(n-1))` (O4). The identity that
carries the `symbolic` strength is the per-bond split of the gap (O1). `n = 2` reproduces the note's
control.

**Would the verified claims answer the criterion as it was written before those claims existed?**
Yes, and the run says which part is *not* its own: the vertex-extremality for all `n` is the landed
kernel row `2026-10-01-masa-critical-tie` (T1--T4), and the cube-to-`(RP^2)^n` passage is the landed
kernel row `ar-run-masa-anygraph-kernel` (C1--C3). The new content is the maximiser set as an
object, the enumerated stabiliser, and the orbit decomposition at `n = 3,4,5`. The one clause not
delivered as a single claim is "for every `n >= 2`", which is reached by composition and is stated
as such in the deliverable and in `review/REVIEW.md`.

## 2. Where the workflow cost time

- **EXECUTE, ~1 minute.** `ar exec --script scripts/orbit_gap.py` resolves the path against the
  *current working directory*, not against `--run`, so the first five `exec` calls failed with
  `FileNotFoundError` on `<project>/scripts/orbit_gap.py` before the absolute path fixed them. The
  runbook's recipe does use `$RUN/scripts/...` (absolute); the run followed `add-claim`'s relative
  convention. Cost: one failed command, no re-verification (nothing had been frozen against it).
- **VERIFY → PAPER, ~5 minutes.** The registration error behind section 3 forced a re-entry to
  EXECUTE, a decision, and the engine-reading that produced the workflow amendment. This is the only
  substantial cost of the run.
- Every other phase produced what it was for, in one pass: SCOPE 3.1 min, LITERATURE+HYPOTHESIS
  12.6 min cumulative, EXECUTE 14.7 min cumulative, VERIFY ~18 min, REVIEW 18.9 min cumulative.
- No Lean compile ran: the anchor's scope is `symbolic` and no claim is `kind: formal`, so the three
  Lean channels report `SKIP` by declaration and not by a missing toolchain. `AR_MATHLIB` was
  exported in every shell regardless.

## 3. What the run got wrong

1. **Claim O5 was registered with no channel the battery counts as independent.** O5's whole content
   is a declared negative search (zero hits with three teeth), and its only mathematical channel is
   `counterexample_search`, which `arlib/verify.py`'s `INDEPENDENT` tuple excludes. The claim
   therefore stays `open`, and `Run.decide_terminal` returns `None` while any claim is open.
   **False verdict it would have produced:** with no divergence recorded, the run would have been
   rendered `EXHAUSTED` — a *negative-result report* for a run with a positive result and four
   verified claims, which is the most misleading outcome this engine can produce.
2. **The repair considered first was the one the freeze exists to prevent.** The available repair was
   to declare `params`/`columns`/`sympy` on O5 so that `independent_recompute` fires. Since O5's
   `statement` is that the hits are zero, the only closed form available is `0` itself: the criterion
   would have been fitted to the result. Refused, and the refusal is recorded as a decision.
   **False verdict it would have produced:** a `verified` claim whose independent channel was
   written after its own result was known — precisely the failure the criteria freeze is built on.
3. **Two `--layer workflow` claims in this run's own prose were initially over-broad** and were
   narrowed before the freeze (the claim about "no other maximiser" is about the cube, and the
   cube-to-manifold passage is cited, not proved). Caught by the run itself while writing `gaps`;
   no false verdict survived into a verdict.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a claim whose only mathematical channel is `counterexample_search` can never be `verified` | engine | no — filed (`--layer engine`, high) |
| `decide_terminal` returns `None` on any open claim, so the documented `PARTIAL` ("some verified and some open") is unreachable and only `EXHAUSTED` remains | engine | no — filed (same issue) |
| the workflow must forbid registering a claim whose whole content is a negative search, and must tell a run to declare the search on the claims it guards | workflow | **yes** — new hard rule in `WORKFLOW.md` |
| the terminal table in `WORKFLOW.md` must name the divergence from `decide_terminal` and say what a run in that state owes | workflow | **yes** — note added under the table |
| `ar exec` resolves `--script` against the CWD while `ar add-claim` takes run-relative paths | engine (CLI) | no — recorded here; low severity, one failed command |
| `sh workspaces/publish.sh <slug>` is a no-op for every `math-*` workspace: the script's table publishes only the six campaign workspaces (`letter`, `hook`, `companion-a`..`d`), so the session prompt's third deliverable step (`RESULT.md`, then `RESULT-READY`, then `publish.sh <slug>`) cannot publish anything for this workspace | brief / project tooling | no — recorded here; the workspace's deliverable is `RESULT.md` + `RESULT-READY`, both written, and `publish.sh`'s own rule 2 forbids copying a `.md` into the share folder, so no substitute path was invented |
| the frozen question itself | question | not a finding |

## 5. Would the amendment have been right *before* this run?

- **The hard rule against negative-search claims — yes.** It is a statement about the channel
  taxonomy (`INDEPENDENT`) and the terminal logic (`decide_terminal`), both of which were true before
  this run existed; the rule does not mention this question, this functional, or this result. A run
  that had read it would have declared the two searches on O2 and O3 (which this run also does) and
  would have reached a terminal state without a registration error.
- **The terminal-table note — yes.** The documentation/implementation divergence is a property of the
  engine as it stood, independent of any claim this run made.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `WORKFLOW.md` | new hard rule: never register a claim whose whole content is a negative search; declare it on the claims it guards | 3.4.4 |
| `WORKFLOW.md` | note under the terminal table: the implemented `decide_terminal` cannot reach the documented "some open" half of `PARTIAL`, and what a run in that state must record | 3.4.4 |
| `retro/CHANGELOG.md` | one line, newest first | 3.4.4 |

## Deliberately not landed

| finding | why not |
|---|---|
| the engine half (`INDEPENDENT` excluding the falsification channel; `decide_terminal` on an open claim) | the engine layer is written by the weekly maintenance job in a session with no run in flight; a run may not edit the criteria that judged it |
| `ar exec` CWD-relative `--script` | engine layer, and one failed command is thin evidence for changing a CLI convention; recorded for clustering instead |

## For the weekly job

- **issue `2027-10-11-masa-exception-orbit` ISSUE-1, layer engine, severity high** — cluster it with
  any other run that landed `PARTIAL` or `EXHAUSTED` while holding a verified claim set: the
  signature is a run whose terminal state does not match its claim table. The recipe for a fix is
  two-part and both parts are in `arlib`: either the falsification channel joins `INDEPENDENT` (a
  negative search with teeth is evidence, and it is the only evidence a falsification claim can
  have), or `decide_terminal` returns the documented `PARTIAL` when the open claims are ones the
  battery could not bless — but the fix must not make an open claim silently terminal without the
  divergence being recorded, or it removes the pressure that produced this retrospective.
