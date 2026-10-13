# Protocol specification

This file specifies the engine unit-run schema, not a whole-campaign scheduler or host capability
guarantee. Current mode/scope follows SKILL.md; continuous execution follows
`references/autonomous-execution.md`; all concurrency follows `workflow/parallelism.md`.
Machine gates do not replace independent statement-fidelity and scientific review.

## Phases

The loop advances through eight phases. `DONE` is terminal. A phase may be
re-entered at most `max_phase_attempts` times (default 3); further re-entries are
recorded in `run.json:blocked_reentries` and force the run toward a terminal
state.

| Phase | Purpose | Gate it sets |
|---|---|---|
| `SCOPE` | make the question precise, write the anchor (`ar anchor`), define what "solved" means | G0 |
| `LITERATURE` | establish prior art; decide novelty vs verification track | G1 |
| `HYPOTHESIS` | register falsifiable claims with verification plans | G2 |
| `EXECUTE` | produce scripts and Lean sources through the provenance layer | G3 |
| `VERIFY` | run the battery; repair or record obligations | G4 |
| `REVIEW` | counterexample search, fidelity audit, list surviving gaps | G5 |
| `PAPER` | render the deliverable, after a live dated prior-art re-check of each headline positioning claim (`review/POSITIONING-RECHECK.md`) | G6 |
| `DONE` | terminal | — |

Each phase has a dispatch plan: `ar dispatch --run DIR` prints the roles the
phase wants, the fan-out, and the delegation message for each. `VERIFY`
dispatches nobody -- the battery is a program and no sub-agent produces a
verdict. `ar dispatch --freeze` hashes the criteria, and `ar verify` refuses
with exit 3 if a criterion moved afterwards. See `references/dispatch.md`.

## Advancing the machine in agent mode

The scripted fixtures walk the phase machine through the state API. In agent mode
the same API is reachable as commands, so a real run does not have to write its own
wrapper:

    ar phase    --run DIR --to EXECUTE --note "artifacts built"
    ar gate     --run DIR --gate G3 --ok true --evidence "artifacts/out/A1.json"
    ar anchor   --run DIR --sharpened "..." --criterion "..."     # SCOPE, once
    ar anchor   --run DIR --met --claims C1,C3 --how "..."        # PAPER, the discharge
    ar decision --run DIR --question Q --assumption A --risk R

`ar phase` advances and `ar gate` marks the gate the phase was meant to close:
SCOPE/G0, LITERATURE/G1, HYPOTHESIS/G2, EXECUTE/G3, VERIFY/G4 (set by the battery
itself), REVIEW/G5, PAPER/G6. G7 is not in that list because it is not closable:
it is derived from `anchor.json` on every read (see §Gates), and `SOLVED` requires
all of G0..G7, so an unmarked or unanchored run cannot reach it.

`--ok true` needs four things and refuses (exit 2) without any of them: the
evidence (`--evidence`, naming the file or claim that closes the gate), a recorded
literature pass for that phase (`ar lit`), a recorded dispatch for every role
`ar dispatch` plans for that phase (`ar dispatch --record`; an explicit `--result
inline` counts), and — for G0 only — a written anchor. `VERIFY`/G4 is exempt from the
last two: it is the battery, a program, and it dispatches nobody. See
`references/dispatch.md` §11-12.

## Gates

```
G0  the research question is precise and the success criterion is operational
G1  literature checked: is the result already known, or is a weaker version known
G2  the conjecture or candidate solution is falsifiable and carries a verification plan
G3  every numeric/symbolic assertion has traceable provenance from an executed artifact
G4  the battery passed: rerun-stable, no hardcoding, probe-sensitive,
    plus at least one independent mathematical channel
G5  adversarial review ran a counterexample search and listed surviving gaps
G6  the deliverable is written, including open problems, assumption ledger
    and failure archive
G7  the anchored success criterion is discharged by claims that passed the battery
```

`SOLVED` requires G0..G7 all true. Any unmet gate forces `PARTIAL` at best.

