# DISPATCH.md — self-contained brief for both members of unit `dream-rsi-replay`

You cannot see the lead's conversation. Everything you need is here or in the files it names.
**Read `runs/2026-09-27-dream-rsi-replay/Q.md` first (frozen, sha16 `107e4a083f699b0a`) — its §2 spelling
of K1–K11 governs.** Do not edit `Q.md` or `STATE`.

## 0. The task in one line

Port **Dream-RSI's replay-simulator loop** into the engine: a recorded discovery tree, a prefix-only
replay evaluator, the `V` objective, and an incumbent-protected selection rule — as **code with tests**,
plus the documentation and a green gate. Not a report about the idea.

## 1. Where everything is

    ARL workspace   /home/kanghelyu/TRAE/arl-linux-bundle/ARL      (== ~/ARL, a symlink)
    remote          https://github.com/kanghelyu/autonomous-research-loop.git
    HEAD at freeze  e9ab974, git status CLEAN
    engine runs     /home/kanghelyu/TRAE/arl-linux-bundle/workspace-*/ar-run-*     (382 of them)
    unit records    ARL/runs/2026-09-27-dream-rsi-replay/          (Q.md, STATE, RECORD/ISSUES/OUTPUTS.md)
    tests           ARL/scripts/tests/*.py        run with /usr/bin/python3
    docs budgets    ARL/scripts/check_docs.py     (see K11)
    paper           Dream-RSI, arXiv:2609.14858, Zheng et al., 14 Sep 2026; code github.com/zhengkid/Dream-RSI

**Invoke the engine through the bundle launcher**, which resolves `ARL_WORKSPACE`, `AR_LAKE`,
`AR_MATHLIB`, `AR_PYTHON` and probes for `sympy`:

    sh /home/kanghelyu/TRAE/arl-linux-bundle/ar-linux <subcommand> ...

Calling `sh scripts/ar` directly skips that and will warn that sympy is missing (it picks the workbuddy
3.13.12 on PATH, which has no sympy; `/usr/bin/python3` has 1.14.0). That warning is an invocation
artefact, not an engine defect.

**Do not touch**: `papers/**`; the other clone `/home/kanghelyu/下载/ar-linux-bundle/ARL` (branch
`archive-obsidian`, a different lineage); `LOCAL.md` (machine-local, gitignored); any closed run.
**Never `rm`** — `gio trash` only, and note that `gio trash` refuses `/tmp` (ARL's own ISSUE-5); use a
scratch directory under `$HOME` or inside the workspace if you need one.
**Do not commit.** Leave the tree dirty; the lead holds the commit right and will commit after
adjudication. Report paths and shas; the lead prints them itself.

## 2. The premise, already measured by the lead — do not re-derive, verify if you doubt it

Over `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-*/ar-run-*`:

| measured | value |
|---|---|
| run directories | **382** |
| with `artifacts/provenance.jsonl` non-empty | **372** |
| with `dispatch.jsonl` non-empty | **376** |
| with `claims.jsonl` non-empty | **375** |
| with all three non-empty | **372** |
| completely empty | **6** |
| `review/rounds.jsonl` non-empty | **0** |
| total rows | provenance **1753**, dispatch **3173**, claims **1468** |

Record fields (member sets, read from the files yourself):

    provenance.jsonl   artifact, script, script_sha, argv, probe, exit, stdout_sha, stdout_tail,
                       stderr_tail, out, out_sha, out_fresh, duration_s, ts, ephemeral
    dispatch.jsonl     role, agent, result, note, phase, ts
    claims.jsonl       id, kind, thm, statement, latex, comment, script, artifact, gaps, sympy, params,
                       columns, counterexample_search, status, channels, channel_evidence, scope
    channels           an object keyed by the ELEVEN channel names, each
                       {"status": "PASS"|"SKIP"|"FAIL", "why": "..."} — status counts in the corpus are
                       dominated by PASS and SKIP, e.g. prose_vs_scope PASS 217, limits_special_cases
                       SKIP 212, lean_* SKIP 153 each.
    claim status       verified 303, failed 2, open 13 (318 claims over 375 runs)

The engine's phase machine, for the "policy" mapping: `PHASES = ["SCOPE","LITERATURE","HYPOTHESIS",
"EXECUTE","VERIFY","REVIEW","PAPER","DONE"]` (`scripts/arlib/driver.py:24`).

## 3. The mapping the port owes (and the parts that do not fit)

| Dream-RSI | here |
|---|---|
| discovery tree | a run's decision tree: `dispatch` rows = decision nodes, `provenance` rows = attempt nodes, `claims` rows = verdict nodes |
| `s_ν`, the recorded node score | a claim's **number of channels with status PASS** (K3 pins this and forbids ranking by the fraction) |
| policy: observe tree → select batch from `{root} ∪ leaves`, ≤ `W`, decide stop | the work-allocation decision: which outstanding obligations to execute next, how many at once, when to stop |
| `V = max s − β₁N + β₂·N/max(1,k̄)` | as stated; print the volume coefficient `β₂ − β₁/k̄` and the crossover |
| rounds / batch size `k` | **not recorded** (0/382) — derived from `phase` runs in `ts` order, disclosed as derived (K6) |
| policy improvement by an LLM | a **proposal** path, gated by replay-no-worse **and** a ratification record (K10) |
| their empirical results | **out of scope**: 372 trees of ≤ 31 nodes here vs their hundreds of thousands of cycles. Say so; do not compare the numbers |

## 4. Evidence discipline (each of these has been paid for in this campaign)

- Every number in your report is printed by a command **at the moment you write it**; never recalled,
  never estimated, never carried over from another section.
- A classification prints its **member set**, not only its size.
- **Never re-use the same enumerator on both sides of a coverage check.** A check may print `OK` only if
  `scan == independent route == the tool's own printed lines` agree. Four separate instruments in this
  campaign silently dropped an element from a count.
