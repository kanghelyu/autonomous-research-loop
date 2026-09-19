# autonomous-research-loop

An unattended research pipeline for mathematics and mathematical physics.

Give it one question. It runs a literature check, proposes falsifiable claims,
produces executed numeric and symbolic evidence, formalizes the key statement in
Lean 4 + Mathlib, checks that the formal statement was not silently weakened
relative to the original, searches for counterexamples, and renders a
deliverable. It never asks you anything, and it never hangs silently.

---

## Install (for an agent)

Written to be executed, not read. `$SKILLS` is the skills directory of your host
(`~/.workbuddy-ai/skills` for WorkBuddy AI). If you are an agent installing this
on a user's behalf, run these steps in order and stop at the first failure.

### 1. Place the skill

```sh
SKILLS="${SKILLS:-$HOME/.workbuddy-ai/skills}"
mkdir -p "$SKILLS"
git clone https://github.com/kanghelyu/autonomous-research-loop.git "$SKILLS/autonomous-research-loop"
cd "$SKILLS/autonomous-research-loop"
```

### 2. Make the entry points executable

```sh
chmod +x scripts/ar scripts/check_docs.py
```

### 3. Resolve a Python interpreter

`scripts/ar` resolves its own interpreter and needs no configuration. The order
is:

1. `$AR_PYTHON`, if set and executable;
2. `~/.workbuddy-ai/binaries/python/envs/default/bin/python` (WorkBuddy AI's
   isolated interpreter), if present;
3. `python3` on `PATH`.

Note the exact directory name. On a machine that has run both generations of the
tool, `~/.workbuddy-ai/` and `~/.workbuddy/` can both exist and both can contain
a `binaries/python/envs/default/bin/python`. Only `~/.workbuddy-ai/` is searched.
If the venv you installed `sympy` into is the other one, the resolution above
does **not** fail — it silently falls through to system `python3`, and the six
symbolic and recompute channels degrade to `SKIP` with no error. Confirm which
interpreter was chosen before trusting a `SKIP`:

```sh
./scripts/ar --help                    # printed by the entry point when sympy is missing
AR_PYTHON=~/.workbuddy/binaries/python/envs/default/bin/python ./scripts/ar --help
```

Check what it picked, and install `sympy` if it is missing. The entry point
prints a warning when sympy cannot be imported:

```sh
./scripts/ar --help          # warns if sympy is unavailable
"${AR_PYTHON:-python3}" -m pip install sympy
```

To pin a specific interpreter, export `AR_PYTHON` before calling `ar`.

### 4. Verify the installation

Three checks, in increasing cost. All three must pass.

```sh
# 4a. docs and implementation agree (seconds)
./scripts/check_docs.py
# expected: OK -- 10 channels, all subcommands, the documented run layout and
#           the MathAtlas bridge agree with the implementation

# 4b. the CLI is wired up (seconds)
./scripts/ar --help
# expected: a usage line listing every subcommand -- init, status, progress,
#           next, phase, gate, decision, lit, dispatch, exec, add-claim,
#           roundtrip, verify, render, run, finish, mathatlas

# 4c. a full run end to end (seconds; no Lean required)
./scripts/ar init --run /tmp/ar-smoke --question "smoke test"
./scripts/ar run  --run /tmp/ar-smoke --fixture fabrication
# expected: exit status 0, "terminal : EXHAUSTED", and
#           "deliverable PASS paper/negative_result.md"

# 4d. the phase-count post-condition on a run whose phase count differs from its
#     iteration count (seconds; no Lean required). `fabrication` cannot catch a
#     defect here because it renders no HTML.
./scripts/ar init --run /tmp/ar-smoke2 --question "smoke test"
./scripts/ar run  --run /tmp/ar-smoke2 --fixture exhausted
# expected: exit status 0, "terminal : EXHAUSTED", and
#           "deliverable PASS paper/negative_result.md" *and*
#           "deliverable PASS paper/paper.html"

# 4e. the vendored MathAtlas snapshot (about ten seconds; needs numpy and sympy)
./scripts/ar mathatlas boundary
# expected: exit status 0 and "files=48"
./scripts/ar mathatlas selftest
# expected: exit status 0, "ran=118", and "passed=True"
```

