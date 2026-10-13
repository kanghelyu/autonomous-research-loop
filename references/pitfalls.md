# Pitfalls found while building and testing this engine

Each entry is a real defect encountered during construction, with the false
verdict it would have produced. They are recorded because every one of them
would have been invisible in a passing run.

These are historical incident/fix records, not current scheduling or host-capability instructions.
Retain measurements and original chronology. Current concurrency/owned-process cleanup follows
`workflow/parallelism.md` (not slug `pgrep`), scope/closeout follows
`references/autonomous-execution.md`, and Lean evidence follows `references/evidence-rules.md`.
A past fix may have been superseded; test applicability before reuse.

## 1. A file with `sorry` compiles with exit code 0

**Symptom.** `lake env lean` returns 0 on a file whose proof is `by sorry`. Only
a warning is emitted.

**False verdict it would have produced.** A completely unproved theorem marked
`lean_kernel PASS`.

**Fix.** Never trust the exit code alone. Parse the warning text for
`declaration uses \`sorry\`` and scan the source for `sorry`, `admit` and
`sorryAx`. Both checks are required.

**Secondary trap.** In Lean 4.35 the warning uses backticks, not single quotes.
A regex written for `'sorry'` silently matches nothing, and the check degrades
to "always passes".
## 2. Truncating the proof must keep `:= by`

**Symptom.** The weak-tactic probe cut the file at the last `:= by` and appended
a tactic, producing a file with no `:= by` at all.

**False verdict it would have produced.** Every probe variant failed to compile,
so no weak tactic "closed" the goal, so `too_weak` reported PASS for every
statement — including tautologies. The guard was completely inert while
appearing to work.

**Fix.** Keep `:= by` in the retained prefix. Verified by confirming that `rfl`
closes `arA n = arA n` and that `simp` does *not* close the real statement.
## 3. `simplify(lhs - rhs)` is not a decision procedure for summation identities

**Symptom.** For `Sum(binomial(n,k)^2, (k,0,n)) = binomial(2*n,n)`, sympy returns
`gamma(2*n + 1)/gamma(n + 1)**2 - factorial(2*n)/factorial(n)**2`, which is
identically zero but does not simplify to 0.

**False verdict it would have produced.** A true theorem marked
`symbolic_identity FAIL`, i.e. a correct result reported as refuted.

**Fix.** Escalate through a ladder: `simplify` -> `doit` -> `combsimp` ->
`powsimp`. Confirmed that a deliberately false variant still returns `-1` after
the full ladder, so the fix does not introduce false positives.
## 4. One compile per weak tactic is fragile and slow

**Symptom.** Compiling each weak-tactic variant separately meant ten Mathlib
imports per claim. Under sandbox resource limits the process was killed
(exit 137 / SIGTERM) partway through, and the results were nondeterministic.

**Fix.** Emit a single file containing one renamed replica per tactic and compile
once. Verdicts are derived by mapping reported error lines back to replica line
spans. A replica with no error in its span compiled, i.e. the weak tactic closed
the goal.

**Note.** `aesop` and `exact?` are opt-in (`lean.deep_weak_probe`) because they
can dominate compile time.
## 5. A SKIP is not a PASS

**Symptom.** If `lake` or Mathlib is unavailable, the Lean channels return SKIP.
An aggregate rule that only counts failures would then let a claim pass with no
mathematical channel at all.

**Fix.** `_aggregate` requires at least one channel in the `INDEPENDENT` set to
return PASS. SKIP does not satisfy it. A claim whose only channels SKIP remains
`open`, and the run cannot reach `SOLVED`.
## 6. Structural channels must not apply to purely formal claims

**Symptom.** A claim carrying only a Lean formalization has no script, so
`determinism`, `hardcode_scan` and `probe_sensitivity` all SKIP. Requiring two
passing structural channels would have made every formal claim permanently
`open`.

**Fix.** Structural channels run only when the claim declares a `script`. A
formal-only claim is judged on the independent mathematical channels alone.
## 7. The counterexample search must not share the buggy implementation

**Symptom.** If the falsification script reuses the same helper as the artifact,
a wrong implementation is confirmed rather than exposed.

**Fix.** The counterexample script is a separate file using a different code path
(`math.comb` and an explicit loop over `n`), and it reports the first
disagreeing `n` with both sides printed. In the `exhausted` fixture this is what
refutes the conjecture at `n = 0` instead of letting a consistent-but-wrong table
pass.
## 8. Vacuity via `sorry` in a definition

**Symptom.** A definition written with `sorry` makes every statement about it
compile while meaning nothing.

**Fix.** The forbidden-token scan runs over the whole file, not just proof
bodies, so a `sorry` inside a `def` is rejected as well. The protocol states the
rule explicitly: definitions may not use `sorry`.
## 9. Statement pinning must be verbatim

**Symptom.** Without pinning, the file can define a different `arA`, or prove a
statement with the same name but different content, and still compile.

**Fix.** The claim stores the intended statement text; the channel normalises
whitespace and requires the declared statement to appear in the file. This is
cheap and catches the crude substitution case. The weak-tactic probe and the
anchor check cover the subtler weakenings.
## 10. Budget caps must be checked before, not after, the work

**Symptom.** Checking the budget only at the end of a phase lets a run exceed its
wall-clock limit while waiting for a long compile.

**Fix.** `decide_terminal` is consulted at every phase boundary and
`budget_exhausted` is evaluated first, so a spent budget forces `EXHAUSTED` and a
negative-result report rather than a truncated success.
## 11. The weak-tactic probe needs a cost bound

**Symptom.** Ten weak tactics on a goal with a free variable took about 85
seconds per probe, dominated by tactics that cannot succeed but explore a large
search space before failing.

**Fix.** Emit `set_option maxHeartbeats 40000` at the top of the generated probe
file. Every tactic that would close a genuinely trivial goal closes far below
that cap (measured: `rfl`, `trivial`, `simp`, `simp_all`, `norm_num`, `omega`,
`tauto` and `ring` all closed the tautology under the cap).

**Direction of the residual error.** The cap can only cause a triviality to be
*missed*, never to be invented: a capped tactic reports "did not close", which
makes the probe more permissive, not less. This is a deliberate trade-off, and it
is the reason the anchor check and the back-translation comparison are separate
guards rather than being folded into the probe.
## 12. The anchor check must read the file, not the claim

**Symptom.** The first version compared anchors against
`claim["lean"]["statement"]`, the text the claim *declares* it wants. A file that
had been rewritten to something weaker still carried the declared text in the
claim, so the anchors matched.

**False verdict it would have produced.** A tampered formalization marked
`lean_statement_fidelity PASS`, defeating the entire guard.

**Fix.** `extract_statement` pulls the target declaration out of the file and the
anchors are matched against that. The declared statement is still used, but only
by `lean_kernel` for the verbatim pinning check, where the point is to detect a
mismatch between declaration and file.
## 13. Probe blocks must not re-include the file context

**Symptom.** The probe's per-tactic block was built from `prefix`, which is the
whole file up to `:= by`, not just the target declaration. Each replica therefore
re-emitted the imports, the `def` and the doc comments.

**Two consequences.** Lean reports duplicate declarations, and the computed line
spans were wrong, so error lines were attributed to the wrong replica. A wrong
span mapping can report a tactic as "closing" a goal it never touched.

**Fix.** Build each block from `prefix[len(ctx):]`, the target declaration only,
and compute spans from the prologue's newline count with the stride
`blk.count("\n") + 1`. Verified by asserting that every generated
`theorem ar_weak_i` line falls inside its own recorded span, and that `def arA`
appears exactly once in the probe file.

**Related trap.** `^\s*` in the declaration regex matches the newline that ends
the previous line, because `\s` includes `\n`. The declaration match then starts
one line early, shifting every span. Use `^[ \t]*`.
## 14. A run with no heartbeat cannot be distinguished from a wedged run

**Symptom.** A live `solved` run showed zero file writes for 7 minutes 24
seconds. Nothing in the run directory had changed, and there was no way to tell
whether a Mathlib-importing compile was still working or the process was
deadlocked. The only available response was to kill it, which throws away real
work whenever the guess is wrong.

**Two separate causes, which had to be untangled.**

1. *No progress signal.* `lake env lean` on a file that imports Mathlib writes
   nothing to disk for minutes. Absence of writes is not evidence of absence of
   progress.
2. *A state file that lied.* `run.json` still read `phase: SCOPE`. That was not
   evidence of being stuck either: the fixtures script a fixed plan and never
   called `advance()`, so the persisted phase kept its initial value for the
   entire run. The file was reporting the phase at creation, not the phase in
   progress.

Cause 2 is the more dangerous of the two, because it looks like evidence. A
stale phase field actively misdirects the diagnosis.

**Resolution: it was slow, not deadlocked.** With the heartbeat in place the
same fixture completes and reports the real cost structure:

| step | duration | errors |
|---|---|---|
| `C3.weak.lean` round 1 (tautology) | 113.3s | 3 |
| `C3.lean` round 2 | 70.3s | 0 |
| `C3.lean` (cache hit, shared by 3 channels) | — | — |
| `C3.weak.lean` round 2 (real statement) | 48.6s | 11 |

Four sequential Mathlib imports, about 4.8 minutes in total. The earlier
seven-minute silence was simply this, and the correct response had been to wait,
not to kill. That conclusion was not reachable before the heartbeat existed, and
guessing it would have been luck rather than evidence.

The error counts are also the fixture's point: 3 errors on the tautology means
weak tactics closed most replicas (rejected), 11 errors on the real statement
means none did (accepted).

**Fix.** `Run.heartbeat(event, **fields)` appends one flushed JSON line to
`progress.log` and echoes it to stdout, and every long-running step brackets
itself with a start and a finish beat carrying a duration: phase transitions,
terminal decisions, `lean.compile` (including cache hits and timeouts), each
`exec` script, each claim inside the battery, and the fixture entry point.
`Run.mark_phase` sets the phase for scripted plans without touching iteration,
attempts or budgets. `ar progress` and the last-beat line in `ar status` read
the log back.

**Why flushed, not buffered.** A buffered heartbeat is lost precisely when the
process is killed, which is when it is needed. The write is wrapped so that a
failure to record a beat can never itself abort a run.

**Design note.** The heartbeat is diagnostic only. It must not influence any
verdict: no channel reads `progress.log`, and nothing in the termination logic
depends on it.
## 15. The symbolic channel was unbounded, and its symbol assumptions were being discarded

This is the defect that the heartbeat was built to find, and it is three faults
stacked on top of each other. Each one alone is survivable; together they wedge
a run permanently.

**Symptom.** The `symbolic_identity` channel started and never returned. The
heartbeat narrowed it to a single named channel:

```
0.03m VERIFY  channel  result=start id=C1 channel=symbolic_identity
                <-- no matching finish, forever
```

The channel then had to be narrowed further, which is why `verify_claim` now
emits a beat per channel rather than one per claim.

**Fault 1 -- assumptions were silently discarded.** `_parse` read:

```python
local = {name: sp.Symbol(name, integer=True) for name in free}
local.update({name: sp.Symbol(name) for name in free})   # <- wins
```

The second `update` overwrote every integer symbol with a plain one. The intent
was obviously to declare integrality, and the net effect was the exact
opposite. In sympy this is not cosmetic: `Sum(binomial(n,k)**2,(k,0,n))` with an
unsigned `n` cannot be evaluated unconditionally, so sympy returns a
`Piecewise` whose fallback branch still contains the unevaluated `Sum`. With
`n` declared nonnegative the same expression evaluates to a clean integer.

**Fault 2 -- the ladder put its worst rung first.** The order was
`simplify` -> `doit` -> `combsimp` -> `powsimp`, so the raw
`simplify(expand(lhs - rhs))` ran first. On a summation identity that is both
the most expensive rung and the one documented in item 3 as *not* deciding the
question. The ladder now runs `combsimp` -> `powsimp` -> `doit` -> `simplify`:
the decisive rung first, the historical false-negative rung last.

**Fault 3 -- no bound.** Faults 1 and 2 combined to feed a `Piecewise` into
`combsimp`, which did not terminate within 45 seconds. The Lean probe already
carried `set_option maxHeartbeats` for exactly this class of problem (item 11);
the symbolic channel had no equivalent. Measured, with the same identity:

| declared domain | outcome |
|---|---|
| `n` nonnegative | `PASS` in 0.05-0.27s |
| no assumption | does not terminate |

