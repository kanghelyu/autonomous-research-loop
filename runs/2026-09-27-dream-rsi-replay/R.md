# R.md — the port of Dream-RSI's replay-simulator loop, applied to the criterion `Q.md`

**Unit** `dream-rsi-replay`. **Criterion** `Q.md` sha16 `107e4a083f699b0a`, and the
third freeze `Q3.md` sha16 `5ef8eb8623e82c50` (**the terminal is recorded against
`Q3.md`**; the delta from `Q.md` is summarised in the revision note below).
**Producer** `lwp-producer`. **Attacker** `lwp-attacker` (independent; not consulted).
**Artefacts** all under `/home/kanghelyu/TRAE/arl-linux-bundle/ARL`, tree left dirty on purpose
(the lead holds the commit right).

> **Revision note.** The lead adjudicated the first filing `PARTIAL` on two `Q3`-added
> conjuncts the code did not carry: K7's collision-free claim keys, and K3's
> `unscored` field plus the all-unscored-run pool rule. This revision lands both
> (§2.4 for K3, §2.8 for K7), adds the teeth they need (K3', K3'', and a key tooth;
> §4), and corrects one sentence in `references/replay.md` §2 that asserted a build
> independence that does not exist (§2.3). The pool rule is then applied as the lead's
> later ruling requires: **one** predicate — a run with no scored claim (all-unscored
> **or** claim-less) is excluded, so 10 runs are out and the pool is 372 of 382 (§2.4).
> Finally, the criterion in force is `Q3.md` + `ERRATUM-Q3.md` + `ERRATUM-Q3-BOUNDARY.md`:
> `Q3.md` §3's node bound ("≤ 31 nodes") was an attempt count in a node sentence, and
> is read as corrected to **≤ 43 (seven over 31)**; the same fix is made here and in
> `references/replay.md` (§7.13). Everything the lead verified and accepted is unchanged
> and re-verified, not re-argued.

---

## 1. What was shown, stated before it was applied to anything

The criterion's objects, fixed before any object was touched:

- **the class**: every engine run directory under
  `<bundle>/workspace-*/ar-run-*` *as it stands at the moment of measurement*. Written as a glob
  in `arlib/tree.py:corpus_dirs` so the member set is reproducible, not asserted.
- **the objects**: (a) one *tree* per run in that class; (b) one *policy* per named reference
  policy in `arlib/replay.REFERENCE_POLICIES`; (c) one *pair* of trees per comparison; (d) one
  *proposal/ratification pair* per adoption attempt.
- **the existence condition for each object**, written here before the verdict:

| object | existence condition | verdict rule |
|---|---|---|
| tree of a run | the three logs (`dispatch.jsonl`, `artifacts/provenance.jsonl`, `claims.jsonl`) contain ≥ 1 row in total | node set = {root} ∪ one node per row; parent by the declared rule |
| a claim node's score | `channels` names ≥ 1 of the eleven | score = #{status == `PASS`}; `SKIP`/`WAIVED`/absent contribute 0 |
| a claim's scoring status | `declared = PASS+FAIL` | `declared == 0` ⇒ `unscored`; excluded from `best`; named in words if reached |
| a run's pool membership | the run has ≥ 1 claim that is not `unscored` | else the run is **excluded from the pool**, named as a member set and counted |
| a replay walk | the policy sees only revealed nodes and may select only from `{root} ∪ leaves(revealed)` | a selected id outside that set is **ignored, not fetched** |
| `V` | `best`, `N`, `k̄` all defined from the revealed set | `V = best − b1·N + b2·N/max(1,k̄)`, `Fraction` only |
| an adoption | a proposal **and** a ratification **and** no-worse-on-pool | absent (a) or (b) ⇒ refusal with non-zero status |

The criterion's own §5 forbids a clause satisfied only on a fixture (S3). Every clause below is
therefore discharged on the declared class, and where a fixture is used it is the fixture the
clause itself names.

---

## 2. Per-object verdict

### 2.1 The class (K1, K6; P1)

Command: `python3 scripts/replay.py corpus` (raw output in §3).

| quantity | measured | command |
|---|---|---|
| run directories in the class | **382** | `python3 scripts/replay.py corpus` |
| directories yielding a **non-empty** tree | **376** (criterion demands ≥ 370) | same |
| directories yielding an **empty** tree | **6**, named below | same |
| total nodes over the class | **6776** | same |
| raw rows in the three logs | dispatch 3173, provenance 1753, claims 1468, **sum 6394** | source-row script in §3 |

**The empty set, named (member set, not a count)** — `python3 scripts/replay.py corpus`:

```
ar-run-masa-cubic-half-field-canonical
ar-run-masa-formal-pilot-small-inequalities
ar-run-masa-gap-algebra
ar-run-masa-onebond-all-axes
ar-run-masa-per-site-domination
ar-run-masa-twosite-general-coupling
```

**Independent coverage route.** The empty set above is not trusted on one enumerator. A second
route counts raw rows per directory directly from the filesystem and builds the empty/non-empty
partition from that: 6 vs 376, and the **sets are equal** (`set(route A) == set(route B)` printed
`True`; both non-empty member sets equal as well). Command in §3.

Node count is *not* a digest of the row count: 6776 = 6394 rows + 382 roots, i.e. exactly one root
node per directory, so nothing was dropped and nothing was invented.

**Verdict: K1 tree — OBJECT EXISTS for 376 of 382; the 6 without one are named above; the class is
not empty, so the clause is not vacuously satisfied.**

### 2.2 The per-run tree, one worked run (K1)

Named run: `workspace-6ab0d4b1a90d7a89d0792494/ar-run-k1-multisite`.

Command: `python3 -c "from arlib import tree as T; …"` (§3).

| field | value |
|---|---|
| nodes | **19** — root 1, dispatch 12, exec 3, claim 3 |
| source rows | dispatch 12, exec 3, claim 3 (12+3+3+1 root = 19) |
| `ts` tie groups / tied nodes | **1 / 4** (counted, per the rule) |
| nodes with no deterministic parent | **3** — exactly the set `['c0000:C1','c0001:C2','c0002:C3']` (those claims cite no `artifact`, so no exec matches) |
| parent rule (printed) | `chain by ts (ties broken by file order dispatch<exec<claim, counted); claim parent = last exec whose artifact matches; exec parent = last dispatch preceding it; dispatch parent = previous dispatch or root` |

The rule is declared in `arlib/tree.py`'s module docstring, **printed** by
`ar replay tree --run DIR`, and **bounded**: its two escape counters (tied nodes, nodes with no
deterministic parent) are both printed, so a reader sees where the rule did not decide.

**Verdict: OBJECT EXISTS; the rule decided 16 of 19 parents, and the 3 it did not are named.**

### 2.3 The recorded tree, live (K2)