**The prerequisites are on the object, not on the CLI.** `Run.check_gate_prerequisites`
raises `GateRefused` (reason + remedy) and `Run.set_gate` calls it; `ar gate` catches it
and exits 2. They used to live in `cmd_gate`, and a real run then bypassed all of them by
calling `set_gate` from a 23-line wrapper: G0..G6 true, no evidence, and no
`literature.jsonl`, `dispatch.jsonl`, `criteria.freeze.json` or `anchor.json` on disk.
The one deliberate way past them is `set_gate(..., scripted_reason="...")`, which the
scripted fixtures use; it must be non-empty and it is recorded. See pitfalls item 48.

G0 and G7 are the two gates that are not simply "the phase did its work":

- **G0 requires a written anchor.** Its text asserts that a criterion exists, which is
  a claim about a written object. Until v1.6.0 there was no written object — the
  criterion lived in `decisions.md` and a sub-agent's reply — so G0 was satisfied by
  asserting G0. `ar gate --gate G0 --ok true` now refuses (exit 2) until
  `anchor.json` holds a non-empty `sharpened` and `criterion`.
- **G7 is derived, not set.** It is recomputed from `anchor.json` on every read of
  `Run.unmet_gates()`, and `ar gate --gate G7` is refused outright (exit 2) as well as
  `Run.set_gate("G7", ...)`. It is satisfied only when the run has recorded a discharge
  (`ar anchor --met --claims ... --how ...`) and every claim that discharge cites is
  `verified`.

The ordering that makes G0 meaningful is enforced: the anchor may not be written once
a claim exists, and `criteria.freeze.json` records the anchor's stamp alongside the
claim criteria, so rewriting the criterion after the freeze is reported by
`ar dispatch --check` as `the anchored criterion was rewritten after the freeze`.

## The anchor

`anchor.json` has one job per field, and the fields have different lifetimes:

| Field | Written by | Frozen? |
|---|---|---|
| `question`, `question_sha16` | `ar init` (copied from `run.json`, never retyped) | yes, as part of the stamp |
| `sharpened`, `criterion` | `ar anchor --sharpened ... --criterion ... --scope ...`, SCOPE only | yes |
| `criterion_scope` | the same command, required | yes |
| `sha16` | the command, over the four fields above | it *is* the freeze input |
| `met` | `ar anchor --met --claims C1,C3 --how "..."`, any time after the criterion exists | **no** — deliberately outside the projection, or the only way to close G7 would be to break the freeze |

`met` sits outside the frozen projection on purpose. G7 asks a question about the
criterion, not part of it, and it has to remain answerable after the freeze. What keeps
it honest is not the hash but the check: the cited ids must exist and must be
`verified`. `ar anchor --run DIR` with no flags prints both the record and the state,
which is the fastest way to see whether a run is still anchored to its question.

## The channels

Eleven, in three groups plus one fidelity check:

- **structural** (`determinism`, `hardcode_scan`, `probe_sensitivity`): the artifact is what
  it claims to be. Only run when the claim declares a `script`.
- **independent mathematical** (`lean_kernel`, `lean_statement_fidelity`, `lean_obligations`,
  `symbolic_identity`, `independent_recompute`, `limits_special_cases`): a second route to
  the same answer that does not share the first route's failure mode.
- **falsification** (`counterexample_search`): an FAIL here forces `failed` on its own.
- **fidelity** (`prose_vs_scope`): does the claim's own prose assert more than the channels
  established? The mirror of `lean_statement_fidelity` one level up -- that one exists
  because a green compile is not a proof of the intended statement, this one because a
  finite table is not a proof of the theorem the *same claim's* `comment` asserts. It fails
  only below `symbolic` strength and is waived by a `lean` block, so a claim whose identity
  was decided symbolically over its declared domain is entitled to proof wording, and the
  full demonstration on a real ledger is `ar-run-masa-uniqueness`: 12 of 36 claims fail it,
  including C13, whose frozen `latex` is a true statement about one instance while its
  unfrozen `comment` calls that instance "THE SINGLE COMPUTATIONAL INGREDIENT OF THE
  GENERIC-UNIQUENESS THEOREM". The 13 claims the *declared-kind* check flags but this one
  passes all have measured strength `symbolic` -- it is a refinement, not a contradiction.

Two consequences spelled out: structural channels only run when the claim declares a
`script` (a purely formal claim has no numbers to check for fabrication and is judged on the
independent channels alone), and a claim whose only available channels `SKIP` stays `open` --
the run degrades to `PARTIAL` rather than reaching `SOLVED` by omission, which is the guard
against reporting a result nothing actually checked.

