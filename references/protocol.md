# Protocol specification

## Phases

The loop advances through eight phases. `DONE` is terminal. A phase may be
re-entered at most `max_phase_attempts` times (default 3); further re-entries are
recorded in `run.json:blocked_reentries` and force the run toward a terminal
state.

| Phase | Purpose | Gate it sets |
|---|---|---|
| `SCOPE` | make the question precise, define what "solved" means | G0 |
| `LITERATURE` | establish prior art; decide novelty vs verification track | G1 |
| `HYPOTHESIS` | register falsifiable claims with verification plans | G2 |
| `EXECUTE` | produce scripts and Lean sources through the provenance layer | G3 |
| `VERIFY` | run the battery; repair or record obligations | G4 |
| `REVIEW` | counterexample search, fidelity audit, list surviving gaps | G5 |
| `PAPER` | render the deliverable | G6 |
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
    ar decision --run DIR --question Q --assumption A --risk R

`ar phase` advances and `ar gate` marks the gate the phase was meant to close:
SCOPE/G0, LITERATURE/G1, HYPOTHESIS/G2, EXECUTE/G3, VERIFY/G4 (set by the battery
itself), REVIEW/G5, PAPER/G6. A gate that is never set stays false, and
`decide_terminal` requires all of them, so an unmarked run cannot reach `SOLVED`.

`--ok true` needs three things and refuses (exit 2) without any of them: the
evidence (`--evidence`, naming the file or claim that closes the gate), a recorded
literature pass for that phase (`ar lit`), and a recorded dispatch for every role
`ar dispatch` plans for that phase (`ar dispatch --record`; an explicit `--result
inline` counts). `VERIFY`/G4 is exempt from the last two: it is the battery, a
program, and it dispatches nobody. See `references/dispatch.md` §11-12.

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
```

`SOLVED` requires G0..G6 all true. Any unmet gate forces `PARTIAL` at best.

## Claim schema

```jsonc
{
  "id": "C1",
  "kind": "identity",              // identity | numeric | formal | conjecture | context
  "latex": "\\sum_{k=0}^{n}\\binom{n}{k}^{2}=\\binom{2n}{n}",
  "comment": "free-text rationale shown in the deliverable",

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

## Strategy ladder for unclosed Lean obligations

Ordered by cost. "Not in Mathlib" is never a terminal answer; step 4 is to write
the missing object from scratch.

The formalizer holds the `mcp__lean-lsp__*` tools and is required to use them. The
ladder below is the order in which to spend them; it is not a list of shell
workarounds, and a lemma name recalled from training data is not a retrieval.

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
