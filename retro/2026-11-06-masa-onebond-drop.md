# Retrospective: run 2026-11-06-masa-onebond-drop

- run closed: 2026-09-23T20:5x (see RECORD.md)
- terminal state: **SOLVED** — 3/3 claims verified at `kernel` scope
- written by: the run's own agent (engine run, fifth wave, PLAN-runs47plus.md §3 R49)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, `lean/round1/C1.lean`,
  `artifacts/out/ONEBONDK.json`, `artifacts/provenance.jsonl`, the deliverable

## 1. What the run established

The drop `eq:drop` of `op:RH` is **kernel** on R47's certified symmetric one-bond slice, along
the diagonal one-variable family, with the explicit modulus
`c* = 25α²/32 + 625αβ/384 − 25β²/32`: the excess of the ratio `ρ(t) = (R(3/4) − R(t))/D(t)`
over `c*` is exactly `(4β − 3α)(4α + 3β)(3t − 4)²/(384(1 + t²))`, nonnegative under the slice's
tilt condition `3α < 4β` and vanishing only at the complementary axis `t = 4/3` (C1); the
modulus is positive exactly below the failure boundary `12β² − 25αβ − 12α² < 0` (C2); and that
boundary is the locus `c* = 0`, equivalent to `300α² + 625αβ − 300β² = 0`, with the coupling
datum making `t* = 3/4` a root of the reduced critical polynomial (C3). Three declarations, 120
lines, `import Mathlib` alone, **0 errors, 0 warnings**, verified on the first battery run; a
run-level exact-rational channel (`Q` and `Q(√1201)`) whose seven teeth all fire, including the
raised-modulus identity tooth and the field-tuple failure. This is the thrust's kernel leg: the
drop is now kernel at a **tilted** maximiser on a family strictly larger than `K = 1`.

**Would the claims answer the criterion as written before they existed?** Yes, and the frozen
projection never moved: the anchor stamp is `63a15e95d3b18ce0`, written at SCOPE before any claim
existed, demanding three kernel declarations in a fresh `import Mathlib` file plus an
exact-rational channel with teeth. The criterion named "the diagonal one-variable family and the
exact axis pool" and "the failure boundary and the field tuple's failure written into the
statements"; the file's three statements carry the domain, the modulus formula, the boundary and
the equality case, and the field tuple's failure is in every claim's `gaps` and in the header.
`ar dispatch --check` reports `criteria unchanged since the freeze`.

## 2. Where the workflow cost time

- **SCOPE → HYPOTHESIS**: no cost. Anchor, three review artefacts, three claims and the freeze
  in one pass.
- **EXECUTE**: no cost. The Lean file compiled 0 errors / 0 warnings on the first attempt
  (3.8 s); the numeric channel passed on its first run (0.25 s); the local weak probe, run before
  the freeze, reported no weak tactic closing any of the three names.
- **VERIFY**: **no cost** — the one place the wave's other Lean run paid. The first battery run
  came back `verified=3 failed=0 open=0`, i.e. 3/3 at `kernel` scope on the first pass, because
  `roundtrip.informal` was written as a **real per-claim back-translation** carrying every
  numeral of the prose (the pitfall that cost R50 a full re-verify, `references/pitfalls.md` §26,
  and that is ISSUE-5 of `2026-11-07-masa-varfield-cube`). The frozen criteria were never
  re-frozen and no gate was closed twice.
- **No sub-agent was spawned** (all eight roles recorded `inline`, honestly).
- One real friction, not a phase cost: the `unusedVariables` linter fires on unused *explicit*
  hypotheses, so C2's domain hypotheses had to be consumed in the proof (`have h1 : 0 < 4b − 3a
  := by linarith`, `have h2 : ...`) to keep the file at 0 warnings without `_`-renaming them.

## 3. What the run got wrong

- **Nothing that produced a false verdict.** The run has no failed claim, no repair round and no
  tripped channel. Its five ISSUEs are boundaries, and each carries the false verdict it would
  have produced if left implicit:
  - ISSUE-1: the reduction `Φ_V/2^n = F` is cited and the general one-bond family is **false** as
    a drop statement (R48's n = 3 witness) — *false verdict*: the claims read as statements about
    `Φ_V` and about the general family;
  - ISSUE-2: the off-diagonal pairs are R47's finite pool and `p` is a superset — *false verdict*:
    the drop reads as kernel at every maximiser and the failure locus as exactly `p = 0`;
  - ISSUE-3: the field tuple is a negative control and the tangential modulus is distinct —
    *false verdict*: the field tuple reads as carrying the drop and `c*_tan` as the value of the
    drop;
  - ISSUE-4: C2's domain hypotheses are not consumed by the positivity — *false verdict*: the
    positivity reads as a consequence of the domain alone (false at `α = 1, β = 3`);
  - ISSUE-5 (`workflow`): the engine's fidelity probe replicates only the **last** declaration, so
    C2 and C3 were probed only by this run's local `weak_probe.py` — *false verdict*: C2 or C3
    verified at kernel scope on a probe that never touched them.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| ISSUE-1 cited trace factorisation + false general family | question | no (cited boundary; R48 owns the refutation) |
| ISSUE-2 finite pool / `p` superset | question | no (stated in the claims and the channel) |
| ISSUE-3 field tuple negative control / tangential modulus | question | no (stated in the gaps and the teeth) |
| ISSUE-4 unused domain hypotheses of C2 | question | no (stated in C2's gaps; the tooth fires) |
| ISSUE-5 fidelity probe replicates the last declaration only | workflow | no (engine change; local probe covers this run) |

## 5. Would the amendment have been right *before* this run?

- **A per-claim `roundtrip.informal` in the shared `mkclaims.py` template**: yes — R50 proved it
  and this run is its first beneficiary; it is fitted to no result.
- **A fidelity probe per registered declaration**: yes, and it is exactly what this run's local
  `scripts/weak_probe.py` already is; the engine's version is the generalisation of an existing
  script, not a change fitted to this run.
- **A kernel statement of the *failure* of the drop on the general one-bond family**: yes, but it
  is new mathematics (R48's witness kernelised), not a workflow change; it stays in the ledger.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| — | no engine or workflow file was changed by this run; the five ISSUEs sit in the registry | — |

## Deliberately not landed

| finding | why not |
|---|---|
| ISSUE-5 engine change to `roundtrip.py` | an agent may not edit `$WS/scripts/arlib/**`; the finding is in `issues/registry.jsonl` with `--layer workflow` |
| ISSUE-1 kernelisation of R48's witness as a *failure* statement | new mathematics, not this run's scope; R48 owns the witness |

## For the weekly job

Cluster ISSUE-1..ISSUE-4 (`question`, all four) as "the boundaries of the one-bond kernel leg" —
one family, one slice, one boundary; and ISSUE-5 (`workflow`) with
`2026-11-07-masa-varfield-cube`'s ISSUE-5 (same root: the shared `mkclaims.py` template and the
engine's single-declaration fidelity probe), which has to land in `roundtrip.py` and in the
template, not in a run.