## The counterexample search's teeth

A counterexample search returns `PASS` when it found nothing. That is only evidence if the
search **could** have found something, so the artifact must report `teeth`: a list of nearby
**false** statements, each with the counterexample the same search found there.

```jsonc
{
  "scope": "n = 1..200, all two-local V with |J| <= 2",
  "counterexample": null,                  // null on the claim itself
  "teeth": [                               // the same search, on false neighbours
    {"statement": "the bound holds below the threshold",  // false
     "counterexample": {"n": 4, "lhs": 0.91, "rhs": 0.88}}
  ]
}
```

- **No `teeth`** -> `SKIP` with `UNEVIDENCED`. Not a pass: a search that has never failed
  on anything is a search that cannot fire, and its silence about the claim is worth
  nothing. Recorded in the failure archive so it is visible without refuting the claim.
- **A tooth that is not refuted** -> `FAIL`, which fails the claim. A search that does not
  fire on a false neighbour is not a search.
- Measured on a real run: **28 of 36 claims declared a counterexample search, the engine
  read two keys (`counterexample`, `scope`), and never asked whether the search could
  fail.** The artifacts had hand-rolled variants of this idea under three different names
  (`teeth_below_threshold`, `f1_certificate_hits`, ...), so none was checkable.

## Diagnosing a failure

Four rules, each from a failure that cost real work. They live here rather than in `SKILL.md`
because they are procedure, not contract.

**Suspect your own helpers before the mathematics.** Three failures in one battery were all in
the helpers, not the claims:

- a "traceless Hermitian basis" that listed only 1- and 2-body Pauli strings, so it was a basis
  only for `n = 2` (for `n = 3` it spanned 36 of 63 dimensions) and every rank came out too low;
- a conditional expectation implemented as `P X P` with `P = sum_s p_s = 1`, i.e. the identity
  map, so every difference vanished;
- a right-hand side fed raw Gaussian vectors while the left-hand side normalised them
  internally.

So before touching a criterion: print the dimension of any basis you construct, the rank of any
operator, and the value on a case you know. A criterion that "suddenly" fails after a helper was
rewritten is usually evidence about the helper.

**Keep a check's stated coverage equal to its actual coverage, and fix the shorter side.** A
docstring and the deliverable both said a rank identity was "checked for n = 2,3,4 and k = 1..n"
while the case list omitted `(n,k) = (4,3)`. The sentence stated the intent and the code fell
short, so the fix is to add the case, not to narrow the sentence. Read the claim's quantifiers
back against the enumerated case list before shipping.

**Take the search strategy from the integrand's structure.** When the quantity is multi-affine
on a box -- each variable to power at most one, e.g. `J^2 sum u_i u_{i+1} + h^2 (n - sum u_i)` --
its maximum sits on a vertex, so exhaustive vertex enumeration is *exact* where `2^n` is
affordable and beats any number of random draws. Pair it with a bounded quasi-Newton search from
many starts to probe the interior.

**And ship the teeth test for any such reduction.** A vertex-reduction argument is only as good
as its multi-affinity, so apply the same reduction to a function that is **not** multi-affine --
e.g. `-sum (u_i - 1/2)^2`, whose maximum is interior -- and confirm the route fails there.

## Failure triage

A `failed` claim must record **why** before the deliverable is written: `mathematics |
threshold | polarity | helper`. The engine produces the FAIL and cannot classify it. One
real incident: a claim asserted that a false claim "fails", but the condition tested for
the false claim *holding*, so the test reported FAIL exactly when the machinery was
working -- a polarity error, and reading it as mathematics would have discarded a correct
construction. `ar triage --claim <id> --cause <c>` appends to `triage.jsonl`, and
`ar render` refuses (exit 3) while any `failed` claim is untriaged.

## Evidence strength

The engine counts claims and, since v1.8.0, also *weighs* them. The reason is measured: an
unsupervised loop optimises what it measures, and with only a count to optimise, the
cheapest way to move a run forward is a finite table. In one real run that produced 36
claims, 27 were finite-grid `numeric` claims, 32 had all three Lean channels `SKIP`,
31 of those were still `verified`, and 23 used the wording of a general theorem -- while
88% of the compute went to the cheap channels.