**Fix.** Three changes, in order of importance.

1. The decision runs in a worker process (`arlib/symbolic.py`, invoked as
   `python -m arlib.symbolic <spec.json>`) under a wall-clock deadline. A single
   sympy call cannot be interrupted from inside the process, so an in-process
   deadline is not a bound at all -- this was confirmed by watching the
   in-process variant get killed while the subprocess variant returns cleanly.
2. The domain is an explicit, declared input: `sympy.assumptions`, e.g.
   `{"n": "nonnegative"}`. It is echoed into the evidence, so a verdict is
   auditable against the domain it was decided on. Undeclared variables stay
   plain symbols and are never silently upgraded to integers.
3. A pre-flight check refuses to run the ladder at all when a `Sum`/`Product`
   bound has no declared domain. That configuration is cheap to recognise and
   expensive to attempt, so it returns an actionable SKIP immediately instead of
   burning the full deadline.

**Verdict semantics.** A killed or undecided decision is `SKIP`, never `FAIL`.
An unfinished computation is evidence of nothing, and `_aggregate` does not
accept SKIP as satisfying the independent-mathematical requirement, so the claim
stays `open` rather than being blessed. Reporting the hang as a refutation would
have been the easy and wrong choice.

**Residual risk, stated plainly.** The verdict is now conditional on the
declared domain. Declaring `nonnegative` when the statement only holds for
`n >= 1` yields a symbolic PASS that is wrong at `n = 0`. That is why the domain
is recorded in the evidence, and why the numeric table and the counterexample
search remain separate channels rather than being folded into this one.

**Substitution trap found while fixing this.** `ch_independent_recompute`
substituted `sp.Symbol(k, integer=True)` into an expression parsed with
`nonnegative` symbols. In sympy, symbols with the same name and different
assumptions are *distinct objects*, so the substitution matches nothing, every
row is skipped, `checked` falls to 0 and the channel degrades to SKIP. The
substitution symbols are now built by the same rule as the parse symbols.
## 16. A docs-consistency checker that cannot fail

**Symptom.** `scripts/check_docs.py` was written to stop the docs drifting from
the code, and its first version reported the tree as consistent. It was
reporting a false pass. Two independent faults, both found by deliberately
breaking the docs and confirming the checker noticed:

1. **False negatives.** The count check was `\b(nine|ten|...)\s+channels?\b`.
   The live text was `nine-channel battery`, with a hyphen, so the check never
   matched the very occurrence it existed to catch. A second shape, `one named
   channel out of nine`, was also invisible.
2. **False positives.** Widening the pattern to catch the trailing form made it
   match `Ten channels: three structural, six independent mathematical ...` and
   read `three` as the total.

The first version also truncated `claims.jsonl` to `claims.json` because the
alternation was written `\.(?:json|jsonl|...)` — Python's regex alternation is
first-match, so `json` wins and the `l` is never consumed. It then reported a
file that was never meant to exist.

A third false positive appeared later, on a different check. The CLI check
matched `\bar\s+([a-z-]+)`, so the line
`chmod +x scripts/ar scripts/check_docs.py` read as the invocation
`ar scripts`. `ar` is now required to be a standalone token
(`(?<![\w/.-])(?:\$AR|ar)`), which also brought `$AR init`-style examples into
scope — they had been invisible because the pattern was case-sensitive and the
README defines an uppercase alias.

**Fix.** The separator is `[\s-]+`; the trailing form requires an explicit `of`
connector rather than a loose span; `jsonl` precedes `json` in the alternation;
and `ar` must not be preceded by a path character.

**The general rule.** A verification tool is itself unverified until it has been
shown to fail. Every check in `check_docs.py` is now exercised by injecting a
deliberate inconsistency and confirming the failure is reported: six injections,
six caught. An always-green checker is worse than no checker, because it is
trusted.
## 17. The deliverable announced its own outcome as `None`

**Symptom.** A run that had reached `SOLVED` produced a paper whose header read:

```
Terminal state IN-PROGRESS --  -- 0 iteration(s) -- generated
```

and an `EXHAUSTED` run produced a negative-result report reading:

```
- terminal state: **None**
- reason: None
- generated: None
```

**Cause.** The fixtures called `render_html` / `render_tex` / `render_negative`
themselves, at the end of the PAPER phase. `run_fixture` only called
`run.finish(...)` *after* the fixture returned. So every deliverable was
rendered while `meta["terminal"]`, `meta["terminal_reason"]` and
`meta["finished"]` were still `None`.

**Why this one is worse than it looks.** It is a defect in the artifact whose
single job is to state the outcome, and it appears in the one place a reader is
most likely to trust without checking. The failure mode this whole engine is
built to prevent is a plausible-looking artifact that does not say what it
claims to say; this was that, in the deliverable itself. Nothing caught it
because no check read the rendered output — the battery verified the claims, not
the report about the claims.

**Fix, in two parts.**

1. **Ordering.** Rendering is a function of the final state, so it now happens
   after the state is final. Fixtures declare *which* deliverables they produce
   (`out["render"] = ["html", "tex"]`); `run_fixture` fixes the terminal state
   first and then applies the renderers. A fixture no longer decides *when* a
   deliverable is written.
2. **A post-condition.** `deliverable_check` reads each rendered file back and
   asserts that it states the run's real terminal state and contains no
   unfinalised placeholder (`IN-PROGRESS`, `terminal state: **None**`). The
   fixtures apply it automatically, and `ar render` applies it too and exits
   non-zero on failure, so the CLI path is covered as well.

**Why a post-condition and not just the reordering.** "We render after finish"
is an implementation detail that a future edit can silently break. "The
deliverable states the outcome" is the property that actually matters, and it is
now checked directly.

**Validated by making it fail.** Rendering a run whose terminal state is unset
returns `FAIL -- contains the unfinalised placeholder 'terminal state: **None**'`,
and re-rendering the same run after `finish()` returns `PASS`. A post-condition
that cannot fail is decoration.
## 18. `decide_terminal` cannot reach `PARTIAL` when a claim is legitimately open

**What the docs say.** `SKILL.md` and `README.md` both list three terminal states, with
`PARTIAL` defined as "some claims verified, some **refuted or open**".

**What the code does.** `state.py:decide_terminal` reads

```python
open_ = [c for c in claims if c.get("status") == "open"]
if open_:
    return None
```

so a run with one verified claim and one honestly-open claim returns `None`, `ar finish`
prints `no terminal condition reached yet`, and the only way out is budget exhaustion,
which then reports `EXHAUSTED` — a *wrong reason* ("budget spent") for a state that is
really "answered in part, with a stated open problem". The `open` branch is therefore
unreachable in the sense the docs intend: `PARTIAL` can only be reached via a **refuted**
claim, never via an open one.

**False verdict it produces.** A run that verifies the checkable part of a question and
correctly declines to claim the unproved universal statement is reported as `EXHAUSTED`
(budget spent) instead of `PARTIAL` (open problem). The reader is told the loop ran out of
resources when in fact it finished the work it could do.

**Workaround used by the agent-mode driver.** Register at least one claim that a
counterexample search genuinely **refutes**, so that `verified and failed` holds and
`PARTIAL` is reached with an accurate reason. This is honest only when such a refutation
actually exists; it must not be manufactured to satisfy the state machine.

**Fix (not applied here, to avoid changing a verdict-bearing state machine unattended).**
Either treat `open` as compatible with `PARTIAL`
(`if open_ and not verified: return None`, else fall through), or add an explicit
`ar finish --state PARTIAL` override that records the reason verbatim.
## 19. The deliverable post-condition reported a false `FAIL` on `paper.html`

**What the code did.** `driver.py:deliverable_check` confirms that each rendered
deliverable states the run's real phase count. It read the number with a permissive gap:

```python
m = (re.search(r"phase transitions?[^0-9\n]{0,16}(\d+)", text, re.I)
     or re.search(r"(\d+)\s+phase transitions?", text, re.I))
```

The renderers do not agree on where the number goes. `render_tex` and `render_negative` put
it last (`Phase transitions: 6`), but `render_html` puts it first and inserts a pluralising
`(s)` between the phrase and the comma:

```html
6 phase transition(s), 1 iteration(s)
```

The `[^0-9\n]{0,16}` gap consumed `(s), ` and captured the **iteration** count, because the
only numbers inside the window were the phase count on the left and the iteration count on
the right. The first alternative therefore returned `1` where the true value was `6`.

**How it was found.** `ar run --run DIR --fixture exhausted` on a clean install. The fixture
walks six phases in one iteration, so phases (`6`) and iteration (`1`) differ and the
collision is exposed:

```
PAPER POST-CONDITION FAILED: paper/paper.html states 1 phase transition(s) but 6 were visited
```

The rendered file was in fact correct — it said `6 phase transition(s), 1 iteration(s)`. The
checker was wrong. Earlier fixtures had not exposed this because `fabrication` renders no
HTML, and in `solved` the two counts coincide.

**False verdict it produces.** A correct deliverable is reported as a failure of its own
post-condition, and `run_fixture` then writes that verdict into `archive/failures.jsonl` with
`kind: DELIVERABLE`. The archive is declared append-only first-class evidence, so the false
verdict is permanent and indistinguishable from a real one; the `failures archived` KPI is
inflated by the same amount. A check that cannot distinguish "the deliverable is wrong" from
"my regex is wrong" is the mirror image of item 16 -- that one could not fail, this one fails
when it should pass.

**Fix (applied).** Both orders are kept, but the gap is no longer a wildcard, and the plural
marker is a non-capturing optional group:

```python
m = (re.search(r"phase transitions?(?:\(s\))?[\s:=\-]*(\d+)", text, re.I)
     or re.search(r"(\d+)\s+phase transitions?(?:\(s\))?", text, re.I))
```

Note the parenthesisation: `\(s\)?` would make the `?` bind to `)` alone, so the pattern
would *require* a literal `(` and would then silently fail every non-HTML deliverable --
`re.search` would fall through to the second alternative, so the mistake would not announce
itself on the HTML path that is being tested. `(?:\(s\))?` is the intended group.

Verified against all four rendered forms: `6 phase transition(s), 1 iteration(s)`,
`Phase transitions: 6. Iterations: 1.`, `- phase transitions: 6`, and a text with no count at
all (which must still be reported as "does not state the phase count").
## 20. The MathAtlas bridge would have written bytecode into the vendored snapshot

**What the code did.** `mathatlas_bridge._load` imports the vendored modules with
`importlib.util.spec_from_file_location(...).exec_module`. `SourceFileLoader` writes a
`__pycache__` directory beside the source unless `sys.dont_write_bytecode` is set, and
the first version of the bridge did not set it.

**Why it looked fine.** The agent environment exports `PYTHONDONTWRITEBYTECODE=1`, so
every run in the environment where the bridge was written left the snapshot clean. The
invariant held for reasons that had nothing to do with the code. On a stock machine the
first `ar mathatlas retrieve` creates
`mathatlas/pipelines/experiment_local_v1_0/__pycache__/`, and the snapshot is no longer
the thing it is claimed to be.

**False verdict it produces.** The snapshot's stated property is "byte-identical to the
reviewed fork". One bridge call is enough to make that false, and no check reports it:
`scripts/check_docs.py` deliberately ignores `__pycache__` when verifying the snapshot
against its manifest, because a bytecode cache is not part of any reviewed source set
and refusing it would fail on every machine that has ever imported the tree. The claim
would therefore rot while the checker printed `OK` — the exact shape of item 16, a
checker that cannot fail protecting a claim it cannot test.

**How it was found.** While fault-injecting the new snapshot check: deleting a
manifest-listed file and adding an unreviewed file were both caught, and the
deliberately-allowed `__pycache__` case was not — which raised the question of where a
`__pycache__` could come from in the first place. It came from the bridge.

**Evidence.** With `PYTHONDONTWRITEBYTECODE` unset, importing
`pipelines/experiment_local_v1_0/retrieval_engine_v1_0.py` by file path produces exactly
one `__pycache__` directory; with the flag set around `exec_module` it produces none.
Both branches were run, in that order, from a scratch copy.

**Fix (applied).** `_load` sets `sys.dont_write_bytecode` around `exec_module` and
restores the previous value in a `finally`, so the invariant does not depend on where the
process was started. The check that catches a regression is the byte-level `diff -r`
against the fork, which is how this was confirmed; by design `check_docs` cannot catch
it, so that diff — not the checker — is the evidence.
## 21. `extract_statement` truncates a wrapped declaration, failing correct proofs