If 4c passes, the engine works. The `fabrication` fixture is the right smoke
test: it exercises the whole battery without needing Lean, and it is *supposed*
to end in `EXHAUSTED`. That is a rejected claim, not a broken install.

Keep 4d. The two fixtures fail differently on purpose: `fabrication` renders no
HTML, and in `solved` the phase count and the iteration count happen to be equal,
so neither one distinguishes "the deliverable misstates its run" from "the check
that reads it misparses a correct file". `exhausted` walks six phases in one
iteration, which separates the two numbers and exposes exactly that confusion —
the false `FAIL` recorded as pitfalls item 19.

### 5. Optional: Lean 4 + Mathlib

Needed only for the formalization channels. Without it those channels report
`SKIP` and the run still completes on the numeric and symbolic channels.

```sh
export AR_LAKE=/path/to/lake        # or leave unset for auto-discovery
export AR_MATHLIB=/path/to/mathlib4
```

Auto-discovery looks for `lake` under `~/.elan/toolchains/*/bin/` and for a
Mathlib checkout under `~/WorkBuddy AI/*/lean/mathlib4`, `~/mathlib4`,
`~/lean/mathlib4` and `~/projects/mathlib4`.

### 6. What the agent should do next

Read `SKILL.md`. It is the operating contract: the four hard guarantees, the
phase list, the hard rules, and the ten-channel verification battery. The
non-negotiable rule is that the loop must never ask the user a question during a
run — ambiguities are recorded in `decisions.md` with a default assumption and
its risk, and the run continues.

---

## Quick start

```sh
AR=./scripts/ar

$AR init --run ./runs/myquestion \
  --question "Verify and formalize: sum_{k=0}^{n} C(n,k)^2 = C(2n,n)"

$AR next     --run ./runs/myquestion   # instruction for the current phase
$AR dispatch --run ./runs/myquestion   # the sub-agent plan for this phase
$AR add-claim --run ./runs/myquestion --json workstreams/C1.json   # register a claim
$AR dispatch --run ./runs/myquestion --freeze   # hash the criteria, once
$AR verify   --run ./runs/myquestion   # run the ten-channel battery
$AR gate     --run ./runs/myquestion --gate G2 --ok true \
             --evidence workstreams/C1.json
$AR render   --run ./runs/myquestion   # write the deliverable
```

`ar gate --ok true` does not close on evidence alone: it also requires the phase's
recorded literature pass (`ar lit`) and an `ar dispatch --record` entry for every
role the plan asks for in that phase. A phase whose survey was never recorded, or
whose delegation was silently skipped, cannot be closed. `SKILL.md`'s operating
procedure is the authoritative loop; the sequence above is its shape.

## Delegating to sub-agents

The orchestrator plans, delegates, and records; it does not do the work inline.
Doing everything in one context fills it with Lean error output and failed grid
searches, and the agent ends up summarising its own history instead of working.

Eight role definitions live in `agents/`, in markdown with YAML frontmatter, so
they can be used as-is or dropped into a sub-agent runner's own agents directory:
`arl-scoper`, `arl-literature`, `arl-hypothesist`, `arl-artifact-builder`,
`arl-formalizer`, `arl-adversary`, `arl-scope-keeper`, `arl-writer`. `ar dispatch`
prints which roles the current phase wants, how many of each, and the full
delegation message — a sub-agent starts with a fresh context, so that message is
the whole brief. That brief carries five parts: objective, output format, tools and
sources, boundaries, and the role note — the per-role constraint that does not fit
the other four headings, such as the formalizer's "you hold the Lean language server
and must spend it".

