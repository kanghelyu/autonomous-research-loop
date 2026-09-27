# autonomous-research-loop

An unattended research pipeline for mathematics and mathematical physics.

Give it one question. It runs a literature check, proposes falsifiable claims,
produces executed numeric and symbolic evidence, formalizes the key statement in
Lean 4 + Mathlib, checks that the formal statement was not silently weakened
relative to the original, searches for counterexamples, and renders a
deliverable. It never asks you anything, and it never hangs silently.

Two things about the shape of this repository matter before anything else:

- **`SKILL.md` is a pointer, not the contract.** The workflow lives in one shared
  workspace (`$ARL_WORKSPACE`, default `$HOME/ARL`) and every agent on the machine reads
  that one copy, so a workflow update reaches all of them at once -- instead of reaching
  whichever copy one agent happened to load. That is not hypothetical: this skill used to
  exist as a full copy in two skills directories, the copies diverged, and five releases
  of a guard were invisible to the runs that needed it. `scripts/check_shared.py` reports
  a fork; `install/attach.sh` replaces one with a symlink.
- **Every run records itself, and every run retrospects itself.** The run ledger, the
  issue ledger and the retrospective live in the workspace (`runs/`, `issues/`, `retro/`),
  and a scheduled weekly job reads a week of them, clusters what the runs independently
  found, and lands the changes -- including engine changes, which no run in flight is
  allowed to make. Workflow-doc changes the run itself demonstrated are landed by the run,
  in its retrospective.

So the loop is: a question in, a verified deliverable out, a record and a retrospective
left behind, and the workflow measurably better the week after.

---

## Install (for an agent)

Written to be executed, not read. If you are an agent installing this on a user's
behalf, run these steps in order and stop at the first failure.

**Read this before step 1 -- where things go.** Two different kinds of thing, and only one of them
is small:

| | size | where |
|---|---|---|
| the workspace (workflow + run ledger + retrospectives: text) | **about 3 MB** | anywhere; `%USERPROFILE%\ARL` on `C:` is fine |
| the environment (Lean toolchain, Mathlib, interpreters, model weights) | **6-10 GB, and growing** | a drive with space -- **on Windows not `C:`** |
| a run's own output (Lean sources, tables, papers) | unbounded | a data drive, outside the workspace (`ar init --run`) |

Nothing large is ever copied into the workspace, and the environment is reached through
`AR_LAKE`, `AR_MATHLIB`, `AR_PYTHON` and `ELAN_HOME` rather than by living in the tree. On Windows:
put it under `D:\lean\`, set those variables, and leave `C:` alone. Full commands:
`install/START-HERE.md` §3; the boundary: `workflow/workspace.md`.

### 1. Place the workspace, and attach every agent to it

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"
sh "$WS/install/attach.sh"        # symlink it into every skills dir found on the machine
cd "$WS"
```

`attach.sh` is what makes the one-copy arrangement hold. It finds the skills directories
on the machine, replaces any *copy* of this skill with a symlink to the workspace, and
moves a diverging copy aside (never deleting it) so the divergence can be read. Re-run it
whenever a new agent is installed:

```sh
sh install/attach.sh --check      # report only: who points here, who has forked
```

An agent whose skills loader cannot follow a symlink gets a copy of the 54-line pointer
instead -- safe, because a pointer names the workspace and carries no workflow of its own.

### 2. Make the entry points executable

```sh
chmod +x scripts/ar scripts/check_docs.py scripts/ledger.py scripts/check_shared.py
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
# expected: OK -- 11 channels, 8 gates, all subcommands, the documented run layout,
#           the MathAtlas bridge, the pointer and the ledger contract agree with the
#           implementation; budgets 54/130 (pointer) and 720/820 (workflow)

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

Read `SKILL.md`, which is 54 lines of pointer, and then `WORKFLOW.md`, which is the
operating contract: the five hard guarantees, the phase list, the hard rules, and the
eleven-channel verification battery. `SKILL.md` also names the two files that are now
part of the loop rather than optional extras: `workflow/ledgers.md` (what to record for
this run, and with which command) and `workflow/retrospective.md` (what to do once
`ar finish` has fixed the terminal state).

The non-negotiable rule is unchanged: the loop must never ask the user a question during
a run — ambiguities are recorded in `decisions.md` with a default assumption and its
risk, and the run continues.

---

## Quick start

```sh
AR=./scripts/ar
RUNS="${ARL_RUNS:-$HOME/arl-runs}"       # NOT ./runs -- that is the ledger