**What happens.** `roundtrip.extract_statement` cuts the declaration at the first of
`"\n  "`, `" := "`, `":= by"`, `":="`, `"\nwhere"`, `"\n\n"`. A theorem whose signature is
wrapped over several lines -- the ordinary formatting of any statement long enough to
matter -- is therefore read only up to the end of its **first line**. The anchor check then
compares the claim's anchors against that fragment.

**False verdict it produces.** A correct formalization with a wrapped signature reports
`lean_statement_fidelity = FAIL`, with the message "Lean statement is missing required
anchors: [...]", and the claim is marked `failed` even though the kernel channel PASSes and
the file is exactly right. The direction is the opposite of the usual one: instead of
letting a weakened statement through, it **blocks a correct proof**. Observed on a
four-line `theorem ... (h1 : ...) (h2 : ...) : conclusion := by` whose conclusion and two
hypotheses fell on continuation lines.

**Fix used.** Write the target theorem's statement on a single line. This is a workaround,
not a fix: it constrains formatting for a reason that has nothing to do with mathematics,
and a statement long enough to exceed the line width cannot avoid wrapping.

**Fix (not applied, same reason as item 18 -- it changes a verdict-bearing check).**
Truncate at the proof instead: find the declaration's `:=` that is *not* inside parentheses,
or parse balanced delimiters and stop at the first `:=` at nesting depth 0. The current
token list cannot distinguish `(hu1' : u1 ≤ 1)` from the start of a proof.
## 22. Agent mode has no way to advance the phase machine, and the deliverable check notices

**What happens.** The eight phases advance through `state.Run.advance()`, which increments
`iteration`, `phases_visited` and `phase_attempts` and logs a `TRANSITION` failure record.
`advance()` is called only from `driver.run_fixture` -- the scripted fixtures. `ar next`
merely writes `NEXT_STEP.md` and does not advance anything, and no CLI subcommand reaches
`advance()` or `mark_phase()`. An agent driving the loop must therefore call
`state.Run.mark_phase()` itself, as the fixtures do.

**False verdict it produces.** `mark_phase` increments `phases_visited` but deliberately
leaves `iteration` alone ("Set the current phase WITHOUT touching iteration, attempts or
budgets"). The renderer prints `iteration` as the run's length; `deliverable_check`
compares `phases_visited`. After five real phase advances the paper says
"0 phase transitions" while five were visited, so `ar render` exits 1 with
"states 0 phase transition(s) but 5 were visited" -- and the deliverable is correct in
every other respect, including the terminal state. The same divergence means
`budget_left.iterations` never falls in agent mode, so the iteration budget cannot
actually stop an agent-driven run.

**Fix used.** Set `iteration` equal to `phases_visited` in `run.json` through the API,
which is truthful (five advances did happen) but is bookkeeping by hand.

**Fix (not applied).** Give `ar next` an `--advance` flag that calls `advance()`, or have
`mark_phase` bump `iteration` too. Either makes agent mode and fixture mode agree; the
current state means the two documented ways to drive the loop produce run states that the
deliverable check treats differently.
## 23. `counterexample_search` FAIL means "the claim is false", so a claim *about* an
exception cannot be verified through it

**What happens.** `_aggregate` returns `failed` the moment
`channels["counterexample_search"]["status"] == "FAIL"`, before any other channel is
consulted. `ch_counterexample` returns FAIL precisely when the search *finds* what it was
asked to look for. That is the right semantics for a claim of the form "X never happens":
finding X refutes it. It is the wrong semantics for a claim of the form "X happens here",
which is exactly the shape of a negative-result or classification claim -- the kind this
loop exists to report honestly.

**False verdict it produces.** A claim whose content is "the exceptional case really is
exceptional" schedules a counterexample search for the exception, the search succeeds, and
the claim is marked `failed`. The run's terminal state then reads "refuted by
counterexample" although nothing was refuted. Worse, this interacts with item 18: a
`failed` claim is one of the two ways to reach `PARTIAL`, so the wrong verdict is also
load-bearing for the terminal state.

**Workaround used.** Put the *positive* content in the executed table (the count, the
measured value, the orbit number) and verify it through `independent_recompute`; then point
`counterexample_search` at the NEGATION of the claim -- hunt for a violation. The search
now passes by finding nothing, and a genuine violation still produces FAIL.

**Fix (not applied).** Let the claim declare the polarity, e.g.
`"counterexample_search": {"script": ..., "artifact": ..., "finding_refutes": false}`,
defaulting to the current behaviour so existing claims keep their meaning.
## 24. `sympy.rhs` is an expression in the declared params, not necessarily a constant

Worth recording because it is undocumented and it decides whether a claim can use the
`independent_recompute` channel at all. `ch_independent_recompute` parses `sympy.rhs` with
the free symbols taken from `params.keys()`, then substitutes each row's own parameter
values. So a claim whose expected value *varies from row to row* is expressible: declare
the varying quantity as a column, list it in `params`, and write `sympy.rhs` as an
expression in it. A claim asserting "the count is 1 generically and 2 in the exceptional
case" is one table and one expression, `1 + at_critical_ratio`, rather than two claims.

Two related details of the same channel. `columns.lhs` is an optional second on-table
check: if the table carries both a predicted and a measured column, the channel compares
them row by row and fails on the first disagreement, which is a sharper test than the
expression comparison. And a bare constant is allowed (`sympy.rhs = "1"` with `free: []`),
which is the right way to assert that a measured column is uniformly equal to one value.
## 25. The budget check short-circuits the content check, so a FINISHED run is reported
EXHAUSTED and filed as a negative result

**What happens.** `decide_terminal` asks `budget_exhausted()` first and returns
`("EXHAUSTED", reason)` the moment it fires, before it ever looks at the claims:

```python
ex = self.budget_exhausted()
if ex:
    return "EXHAUSTED", ex
...
if verified and failed:
    return "PARTIAL", f"{len(verified)} passed, {len(failed)} refuted by counterexample"
```

`budget_exhausted` fires on either the iteration budget or the wall-clock budget
(`left["minutes"] <= 0`).

**False verdict it produces.** A run whose claims are all resolved -- 12 verified, 1 refuted,
0 open, no gate unmet, which is the documentation's own definition of `PARTIAL` -- is
reported `EXHAUSTED` merely because the wall clock passed the configured limit. And the
terminal state selects the DELIVERABLE, so `ar render` writes `paper/negative_result.md`,
whose body states "terminal state: **EXHAUSTED**" and "every candidate assertion was
refuted" while listing all twelve claims as **verified**. The report contradicts itself, and
it contradicts itself in the direction that matters: a successful run is filed as a negative
result. That is the failure mode the loop exists to prevent, and it is the most consequential
defect found so far.

The specification is wrong too, not only the code: the table lists `EXHAUSTED` as "budget
spent, or every candidate refuted". "Budget spent" should mean "stopped early with the
question unresolved", not "resolved the question, slowly". The open-claims branch
(`if open_: return None`) shows the intended design -- the budget is the fallback for when
the content CANNOT be resolved.

**Why it fires in practice.** The budget is consumed by the verification battery, which
re-executes every claim's script twice plus a probe run, and recompiles every Lean claim.
With 13 claims and two Lean files that is 7-9 minutes per `ar verify`, so a handful of verify
cycles exhausts a default wall-clock budget without a minute of wasted work.

**Workaround used.** Raise `wall_clock_min` above the elapsed time. This is truthful in the
case at hand (128 minutes of real work had been done and every claim was resolved), and it
restores the `PARTIAL` verdict and the paper deliverable. Note also that `ar render` does NOT
remove the deliverable of a previous terminal state: the stale `negative_result.md` had to be
moved aside by hand, and it was moved to `archive/` rather than deleted so the record of the
transient misreport survives.

**Fix (not applied -- same reason as items 18, 21 and 23: it changes a verdict-bearing
check).** Decide the content first and consult the budget only when the content is
unresolved, e.g. return `None` from the content branches when a claim is open and let the
budget check follow them; and have `ar render` remove or supersede the previous terminal
state's deliverable.
## 26. Re-registering a claim discards its verdicts, so a one-word fix costs a full
battery re-run

**What happens.** `ar add-claim` writes a fresh record from the definition file. The verdict
fields (`status`, `channels`, `channel_evidence`) belong to the BATTERY, not to the
definition, so the new record starts `open`. There is no `ar update-claim` and no in-place
edit.

**Cost.** Correcting one character of a claim's prose -- in the case observed, a
cross-reference inside the `comment` field, which the renderer prints into the paper --
reset a `verified` claim to `open`. An open claim fails gate G4 and forces a full
`ar verify`: with 13 claims and two Lean files, 7-9 minutes of recomputation to change a word
that no channel reads.

**Worse: it APPENDS.** `ar add-claim` does not replace a record with the same `id`; it
appends a second one. The run then carried `C13` twice, both `verified`, and the summary
reported "13 passed" where there are 13 claims in total -- a count that is wrong in the
flattering direction, which is the direction that matters. The battery re-verifies every
record it finds, so the duplicate is genuinely verified twice and nothing flags it. The
duplicate had to be removed through `Run.rewrite_claims` with the stale record filtered out.
Note that the two records are distinguishable only by their CONTENT, not by any id or
timestamp, so removing the right one means diffing the prose.

**Fix (not applied -- it does not change a verdict, but it does touch claim storage).** Let
`ar add-claim` replace an existing record with the same `id` in place, and preserve
`channels`, `channel_evidence` and `status` when the claim's *verifiable* fields (`script`,
`artifact`, `params`, `columns`, `sympy`, `lean`, `counterexample_search`, `limits`) are
unchanged -- resetting them only when one of those changed, since those, and only those, are
what the battery reads. At minimum, refuse a duplicate `id` rather than appending it.
## 27. A counterexample search can report a 100% violation, and the harness is the likelier
culprit

**What happened.** A new `counterexample_search` script for a claim about a corner Hessian
reported that the computed value disagreed with the closed form on EVERY one of its 171
rational parameter pairs, and disagreed in SIGN on 61 of them. The claim was true. Three
separate harness faults produced those numbers:

1. the variable that should have been the saturated expression `sqrt((1-a**2)*(1-b**2))` was
   declared as a free `sympy` symbol, so the derivative held it CONSTANT -- at one parameter
   value the linear terms then cancelled and the computed second derivative was `0` where the
   truth was `-1`. That one line produced all 171 mismatches;
2. the off-diagonal Hessian entry was compared against the DIAGONAL reference instead of
   against zero -- two different quantities scored against one reference, which is the same
   category error as item 8;
3. the difference scheme used a fixed step `h = 1e-2`, whose `O(h**4)` truncation grows like
   `(p/J**2) * h**2` for this family and reached 3.8 percent at one corner of the sweep. That
   is truncation, and it was reported as a violation.

**Why it matters.** A unanimous negative verdict is the most alarming-looking output the
battery can produce and the least informative about the claim: if a statement is false it
usually fails on a SET of cases with structure, not on all of them uniformly. The size of a
reported violation is not evidence about where the error is.

**Practice.** When a fresh check reports a violation on ~100% of its rows, debug the harness
before touching the claim. Make the decisive front of a counterexample search EXACT where that
is possible -- rational parameters, symbolic differentiation, no step size anywhere -- so that
no truncation error can hide inside it. Then keep the numeric route only as a cross-check, in
the regime where its conditioning is known to be good, and adapt its step to the parameters
(`h ~ 1e-4 * J / sqrt(p)` here) instead of fixing it.
## 28. `independent_recompute` builds `sp.Integer` from the table, so every declared param
must be an integer

**What happens.** The channel does
`subs = {sym: sp.Integer(rec[k]) for k in free}` for `free = list(params.keys())`. A row value
of `1.5` raises inside `sp.Integer`, the exception is swallowed by `continue`, `checked` stays
at 0, and the channel returns SKIP with "no comparable rows" -- which does not satisfy
`_aggregate`, so the claim stays `open` with no diagnostic pointing at the cause.

**Practice.** Keep every declared param integral and push the real value into the table's other
columns. A real coupling `J` is declared as `Jnum` with the table carrying `J = Jnum/4` in a
detail field and the closed form written in `Jnum`. Non-integer parameter values can still be
covered by the claim's other channels.
## 29. A `counterexample_search` script must leave `counterexample` unset and must stay quiet