Two properties are architectural rather than advisory:

- **No sub-agent produces a verdict.** Judgement stays with the engine; the battery
  is a program, and a program cannot be persuaded. `VERIFY` dispatches nobody.
- **The adversary is never the builder.** A counterexample search written by the
  author of the claim is a self-review, and a self-review is not evidence.

And one structural guard, because delegation turns a discipline into a trust
problem: a builder that cannot make a check pass can edit the criterion instead, and
its own account would not say so. `ar dispatch --freeze` hashes what each claim says
is checked — the closed form, the declared domain, the limits, the counterexample
search, the Lean statement and its anchors — together with the engine modules that
implement the criteria. `ar verify` then refuses with exit 3 if any of them moved.
The criteria are hashed, never the results: the battery rewrites verdicts into
`claims.jsonl` on every run, so hashing that file would fire on every legitimate run.

`references/dispatch.md` has the full specification, including when *not* to delegate
and the sources this layer was built from.

## Why the design looks like this

Two facts from the 2026 literature set the requirements.

**Autonomy is only as good as its verification signal.** The AI Scientist
reached *Nature* in March 2026 by automating machine-learning research, where an
experiment is cheap and self-scoring. PRBench, the 30-task physics reproduction
benchmark from Peking University, reported that the strongest agent scored 34
percent overall and **0 percent end-to-end success**, with fabricated output
tables as a recurring failure mode. Mathematics has something physics lacks: the
Lean kernel. So the pipeline leans on it, and treats everything else as
supporting evidence.

**Iterative review architectures fail in two specific ways.** DeepMind's AI
co-mathematician documented *false consensus* — a review loop converging on a
flawed argument that is packaged well enough to pass review — and
*non-termination*, where the loop degrades into hallucinated reasoning. Both are
addressed structurally here: a formal kernel cannot be argued with, and every
phase has an attempt cap.

## The three terminal states

None of them is "asked the user".

| State | Condition | Deliverable |
|---|---|---|
| `SOLVED` | every claim verified, no gate unmet | `paper/paper.html`, `paper/paper.tex` |
| `PARTIAL` | some verified, some refuted or open | paper with an explicit open-problem section |
| `EXHAUSTED` | budget spent, or every candidate refuted | `paper/negative_result.md` |

## Examples

`examples/` holds three complete runs, checked in as evidence rather than as
documentation. Each was produced by the shipped code; absolute paths in them
have been reduced to `~`.

| Directory | Terminal state | What it shows |
|---|---|---|
| `examples/solved` | `SOLVED` | 3/3 claims verified. Round 1 of the Lean formalization was a tautology (`arA n = arA n`); the fidelity channels rejected it, the repair loop wrote `roundtrip/C3/round_01.md`, and round 2 passed all three Lean channels. 8 phase transitions, 4 recorded assumptions, 2 archived failures. |
| `examples/exhausted` | `EXHAUSTED` | A false conjecture refuted twice. `symbolic_identity` returns residual `-1`/`+1`, `independent_recompute` reports relative error `1.0`, `counterexample_search` finds the counterexample at `n = 0`. |
| `examples/fabrication` | `EXHAUSTED` | A hand-typed table. `hardcode_scan` finds 10/10 output literals in the source and `probe_sensitivity` sees byte-identical output under perturbation — while `independent_recompute` **passes**, because the typed numbers are correct. The claim is rejected on provenance, not on arithmetic. |

Every run the engine produces contains `progress.log`, the flushed heartbeat.
The checked-in examples ship the run's state and deliverables but not the
heartbeat log; the excerpt below is from a solved run and shows the four
sequential Mathlib imports that make a live run look frozen if you cannot see
them.

## Watching a run that is still going

The pipeline's most expensive step is `lake env lean` on a file that imports
Mathlib, and it writes nothing to disk while it works. Silence is therefore not
evidence of a hang, and not evidence of progress either. Every long-running step
brackets itself with a start and a finish beat:

