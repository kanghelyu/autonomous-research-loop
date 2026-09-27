# Q.md — the criterion, frozen before any claim

**Unit**: `dream-rsi-replay`. **Frozen by**: the lead, 2026-09-27T14:5x, before dispatch.
**Records**: this directory (`runs/2026-09-27-dream-rsi-replay/`) — ARL's own single records shape
(`RECORD.md`/`ISSUES.md`/`OUTPUTS.md` from `scripts/ledger.py`, plus the unit's `Q.md`/`R.md`/`A.md`/
`STATE`). No second records folder is created.

## 0. What is being ported, and its source

`Dream-RSI: Recursive Self-Improvement through Evolving Worlds` (Zheng et al., arXiv:2609.14858,
14 Sep 2026; code `github.com/zhengkid/Dream-RSI`) — **verified to exist** by the lead before this
freeze. Its mechanism, as the paper states it:

1. a finished discovery run leaves a **tree**: root = initial workspace, each non-root node = one attempt
   plus its **recorded** outcome (artifact, diagnostics, score `s_ν`);
2. a **policy** observes the tree and selects a batch of nodes from the extensible set `{root} ∪ leaves`,
   up to `W` in parallel, and decides when to stop;
3. **replay**: a candidate policy is walked over a recorded tree, and on selecting a node it returns the
   **recorded** children and outcomes — no regeneration, no re-evaluation, zero execution cost;
4. objective `V_im = max_ν s_ν − β₁·N_im + β₂·(N_im / max{1, k_im,★})` — best quality minus an attempt
   penalty plus a mean-parallelism bonus;
5. selection: the highest mean replay score over the candidate versions, with **the incumbent always in
   the candidate set**, so the selected policy is no worse **on the pool** (`V*_m ≥ V_0`);
6. a policy-development step reads the replay traces and rewrites the policy code.
7. Its measured negative result: feeding history back as **directional guidance** into the prompt scored
   **worse** than not guiding, under equal budget.

**The premise is already true in this engine, measured.** Every engine run directory records attempts and
outcomes: `artifacts/provenance.jsonl` (`argv, exit, stdout_sha, out_sha, out_fresh, duration_s, probe,
ephemeral`), `dispatch.jsonl` (`role, agent, result, note, phase, ts`), `claims.jsonl`
(`id, kind, statement, status, channels, channel_evidence, gaps, scope`). Counted over the corpus by the
lead: **382 run directories, 372 with all three non-empty, 1753 provenance rows, 3173 dispatch rows,
1468 claim rows, and `review/rounds.jsonl` non-empty in 0 of 382.** So the history exists and the
*round/batch* dimension does not.

## 1. S1–S4 — the substance test, written with the criterion and frozen with it

- **S1 · non-trivial.** The port must change a *decision the engine makes*, not add a report. The
  decision is: which of the engine's outstanding obligations to execute next, how many at once, and when
  to stop. A tool that only summarises past runs would fail S1.
- **S2 · depth.** The mechanism is carried as **executable code plus its own tests**, and, where the
  engine already has a natural home, as a subcommand of `ar` — not as prose in a reference file.
- **S3 · completeness, with the quantifiers explicit.** Every clause below states the **class** it
  quantifies over: the corpus of engine runs under `arl-linux-bundle/workspace-*/ar-run-*` as it stands at
  the moment of measurement; the β grid as declared and printed; the reference policies as named. A clause
  that is only satisfiable on a fixture is not satisfied.
- **S4 · consequence.** Named: after this lands, a change to how the engine allocates exploration can be
  scored on recorded history **before** it is adopted, and the adoption is refused when the recorded
  history says it is worse. **Not** established, and to be said in those words in the deliverable: that any
  policy is better in general; that a policy is better on regions the recorded pool cannot see; that the
  engine's verdicts change.

## 2. K1–K11 — the criterion (a conjunctive list; every clause must be discharged, and a subset does not
carry it)

- **K1 · the tree, from real history.** `scripts/arlib/tree.py` reconstructs a tree for a run directory
  from the three recorded sources, and the reconstruction must be measured over the **whole corpus**:
  **≥ 370 of the 382** run directories must yield a non-empty tree, and the ones that do not must be
  **named as a member set**, never skipped silently. Nodes carry
  `id, parent, kind, ref, phase, ts, passed, failed, skipped, declared, score`.
  **The parent rule is declared, printed, and bounded**: chain by `ts`; a `claim` node's parent is the
  last `exec` node whose `artifact` matches; an `exec` node's parent is the last `dispatch` node preceding
  it; a `dispatch` node's parent is the previous `dispatch` node or the root. Ties are broken by file
  order and **counted**; the count of nodes with no deterministic parent is printed.
- **K2 · the same tree, recorded live.** `record_tree()` writes `tree.jsonl` for a run, demonstrated on a
  fresh `ar init` plus one `ar exec`, with the file's sha256 printed, and `WORKFLOW.md`'s run-layout block
  given the one row that declares it. The recorded and the reconstructed tree of the **same** run must
  agree on their node-id **member set**, or the difference must be printed.
- **K3 · the score, pinned and not gameable by shrinking.** A claim node's `score` is its number of
  channels with `status == "PASS"`, over the **eleven** named channels
  (`counterexample_search, determinism, hardcode_scan, independent_recompute, lean_kernel,
  lean_obligations, lean_statement_fidelity, limits_special_cases, probe_sensitivity, prose_vs_scope,
  symbolic_identity`), and it is **not** allowed to count `SKIP` as discharged. Each node additionally
  carries `passed / failed / skipped / declared`, where `declared` counts `PASS` and `FAIL` together.
  **The fraction `passed/declared` is reported beside the score and may not be used for ranking.**
  *Why*: ranking by the fraction makes a claim that declares one channel and passes it (`1/1 = 1.0`)
  outrank a claim that passes four of five (`4/5 = 0.8`), so a policy-improvement loop would be rewarded
  for **declaring less**. The tooth is K9's.