**What happens.** The channel reads `table.get("counterexample")` and returns FAIL when it is
truthy. A script that writes a diagnostic there -- even a string -- refutes its own claim. The
runner also records `stdout_sha` and `stdout_tail` per artifact, so a script that prints its
progress on every run adds noise to the provenance and, if the print is not deterministic,
can make two reruns differ.

**Practice.** Write `"counterexample": None` unless a genuine violation of the claim AS
STATED was found, keep the hunt's worst deviations and findings in a separate `findings` key,
and print nothing. Scope violations -- a hypothesis being used, a case outside the stated
domain -- belong in `findings`, not in `counterexample`.
## 30. A reduced functional must be re-derived from the closed form, not remembered

**What happened.** A closed form of the shape `sum_{i<j} (n_i^T J_ij n_j)^2` was read as if the
sum stood INSIDE the square, so a probe used `J^2 (sum_i sqrt(u_i u_{i+1}))^2` where the correct
reduction is `J^2 sum_i u_i u_{i+1}`. The two agree at `n = 2` (one term) and diverge from
`n = 3` on. On the wrong functional an interior point beat every vertex by 2.18 percent at
`n = 4`, and the conclusion about to be recorded -- that a theorem of the note is restricted to
equal parameters -- was FALSE. With the correct functional the same family shows zero violations
in 90 random trials.

**Why this one is worse than the usual slip.** The wrong functional is not ill-defined, not
singular, and not obviously wrong: it is smooth, and its interior maximum is real. **A false
result can be internally consistent.** So "the computation found an interior maximum" is not
evidence that the functional is right, and no tolerance or refinement will catch the error --
refining the grid makes the spurious interior maximum *sharper*.

**Practice.** Whenever a claim rests on a reduced objective, (a) re-derive the reduction from the
closed form's per-term structure on paper before coding it, and (b) build a **second,
structurally different route to the same number** and compare the two. Here that second route is
exact enumeration over the `2^n` vertices versus a fine grid on the cube. Agreement between two
different methods is evidence; agreement of a method with itself is not.

**Related.** Items 5 and 8 were factor slips between two readings of one formula; this is the
shape-slip version, and the first one whose effect would have SHRUNK a result rather than
inflated it -- which is the direction that is easiest to believe and hardest to notice.

## 31. A control that cannot fail

**What the code did.** A new claim's artifact carried a control: on the rows with a
constant field, the general closed form must collapse to the equal-field one. Its first
version computed

```python
return (DEN * max(h2 * n, m * m * (n - 1))) // DEN, max(h2 * n, m * m * (n - 1))
```

and compared the two halves of the returned tuple. `DEN` divides the first expression, so
the two halves are the same integer for every input, and the control reported "agree" on
every row -- it would have reported "agree" if the closed form had been wrong by any
amount whatever.

**Why it is not just item 16 again.** Item 16 is a checker that fails for the wrong
reason; this is a check that cannot fail at all. The distinction matters because the
second is invisible: a mis-typed regex eventually produces a suspicious verdict, whereas a
tautology produces a reassuring one, on every row, forever, and it is counted as evidence.

**How it was caught.** By reading, before the artifact was ever run: for each check, name
an input that would make it return "no". If no such input exists, the check is decoration.

**Fix.** The control now compares two quantities of different origin -- the value assembled
by the recurrence against the value read off the field and the coupling directly. This is
the same requirement items 5, 8 and 30 impose from the other side: the criterion has to be
reachable by a second, structurally different route, and a route that cannot disagree is
not a second route.

## 32. An identity check cannot see that its inputs violate the hypothesis

**What happened.** A claim re-derived a reduction in exact arithmetic, which needs rational
points of the sphere. The sampler used `(2pq, p^2-q^2, p^2+q^2)/(p^2+q^2)`, whose norm is
`sqrt(2)` and not `1`. Every point it produced was off the sphere, and nothing downstream
noticed -- because the identity under test was an algebraic identity in `n` in `R^3` and held
off the sphere as well. The exact identity check passed on every sample.

**What exposed it.** The inequality. A point of norm `sqrt(2)` can have `n_iz^2 = 1` together
with `n_ix^2 != 0`, and the resulting value exceeded the maximum over corner MASAs by `3/32` --
which would have been recorded as a COUNTEREXAMPLE to a theorem that is in fact true. A false
negative about a true statement, produced by the checker rather than by the mathematics.

**Why it is the mirror image of item 31.** Item 31 is a check that cannot fail. This is a check
that fails, loudly, about the wrong thing: it verifies an implication and never verifies the
antecedent. The distinction is worth keeping because the repair differs. Item 31's repair is to
compare two quantities of different origin; this one's repair is to ASSERT THE HYPOTHESIS --
the artifact now tests `|n_i| = 1` on every sample and reports a violation if it fails.

**Fix.** Correct the parametrisation to `(2p, 2q, p^2+q^2-1)/(p^2+q^2+1)`, whose norm is 1
because `4p^2 + 4q^2 + (p^2+q^2-1)^2 = (p^2+q^2+1)^2`; add the domain assertion; and keep the
defective formula as a control in the counterexample search, regenerating the off-sphere point
from it and asserting BOTH that the domain check flags it AND that, with the check removed, it
would be reported as a counterexample. A search that cannot see the error it exists to rule out
proves nothing, and this control fails the run if it stops firing.

**The general rule.** A verification channel guards a statement only if it also guards the
domain. Where a claim's hypothesis is not enforced by the type system -- `n` in `S^2`, a
non-negative integer, a non-empty set -- the artifact has to assert it, because an identity
between two expressions is silent about where the expressions came from.

## 33. A criterion computed from the wrong variables refutes a true claim

**What happened.** A counterexample search checked a closed form that holds for every
tree. The two constants `J` and `h` were drawn first and the weight lists were then built
from them -- but on half the draws the lists were drawn at random instead, and a random
list can happen to be constant. The test read `J` and `h` from the DRAW rather than from
the lists actually used, so whenever the random branch produced a constant list the
comparison was against the wrong target. Eight configurations were reported as failures
of a formula that holds.

**Why this is worse than a wrong number.** A hit on that front writes
`counterexample`, a truthy `counterexample` fails the channel, and a failed
`counterexample_search` fails the claim on its own (`_aggregate` returns `failed` before
it consults anything else). So a defect in the CHECK would have refuted a true theorem
and closed the run in `EXHAUSTED` with a negative-result report. The mathematics was
never in question; the plumbing was.

**Fix.** Read the criterion off the same data the object was built from -- here, the
constant value off the list that is actually passed in, not off the variable that seeded
it. One line.

**The general rule.** A check has two inputs: the object and the criterion. Guarding the
object while computing the criterion from a different source is a silent way to fail a
true claim, and it is silent precisely because both sides look well-formed. The habit
that catches it is to ask, for each comparison, where each side came from and whether
they came from the same place. This is item 13's lesson (a mis-subscripted table)
generalised from an index to a provenance.

## 34. A run can pass every gate while working on the wrong lemma

**What happened.** An external audit of a live run found that ten consecutive rounds
had polished one auxiliary lemma -- an even-`p` corner reduction -- and that the
chain those rounds served had already been judged non-canonical by the run's own
deliverable. Meanwhile the load-bearing gap, a proof step recorded in the ledger as
`Not proved`, was untouched. Every round produced a verified claim. The gate flags
were all satisfied.

**False verdict it would have produced.** A `SOLVED`-shaped report. Every gate is
local to a claim, so no gate can see a *sequence* of rounds drifting away from the
unmet one. The observable signature is a range extension: the same technique applied
to a wider parameter, a larger `n`, a bigger grid, reported as progress. Five of the
ten rounds were exactly that, and the last two extended a certificate's range from
`p <= 40` to `p <= 120`.

**Fix.** A read-only role, `arl-scope-keeper`, dispatched with a fresh context at the
start of REVIEW, whose only question is *does this round advance the gate that is
actually unmet*. It groups the recent rounds by technique rather than by claim id,
and it is required to compare the deliverable against the ledger -- which is the
cheap half and the half that pays: the same audit found the deliverable treating a
theorem as proved where the ledger said `Not proved`, and an internal contradiction
is a defect regardless of the mathematics.

**The general rule.** Local checks cannot detect global drift. If a process is
audited only claim by claim, the failure mode is not a wrong claim, it is a correct
sequence of claims about the wrong thing. That is a property of the schedule, not of
the mathematics, and it needs a role whose scope is the schedule.

## 35. "Machine-verified" that names no coverage

**What happened.** The same audit counted the formal coverage of a finished run:
four of thirty-five claims carried a `lean_kernel PASS`, and all four were elementary
inequalities or counting lemmas. None of the four headline theorems was formalized.
Thirty-three claims ran numeric or symbolic channels only. The deliverable described
the work as machine-verified.

**False verdict it would have produced.** Not a false claim -- every individual
statement was true -- but a false impression, which in a paper is the same thing. A
reader takes "machine-verified" to mean the theorems were checked by a proof
assistant. Thirty-three of thirty-five were checked by a script.

**Fix.** The writer role is required to state the coverage as a fraction and to name
the files, and the phrase "machine-verified" may not appear without it. The claim
schema already distinguishes `numeric` from `formal`; the defect was that the
deliverable did not carry the distinction through to the reader.

**The general rule.** A verification claim is only as informative as its scope, and
a scope stated as a word is a scope that has been lost. State it as a ratio against
a denominator the reader can check.

## 36. A source that looks verified because it is present

**What happened.** Twice, while checking a literature claim against local files. A
file named `ltu.txt`, cited for a construction due to Longo, Tanimoto and Ueda, was
in fact arXiv:1904.09806 -- a hep-th holography paper whose entire bibliography is
AdS/CFT. Separately, a survey row attributed the unique-vacuum hypothesis of the
Longo-Wiesbrock theorem to Wiesbrock's Theorem 12, which does not have it: the
hypothesis is *derived* in that theorem's proof.

**False verdict it would have produced.** A literature row marked "verified from the
full text" while the full text was a different paper, and a row marked "verbatim"
while carrying a hypothesis borrowed from another theorem. Both would have propagated
into the deliverable, and the second would have made a theorem look weaker than it is
-- the direction that is hardest to notice, because a stronger-looking citation is
not what anyone checks for.

**Fix.** Verify the identifier, not the filename: a source is verified when its
arXiv id, DOI or venue matches the citation, not when a file with a plausible name
exists in the directory. And for a verbatim quote, read the hypotheses off the theorem
statement itself rather than off a summary of it -- a hypothesis that appears in the
proof is not a hypothesis of the statement.

**The general rule.** Presence is not evidence. A local corpus makes a citation *look*
checked, which is worse than having no corpus, because the failure is silent in the
direction of confidence. The check is one line -- does the identifier match -- and it
belongs in the literature role's brief rather than in the orchestrator's judgement.

## 37. The delegation brief did not say where the run was

**What happened.** The first end-to-end exercise of the dispatch layer printed a
delegation message and handed it to a fresh-context sub-agent. The message carried
the role, the objective, the output format, the boundaries and the two hard rules --
and not the run directory, nor the path of the `ar` command. A sub-agent that has
never seen the conversation has no way to guess either.

**False verdict it would have produced.** Every dispatch, silently unusable. The
sub-agent would either do nothing and report success, or invent a plausible path and
write outside the run. Both read, in the orchestrator's summary, as a completed
dispatch -- which is the same shape as item 12: the artefact misdescribing where the
work actually is.

**Fix.** A `RUN` block at the top of every brief: the absolute run directory, the
command, the number of claims registered so far, and an explicit statement that the
context is fresh. Found on the first dispatch, before any sub-agent ran.

## 38. The plan did not read the ledger, so a blocked dispatch was re-issued forever

**What happened.** The sub-agent runner returned a rate limit. The orchestrator
recorded the dispatch as `blocked` -- and the next `ar dispatch` printed the same
plan, with the same role, unchanged. Nothing in the plan consulted the ledger.

**False verdict it would have produced.** An unbounded loop. Spawning fails for
reasons that have nothing to do with the work -- a rate limit, a missing runner, a
sandbox that forbids it -- and a plan that ignores a recorded failure will re-issue
it until the wall-clock budget is gone, producing no line of output. The failure
looks like slow progress, which is why it would not have been diagnosed.

