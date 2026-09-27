# A.md — the attack on unit `dream-rsi-replay`

**Attacker**: `lwp-attacker` (石攻错), a separate instance from the producer.
**Judged against**: `Q.md` sha16 `107e4a083f699b0a` (the text my brief names) **and** `Q2.md`
sha256 `365e39824698505a` (the text `STATE`'s phase-2 block names as *in force*) — the disagreement
between these two is itself finding **D1**. Producer artefacts judged: `scripts/arlib/tree.py`
sha16 `6ab29dff2db1f2fe`, `scripts/arlib/replay.py` sha16 `526f4639e118b35c`, `scripts/replay.py`
sha16 `bc815eb0f0b5deed`, and the edits to `scripts/arlib/state.py` `234f5b4d5928d22f` /
`scripts/arlib/cli.py` `26e6b2b7d2c42308`. `scripts/tests/test_replay.py`, `references/replay.md` and
`R.md` had **not landed** when this was written; targets needing them are labelled.

**Instrument directory**: `$HOME/attacker-dreamrsi/` (scripts `a1`–`a8`). No file under `ARL/` was
edited; the two runs used for the live `record_tree` test were **copies** in my scratch dir. Nothing
deleted; no `rm`.

---

## 1. Scoreboard

| # | target (DISPATCH §7) | verdict | one-line reason |
|---|---|---|---|
| T1 | crossover algebra, by hand | **BROKEN (criterion) / HELD (producer)** | K4's coefficient `β₂−β₁/k̄` is algebraically wrong (9/24 flips); but `replay.py` prints *both* coefficients, uses the true one, and labels K4's "a defect". |
| T2 | prefix-only, adversarially | **HELD** | all three cases: unrecorded id ignored (same V), recorded-but-unrevealed id ignored (V=0), fabricated outcome structurally impossible (`policy` returns only `(ids,stop)`). |
| T3 | reconstruction fidelity, at the SET level | **HELD on counts / BROKEN on member sets** | corpus counts and the empty-run set reproduce the lead's *and* the producer's; but the producer's `member_set` **drops rows** in 2 runs (duplicate claim ids). |
| T4 | thin-declaration hazard (K3) | **BROKEN (hazard is real)** | a real corpus pair reverses `passed` vs `passed/declared`; 3 runs show the weak form. |
| T5 | K4/K5/K7/K8 teeth, re-run | **HELD via CLI / UNDECIDED on the test file** | `pair`/`sweep`/`compare` teeth fire correctly (and `selftest` calibrates OK); `scripts/tests/test_replay.py` had not landed, so the *unit* teeth are unjudged. |
| T6 | pool-bias line (K8) | **HELD** | printed on **every** comparison path (`compare`, `sweep`, `pair`, `propose`, `adopt`); I could not produce a comparison that omits it. |
| T7 | gate resolution (K11) | **BROKEN** | gate red in ≥5 ways now, not two; `check_guards.py` **aborts after 1 of 17 guards**; and the producer's own `ar replay` wiring **added** a red. |
| T8 | scope & K10 | **HELD on the tooth / WEAK in substance** | refusal without ratification → `rc=2`; but a machine can `propose`→`ratify --by a-machine`→`adopt` (**rc=0**), so the human gate is documentary. |
| T9 | the contracts the gate checks | **BROKEN (materialized)** | `ar replay` (undocumented) is now a live red; the `tree.jsonl` layout hazard was real and was resolved by editing **`scripts/arlib/state.py`** — the tree the standing order forbids. |

**Most lethal, one line:** the unit is being built against a criterion that **`STATE` contradicts with
itself** — header `CRITERION-SHA 107e4a083f699b0a` (Q.md) vs the phase-2 block's "CRITERION IN FORCE:
Q2.md `365e39824698505a`" — and **both landed files implement Q.md's K3, not Q2's**: `unscored` occurs
0 times in `tree.py`, and `replay.py`'s `best = max(..., default=0)` counts a `declared==0` node as a
score of 0, which is *exactly* the defect Q2 was written to remove. The criterion formally in force is
not the criterion being implemented.

---

## 2. Per-target detail

### T1 · the crossover algebra — **BROKEN** (criterion defect, 数学)

Derivation, from the objective **as K4 itself states it**: for fixed `k̄` and equal `best`,
`V(N) = best + N·(β₂/max(1,k̄) − β₁)`, so `dV/dN = β₂/max(1,k̄) − β₁`.
The objective prefers the **larger N** iff

    β₂ > β₁ · max(1, k̄)          (correct; crossover β₂* = β₁·max(1,k̄))

K4 instead states the coefficient is `β₂ − β₁/k̄`, whose sign flips at `β₂ = β₁/k̄`. These agree **only
at k̄ = 1**.

```
$ /usr/bin/python3 a3_algebra_tree.py
=== (A) exact crossover: correct condition  b2 > b1*max(1,kbar) ===
===     vs K4 stated coefficient b2 - b1/kbar  (threshold b2 > b1/kbar) ===
  kbar=1/2  b1=1   b2=3/2   correct_larger_N=True  K4_rule_larger_N=False  DISAGREE
  kbar=2    b1=1   b2=1     correct_larger_N=False K4_rule_larger_N=True   DISAGREE
  kbar=3    b1=1   b2=1/2   correct_larger_N=False K4_rule_larger_N=True   DISAGREE
  ...
  total points: 24  disagreements: 9
=== (A2) explicit witnesses: V(best=0) for N=1 vs N=10 ===
  kbar=2,b1=1,b2=1       V(N=1)=-1/2  V(N=10)=-5  -> truth prefers_larger=False ; K4rule=True
  kbar=1/2,b1=1,b2=3/2   V(N=1)=1/2   V(N=10)=5   -> truth prefers_larger=True ; K4rule=False
  kbar=4,b1=1,b2=2       V(N=1)=-1/2  V(N=10)=-5  -> truth prefers_larger=False ; K4rule=True
```

**Teeth and the non-firing sibling.** *Biting sibling*: at `k̄=31` the two rules differ by a factor
`31 ÷ 1/31 = 961` (`a5`: "kbar=31 correct flip at b2/b1 = 31 ; K4-stated flip at b2/b1 = 1/31").
*Non-firing sibling*: at `k̄=1` both rules give flip at `β₂/β₁=1` — the tooth **cannot bite at k̄=1**, so
any test run only at k̄=1 would pass while the formula is wrong (this is the "channel that passes while
its teeth are structurally unable to bite" defect the process pays for).

The lead's **own** instrument already uses the correct algebra, so the criterion contradicts its author:

```
$ grep -n "flip at b2/b1\|b1/k̄\|60/29" STATE lead/lead-recompute.out.txt
STATE:  "A: N=10 kbar=2; B: N=20 kbar=2 => V_A-V_B = 10*b1 - 5*b2 ... flip at b2/b1 = 2"   # correct
STATE:  "for A = fan-out (N=31, kbar=2) against B = careful (N=1, kbar=1) ... b2/b1 > 60/29"  # correct
Q2.md K4 / §4 P2:  "coefficient β₂ − β₁/k̄", "crosses the β₁/k̄ boundary"                       # wrong
```

K4's formula gives flip at `β₂/β₁ = 1/2` for k̄=2; the lead's own calibration gives `2`; P2 gives
`60/29`. Three of the four numbers in the frozen pack disagree with the empty set — i.e. the criterion's
stated coefficient is the outlier. **False verdict** (as DISPATCH §7(1) names it): *"the sweep's optimum
is a declaration of the objective's bias rather than a property of the policies"* — a producer that
faithfully prints K4's coefficient will report the optimum crossing at `β₂=β₁/k̄` and misattribute the
sweep. **Attribution: 数学.**

### T2 · prefix-only, adversarially — **HELD** (the implementation is stronger than the criterion's tooth)

`evaluate` intersects a policy's selection with the frontier and ignores everything else; the frontier
is `{root} ∪ {revealed nodes with an unrevealed child}`. I ran all three adversarial policies myself:
```
$ ... (a8/a9 prefix probe, module-level, read-only)
initial frontier: ['r0']   ; a RECORDED but not-yet-revealed id: ['d0000','d0001','d0002']
(a) unrecorded id : V_A=-7 V_B=-7 same_V=True same_revealed=True
(b) only names recorded-unrevealed d0000 : V=0 revealed=['r0']  (stop gives V=0)
(c) policy returns only (ids, stop); outcomes are read from the tree -> a fabricated outcome is NOT injectable
```
So a branch that was never taken is **never credited** — for all three cases DISPATCH §7(2) names. Note
this is **stronger than K5's tooth requires**: K5's tooth covers only case (a), and case (c) is
structurally impossible in this design. That is a criterion *coverage* gap (D8) but the artefact closes
it. **Non-firing sibling printed**: `cmd_pair` uses only an unrecorded ghost
(`'node-that-was-never-recorded'`) — so the *shipped* tooth would pass even if the frontier check were
loosened to admit recorded-unrevealed ids; only my own (b) probe distinguishes them.

### T3 · reconstruction fidelity, at the SET level — **HELD on counts, BROKEN on member sets**

*Counts: an independent two-route recomputation of the lead's §2 premise.*

```
$ /usr/bin/python3 a1_corpus.py            # route A: python enumeration
RUN_DIRS 382 | NONEMPTY prov 372 disp 376 claim 375 | ALL_THREE 372 | COMPLETELY_EMPTY 6
ROUNDS_NONEMPTY 0 | TOTAL_ROWS 1753/3173/1468 sum 6394 | TREE_RUNS 376
$ cat workspace-*/ar-run-*/artifacts/provenance.jsonl | grep -c .   # route B: shell
1753   (and 3173 dispatch, 1468 claim; find ... -size +0c | wc -l = 0 rounds)
```
Both routes and the producer's `corpus_report` agree on the **class**; and the 6 empty runs are the
**same member set** by all three (mine, the lead's §P1 list, the producer's `empty_member_set`):
`cubic-half-field-canonical, formal-pilot-small-inequalities, gap-algebra, onebond-all-axes,
per-site-domination, twosite-general-coupling`.

*But the member set collapses where a count does not.* The producer ids claim nodes by their **semantic**
claim id (`tree.py:_node_id` → `f"c:{row.get('id')}"`), and the corpus repeats claim ids inside a run:

```
$ /usr/bin/python3 a8_tree_audit.py
   ar-run-masa-independent-lean-audit   claim rows=6  distinct member-set ids=4
        claim ids: ['A1','A2','A1','A2','A3','A4'] -> member-set: ['c:A1','c:A2','c:A3','c:A4']
   ar-run-masa-pair-locus-finer-axis-grid claim rows=6 distinct member-set ids=4
        claim ids: ['S1','S2','S3','S4','S1','S1'] -> member-set: ['c:S1','c:S2','c:S3','c:S4']
```
So for `pair-locus-finer-axis-grid` the producer's own object reports `nodes = 14` but
`len(member_set) = 14 with only 12 distinct` (`member_set` is a **list**, not a set):
```
$ ... reconstruct('.../ar-run-masa-pair-locus-finer-axis-grid')
member_set type: list len 14 distinct 12
```
This is the campaign's known trap verbatim — **a count agrees while the set differs.** K2 is defined on
the "node-id **member set**", so 2 of 6 claim rows vanish from the very object K2 compares.
*Teeth / non-firing sibling*: `ar-run-masa-certificate-attack` has unique claim ids → `distinct == len`,
the check is silent; the collapse bites only on the 2 runs above.

*The `no_deterministic_parent` count is a genuine hit*: my independent count and the producer's agree at
**197** (`a8`: "PRODUCER no_deterministic_parent TOTAL = 197 (my earlier independent count: 197)"), and
I verified the worst case by hand — `ar-run-masa-hook-correctable-masa` has 14 provenance rows whose
`ts` (19:05–19:10:30) all precede its first dispatch `ts` (19:10:39), so under K1's literal rule all 14
are orphaned. **Helper note:** the producer's `tied_nodes` total is 2812; mine (dispatch-only) was 332 —
the two count different classes, and K1 does not pin which. **Attribution: 助手.**

### T4 · thin-declaration hazard (K3) — **BROKEN (the hazard is real)**

`passed/declared` reverses `passed` on real rows. Strict cross-run pair, exact Fractions:
```
$ /usr/bin/python3 a2_k3_ids.py
   A: run=ar-run-masa-casus-irreducibilis-real-form id=K4 passed=6 declared=7 frac=6/7
   B: run=ar-run-k1-multisite                    id=C1 passed=4 declared=4 frac=1
   by passed A>B; by fraction A<B  -> ranking reverses
```
The weak in-run form (same PASS, one fewer declaration) holds in exactly 3 runs, which I converged on
**after correcting my own instrument** (see §5 E2):
```
$ /usr/bin/python3 a7_reversal.py
STRICT_REVERSAL_RUNS (passed_A>passed_B AND frac_A<frac_B)  n=0        # no within-run strict reversal
WEAK_REVERSAL_RUNS  n=3
   casus-irreducibilis-real-form  A id=K4 6/7  <  B id=K3 6/6=1
   elim-multiplicity-along-locus  A id=E1 5/6  <  B id=E4 5/5=1
   numeric-route-excess-diagnosis A id=N2 6/7  <  B id=N4 6/6=1
```
The landed `tree.py` correctly refuses to rank by the fraction (`claim_score` carries `frac` but
docstrings say "never an ordering key") — **HELD** so far, pending `replay.py`. **False verdict if a
policy ranks by the fraction:** *"this policy discovers higher-quality claims"* when it is merely
declaring fewer channels. **Attribution: 助手** (a lossy ordering key).

### T5 · the teeth, re-run my own way — **HELD via the CLI; the unit-test file had not landed**

I drove the teeth through the CLI, not through the producer's tests:
```
$ python3 scripts/replay.py selftest                      # rc=0
calibration fanout  got best=5 N=2 rounds=3 V=7  expected ... -> OK     # calibrated on a known answer
calibration stop    got best=0 N=0 rounds=0 V=0  expected ... -> OK
calibration prefix-only: same_V=True same_revealed=True -> OK
$ python3 scripts/replay.py sweep --b1 1 --b2 2 --kbar "1,2,4,8,16"
  kbar  max(1,kbar)   coeff_true  coeff_named  prefers_more_attempts
     1            1            1            1    True     <-- the non-firing sibling (agree at k=1)
     2            2            0          3/2    False    <-- signs disagree from here on
     4            4         -1/2          7/4    False
crossover (governing): flip at kbar = 2 ; crossover (K4-named form): 1/2  <- the reciprocal; a defect
$ python3 scripts/replay.py pair --run <cert-attack>      # rc=0
named-but-unrecorded id ignored: ['node-that-was-never-recorded'] ; same V: True ; same revealed set: True
$ python3 scripts/replay.py compare --run <cert-attack>   # rc=0, incumbent protected
incumbent serial mean=-5 ; winner stop mean=0 ; adopted True ; refused ['fanout'] ; POOL BIAS line printed
```
So the K4 tooth (sign table), the K5 tooth (pair), the K7 tooth (refused `fanout`), and the K10 tooth
below all fire. `scripts/tests/test_replay.py` had **not landed**, so the *unit-level* versions of these
teeth are **UNDECIDED — a `SKIP`, stated in words, not a pass.** Two structural remarks stand regardless:
- **K2's agreement tooth cannot bite.** `record_tree` obtains its nodes by calling `reconstruct` and
  serializing them (`record_tree` body: `rec = reconstruct(run_dir)` then writes `rec["nodes"]`), so the
  recorded tree is a serialization of the reconstructed tree. The module's own docstring claims they are
  "two different reads of two different files" and that agreement from one function "would be a tautology
  and worth nothing" — yet that is exactly the construction. `cmd_tree --check` therefore can only fail
  if the logs change *after* a write, never for the reason it names. **Attribution: 助手.**
- **A single-run `compare` adopts the null policy.** On `ar-run-masa-certificate-attack` at `b1=1,b2=2`,
  `stop` (V=0) beats every real policy and is `adopted: True`. This is the objective behaving exactly as
  written (the attempt penalty dominates), not a bug — but it is the concrete face of *"the sweep's
  optimum is a declaration of the objective's bias"*, and any R.md sentence that calls the winner "the
  better policy" without the β's must be read against it. Not a defect; flagged for the lead's adjudication.

### T6 · the pool-bias line on every comparison (K8) — **HELD**

I tried to produce a comparison that omits it and could not. `_print_pool_bias()` is called on every
comparison path — `cmd_compare`, `cmd_sweep`, `cmd_pair`, `cmd_propose`, `cmd_adopt` (on both the
success and the `ReplayError` branch) — and `POOL_BIAS_LINE` is also returned as `boundary_line` in the
`compare` dict and written into the proposal/adoption JSON. The two paths that do **not** print it
(`corpus`, `tree`, `rounds`, `predicts`) report no comparison, so K8's "whenever a comparison is
reported" is met. Printed evidence: the `sweep`/`pair`/`compare`/`adopt` transcripts in T5 and T8 all
end with the line. **A `SKIP`-free HELD.**

### T7 · the gate resolution (K11) — **BROKEN**

`check_docs.py` and `check_guards.py` reds confirmed, and two further facts the criterion omits:
```
$ /usr/bin/python3 scripts/check_docs.py ; echo rc=$?      # rc=1
FAIL -- 3 inconsistency(ies): SKILL.md 176>130; description 2226>1700; WORKFLOW.md 831>820
$ /usr/bin/python3 scripts/check_guards.py ; echo rc=$?    # rc=1
the pointer aimed at a workspace that does not exist       REFUSED  exit=1
stale case: 'workflow/ledgers.md' not found in SKILL.md          <-- and it STOPS here
```
**(i) the guard suite aborts.** `check_guards.py` raises `SystemExit("stale case: …")` inside the fault
of **case 2**, before any `rollback`, so cases 3–12 and all ledger/fork cases never run. Measured: the
transcript holds **1** "REFUSED/NOT CAUGHT" line while the file declares **12** `CASES` (17 guards
including the ledger and fork cases). K11's "fails **one** stale case" reads as a small red; the actual
blast radius is that **1 of 17 guards is demonstrated.** **Attribution: 阈值/助手.**

**(ii) there is a THIRD red K11 does not name.** `RELEASING.md` §3 lists `ledger.py check` as a gate
item, and it is red — caused by the unit's **own** open event:
```
$ /usr/bin/python3 scripts/ledger.py check ; echo rc=$?     # rc=1
FAIL -- 1 ledger problem(s): runs/README.md is stale: run `index --write`
$ ... registry open ids NOT present in runs/README.md: ['2026-09-27-dream-rsi-replay']
```
K11 enumerates only two reds. The gate's red count at freeze is **three**. **False verdict: *"the gate
has exactly two reds and both are the declared ones."*** **Attribution: 助手** (the red inventory is a
lossy digest).

*(Not yet resolved: the producer had landed no doc movement at the time of writing, so P4 remains open.)*

### T8 · scope & K10 — **HELD on the tooth, WEAK in substance** (criterion under-specification, 助手)

Nothing landed presents the engine's pool as comparable to the paper's, so no scope violation exists yet.
The K10 tooth fires as written:
```
$ python3 scripts/replay.py propose --out D --name fanout --run <r>   # rc=0 ; writes proposal.json
$ python3 scripts/replay.py adopt   --out D --run <r>                 # rc=2
REFUSED: adoption requires a ratification record; a machine may propose but may not write the contract.
```
But the tooth only tests the **absence** of a ratification file. A machine can supply its own:
```
$ python3 scripts/replay.py ratify --out D --by "a-machine" --note "no human here"   # rc=0
$ python3 scripts/replay.py adopt  --out D --run <r>                                  # rc=0 -> adopted.json
```
And `adopt` writes `adopted.json` **into `--out`** (schema `ar.replay-adoption.v1`) — it never touches
`SKILL.md`/`WORKFLOW.md`/`templates`, so the clause "a proposal may never write the contract directly"
is *vacuous*: nothing in this path can write the contract, ratified or not. So the human gate is
**documentary, not enforced** (K10 gives no path/schema/verifier for the ratification, and `ratify` is an
open CLI verb). **False verdict: *"a machine cannot write the contract."*** The two other live criterion
gaps stand: **K7's pool mean is undefined-by-the-criterion on the 3 empty-`best` runs** (see D3), and
K10's ratification class is unstated (S3).

### T9 · the contracts the gate checks — **BROKEN (predictive; the bite is proven)**

Adding the files the port owes trips checks in predictable, non-cosmetic ways. Bite proven with the
gate's **own** machinery:
```
$ /usr/bin/python3 a4_layout.py
init creates tree.jsonl? -> False
baseline run-layout block        promised=14  offending=[]
with `  tree.jsonl` (2-space)    promised=15  offending=['tree.jsonl']   -> check_docs would FAIL: True
with `    tree.jsonl` (4-space)  promised=14  offending=[]               -> invisible to check_layout
with `  NEXT_STEP.md` (whitelist) offending=[]                            -> quiet (whitelisted)
with `  progress.log` (init creates) offending=[]                         -> quiet (control)
```
- **K2 forces a `tree.jsonl` row into `WORKFLOW.md`'s run-layout block; `Run.create` does not create
  `tree.jsonl`** (`scripts/arlib/state.py`), so `check_layout` will print *"docs promise `tree.jsonl` in
  a run directory but init does not create it"*. This is the same class as the guard's own case
  ("a promise about a run file init does not create", `check_guards.py` case 8). **Non-firing siblings
  printed:** the identical row indented 4 spaces is invisible to the check (the "hide it from the
  checker" hole the checker's own docstring warns about), and `NEXT_STEP.md` is whitelisted. The escape
  is to edit `Run.create` — which sits in `scripts/arlib/**`, the tree **standing-order §3 rule 8
  forbids editing** (see D10).
- **New scripts under `scripts/**` are scanned for hardcoded home paths** (`check_portability`,
  `HOME_PATH_RE`). `tree.py` is clean today (`grep -nE "/home/|/Users/" tree.py` → none), but any
  fixture or default corpus root spelled `/home/kanghelyu/...` in `replay.py` or `test_replay.py` fails
  the gate. Measured: re-running `check_docs.py` with `tree.py` present changes nothing (`rc=1`, same 3
  budgets) — the portability check is quiet **only because** the file avoided the pattern.
- **A new `ar replay` subcommand must be documented** in `SKILL.md`/`WORKFLOW.md`/`workflow/*.md`/
  `README.md`/`references/protocol.md` (note `references/replay.md` is **not** in `DOCS`), else
  `check_cli` prints *"subcommand `ar replay` exists but is not documented"*.

**Materialized while I wrote this.** By 14:56 the producer had edited `scripts/arlib/cli.py` and
`scripts/arlib/state.py`, and **both predicted breaks appeared**:
```
$ python3 scripts/check_docs.py ; echo rc=$?      # rc=1, now FOUR problems
FAIL -- 4 inconsistency(ies):
  - subcommand `ar replay` exists but is not documented          <-- NEW, the target-9 break
  - SKILL.md is 176 lines, over the 130-line budget ...          (the 3 freeze reds)
$ git status --porcelain
 M scripts/arlib/cli.py        M scripts/arlib/state.py         <-- edits to the forbidden tree
```
The `tree.jsonl` layout hazard was **real**, and it was resolved by editing `Run.create` in
`scripts/arlib/state.py` to create `tree.jsonl` and call `record_tree` (so my `a4` now prints
`check_docs would FAIL: False` for the 2-space row). That resolution required the edit the **standing
order forbids** — so finding **D10** is no longer hypothetical: the port *has* modified
`ARL/scripts/arlib/**`, and no doc row is on disk yet either. `R.md`, `references/replay.md` and
`scripts/tests/test_replay.py` remain absent.

---

## 3. Defects in the criterion itself (not in the producer's file)

**D1 · the criterion in force is self-contradictory — 助手.**
`STATE` line 1 still carries `CRITERION-SHA 107e4a083f699b0a` (Q.md); the phase-2 block appended later
says "CRITERION IN FORCE: Q2.md `365e39824698505a`". My own brief says Q.md "is the criterion in force".
Two frozen shas, one STATE field. **False verdict: *"both members audit against the same frozen text."***
Materialized harm: `tree.py` implements Q.md's K3 and omits Q2's `unscored` field (0 occurrences).

**D2 · `Q2.md` is a sixth file in the records folder — 助手 (protocol).**
The protocol says "**No fifth file**"; standing-order §2 says the folder holds `Q.md/R.md/A.md/STATE`
plus the members' sub-dirs. `Q2.md` is a second freeze written **after the first dispatch** — the very
"criterion fitted to the result" hazard the order-of-operations rule ("criterion → hash → STATE →
dispatch") exists to prevent. The lead's defence (before any claim) is recorded; the deviation is still
the deviation. **False verdict: *"the criterion was frozen once and never moved."***

**D3 · Q2's `unscored` repair creates a vacuous `best` — 数学.**
K3 (Q2) excludes `declared==0` nodes from the tree's `best`. Three runs have **every** claim unscored:
```
$ /usr/bin/python3 a5_unscored.py
RUNS_WHERE_ALL_CLAIMS_UNSCORED (=> best = max over EMPTY SET) n=3
   ['ar-run-masa-math-klocal-per-term-charge',        # 1 claim, all declared=0
    'ar-run-masa-pair-locus-finer-axis-grid',         # 6 claims, all declared=0
    'ar-run-masa-region-certificate-reimplementation-exact']  # 6 claims, all declared=0
```
For these the tree's `best` is a maximum over an **empty set**, and `V = best − β₁N + …` is then
undefined; K3/K4/K7 do not say what happens. The repair introduced a clause "whose quantifier can be
vacuous" — precisely what Q §5 names as a refutation of the criterion. **False verdict: *"the evaluator
scores every tree and the pool mean is well defined"*** while 3 of 376 trees have no `best` and the K7
pool mean is undefined. (Under Q.md's original K3 those runs scored 0 — defined; so **Q2 traded one
defect for another**.)

**D4 · K3's / §0.1's "three runs" is the wrong member count — 助手.**
Q2 K3: "measured present in the corpus in **three** runs". The class — *a claim with `declared==0`* — is
larger; the member set is **five** runs:
```
$ /usr/bin/python3 a5_unscored.py
RUNS_WITH_ANY_UNSCORED_CLAIM  n=5
   ['ar-run-masa-class-forcing-audit', 'ar-run-masa-f3-covariant-replacement',
    'ar-run-masa-math-klocal-per-term-charge', 'ar-run-masa-pair-locus-finer-axis-grid',
    'ar-run-masa-region-certificate-reimplementation-exact']
```
The two the criterion omits each carry a claim `C5` with `passed=0 declared=0 capped` beside scored
claims (`class-forcing-audit`: C1 7/7 … C5 0/0; `f3-covariant-replacement`: C1 6/6 … C5 0/0). The
lead's instrument filtered on "*best-scoring* claim has declared≤2", a filter that silently drops runs
where an unscored claim is not the best one — a lossy digest, exactly the defect the standing order's
rule 2 names. **False verdict: *"every unscored node in the corpus is named."***

**D5 · K11's red inventory omits `ledger.py check` — 助手.** (See T7(ii).) The gate red count is 3, not 2.

**D6 · K11 understates the guard red — 阈值.** (See T7(i).) "one stale case" ⇒ suite aborts, 1/17 guards.

**D7 · K1's "non-empty tree" and "node total" are not pinned — 阈值.**
"≥370 of 382 yield a non-empty tree" is satisfied at 372 (all-three-sources) **or** 376 (any row) — the
required member set to name differs (10 vs 6). Likewise P1's "≥6000 nodes" is satisfied without saying
whether the root counts: the lead reports **6394** (raw rows), the producer's `corpus_report` reports
**6776** (roots included). Both pass, so no verdict turns on it — but two honest instruments report
different numbers for "the node total".

**D8 · K5's tooth covers one of the three cases DISPATCH §7(2) names — 助手.** (See T2.)

**D9 · K2's agreement is tautological as built — 助手.** (See T5.) The criterion demands an agreement
test between two objects that the implementation derives from one function.

**D10 · the standing order and the dispatch contradict each other — 助手 (governance).**
Standing-order §3 rule 8: "**Never edit** … `ARL/scripts/arlib/**`." DISPATCH §6 assigns the producer
`scripts/arlib/tree.py` and `scripts/arlib/replay.py`. The producer has already created
`scripts/arlib/tree.py`. Either the rule does not mean what it says, or the port is out of contract.
**False verdict: *"the standing order is respected."*** (For the lead to adjudicate — the standing order
"overrides the protocol wherever the two touch the same question.")

---

## 4. Four-way attribution table

| id | defect | class |
|---|---|---|
| D1 | criterion in force self-contradictory (STATE header vs phase-2 block) | 助手 |
| D2 | `Q2.md` = sixth file / second freeze after dispatch | 助手 |
| D3 | Q2 `unscored` ⇒ `best` over empty set on 3 runs ⇒ V undefined | 数学 |
| D4 | K3/§0.1 "three runs" (member count 5) | 助手 |
| D5 | K11 omits the `ledger.py check` red | 助手 |
| D6 | K11 "one stale case" understates (suite aborts, 1/17) | 阈值 |
| D7 | K1/P1 "non-empty tree"/"node total" unpinned (6 vs 10; 6394 vs 6776) | 阈值 |
| D8 | K5 tooth covers 1 of 3 adversarial cases | 助手 |
| D9 | K2 agreement tautological (`record_tree` = `reconstruct`) | 助手 |
| D10 | standing-order rule 8 vs producer owning `scripts/arlib/**` | 助手 |
| T1 | K4 coefficient `β₂−β₁/k̄` wrong (9/24 flips; lead's own calibration dissents) | 数学 |
| T3 | `tree.py` claim node id = semantic `c:{id}` ⇒ member set drops rows (2 runs) | 助手 |
| T4 | `passed/declared` reverses `passed` on real rows (hazard real) | 助手 |
| T9a | `tree.jsonl` row ⇒ `check_layout` red unless `Run.create` changes | 助手 |
| T9b | `ar replay` wired without documentation ⇒ live `check_docs` red | 助手 |
| T8 | K10 self-ratification succeeds; contract-write clause vacuous | 助手 |
| T2 | K5's tooth covers 1 of the 3 adversarial cases (implementation closes it) | 助手 |

Only **two** defects are **数学** (D3, T1) — and T1's producer-side handling is correct; the rest are
instrument/expression — consistent with the campaign's experience that most real failures are 助手, not
mathematics.

---

## 5. My own instrument errors (reported, not buried)

**E1 — mislabelled print, cosmetic.** `a2_k3_ids.py` printed `frac=6/1` for the reversal pair A
(`"%s/1=%s" % (a[3],a[6],a[3],a[3]/a[6])`) — the label should read `6/7`; the *value* (0.857) and the
verdict are unaffected. Fixed in `a7`.

**E2 — a broken reversal detector, which changed a headline number.** `a6_extra.py` reported **60** runs
where "PASS-rank ≠ FRACTION-rank". That is **wrong**: my `by_frac` argmax broke *fraction ties* (many
claims are `6/6 = 5/5 = 1.0`) by list order, so it flagged ties as reversals. Rewriting with an explicit
strict test in `a7_reversal.py`: strict within-run reversals = **0**, weak reversals = **3**. Consequence:
I **retract** the "60" and confirm the lead's P3 count of 3 is correct. No conclusion of mine rests on
E2's number.

**E3 — a check that could not bite (my own).** `a1`'s "union == raw sum" lossy-digest probe assigned a
unique ordinal to every row, so by construction it could never detect a collapse (`RUNS_WHERE_UNION <
RAW_SUM 0` — a tautology). I built the biting version as `a2` (semantic-id collisions), which is where
the 304 duplicate provenance-artifact and 3 duplicate-claim-id cases surface. Reported so the tautology
is not read as agreement.

**E4 — no error, recorded for calibration.** Before trusting `a3`'s "no deterministic parent" count I
opened `ar-run-masa-hook-correctable-masa` and printed its raw `ts` values, confirming its 14 provenance
rows genuinely precede all dispatch rows (so the count is not a string-compare artefact); the producer's
independent `tree.py` then returned the same **197**, a genuine cross-instrument hit.

**E5 — path scoping.** Every grep above is scoped to a named file or `scripts/arlib/tree.py`; none of my
commands counts my own scratch files, and `../masa-tbd/` was neither read nor cited.

---

## 6. Per-assertion verdicts on the producer's landed artefacts

Only `scripts/arlib/tree.py` sha16 `6ab29dff2db1f2fe` had landed.

| # | assertion (in the landed material) | verdict | evidence (command) |
|---|---|---|---|
| P1 | `.corpus_report` yields 376 non-empty / 6 empty, and the 6-named set | **对** | `a8`: run_count=382 non_empty=376 empty=6; set == my `a1` set |
| P2 | `no_deterministic_parent` total = 197 | **对** | `a8`: 197 == my independent 197 |
| P3 | claim `score` = count of PASS over the eleven channels; `frac` never an ordering key | **对** (for tree.py) | `a2`: channel member set == K3's 11; `claim_score` returns `frac` but no caller orders by it |
| P4 | node carries every K1 field | **对** | `T.NODE_FIELDS` == K1's list (+`frac`) |
| P5 | `member_set` is a set of node ids, from which nothing is dropped | **错** | `a8`: `member_set` is a **list**; pair-locus `len`=14 `distinct`=12; `c:S1` ×3 |
| P6 | "the recorded and reconstructed tree are two different reads … agreement from one function would be a tautology" | **错** | `record_tree` body calls `reconstruct`; `a8` live test on a scratch copy: recorded ids == reconstructed member set, always |
| P7 | node carries Q2's `unscored` field | **错** (against Q2) | `a8`: `'unscored'` occurs 0× in `tree.py`; absent from `NODE_FIELDS` |
| P8 | the module's claim "relative to K2: run-layout row" is landable without a gate red | **错** | `a4`: the 2-space `tree.jsonl` row fires `check_layout`; `Run.create` does not create it |

**`scripts/arlib/replay.py` sha16 `526f4639e118b35c` and `scripts/replay.py` sha16 `bc815eb0f0b5deed`:**

| # | assertion | verdict | evidence |
|---|---|---|---|
| P9 | `V = best − β₁N + β₂N/max(1,k̄)`, exact `Fraction`, no float | **对** | `evaluate` builds `Fraction`; `selftest` V=7 for a hand case; no `float`/`evalf` on the verdict path |
| P10 | prints the volume coefficient **and** the crossover | **对** | `sweep` table prints `coeff_true` and `coeff_named`; "crossover (governing): flip at kbar = 2" |
| P11 | the coefficient K4 names is used as governing | **对** (criterion defect flagged) | `crossover` returns `governing_flip_kbar=2`, `criterion_flip_kbar=1/2  <- the reciprocal; a defect` |
| P12 | prefix-only: no credit for an un-taken branch | **对** | a9 (a)/(b)/(c) probes; `pair` ghost ignored |
| P13 | incumbent protected; strictly worse challenger refused | **对** | `compare`: `refused ['fanout']`, incumbent in set, `incumbent_mean=-5` |
| P14 | K10: adoption without ratification refused with non-zero status | **对** (tooth only) | `adopt` → `rc=2`; but self-ratify → `rc=0` (T8) |
| P15 | Q2's `unscored`: excluded from `best`, named in words | **错** (against Q2) | `replay.py` `best = max(..., default=0)`; `unscored` 0× in `tree.py` |
| P16 | the recorded-vs-reconstructed agreement is an independent check | **错** | `record_tree` calls `reconstruct` (T5) |

**Gate state at the moment of writing** (`python3 scripts/<check>.py`; the criterion's K11 wants green):
`check_docs.py` **rc=1** (4 problems: undocumented `ar replay` + the 3 freeze budgets) · `check_guards.py`
**rc=1** (aborts, 1/17 guards) · `ledger.py check` **rc=1** (stale index). `write_agents.py --check` and
`check_shared.py` are **rc=0**. So the gate is red in at least **5** distinct ways, not the 2 K11 names.

**Not yet checkable (no artefact):** `scripts/tests/test_replay.py` (the unit-level teeth), the K11 doc
movement (P4), `references/replay.md`, and every `R.md` clause — `R.md` had not landed. These are
**UNDECIDED**, not passed.

**What this run's attack could not do:** no `test_replay.py`, no `references/replay.md`, no `R.md`, no
K11 doc movement. Everything else in DISPATCH §7 was exercised on landed material. The defects the
producer or the lead must act on before adjudication are: the **two-criterion conflict** (D1) which has
already produced an unimplemented Q2 clause (P7/P15), K4's wrong coefficient (T1/D-T1), the unscored
member count (D4), the K11 red inventory (D5/D6), and the **standing-order §3 rule 8 breach** (D10,
materialized in `state.py`/`cli.py`).

---

## 7. Re-filing against `Q3.md` sha16 `5ef8eb8623e82c50` (the criterion now in force)

The lead adjudicated §1–§6, froze `Q3.md`, and ruled D10 (the standing-order rule 8 conflict does **not**
bind this unit; what binds it is the engine's release process, with the touched modules named). Per the
brief, every verdict below is stated **against Q3**. Newly landed since §6: `scripts/tests/test_replay.py`
sha16 `a5a94b19e8710021`, `WORKFLOW.md` `3e6173b92e550759`, `workflow/laziness.md` `d6b1103fd943383a`,
`scripts/replay.py` `cabdf20013f7561a`. **Unchanged and still material:** `scripts/arlib/tree.py`
`6ab29dff2db1f2fe`, `scripts/arlib/replay.py` `526f4639e118b35c`. `R.md` and `references/replay.md` are
**absent**.

### 7.1 Re-filed verdicts

| Q3 clause | verdict vs Q3 | evidence |
|---|---|---|
| K4 (`β₂/max(1,k̄)−β₁`) | **HELD** | `test_replay.py` K4 tooth passes and its weakened sibling fires; `sweep` prints `coeff_true`/`coeff_named`. My old "9/24" count is **not** quoted as the defect's size, per Q3. |
| K3 fraction prohibition | **HELD** | K3 tooth + firing weakened sibling (`weakened_score_by_fraction`). |
| K5 prefix-only | **HELD** | K5 tooth + firing weakened sibling (`evaluate_fetching`, a genuine frontier-bypassing evaluator). |
| K7 incumbent protection | **HELD** | K7 tooth + firing weakened sibling. |
| K8 boundary line on every comparison | **HELD** | K8 tooth + firing weakened sibling. |
| K10(i) refusal without ratification | **HELD** | `adopt` → `rc=2`; K10 tooth + firing weakened sibling. |
| K11 WORKFLOW budget | **HELD (closed by movement)** | `WORKFLOW.md` 831→**813** ≤ 820; 25 of 26 changed lines appear verbatim in `workflow/laziness.md`, the 26th is an **edit** (see E6), nothing deleted. |
| K11 `ar replay` documented | **HELD (closed)** | `check_docs` no longer reports "subcommand `ar replay` exists but is not documented". |
| K11 `tree.jsonl` row + init | **HELD (closed)** | row at `WORKFLOW.md:193`, 2-space, in the layout block; `Run.create` now creates it → `check_layout` green. |
| **K3 `unscored` field** | **BROKEN** | `claim_score` keys = `[declared, failed, frac, passed, score, skipped]` — no `unscored`; `NODE_FIELDS` lacks it; `grep -c unscored` over `tree.py`/`replay.py`/`scripts/replay.py` = **0**. False verdict: *"the policy avoids low-scoring work"*. |
| **K3 pool exclusion of all-unscored runs** | **BROKEN** | `grep "excluded from the pool"` = 0; `evaluate` still `best = max(..., default=0)`. The 3 all-unscored runs are still scored with `best=0`. False verdict: *"the policy was evaluated on the whole corpus"*. |
| **K7 collision-free key + per-run collision count** | **BROKEN** | `_node_id` claim branch still `c:{row.get('id')}`; `"collision"` absent from `tree.py`; the real corpus still collides in **2** runs (`independent-lean-audit` → `c:A1,c:A2`; `pair-locus-finer-axis-grid` → `c:S1`), 6 rows over 4 distinct ids each. |
| **K9 K3'/K3'' teeth** | **BROKEN** | `test_replay.py` has no unscored-node tooth and no all-unscored-run tooth (grep `unscored` = 0 in the test file). |
| **K9 K10(ii) tooth** | **BROKEN** | `test_replay.py` exercises only the absence half; and `ratify(by='a-machine')`→`adopt` **succeeds** (`adopt` never reads `by`), while `R.md` is absent so the "say in words only that a record exists" escape is not taken. |
| **K2 agreement is not tautological, or is stated as such** | **BROKEN / UNDECIDED** | `record_tree` still serialises `reconstruct`'s output (`tree.py` unchanged); the test's 3-route check has a real independent leg, but the recorded leg is the tautology Q3 names, and no sentence calls it tautological (R.md absent). |
| K11 SKILL.md budget (176>130) | **BROKEN** | unchanged; `SKILL.md` still 176 lines. |
| K11 description budget (2226>1700) | **BROKEN** | unchanged; description still 2226 chars. |
| K11 `check_guards` | **BROKEN** | still aborts at the stale case after demonstrating one guard. |
| K11 `ledger.py check` | **BROKEN** | still `rc=1`, `runs/README.md is stale`. |
| K11 `references/replay.md` resolves | **BROKEN (transient)** | `check_docs` now: *"WORKFLOW.md names `references/replay.md`, which does not exist"* — clears only when the file lands. |

**Net movement on the gate:** `check_docs` went 4 problems → 3 (WORKFLOW budget closed by movement, `ar
replay` documented), but a new dangling-pointer red appeared, so `check_docs`/`check_guards`/`ledger` are
**all still rc=1**. The producer's remaining work against Q3 is concrete and named above.

### 7.2 Criterion-text defect found in Q3

**D11 · K9's sentence is truncated — 助手.** `Q3.md:182–183` reads "each tooth must be shown to FAIL on
the weakened input and to be QUIET on the" and stops — the object ("true one"/"true input") is missing,
so the second half of the tooth condition is unstated. Low severity (K9 is otherwise clear from Q2), but
it is a frozen-text defect and Q §5 says a clause that cannot be discharged as written must be reported,
not silently repaired. Evidence: `sed -n '181,184p' Q3.md`.

### 7.3 Additions to my own instrument errors

**E6 — a9's moved-line check gave a false positive on an *edited* line.** My extractor
(`git diff -U0` deletions vs the moved text) reported "1 of 26 lines not found". Inspecting the diff shows
the line was **edited in place**, not moved: `-| \`scripts/tests/\` | the four suites … |` became
`+| \`scripts/tests/\` | the five suites … (\`test_replay.py\`) |` at `WORKFLOW.md:809`. So K11's "nothing
deleted" holds; my checker simply conflates *edited* with *moved*. No verdict of mine rests on the false
positive, and the corrected conclusion (25 moved + 1 truthful edit, 0 deleted) is the one filed.

**E7 — cosmetic.** `test_replay.py` defines `_raises` twice (lines 58 and 191); the first is dead. Not a
defect of the contract, noted so it is not mistaken for one.

**Scoreboard against Q3 (final):** HELD 9 · BROKEN 9 · UNDECIDED 1 (K2, pending `R.md`'s one sentence).
The three land-bearing gaps are **K3's `unscored`/pool-exclusion**, **K7's collision keys**, and the
**K9 teeth for both** — all traceable to `scripts/arlib/tree.py` and `scripts/arlib/replay.py` having last
changed before `Q3.md` existed.

---

## 8. Post-erratum note (not a re-filing): `ERRATUM-Q3.md`, and a pre-audit of `references/replay.md`

The lead issued `ERRATUM-Q3.md` sha16 `6e1f79a08d1c312d`, part of the criterion in force with `Q3.md`.
It restores K9's truncated second half: *each tooth must be shown to FAIL on the weakened input and to be
QUIET on the **true one***. I verified it by reading it (`cat ERRATUM-Q3.md`) and it matches my D11
verbatim; no further verdict of mine turns on K9's second half having been absent, since every tooth I
checked in §7 had *both* halves demonstrated (a firing weakened input **and** a quiet true input). D11 is
therefore **closed**, and `Q3.md` is unedited per §5 of the erratum — my §7 verdicts stand.

**`references/replay.md`** (`4656d39978c780c4`, 174 lines) landed 15:02 and is the deliverable's prose.
It is **good where it exists** — §9 states all four S4 disclaimers, §4 works the K4 algebra correctly,
§5 states the pool boundary and K8, §6 discloses the derived rounds, §5 records "recorded but not yet
revealed" (the case K5's tooth omits). But it is **one pass behind Q3**, in the same three places the code
is, plus one false sentence:

| doc claim | verdict | evidence |
|---|---|---|
| §2: "The recorded and the reconstructed tree are two **different reads of two different files**, which is the only reason comparing them is worth anything" | **错 (false as built)** | `record_tree` calls `reconstruct` and serialises its nodes (`grep -A2 "def record_tree" tree.py`); Q3 K2 names exactly this as the defect. The sentence asserts the independence Q3 forbids asserting. |
| §2: node id `c:<claim id>` for a claim | **错 vs Q3 K7** | that is the colliding key; `collision`/`ordinal` occur **0** times in the doc |
| §3: score, `SKIP`, fraction prohibition | **未定/incomplete vs Q3 K3** | `unscored`/`excluded` occur **0** times; the pool rule is absent |
| §8: gate (a) no-worse + (b) a ratification record | **未定 vs Q3 K10(ii)** | `attributable`/`machine may not` occur **0** times; the doc says "the ratification is recorded" without the attributability half |
| §4: heading "A defect in the criterion **as frozen**", quoting `Q.md`'s `b2 − b1/kbar` | **stale framing** | true of `Q.md`; but the criterion in force is `Q3`, whose K4 states the correct `β₂/max(1,k̄) − β₁` — the doc reads as if the live criterion still carries the error |
| §9: "the pool here is 382 trees of ≤ 31 nodes" | **对 but note** | the code evaluates over `corpus_dirs` = 382 (including 6 root-only); Q3 K3's pool rule (exclude the all-unscored runs, and 372/376 non-empty) is not yet in force in the code, so "382" is currently what runs, not what Q3 wants |

None of these is a new *criterion* defect — they are the doc half of the same producer-side pass the lead
has already dispatched. Recorded here so it is fixed with the code in one pass.

**One governance note, not re-litigated.** The records folder now holds `Q.md`, `Q2.md`, `Q3.md`,
`ERRATUM-Q3.md` beside `STATE` — the protocol's "no fifth file" family (my **D2**). The lead has ruled
that keeping the superseded texts is the record of what each dispatch was made against; I record the
observation and do not contest it.

**My own instrument errors in §8:** none new. E6/E7 stand from §7.3.

---

## 9. Re-filing against `Q3.md` sha16 `5ef8eb8623e82c50` + `ERRATUM-Q3.md` sha16 `6e1f79a08d1c312d`

The producer landed a pass **after** my §7/§8 read — mtimes `15:19`–`15:31`. Every number below is
re-derived at this sha set; where a §7/§8 number disagrees, **this section supersedes it**. Per-verdict
I name the artefact sha I read.

| artefact | sha16 **read now** | sha16 in §7/§8 |
|---|---|---|
| `runs/2026-09-27-dream-rsi-replay/Q3.md` | `5ef8eb8623e82c50` | same |
| `runs/2026-09-27-dream-rsi-replay/ERRATUM-Q3.md` | `6e1f79a08d1c312d` | same |
| `runs/2026-09-27-dream-rsi-replay/R.md` (48871 B) | `e9ecadb3ae31bfd8` | `…` (45867 B) |
| `runs/2026-09-27-dream-rsi-replay/STATE` | `1d02c66e133ec5de` | — |
| `scripts/arlib/tree.py` | `b1a5d89d0f348aaa` | same |
| `scripts/arlib/replay.py` | `63a193ce83f64c20` | `ed21c12f582bf82c` |
| `scripts/replay.py` | `62e28e154ab85e99` | `7468cb79a19dd4ac` |
| `scripts/tests/test_replay.py` | `bf03ecc6b7a03588` | `d1b975036846b3ac` |
| `references/replay.md` (223 lines) | `92a0f83953c0f5e6` | `4b985846ccdf5fa3` |

Engine interpreter: `/usr/bin/python3` (3.14.4, has sympy — the launcher's own probe). Tests are a
plain `unittest`-free script; run as `/usr/bin/python3 scripts/tests/test_replay.py`.

### 9.0 Scoreboard delta (this pass)

| target | §7 verdict | **§9 verdict** |
|---|---|---|
| (i) true `N`-coefficient printed | BROKEN (pre-Q3 code) | **HELD** |
| (ii) 10 excluded, named; pool prints 372 | BROKEN (code was at 379) | **HELD** |
| (iii) `record_tree` bites | BROKEN (tautological) | **HELD-as-declared** (still tautological; now said so) |
| (iv) new teeth fire-on-weakened / quiet-on-true | UNDECIDED | **HELD**, with one qualification (K3″) |
| (v) `references/replay.md` no unsupported sentence | UNDECIDED | **BROKEN** (one false number + one dangling pointer) |
| criterion "≤ 31 nodes" | §8 said "对 but note" | **BROKEN — false** (see 9.3; this reverses my §8) |

**Most lethal this round:** the frozen criterion's own boundary sentence — `Q3.md` line 229
"**372 trees of ≤ 31 nodes**" — is **false**: the largest reconstructed tree is **43** nodes. It is
copied into `R.md` line 684 and `references/replay.md` line 203 (there also as "382 trees", the wrong
pool size). Attribution **助手**: the number `31` is the *attempt-count* maximum, transplanted into a
sentence about *node* counts.

### 9.1 (i) The printed `N`-coefficient is the true `β₂/max(1,k̄) − β₁` — **HELD**

```
$ /usr/bin/python3 scripts/replay.py sweep
objective: V = best - b1*N + b2*N/max(1,kbar)   with b1=1 b2=2
coefficient of N (governs 'more attempts'): b2/max(1,kbar) - b1
K4 also names a coefficient 'b2 - b1/kbar'; it does not follow from the objective above and is printed beside the true one (see references/replay.md).
  kbar  max(1,kbar)   coeff_true  coeff_named  prefers_more_attempts
     1            1            1            1                   True
     2            2            0          3/2                  False
     4            4         -1/2          7/4                  False
     8            8         -3/4          15/8                  False
    16           16         -7/8          31/16                 False
crossover (governing): objective prefers more attempts iff b2 > b1*max(1,kbar); at b1=1,b2=2 the flip is at kbar = 2
crossover (K4-named form): 1/2  <- the reciprocal; a defect
```

Two independent checks: (a) `arlib.replay.volume_coefficient` returns `coefficient_true =
β₂/max(1,k̄) − β₁` and `coefficient_criterion_named = β₂ − β₁/k̄` as **separate** fields, and
`crossover(1,2)` returns `governing_flip_kbar = 2` (=β₂/β₁) and `criterion_flip_kbar = 1/2`
(=β₁/β₂); (b) the test's `tooth_crossover` requires the true coefficient to have the **same sign** as
`V(N+1) − V(N)` computed from the objective text itself — quiet on the true form, firing on the named
form. Both halves printed:
```
PASS  K4 tooth: true coefficient has the objective's sign
PASS  K4 tooth FIRES on the criterion-named form (weakened input)
PASS  K4: crossing is at kbar = b2/b1, not its reciprocal
```
The wrong form is printed *beside* the right one and is never the one used. **HELD.**

### 9.2 (ii) Excluded runs named as a member set with count; pool prints 372 — **HELD**

```
$ /usr/bin/python3 scripts/replay.py compare --corpus
pool size        : 372
...
POOL RULE: a run with no scored claim -- whether every claim is unscored (declared == 0) OR the run has no claim at all -- has an undefined `best` and is excluded from the pool, named as a member set and counted, so a policy is evaluated over the runs that have a scored claim. An unscored run is not a quality of zero (K3).
  excluded: 10 run(s) with no scored claim ['ar-run-masa-cubic-half-field-canonical', 'ar-run-masa-formal-pilot-small-inequalities', 'ar-run-masa-gap-algebra', 'ar-run-masa-math-klocal-per-term-charge', 'ar-run-masa-monotonicity-not-claimed', 'ar-run-masa-onebond-all-axes', 'ar-run-masa-pair-locus-finer-axis-grid', 'ar-run-masa-per-site-domination', 'ar-run-masa-region-certificate-reimplementation-exact', 'ar-run-masa-twosite-general-coupling']
```

I re-derived the member set from the raw run dirs with my own enumerator (not the module's
`corpus_report`), `~/attacker-dreamrsi/a11_pool.py`:

```
corpus dirs (workspace-*/ar-run-*): 382
-- runs with NO claim at all: 7
    ar-run-masa-cubic-half-field-canonical / -formal-pilot-small-inequalities / -gap-algebra /
    -monotonicity-not-claimed / -onebond-all-axes / -per-site-domination / -twosite-general-coupling
-- runs with claims where EVERY claim is unscored: 3
    ar-run-masa-math-klocal-per-term-charge / -pair-locus-finer-axis-grid /
    -region-certificate-reimplementation-exact
-- Q3 'five' member set (runs carrying >=1 unscored claim): 5
    ar-run-masa-class-forcing-audit  claims=6 unscored=1 all_unscored=False
    ar-run-masa-f3-covariant-replacement  claims=5 unscored=1 all_unscored=False
    ar-run-masa-math-klocal-per-term-charge  claims=1 unscored=1 all_unscored=True
    ar-run-masa-pair-locus-finer-axis-grid  claims=6 unscored=6 all_unscored=True
    ar-run-masa-region-certificate-reimplementation-exact  claims=6 unscored=6 all_unscored=True
TOTAL=382  kept=372  excluded=10  (= claim-less + all-unscored)
```

So the two routes **agree on the member set, not only the size**: `run_excluded` = "not any scored
claim", and the 10 dropped are exactly the 3 all-unscored + 7 claim-less. The two runs that *carry* an
unscored claim but also a scored one (`class-forcing-audit`, `f3-covariant-replacement`) stay **in** the
pool of 372 — so the "5" and the "10" are not in tension. Q3 §0.0 item 2's "member set … is **five** …
three of them *every* claim is unscored" is **confirmed member-for-member** at this sha. **HELD**, and
this closes the §7 item that the code was one pass behind (it was at 379 then). **The pool number is the
one thing that may still move under a later edit — see 9.6.**

### 9.3 (iii) Does `record_tree` genuinely bite — **still NO, by construction; now stated, which is the repair — HELD-as-declared**

`~/attacker-dreamrsi/a11_pool.py` prints, from `scripts/arlib/tree.py` `b1a5d89d0f348aaa`:
```
-- record_tree source: does it call reconstruct? --
   calls reconstruct(...): True
   docstring declares tautological: True
```
`record_tree`'s body is still `rec = reconstruct(run_dir)` then serialising `rec["nodes"]`. **The check
cannot fail** — that is a structural fact and no edit short of a second, independent writer can change
it. What *did* change is the honest one: the docstring now says so in words — *"Its agreement with the
reconstruction is tautological, and carries nothing … a check between them cannot fail and is therefore
not evidence… This is said here rather than presented as agreement because a check that cannot fail,
presented as evidence, is the defect K2 names."* — and `references/replay.md` §2 repeats it.
The **only** independent route is route C in `test_replay.py`, which builds the key set from the raw
`dispatch.jsonl`/`provenance.jsonl`/`claims.jsonl` row counts **without calling `tree.py`**:
```
PASS  K2: three routes agree on the node-id member set
```
That route *does* bite: it hard-codes `d{i:04d}`/`x{i:04d}`/`c{i:04d}:{id}`, so any change to
`_node_id` that broke the convention, or any row `reconstruct` dropped, would make the three sets
disagree. **Verdict: the claim "record_tree bites" would be BROKEN; the claim Q3 actually makes —
"its agreement is tautological, and the independent route is the row-count one" — is HELD.**

### 9.4 (iv) The new teeth fire on the weakened sibling and are quiet on the true input — **HELD, one qualification**

Full suite at `bf03ecc6b7a03588`, `rc=0`, **32 PASS / 0 FAIL**:
```
$ /usr/bin/python3 scripts/tests/test_replay.py; echo $?
...
PASS  K3' tooth: an unscored claim and a declared-but-zero claim do NOT share a best
PASS  K3' tooth FIRES when an unscored claim is scored as zero (weakened input)
PASS  K3': the report names the unscored node in words
PASS  K3'' tooth: no-scored-claim runs (all-unscored and claim-less) are excluded by name
PASS  K3'' tooth FIRES when no-scored-claim runs are kept (weakened input)
PASS  K3'': all-unscored and claim-less are ONE predicate
PASS  K7: repeated claim ids get distinct keys (ordinal in the key)
PASS  K7: the naive c:<id> key WOULD collide (the weakness it repairs)
0
all replay tests passed        (32 PASS, 0 FAIL)
```
The **K3′** tooth has both halves on the *real* hazard: `tooth_unscored_best` compares
`best(unscored) != best(declared-but-zero)`; the weakened `weakened_best_counts_unscored_as_zero`
returns `max(score, default=0)` = 0 for both, so the tooth fires. Quiet on the true scorer.

The **K3″** tooth covers the claim-less face *by name* — its pool literally contains a
`claim_less_tree("bad3")` and requires it in `pool_excluded` with `pool_size == 1` — so the tooth does
not silently test only the all-unscored face.

**Qualification (the non-firing brother, printed).** K3″'s weakened sibling
`weakened_compare_keeps_all` *calls the real `R.compare`* (which already excludes) and then blanks the
three reporting fields. So the tooth's firing demonstrates **"the member set is named"**, not
**"a fabricated `V` is refused"**. A mutant that genuinely *enters* a no-scored-claim run with `best=0`
is **not constructed by the test**, and on this corpus such a mutant would either raise
(`evaluate` returns `best=None`, and a `Fraction` sum over `None` is a `TypeError`) or need a
deliberately fabricated zero. The *scoring* face of K3 is carried by K3′ alone, plus the measurement in
9.5. This is a **limitation of the tooth, not a break of the criterion**: Q3 demands "excluded … named
as a member set and counted", and that is exactly, and only, what K3″ checks.

`references/replay.md` §2/§3/§4 name the teeth it relies on (`tooth_thin_declaration`,
`tooth_unscored_best`, `tooth_all_unscored_pool`, `tooth_crossover`) and each exists and behaves as
described — `tooth_thin_declaration` ranks `4/5 > 1/1` on the count and fires on `frac`.

### 9.5 The 372/379 ruling, and the caveat: does the rejected reading feed a **bogus positive** `V`?

**Short answer.** For the run the lead named, **no**. But the rejected reading *would* feed bogus
positives — through the **all-unscored** runs — and both readings already exclude those; so the
372-vs-379 difference is, on this corpus, **sign-neutral**.

`~/attacker-dreamrsi/a12_rejected.py` walks every no-scored-claim run and, for each of the five
reference policies, prints `N` and the `V` the run *would* carry if its `best` were fabricated as `0`
(the exact defect K3 names; `k̄ = N/rounds`, `vmax = max(1, k̄)`, `V = 0 − β₁N + β₂N/vmax` with
β₁=1, β₂=2):

```
run                                                  pol       best    N rounds    V_fab0
ar-run-masa-monotonicity-not-claimed                 stop      None    0      0         0  [claim-less]
ar-run-masa-monotonicity-not-claimed                 serial    None    0      2         0  [claim-less]
ar-run-masa-monotonicity-not-claimed                 fanout    None    0      2         0  [claim-less]
ar-run-masa-monotonicity-not-claimed                 after_1   None    0      1         0  [claim-less]
ar-run-masa-monotonicity-not-claimed                 after_2   None    0      2         0  [claim-less]
...
ar-run-masa-math-klocal-per-term-charge              serial    None    1      3         1  [all-unscored]
ar-run-masa-math-klocal-per-term-charge              fanout    None    1      3         1  [all-unscored]
ar-run-masa-pair-locus-finer-axis-grid               serial    None    2      7         2  [all-unscored]
ar-run-masa-pair-locus-finer-axis-grid               fanout    None    2      7         2  [all-unscored]
ar-run-masa-region-certificate-reimplementation-exac serial    None    3      9         3  [all-unscored]
ar-run-masa-region-certificate-reimplementation-exac fanout    None    3      8         3  [all-unscored]
```

- **`monotonicity-not-claimed`**: 3 nodes (root + 2 dispatch), **0 exec, 0 claims**, and `N = 0` for
  *all five* policies, so `V_fab0 = 0` — **not a bogus positive**. The lead's stated worry ("holds only
  if `N=0`") is *satisfied* for this run: `N=0`. This run would have been harmless-to-the-sign under 379
  as well. (Independently: `~/attacker-dreamrsi/a11_pool.py` prints `run_excluded: True` and
  `best=None N=0 V=None` for it, same for all five policies.)
- **The real hazard is the all-unscored runs**: they carry `N = 1..3` with `k̄ < 1`, so `vmax = 1` and
  the coefficient is `β₂/1 − β₁ = +1`; fabricated-zero gives **+1, +2, +3**. A fan-out policy *would*
  be rewarded. But **both** readings (372 and the rejected 379) exclude these — 379 only ever differed
  on claim-less runs.
- **The 7 claim-less runs all have `N=0`** (6 empty trees + `monotonicity-not-claimed`). So the
  372-vs-379 difference adds **exactly 0** to every policy's sum; it moves only the mean's denominator
  (`/372` vs `/379`). It can therefore shift a *ranking* at a margin, and it can never inject a positive.

**Verdict on the ruling.** The **372 ruling stands**, but on the *principled* K3 ground — a claim-less
run was never scored, and entering it as `best=0` is the very "unscored-as-zero" defect K3 forbids — and
**not** because `monotonicity-not-claimed` is dangerous: it is not (`N=0`). The hazard the criterion
fears is *demonstrated* on this corpus, only in the all-unscored runs. So the criterion's step from
"exclude all-unscored" to "exclude every run with no scored claim" is a **generalisation beyond the
witnesses present here** — sound, but its dangerous case is counterfactual (a claim-less run *carrying
attempts*), which `references/replay.md` §3 already flags with "**if** such a run carried *attempt*
nodes". Attribution **数学** (a correct strengthening) with an honest note that the corpus lacks the
witness for its sharpest face.

### 9.6 (v) `references/replay.md` carries no unsupported sentence — **BROKEN (two sentences)**

Read at `92a0f83953c0f5e6`, 223 lines. It is **substantially stronger** than the `4b985846ccdf5fa3`
version — the false independence sentence is gone and replaced by the tautology statement (§2),
`unscored` and the one-predicate pool rule are present (§3), the collision keys and the member set are
stated (§2, §7), `attributable`/ratification is in §8. Two sentences are still not supported:

**(v-a) — FALSE NUMBER.** §9 ("What this does not establish") line 203: *"The pool here is **382 trees
of ≤ 31 nodes**."* Two errors in eight words:
- "382 trees": §7 of the **same document** (line 177) says the pool is **372**; 382 is the *corpus*, not
  the pool.
- "≤ 31 nodes": **false**. Measured max reconstructed tree size = **43** nodes
  (`ar-run-masa-certificate-attack`); **7** runs exceed 31. Max *non-root* nodes = 42; max *exec
  (attempt)* nodes = 31.
```
$ /usr/bin/python3 - <<'…'   # my enumerator
max TOTAL nodes: 43 at ar-run-masa-certificate-attack
max NON-ROOT nodes: 42
max EXEC (attempt) nodes: 31 at ar-run-masa-certificate-attack
how many > 31 nodes: 7
```
The number `31` is the *attempt-count* maximum, from the lead's own
`lead/lead-recompute.out.txt` line 52 — *"the real pool's per-tree attempt counts run from 1 to 31"* —
transplanted into a sentence about *tree size*. Attribution **助手**.
**False verdict it produces:** the S4 boundary sentence *"the engine's numbers are not the paper's … no
magnitude comparison is meaningful"* understates the engine's own tree size by 12 nodes (43 vs 31), and
a reader who tries to check "≤ 31" must go to *some* command — **none prints it**.

**(v-b) — DANGLING POINTER.** `R.md` line 684 (same claim, same number) adds *"(largest tree measured:
see `ar replay corpus`'s per-run sizes)"*. `ar replay corpus` prints **15 lines and no per-run sizes**:
```
$ /usr/bin/python3 scripts/replay.py corpus | cat -n
     1  class            : …/workspace-*/ar-run-*
     2  run directories  : 382
     3  non-empty trees  : 376
     4  total nodes      : 6776
     5  empty trees      : 6
     6  empty-tree member set (named, not skipped silently):
     7–12  (the six names)
    13  claim-key collisions resolved (K7, ordinal in every key): 4 across 2 run(s)
    14–15  (the two run names)
```
So the one command the R.md text sends a reader to for the number **does not print that number** (nor
any per-run size). The pointer is to evidence that does not exist. Attribution **助手**.

**Everything else I checked in the file holds.** §2 "each 6 claim rows over 4 distinct ids" — verified
for both colliding runs; the colliding ids **are** printed as a member set
(`claim-key collisions resolved (naive `c:<id>`): 2 colliding ids=['A1', 'A2']`). §3 "5 … carry an
unscored claim; 3 are all-unscored … 7 … no claim at all" — verified member-for-member (9.2). §3
"Measured: 10 runs have no scored claim, so the pool is 372 of 382" — verified. §4's arithmetic
(`2 − 1/4 = +7/4` vs `2/4 − 1 = −1/2`; flips at `b1/b2` vs `b2/b1`) — verified against `sweep`. §4's
real-pool crossover — `predicts` prints `first reversal at b2=3/4 -> HELD`. §6 "`rounds.jsonl` is empty
in **0 of 382**" — verified: **0 non-empty** (`ar replay corpus` / my enumerator); *minor note*: one run
has **no** `rounds.jsonl` file at all rather than an empty one, so "0 of 382 empty" is true only under
the reading "no run has a non-empty rounds file", which is the load-bearing one.

**Criterion-text defect (not the doc's).** `Q3.md` line 229 carries the *same* false "≤ 31 nodes":
*"the pool here is **372 trees of ≤ 31 nodes**"* — correct pool size, **false node bound**. This is the
frozen criterion's own boundary sentence, so it is a **criterion defect** (§3 family), not merely a
prose slip in the deliverable. `R.md` line 684 repeats the false number and the wrong pool size.

### 9.7 The pool number is the one thing that may still move — status

At the shas in 9.0 the code (`63a193ce83f64c20`, `run_excluded` = "not any scored claim"), the tests
(`bf03ecc6b7a03588`, all 32 PASS) and the CLI all sit at **372**, and the earlier 2-red state I reported
(where the tests expected 372 but the code implemented 379) is **closed** — both sides agree at 372 now.
If the producer edits again, this whole section's shas go stale; 9.2 and 9.6 are the two sections to
re-run first.

### 9.8 My own instrument errors in §9

- **E8 (new, and it reverses a §8 verdict).** In §8 I marked `references/replay.md`'s *"382 trees of
  ≤ 31 nodes"* as "**对** but note". That was **wrong**: I accepted the number `31` without ever
  measuring the max tree size, because I was checking whether 382 was the pool the code used and did not
  ask whether `31` was a *node* bound at all. Measuring it (9.6) gives **43**, so the clause is false and
  the §8 verdict should have been **错**. The §8 row is hereby retracted; §9.6's **BROKEN** is the
  corrected verdict. **This error affected a published verdict** (§8 row 6), and only that one.
- **E9.** My first run of `a11_pool.py` printed `corpus dirs … 0`, because I built the glob root from
  `~/ARL` (the symlink) without resolving the *engine's* base — `scripts/replay.py`'s `BUNDLE_ROOT` is
  `(HERE.resolve()).parent.parent`, i.e. the *bundle* root one level above `ARL/`. Fixed in the same
  file by mirroring that expression (`SCRIPTS = (~/ARL/scripts).resolve(); BUNDLE =
  SCRIPTS.parent.parent`). Did **not** affect any conclusion — the corrected run (9.2) is the one
  reported, and its member set matches `compare --corpus` independently.

---

## 10. Narrow re-verification (requested): the two copied sentences, only

Scope, exactly as asked: re-check **only** §9 item (v)'s two copied sentences, and take (i)–(iv) as
standing (their shas have not moved). Read at one atomic snapshot so the two do not race:

| artefact | sha16 at this re-check | vs §9 |
|---|---|---|
| `references/replay.md` | `952bc37fc3e313bf` | was `92a0f83953c0f5e6` |
| `R.md` | `86f2fb508dfc5c38` | was `e9ecadb3ae31bfd8` |
| `runs/…/ERRATUM-Q3-BOUNDARY.md` (new) | present, 3417 B | — |
| `scripts/replay.py` | `5d2712e9159e33a2` | was `62e28e154ab85e99` |

**10.1 `references/replay.md` — REPAIRED.** §9 now reads (lines 203–205):
> *"The engine's numbers are not the paper's. The pool here is **372** trees of **≤ 43** nodes (seven
> runs exceed 31; the largest is `ar-run-masa-certificate-attack` at 43 — printed by `ar replay
> corpus`); the paper reports hundreds of thousands of propose–evaluate cycles."*

Both false numbers are gone: pool **372** (not 382) and node bound **≤ 43** (not ≤ 31), with the
member set and the printing command named. Every number in the correction reproduces against a
command — `ar replay corpus` now prints, verbatim:
```
pool: 372 of 382 run(s) have a scored claim; excluded 10 (named, not counted):
node counts (per reconstructed tree, rows + root): max 43 (ar-run-masa-certificate-attack); 7 run(s) exceed 31 nodes:
    ar-run-masa-certificate-attack  43 / -at-risk-claim-rescreen 42 / -companion-d-selfcontained 39 /
    -hook-per-operator-identity 37 / -region-outside-obstruction 35 / -claim-param-name-audit 35 /
    -class-forcing-audit 32
```
and my own enumerator gives the same max and the same seven-member set. **HELD.**

**10.2 `R.md` — STILL FALSE.** Lines 694–695 still read, unchanged:
> *"…and are not comparable.** 382 trees of ≤ 31 nodes (largest tree measured: see `ar replay
> corpus`'s per-run sizes) against the paper's hundreds of thousands…"*

Both numbers are still wrong (**382** for a **372** pool; **≤ 31** where the max is **43**). The
sentence now *contradicts its own pointer*: `ar replay corpus` prints `max 43`, so the evidence the
sentence cites refutes the bound the sentence states. **BROKEN — one prose line, `R.md:694-695`.**

**10.3 The pointer half.** `R.md`'s *"see `ar replay corpus`'s per-run sizes"* **now resolves** — the
CLI edit (`5d2712e9159e33a2`) added the `node counts` block, so the largest measured tree is
printable from the named command. So the §9.6 (v-b) dangling-pointer defect is **repaired at the
tool**, and only the false sentence that points from it remains.

**10.4 The criterion defect — repaired by erratum, verified.** `ERRATUM-Q3-BOUNDARY.md` states the
correct sentence (*"372 trees of ≤ 43 nodes, seven of which exceed 31 nodes"*) and `Q3.md` is
unedited. Its member set (43, 42, 39, 37, 35, 35, 32; **7** over 31) matches my independent count, and
its cause-note agrees with mine: the `31` is the *attempt*-count maximum written into a *node*
sentence. **Criterion defect closed.**

**Net of the re-verification:** 1 repaired (`references/replay.md`), 1 **still false** (`R.md:694`).
My §9 item (v) stands as **BROKEN** on exactly one printed sentence, and the loop ends when that one
line carries the erratum's `372 … ≤ 43`.