$AR init --run "$RUNS/myquestion" \
  --question "Verify and formalize: sum_{k=0}^{n} C(n,k)^2 = C(2n,n)"

$AR anchor --run "$RUNS/myquestion" --sharpened "the identity holds for every n >= 0" \
           --criterion "C1 verified on the numeric and symbolic channels, and C1's \
statement formalized in Lean with the fidelity channels passing"
$AR next     --run "$RUNS/myquestion"   # instruction for the current phase
$AR dispatch --run "$RUNS/myquestion"   # the sub-agent plan for this phase
$AR add-claim --run "$RUNS/myquestion" --json workstreams/C1.json   # register a claim
$AR dispatch --run "$RUNS/myquestion" --freeze   # hash the criteria, once
$AR verify   --run "$RUNS/myquestion"   # run the eleven-channel battery
$AR gate     --run "$RUNS/myquestion" --gate G2 --ok true \
             --evidence workstreams/C1.json
$AR anchor   --run "$RUNS/myquestion" --met --claims C1 --how "C1 is the identity, \
checked symbolically and recomputed row-wise"        # offer the answer; closes G7
$AR render   --run "$RUNS/myquestion"   # write the deliverable
```

`ar anchor --sharpened ... --criterion ...` goes **before the first claim**, and is
refused afterwards: a criterion written after the claim set is a criterion fitted to
what was proved. `G0` will not close without it, and `SOLVED` is unreachable until
`ar anchor --met` names claims that all passed the battery.

`ar gate --ok true` does not close on evidence alone: it also requires the phase's
recorded literature pass (`ar lit`) and an `ar dispatch --record` entry for every
role the plan asks for in that phase. A phase whose survey was never recorded, or
whose delegation was silently skipped, cannot be closed. `WORKFLOW.md`'s operating
procedure is the authoritative loop; the sequence above is its shape.

### The ledger, around the same run

The run's record is not optional and it is written with a tool, so that the per-run
markdown, the append-only registries and the index cannot disagree:

```sh
AL="$WS/scripts/ledger.py"                      # $WS = $ARL_WORKSPACE, default $HOME/ARL
export ARL_AGENT=<who you are>                  # or pass --agent per command

$AL open    --id 2026-09-20-catalan-identity --question "<the question, verbatim>" \
            --run-dir "$RUNS/myquestion"        # before the run, so the id exists
$AL issue   --id <run-id> --title "..." --severity high --layer engine \
            --evidence "progress.log:41" --false-verdict "..."   # as soon as it is seen
$AL outputs --id <run-id> --path paper/paper.pdf --note "SOLVED"
$AL record  --id <run-id> --terminal SOLVED --summary "..."
$AL retro   --id <run-id>                       # after ar finish; then write it
$AL close   --id <run-id>                       # refuses without a retrospective
$AL index --write                               # refresh runs/README.md, issues/README.md
$AL check                                       # exit 1 on any hole in the ledger
```

`open` before `ar init`, `close` after `ar render`. `$AL check` is what makes the
requirement a mechanism: it fails on a run directory missing `RECORD.md`, `ISSUES.md` or
`OUTPUTS.md`, on a closed run with no retrospective, on an output with no hash, and on an
index that has drifted from the registry.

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
| `SOLVED` | every claim verified, no gate unmet **including G7** (the anchored criterion is discharged by claims that passed the battery) | `paper/paper.html`, `paper/paper.tex` |
| `PARTIAL` | some verified, some refuted or open — **or** every claim verified and the anchored criterion was never discharged | paper with an explicit open-problem section |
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
$AR progress --run "$RUNS/myquestion" --tail 5
2026-09-18T11:50:14   0.07m  VERIFY  lean.compile  file=C3.weak.lean result=start timeout_s=300
2026-09-18T11:54:31   4.35m  VERIFY  lean.compile  file=C3.weak.lean result=done seconds=256.9 errors=0
```