**Fix.** `plan()` reads the most recent ledger entry per role; a role whose last
dispatch came back `blocked` is reported as blocked, with the inline fallback spelled
out and the reason attached. A later record with a different result clears it. The
result vocabulary is stated in the plan itself: `dispatched`, `blocked`, `inline`,
`done`.

## 39. The dispatch command stopped being parseable as soon as a ledger existed

**What happened.** `ar dispatch` printed the plan as JSON and then, if the ledger was
non-empty, appended a prose line -- "dispatched so far: 1 (arl-scoper)". Every
consumer that piped the command into a JSON reader broke on the first run that had
recorded a dispatch, which is every run that has done anything.

**False verdict it would have produced.** None directly, but it made the plan
unusable by the one kind of caller that matters: the orchestrator, which is a
program in every respect except that it reasons. A command whose output format
depends on the run's history is a command that cannot be scripted.

**Fix.** The ledger summary is a key inside the JSON. The general rule: a command's
output shape must not depend on the state of the run it is reporting on.

## 40. Two readers of the same ledger disagreed about the same role

**What happened.** After a blocked dispatch was re-recorded as `inline`, `plan()`
correctly reported the role as unblocked -- it looked at the last entry per role --
while the CLI's own ledger summary kept listing the role as blocked, because it
asked whether *any* entry said `blocked`. Both appeared in the same output.

**False verdict it would have produced.** A contradiction in a single response,
which is worse than either answer alone: the reader cannot tell which half to
believe, and the half that is wrong is the one a human would skim.

**Fix.** One function, `last_by_role`, used by both. The duplicate computation was
the defect; the disagreement was only its symptom.

## 41. There was no CLI for advancing a phase, so `SOLVED` was unreachable

**What happened.** Found by walking the phase machine by hand at the end of the
end-to-end exercise. `ar finish` reported "no terminal condition reached yet" while
every claim was verified, because `decide_terminal` requires every gate to be met,
and the gates G0--G3, G5, G6 are set in exactly one place: the three scripted
fixtures. G4 alone is set by the battery. There is no command that sets a gate and
no command that advances a phase.

**False verdict it would have produced.** Not a false verdict -- an unreachable one.
A real run could never reach `SOLVED`, and the documented operating procedure
("`ar next`, carry out the instruction, `ar render`") could not terminate. The
evidence that this was already biting: a live run in this project had written its
own 23-line wrapper, `ar-phase-driver.py`, with the comment *"In agent mode there is
no CLI for those, so this thin wrapper calls the same API"* -- and that wrapper lived
in a **project** directory, so every future run would rewrite it from scratch.

**Fix.** `ar phase`, `ar gate` and `ar decision` are now subcommands: the first two
are the wrapper's API, and the third is the CLI face of the first hard guarantee,
since a sub-agent cannot ask and the ledger is its only outlet. The end-to-end
exercise then walked SCOPE to PAPER, set every gate, and reached `SOLVED` with
`ar render` exiting 0.

**The general rule.** A capability that exists only as a Python API is a capability
that every caller re-implements. If the documented procedure cannot be carried out
with the documented commands, the procedure is wrong or the command set is -- and it
is always cheaper to find out which before the procedure is followed thirty times.

## 42. A generated file was edited by hand, and nothing regenerated or checked it

**What happened.** The eight `agents/*.md` definitions are generated by
`scripts/write_agents.py`. A later change added a paragraph to
`agents/arl-literature.md` by editing the markdown directly -- not the generator.
The file on disk and the generator diverged, and no check compared them: every
other generated artefact had a checker, these did not. Re-running the generator
silently reverted the paragraph, so the drift was invisible until exactly that
moment, and then looked as though the paragraph had never been added.

**False verdict it would have produced.** A sub-agent brief that is correct on disk
and wrong after any regeneration, with the doc/code checker green throughout -- the
shape of a promise that is only checked by the person who broke it.

**Fix.** The paragraph is restored in the *generator*; `write_agents.py` is now
import-safe and exposes `rendered()` / `check()` with a `--check` mode; and
`scripts/check_docs.py` gained `check_agents()`, which compares `agents/` against the
generator's output in both directions (missing, modified, extra).

**The general rule.** A generated file is not a source. If a repository contains a
generator, every edit goes in the generator and a check compares the two --
otherwise the generator is one command away from deleting the edit, and that command
is the one everyone runs.

## 43. A required flag was added, and the docs' copy-paste examples kept the old call

**What happened.** `ar gate --ok true` began requiring `--evidence`, and later a
recorded literature pass and recorded dispatch records as well (see
`references/dispatch.md`). The worked examples in `README.md` (quick start) and
`references/protocol.md` still showed `ar gate --gate G3 --ok true`.
`check_docs.py` verifies that each `ar <cmd>` names a real subcommand, but it does
not parse flags, so a documented call that now exits 2 passed every check.

**False verdict it would have produced.** A reader who follows the documented
procedure hits `gate --ok true requires --evidence` and concludes the tool is
broken rather than the doc. The failure surfaces as an install problem.

**Fix.** The examples carry `--evidence` and name the other two prerequisites. The
general gap -- flags are unchecked -- is recorded here rather than papered over:
`check_docs.py` still checks command names, not options.

## 44. The docs stated a count that no checker counted

**What happened.** `SKILL.md` headed a list of four guarantees "The **two** hard
guarantees", and `README.md` repeated "the two hard guarantees". The list had grown
to four, one guarantee at a time, and nothing counted the bolded entries against the
stated number. This is the same defect as the channel-count drift that motivated
`check_docs.py`: a number in prose about something the code controls, with nothing
comparing the two.

**False verdict it would have produced.** None directly -- which is the point. It is
a documentation lie that makes a reader underestimate the guarantees, and it survives
every test.

**Fix.** Both statements now say "four". Unlike the channel count, this one is not
mechanically checked: the guarantees are free prose, and a count-checker over prose
is fragile. It is recorded so that the next person to change the list knows the
count is on them.

## 45. A `.gitignore` rule meant for LaTeX also hid a first-class artefact

**What happened.** `.gitignore` listed `*.log` under the comment "LaTeX build
products from the .tex deliverable". The engine names its heartbeat log
`progress.log`. So `progress.log` was ignored in every run, and the three
`examples/` runs -- checked in as evidence -- shipped without it. `README.md`
asserted the opposite ("Every example directory contains `progress.log`") and quoted
timings from a file that was never committed. Git history confirms it was never
tracked in any commit.

**False verdict it would have produced.** A promise about the shipped evidence that
the evidence does not meet, invisible because the file was never staged and so never
appeared in a diff.

**Fix.** The `!progress.log` negation restores the artefact under the LaTeX rule, so
a run's heartbeat can now be checked in, and the README states that the shipped
examples carry state and deliverables but not the heartbeat log. The examples were
**not** regenerated to add it: they are curated evidence whose `~`-reduced paths and
cited counts a regeneration would destroy, and rebuilding the `solved` example needs
a full Mathlib compile.

**The general rule.** A glob intended for one directory's byproducts will match a
same-named artefact elsewhere. Scope the rule or negate the exception -- and check
that every file the docs promise to ship is actually tracked (`git ls-files`).

## 46. The formalizer's brief predated the Lean language server it was given

**What happened.** `arl-formalizer` is the one role dispatched with a full set of
`mcp__lean-lsp__*` tools, and its brief told it to find missing lemmas by grepping
the Mathlib source tree and by trying `exact?` / `library_search` in the file. Both
are shell-era habits. The retrieval the role actually needed -- `lean_loogle` by type
shape, `lean_leansearch` by meaning, `lean_hammer_premise` against the open goal,
`lean_declaration_file` to confirm a name -- was in its tool list and mentioned
nowhere in its instructions. Nor did the brief require `lean_verify`, whose entire
purpose is to answer the one question the role exists to answer: was the theorem you
*named* the theorem that got proved. A bare `lake env lean` exit code was presented
as the compile result, and in Lean 4.35 a file full of `sorry` exits 0.

**False verdict it would have produced.** A formalizer that recalls plausible lemma
names from training data, spends its turn budget on name-not-found errors, and then
does the thing this role was created to prevent: weakens the statement until
something compiles and reports a green file. The failure is silent -- the report says
"proved", the file compiles, and only the weak-tactic probe catches it, one repair
round later.

**Fix.** The brief now contains a mandatory iteration loop: retrieve before drafting,
change one thing at a time and read `lean_goal` / `lean_diagnostic_messages`,
`lean_multi_attempt` for parallel tactic trials at one node, a failed-strategy memory
so a paid-for failure is not repaid, and `lean_verify` as the backstop on the named
declaration. The output contract gained two required lines: the retrieval provenance
for the non-obvious lemma names, and the failed strategies. The same rewrite reached
`dispatch.py` (the delegation message the orchestrator passes) and the strategy
ladder in `references/protocol.md`, which is what `SKILL.md` points a reader at.

**The general rule.** A role's tool list and its brief are two halves of one
instruction, and they drift. When a delegate is handed a capability, the brief must
name the capability and say when to spend it; a tool that is present but
unmentioned is a tool the delegate will not use.

## 47. Every guard was local to a claim, so nothing guarded the question

**What happened.** `decide_terminal()` reached `SOLVED` on "no open claim, at least one
verified, none failed, every gate closed". The run's own question appears nowhere in
that condition -- it is stored, echoed into every delegation message and printed at the
top of `NEXT_STEP.md`, and it is never compared with anything. Meanwhile the sharpened
question and the operational success criterion produced at SCOPE existed only as prose
in `decisions.md` and in a sub-agent's reply. So the engine could certify a set of
claims and hand over a paper without ever asking whether that set answered the question
it was created with, and the evidence needed to notice would not have been on disk.

This is the one failure mode the existing guarantees cannot reach, because all of them
are local to a claim: the criteria freeze stops a claim's criterion from moving, the
battery stops a claim from passing unverified, the delegation gate stops a phase from
closing silently. Every one of them is silent about the *set*.

A second, narrower hole sat inside the first. `CRITERIA_FIELDS` -- the projection the
freeze hashes -- held `kind, script, artifact, columns, params, sympy, limits,
counterexample_search, lean`. Not `statement`, not `latex`. A criterion is two things
at once, what is checked and what it is claimed to establish, and only the first was
frozen: a numeric claim's prose could be reworded after the freeze without moving a
single hashed byte.

**False verdict it would have produced.** `SOLVED`, on a paper whose statements are
each individually machine-checked and whose subject is adjacent to the question asked.
It is indistinguishable from a correct run in every artifact the engine produced. The
longer the run, the more likely it is: each round is locally on-target, and the drift
is in the composition.

**Fix.** `anchor.json`, written and checked by `scripts/arlib/anchor.py`:

- `ar init` **copies** the question into it. Nothing downstream retypes it, and
  `ar status` reports `the anchored question no longer matches run.json` if the two
  diverge, instead of picking a winner.
- `ar anchor --sharpened ... --criterion ...` writes the criterion, and is **refused
  once a claim exists**. That refusal is the load-bearing part: a criterion written
  after the claim set is a criterion fitted to what was proved, and it would happen
  *before* the freeze, so nothing else could catch it.
- `G0`, whose text already asserted that a criterion exists, now requires one. It had
  been satisfiable by asserting the gate.
- `criteria_hash` folds the anchor's stamp in, and `tamper_check` reports
  `the anchored criterion was rewritten after the freeze`.
- `G7` is derived from the file on every read of `unmet_gates()`; `ar gate --gate G7`
  and `Run.set_gate("G7", ...)` both refuse. `SOLVED` requires it. A run whose claims
  all pass but which never discharges the anchor ends `PARTIAL`, with the reason
  naming the anchor.
- `CRITERIA_FIELDS` gained `statement` and `latex`.
- `NEXT_STEP.md` now opens with the sharpened question, the criterion, the discharge
  and the unmet gates, so re-anchoring happens on every round rather than once at the
  start -- the cheapest of these changes and plausibly the one that matters most over a
  long run.

**What it deliberately does not claim.** The engine checks that the cited claims passed
the battery, that the criterion has not moved and that the question was not retyped. It
cannot check that those claims *imply* the criterion; that is a judgement, not a check.
So the criterion and the claims offered as its discharge are printed in every
deliverable next to the result, and `arl-scope-keeper` is briefed to say when the
criterion itself looks narrowed to fit the claims. Naming that limit is the point: a
guard that overstates its reach is worse than no guard, because it is trusted.