- **K4 · the objective and its volume term.** `V = best − β₁·N + β₂·N/max(1, k̄)` implemented as stated.
  The coefficient of the volume term is `β₂ − β₁/k̄`, and the implementation must **print that
  coefficient** for the swept grid, together with the crossover at which the objective starts preferring
  more attempts at equal `best`.
- **K5 · replay is prefix-only.** A policy sees only the nodes revealed so far; selecting a node id that
  was never recorded is **ignored, not fetched**. Demonstrated by a tooth: a policy that additionally names
  an unrecorded id must score **exactly** the same `V`, with both values and both node sets printed.
- **K6 · why `k̄` is derived, disclosed.** `review/rounds.jsonl` is non-empty in **0 of 382** runs, so the
  batch structure is **derived**, not recorded: a round is the maximal group of nodes sharing a `phase`
  value in `ts` order. The derivation must be printed as a rule, its ambiguity count reported, and the
  deliverable must say that the round/batch dimension is reconstructed rather than recorded. A `SKIP` in
  the source data is not a pass and must be reported as a `SKIP` in words.
- **K7 · selection, with the incumbent protected.** `compare` evaluates the candidate set **including the
  incumbent**, adopts on *no worse* mean replay score, and refuses a strictly worse challenger.
  Demonstrated on the **real pool** with both mean scores printed.
- **K8 · the boundary is printed, not only documented.** Whenever a comparison is reported, the tool
  prints one line naming the pool bias: the pool contains only outcomes the incumbent's trajectories
  reached, so a challenger is never credited for a branch the incumbent never visited, and *no worse on
  the recorded pool* is **not** *no worse in the future*. Tooth: a challenger that would have visited an
  unrecorded branch must be scored **identically** to one that would not.
- **K9 · teeth, each with its non-firing sibling, at both `maxErrors`-style caps where Lean is involved
  (not involved here) — so: each tooth must be shown to FAIL on the weakened input and to be QUIET on the
  true one.** At minimum: the thin-declaration tooth (K3), the prefix-only tooth (K5), the volume-crossover
  tooth (K4), the refused-challenger tooth (K7), the boundary-branch tooth (K8), and the
  acceptance-gate tooth (K10).
- **K10 · the policy-improvement path is landed but gated.** A proposal may be produced from the replay
  traces, but **adoption requires (a) no-worse on the recorded pool and (b) a ratification record**; a
  proposal may never write the contract directly. Tooth: an attempted adoption without ratification is
  **refused** with a non-zero status, and the refusal is printed. *Why gated*: the paper's own loop lets a
  machine rewrite the code that decides how it explores; here the engine's rules are a contract with a
  human, so the machine proposes and the ratification is recorded.
- **K11 · the gate is green, and the two reds are resolved without fitting the criterion to the result.**
  `RELEASING.md` §3, every item green except the declared `--fixture solved` `SKIP` (needs Mathlib) which
  must be **said in words and not counted as a pass**. As measured by the lead at the freeze: `check_docs.py`
  fails three budgets (SKILL.md 176 > 130 lines; description 2226 > 1700 chars; WORKFLOW.md 831 > 820) and
  `check_guards.py` fails one stale case (`'workflow/ledgers.md' not found in SKILL.md`). Resolution rules:
  the guard's stale case is **repaired at its cause** (restore the reference the guard needs, or retire the
  guard's case with the reason recorded) — never by deleting the guard; and each budget is resolved by
  **moving content** into `references/` or `workflow/`, where the checker itself says rationale belongs,
  **with the moved lines accounted for and nothing deleted**. Raising a budget is permitted only with an
  in-file comment naming the date and the reason, in the form the file's own history uses; silently
  trimming prose, or raising a budget in the same edit that first fails it, is not.

## 3. Boundaries — what this unit does **not** answer

- It does not reproduce the paper's empirical claims, and it must not present the engine's numbers as
  comparable to theirs: the pool here is **372 trees of ≤ 31 nodes** against their hundreds of thousands of
  propose-evaluate cycles. Any statement about policy superiority at this scale is out of scope; the unit
  delivers the **instrument**, and says so.
- It does not change any engine verdict, any channel's semantics, or any gate.
- It does not touch `papers/**`, or the masa-selection campaign.
- It does not port the paper's policy-development **agent** as an autonomous actor (K10).
- It does not claim that the direction `V` prefers is the direction that finds more: see K8.

## 4. Predictions, to be resolved by the lead's own commands **after** this file is hashed

- **P1** — the corpus yields **≥ 370** non-empty trees and **≥ 6000** nodes in total (the three sources
  summed to 6394 raw rows at the freeze).
- **P2** — on the real pool there exists at least one policy pair whose `V` **ranking reverses** as `β₂`
  crosses the `β₁/k̄` boundary, i.e. the sweep finds a crossover on real data, not only on a fixture.
- **P3** — at least one run's best-scoring claim is a **thin declaration** (`declared ≤ 2`), i.e. the K3
  tooth's hazard exists in the real corpus.
- **P4** — the two gate reds are resolvable **without raising any budget**, i.e. by content movement alone.

Each prediction is printed with the command that resolves it and whether it held; a prediction that fails
is recorded as failed, not re-worded.

## 5. What would refute the criterion itself

A clause whose ledger cannot be discharged because the class it quantifies over is empty (K1 if no run
directory had records — measured false at the freeze); a clause that is satisfiable by a vacuous
quantifier; or a clause that contradicts the engine's own contract. Any of these is a criterion defect and
must be reported with the false verdict it would produce, not silently repaired.