Measured strengths (`verify.scope_of`, from the channel verdicts, weakest first):

| level | measured from | what it means |
|---|---|---|
| `kernel` | `lean_kernel` **and** `lean_statement_fidelity` **and** `lean_obligations` all PASS | a proof assistant checked the statement that the claim states |
| `symbolic` | `symbolic_identity` or `limits_special_cases` PASS | an identity or limit was decided over the declared domain |
| `finite` | any numeric channel PASS | a finite grid was computed |
| `none` | nothing passed | -- |

Two properties make this a check rather than a declaration:

- **It is measured, never written.** `scope_of` reads the channel verdicts, which the
  battery produces from executed artifacts and from the kernel. There is no field an
  author can set, so it cannot be raised by wording -- and it is recorded on the claim at
  every battery run, so it cannot drift from the verdicts it comes from.
- **The requirement is chosen before the evidence exists.** `criterion_scope` is written
  at SCOPE, is inside the frozen projection, and is printed in the deliverable. It cannot
  be lowered to fit what turns up.

The rule at discharge is that the discharge must **contain** a claim reaching the declared
level -- not that every cited claim does. A run may cite a `symbolic` claim for context
next to the `kernel` claim that settles the criterion; failing that would punish a
stronger answer for being honest about its parts. `state()["too_weak"]` still reports the
cited claims below the level, and the deliverable prints them.

Choosing `finite` is legitimate: a question can genuinely be a finite question. What is
not legitimate is choosing it *after* seeing that the proofs did not come out, which the
ordering makes impossible.

## Claim schema

```jsonc
{
  "id": "C1",
  "kind": "identity",              // identity | numeric | formal | conjecture | context
  // `kind` is a commitment about how the claim is checked, not a label. `formal`
  // requires a `lean` block (verify refuses otherwise). A claim of any other kind
  // whose statement/comment/latex says theorem, "is proved", "the proof",
  // "formalized" or "closes the obligation" is refused at add-claim and at verify:
  // the numeric channels cannot tell a theorem from a numerical instance of it.
  "statement": "the natural-language statement, in the claim's own words",
  "latex": "\\sum_{k=0}^{n}\\binom{n}{k}^{2}=\\binom{2n}{n}",
  "comment": "free-text rationale shown in the deliverable",

  // `statement` and `latex` are inside the criteria freeze: a criterion is two
  // things at once, what is checked and what it is claimed to establish, and
  // freezing only the machine-checked fields left the second half open -- a
  // numeric claim's prose could be reworded after the freeze without moving a
  // single hashed byte.

  // --- executed evidence (optional; omit for purely formal claims)
  "script": "artifacts/scripts/a1.py",   // must honour AR_OUT and AR_PROBE
  "artifact": "A1",
  "params": {"n": [1, 2, 3, 4, 5, 6, 7]},      // columns holding the parameters
  "columns": {"lhs": "sum_sq_binom", "rhs": "central_binom"},
  "probe_waiver": "why the probe does not apply, if it genuinely does not",

  // --- symbolic checks
  // `assumptions` declares the domain the identity is decided on. It is
  // required whenever the expression has a symbolic Sum/Product bound: sympy
  // cannot evaluate `Sum(binomial(n,k)**2,(k,0,n))` with an unsigned `n`, so it
  // returns a Piecewise and the ladder does not terminate over it. Declaring
  // `nonnegative` decides the same identity in under 0.3s.
  // Accepted kinds: integer | nonnegative | positive | real | complex.
  // Undeclared variables stay plain symbols and are never silently upgraded.
  "sympy": {
    "lhs": "Sum(binomial(n,k)**2,(k,0,n))",
    "rhs": "binomial(2*n,n)",
    "free": ["n"],
    "assumptions": {"n": "nonnegative"}
  },
  "limits": [
    {"desc": "q -> 1 recovers the classical count",
     "lhs": "([n]_q)", "rhs": "n", "var": "q", "to": "1"}
  ],

  // --- falsification
  "counterexample_search": {"script": "artifacts/scripts/ce1.py", "artifact": "CE1"},

  // --- Lean 4 formalization (optional)
  "lean": {
    "file": "lean/round2/C3.lean",
    "theorem": "ar_sum_sq_choose",
    "statement": "theorem ar_sum_sq_choose (n : Nat) : arA n = (2 * n).choose n",
    "anchors": ["arA", "(2 * n).choose n"],   // must appear in the Lean statement
    "forbidden": ["arA n = arA n"],           // must not appear
    "deep_weak_probe": false,                 // adds aesop / exact? to the probe
    "weak_probe_waiver": "reason the probe does not apply"
  },

  // --- statement fidelity
  "roundtrip": {
    "original_nl": "For every natural number n, the sum ... equals C(2n,n).",
    "informal": "back-translation of the Lean statement",
    "verdict": "match",              // match | mismatch
    "differences": []
  },

  "gaps": ["anything still open, stated explicitly"]
}
```