**Retro-compatibility.** `create()` sets `anchor_required`; a tree written before this
release does not carry the key and is not held to G7. The curated `examples/` were
therefore left untouched -- they are evidence from the engine that produced them, and
rewriting them to satisfy a new check is the defect item 45 already records.

## 48. Every gate prerequisite lived in the CLI, and a wrapper stepped around all of them

**What happened.** Found in a real run tree (`ar-run-masa-uniqueness`, 799 minutes of
work), not in a test: `G0`..`G6` all `true`, `gate_evidence` `None`, and on disk no
`literature.jsonl`, no `dispatch.jsonl`, no `criteria.freeze.json`, no `anchor.json`.
Every guard added between v1.3.0 and v1.6.0, absent.

The cause was 23 lines in the *project* directory:

    # "In agent mode there is no CLI for those, so this thin wrapper calls the same API"
    elif cmd == "gate":
        run.set_gate(a[0], a[1].lower() in ("1","true","yes"), note=...)

Two things went wrong and only one of them is the wrapper's fault. First, the premise
was false: `ar gate` has existed since the first release, and `ar phase` was added for
exactly this reason (its docstring in `cmd_phase` already records finding a wrapper like
this one). Second -- and this is the defect worth fixing -- **every prerequisite lived in
`cli.cmd_gate`**, so calling `Run.set_gate` directly skipped all of them. A guard that a
caller can step around by importing the library is not a guard; it is a convention with
a good reputation.

**False verdict it would have produced.** A run whose gates read `met` while nothing
behind them was ever recorded: no literature was surveyed, no delegation was dispatched
or declared, no criteria were frozen, and the question was never anchored. `ar status`
shows seven green gates. The engine has no way to tell this tree apart from one that did
the work, because the only artifact that would have distinguished them is the ledger the
wrapper never wrote.

**Fix.** The checks moved from `cli.cmd_gate` to `Run.check_gate_prerequisites`, called
by `Run.set_gate`; `GateRefused` carries the reason and the remedy, and `cmd_gate`
catches it and exits 2. One implementation, two callers, and the message a script author
now sees names `ar gate` -- the command whose existence the wrapper's docstring denied.
The one deliberate way past is `scripted_reason=<why>`, used by the fixtures: it must be
non-empty, it writes a heartbeat per gate, and it logs a single failure-archive entry
per run so the bypass is visible without burying the failures the fixture is about.

**The general rule.** A guard belongs on the object the caller holds, not on the
interface you expect them to use. `docs`/`tests`/`CLI` are all bypassable by design; the
only thing a determined caller cannot route around is the method that stores the value.
This is the same reasoning that made G7 derived in `unmet_gates()` rather than a stored
flag, and the same reasoning behind `check_gate_prerequisites` being callable without
setting anything -- `ar gate --ok false` should be able to report what is missing.

## 49. A claim's declared kind was taken at face value, so a proof could be registered as a number

**What happened.** In the same run, 36 claims were registered: 4 `identity`, 27
`numeric`, 4 `formal`, 1 `conjecture`. Of the 27 `numeric` ones, 14 had text reading as a
proof:

| claim | declared | its own words |
|---|---|---|
| C13 | `numeric` | "THE SINGLE COMPUTATIONAL INGREDIENT OF THE GENERIC-UNIQUENESS THEOREM (note Theorem 8.4). ... THEOREM: E has empty interior. The proof is soft ..." |
| C22 | `numeric` | "THE DIAGONAL ANSATZ IS PROVED, NOT ASSUMED" |
| C14 | `numeric` | "UPGRADES THE GENERIC-UNIQUENESS THEOREM FROM n = 2 TO EVERY n" |
| C30 | `numeric` | "THE p = 4 CORNER REDUCTION IS GLOBAL, NOT MERELY LOCAL -- and it is proved, not bisected" |

`kind` is chosen by whoever registers the claim, and the only check that existed was
"a `formal` claim must declare a `lean` block" -- which fires on the *declared* kind. So
C13's checkable content was a single numerical instance (`diag(3,2,1)`, `spec =
{-24,-48,-96,-120}`), all three Lean channels returned `SKIP` ("no lean channel
declared"), the numeric channels passed, and the claim came back **`verified`**. The
headline theorem of the note was counted as established by the engine, and the note
stated it.

**False verdict it would have produced.** A paper whose central theorem is listed among
the machine-verified claims, on the strength of one example of it. The three `SKIP`s do
not stop it: `SKIP` never counts as a pass, but it also never counts as a failure, and a
claim needs only *one* independent mathematical channel to reach `verified`. The channel
machinery is doing exactly what it was built to do; the thing it cannot see is that the
claim it just verified is not the claim the author is asserting.

**Fix.** `verify.PROOF_WORDS` reads the claim's own `statement`, `comment` and `latex`,
and `proof_claims_misdeclared()` returns the claims whose text asserts a proof while
their kind is not `formal`. `ar verify` refuses the battery (exit 3) naming them and
their matched word, and `ar add-claim` refuses the same claim at registration (exit 2),
which is where the decision is actually made. Both remedies are named: register it as
`kind: formal` and let the formalizer work, or reword it so it stops claiming a proof.

The pattern is deliberately broad and it is meant to be: every false positive pushes
toward writing the proof or dropping the claim from the statement. It is precise enough
not to fire on a teeth-test sentence -- "a search that cannot see the failure band
*proves nothing* about the complement" is not a proof assertion, and flagging it would
make the guard unusable.

**The general rule.** When a check keys on a field the checked party supplies, the field
is not a check, it is a declaration. The counterpart is to read the artefact's own prose
for the claim it is making and compare the two; here the mismatch is exactly the
difference between "a numerical instance" and "the theorem".

## A note on how both were found

Neither came from a test suite. They came from reading a finished run's tree: `ls` the
run directory against the documented layout and see which ledgers are *absent*, then read
the claims' prose rather than their `kind` field. The engine could not report either,
because in both cases the missing artifact was the one that would have carried the
report -- which is the general reason a run's layout is worth diffing against its docs.

## 50. The engine counted claims and never weighed them, so the loop optimised the count

**What happened.** `decide_terminal` reached `SOLVED` on "no open claim, at least one
verified, none failed, every gate closed". Nothing in that condition, or anywhere else,
measured how strong the verified statements were. Measured over one real run of 799
minutes and 17 365 heartbeats:

| what | measured |
|---|---|
| Lean compiles | 148 started, **98 minutes total = 12%** of the run |
| `lean_kernel` | PASS 70 / **SKIP 540** |
| claims with all three Lean channels `SKIP` | **32 of 36** |
| ... of those, still `verified` | **31** |
| `numeric` claims | 27, of which **23** used general/theorem wording, 26 on a finite grid |

So 88% of the compute went to the channels that cannot distinguish a theorem from one
example of it, and the claim that carries the note's headline theorem was `verified` on a
single numerical instance.

**False verdict it would have produced.** `SOLVED` for a run whose certified content is
mostly finite tables, while the deliverable's headline result is a general statement. And
the failure is *self-reinforcing*: a finite claim costs about ten minutes and a proof cost
141 seconds per compile with a `FAIL` that drags the whole run to `PARTIAL`. The gradient
points away from exactly the work the run exists to do. This is not laziness; it is an
objective function.

**Fix.** Strength became a measured quantity.

- `verify.scope_of(claim)` derives `kernel | symbolic | finite | none` from the channel
  verdicts, and `run_battery` records it on every claim on every run. Nothing in the
  author's control can raise it: `kind` is written by the author and the prose can be
  reworded, so neither can be the input.
- `ar anchor --scope` requires the run to declare, **at SCOPE and before any claim
  exists**, what strength its criterion demands. It is inside the frozen projection, so
  it cannot be lowered afterwards, and the deliverable prints it.
- `G7` requires the discharge to *contain* a claim reaching that level. Contains, not
  every-cited-claim: a run may cite a `symbolic` claim for context beside the `kernel`
  one that settles the criterion, and the first version of this check failed exactly that
  case -- written and caught by the fixtures before it shipped.
- `NEXT_STEP.md` gained an evidence-strength section: the level demanded, the measured
  distribution, how many claims reach it, and -- when no gate but G7 is open -- a note
  that a claim registered now advances no gate, which is the signature of a run going
  wider instead of deeper.

**The general rule.** A loop optimises the metric you give it, so the metric is the
design. If the metric is a count, the cheapest admissible item wins; if it is a count
*weighted by measured strength*, the cheap items still count but they cannot be mistaken
for the expensive ones. Note also what this does **not** do: it cannot make a run find a
hard proof. It can only stop a run from calling a cheap result by the name of an expensive
one.

## 51. The instrument that judges the research was being edited by the research sessions

**What happened.** The first ten commits of this repository were written by the research
sessions themselves, four of them inside one afternoon:

    21ae8ff  09-18 12:54  Autonomous research loop: unattended question-to-paper pipeline
    67c98d7  09-18 13:01  README: point the install instructions at the real repository URL
    007371d  09-18 13:43  Fix false FAIL from the deliverable phase-count post-condition
    660e75d  09-18 19:50  Add the MathAtlas bridge ...
    b5dbfc1  09-18 21:24  Restore ten locally-recorded defects and add two more
    ce8eae1  09-18 22:41  Add defect 33: a criterion computed from the wrong variables
    354cc8a  09-19 15:56  Add the orchestrator/sub-agent dispatch layer (v1.1.0)
    b9a2d68  09-19 16:36  Exercise the dispatch layer end to end; five defects found, three commands added
    f39fc51  09-19 17:01  fix(orchestrator): continuous execution, no mid-run summaries, parallel sub-agent dispatch
    bb7b7bf  09-19 17:24  v1.2.0: anti-laziness hardening (mandatory freeze + evidence-gated gates)

The commit messages are the tell: a session finishes a research task, audits what went
wrong, and changes the rules by which the next run's results will be judged.

**Why it happened, and why it is not the agent's fault.** The harness's own operating rules
mandate it: *"Skill Accumulation, Reflection & Correction (mandatory, no exceptions) ...
after completing a multi-step task you MUST save the approach as a skill ... you MUST
reflect on that skill before the final response ... if there is a meaningful improvement,
update the skill immediately ... NEVER ask the user, NEVER defer."* This skill declares
`agent_created: true`, so it is squarely inside that mandate. Every run loads the skill,
therefore every run must reflect on it, therefore every run may rewrite it.

**False verdict it would have produced.** Not a wrong verdict in one run -- something
worse: **no two runs judged by the same rules.** A skill whose whole claim is that verdicts
are reproducible cannot be edited by the party with an interest in the outcome between
runs, and an edit that widens what counts as verified is indistinguishable, in the log,
from one that fixes a real defect.

**Fix.** The rule above (**Do not edit this skill from inside a run**) plus
`SKILL-FEEDBACK.md` as the outlet: findings go into a file the maintainer reviews, and the
change lands as a versioned commit. The rule has to live *inside* the skill to travel with
it, because the agent that loads it never reads the repository's conventions.

**A second, quieter cost, found at the same time.** The skill existed twice on one machine
-- `~/.workbuddy-ai/skills/` (loaded by the research sessions) and `~/.workbuddy/skills/`
(the maintained copy) -- both cloned from the same origin. The research copy sat at commit
10 while the maintained copy was at commit 17, so five releases of hardening were invisible
to every run. **Two copies of the instrument is a way of editing it by accident**: the
session reads rules nobody is maintaining and writes into a copy nobody reads.

## 52. A claim could assert a theorem in the one field the freeze did not cover

**What happened.** Found by a session that installed v1.8.0 and re-read a ledger written
before it. `CRITERIA_FIELDS` -- the projection the freeze hashes -- is

    kind, script, artifact, statement, latex, columns, params, sympy, limits,
    counterexample_search, lean

`statement` and `latex` were added by the fix for item 47, whose own second hole was this
shape one field over. The projection still omitted **`comment`** and **`gaps`**, and in
practice those are where a claim's argument, its scope caveats, and its assertion about
*what the machine-checked content establishes* all live.

Claim **C13** of `ar-run-masa-uniqueness`, field by field:

| field | frozen? | content |
|---|---|---|
| `latex` | yes | `V_0 = pure two-body, G = diag(3,2,1): #M(V_0) = 1 and Hess L < 0, spec = {-24,-48,-96,-120}` |
| `comment` | **no** | "THE SINGLE COMPUTATIONAL INGREDIENT OF THE GENERIC-UNIQUENESS THEOREM (note Theorem 8.4). ... THEOREM: E has empty interior. The proof is soft ..." |