- Any decision that turns on a number uses **exact arithmetic** (`fractions.Fraction`); no `float`, no
  tolerance, no `N()`/`evalf` in a verdict. If a search over a continuous space is needed, calibrate the
  instrument on an input whose answer is known independently, and print the calibration.
- `SKIP` is not a pass. Report a `SKIP` in words, with what was skipped.
- Report your own instrument errors, including ones you caught before filing. Retract any finding a later
  check kills.

## 5. What the lead will check itself (so you know what to leave printable)

The lead recomputes independently, in its own directory, at least: the corpus counts of §2; the node
count and node-id **member set** of the tree it builds for two named runs; the `β₂ − β₁/k̄` crossover
arithmetic on a hand-checkable pair; and the gate after your landing. Leave every command line and its raw
transcript reachable.

## 6. Producer (`lwp-producer`) — you own

`scripts/arlib/tree.py`, `scripts/arlib/replay.py`, `scripts/replay.py`, `scripts/tests/test_replay.py`
(+ any test you need), `references/replay.md`, edits to `workflow/retrospective.md` and the one
`WORKFLOW.md` run-layout row, the K11 gate resolution, and **`R.md`** in the unit directory with one line
per clause and the tier **in words**.

Build order that keeps you honest: (1) the reconstruction from real history and its corpus measurement;
(2) the live `record_tree()`; (3) the score and its node fields; (4) the replay evaluator, prefix-only;
(5) `V` and the crossover; (6) `compare` with the incumbent protected; (7) the printed boundary line;
(8) the gated proposal path; (9) the teeth; (10) the docs and the gate.

**Say plainly what you did not establish.** In particular: that no policy is shown better in general, and
that the pool cannot reward reaching a region the incumbent never reached.

## 7. Attacker (`lwp-attacker`) — you own `A.md` and your own scratch directory

You do **not** wait for the producer. Attack the space, with your own instruments, not by re-running its
script. Targets, each with the false verdict of the reading you reject:

1. **The crossover algebra, by hand.** Two policies equal in `best`, differing in `N` and `k̄`. Derive
   from `V = best − β₁N + β₂·N/max(1,k̄)` the exact condition on `(β₁, β₂, k̄)` under which the objective
   prefers the larger `N`, and check the implementation's printed coefficient against it on at least three
   points where the sign flips. If the implementation's stated crossover is wrong, that is a defect with a
   named false verdict: *"the sweep's optimum is a declaration of the objective's bias"*.
2. **Prefix-only, adversarially.** Build a policy that names a node id that was never recorded, one that
   names a *recorded* id out of order, and one that names the incumbent's node but with a fabricated
   outcome. Decide whether the evaluator can be made to credit a branch that was never taken.
3. **Reconstruction fidelity, at the set level.** For at least three runs, assert your own node-id set
   equals the union of the three sources' member sets, and that no row is dropped. Watch the known trap:
   a count is a lossy digest — if your node count equals the producer's by coincidence while the sets
   differ, report the difference, not the agreement.
4. **The thin-declaration hazard (K3).** Exhibit a real claim pair from the corpus where ranking by
   `passed/declared` reverses the ranking by `passed`. If the implementation ranks by the fraction
   anywhere that a policy decision depends on, that is a defect: a loop rewarded for **declaring less**.
5. **The pool-bias line (K8).** Is it printed on every comparison, or only in the docs? Try to produce a
   comparison that omits it.
6. **The gate resolution (K11).** Did the two reds get resolved by **moving** content, as the criterion
   demands, or by deleting prose or raising a budget after failing it? Diff the moved ranges: the lines
   that left `WORKFLOW.md` and `SKILL.md` must appear in `references/` or `workflow/`, accounted for.
   A silent trim or a same-edit budget raise is a defect with the false verdict *"budget held"*.
7. **The scope boundary.** Does anything in the landed material present the engine's pool numbers as
   comparable to the paper's? Does the proposal path (K10) let a machine write the contract without a
   ratification record? Try to adopt a proposal without one.
8. **`ledger.py check` and `check_guards.py`.** A new run record, a new script, a new reference file —
   each can break a contract that the gate checks. Show which.

## 8. Reporting

`SendMessage` to `team-lead` (not the whole file): path · tier **in words** · one line per clause K1–K11 ·
the most lethal thing you found · any criterion defect with the false verdict it would produce · the
artefact shas · your own instrument errors. A `PARTIAL` reported as done is the only real failure.