### The `AR_OUT` / `AR_PROBE` contract

A script registered as evidence must:

- write `{"columns": [...], "rows": [[...], ...]}` to the path in `AR_OUT`;
- be deterministic (fixed seeds, no wall-clock or hash-order dependence);
- when `AR_PROBE=1`, perturb one internal parameter by roughly 3 percent and
  still write a table of the same shape.

A script that ignores `AR_PROBE` will have an output identical to the baseline,
which is the signature of a hardcoded answer.

## Channel-to-failure-mode mapping

The PRBench taxonomy of agent failures in physics-paper reproduction, and the
channel that catches each one:

| PRBench failure mode | Channel | Detection |
|---|---|---|
| fabricated data | `hardcode_scan`, `probe_sensitivity`, `determinism` | literals shared between output and source; identical output under perturbation; non-reproducible reruns |
| formula implementation error | `symbolic_identity`, `independent_recompute` | the closed form is recomputed independently and compared row by row |
| algorithm fidelity drift | `counterexample_search`, `limits_special_cases` | a widened exact-arithmetic search, and behaviour in declared limiting regimes |
| parameterization convention mismatch | `limits_special_cases`, `sympy.free` | the claim must state which convention it uses; limits pin it down |
| unable to debug silent failure | `lean_obligations`, `counterexample_search` | every obligation is enumerated; silence is not an outcome |
| environment constraint mismatch | `determinism` (timeout/exit recorded) | a script that cannot run is a recorded failure, not a pass |

## Lean verification granularity and cost

The question this section answers: the kernel check is slow, so how large should a unit of
checking be? The answer follows from *where* the time goes, which is not where it looks.

**Three sub-costs, and only one of them is the file.** A `lake env lean f.lean` invocation:

| phase | typical cost | what changes it |
|---|---|---|
| **build** Mathlib (produce the oleans) | absent if they exist; hours if they do not | `.lake/build/` present and current for the pinned toolchain; `lake exe cache get` |
| **load** Mathlib's oleans into the process | seconds to minutes, and it dominates | how much of the library the file's imports reach |
| **elaborate** the file itself | milliseconds | the file |

So "every compile rebuilds Mathlib" is two mistakes in one sentence: it is not a rebuild, it is a
reload; and it is not per-compile by design, it is per-**process**. Lean's incremental machinery
lives in a long-lived process (the language server); a one-shot `lean` invocation starts from the
oleans every time, because an elaboration environment is not serializable across processes. That
is a genuine design property, and it means the unit to economise on is the invocation.

**Cheapest first, and each one is independent:**

1. **Do not repeat an invocation whose inputs have not changed.** The engine caches compiles on
   (content, toolchain identity, Mathlib path, lake binary, timeout) and persists them in the
   run's `lean/.compile-cache.jsonl`, which is what makes a repair round cost what the round
   changed rather than what the run contains. Measured on a stub compiler over three passes of
   six files: 18 invocations without the persisted cache, 9 with it.
2. **Load less per invocation.** A narrow import (`import Mathlib.Foo.Bar`) loads a fraction of
   `import Mathlib`. This is free of semantic risk: an unreachable name is a loud compile error,
   never a weaker theorem. It is an authoring decision, so it is in the formalizer's brief.
3. **Do not pay for a question the language server can answer.** Drafting against the LSP costs
   seconds per question; the same question asked through `lake env lean` costs a full load. The
   battery is the *independent* instrument, not the drafting instrument.