Demonstrated on a fresh `ar init` plus one `ar dispatch --record` plus one `ar exec`
(the criterion names `init` + `exec`; the dispatch row is included because it is the second
recorder the port wires):

| step | command | effect on `tree.jsonl` |
|---|---|---|
| `ar init` | `sh <bundle>/ar-linux init --run $HOME/arl-scratch-producer/demo3 --question "…"` | writes the root node `r0` |
| `ar dispatch --record` | `sh <bundle>/ar-linux dispatch --run … --record --role arl-scoper --agent inline` | appends `d0000` |
| `ar exec` | `sh <bundle>/ar-linux exec --run … --script … --artifact D1` | appends `x0000` |

`tree.jsonl` sha256 (printed by `sha256sum`; schema `ar.discovery-tree.v2`, the `unscored` field added):

```
821e99b9cb1011760585dad97cc37ccd476dbcc6c207b45b1a653cb56cb42edf  …/demo3/tree.jsonl
```

**Recorded vs reconstructed, member set** — `python3 scripts/replay.py tree --run … --check`:

```
reconstructed node-id member set (3):   d0000 r0 x0000
recorded tree.jsonl member set  (3):    d0000 r0 x0000
member sets agree: True
```

**These two agree by construction, so the check carries nothing (K2, corrected).** The
recording path (`record_tree`) serialises what `reconstruct` returns, so the recorded
and reconstructed node-id member sets agree *because the same code produced them* — a
comparison that cannot fail and is therefore **not evidence**. The previous filing
claimed these were "two different reads of two different files"; that was false and is
retracted here and in `references/replay.md` §2. What the walk *is* needed for is
different: it exercises the live path (`ar init`/`dispatch --record`/`exec` each
appending the node their step produced) and shows `tree.jsonl` is written as the run
runs. The one genuinely independent construction is the **third route** in
`scripts/tests/test_replay.py`, which builds the key set straight from the raw logs
without calling `tree.py`; it asserts `reconstruct == tree.jsonl == count-construction`
and passes (§3, "K2: three routes agree").

`WORKFLOW.md`'s run-layout block carries the one row that declares it (verified by
`scripts/check_docs.py:check_layout`, whose contract is *docs promise a run file ⇒ `init` creates
it*; `Run.create` now creates `tree.jsonl`):

```
  tree.jsonl               the discovery tree: one node per line, written live by
                           `ar exec` / `ar dispatch --record` / `ar add-claim`
```

**Verdict: OBJECT EXISTS; the live path writes `tree.jsonl` (rc 0), and the *independent*
route — not the tautological one — is the agreement that counts.**

### 2.4 The score (K3) — count, not fraction; and an unscored claim is not a zero

Score = number of the eleven channels with `status == "PASS"`; `declared` = PASS+FAIL; `SKIP` is
not a pass; the fraction is reported and never an ordering key. Each node also carries
`unscored = (declared == 0)`.

Real-corpus channel inventory (command in §3; 1468 claim rows scanned). Two facts matter:

- a fourth status value exists in the recorded data — **`prose_vs_scope` `WAIVED` × 6** —
  although `Q.md`/`DISPATCH.md` describe the schema as `PASS|SKIP|FAIL`. `WAIVED` is counted as
  neither a pass nor a declared channel; under a naive trichotomy it would have been silently
  misfiled.
- `lean_*` `SKIP` 1111 each, `limits_special_cases` `SKIP` 1396, `counterexample_search` `SKIP`
  652 — these are the SKIPs that must be said in words rather than counted: they are channels the
  claim did not exercise, and they earn it nothing.

**The fraction hazard is real on the corpus.** `python3 scripts/replay.py predicts` prints the witness:

```
A = ar-run-masa-math-pnorm-band:c0000:C1                passed=2 declared=2 frac=1.000
B = ar-run-masa-casus-irreducibilis-real-form:c0003:K4  passed=6 declared=7 frac=0.857
rank by passed   : B (6) > A (2)
rank by fraction : A (1.000) > B (0.857)
```

Ranking by the fraction promotes the claim with **fewer PASS channels**. `test_replay.py`'s
`tooth_thin_declaration` fires on the fraction and is quiet on the count.