A `start` with no matching `done` is a wedged step, stated as a fact rather than
inferred from silence, and the `timeout_s` on the `start` beat says when the
bound will fire. `$AR status` prints the last beat and the beat count. The
heartbeat never influences a verdict: no channel reads `progress.log`.

This is not decoration. It was added after a live run sat for seven minutes with
zero writes and no way to tell a slow compile from a deadlock; the heartbeat then
narrowed a separate wedge to one named channel out of eleven, which turned out to be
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
  anchor.json                 what the run was asked: the verbatim question, the
                              sharpened question, the criterion, the discharge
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

## Anchoring the run to its question

The drift this guards against is not a defect in any claim. Every round can be
correct, every channel can pass, and the *set* of claims can still have become a
neighbouring problem. No other guard in the engine can see that, because every other
guard is local to a claim: the freeze stops a claim's criterion from moving, the
battery stops a claim from passing unverified, and neither asks whether the claims
answer what was asked. `decide_terminal` used to report `SOLVED` on "no open claim,
some verified, no failed, every gate closed" — a condition the question does not
appear in.

`anchor.json` is the fix, and it is one file with three roles:

| Piece | When | What it stops |
|---|---|---|
| The verbatim question, **copied** from `run.json` by `ar init` | at init | a retyped question, which is a paraphrase, which is the drift itself |
| The sharpened question and the operational criterion, written by `ar anchor --sharpened ... --criterion ...` | in SCOPE, **refused once a claim exists** | a criterion fitted to what was already proved — the one criterion-edit the freeze cannot catch, because it happens before the freeze |
| The discharge, `ar anchor --met --claims C1,C3 --how "..."` | at PAPER | "we proved things" silently becoming "we answered the question" |

`ar dispatch --freeze` hashes the criterion together with the claim criteria, so
narrowing it after the freeze is reported as a tamper rather than a clarification.
Gate `G7` is derived from the file on every read and `ar gate --gate G7` is refused:
the gate that ties the certified claims back to the question must not be closable by
the run it audits. `SOLVED` is unreachable while `G7` is unmet, and a run whose claims
all pass but which never discharges the anchor ends `PARTIAL` and says why.

**What it cannot do.** It checks that the cited claims passed the battery, that the
criterion has not moved, and that the question was not retyped. It cannot check that
those claims *imply* the criterion — that is a judgement. So the criterion and the
claims offered as its discharge are printed in every deliverable, next to the result,
and `arl-scope-keeper` is dispatched against the same file during `REVIEW` with the
instruction to say when the criterion itself looks narrowed to fit the claims.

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

Eleven channels: three structural, six independent mathematical, one falsification, and one
fidelity check between a claim's own prose and the strength its channels actually produced.
A claim is `verified` only when at least two of the three structural channels return `PASS`
or `WAIVED` and at least one independent mathematical channel returns `PASS`. Any `FAIL`
among those forces `failed`; a `FAIL` in `counterexample_search` forces it on its own; and a
`FAIL` in `prose_vs_scope` does too. `SKIP` never counts as a pass, so a claim nothing could
check stays `open`.

The channel-by-channel table, what each one prevents and how it works, is in
`references/protocol.md` -- one owner per list, because two hand-maintained copies of the
same table drift and the copy that drifts is the one being read.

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
- Never let a claim's prose claim more than its `kind` checks. If the statement,
  comment or LaTeX says "theorem", "is proved", "the proof" or "formalized", the claim
  is `formal` and needs a `lean` block; `ar add-claim` refuses the mismatch (exit 2)
  and `ar verify` refuses the battery over it (exit 3). A numerical instance of a
  theorem is not the theorem, and the numeric channels cannot tell the difference.
- Never close a gate by calling the library from a script instead of `ar gate`. The
  prerequisites live on `Run`, so a direct call gets the same refusal — but a wrapper
  written to "call the same API" is the pattern that bypassed every guard in a real
  run. A script that genuinely needs past them passes `scripted_reason="..."`, which
  must say why and is recorded in the failure archive.