4. **Batch, and bisect on failure.** Where several claims' files share an import block, one
   invocation can cover all of them -- but only if a failure can still be attributed to a claim.
   The policy is therefore: compile coarse, and on failure split the batch in half and recurse,
   which pays the coarse price when everything passes and the fine price only where the error is.
   Bisection needs each claim's declarations to be self-contained and name-isolated (per-claim
   namespaces), and the batch file then becomes a derived artifact that must be recorded like any
   other, since the per-claim file is the unit of evidence. Not implemented: recorded as an engine
   proposal in `issues/registry.jsonl` with the measurement above, for the weekly review to weigh.
5. **Admit parallelism under a joint budget.** Native threads, effective CPUs, private/shared
   memory, active services and existing jobs all matter; use `workflow/parallelism.md`. Old
   laptop RSS observations are historical, not per-worker private costs or modern caps.

**What is not a fix.** Deleting `.lake/build` to "clean" and rebuilding; running `lake build` before
each verification pass; or reaching for a smaller toolchain. The first two make the build cost
reappear, which is the expensive one.

**A `SKIP` is about availability.** With no toolchain the Lean channels report `SKIP` and the
unit run degrades to `PARTIAL`; this is not a mathematical refutation. Respect an intentional
no-install policy in current user scope/LOCAL.md. Where installation is already authorized,
repair that missing prerequisite under the shared resource/build lease; do not ask again.
Otherwise record the limit and continue independent ready work. Four different causes
produce it, with four different cures, and the SKIP text names all four because they have been
confused for each other in practice: nothing installed; installed but Mathlib not built
(`lake exe cache get`); installed and built but `AR_LAKE`/`AR_MATHLIB` unset and outside the
auto-search globs; or all of it present **and invisible to the process** -- a sandbox that does not
mount the home directory, or a different `HOME`. The last one is worth checking with `ls` from the
same process, because a toolchain that exists and cannot be seen looks exactly like a toolchain
that is not there.

**Outcome classes, and why they are not the same failure.** Every kernel verdict carries
`evidence.outcome`, because five different things can happen to a formal claim and they have five
different repairs:

| `outcome` | what it means | the repair | the verdict |
|---|---|---|---|
| `ok` | compiled, no `sorry`, no user axiom, statement pinned | -- | `PASS` |
| `sorry` | the proof is not closed | close the goal | `FAIL` |
| `errors` | the file does not compile | the mathematics, or the names | `FAIL` |
| `heartbeats` | elaboration was cut off at the budget | `ar triage --cause threshold`: smaller `simp` set, a `have`, fewer hypotheses | `FAIL` |
| `recursion` | the recursion bound was reached | the same, or a definition that unfolds too far | `FAIL` |
| `timeout` | the compile did not finish in wall-clock seconds | nothing yet: the bound is the machine's | **`SKIP`** |

The last row is the one that used to be missing: a compile that never finished raised out of the
channel, out of the battery and out of the CLI, so the most expensive case -- a proof that does not
finish -- was the one case that killed the run and recorded nothing. It is now a `SKIP` with the
measurement, exactly as an unfinished symbolic decision is, and for the same reason: an unfinished
computation is evidence of nothing.

**Two bounds, and they are not interchangeable.** `maxHeartbeats` measures *work*, so it is
machine-independent: passing 200000 heartbeats here and failing there is not possible, which is what
keeps a verification log reproducible. Wall-clock is the opposite -- the same file passes on a fast
machine and fails on a slow one -- so it is used only as a backstop for the case heartbeats cannot
catch. That case is real and it is worth naming: elaboration is semi-decidable (higher-order
unification over metavariables, Miller), so heartbeats do bound it; the kernel's definitional
equality is decidable (strong normalisation), so a *kernel* reduction cannot loop -- but its cost
can be non-elementary, and it spends no heartbeats while it runs. A term too large for the kernel is
therefore the one thing that reaches the wall-clock timeout, and it is why `maxHeartbeats 0` is
refused outright by `scan_source`: removing the bound does not widen a legitimate proof, it removes
the only thing that makes elaboration stop.