**An unscored claim is not a zero, and the pool rule is ONE predicate.** `best` is a max over
**scored** claims only; a run with no scored claim at all is dropped from the pool. The two faces
of "no scored claim" — every claim unscored, and no claim at all — are the *same* predicate and are
handled one way (`run_excluded` is a single expression; the lead's ruling). Measured on the corpus
(`ar replay predicts`, member sets printed, not sizes):

```
runs carrying >=1 unscored claim    : 5 ['ar-run-masa-class-forcing-audit', 'ar-run-masa-f3-covariant-replacement', 'ar-run-masa-math-klocal-per-term-charge', 'ar-run-masa-pair-locus-finer-axis-grid', 'ar-run-masa-region-certificate-reimplementation-exact']
runs EXCLUDED (no scored claim)     : 10 ['ar-run-masa-cubic-half-field-canonical', 'ar-run-masa-formal-pilot-small-inequalities', 'ar-run-masa-gap-algebra', 'ar-run-masa-math-klocal-per-term-charge', 'ar-run-masa-monotonicity-not-claimed', 'ar-run-masa-onebond-all-axes', 'ar-run-masa-pair-locus-finer-axis-grid', 'ar-run-masa-per-site-domination', 'ar-run-masa-region-certificate-reimplementation-exact', 'ar-run-masa-twosite-general-coupling']
pool after exclusion                : 372 of 382
```

The excluded set is the 3 all-unscored (`math-klocal-per-term-charge`, `pair-locus-finer-axis-grid`,
`region-certificate-reimplementation-exact`) **plus** the 7 claim-less (the 6 empty-tree runs K1
names, plus `monotonicity-not-claimed`). `compare` returns them as `pool_excluded` and prints the
rule once, beside the pool-bias line:

```
POOL RULE: a run with no scored claim -- whether every claim is unscored (declared == 0) OR the
run has no claim at all -- has an undefined `best` and is excluded from the pool ...
  excluded: 10 run(s) with no scored claim [...]
  unscored node(s) reached by 'serial': ['c0004:C5'] <- excluded from `best`; NOT a quality of zero
```

**Which subcommands print it (corrected).** The previous filing's message named `corpus` among the
subcommands that print the rule *before* `corpus` did; the lead caught the false verdict — a reader
running the first-named subcommand would see no pool line and conclude the rule was unimplemented.
Fixed on both sides: `ar replay corpus` now ends with the `POOL RULE` sentence, `pool: 372 of 382`,
and the **ten names**; `ar replay compare`/`propose`/`adopt` print the rule with the pool-bias line
(`excluded: 10 run(s) with no scored claim [...]`); `ar replay predicts` prints
`pool after exclusion : 372 of 382` and the same ten. It is *not* printed by `tree`, `rounds`,
`sweep`, `pair` or `selftest` — per-run or single-tree paths with no pool. The criterion's "once" is
once **per comparison**, which the comparison path satisfies.

The last line is requirement (c): when a walk *reaches* an unscored node (here in a kept run that
merely *carries* one), it is named in words, not folded into a zero. Teeth: `tooth_unscored_best`
(K3': an unscored claim and a `declared=5, passed=0` claim must not share a `best` — `None` vs `0`),
`tooth_all_unscored_pool` (K3'', which feeds the *same* pool both an all-unscored run and a
claim-less run and asserts both are excluded by name), and a predicate check that the two faces are
one function; each with a weakened sibling that fires (§4).

**The rejected reading, and its false verdict.** The first filing kept the claim-less runs in the
pool with `best = 0`. That is the invented zero K3 forbids — K3's own ground is *"counting
`declared == 0` as a score of zero is a defect … when the work it selected was never scored"*, and a
claim-less run was never scored either — and it handled the *same* predicate two ways
(`best = None` for all-unscored, `best = 0` for claim-less), which the criterion permits once. Its
false verdict: *"the policy was evaluated on the whole corpus"*, and worse, if a claim-less run
carried *attempt* nodes its `V = −β₁N + β₂·N/max(1,k̄)` would be nonzero, so a fan-out policy would
be **rewarded for a run that carries no claim**. Measured check of the lead's premise on today's
corpus: `monotonicity-not-claimed` has 3 nodes = root + 2 dispatch, **0 exec**, so its `V` happens
to be 0; the six empty runs are root-only. The premise is thus false for *this* data — but the rule
is unsound in general and the criterion's word is "no scored claim", so the one predicate stands as
ruled.

**Verdict: OBJECT EXISTS — nodes carry `passed/failed/skipped/declared/score/unscored`; the count
is the ordering key and the fraction is printed beside it; the 10 runs with no scored claim are
excluded, named as a member set and counted.**

### 2.5 `V`, its coefficient, and the crossover (K4) — **with a criterion defect**

`V = best − b1·N + b2·N/max(1,k̄)` is implemented exactly as stated, in `Fraction`.
`python3 scripts/replay.py sweep --b1 1 --b2 2 --kbar 1,2,4,8,16`:

| k̄ | max(1,k̄) | coefficient the objective has: `b2/max(1,k̄) − b1` | coefficient K4 **names**: `b2 − b1/k̄` | objective prefers more attempts? |
|---|---|---|---|---|
| 1 | 1 | **1** | 1 | yes |
| 2 | 2 | **0** | 3/2 | no |
| 4 | 4 | **−1/2** | 7/4 | no |
| 8 | 8 | **−3/4** | 15/8 | no |
| 16 | 16 | **−7/8** | 31/16 | no |

**Criterion defect (K4), quantified.** K4's named coefficient `b2 − b1/k̄` does not follow from
K4's own formula. Writing `k = max(1,k̄)`, the stated objective is
`V = best + N·(b2/k − b1)`, so the coefficient of `N` is `b2/k − b1`. The two forms agree only at
`k = 1` and **disagree in sign for every `k > 1`**; their zeros are reciprocals of each other —
the objective flips preference at `k̄ = b2/b1`, the named form at `k̄ = b1/b2`
(`ar replay sweep … ` prints both: `governing_flip_kbar = 2`, `criterion_flip_kbar = 1/2` for
`b1=1, b2=2`). **False verdict the named form produces:** *"the sweep's optimum is a declaration
of the objective's bias"* — a sweep read off `b2 − b1/k̄` reports fan-out as optimal at `k̄ = 4`
(sign +7/4) while the objective it implements prefers **fewer** attempts (sign −1/2). The repair
form: K4 should name `b2/max(1,k̄) − b1`, and the crossover as `b2 > b1·max(1,k̄)`.

I did **not** silently repair the criterion: both coefficients are printed, the true one governs,
and the discrepancy is stated in `references/replay.md` §4.

**A real-pool crossover exists** (`ar replay predicts`, P2): ordering the reference policies by
mean `V` flips at `b2 = 3/4` (from `['serial','fanout','fanout_after_1','fanout_after_2']` to
`['serial','fanout','fanout_after_2','fanout_after_1']`). The sign of the coefficient is a
parameter, so this is a property of the objective, not a finding about exploration.

**Verdict: OBJECT EXISTS (the objective and both coefficients are printed for the swept grid, and
the crossover is printed); the criterion's naming is DEFECTIVE and is reported, not repaired.**

### 2.6 Prefix-only replay (K5)

`python3 scripts/replay.py pair --run <k1-multisite> --b1 1 --b2 2`:

```
A  (fanout)            V=7  revealed=[c0000:C1 c0001:C2 c0002:C3 d0000 … d0011 r0 x0000 x0001 x0002]
B  (fanout + ghost id) V=7  revealed=[c0000:C1 c0001:C2 c0002:C3 d0000 … d0011 r0 x0000 x0001 x0002]
named-but-unrecorded id ignored: ['node-that-was-never-recorded']
same V: True   same revealed set: True
```

`evaluate` hands the policy an observation containing **only revealed nodes** and intersects the
returned ids with `{root} ∪ leaves` before revealing anything, so an unrecorded id (and a recorded
but unrevealed id) is ignored by construction. The tooth `evaluate_fetching` in
`test_replay.py` is the weakened sibling: it credits a fetched id and the tooth fires.

**Verdict: OBJECT EXISTS.**

### 2.7 Rounds are derived, disclosed (K6)

`python3 scripts/replay.py rounds --run <k1-multisite>`:

```
rule              : a round is the maximal group of nodes sharing a phase value, in ts order
rounds recorded   : False  (review/rounds.jsonl is empty -- the batch dimension is DERIVED, not recorded)
round count       : 9   sizes [1, 1, 3, 1, 1, 3, 5, 2, 1]
ambiguous phases  : 2   ['(no-phase)', 'HYPOTHESIS']
```

Independently: `review/rounds.jsonl` is non-empty in **0 of 382** runs — this is a **SKIP in the
source data** and is reported here in words, not as a zero and not as a pass. The rule's ambiguity
is counted (a phase that re-enters makes a boundary ambiguous; 2 such phases here).

**Verdict: OBJECT EXISTS as a DERIVED quantity; declared as derived wherever printed.**

### 2.8 Selection with the incumbent protected, and collision-free node keys (K7)

**Node keys cannot collide.** Every key carries its row ordinal. Measured, two runs repeat claim
ids — the exact case `Q3` names:

```
$ python3 scripts/replay.py corpus | grep -A2 "collisions resolved"
claim-key collisions resolved (K7, ordinal in every key): 4 across 2 run(s)
    ar-run-masa-independent-lean-audit
    ar-run-masa-pair-locus-finer-axis-grid
$ python3 scripts/replay.py tree --run <independent-lean-audit> | grep "collisions resolved"
claim-key collisions resolved (naive `c:<id>`): 2 colliding ids=['A1', 'A2']
$ python3 scripts/replay.py tree --run <pair-locus-finer-axis-grid> | grep "collisions resolved"
claim-key collisions resolved (naive `c:<id>`): 2 colliding ids=['S1']
```

`ar replay tree --run <pair-locus>` prints `claim-key collisions resolved (naive c:<id>): 2
colliding ids=['S1']`, and the three rows keyed on `S1` are now distinct —
`c0000:S1`, `c0004:S1`, `c0005:S1` — where the naive `c:S1` would have collapsed them to one key
while the node *count* still read 6. Tooth: `test_replay.py`'s key tooth builds three rows that
repeat id `S1`, asserts three distinct keys and `claim_key_collisions_resolved == 2`, and asserts
the naive form would give one key.

**Selection is incumbent-protected.** `python3 scripts/replay.py compare --corpus --b1 1 --b2 2 --W 4`
on the pool after the K3 exclusion (**372** of 382 trees, §2.4):

| candidate | mean `V` (exact) |
|---|---|
| `stop` | 0 |
| `serial` (**incumbent**) | 1849/186 |
| `fanout` | 597/62 |
| `fanout_after_1` | 91/186 |
| `fanout_after_2` | 63/124 |

```
incumbent : serial  mean=1849/186
winner    : serial  mean=1849/186
adopted   : False
refused (strictly worse than incumbent): ['stop','fanout','fanout_after_1','fanout_after_2']
```

Non-firing sibling (the control that shows adoption is not simply always refused):
`compare --corpus --incumbent stop` → `winner: serial`, `adopted: True`, `refused: []`.

The pool is the 372 scoreable directories; the 10 runs with no scored claim are named in §2.4 and
by `pool_excluded`, not dropped silently. Declared reading: on an exact tie the incumbent is
retained, so `adopted` requires a challenger to be the unique maximum; the no-worse guarantee
`winner_mean ≥ incumbent_mean` is reported separately as `no_worse_guarantee` (always true because
the incumbent is in the set).

**Verdict: OBJECT EXISTS; keys are collision-free with the resolved count printed per run; both
means printed; strictly worse challengers refused.**

### 2.9 The boundary is printed (K8)

Printed by every comparison (`compare`, `pair`, `sweep`, `adopt`), verified by reading the
outputs in §3 — e.g. after `compare --corpus`:

```
POOL BIAS: the pool contains only outcomes the incumbent's trajectories reached; a challenger is
never credited for a branch the incumbent never visited, and 'no worse on the recorded pool' is NOT
'no worse in the future'.
```

Tooth: a challenger built as `with_ghost(fanout, "branch-not-recorded")` scores the **same** mean
as the plain `fanout` candidate (`tooth_boundary` passes; the weakened sibling that drops the line
fires). `adopt` prints the line even when it refuses (seen in all three refusals in §3).

**Verdict: OBJECT EXISTS; the line is on every comparison, not only in the docs.**

### 2.10 The gated proposal path (K10)

```
$ python3 scripts/replay.py adopt --out DIR --corpus --b1 1 --b2 2
no proposal to adopt: write one with `propose` first                       rc=2
$ python3 scripts/replay.py propose --out DIR --corpus --incumbent stop --name serial   rc=0
$ python3 scripts/replay.py adopt --out DIR --corpus --incumbent stop
REFUSED: adoption requires a ratification record; a machine may propose but may not write
the contract. Write the ratification with `ratify`.                         rc=2
$ python3 scripts/replay.py ratify --out DIR --by human-maintainer          rc=0
$ python3 scripts/replay.py adopt --out DIR --corpus --incumbent stop
adopted: DIR/adopted.json                                                   rc=0
```

A proposal is data and writes no engine behaviour; adoption without ratification is refused with
a non-zero status and the refusal printed; adoption is also refused when the challenger is not the
winner (`--incumbent serial` → refusal naming `winner == incumbent`). The acceptance-gate tooth
has both siblings in `test_replay.py`.

**Verdict: OBJECT EXISTS; ungated adoption is refused, gated adoption succeeds.**

### 2.11 The gate (K11)

All items, measured after the landing (commands and rc in §3):

| item | result |
|---|---|
| `python3 scripts/check_docs.py` | **rc 0** — `budgets 125/130 (pointer) and 813/820 (workflow)` |
| `python3 scripts/write_agents.py --check` | rc 0 |
| `python3 scripts/ledger.py check` | rc 0 — `392 run(s), 7 open, 511 issue(s), all records complete` |
| `python3 scripts/check_shared.py` | rc 0 |
| `python3 scripts/check_guards.py` | **rc 0 — 17 guards fired, tree restored** |
| the five `scripts/tests/test_*.py` | rc 0 each |
| `ar run --fixture exhausted` / `fabrication` | rc 0 each |
| `ar run --fixture solved` | **rc 0** — and it did **not** SKIP on this machine (see below) |
| `find scripts -name '*.py' -exec /usr/bin/python3 -m py_compile {} +` | rc 0 |

**Said in words, because the criterion demands it.** On this machine the `solved` fixture is
**not** the declared SKIP: `AR_LAKE`/`AR_MATHLIB` resolve and the Lean kernel actually ran —
`lean_kernel result=FAIL id=C3` then `result=PASS id=C3` (and `lean_statement_fidelity`
FAIL→PASS) inside the fixture's fidelity-repair loop, terminal `SOLVED`. The SKIPs that *are*
present (`lean_kernel`/`lean_obligations`/`lean_statement_fidelity` for C1 and C2,
`limits_special_cases`, `symbolic_identity`, `counterexample_search`) belong to claims that
**do not declare** those channels — they are not a missing-toolchain SKIP, and none of them is
counted as a pass. There is therefore no `solved` SKIP to declare here; the declared SKIP does not
apply on this host, and I say so rather than claiming a pass I did not earn.

**The two reds at the freeze, and how each was resolved.** At HEAD `e9ab974`, before my edits,
`check_docs.py` reported exactly:

```
SKILL.md is 176 lines, over the 130-line budget.
the description is 2226 chars, over the 1700-char budget.
WORKFLOW.md is 831 lines, over its 820-line budget.
```

and the stale guard case was `"'workflow/ledgers.md' not found in SKILL.md"`
(`git show HEAD:SKILL.md | grep -c workflow/ledgers.md` → **0**; now **2**).

- **the guard's stale case — repaired at its cause.** `SKILL.md` now names
  `$WS/workflow/ledgers.md` in its read-order line, and the guard fires on the injected fault
  (`REFUSED … - SKILL.md names 'workflow/ledger.md', which does not exist`). The guard was not
  deleted.
- **the three budgets — resolved by moving content, nothing raised.** Lines removed and their
  targets, verified line-by-line (every non-blank moved line found *verbatim* in its target; 0
  missing in each case):

| moved out of | lines (non-blank) | moved into | non-blank lines not found |
|---|---|---|---|
| `SKILL.md` §5 | 29 (23) | `references/restructure-failure-modes.md` | **0** |
| `SKILL.md` §6 | 21 (19) | `references/evidence-rules.md` | **0** |
| `SKILL.md` AUTHOR RELAXATION | 27 (23) | `references/author-relaxation.md` | **0** |
| `WORKFLOW.md` Laziness audit | 29 (26) | `workflow/laziness.md` | **0** |

  The description's two removed sentences are accounted for by pointer, each to a file that now
  holds exactly that content (`references/restructure-failure-modes.md`,
  `references/evidence-rules.md`), both named in the description itself.
  **No budget was raised:** `git diff --stat HEAD -- scripts/check_docs.py` is **empty**, and the
  three constants still read `SKILL_MD_MAX_LINES = 130`, `WORKFLOW_MD_MAX_LINES = 820`,
  `DESCRIPTION_MAX_CHARS = 1700`. **P4 HELD.**

**Verdict: OBJECT EXISTS — the gate is green, both reds resolved at their cause, no budget raised.**

### 2.12 A staleness in K11's own wording

K11 names "the four `scripts/tests/test_*.py`". This unit's mandate includes a **fifth**
(`scripts/tests/test_replay.py`), so the faithful discharge is five suites, and the gate's own
definitions were updated to match (`RELEASING.md` §3, `README.md`'s suite list, and WORKFLOW.md's
`scripts/tests/` row). The member set is
`test_anchor.py, test_delegation_gate.py, test_gate_guards.py, test_lean_path.py, test_replay.py`
and all five were run (rc 0 each). This is a criterion-count staleness, not a defect that changes
a verdict.

---

## 3. The numbers, with the exact command that printed each

Every number above is reproduced by one of these. All run from
`/home/kanghelyu/TRAE/arl-linux-bundle/ARL`; `<bundle>` is `/home/kanghelyu/TRAE/arl-linux-bundle`.

```sh
# class, totals, empty member set, K7 collisions, the K3 pool rule + the 10 excluded names,
# and the node-size bound (max tree, count over 31)
python3 scripts/replay.py corpus

# independent coverage route (route B) + set comparison, and the three-log row totals
python3 - <<'PY'
import pathlib, sys; sys.path.insert(0,"scripts")
from arlib import tree as T
root=pathlib.Path("/home/kanghelyu/TRAE/arl-linux-bundle")
def rows(p): return [l for l in p.read_text(encoding="utf-8","replace").splitlines() if l.strip()] if p.is_file() else []
zero=[str(d) for d in sorted(root.glob("workspace-*/ar-run-*"))
      if not (rows(d/"dispatch.jsonl")+rows(d/"artifacts/provenance.jsonl")+rows(d/"claims.jsonl"))]
rep=T.corpus_report(root)
print(len(rep["empty_member_set"]), len(zero), set(rep["empty_member_set"])==set(zero))
t={"dispatch":0,"provenance":0,"claims":0}
for d in sorted(root.glob("workspace-*/ar-run-*")):
    t["dispatch"]+=len(rows(d/"dispatch.jsonl")); t["provenance"]+=len(rows(d/"artifacts/provenance.jsonl")); t["claims"]+=len(rows(d/"claims.jsonl"))
print(t, sum(t.values()))
PY

# one run's tree counters (2.2)
PYTHONPATH=scripts python3 -c "from arlib import tree as T; r=T.reconstruct('/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-k1-multisite'); print(r['stats']); print(r['source_rows'])"

# derived rounds (2.7)
python3 scripts/replay.py rounds --run <k1-multisite>

# live recording (2.3): init, dispatch --record, exec, then
sha256sum $HOME/arl-scratch-producer/demo3/tree.jsonl
python3 scripts/replay.py tree --run $HOME/arl-scratch-producer/demo3 --check

# the K7 collision runs, per run (2.8)
python3 scripts/replay.py corpus
python3 scripts/replay.py tree --run <ar-run-masa-pair-locus-finer-axis-grid>

# score, the K3 witness pair, the unscored pool rule, P1-P3 (2.1, 2.4)
python3 scripts/replay.py predicts

# the channel inventory (2.4)
PYTHONPATH=scripts python3 - <<'PY'
import json, pathlib, collections
from arlib import tree as T
c=collections.Counter()
for d in T.corpus_dirs("/home/kanghelyu/TRAE/arl-linux-bundle"):
    p=d/"claims.jsonl"
    if not p.is_file(): continue
    for l in p.read_text(encoding="utf-8","replace").splitlines():
        if l.strip():
            for k,v in (json.loads(l).get("channels") or {}).items():
                if k in T.CHANNELS and isinstance(v,dict): c[(k,v.get("status"))]+=1
for k in sorted(c): print(k, c[k])
PY

# the objective, both coefficients, the crossover (2.5)
python3 scripts/replay.py sweep --b1 1 --b2 2 --kbar 1,2,4,8,16

# prefix-only (2.6)
python3 scripts/replay.py pair --run <k1-multisite> --b1 1 --b2 2

# selection on the real pool (2.8), and the non-firing sibling
python3 scripts/replay.py compare --corpus --b1 1 --b2 2 --W 4
python3 scripts/replay.py compare --corpus --b1 1 --b2 2 --incumbent stop

# the gated path (2.10) -- commands and rc printed in 2.10
python3 scripts/replay.py propose|ratify|adopt ...

# the teeth (K9)
/usr/bin/python3 scripts/tests/test_replay.py

# the gate (2.11)
python3 scripts/check_docs.py; python3 scripts/write_agents.py --check; python3 scripts/ledger.py check
python3 scripts/check_shared.py; python3 scripts/check_guards.py
/usr/bin/python3 scripts/tests/test_anchor.py; /usr/bin/python3 scripts/tests/test_delegation_gate.py
/usr/bin/python3 scripts/tests/test_gate_guards.py; /usr/bin/python3 scripts/tests/test_lean_path.py
/usr/bin/python3 scripts/tests/test_replay.py
find scripts -name '*.py' -exec /usr/bin/python3 -m py_compile {} +
sh <bundle>/ar-linux init --run $HOME/arl-scratch-producer/fr_exhausted --question "gate fixture exhausted"
sh <bundle>/ar-linux run  --run $HOME/arl-scratch-producer/fr_exhausted --fixture exhausted
# ... same for fabrication and solved (fresh run dirs: `ar run` refuses a finished run)

# the moved-lines accounting (2.11)
python3 - <<'PY'
import subprocess, pathlib
def old(rel): return subprocess.run(["git","show",f"HEAD:{rel}"],capture_output=True,text=True).stdout.splitlines()
def cur(rel): return pathlib.Path(rel).read_text(encoding="utf-8").splitlines()
def block(ls,a,b=None,end=False):
    i=next(k for k,l in enumerate(ls) if l.startswith(a))
    return ls[i:] if end else ls[i:next(k for k in range(i+1,len(ls)) if ls[k].startswith(b))]
s=old("SKILL.md"); w=old("WORKFLOW.md")
for name,moved,tgt in [("SKILL §5",block(s,"## 5. The five measured","## 6. Evidence"),"references/restructure-failure-modes.md"),
                       ("SKILL §6",block(s,"## 6. Evidence","## 7. The loop"),"references/evidence-rules.md"),
                       ("SKILL RELAX",block(s,"## AUTHOR RELAXATION",end=True),"references/author-relaxation.md"),
                       ("WORKFLOW Laziness",block(w,"## Laziness audit","## The verification battery"),"workflow/laziness.md")]:
    t=set(l.rstrip() for l in cur(tgt))
    print(name, len(moved), sum(1 for l in moved if l.strip() and l.rstrip() not in t))
PY
```

**Artefact sha256** (`sha256sum`, at the moment of writing):

| artefact | sha256 |
|---|---|
| `scripts/arlib/tree.py` | `b1a5d89d0f348aaaa98e3936804d029590fc98eb0066a743e2d332ee70c939e9` |
| `scripts/arlib/replay.py` | `63a193ce83f64c20e046a97b5cf6ebe9bbdf0bfd79162f2ce45c2e2fdf50e3c1` |
| `scripts/replay.py` | `5d2712e9159e33a2582175bb37e640173a21f950275ef2ec749dd123a6f52d35` |
| `scripts/tests/test_replay.py` | `bf03ecc6b7a03588d020e0040c408b50648cf07b45a2b84f96073b12b7b61a78` |
| `references/replay.md` | `92a0f83953c0f5e6b88d63f8c2835a50f09712f7af79daa9c91f3afef9253b0f` |
| `references/restructure-failure-modes.md` | `194fb6a4abf0b0cdb56abe2f6dc1533068e8a750796f194c5fa009d2b38e782f` |
| `references/evidence-rules.md` | `773739fa287969d6ddf3d3c029912df2b70ed278725a5ebf8f47749d4754e7dd` |
| `references/author-relaxation.md` | `8745440945458a701206355c78a27584be33d7a308dc3ef854c30f1622e8e565` |
| `workflow/laziness.md` | `d6b1103fd943383ac313f68d3ceec3e7a46ee9c5f8be445fc80a6d867cf4097b` |
| `…/demo3/tree.jsonl` | `821e99b9cb1011760585dad97cc37ccd476dbcc6c207b45b1a653cb56cb42edf` |
| (edited, not new) `scripts/arlib/cli.py`, `scripts/arlib/state.py`, `SKILL.md`, `WORKFLOW.md`, `workflow/retrospective.md`, `README.md`, `RELEASING.md`, `runs/README.md` | `git status` — tree left dirty, as ordered |

---

## 4. The forced controls

Each of the criterion's named controls was run, and each is paired with the control that should
**not** fire.

| control | fires on the weakened input | quiet on the true one |
|---|---|---|
| K3 thin-declaration | `tooth_thin_declaration(frac_rank)` → FAIL | `…(count_rank)` → PASS |
| K3' unscored-node | `tooth_unscored_best(counts unscored as 0)` → FAIL | `…(evaluate)` → PASS |
| K3'' no-scored-claim run | `tooth_all_unscored_pool(keeps all)` → FAIL | `…(compare)` → PASS |
| K7 node keys | `c:<id>` naive form collapses 3 repeated `S1` rows to 1 key | ordinal form → 3 distinct keys, `collisions_resolved=2` |
| K4 volume-crossover | `tooth_crossover(named coefficient)` → FAIL | `…(coefficient_true)` → PASS |
| K5 prefix-only | `tooth_prefix_only(evaluate_fetching)` → FAIL | `…(evaluate)` → PASS |
| K7 refused challenger | `tooth_refuse_worse(adopts_any_winner)` → FAIL | `…(compare)` → PASS |
| K8 boundary branch | `tooth_boundary(drops the line)` → FAIL | `…(compare)` → PASS |
| K10 acceptance gate | `tooth_acceptance_gate(ungated adopt)` → FAIL | `…(adopt)` → PASS |
| K11 moved-line accounting | (none — a measurement, not a tooth) | 0 lines missing from each target |
| K11 budgets | the "without raising a budget" control: `git diff HEAD -- scripts/check_docs.py` empty | budgets 125/130, 813/820 |
| coverage (K1) | — | two routes give the same 6/376 partition |

**Calibration of the instrument before it was trusted** — `python3 scripts/replay.py selftest`,
on a six-node tree whose `V` is computable by hand:

```
calibration fanout   got best=5 N=2 rounds=3 V=7   expected {'best': 5, 'N': 2, 'rounds': 3, 'V': Fraction(7, 1)}  -> OK
calibration stop     got best=0 N=0 rounds=0 V=0   expected {'best': 0, 'N': 0, 'rounds': 0, 'V': Fraction(0, 1)}  -> OK
calibration prefix-only: same_V=True same_revealed=True -> OK
SELFTEST OK
```

Hand check, independent of the code: `fanout` reveals `r0→d1→{x1,x2}→{c:A(3),c:B(5)}`, so
`best=5, N=2, rounds=3, k̄=2/3` (clamped to 1), `V = 5 − 1·2 + 2·2/1 = 7`. The instrument returns
7.

**The `Q3`-added teeth, verbatim** (`/usr/bin/python3 scripts/tests/test_replay.py`):

```
PASS  K3' tooth: an unscored claim and a declared-but-zero claim do NOT share a best
PASS  K3' tooth FIRES when an unscored claim is scored as zero (weakened input)
PASS  K3': the report names the unscored node in words
PASS  K3'' tooth: no-scored-claim runs (all-unscored and claim-less) are excluded by name
PASS  K3'' tooth FIRES when no-scored-claim runs are kept (weakened input)
PASS  K3'': all-unscored and claim-less are ONE predicate
PASS  K7: repeated claim ids get distinct keys (ordinal in the key)
PASS  K7: the naive c:<id> key WOULD collide (the weakness it repairs)
```

**A number in the corpus data that disagrees with the briefing.** `DISPATCH.md` §2 gives, as
examples, `prose_vs_scope PASS 217`, `limits_special_cases SKIP 212`, `lean_* SKIP 153 each`. My
independent scan of the 1468 claim rows gives `prose_vs_scope PASS 1447`,
`limits_special_cases SKIP 1396`, `lean_* SKIP 1111 each` (commands in §3). The *totals* agree
exactly (382 / 372-with-all-three / 6 empty / 1753 / 3173 / 1468). I report the disagreement rather
than adopt either figure; if the briefing's numbers came from a different scope or key, the lead
should reconcile them, because a per-channel count is quoted there as authoritative.

---

## 5. The tier reached, in words

**FULL — not PARTIAL and not a reduced scope.** Every clause K1–K11 of `Q3.md` is discharged over
the class the criterion declares: the trees are measured over all 382 run directories (376
non-empty, the 6 without one named as a member set, verified by two independent routes), the score
is the count over the eleven named channels and is not the fraction, an unscored claim is excluded
from `best`, every run with no scored claim is excluded from the pool by one predicate and named,
node keys are collision-free with the per-run resolved-collision count printed, replay is
prefix-only with the ghost-id tooth, `V` is exact and its crossover is printed, every comparison
prints the pool-bias line and the pool rule, selection protects the incumbent on the real pool, the
proposal path is gated, **nine teeth** each fire on a weakened input and are quiet on the true one,
and the gate is green with both freeze reds repaired at their cause.

Three things are named rather than papered over, and none reduces a scope:

1. **K4's named coefficient is a criterion defect** (§2.5) — the objective is implemented exactly
   as K4 states it; the coefficient K4 names does not follow from it, both are printed, the true
   one governs, and the false verdict the named form would produce is written down.
2. **The K2 recorded/reconstructed agreement is tautological** (§2.3) — the recording path
   serialises the reconstructor's own output, so that check cannot fail; this is stated rather than
   presented as evidence, and the independent route is the count-based one in the tests.
3. **K11's "four suites" is now five** (§2.12) — the member set is printed and all five run green.

No clause is satisfied only on a fixture, and no `SKIP` is counted as a pass. The genuinely
derived quantity (rounds/batches) is labelled derived wherever it is printed; the genuine SKIPs in
the source (an empty `rounds.jsonl`, and the channels a claim does not declare) are reported in
words.

---

## 6. What was not established

- **No policy is better in general.** Every comparison here orders policies on *recorded* history.
  That is a statement about a pool of 372 scoreable runs (of 382), not a claim about future
  behaviour.
- **The pool cannot reward reaching a region the incumbent never reached.** By construction (§2.9):
  the pool is exactly what the incumbent's trajectories reached, and a challenger that would visit
  an unrecorded branch scores identically to one that would not. This is the boundary, not a
  limitation that was worked around.
- **The engine's numbers are not the paper's, and are not comparable.** The pool is **372** trees
  of **≤ 43** nodes — seven exceed 31; the largest is `ar-run-masa-certificate-attack` at 43
  (measured; printed by `ar replay corpus`) — against the paper's hundreds of thousands of
  propose–evaluate cycles. No magnitude comparison is made anywhere in the landed material.
- **The round/batch dimension is reconstructed, not recorded** (§2.7).
- **No engine verdict, channel semantics or gate was changed.** The four existing test suites were
  re-run unchanged and pass; `check_docs.py`, `check_guards.py` and the ledger semantics are
  untouched except that the docs and the gate's own suite list were made truthful.
- **A `solved`-fixture SKIP was not declared, because on this host there is none** — the Lean kernel
  ran for real and the run reached `SOLVED` (§2.11). If the criterion's `SKIP` was expected here,
  the expectation is stale for this machine.
- **Defects found and *not* touched, because they are outside this unit's remit and touching them
  would add an unaccounted change:** `WORKFLOW.md` carries the heading `## Reference material`
  **twice** (a duplicated line at the end of the file); `README.md` introduces its suite list with
  "Two suites" while listing five. Both are pre-existing, affect no budget and no check, and are
  reported so a later maintenance pass can land them deliberately.
- **The status value `WAIVED`** exists in the corpus (`prose_vs_scope` ×6) although the declared
  schema is `PASS|SKIP|FAIL`. The score treats it as neither pass nor declared; the criterion and
  the field documentation should say which it is.
- **The K3 pool rule is one predicate, as ruled.** `Q3` K3's general sentence — *"a run with no
  scored claim is therefore excluded from the pool"* — is the rule: a run whose every claim is
  unscored **and** a run with no claim at all are the *same* predicate, both excluded by name, so
  **10 runs are out and the pool is 372 of 382**. The first filing read it narrowly (three;
  pool 379, keeping the claim-less runs at `best = 0`); the lead ruled that out — a claim-less run's
  `best = 0` is the invented zero K3 forbids, and it would be one predicate handled two ways. The
  rejected reading's false verdict is written out in §2.4. Nothing downstream depends on the choice
  except the pool size and the base-case means.

---

## 7. My own instrument errors, including the ones caught before filing

1. **Batch edits to one file clobbered each other — three times.** Applying three `Edit` calls to
   `scripts/arlib/cli.py` in one message left only the last one applied, so `cmd_exec` recorded no
   tree node and the fresh-run demonstration silently showed only the root. The same clobber took
   `_raises` out of `test_replay.py` and the `(no-phase)` label out of `tree.py`. This is
   documented in `RELEASING.md`'s own trap list ("Two edits applied to the same file in the same
   step have clobbered each other here"). Caught by re-reading the file after each batch; all three
   were re-applied one at a time and re-verified.
2. **A wrong reading of "leaf" stalled the replay walk.** The first `frontier()` returned nodes
   with *no revealed children*, which is the complement of what the walk needs; the calibration
   tree's `fanout` revealed only `d1` instead of the whole tree, and the hand-check exposed it
   (`rounds=2, best=0` where 3/5 was expected). Fixed to "revealed, with ≥ 1 unrevealed recorded
   child", with the wrong reading recorded in the docstring.
3. **A round that revealed nothing was counted**, deflating `k̄` (`rounds=4` where the hand said
   3). Fixed to count only productive rounds; the guard is also what terminates the walk, since
   the root is offered unconditionally and re-selecting it would loop.
4. **`head -1` on the `adopt` output produced rc 120 (SIGPIPE)** and I first read it as the
   command's exit status; re-run without the pipe, the true status is **rc 2**.
5. **Re-running a fixture on an already-finished run directory returned rc 1** — that is the anchor
   guard refusing to re-anchor a run whose claim set exists, not a fixture failure. Re-run on fresh
   directories: all three fixtures rc 0.
6. **The per-channel counts in `DISPATCH.md` §2 do not match my independent scan** (§4); reported,
   not adopted, and not reconciled by me because the briefing is the lead's instrument. **The lead
   confirmed the error was theirs** (their scan covered only the first 60 non-empty `claims.jsonl`
   files); my 1447 is the corpus figure and `DISPATCH.md` §2 is not to be treated as evidence.

**Errors caught in the `PARTIAL` repair (this revision):**

7. **A `replace_all` missed one of three identical-looking lines.** Adding `"unscored": false` to
   the node dicts matched only the 12-space-indented lines (dispatch/exec); the root dict is
   indented 8 spaces, so it was skipped and `record_tree` raised `KeyError: 'unscored'` — caught
   by the test suite, not by me. Fixed by editing the root dict explicitly; this is the same
   same-file/two-context trap as (1) in a new costume.
8. **My own new test fixture used the wrong claim id.** It set the claim id to `C` while asserting
   `unscored_revealed == ["c:C"]`, so the K3' naming check failed on a fixture bug, not a code bug.
   Diagnosed by running the exact expression standalone; fixed the fixture's id.
9. **The pool predicate took two forms before the ruling.** My first `run_scoreable` ("has a scored
   claim") excluded **10** (the literal reading); I then narrowed it to the lead's "three" on the
   strength of a parenthetical in the adjudication, which left the claim-less runs at `best = 0`.
   The lead then ruled the literal reading — **one predicate, 10, pool 372** — which is what the
   code now does. The lesson is the one this unit keeps re-learning: I had the right predicate
   first and talked myself out of it by following a parenthetical over the criterion's own
   sentence. Both readings and the rejected one's false verdict are now in §2.4/§6.
10. **A wrong launcher path in a demo.** I typed `sh ar-linux …` from inside `ARL/` (the launcher
    is at the bundle root, `<bundle>/ar-linux`); rc 2/`cannot open`. Re-run from the right path:
    rc 0, and the K2 demo's sha256 in §3 is from the corrected run.
11. **An `Edit` reported success and did not apply — once.** The one-predicate rewrite of
    `run_excluded` returned "Successfully edited" but the file on disk still held the old body, so
    the two K3'' checks failed until I re-read the file, saw the stale text, and re-applied the
    edit. Caught only because a *test* exercised the function; this is why every change here is
    followed by running the assertion that depends on it rather than trusting the edit's own return.
12. **A claim about which subcommands print the pool line, false as written.** My message named
    `ar replay corpus` among the subcommands that print the rule and the excluded member set, but
    `corpus` printed only the reconstruction census — so a reader running the first-named
    subcommand would see no pool line and conclude the rule was unimplemented. Found by the lead's
    own measurement, not by me. Fixed on both sides: `corpus` now prints the rule and the ten names,
    and §2.4 carries the accurate list. This is the same class as the K2 over-claim (§2.3) — an
    output-shape claim that was never run through the command it names.
13. **A number copied, not measured — "≤ 31 nodes".** Both `references/replay.md` and R.md §6 said
    the pool was "382 trees of ≤ 31 nodes": the **382** should have been 372 (the pool), and **31**
    was never a node count — it is the maximum *attempt* (`exec`) count, and my own measurement
    confirms attempt counts run 0..31 while node counts run **up to 43** (`certificate-attack`), with
    **seven** trees over 31. The bound came from the lead's first instrument and I propagated it
    into two deliverables without measuring it, even though `reconstruct(...)["stats"]["nodes"]`
    was one line away. Fixed: the sentence is now 372 / ≤ 43 / seven, and `ar replay corpus` prints
    the max tree and the seven. This is the third instance in the unit of *the instrument printed
    its unit and the prose did not* (the others are the lead's `L-A8` byte/char and `L-A10`
    truncated sample); the discipline it demands is that a bound is a datum and gets a command.

---

## 8. Housekeeping notes for the lead

- **No file outside the assigned set was created or edited, with two exceptions I am flagging
  rather than hiding:** `README.md` and `RELEASING.md` each gained one line naming
  `scripts/tests/test_replay.py`, so the gate's own definition lists the suite that the gate now
  runs. Without that, the gate's documentation and its execution disagree.
- **The standing-order's liveness check is inapplicable here**: `<campaign>/tooling/night15h.py`
  does not exist anywhere in the bundle (searched), so "ALIVE ⇒ write nothing" could not be
  evaluated; I did not invent a substitute. The product is named, so the dispatch was complete on
  the admission axis: `STATE` declares `PRODUCT arl-linux-bundle/ARL (the engine itself)` and
  quotes the author's own instruction of 2026-09-27T14:47 ordering the mechanism ported.
- **The tree is dirty on purpose** (19 modified/untracked paths, listed by `git status`); the lead
  holds the commit right and commits after adjudication.
- Everything above is reproducible from the commands in §3 against the dirty tree; the only
  non-repo paths used are `$HOME/arl-scratch-producer/**` (my scratch, never `/tmp` for anything a
  `gio trash` would need) and the read-only corpus under `<bundle>/workspace-*/`.

---

这一条让流程学到了什么: 判据里一个"照抄论文系数"的公式（K4 的 `β₂ − β₁/k̄`）**与判据自身的 `V` 不自洽**，而它恰好是要用来读 sweep 符号的那一项——如果按它读，sweep 会把"疯狂并行"报告成最优，而实现的目标函数实际偏好更少尝试；这类"判据给的公式错、而错法正好翻转结论方向"的缺陷，只有把系数在运行内部从 `V` 重新推导一遍才会暴露，所以"判据落地前先重推它的每一项"应当是硬步骤，而不是可选项。第二课来自这次 `Q3` 返工：**一个会碰撞的节点键会静默丢行，而丢行之后节点"计数"仍然吻合**——两次都是 6 行、键集合却各少一个元素，所以"一个数字是集合的有损摘要，两个损失后的摘要相等不等于一致"，凡是要判"同一批对象"就必须打印成员集合而非计数；同理，`declared == 0` 的 claim 不是"得 0 分"，`max ∅` 未定义，把它当 0 放进池子会得到假判决"该策略避免了低分工作"，因此池必须显式排除并具名。第三课是"同一谓词必须只有一种用法"：一个"没有可评分 claim 的 run"有两种面孔（所有 claim 都未评分 / 根本没有 claim），我先写对成一条规则（排除 10），却被裁决里的一句括注说服改窄成 3，最后仍按判据原句回到 10——**当判据文本与裁决里的举例不一致时，应回到判据文本并显式指出差异，而不是跟着举例改窄**。第四课是我自己的旧账：把同一文件的多处编辑放进同一条消息会互相覆盖（这次以"缩进不同的同形行被 `replace_all` 漏掉"的新形态再咬一次），而且有一次 `Edit` **报了成功却没落盘**——只有去跑依赖它的那条断言才发现。所以"改完一处即回读、并跑依赖它的断言"不是自觉，是纪律。
