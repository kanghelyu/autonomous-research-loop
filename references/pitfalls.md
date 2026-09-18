# Pitfalls found while building and testing this engine

Each entry is a real defect encountered during construction, with the false
verdict it would have produced. They are recorded because every one of them
would have been invisible in a passing run.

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