**Measure the tax, do not guess it.** `AR_LEAN_BASELINE=1` makes the engine compile a file
containing exactly the target's import lines and record the seconds as
`evidence.import_baseline_s`, next to the compile's own duration and the difference between them
(`evidence.elaboration_s`). It is off by default because it costs one extra invocation per import
set per run. Turn it on for one run when the question is "is my proof slow or is my import slow?",
and note that the answer is usually the import: a full `import Mathlib` baseline is tens of seconds
against milliseconds of elaboration, which is what makes the narrow-import rule in the formalizer's
brief worth more than any proof-level optimisation.
One caveat when measuring it by hand: the **first** invocation after a reboot also reads gigabytes
of oleans from disk, so a single measurement mixes I/O with load. Run it twice and take the second.

**`lake build` is not a check.** It compiles the project and everything downstream of anything that
changed, which is minutes to hours of work that says nothing about the claim in front of you. The
engine uses `lake env lean FILE`, one file, one verdict. Use `lake build` once when installing, and
never as a way to "make sure".

## Strategy ladder for unclosed Lean obligations

Ordered by cost. "Not in Mathlib" is never a terminal answer; step 4 is to write
the missing object from scratch.

Discover the formalizer's actual tools. Use the available Lean/LSP retrieval, diagnostics and
verification tools; the names below are examples, not a promise that every host exposes them.
If absent, use scoped local source/signature inspection and bounded Lean checks with equivalent
evidence, record the capability limit, and continue. A remembered lemma name is not retrieval.

1. **Retrieve the lemma.** `lean_loogle` (search by type shape), `lean_leansearch`
   (search by meaning), `lean_leanfinder` (semantic), `lean_local_search` (this
   project), then `lean_state_search` or `lean_hammer_premise` against the open
   goal itself. Confirm the exact name, namespace and signature with
   `lean_declaration_file` / `lean_hover_info` before writing it down.
2. **Read the goal, then try several tactics at once.** `lean_goal` after
   elaboration — the goal Lean shows is frequently not the goal you expected — and
   `lean_multi_attempt` with the obvious candidates (`rfl`, `simp`, `omega`,
   `norm_num`, `positivity`, `linarith`, `ring`, `aesop`, `exact?`) in a single
   call rather than one file edit each. `lean_diagnostic_messages` returns the
   errors and warnings at the exact position.
3. Split the goal into local `have` statements and close them one at a time.
4. **Write the missing definition or lemma from scratch.** Give a minimal
   `def` / `structure` / `instance`, then prove the lemmas needed. Definitions
   may not use `sorry`; lemmas may temporarily, but every one must be
   discharged before the claim counts.
5. **Confirm with `lean_verify`** that the theorem you *named* is the one that got
   proved, and that nothing leans on `sorry` or an unintended axiom. A bare
   `lake env lean` exit code does not answer this question — in Lean 4.35 a file
   full of `sorry` exits 0.
6. Still open: record the obligation precisely (goal state, the retrieval calls
   and strategies tried, why each failed), mark it OPEN, and downgrade the parent
   claim to `PARTIAL`.

## Forbidden moves

- silently leaving `sorry` in place;
- weakening the statement until it compiles;
- switching to a different, easier proposition;
- declaring success without a compile;
- editing the original statement instead of the Lean statement;
- relaxing a channel threshold to make a failing check pass;
- writing a lemma or instance name with no retrieval call or diagnostic behind it;
- re-deriving a tactic-and-context failure already recorded in the failed-strategy
  memory.


## Anti-fabrication summary

A number enters the deliverable only through `ar exec`. If a claim cites an
artifact with no provenance record, the structural channels SKIP, and a claim
with a declared script and fewer than two passing structural channels is
`open`, not `verified`. There is no path by which a typed-in number becomes a
verified claim.

## Why the symbolic domain must be declared

Moved here from `SKILL.md`. sympy cannot evaluate `Sum(binomial(n,k)**2,(k,0,n))`
unconditionally with an unsigned `n`: it returns a `Piecewise` whose fallback branch still
contains the sum, and escalating over that expression does not terminate. The same identity
decides in under 0.3s once `n` is declared nonnegative. That is why the domain is a required
declaration rather than something the engine infers -- an inference here would be a guess
about which theorem the claim is, and the guess would be made by the tool that is supposed
to be checking it.