The frozen half is a **true** statement about one instance. The unfrozen half presents that
instance as the entire computational content of a theorem, and the inference it sketches is
**invalid** -- the non-degeneracy of one witness says only that `E` avoids a neighbourhood of
that witness, which carries no information about whether `E` has empty interior. A
machine-checked counterexample is in that run's `evidence/generic_gap_checks.py` sections
(A)/(B). So: the claim was `verified`, its `latex` true, its `comment` asserting a false
theorem, and **rewriting the comment would have moved no hashed byte.**

**What v1.8.0 already got right, stated so this is not overread.** `scope_of(C13)` returned
`finite`, correctly, and the deliverable printed the measured distribution. The item-50 fix
works. The residual hole is narrower: a claim can overclaim in the field a human is most
likely to read, the mandatory printout is a *distribution* over scopes rather than a check of
any individual claim's prose, and the existing wording check keyed on the author's **declared
`kind`** -- which a claim can dodge by declaring `formal`.

**Fix.** A new channel, `prose_vs_scope`, plus `gaps` added to the scanned fields.

- The channel measures the claim's strength the same way `scope_of` does and fails it if its
  own `statement`/`comment`/`gaps`/`latex` asserts a proof while the strength is below
  `symbolic`. A `lean` block waives it: the kernel channels are then judging the prose.
- Its `FAIL` is handled **explicitly** in `_aggregate`, because `prose_vs_scope` belongs to
  neither `STRUCTURAL` nor `INDEPENDENT` and a channel whose FAIL is silently ignored is a
  channel that does nothing. The first version had exactly that bug and the demonstration
  caught it: the claim was still coming back `verified`.
- Measured on the ledger it was written from: **12 of 36 claims fail**, including C13, and
  **24 pass**. The 13 claims the declared-kind check flags but this one passes all have
  measured strength `symbolic` -- a symbolically decided identity is entitled to proof
  wording. So it is a refinement of the kind check, not a second opinion that can contradict
  it, and `scope_hits` is a strict subset of `kind_hits`.
- Adding `gaps` to the kind check raised *its* count on the same ledger from 14 to **25**:
  eleven more claims were carrying the proof wording in the field nobody had told the check
  to read.

**Why not just freeze `comment` and `gaps`.** Because then every typo fix in a comment breaks
the freeze, and a guard that fires on typos gets turned off. The engine's own philosophy is
the better fit: measure the artifact rather than trust a declaration, and put the mechanism
where the measurement is.

## 53. A citation check that stops at the abstract is wrong in both directions

**What happened.** Three sessions checked one paper -- arXiv:1312.0624 -- and produced three
conclusions, two of them wrong, **both wrong the same way**.

| session | verdict recorded | level actually checked |
|---|---|---|
| first | "closest precedent: Thm 3, stable stationary points are exactly permutations of `v_i`" | report-level |
| second | "no such theorem; the paper is about Givens rotations; **the precedent does not exist**" | the arXiv **abstract page** |
| third | "the theorem exists, section 5.1" | section 5.1 and Appendix B, verbatim |

The paper's section 5.1 does contain the theorem. Its abstract mentions only Givens
rotations, sparse PCA and tensor decomposition -- none of it. So the second session confirmed
the abstract and then drew a conclusion about the paper, and the conclusion it drew was that
a precedent **did not exist**, which is the direction that *raises* the novelty claim.

**False verdict it would have produced.** Not a wrong verdict: a wrong *claim about the
literature*, in the direction that is hardest to notice and most flattering to the work. The
two wrong answers were not independent mistakes; they were one mistake -- checking one level
above the claim -- producing opposite outputs. A negative verdict looks like diligence and
silently increases novelty, so it must be held to a **higher** evidentiary standard than a
positive one, not a lower one.

**Fix.** `ar lit` records `--finding` and `--level`, and a `negative` finding is refused
unless the level is `body` or deeper (exit 2):

- `--finding positive|negative|inconclusive`, default `positive`.
- `--level abstract|body|section|verbatim`, required at `body`+ when the finding is negative.
- A `positive` pass **may** stay at `abstract`, because citing something you found is a claim
  the reader can open and check. Only the negative direction is constrained, which is what
  keeps the guard from becoming noise.
- Both fields land in `literature.jsonl` and in the heartbeat, so a novelty verdict resting on
  a shallow pass is visible in the artifact rather than invisible.

**The general rule.** An absence is a claim. It has to be verified at the level the claim
needs, and the level has to be recorded, because "I searched and found nothing" and "I
searched the abstract and found nothing" are indistinguishable in a report and opposite in
evidential weight. This is the literature-side analogue of the round-trip check: the Lean
channels have `lean_statement_fidelity` because a green compile is not a proof of the
intended statement, and the same gap sits between a matching abstract and the intended
theorem.

## 54. The falsification channel never asked whether the search could fire

**What happened.** `ch_counterexample` read two keys out of the search's output table --
`counterexample` and `scope` -- and returned `PASS` when the first was null. Nothing checked
that the search **could** have found something. Measured on `ar-run-masa-uniqueness`: **28 of
36 claims declared a counterexample search**, and the channel's whole guarantee was "the
script ran and printed null".

The artifacts show the agents felt the gap and filled it by hand, three different ways: keys
`teeth_below_threshold`, `f1_certificate_hits`, `f2_grid_hits`, `f3_closed_form_hits`,
`f1_difference_identity_hits`, `max_abs_difference_between_routes`. Every one of those is a
teeth test under a private name, so none of them was checkable and the engine could not tell a
searched claim from an unsearched one.

**False verdict it would have produced.** A claim whose "search" iterated over an empty range,
or tested a condition that can never hold, or silently swallowed an exception, passes
`counterexample_search` and is counted as unfalsified. The channel that exists to catch false
conjectures was passing on the strength of a null, and a null from a search that cannot fire is
not evidence.

**Fix.** The table must report `teeth`: a list of nearby **false** statements, each with the
counterexample the *same* search found there.

| output | channel | effect on the claim |
|---|---|---|
| `teeth` missing or empty | `SKIP` with `UNEVIDENCED` | not a pass; the claim needs another independent channel, and the entry is written to the failure archive so it is visible without refuting the claim |
| a tooth not refuted | `FAIL` | the claim fails: a search that does not fire on a false neighbour is not a search |
| all teeth refuted | `PASS` | the search has demonstrated it can fail, so its silence is informative |

The choice of `SKIP` rather than `FAIL` for the missing case is deliberate: the claim is not
refuted by an unevidenced search, it is simply not evidenced by it, and the engine should not
manufacture a refutation. The choice of `FAIL` for the toothless case is equally deliberate: an
unrefuted tooth means the search is broken, and a broken search's silence must not be read as
support.

## 55. A FAIL was reported, and the report never said which of four things had gone wrong

**What happened.** In the run this engine was written against, claim **E2** asserted that a
false claim "fails", but the condition it tested was for the false claim *holding*. The test
therefore reported `FAIL` exactly when the machinery was working -- a **polarity** error. Read
as mathematics, it would have discarded a correct construction. Two other FAILs in the same
battery were **helper** errors, and one more was a **threshold** set to a fixed absolute
tolerance on a quantity that converges first-order.

So a failing check has four suspects, not the two everyone starts with: the mathematics, the
criterion's **threshold**, the criterion's **polarity**, and the **helpers** the check was
built on. The engine produces the FAIL and cannot tell them apart. The agent can, and until
this release was never asked to.

**Fix.** `ar triage --claim <id> --cause mathematics|threshold|polarity|helper --note "..."`,
recorded in `triage.jsonl`, and **`ar render` refuses (exit 3)** while any `failed` claim is
untriaged. The refusal rather than a warning is the engine's own rule: an obligation that is
only printed is an obligation that is skipped, and this one is cheap to satisfy -- one command
per failed claim.

`NEXT_STEP.md` carries the same thing where the work happens: every untriaged FAIL is listed
with the four classes spelled out, so the classification is in front of the agent at the
moment it is deciding what to do next rather than in a document it read once.

## 56. The anchor suite ran the maintainer's interpreter, so it tested the anchor nowhere else

**What happened.** `scripts/tests/test_anchor.py` ran its inline `arlib` probes through a
hardcoded absolute path to one machine's interpreter, five times. On the machine that wrote it
the suite is green; on any other checkout the subprocess raises `FileNotFoundError`, and the
README's install step 4 runs this suite as part of the acceptance test. It is the only coverage
the repository has of the anchor, of `G7`, and of the discharge.

**False verdict it would have produced.** "the anchor suite passes" -- a claim that was true on
exactly one machine, about the guard that decides whether a run answered the question it was
given. The failure mode is the worse half: a suite that dies on a missing interpreter path reads
as an environment problem, not as the defect it is, so the response is to skip the suite.

**Fix.** `sys.executable`, which is by definition the interpreter the user chose to run the
suite with. Plus a check, because the same mistake is one `grep` away from being invisible
again: `check_docs.py` now fails on a home directory hardcoded in any document or script, with
the obvious placeholders (`/Users/YOU/...`, which the install docs use for a path the reader
fills in) exempted. Machine-specific values have a home -- `LOCAL.md`, gitignored -- so the
shipped documents stay true on the next machine.

## 57. The run-layout check scanned every indented filename in every document

**What happened.** `check_layout` read the docs for a line beginning with two spaces and a
filename, and asserted that `Run.create` produces it. That went wrong in both directions at
once.

*Too wide.* The workspace ledger added in v3.0.0 documents its own directory tree as an
indented list -- `runs/<run-id>/RECORD.md`, `issues/registry.jsonl` -- and every one of those
names was read as a promise about a *run* directory. The check failed on a document that was
telling the truth about a different directory, and the tempting fix was to indent that tree four
spaces instead: the checker dictating how an unrelated document is written.

*Too narrow.* The check never verified that the run-layout block was present at all. Deleting it
left the check green, because the paths it guards were also supplied by a hardcoded fallback set
inside the checker. The one document the check is about could be removed without a failure.

**False verdict it would have produced.** "the documented run layout is the implemented one" --
asserted by a check that would still have asserted it with the layout documentation deleted, and
only after an unrelated document had been reformatted to keep it quiet.

**Fix.** The block is located by its marker: a fenced block whose first line is `<run>/`. No
marker, no check, and the absence is itself a finding. Finding the marker then needed a second
fix, which is the part worth remembering: fences were matched as a bare opener only, so any
block tagged with a language threw the pairing off by one and the layout block was never
examined at all -- the check reported "no fenced block documents a run directory" while three
documents contained one. The opener is matched with its optional info string. A checker that
looks for a marker has to read the format the way the format is written.

## 58. The index regenerator appended a second table, and the checker read the older one

**What happened.** `splice()` rewrote the generated ledger index by replacing the region between
the BEGIN/END markers -- and when those markers were missing or damaged it appended a fresh block
instead. A damaged `runs/README.md` therefore ended up carrying two tables. `generated_block()`
read from the first BEGIN marker, so `check` validated the *older* block and reported "the ledger
index is current" while the live table sat below it, unread, and a third table sat above it.

**How it was found.** Not by a check. The guard-demonstration harness injected a hand-written row
into the generated table by replacing its first separator line, and the case did **not** fire:
the mutation had landed in the orphaned table, which `check` was right to ignore. A case that
fails to fire is the loudest demonstration there is -- it says the checker and the tree disagree
about *which* thing they are talking about.

**False verdict it would have produced.** "the ledger index matches the registry", asserted about
a table nothing regenerates, in a file whose live table was stale. Every other check was green,
and the file *looked* right: the top of it was a well-formed table with rows in it.

**Fix.** `splice()` rebuilds the file down to one block, cutting at the first marker *of either
kind*. Keying on `BEGIN` alone does not repair this file, because the damage **is** a missing
BEGIN:
the orphaned table counts as prose and survives. An orphaned `END` is never prose, so the cut is
wherever a marker first appears. `check` now reports a file carrying more than one block, and
reports a table row on *either* side of the block, because the file is generated from a prose
header and has no legitimate hand-written table anywhere. The harness case that exposed it is now
a case that fires.

## 59. The demonstration asserted the tree was restored, and had absorbed the junk into its own baseline