```sh
$AR progress --run ./runs/myquestion --tail 5
2026-09-18T11:50:14   0.07m  VERIFY  lean.compile  file=C3.weak.lean result=start timeout_s=300
2026-09-18T11:54:31   4.35m  VERIFY  lean.compile  file=C3.weak.lean result=done seconds=256.9 errors=0
```

A `start` with no matching `done` is a wedged step, stated as a fact rather than
inferred from silence, and the `timeout_s` on the `start` beat says when the
bound will fire. `$AR status` prints the last beat and the beat count. The
heartbeat never influences a verdict: no channel reads `progress.log`.

This is not decoration. It was added after a live run sat for seven minutes with
zero writes and no way to tell a slow compile from a deadlock; the heartbeat then
narrowed a separate wedge to one named channel out of ten, which turned out to be
an unbounded sympy call (`references/pitfalls.md`, items 14 and 15).

## Declaring the symbolic domain

sympy cannot decide `Sum(binomial(n,k)**2,(k,0,n)) = binomial(2*n,n)`
unconditionally, because nothing rules out a negative `n`. It returns a
`Piecewise` whose fallback branch still contains the sum, and escalating the
simplification ladder over that expression does not terminate. Declaring the
domain makes the same identity decidable in under 0.3 seconds:

```json
"sympy": {
  "lhs": "Sum(binomial(n,k)**2,(k,0,n))",
  "rhs": "binomial(2*n,n)",
  "free": ["n"],
  "assumptions": {"n": "nonnegative"}
}
```

Accepted kinds: `integer`, `nonnegative`, `positive`, `real`, `complex`. An
undeclared variable stays a plain symbol and is never silently upgraded.

Two consequences worth stating plainly. A symbolic summation bound with no
declared domain is refused up front with an actionable `SKIP` rather than
attempted and abandoned on a timeout. And the resulting verdict is *conditional
on the declared domain*: declaring `nonnegative` when the statement only holds
for `n >= 1` yields a symbolic pass that is wrong at `n = 0`. The declaration is
recorded in the evidence, and the numeric table and counterexample search remain
independent channels for exactly that reason.

An undecided or killed symbolic decision is `SKIP`, never `FAIL`. An unfinished
computation is evidence of nothing, so the claim stays `open` instead of being
reported as refuted.

## Layout of a run

```
<run>/
  run.json                    phase, iteration, budgets, gates, terminal state
  progress.log                heartbeat, one flushed JSON line per step, with timings
  decisions.md                assumption ledger, append-only
  claims.jsonl                claims with per-channel verdicts
  dispatch.jsonl              who was dispatched, when, and for which role
  archive/failures.jsonl      failure archive, append-only
  artifacts/scripts/*.py      every script that produced a number
  artifacts/out/*.json        its output tables
  artifacts/provenance.jsonl  argv, exit code, stdout hash, output hash
  lean/<round>/*.lean         Lean sources, one round per repair iteration
  lean/probes/*.weak.lean     generated weak-tactic probes
  roundtrip/<claim>/round_NN.md   repair instructions
  paper/                      deliverable
  NEXT_STEP.md                instruction for the current phase
```

## The statement-fidelity loop

The problem: an LLM asked to formalize a theorem will, when Mathlib lacks a
lemma, weaken the statement until something compiles. The result is a green file
proving a different, usually trivial theorem — worse than failing, because it
looks verified.

Three machine checks plus a bounded repair cycle:

1. **Anchors.** Numbers and identifiers from the original statement must appear
   in the *actual* declaration in the file, not merely in what the claim
   declares. Numbers that vanish are flagged as dropped constants.
2. **Weak-tactic probe.** The target theorem is replicated once per weak tactic
   in one generated file and compiled once. Any replica that compiles means a
   weak tactic proved the statement. Measured across the two rounds of
   `examples/solved`: 3 errors on the tautology (rejected), 11 errors on the real
   statement (accepted).