- Never write the deliverable before the run's outcome is fixed. A report that
  states its own terminal state as `None` is a defect in the artifact, not a
  formatting nit; `ar render` fails if it detects one.
- Never retype the research question, and never write the criterion after the first
  claim. `anchor.json` holds the verbatim copy, `ar anchor` will not overwrite it, and
  the criterion write is refused once a claim exists — a criterion written after the
  claim set is a criterion fitted to what was proved.
- Never close `G7` by hand and never let a discharge cite a claim that did not pass
  the battery. `ar gate --gate G7` refuses (exit 2); the gate is derived from
  `anchor.json` and satisfied only by `ar anchor --met` over verified claims.
- Never let the writer discharge the anchor. The agent that renders the result must
  not also certify that it answers the question.

## Keeping the docs honest

```sh
./scripts/check_docs.py
```

Asserts that the channel set, the gate list, the CLI surface, the documented run
layout, the vendored MathAtlas manifest, the generated `agents/*.md`, the **pointer**, the
**ledger contract** and the **two size budgets** all agree with the implementation, in both
directions: an implemented channel that is undocumented fails the check just as an
undocumented one does, a stated channel count that disagrees with `verify.py` fails too, a
gate missing from `references/protocol.md`'s list fails because the list is compared with
`state.GATES`, and a hand-edit to a generated agent file fails here instead of surviving
until the next regeneration silently reverts it.

Three of those checks exist only because of v3.0.0's shape, and each one is a failure mode
the pointer introduced:

- **The pointer must resolve.** `SKILL.md` names a workspace; that workspace must exist and
  must hold `WORKFLOW.md`, and every relative path the pointer and the workflow name must be
  in the tree. An indirection that dangles fails silently -- the agent is told to read a path
  and has nothing: not a stale copy, not a partial contract, nothing, and no error.
- **The ledger contract must exist.** The three ledger directories, the four index files and
  every template `scripts/ledger.py` fills in. The template list is *imported from the tool*
  rather than copied here, because a copy of a list is a list that drifts.
- **No document may hardcode a home directory.** The repository is mirrored to other
  machines and follows the user's agents around; `/Users/<someone>/` is wrong everywhere
  else. That is not hypothetical: the anchor suite ran an inline snippet through one
  machine's interpreter, five times, so on any other checkout the suite errored out instead
  of testing the guard it exists for. `LOCAL.md` (gitignored) is where machine-specific
  values go.

Two suites cover the guards that a doc check cannot, because they are about exit codes
and refusal paths rather than about whether a sentence matches the code:

```sh
python3 scripts/check_guards.py                 # every guard still refuses what it should
python3 scripts/tests/test_anchor.py            # the question anchor, G7, the discharge
python3 scripts/tests/test_delegation_gate.py   # the gate prerequisites
python3 scripts/tests/test_gate_guards.py       # the library-level refusal, claim kind vs text
python3 scripts/tests/test_lean_path.py        # the Lean compile cache, against a stub lake
python3 scripts/tests/test_replay.py           # the replay teeth: each fires on a weakened input, quiet on the true one
```

`test_anchor.py` is the one to run after touching anything about the anchor: it asserts
that `G0` refuses without a written criterion, that the criterion write is refused once
a claim exists, that rewriting the criterion after the freeze is reported as a tamper,
that a discharge citing an unverified claim leaves `G7` unmet, that `SOLVED` requires
the discharge and that a legacy tree is not held to any of it.

`check_docs.py` also enforces three budgets: `SKILL.md` (the pointer) at most **130
lines**, `WORKFLOW.md` at most **820**, and the description at most **1700 characters**.
The pointer's budget is tight on purpose: anything that grows there is either a second copy
of the workflow or a rule a run must obey before it has read the contract. `WORKFLOW.md`
inherits the 720-line surface the pointer shed, and gets the same treatment -- move
rationale into `references/` or `workflow/` rather than extending it.