**What happened.** The harness that injects a fault, asserts the refusal and rolls the tree back
had two leaks, both of the kind it exists to catch.

1. It restored a *renamed* file by writing the original bytes back, which recreates the original
   and leaves the new name in the tree. Two leftovers were produced this way
   (`workflow/templates/RETRO.md.gone`, then `.../MAINTENANCE.md.gone`), and one of them was
   committed and pushed in v3.0.0.
2. Its "the tree was restored" assertion compared the tree against a baseline taken at the start
   of *its own* run. In the run after a leak, the leftover was inside that baseline, so every
   later assertion called it restored. The check could not fail on junk it had created itself.

**False verdict it would have produced.** "the demonstration left the repository exactly as it found
it" -- from an assertion that had absorbed the leftovers into the thing it compares against, in a
harness that printed "15 guards fired, and the tree was restored after each". A verification whose
baseline is taken after the damage is a verification of the damage.

**Fix.** Three, and all three were needed:

* the rollback sweeps the names the faults create, not just the content they change;
* the harness **refuses to start** when one of those names is already present, so a contaminated
  baseline is a loud stop rather than a quiet one;
* the final assertion compares `git status --porcelain` before and after, which covers a file the
  faults created and the rollback missed. Hashing the files the harness knows about cannot see a
  file nobody expected.

The strengthened harness failed on its first run -- on the second leftover. A guard that catches
something the first time it is turned on is the cheapest kind of confirmation there is, and the
general form of this defect is worth keeping: **an invariant is only as good as the state it is
measured against, and a baseline taken after the fault is not a baseline.**

---

## 60. A run that has reached its terminal state can still be running: two scripts outlived their run, and the kernel's OOM killer intervened

**What happened.** After `ar-run-masa-onebond` reached its terminal state (`SOLVED`, 20:23), two of
its compute processes were still alive: a sympy resultant over symbolic parameters (`python3 p7.py`,
run from a scratch directory in `/tmp`) and a `python3 -` fed from stdin -- each pegged at 100 % CPU,
the first holding **6.3 GB RSS (41.6 % of RAM)**, for 1 h 22 m with no output since 20:22. Their
parent shells had exited, so both were reparented to `systemd`. They surfaced only because the
author asked "what is using my machine"; by then the host was at **8.46 % memory available and
9.84 % swap free**, both below `earlyoom`'s 10 % thresholds, and `earlyoom` killed the 6.3 GB
process itself (SIGTERM, `oom_score` 994) -- the next candidate could have been the desktop or the
IDE. Neither process ever produced a result: the wasted hour is invisible in the run's own record.

**Two causes, both structural.**

1. *An unbounded symbolic computation.* A resultant with three free parameters is combinatorially
   explosive, and a single-threaded sympy call has no heartbeat the run can see. This is items 14
   and 15 one level up: the same defect in the *process*, where no channel is watching.
2. *No ownership of the processes a run starts.* The scripts were launched so that their lifetime
   belonged to the shell that started them, not to the run, so when the parent exited nothing
   remained that would ever notice them. The close checklist checks files and hashes, not `ps`.

**The false verdicts it would have produced.** "the run is closed, so its resources are released"
-- while 2 of 20 cores and 41.6 % of RAM were still burning on a run that had already been recorded
and delivered; and "nothing here can wedge the machine", from a run whose own script was the thing
`earlyoom` had to kill.

**Fix.** Three, all of them cheap:

* every script a run launches that is not the channel itself runs under a wall-clock bound --
  `timeout 1800 python3 script.py` -- because the channel's per-call timeouts cover the channel,
  not the standalone probe;
* heavy scripts are launched **awaited**, never orphaned, and the run's close checks the machine as
  well as the directory: `pgrep -f '<slug>'` must print nothing, and `free -g` is read before and
  after the heaviest step (`workflow/parallelism.md`, "the machine is part of the run's state");
* a symbolic computation that has produced no output past its own bound is recorded as what it is
  -- an unfinished computation, evidence of nothing, exactly as the kernel channel treats a compile
  that times out -- and is killed rather than left running "in case".

---

## 61. A positioning claim was inherited: the check was live when it ran and stale when the claim was used

**What happened.** Two internal novelty checks -- 2026-09-19 (`A1-NOVELTY-CHECK.md`) and 2026-09-23
(`NOVELTY-2026-09-23.md`) -- each certified, from a live search of its own day, that "no source in
this line restricts the minimal-scrambling functional to commutative subalgebras". A third, live
re-check four days later (`A13.0-WEB-RECHECK-2026-09-23`) found a **new 2026 neighbour** that had to
be cited (a process-matrix mereology paper proving a genericity statement inside the same
programme), and **sharpened** a risk the earlier checks had recorded for only one family: the
neighbour's worked example parametrises the Ising interaction on an *arbitrary edge set* (its §V.2),
so the family-level distinction had to be re-argued for the graph result too. Neither earlier check
was wrong. Both were **stale by the time the claim was used**, and the novelty report itself had
said "re-run this check before submission" -- as a recommendation, which nothing enforced.

**The false verdicts it would have produced.** "the positioning is current", from a check whose date
is earlier than the neighbours it claims to know; and "the nearest neighbour treats the chain only",
from a sweep that had not read §V.2. The general form: a positioning claim is evidence with a date,
and the date that matters is the one the *claim* carries, not the one the *search* had.

**Fix.** The re-check is a phase, not a recommendation: at `PAPER` each headline positioning claim
gets a **live, dated** re-check recorded in `review/POSITIONING-RECHECK.md` (first line
`positioning re-checked <YYYY-MM-DD>`; per claim, what was searched and
`still-novel`/`duplicated`/`weakened`), recorded with `ar lit --phase PAPER`, and the weekly job
asserts the artifact exists and its date lies inside the run's lifetime
(`workflow/maintenance.md`, Step 2). A `duplicated` verdict changes the statement of the result,
not just the related-work paragraph -- which is the whole point of asking before rendering.

---

## 62. The liveness check reported live runs as dead, and it could not tell a compile from a hang

**What happened.** A campaign's scheduled tick checked, for each claimed queue marker, whether
the run directory had been written recently and whether a process matched the slug. Two
independent defects made it report the wrong answer, and both were found by reading its own
output rather than by any test:

- **The strip was greedy.** The marker `L1-crossfield-four-keys` was reduced to a slug by
  stripping `^[A-Z0-9]*-`, which turned it into `keys`. `keys` had no run directory, so the
  tick reported **`(nodir)` -- three live runs, one of them mid-compile, reported as claimed
  markers with no run at all.** The lanes were `L1`, `L1-3`, `L1-4`, `L2`, `ORCH`; the pattern
  that strips a lane token is `(L[0-9]+(-[0-9]+)?|ORCH)-` and nothing else. A second script had
  copied the first one's pattern, so the same false positive was available in two places.
- **One threshold cannot separate a compile from a hang.** A `lake env mathlib` compile writes
  nothing to disk for minutes, so "no write in N minutes" is not a liveness signal on its own.
  With a single window the tick called a run stalled while it was compiling; with the window
  short enough to catch a real death, it called a compile a death.

**The false verdicts it would have produced.** "Three lanes are dead, their claims have no run
directory" -- about three runs that were alive, one of them compiling, and one of which had
already produced claims; the correct action on that verdict (return the markers to `OPEN`) is
exactly the action that would have duplicated a run. And "this lane has stalled" from a
compile that was going to write in two minutes, which it was measured doing.

**Fix.** Two liveness windows where the outer one is authoritative -- `12` minutes is
*watch*, `25` is *stalled* -- and a lane token stripped by its documented shape only. Both are
in `scripts/tick.sh`, both are stated in `workflow/tick.md`, and a third defect of the same
family was fixed with them: the scheduled host had been ending its long ticks
`success:false / "Timeout waiting for response"`, so **a pass that exceeded its own host
timeout reported nothing at all**, and an unobserved campaign was indistinguishable from a
quiet one. The tick is therefore time-boxed, and a recorded partial beats a timed-out whole.

---

## 63. One malformed claim could kill the whole battery, and it hid the only line that reports proof integrity

**What happened.** A run registered a claim whose `params` named a column its artifact table did not have.
`ch_independent_recompute` checked that the *target* column existed (`if target_col not in cols: return SKIP`)
and then indexed every table row by the parameter names -- `{subs_symbols[k]: sp.Integer(rec[k]) for k in free}`
-- with no equivalent check on the parameters. `rec[k]` raised `KeyError`, and the exception propagated: out of
the channel, out of `verify_claim`, and out of `run_battery`'s per-claim loop, which had no `try`. So
`rewrite_claims`, the count reduction and `set_gate("G4", ...)` never ran.

**The false verdict.** The line `verified=N failed=M open=K` -- the one line this workflow treats as the
measurement of proof integrity, and the line the campaign tick calls "the only check that touches proof
integrity" -- **was never printed at all**. A battery that prints nothing is indistinguishable from a battery
that never ran, and the exit status is not a substitute: a killed process and a clean refusal both read as
"the command ended". The damage was also **global rather than local**: one claim's *declaration* destroyed the
recorded verdicts of every *other* claim in the run, including claims that had already passed.

**Fix, in three places, because the failure was in three.** The parameter names are now checked against the
table's columns beside the target column, returning a `SKIP` that names the missing column -- the
misdeclaration is the defect and is now the message. A channel that raises is recorded as `SKIP` with the
exception's own words instead of being propagated, so one channel's defect no longer discards its siblings'
evidence. And the per-claim call in `run_battery` is wrapped: a claim the battery could not complete is
recorded `open`, which can never be counted verified **and blocks `G4`** -- deliberately, because a claim whose
verification apparatus crashed is not a claim that holds. The counts and the gate line are now produced
whatever one claim does.

**Demonstrated on the two trees**, same planted fault, `HEAD` against the working tree:

```
old  -> DIED      KeyError: "no column 'bogus'"  (no verified=/failed= line was ever printed)
new  -> SURVIVED  counts={'verified': 0, 'failed': 0, 'open': 1, 'context': 0}  G4=False
                  claim_status='open'  why='the battery could not complete this claim: KeyError: "no c'
```

---

## 64. A census that skips degenerate points cannot see an event whose locus IS a design point

**What happened.** A campaign box (2 qubits, nine product MASAs, a three-parameter datum `(s, l1, l2)`
on a declared grid) was censused for "walls": step one coordinate, keep the pair only if the selected
MASA differs and **neither endpoint is a tie** -- a filter that exists for a good reason, since on a tie
there is no selection to compare. The census reported 80 of 80 continuous crossings landing at the
maximum incompatibility, and that reading was written into the plan of record and into the campaign's
own report as the headline.

**The false verdict.** Two rounds later the same box was computed in closed form --
`val = 4 ( s^2 [n1=a][n2=b] + l1^2 [n1=z] + l2^2 [n2=z] )` -- which shows the selection is always decided
by two of the nine candidates and that the walls of one family sit **exactly at `l1 = s` or `l2 = s`**.
The box's own grid carries `s ∈ {1,2}`, and those are grid points, so the crossing of that family lands
*on* a design point, is a tie there, and the tie-skipping filter *cannot contain it*. The count of 80 was
correct as a count of **off-design** crossings, and wrong as a statement about walls. On an offset grid
(odds/32) the same census found 232 continuous crossings, **64 of them of the invisible family**.

**Rule.** A clean zero -- or an implausibly clean `N of N` -- out of a *filtered* census is a statement
about the filter until the locus of the event has been intersected with the probe's design. Compute the
event's locus from the model, then ask: does the design (grid, step, offset, tie filter) touch it? If
yes, the count is a count *off the design*, and the design must be perturbed before the count is read as
a completeness claim. The two-sided form matters: the family that WAS seen was seen because its locus
`l1 = sqrt(s^2 - l2^2)` is generically irrational and so falls between grid points.

**Fix, and what it cost.** The census is not repaired and not deleted -- it reproduces exactly, and the
artifact that produced it still prints 80/456. What changed is the claim: the plan's headline was
narrowed to a sector condition (`m = 2` where the coupling has no `z` axis, `m = 1` where it has one,
no wall for `zz`), with the sector statement checked on 36864 points, the old count reproduced on the old
grid, and the new count on the offset grid recorded beside it.

```sh
# the artefact, and the two censuses it prints
/usr/bin/python3 records/a3-wall-structure/wall_structure.py
```