3. **Back-translation.** The Lean statement is translated back to natural
   language and compared with the original. The verdict is recorded, and the
   numeric anchors of the two texts are compared mechanically.
4. **Repair.** On failure a precise instruction is written to
   `roundtrip/<claim>/round_NN.md` and the loop re-formalizes. Bounded; on
   exhaustion the claim degrades to `PARTIAL` with the mismatch recorded.

Probe layout requirement: the target theorem must be the last declaration in the
file and proved in tactic mode (`:= by`).

How the formalizer does its half is specified in `agents/arl-formalizer.md` and in
the strategy ladder in `references/protocol.md`. It holds the Lean language server
and is required to spend it: retrieve a lemma by type (`lean_loogle`) or by meaning
(`lean_leansearch`) before writing its name, read `lean_goal` and
`lean_diagnostic_messages` after every single change, trial several tactics at one
node in one `lean_multi_attempt` call, keep a failed-strategy memory, and confirm
the *named* declaration with `lean_verify`. A lemma name recalled from training data
is not a retrieval, and a `lake env lean` exit code of 0 is not a proof — in Lean
4.35 a file full of `sorry` exits 0.

## The verification battery

Ten channels: three structural, six independent mathematical, one falsification.
A claim is `verified` only when at least two of the three structural channels
return `PASS` or `WAIVED`, and at least one independent mathematical channel
returns `PASS`. Any `FAIL` among those forces `failed`, and a `FAIL` in
`counterexample_search` forces it on its own. `SKIP` never counts as a pass, so a
claim nothing could check stays `open`.

| Channel | Prevents |
|---|---|
| `determinism` | nondeterministic or fabricated results |
| `hardcode_scan` | output typed into the source |
| `probe_sensitivity` | no real computation |
| `lean_kernel` | fake proofs |
| `lean_statement_fidelity` | silently weakened goals |
| `lean_obligations` | giving up quietly |
| `symbolic_identity` | wrong algebra |
| `independent_recompute` | wrong tables |
| `limits_special_cases` | wrong regime |
| `counterexample_search` | false conjectures |

## Non-negotiables

- Never ask the user anything during a run. Record the assumption and continue.
- Never put a number in a claim that was not produced by an executed artifact.
- Never leave `sorry` in a Lean file. In Lean 4.35 a file with `sorry` exits 0,
  so the exit code alone proves nothing.
- Never weaken a formal statement so that it compiles. Retrieve the missing lemma
  with the Lean language server (by type or by meaning), or write it; the strategy
  ladder is in `references/protocol.md`.
- Never edit a verification criterion to make a check pass.
- Never close a phase gate without the phase's recorded literature pass and a
  recorded dispatch for every role the plan asks for in that phase. Doing the work
  inline is allowed; leaving no record of the decision is not. `ar gate --ok true`
  refuses (exit 2) without them.
- Never register a theorem — a statement to be proved — as `numeric` or `identity`
  to avoid the formalizer. A proof target is `kind: formal` with a `lean` block, and
  `ar verify` refuses (exit 3) a `formal` claim that declares no Lean statement.
- Never write the deliverable before the run's outcome is fixed. A report that
  states its own terminal state as `None` is a defect in the artifact, not a
  formatting nit; `ar render` fails if it detects one.

## Keeping the docs honest

```sh
./scripts/check_docs.py
```

Asserts that the channel set, the CLI surface, the documented run layout, the
vendored MathAtlas manifest and the generated `agents/*.md` all agree with the
implementation, in both directions: an implemented channel that is undocumented fails
the check just as an undocumented one does, a stated channel count that disagrees with
`verify.py` fails too, and a hand-edit to a generated agent file fails here instead of
surviving until the next regeneration silently reverts it.