Why a budget at all: the description had grown into a second copy of the contract, and the
file went from ~200 lines to 669 in a single day of releases. The budget makes "the skill
got too big" a failing test rather than an observation made a week later.

The line budget was 620 and was raised to 720 on 2026-09-19. The reason is worth recording
because it is the failure mode of the check itself: at 620 it had started driving
documentation **surgery** rather than documentation **discipline** -- three hard rules were
compressed to their headlines purely to fit, which is the check making the contract worse in
order to make the number smaller. A budget that catches drift is worth having; a budget that
rations a decision the maintainer has already made is not. The way to add is still to move
rationale into `references/` first.

`test_gate_guards.py` exists because of two defects that were found by reading a
finished run's tree rather than by testing: a 23-line wrapper closed `G0`..`G6` by
calling `Run.set_gate` directly and stepped around every CLI-side prerequisite, and 14
of 36 claims asserted a proof in their prose while declared `numeric`. It asserts that
the direct library call now gets the same `GateRefused` the CLI prints, that the refusal
text is *identical* between the two paths, that a stated `scripted_reason` is the one way
past and is recorded, and that a proof-asserting `numeric` claim is refused at both
`add-claim` and `verify` while a teeth-test sentence ("proves nothing about the
complement") is not flagged.

It has been validated by injecting inconsistencies and confirming each one is caught: a
stale channel name, a removed subcommand, a hyphenated channel count, a trailing channel
count, an undocumented new channel, and a promised file that `init` does not create. The
first version of the count check missed two of those, which is the point: a checker that
always passes is worse than no checker, because it is trusted.

The v3.0.0 checks were validated the same way, and they had to be, because each one guards
a failure mode that is silent by construction. Sixteen faults are injected one at a time by
`scripts/check_guards.py` -- which rolls the whole tree back from a snapshot and asserts the
rollback -- and the transcript is in `retro/MAINTENANCE-2026-09-20.md`:

| injected | refused because |
|---|---|
| the pointer aimed at a workspace that does not exist | it is the only thing the agent has to go on |
| a relative path the pointer names that does not exist | a dangling indirection has no partial contract |
| a ledger template renamed without the tool following | the list is imported from the tool, not copied |
| a home directory hardcoded into a document | the repository is mirrored to other machines |
| a home directory hardcoded into a script | same, and this is the one that actually happened |
| the pointer grown past its line budget | the loaded surface is a cost every run pays |
| the run-layout block deleted from `WORKFLOW.md` | the contract is where the layout has to be stated |
| a promise about a run file `init` does not create | the block's promises are still checked |
| a run directory with no `OUTPUTS.md` | `ledger.py check` |
| a run closed with no retrospective | `ledger.py close` refuses, `--force --reason` is the hatch |
| a row hand-written into the generated index | the block is compared exactly, not by containment |
| a second copy of the workflow planted in a skills directory | that is a fork, and it is how five releases went missing |

Three of those fifteen were found *by the injection and not before it*: the pointer-path check
was anchored at the backtick, so every `$WS/...` path matched nothing and the check passed
while checking nothing; the run-layout check accepted a block in *any* document, so deleting it
from the contract left the check green on the strength of a copy in `README.md`; and the index
regenerator appended a second table to a damaged file instead of repairing it, after which the
checker validated the stale table. The third was found because a case **did not** fire.
A demonstration that only confirms what you expected is a demonstration of the expectation.

The run-layout check also gained a *narrowing*: it now scans only the fenced blocks that are
labelled as a run layout, because the workspace-ledger trees in `workflow/` were indented
filenames the old whole-document scan read as promises about a run directory — and the tempting
fix would have been to indent them four spaces to hide them from the checker, which is the
checker dictating the document.

## The workspace: one copy, every agent

The workflow is one directory, and every agent on a machine reads that same directory.
`SKILL.md` is the pointer that names it; `WORKFLOW.md` is the workflow; `runs/`, `issues/`
and `retro/` are what the runs leave behind.

| path | what it is |
|---|---|
| `SKILL.md` | the pointer: the workspace, and the files to read, in order |
| `WORKFLOW.md` | the workflow: guarantees, phases, commands, hard rules, the battery, the anchor |
| `workflow/workspace.md` | how the one-copy arrangement works, and how to attach a new agent |
| `workflow/ledgers.md` | what every run records, where, and with which command |
| `workflow/retrospective.md` | the post-run retrospective, and which layers a run may amend |
| `workflow/campaigns.md` | many questions at one target: the shape that lands runs and the one that crashes, with the numbers |
| `workflow/maintenance.md` | the weekly review contract |
| `workflow/tick.md` | the scheduled campaign tick: the read-only pass, the ACTION LIST, and how the tick improves itself |
| `workflow/templates/` | the templates the ledger tool fills in |
| `runs/`, `issues/`, `retro/` | the ledger: one record per run, the issue registry, the retrospectives |
| `LOCAL.md` | gitignored: this machine's values, so the shipped docs stay portable |

Three layers, and a run's rights are different in each: the **ledger** a run writes and
must; the **workflow** a run may amend, in its retrospective, citing the defect it
demonstrated; the **engine** (`scripts/arlib/**`, the gates, the channels, `check_docs.py`,
the tests) a run may only report on. The engine is the instrument that decides what counts
as a verified result, so the party being judged does not rewrite the criteria -- and the
weekly job, a session with no run in flight, is who lands those.

The whole arrangement is one indirection bought for three things: a fork per agent is
impossible, a workflow update reaches every agent at once, and a week of runs is readable
in one place.

## Installing on another machine

`install/` holds everything generic about getting this engine running somewhere else: the
runbook (`START-HERE.md`), the acceptance test (`install-check.sh`), `attach.sh` (the
one-copy arrangement), `WEEKLY-PROMPT.md` and `TICK-PROMPT.md` (what to paste at a scheduled
host, for the weekly review and for the hourly campaign tick), the Lean
language server's MCP entry, and the sentence to paste at the agent doing the install. The
release bundle is a **build artifact**:

```sh
sh scripts/make-bundle.sh --zip     # writes ~/Desktop/arl-handoff/ and its zip
sh install/install-check.sh         # exit 0 means this machine is good to go
sh install/attach.sh --check        # every agent points at this one workspace
```

Maintainers: `RELEASING.md` is the release procedure, including the step that decides whether a
change belongs in this repository at all (generic) or in the project that produced it
(project-specific).

## Documentation

- `SKILL.md` — the pointer. It names the workspace and the files a run reads first, in order;
  it deliberately carries no workflow of its own.
- `WORKFLOW.md` — the workflow the pointer points at: the five hard guarantees, the phase
  machine, the commands, the hard rules, the battery, the anchor, the fidelity loop.
- `workflow/ledgers.md` — the mandatory record: the three ledgers, `scripts/ledger.py`, and
  what `$AL check` refuses.
- `workflow/retrospective.md` — the post-run retrospective and the layer boundary.
- `workflow/maintenance.md` — the weekly review contract, and the bar for each kind of
  change.
- `workflow/tick.md` — the scheduled campaign tick: what it may read and write, the ACTION
  LIST and the false verdict each class prevents, the time-box, and the tick layer's own bar
  for changing itself. `scripts/tick.sh` is the pass; `install/TICK-PROMPT.md` schedules it.
- `workflow/workspace.md` — the one-copy architecture, attaching an agent, detecting a fork.
- `references/protocol.md` — phases, gates, claim schema, strategy ladder, and
  the mapping from the PRBench failure taxonomy to individual channels.
- `references/dispatch.md` — the orchestrator/sub-agent specification: dispatch
  table, delegation contract, effort scaling, the criteria freeze, when *not* to
  delegate, and the sources this layer was built from.
- `agents/` — eight role definitions as markdown plus YAML frontmatter, generated by
  `scripts/write_agents.py` (edit the generator, not the files; `--check` fails on
  drift).
- `scripts/tests/` — the anchor, gate-prerequisite and gate-guard suites. They assert
  refusal paths and exit codes, which is the part no document can be checked against.
- `references/pitfalls.md` — sixty-three defects found while building this, each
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
$AR mathatlas boundary --scope run --run "$HOME/arl-runs/q1"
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