It was validated by injecting six inconsistencies and confirming each is caught:
a stale channel name, a removed subcommand, a hyphenated channel count, a
trailing channel count, an undocumented new channel, and a promised file that
`init` does not create. The first version of the count check missed two of those,
which is the point: a checker that always passes is worse than no checker,
because it is trusted.

## Documentation

- `SKILL.md` — the operating contract for the agent.
- `references/protocol.md` — phases, gates, claim schema, strategy ladder, and
  the mapping from the PRBench failure taxonomy to individual channels.
- `references/dispatch.md` — the orchestrator/sub-agent specification: dispatch
  table, delegation contract, effort scaling, the criteria freeze, when *not* to
  delegate, and the sources this layer was built from.
- `agents/` — eight role definitions as markdown plus YAML frontmatter, generated by
  `scripts/write_agents.py` (edit the generator, not the files; `--check` fails on
  drift).
- `references/pitfalls.md` — forty-six defects found while building this, each
  with the false verdict it would have produced.
- `references/mathatlas.md` — provenance of the vendored snapshot, the governance
  rule for its allowlist, the platform defect it works around, and the licensing
  constraint on publishing it.

## MathAtlas bridge

`mathatlas/` is a byte-identical snapshot of a separate research-assistance
project, exposed through `ar mathatlas`. It is optional, offline and read-only,
it sits outside the phase machine, and nothing in it is a verification channel or
contributes to a claim verdict.

```sh
AR=./scripts/ar

$AR mathatlas profile                    # validate the institution profiles
$AR mathatlas retrieve --corpus docs.jsonl --query "modular inclusion"
$AR mathatlas boundary                   # the snapshot against its own manifest
$AR mathatlas boundary --scope run --run ./runs/q1
$AR mathatlas selftest                   # the snapshot's own synthetic suite
```

Exit codes are `0` pass, `1` fail, `2` `REFUSED` (a precondition for a trustworthy
verdict is unmet) and `4` `SKIP` (the question is empty or undecidable here).
Neither `REFUSED` nor `SKIP` is a pass, and both are normal: `profile` exits 2
because the snapshot's validator pins its own runtime, and `retrieve` exits 4 for
a query its ASCII tokenizer reduces to no terms, which is every Chinese query.

Two rules, both about not damaging the snapshot:

- never widen its `share_manifest.json`; that allowlist is its governance, and a
  file the loop wants and the manifest omits needs the author's agreement;
- `boundary --scope run` audits a run tree under ARL's own policy, named
  `arl_run_boundary_v1` in its output — it is not the snapshot's whitelist.

The snapshot carries no licence and belongs to its author, so it must be removed
or licensed before this repository is ever made public. See
`references/mathatlas.md` for provenance, the macOS temp-directory defect the
bridge works around, and what the bridge deliberately refuses to do.

## Requirements

| Component | Needed for | Discovery |
|---|---|---|
| Python 3.11+ | everything | `$AR_PYTHON`, then `~/.workbuddy-ai/binaries/python/envs/default/bin/python`, then `python3` on `PATH` |
| `sympy` | symbolic channels | must be importable by the chosen interpreter — verify it is the one you think it is, see step 3 |
| `numpy` | the vendored MathAtlas engine, hence `ar mathatlas retrieve` and `selftest` | must be importable by the chosen interpreter |
| Lean 4 + Mathlib | kernel channels | `$AR_LAKE` / `$AR_MATHLIB`, else auto-search |
| `pdflatex` | compiling the `.tex` deliverable | optional; the `.tex` is written as pure ASCII |

Missing `sympy` or Mathlib degrades the affected channels to `SKIP`. A claim
whose channels all `SKIP` stays `open`, so the run cannot reach `SOLVED` by
omission — it degrades to `PARTIAL` instead.

The vendored snapshot also declares `onnxruntime` and `tokenizers`, which only its
embedding and model-transport paths need. Nothing the bridge exposes requires
them, so they are not listed above and are not installed.
