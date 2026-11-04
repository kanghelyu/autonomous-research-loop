---
name: lean-kernel-evidence
description: Verify that a Lean 4 / Mathlib formalisation actually proves what it claims, with evidence that survives audit. Use when a task involves checking Lean proofs at kernel grade, counting `sorry`/`admit`/`axiom`/`native_decide`, deciding whether a formalised statement is faithful to a prose claim, or reporting "kernel verified" for an artifact. Covers the authoritative counters (Lean's own diagnostics, not token scans), the `native_decide` axiom trap, statement-fidelity checks in both directions, and the set-vs-count rule for classification claims.
agent_created: true
---

# Kernel-grade evidence for a Lean batch

A "kernel verified" claim is only as good as the instrument that produced it. This skill exists
because **every token-counting shortcut for `sorry`/`axiom` is wrong in at least one direction**, and
because the wrong direction can license a false PASS.

## 1. Never produce a number from a token scan

Measured on a file whose truth was known by construction — 2 real `sorry`s, with the four tokens
`sorry`/`admit`/`axiom`/`native_decide` each *also* appearing once in a line comment, a block comment,
a doc comment and a string literal:

| counter | result | why it is wrong |
|---|---|---|
| naive `grep` | `sorry = 6` | counts comments and strings |
| strip comments only | `sorry = 3` | **still counts string literals** |
| ARL engine `arlib.lean.scan_source` | flags `sorry`, `admit` | `FORBIDDEN` is a **raw regex** over the source, so a comment trips it |
| **Lean's own warning `declaration uses 'sorry'`** | **2** | **agrees with the truth** |
| **`#print axioms <decl>`** | both depend on `sorryAx` | **agrees with the truth** |

**Rule: the authoritative counters come from Lean itself, not from a regex over the source.** Use
Lean's `declaration uses 'sorry'` warnings for holes, and a `#print axioms` probe for axioms. Report
any token scan beside them, labelled as a cross-check, and never as the number.

## 1b. Both Lean-side counters are conditional on a clean build — measured 2026-10-26

Two defects, both found on a lane's build log where the source truth was known by inspection.

1. **The warning is quote-form sensitive.** This toolchain prints
   ``warning: declaration uses `sorry` `` with **backticks**, not with the single quotes the rule above
   quotes. A `grep -c "declaration uses 'sorry'"` returned **0** on a log that in fact contained the
   warning, so the instrument reported "no hole" while Lean reported one. Match
   `declaration uses .?sorry` (or both quote forms), and print the matched line, not just the count.
2. **Error recovery trips BOTH counters at once.** A build with 51 error messages and a source containing
   **no** `sorry` token produced `23` declarations printing `sorryAx` under `#print axioms` **and** one
   `declaration uses \`sorry\`` warning. The declaration that warned (`linearIndependent_monFam`, at the
   head of a proof whose tactic failed) is exactly one of the sorryAx'd names, and the one declaration in
   the same log whose proof elaborated printed `[propext, Classical.choice, Quot.sound]` with no `sorryAx`.
   So the warning is authoritative about the **elaborated environment**, which on a failing build is a
   portrait of error recovery rather than of the file.

**Amended rule: a census — warning count or axiom count — is admissible only from a build that exited 0
with 0 errors, and the exit status and error count must be printed beside it.** Count errors as
`': error'` (this toolchain emits both `error:` and `error(lean.unknownIdentifier)` forms, so `"error:"`
alone under-counts: measured 47 + 8 = 51 on one log). For a failing build, report the *error sites* as
the finding and withhold the census entirely; do not report its `sorry` count as a number at all.

## 2. `#print axioms` is the only check that catches `native_decide`

`native_decide` closes a goal by trusting the compiler, and it **introduces an axiom**. It does not
surface under a predictable name:

```
by native_decide  ->  ['propext', 'native_decide_used._native.native_decide.ax_1_1']
by norm_num       ->  ['propext']
```

So a **name list** of bad axioms is not enough — match substrings (`sorryAx`, `ofReduceBool`,
`trustCompiler`, `native_decide`). `Classical.choice` appears across Mathlib and must be reported
separately, not treated as disqualifying.

The ARL engine checks `native_decide` **nowhere** (`grep -c native_decide scripts/arlib/lean.py` → 0),
so a proof resting on that axiom can pass its Lean channel. That is a **false PASS**, and it is the
dangerous direction. If you are reporting kernel grade anywhere, add the axioms probe.

## 3. Run the probe on a copy

`#print axioms` must appear in a file that also contains the declarations. Append the lines to a
**copy** in a temp directory and compile that; `import Mathlib` resolves through the lake env, so the
copy's location does not matter.

```sh
export AR_MATHLIB="$HOME/lean-mathlib4"
export AR_LAKE="$HOME/.elan/bin/lake"
cd "$AR_MATHLIB" && "$AR_LAKE" env lean /ABSOLUTE/path/to/file.lean
```

**Always resolve the path to absolute first.** With `cwd = AR_MATHLIB`, a relative path resolves
against Mathlib and the only output is `no such file or directory` — which reads like a content
failure and is not one.

## 3b. Ways an axioms probe reports nothing, all silent, all found the hard way

Measured 2026-09-27 on two files (`H4Sufficiency.lean`, `H4TiltExact.lean`) whose declarations were
known to be present. Each defect below produced a *plausible-looking* output, and two of them produced
the number `0`:

1. **The file has a namespace.** Appending `#print axioms` after `end NS` puts every name out of
   scope; Lean prints `error(lean.unknownIdentifier): Unknown constant ...` for all of them and `rc`
   goes 1 with `probed = 0`. Fix: extract `^namespace\s+(\S+)` and wrap the appended lines in it,
   closing with `end` in reverse order.
2. **Inside a namespace Lean prints the FULL name.** The line reads
   `'H4Suff.tilt_value' depends on axioms: [...]`, so a matcher looking for the bare name finds
   nothing — again `0`, with `rc = 0` this time, which is worse because nothing looks wrong.
   Fix: `r"'([A-Za-z_][A-Za-z0-9_.']*\.)?NAME' depends on axioms: \[([^\]]*)\]"`.
3. **An `abbrev` that aliases a *type* produces no axioms line at all** (`abbrev M := Matrix ...`).
   That is not a missing declaration. Expect `probed = extracted - 1` and name the one.
4. **A line of PROSE enters the declaration list.** If the extractor's regex runs on the raw source
   (including `/-! … -/`, `/-- … -/` and `--`), a doc-comment line that happens to *begin* with
   `theorem`/`lemma`/`def`/`abbrev` is read as a declaration. Measured 2026-09-28: a comment wrapped as
   `… of the previous / lemma is the whole of it …`, so the extractor produced a declaration named
   `is`; `#print axioms is` is an unknown identifier, the probe returned `rc = 1`, and the carrier was
   reported **BAD** with `NOT PROBED ['Cells.ThresholdStationary.is']` while nothing was wrong with it.
   A **false BAD** costs a debugging round and, worse, invites "fixing" a good carrier.
   Fix: strip `--` and (nested) `/- -/` **before** extracting names. Do not fix it by rewrapping the
   comment alone — the next author will rewrap differently.

**The rule that catches all four: compare the number of parsed lines against the number of names you
extracted, and print both.** A probe that says `0 of 13` has failed; it has not measured zero. Do not
let a count that equals the extraction count be the only evidence that the parse worked — and when the
mismatch is a *name*, print the member set, because `['…is']` tells you at a glance that a comment was
read while a count of `1` does not.

**Corollary, same window: after editing a carrier, re-probe.** Two evidence bundles (a `.axioms.lean`
and a `.teeth.raw.txt`) sat stale for a day because the source was edited and the probe was not re-run;
they were caught by the diff rather than by the check, and a reviewer reading them would have seen the
previous version of the file. The bundle is evidence only if it is regenerated after every edit, which
is the same rule as "a number must be re-printed, not quoted".

## 3c. Normalise BOTH sides of an axiom-name comparison through one mapping

`Classical.` is usually `open`, so Lean *prints* `choice` where the list you wrote says
`Classical.choice`. A literal comparison against `{"propext", "Classical.choice", "Quot.sound"}` then
classifies every proper subset as **outside the three** — measured: **80 of 80**, including
`[propext, Quot.sound]`, which is visibly a subset. The absurdity is the only reason it was caught.

Fix: one function, applied to the parsed side *and* the target side, mapping by last dotted component
(`choice -> Classical.choice`, `sound -> Quot.sound`). Then partition into `exactly the three` /
`none` / `proper subset` / `outside`, and **print the member set of `outside`** even when it is empty —
an instrument that can only say "0 outside" is not evidence. This is §7's rule ("compare sets, not
counts") applied to the instrument itself.

### 3c. The extractor's regex must admit MODIFIER prefixes — and the count must be checked

**The defect, measured 2026-09-28.** The declaration regex was
`^(theorem|lemma|def|abbrev)\s+(...)`, anchored at the LINE START. So every declaration written
`@[simp] theorem ...`, `noncomputable def ...`, `private`/`protected ...`, or a named `instance` was
ABSENT from the extracted name list, and `#print axioms` never ran on it. The summary line still read
`sorry=0 outside=[] missing=[]`, because an unexamined declaration is not in `missing` either.
**Reporting nothing about a declaration is not the same as reporting it clean.**

Counts on one directory: 96 declarations and 82 probed; 46 and 34; 54 and 50; 28 and 25. Across the
whole tree: 334 `noncomputable`, 177 `@[simp]`, 5 named `instance` — all invisible.

**Fix, and the two rules that follow from it.**
```python
MODIFIER = r"(?:@\[[^\]]*\]|private|protected|noncomputable|unsafe|partial|local|scoped)"
DECL = re.compile(
    r"^[ \t]*(?:" + MODIFIER + r"[ \t]+)*(theorem|lemma|def|abbrev|instance)\s+"
    r"([A-Za-z_][A-Za-z0-9_'!?.]*)",
    re.M)
```
* The keyword group stays CAPTURING: the consuming code uses `m.group(1)` (keyword) and `m.group(2)`
  (name). Writing it `(?:theorem|...)` shifts the numbering and the patched probe dies with
  `IndexError: no such group`. **A regex edit must preserve the group numbering of its consumer.**
* `MODIFIER` itself must stay NON-capturing for the same reason. Also: patch by plain string replace,
  not by `re.subn` with a template — a replacement string containing `\s` is rejected as "bad escape".
* **COUNT THE CONSUMERS BEFORE EDITING THE PATTERN: THEY MAY NOT AGREE.** One of the five copies in this
  campaign reads its pattern with `DECL.findall text` and expects the result to be NAMES, so it needs the
  keyword group NON-capturing; the other four use `m.group(1)`/`m.group(2)` and need it CAPTURING. Giving
  all five the capturing form made that one copy emit 54 lines of `#print axioms ('abbrev', 'M')` — the
  tuple string-formatted into the command — every one an "Unknown constant" error, so its carrier read
  `NOT PROBED 54` and the line `outside the three: 0` became meaningless. `grep -c 'DECL.findall'` and
  `grep -c 'group(2)'` in each copy tells you which shape that copy wants.

**AND PRINT THE COMPARISON.** A probe should state, in its own summary line, the number of declaration
lines in the file beside the number of names it extracted, so that a missing prefix shows up as a
mismatch rather than as silence. Two carriers were reported clean for two windows while a fifth of each
was never examined.

## 4. Calibrate the instrument before it is allowed to produce a number

Build a sample whose answer you know **by construction** and check both directions:

- a file with a known number of real holes → the instrument must report that number;
- a file with a **false** statement → the instrument must report failure, and you must see the error.

An instrument that only ever reports success is not an instrument. This campaign's record contains a
"check that cannot fire" (`len(d) == len(keys)` on a dict keyed by its own keys) filed as an engine
issue, and a kernel PASS obtained by rewording a doc comment.

## 4b. The instrument's own LOGIC can be inverted too — calibration is what catches it

Calibration of the *data* is standard here.  What is not is calibration of the instrument's own branch
structure.  Measured 2026-09-28: a script deciding whether a cubic has a repeated root computed
`g = gcd(p, p')` over `Q[x]` and then branched on the DEGREE of `g` -- but its coefficient lists ran
low-to-high, so `len(g) == 2` is a degree-ONE gcd (one double root) and `len(g) == 3` the triple root.
The two branches were swapped, and the script produced `|C_locus| = 1920` and `|A_locus| = 2259` instead
of `1921` and `1441`: **wrong numbers that look exactly like numbers.** Nothing in the script's output
was malformed, nothing crashed, and reading the code would have shown the same branches that were wrong.
Only the calibration against the published values caught it.

Two rules follow.

* **Every branch on an index, a length, a degree or a case number is a place where a plausible exchange
  is invisible.** Print the branch's INPUT beside its output for a couple of known cases, not just the
  final count.
* **A witness must be an element of the object the claim is about.** The same window's first witness for
  a strict difference in a box `{-1,0,1}^{3x3}` was `diag(2,1,1)` -- an entry `2` is not in the box, so it
  was not a datum at all and its membership read `False` in every locus. A witness outside the box is not
  a witness about the box; check the witness's type against the declared domain before using its verdict.

**Re-implementing somebody else's model: read the SOURCE, not the docstring.** Measured 2026-09-28. A run's
`M0` is `u[0]*v[1] + u[1]*v[0]` — the swap matrix on the first two coordinates — while its own docstring
writes the same bilinear form in 1-BASED notation as `u_1 v_2 + u_2 v_1`. Reading the docstring literally
as 0-based gives a *different* form, and four published control scalars came out
`0.3912 / 0.1749 / 1.0492 / 0.2569` against the run's `0.4248 / 0.2002 / 1.1964 / 0.3317`. The wrong model
is not absurd: it still passes the same four-scalar test and still satisfies the same block determinant
identity, so **nothing internal to the instrument flagged it**. Only calibrating against the published
values caught it. Corollary: when a re-implementation disagrees with a published number, the first thing
to check is the convention (index base, sign, transposition, normalisation) — and the second is which side
is wrong.

**A parser that reports a plausible number gives no signal when it silently drops an input.** Same window,
same shape as the modifier-prefix hole in §3c: a `claims carried: a/X, a/Y, a/Z` declaration that WRAPPED
onto two lines was read line-by-line, so the third pair was dropped and the section reported "10 pairs in 7
files" — a perfectly plausible count, with the missing id being one the instrument had just been extended
to look for. Two fixes: write every item on one line, AND join indented continuation lines before
matching. Rule: check a count against the thing counted (grep the member set and compare it), not against
its own total.

**A RECORD's counts can be inflated by head-arithmetic, and the tell is that they do not divide.**
Measured 2026-09-28. Three counts in a carrier index were UPDATED BY ARITHMETIC IN MY HEAD instead of read
off the instrument's output: a run-claim count written as 12 where the instrument prints 6 (its bridge
only sees the files under `lean/<run>/`), and a cell-declared count written as 13 where it prints 14. Both
had been incremented by the number of pairs the new carrier declares, without asking whether the SETS
were disjoint or whether the instrument even sees the new entries. Same rule as the campaign's oldest:
**a number in a record must be printed by the instrument that owns it**, and a "total" is only a total
after the parts have been checked for overlap. The cheap check is to count the member set the instrument
prints, not to add deltas to the previous total.

**A NAME-TERMINATING APOSTROPHE is a fifth way the axioms probe reports NOT PROBED for a clean
declaration.**  The parser took the name with `ln.split("'")[1]`.  Lean prints a declaration whose name
ENDS in an apostrophe as `'...step_mono''`, so the split returned `...step_mono`: the name lost its
apostrophe, matched a **DIFFERENT (also real) declaration**, and `step_mono'` was reported NOT PROBED
although its line was present and inside the three axioms.  The summary still read `sorry=0 outside=[]`;
the only oddity was one name in a `NOT PROBED` list that had always been empty.  Rule: **take everything
before the marker and unquote EXACTLY ONE pair** (`s[1:-1] if s[0]=="'" and s[-1]=="'" else s`) -- not
`strip("'")`, which eats both trailing apostrophes and reproduces the bug exactly.  Measured 2026-09-28;
that declaration was the only apostrophe-terminated name in the whole tree, which is why thirteen windows
had not caught it.

**Corollary, and it cost a second round: THE FIX IS ONLY A FIX IF THE INSTRUMENT'S REPORT CHANGES.**  A
first attempt patched the same line and left the carrier still reported NOT PROBED -- because the patch
was a `strip` that ate one quote too many.  Every probe fix must be verified by RE-RUNNING and reading the
carrier's own summary line, not by reading the diff.

**And a datum is a tuple in a DECLARED COORDINATE SYSTEM, not a tuple of numbers.**  Measured the same
window: an instrument built the control datum `(lam, mu, g1, g2, g3) = (sqrt2, sqrt2, 2, 2, 0)` as
`datum(2, 2, 2, 2, 0)`, and `datum` squares its arguments -- so the datum had `lam^2 = 4` where the
control has `lam^2 = 2`, and every derived number stayed self-consistent (`Gamma(1) = 8` instead of 4).
The only thing that caught it was a calibration against a PUBLISHED value.  When a class's own
coordinates are the SQUARES (which happens whenever the model depends on a parameter only through its
square), a constructor that takes squares directly must exist, and it is the only way to name an
irrational-parameter datum at all.

## 5. Statement fidelity: check both directions

Compilation does **not** certify fidelity. A deliberately weakened transcription compiles clean —
that is what makes it dangerous. **The loop is: compile to clean, then back-translate — turn the
statement Lean actually wrote back into natural language — then compare it with the original sentence.**
If the comparison fails, fix the Lean, compile to clean again, and **back-translate again**; the translation
is written from the *new* statement each time, never carried over from the previous round. For every
formalised statement, compare with the registered claim and report one of **three** cases, not two:

- **equivalent**;
- **strictly weaker** — an added hypothesis, or a numeric instance where the claim is general (this is
  the `too_weak` failure: a weak tactic like `norm_num` closes a statement weaker than the original
  and possibly trivial);
- **strictly stronger** — **the case most often missed.** A producer may add a converse the claim does
  not assert and then add a hypothesis to make that converse true. The row then reads as certifying
  the claim when it certifies a different, stronger one under a hypothesis the record does not carry.

Check whether each hypothesis is **load-bearing**: drop it and recompile. A hypothesis added only to
rescue an added conjunct is doing damage, not work.

**The rule is implemented; do not restate it in a new tool.** The engine's
`$ARL/scripts/arlib/roundtrip.py::roundtrip_compare` is the single implementation, and it is importable:
a campaign ledger should `sys.path`-insert `$ARL/scripts` and call it, so the campaign and the engine cannot
drift. What it enforces, verbatim: `original_nl` absent → `SKIP`; **the back-translation absent → `FAIL`,
"fidelity unverified and must not default to pass"**; numerals the original has and the translation drops →
`FAIL`; numerals the translation adds and the original never had → `FAIL`; verdict must be `match`.
Numerals compare as strings with `0` and `1` ignored — and that extractor counts digits in *labels* too, so
a sentence naming `` `C2` `` contributes a `2` (filed as the family of `run-example`
ISSUE-1; it makes the check stricter, never looser, and it is not a reason to relax the rule).

## 6. Two checks that reveal what prose hides

- **`set_option linter.unusedVariables false`** silences the linter that reveals a decorative
  hypothesis. If a source sets it, the fact must be disclosed in the *deliverable*, not only the
  source — otherwise a reader believes every hypothesis is load-bearing.
- **The non-firing sibling.** For every check, print an example of the same shape that should *fail*
  and show it failing. A check with no printed non-firing sibling has not been shown to have teeth.

## 7. Compare sets, not counts

A classification claim that reports only a size is unfalsifiable in the way that matters. In this
campaign a headline number (12) agreed between two independent routes while **the sets differed** by
one element in each direction — an artefact of offsetting disagreements. Print the member set, and
diff it, before reporting that two routes agree.

## 8. A criterion must be satisfiable before it is frozen

Before freezing an acceptance criterion, take one object of each kind and ask **which verdict the
criterion demands**. If any answer is "none", the criterion is not yet a criterion. A criterion that
fixes a closed set of verdicts and forbids leaving any object without one will make the honest answer
illegal — and will therefore reward inflating a headline number instead.

## 9. A census that must run `by decide`: chunk it, and tabulate the predicates

Measured on a 1458-member finite census over `Int` (2026-09-27), and it cost four attempts:

- **The peak tracks the SIZE OF ONE KERNEL REDUCTION, not the per-member cost.** Cutting the work per
  member by ~3x (fusing five passes into one) left the peak where it was: two designs died at 9.2 GB
  and >10.9 GB with the machine into swap. Proving the same map as 8 chunks of ~183 members finished
  in 204 s at a bounded peak. **Split the map, not the arithmetic.**
- Shape that works: `def chunkK := [members…]`, `theorem hK : statsK = <literal> := by decide` per
  chunk, then `def statsAll := stats0 ++ … ` and `theorem whole : statsAll = <lit0> ++ … := by
  simp only [statsAll, h0, …, hK]`. Everything downstream (counts, histogram, member sets) is then a
  cheap `rw [whole]; decide` over literals.
- **A predicate that does not depend on the member becomes a table.** Here both route predicates
  depended only on `(m0, k)` — not on the member — so each became an 81-entry literal verified ONCE
  against its defining function (`theorem tbl_def : … = true := by decide`). A wrong table fails the
  literal equality loudly; this is a fidelity chain, not a shortcut.
- **State which sanity check you moved.** A per-member Hermiticity/imaginary-mass gate can cost a
  third of the reduction for a check an exact Python instrument already asserts over every member;
  replacing it with a kernel Hermiticity check *on the objects* is fine **only if written down**.
- **Probe coverage is a separate measurement from the probe.** Count the file's declarations and its
  `#print axioms` lines with a script and diff the two sets; `#print axioms` on the theorems says
  nothing about the declarations nobody probed (one carrier shipped 60 probes for 62 declarations).
- **Teeth on the expensive theorem, at two caps.** Flip one assertion, keep the file byte-identical
  otherwise, and record `rc`, wall time and the **error count** at `-DmaxErrors=1` and at a large cap:
  both must show **exactly one** error at the same line, with the unflipped sibling at `rc 0`.
- **A tooth must bite the MATHEMATICS, not the proof script** (2026-09-28, twice in one window). An
  error count equal to the marker count is necessary and NOT sufficient. A term-mode proof left under a
  `by` gives `unknown tactic` — one error, one marker, `OK` from the probe — and says nothing whatever
  about the flipped statement; so does a `rw` whose pattern stopped existing. **Read the message**: it
  must be the displayed goal being refused (`linarith failed`, `unsolved goals` printing the flipped
  target, a type mismatch at it). Two same-window variants worth naming: the marker string is counted
  literally, so a rider written `-- TEETH` (no colon) fires its one error and is still reported
  `MISMATCH`; and **flip consistently through the statement's consumers** — flipping a theorem that
  another declaration proves *from* adds a second error at the consumer, which reads as `2 errors for 1
  marker` and is *not* the biconditional case above but an inconsistency in the rider. The fix for the
  second is to flip the consumer too, so the only failure left is the mathematical one.

Corollary, learned the same way: **a wrong scale is the likeliest silent defect in a numeric census.**
Clear denominators to `Int`, then check the scale against a known exact answer *before* any count is
allowed to print — in this unit a Kraus operator off by exactly `2*I` produced a plan that verified
under calibration and failed only against the reference census.

## 10. Run every checker against the state that should make it FAIL

Measured 2026-09-27, three times in one session, all three silent:

- **A sentinel line is not data.** A lock checker did `held = [ln for ln in out.splitlines() if ln.strip()
  and "free" not in ln]`. When the lock directory was empty the tool printed the sentinel
  `no locks known in <dir>` — which contains no `free` — so the checker counted **one held lock** and its
  verdict could never pass. The predicate was unsatisfiable *by construction*, and had already been
  "repaired" once before for the same reason (a required file had been retired, so the requirement could
  never be met again).
- **An empty marker reads as success.** Two delivery markers were **0 bytes** while the result file beside
  them said `SOLVED`: a finished product that could not be delivered, and nothing warned. Rule: a
  completion marker must be **non-empty**, and the check belongs in the pipeline, not in a human's eye.
- **A key name is not a description of what the key holds.** A JSON key `*_ranks` carried a *different*
  family's count; a reader trusted the name and filed a false defect. Rule: quote a number with the
  **member set** it counts; where a name and a set disagree, the name is the defect.

The common instrument: **for every check you add, name the state in which it must fire and run it in that
state.** A check that has only ever been run in the passing state is a check you have not tested. Practical
form: flip one assertion and require `rc != 0` with **exactly one** error (§9); hold a real lock and require
the checker to report it held; delete a marker and require the pipeline to refuse.

**A flipped assertion can CASCADE, and the error count then measures the dependency graph.** Measured
2026-09-28: a rider flipping a file's headline produced **two** error lines, because a declaration below it
was *proved from* the headline (`dense_compl_Bad` was proved via `interior_Bad_eq_empty`). Keep the count at
one by re-routing the downstream declaration through the more general lemma it should have used anyway —
which is the better proof, not a workaround — rather than by choosing a different assertion to flip.

Corollary: **repairing a predicate is not the same as greening one.** A predicate that fails
*by construction* — its requirement was retired, or a sentinel is miscounted — is a defect in the
predicate, and repairing it is legitimate **if** you then demonstrate, in the same record, that it still
bites in the failing state. Greening is when the state did not move; a repair is when the *checker* was
wrong about the state. Say which one you are doing, in writing, next to the diff.

## 10b. Writing the carrier: arithmetic recipes, each measured the hard way

Most "formalisable now" claims are polynomial/trig identities over a declared datum. Four traps cost
most of the time in a 34-carrier session (2026-09-27); all four are avoidable by shape, not by search.

1. **`deriv` of a lambda only rewrites when the differentiability side conditions are discharged, and
   `simp only [deriv_sub, ...]` fails with the unhelpful message `simp made no progress`.** What works,
   in order of preference:
   - put the object in a **normal form with explicit coefficients** (e.g. `Q s = c2*s^2 + c1*s + c0`)
     and prove *one* generic lemma `deriv_quad (c2 c1 c0 s) : deriv (fun x => c2*x^2 + c1*x + c0) s
     = 2*c2*s + c1` by `have hN : DifferentiableAt ℝ (fun x => …) s := by fun_prop` + `rw
     [deriv_fun_add hN hM, deriv_fun_mul …]` + `simp only [deriv_const, deriv_fun_pow, deriv_id'']`
     + `ring`; then every later identity is `rw [normal_form]; rw [deriv_quad]; ring`.
   - **`deriv_fun_id''` does not exist and `differentiableAt_id` is the wrong one for a rewrite**: the
     failing `rw` prints the pattern it wanted (`deriv (fun y => c1 * id y) ?m`) — use
     **`differentiableAt_fun_id`** (the `fun x => x` version). `deriv_fun_POW'` (the `∑` form) and
     `deriv_fun_pow` (the `n * f^(n-1) * f'` form) are different lemmas; the second is the one to use.
   - `deriv_fun_add/mul/sub` *do* match a lambda by higher-order unification, so a plain `rw
     [deriv_fun_add h1 h2]` needs no `show`/`funext` scaffolding — only the hypotheses.
2. **Do not build a scalar-parameterised `Polynomial ℝ` and expect `ring` to close it.** `ring` sees
   `C a` as an atom, so `C a * C b` never matches `C (a*b)` and the identity survives with
   `Coeff`-shaped junk. Two ways out that work: keep everything as a **function `ℝ → ℝ`** (recipe 1),
   or prove the polynomial equality by **`Polynomial.funext` + `simp only [eval_sub, eval_mul, …]` +
   `ring`** — after `eval`, all coefficients are plain reals and `ring` does close it.
3. **Any `def` whose body divides on `ℝ` must be `noncomputable def`**, or elaboration dies with
   `dependsOnNoncomputable`. Same for anything calling a division-using def (`cstar`, `law`, …): the
   error propagates to every def that mentions it, so fix it at the source.
4. **`rw [irrational_sqrt_natCast_iff]` will not fire on `Irrational (√1201)`** — the numeral is
   `OfNat`, not a `Nat` cast. Write
   `rw [show (1201:ℝ) = ((1201:ℕ):ℝ) by norm_num, irrational_sqrt_natCast_iff]` and then bound the
   `Nat` witness (`interval_cases` on `34 ≤ m ≤ 35`). For `√1201 > 25` use
   `(Real.lt_sqrt (by norm_num)).mpr (by norm_num)`; for powers, `linear_combination s * hs` to push
   `s² = 1201` through `s³`, `s⁴` before the final `ring`.

5. **An identity with a quotient on one side should be stated CROSS-MULTIPLIED.** `field_simp`
   clears only a denominator in **its own** normalised form: give it `2*(t - 3/4)^2 != 0` and it
   rewrites the goal's denominator to `9 - 24*t + 16*t^2`, does not match, and hands back a goal full
   of `(...)^-1` terms that `ring` cannot close and `ring_nf` only normalises. Multiplying the identity
   through by the denominators gives a polynomial identity, which `ring` closes in one line — and it is
   the more readable statement of what the identity says. Measured 2026-09-28 on a run carrier whose
   claim writes the ratio as a quotient: the division form cost four failed compiles, the
   cross-multiplied form (plus one `eq_div_iff` step for the consequences) compiled first try.
6. **A component accessor must be `@[simp]`.** For vectors written `![a,b,c] : Fin 3 -> Q`,
   `simp only [f, vec]` unfolds `vec` and leaves `![3/5,0,4/5] 0` unreduced, so `ring` sees an atom.
   Mark the component lemmas `@[simp]`, or use full `simp` (which has the `Matrix.cons_val_*` lemmas
   registered) followed by `ring`.
7. **A doc comment must be followed by a declaration.** A prose note left as `/-- ... -/` immediately
   above a theorem's own doc comment is a parse error (`unexpected token '/--'; expected 'lemma'`).
   Make the note a plain `/- ... -/`.
8. **`have h := <theorem> h n` inside a theorem whose parameter is also `h` shadows the parameter**:
   the next line then gets a proposition where a vector belongs, and the report is a confusing
   application type mismatch rather than a shadowing warning. Name it `hid` (or anything else).
9. **Do not ask `linarith` for a nonlinear step.** `a * (b * c - d ^ 2) = 0` is degree two in the
   atoms; prove the bracket is `0` linearly first, then `rw [that, mul_zero]`. A corollary about
   *products of two hypotheses*: `linarith`/`nlinarith` cannot combine `h1 : 24*k1 = 25 + s` and
   `h2 : 24*k2 = 25 - s` into `k1*k2 = -1`. Give it the product explicitly as a hypothesis —
   `have hkey : (24*k1)*(24*k2) = (25+s)*(25-s) := by rw [h1, h2]` — and then `nlinarith [hkey, hs]`.
10. **`Polynomial.C` is not the numeral, for `ring`.** Over `Polynomial ℚ`, `Polynomial.C (2 : ℚ)`
    and the numeral `2` are *definitionally* equal (`rfl` proves `C 2 = 2`) but **not syntactically**,
    so `ring` treats `C 2` as an atom and a polynomial identity written with compound coefficients
    (`Polynomial.C (2 * al^2 + cc)`) does not close — the goal keeps literal `C 2`, `C 3` terms on one
    side and `8`, `16` on the other. Two ways out, in order of preference: build the polynomial from
    ATOMS (`Polynomial.C al`, `Polynomial.C be`, `Polynomial.C cc`) and ring operations, so both sides
    are ring expressions in the same atoms; or avoid `Polynomial` altogether. Measured 2026-09-28 on a
    carrier that needed `M'(1+X^2) - 4XM = 4P` (a claim's `R' = 4P/(1+t^2)^3`, cross-multiplied): the
    atom-built version compiled first try. **And ask whether the derivative is needed at all** — there
    is no `deriv` tactic here, so a `deriv` identity means manual `deriv_add/mul/div/pow` plus a
    differentiability side goal for each step. That cell's content needed none of it, and dropping the
    derivative relations was the right call, not a compromise.
11. **`simp only [f, vec]` unfolds `vec` past its own component lemmas.** With
    `@[simp] theorem vec_0 (a b c : Q) : vec a b c 0 = a`, writing `simp only [ncomp, vec, vec_0]`
    unfolds `vec` into the `![]`-notation form, `vec_0` no longer matches, and the term
    `![4/5, 0, 3/5] 0` survives — so `ring` sees an atom and the identity fails. Drop `vec` from the
    simp set: `simp only [ncomp, vec_0, vec_2]`. (The linter reports `vec_0/1/2` as *unused* in exactly
    this situation, which is the tell.)
12. **`Irrational` is not `∀ q : ℚ, x ≠ q`.** In this Mathlib it unfolds to `x ∉ Set.range Rat.cast`,
    so it is *eliminated by providing an existential*: `hirr ⟨q, h⟩` with `h : (q:ℝ) = x`, not
    `hirr q h`. The `norm_num` extension proves `Irrational (Real.sqrt p)` for prime `p` directly.
13. **`field_simp` can close the goal by itself**, and a following `; ring` then reports
    `No goals to be solved` — which reads like a failure of the `ring` line but is a *success* of the
    line before it. Seven occurrences in one file (2026-09-28). When a `have h : a - b = 0 := by
    field_simp; ring` reports this, the fix is to delete the `ring`.
14. **The 2x2 `!![]` notation does not elaborate in a STATEMENT position.** `!![t,1;1,-t] 0` in a
    goal/statement gives `function expected`; it is fine on the LEFT of an `=` inside a `def`. Write the
    scalar out (`t * (-t) - 1 * 1 = -(1 + t^2)`) — which is also the more readable statement.
15. **`Mᵀ` is not accepted** (`unexpected token 'ᵀ'`). The transpose is `M.transpose`.
16. **A product identity does not see through a transpose.** `rw [M0_mul_M0]` does not match
    `M0ᵀ * M0`; the transpose lemma must come FIRST in the list (`rw [M0_transpose, M0_mul_M0]`).
17. **Repeating a rewrite inside one `rw` list is an error, not a convenience.** After
    `rw [h]` rewrites ALL matching occurrences, a second copy of `h` in the same list reports
    `Did not find an occurrence` — which reads like a missing lemma. Drop the repeats.
18. **A definitional lemma can still be arithmetically wrong, and the report is a bare `False`.** A
    `trace diag(1,1,0) = 1` (it is 2) produced only the goal `False` at the closing `norm_num`/`simp`,
    with no hint that the STATEMENT was the error. Same family as "read every number back from the
    artifact" — and it applies to numbers as trivial as a trace.
19. **A tooth is strongest on a LEAF.** Place the flipped assertion on a declaration that NO other
    declaration uses; then it fires exactly once with no work. Measured 2026-09-28: two carriers, two
    teeth, both on leaves (`diagFam_quadratic`, `witness_displacement`), each 1 marker / 1 error. The
    tempting central candidates (`P4_alt_attains`, `pairing_smul_swap`) had four or more users each and
    would have required carrying the flip through all of them.
20. **`nlinarith` needs a substitution handed to it explicitly.** `2 * a0^2 = 1` from
    `a0^2 + a1^2 = 1` together with `a0 = a1` does not close; make the substitution a `have`
    (`have hs : a0^2 + a0^2 = 1 := by rw [← h01] at hu; exact hu`) and then `linarith`.

21. **`Matrix.dotProduct` is not the name of the `⬝ᵥ` lemma** (measured: unknown constant). Rather
    than hunt it, state a quadratic form as an EXPLICIT DOUBLE SUM — `def qAt (A) (x) := ∑ i, ∑ j,
    x i * A i j * x j` — which compiles first try and needs no matrix-vector API. The component lemmas
    (`@[simp] theorem e1_0 : e1 0 = 1`) then let `simp only [qAt, Fin.sum_univ_three, e1_0, e1_1, e1_2]`
    collapse the double sum to the one surviving entry.
22. **`simpa [def]` can unfold a definition on ONE side of an equation and not the other.** Proving a
    special case from a general lemma, `simpa [e3dir]` rewrote the general lemma's argument to `![0,0,1]`
    and left the goal's `e3`, giving "has type ... but is expected to have type ...". State the special
    case as its own lemma (`theorem e3dir_zero_one : e3dir 0 1 = e3`) and `rw` it BEFORE simplifying.
23. **`rw [h] at y` inside a `have` MUTATES `y` in the enclosing context.** `have h2 : ... := by
    rw [ha] at hb; nlinarith [hb]` leaves `hb` rewritten for every later line, which can silently change
    what a later tactic sees. Use `have hb' : ... := by simpa [ha] using hb`, which copies. (Second time
    this campaign lost time to this.)
24. **`nlinarith` will not get `a^2 >= 1` out of `a <= -1` by itself**, and it will not turn
    `b^2 = 1 - a^2` plus `a <= -1` into `b = 0`. Hand it `sq_nonneg (a + 1)` and `sq_nonneg b` in the
    hint list; then `pow_eq_zero_iff` finishes. General rule: a square-nonnegativity fact the reader
    takes for granted is a hint the prover needs.
25. **`funext` leaves `f x = 0 x`, and `linarith` reads `0 x` as an ATOM.**  Proving `fun i => c i = 0`
    by `funext i` gives the goal `c i = 0 i`, and `linarith` then cannot see that the right side is zero;
    the report is a bogus-looking negated hypothesis (`a : c i < 0 i`).  `change c i = (0 : ℚ)` after the
    `funext` fixes it.  Measured 2026-09-28, where four compiles went into a goal that was one
    subtraction away from its hypotheses.
26. **`Finset.sum_lt_sum_of_nonempty` is the STRICTLY-everywhere version**, signature
    `(hs : s.Nonempty) (h : ∀ i ∈ s, f i < g i)`.  The MIXED statement (≤ everywhere, one strict) is
    `Finset.sum_lt_sum`, signature `(hle : ∀ i ∈ s, f i ≤ g i) (hlt : ∃ i ∈ s, f i < g i)`.  Two rounds
    of argument-order guessing went into this before reading the source: when a `Finset` lemma's
    argument order matters, `grep -A6 "theorem <name>"` in `Mathlib/` is faster than guessing.
27. **`Finset.sum_ite_eq'` is stated with a BINDER** (`∑ x ∈ s, if x = a then f x else 0`), so it cannot
    be `rw`-ed against a `∑ x, if x = a then f x else 0` goal; plain `simp` handles the un-bindered form
    directly.  Similarly `Finset.sum_ite_eq` vs `sum_ite_eq'` differ in which side of the `=` carries the
    membership.
28. **Two `have`s whose sums come from different lemma applications are NOT the same atom for
    `linarith`**, even when the terms print identically.  Fix: obtain both instances from ONE lemma --
    e.g. a parametrised `weighted_const ... (a : ℚ)` evaluated at `a = 1` and `a = 2` -- so the shared
    subterm is literally the same term.  (Same family as the `simpa`-instance mismatch of §10b 22.)
29. **A `ring` identity on a symbolic triple beats a matrix or polynomial detour.** The discriminant
    identity `T^2 S^2 - 4 S^3 - 4 T^3 D - 27 D^2 + 18 T S D = (r1-r2)^2 (r1-r3)^2 (r2-r3)^2` at the Vieta
    data of `(r1,r2,r3)`, and the Vieta bridge (`the cubic of a triple vanishes at each member`), are
    both one-line `ring` facts if stated on roots -- no `Polynomial`, no `charpoly`, no eigenvalues.  When
    a cell's content is "the coefficient triple is the Vieta data of this root triple", that is an
    ARITHMETIC statement and should be carried as one.
30. **A CONJUNCTION'S TYPE COMES FROM ITS FIRST LITERAL, and that silently changes `/` into Nat
    division.** `(4 + 2) ^ 2 - 8 * 2 ^ 2 = 4 ∧ 8 * (9 / 4) ^ 2 - (4 + 9 / 4) ^ 2 = 23 / 16` is elaborated in
    `ℕ` (the first conjunct's numerals), so `9 / 4` is `2` and the second conjunct means `0 = 1`; the
    report is a bare `unsolved goals ⊢ False` at `norm_num`.  Pin the type where the arithmetic matters
    (`(4 : ℚ)`, `((9 : ℚ) / 4)`, or `example : ... := by ...` with an explicit type ascription).
31. **A `Finset` literal that mixes numerals with a VARIABLE of another type does not elaborate.**
    `{0, 1, c} : Finset ℚ` with `c : ℕ` fails with `failed to synthesize Singleton ℕ (Finset ℚ)`;
    `{(0 : ℚ), 1, (c : ℚ)}` works.  The same shape appears whenever a set is indexed by a `ℕ` parameter.
32. **`rw [Finset.mem_insert, Finset.mem_singleton]` does NOT iterate.**  For a three-element set the
    second rewrite must be `mem_insert` again, and the failure reads `Did not find an occurrence of the
    pattern` — which looks like a missing lemma.  Use `simp only [Finset.mem_insert, Finset.mem_singleton]`,
    in goals and at hypotheses alike.
33. **`subst h` may substitute the WRONG WAY.**  With `h : n = c` (`n` from an `ext`, `c` a parameter) it
    replaced `c` by `n`, leaving a goal in which `c` no longer occurs — reported as `Unknown identifier
    'c'`, i.e. as a symptom far from the cause.  `rw [h]` states the direction explicitly.  Rule: use
    `subst` only when one side is a local hypothesis you are deleting on purpose.
34. **`Nat.cast_inj.mp` needs BOTH sides to be casts.**  From `(n : ℚ) = 1` it does not apply (`1` is a
    literal, not a cast); the `rw` failure prints the pattern it wanted, which is the tell.  For
    `(n : ℚ) = 1 -> n = 1` use `exact_mod_cast h`.
35. **`rw` cannot unfold a `def` used as a predicate.**  `rw [adm_iff_quadratic]` does not match a goal
    `adm1 c` where `adm1 c := adm 1 c`; rewrite through the explicit form (`(adm_iff_quadratic 1 c).mpr`).
    Similarly `Finset.notMem_empty` is a PROOF, not an iff, so it is not a `rw` argument at all.
36. **`absurd a b` needs `b` oriented to refute `a`.**  `no_rational_eq_lam1 c : (c:ℝ) ≠ lam1` refutes the
    hypothesis `lam1 = (c:ℝ)` only after `Ne.symm`.  And `h.not_lt` is not a field of an order hypothesis
    in this Mathlib (`Real.lt.not_lt` does not exist): use `not_lt.mpr (le_of_lt h)`.
37. **A calibration can be wrong on the EXPECTED side.**  Measured 2026-09-28: a script's own table printed
    `N({0,1,7/4}) = 2` in one section while a check in another section asserted it was `1`, and the check
    failed.  The table was right.  So when a calibration fails, the first question is WHICH SIDE is wrong —
    and the record must say.  Two related forms from the same window: (a) the DISPLAY of a test can be
    wrong while the test is right (a cleared quadratic's linear coefficient was written `-4c` instead of
    `-8c` in the printing helper only — the working predicate was correct), and the tell was that the
    displayed value disagreed with a PUBLISHED one (`23/16` against `167/16`); (b) a documented number with
    no command that prints it is unverifiable, which is why the display helpers get their own calibration.
39. **Ask whether the SAME NUMBER already appeared in an earlier carrier of the same campaign.**  A
    quadratic stated as `24 l^2 - 50 l + 12 = 0` (roots `(25 +- sqrt 337)/24`) failed `nlinarith` at
    `l = (25 + sqrt 1201)/24`, where it evaluates to 36; the correct one, `12 l^2 - 25 l - 12 = 0`, is
    the campaign's OWN earlier `12 be^2 - 25 al be - 12 al^2 = 0` -- **same discriminant 1201** -- proved
    in a previous carrier. The cross-check was available the whole time and was only used after the
    failure. When a numeric identity refuses to close, `grep` the campaign's carriers for the constant.
40. **`split_ifs <;> omega` does NOT work on an equation between two `if`-expressions** -- `omega` sees
    the `if`s as opaque atoms. Use `have h0 : ¬ (...) := by omega` then `simp only [h0, ite_false, ...]`,
    one `have` per branch. Two details: the hypothesis you need may be the REVERSED one (`1 = k + 2`
    rather than `k + 2 = 1`, because that is the orientation `ite` is stated with), and the linter's
    "unused simp argument" WARNING is what reveals the wrong orientation.
41. **A polymorphic `Polynomial.map` lemma needs its ring hom supplied explicitly.** `rw [map_quartic]`
    does not match; `rw [map_quartic (Int.castRingHom (ZMod 5))]` does. (And `if_neg` is deprecated in
    this Mathlib -- `ite_eq_right` is the replacement -- so a `rw` with it fails on two counts.)
42. **`ZMod p` arithmetic wants `decide`, not `norm_num`, when the two sides are both in `ZMod`.** A
    `norm_num` on `(144 : ZMod 5) = 4` fails silently into an unsolved goal; `decide` closes it. But the
    COEFFICIENT statements (`g5.coeff 3 = 2`) do want `norm_num [g5, coeff_add, coeff_sub, coeff_C_mul,
    coeff_X_pow, coeff_C, coeff_one, coeff_X]` -- `simp` alone leaves `(coeff 1) n` subterms behind.
    `Monic` and `natDegree` are `monicity!` and `compute_degree!`.
43. **Monotonicity of `a + sqrt (a^2 + c)` in `a` (for `c >= 0`)**: prove it by the CONJUGATE
    identity, not by a sign split.  Multiplying the increment by `S_a + S_b` (where
    `S_x = sqrt (x^2 + c)`) gives `(b - a) * (S_a + S_b + a + b)`; both factors are non-negative because
    `S_x >= |x| >= -x` (from `Real.abs_le_sqrt` applied to `x^2 <= x^2 + c`, plus `neg_le_abs`).  The one
    degenerate case `S_a + S_b = 0` forces `a = b = 0` and `c = 0` (via `pow_eq_zero_iff`) and is
    discharged separately.  Nice property: this never needs a derivative, so a claim whose prose argues
    through "the derivative's numerator is non-negative" can be carried by dissolving the sign question
    instead of answering it.  `linarith` at the end needs the `mul_nonneg_iff_of_pos_left` step to turn
    `0 <= (S_a+S_b) * X` into `0 <= X`.
44. **The quadratic formula as an EQUIVALENCE, without `Real.sqrt` side conditions**: with
    `h rho : 0 <= T^2 - 4*D` and `s^2 - T*s + D = 0 <=> (2*s - T)^2 = T^2 - 4*D` already proved, do
    `rw [Real.sq_sqrt hrho]` under a `have h' : (2*s-T)^2 = (sqrt (T^2-4*D))^2` and then
    `sq_eq_sq_iff_eq_or_eq_neg`; the reverse direction builds the equality from the disjunct with
    `ring`.  Going through the squared form is what makes both directions one-liners.
45. **`Field (ZMod p)` needs `instance : Fact (Nat.Prime p)` in scope**, and without it
    `NoZeroDivisors` is absent, `Nat.cast_inj` is unavailable, and `omega`/`linarith` are useless
    (there is no order).  For `ZMod` calculations: scalar equalities by `decide`; polynomial
    COEFFICIENTS by `norm_num [poly, coeff_add, coeff_sub, coeff_C_mul, coeff_X_pow, coeff_C,
    coeff_one, coeff_X]`; `Monic` by `monicity!`; `natDegree` by `compute_degree!`.  A whole
    irreducibility proof over `Z` can then rest on ONE `decide` over all `p^4` coefficient quadruples
    (`(X^2 + C a * X + C b) * (X^2 + C c * X + C d) ≠ g`) plus ONE `decide` over the `p` roots --
    with the degree-4 case analysis done by `Monic.irreducible_iff_natDegree` and the linear cases by
    `dvd_iff_isRoot`.  (Mathlib's Gauss lemma is stated for `Z -> Q` and for MONIC polynomials; for
    `Z -> ZMod p` on a non-monic primitive polynomial the bridge must be written by hand.)
46. **Never put a commit message or a tool argument in a double-quoted shell string if it contains
    backticks.** ``--note "… `Polynomial.C` …"`` runs `Polynomial.C` as a command substitution and
    silently deletes it; the same 2026-09-28 note lost six words before it was noticed. Use a quoted
    heredoc: `--note "$(cat <<'EOF' … EOF)"`, or `git commit -F - <<'EOF'`. This has now happened three
    times in one campaign — twice to commit messages, once to a beacon note — and each time the damage
    was invisible until the text was read back.

    **THE SAME DISCIPLINE APPLIES TO EVERY NUMBER IN A MESSAGE, not only to backticks.**  Five times in
    this campaign a commit message was wrong and no file was (the fifth: a handoff described as "242
    lines" when `git show <c>:<path> | wc -l` prints 245 at that commit and 263 after the next edit).
    The pattern is specific: **the numeral that goes wrong is a SIZE or a COUNT of the artifact being
    described — a name, a line count, a delivered figure — and never the mathematics.**  The check is to
    print the quantity FROM THE COMMIT before writing it down (`git show <c>:<path> | wc -l`, `git show
    --stat --oneline <c>`), exactly as this skill already requires for every number in a record.  Rule:
    if the command that would print it has not been run, the numeral does not go in the message.  When a
    message is already committed and wrong, correct it with an EMPTY commit that quotes the printed value
    and states which side was wrong — do not rewrite history.

47. **`fin_cases` produces a `Fin.mk` SPELLING, and no limited `simp only` list reduces it.** With
    `i : Fin 5` and `ci := ![c0, c1, c2, c3, c4]`, `fin_cases i` turns `ci i` into `![…] ⟨3, ⋯⟩` — so
    `simpa only [ci, c3, LinearMap.sub_apply, …]` leaves the residual goal showing the raw vector
    application, and the rewrite list looks wrong when in fact the *index* is.  Full `simp [ci, c3, …]`
    does reduce it (the `Matrix.cons_val_*` lemmas are `@[simp]`, which `simp only` does not pick up
    unless listed).  Measured 2026-09-28; the same shape in an earlier window left
    `A ((fun i => i) ⟨0,⋯⟩)` where `A 0` was expected, and made a true identity look false.
    **A `Fin` literal and its `Fin.mk` spelling are definitionally equal but not syntactically alike,
    so every `simp only`/`rw` list misses the second spelling.**  Remedy: full `simp` at that step, or
    `show`/`change` to the literal form first (the `show` often also removes the need for `fin_cases`).
48. **A `check` whose two sides come from the SAME helper verifies nothing, and it is invisible when you
    read the check.**  Measured 2026-09-28 — the second occurrence of this shape in two consecutive
    windows: a "the predicate does not depend on the fourth coordinate" slot compared
    `bad_clause(L, G, S)` with `bad_clause(L, G, S)`, both sides the same expression, and would have
    printed `[ok ]`.  The question is not "does the code look right" but **"what would this print if the
    helper were wrong?"**  If the answer is `[ok ]`, the check is a tautology.  Replace it with a SECOND
    ROUTE through *different* objects — here, the campaign's own numerator and discriminant against the
    clause list, data by data — which is the same discipline §7 requires of a count.

49. **The `ite`-reduction names have moved, and every old one is now a deprecation WARNING.**  Measured
    2026-09-28, four compile iterations on one definition.  With `f := fun t => if t ≤ 1/2 then 2*t^3 else t-1/4`,
    the three obvious reductions each fail one of the two constraints (compiles / no warnings):
    `rw [f, if_pos h]` works but warns (`if_pos` deprecated); `rw [f, dif_pos h]` does not even match —
    an `if` on a `Decidable` proposition elaborates to `ite`, not `dite`, so `dif_*` is the wrong family;
    and `simp only [f, h]` leaves `if True then … else …` UNDISCHARGED (the hypothesis simplified the
    *condition*, not the `ite`), while adding `↓reduceIte` then draws "unused simp argument" on the
    branches where the hypothesis alone sufficed.  **The warning-free, deterministic form is
    `rw [f, ite_eq_left h]` / `rw [f, ite_eq_right h]`** (`ite_eq_left h : (if c then a else b) = a`,
    `ite_eq_right h : … = b`).  For a branch taken at a *literal* value, `ite_eq_left (by norm_num : …)`
    supplies the side condition without a separate `have`.  When the two branches are needed in one
    proof, name them (`have e1 : f b = 2*b^3 := by rw [f, ite_eq_left hb2]`) rather than chaining `rw`s
    across a `by_cases`.
50. **`rw [← Real.rpow_one x]` rewrites EVERY occurrence of `x`, including ones inside a base already
    being rewritten.**  Measured 2026-09-28: to turn `(1/4)^p ≤ 1/4` into the shape
    `x^y ≤ x^z ↔ z ≤ y`, `rw [h1, ← Real.rpow_one (1/4)]` also hit the *base* of `(1/4)^p`, producing
    `((1/4)^1)^p ≤ …` and a type mismatch.  Two fixes, both needed in practice: (i) do not rewrite an
    exponent to `1` in place — prove a **standalone iff lemma in the exact shape** the monotone-rpow
    lemma wants (`theorem quarter_rpow_le_one_iff {p : ℝ} : (1/4:ℝ)^p ≤ (1/4:ℝ)^(1:ℝ) ↔ 1 ≤ p :=
    Real.rpow_le_rpow_left_iff_of_base_lt_one (x := 1/4) (y := p) (z := 1) …`) and `simpa using` it;
    (ii) write the exponent literal as **`(1:ℝ)`**, not `1` — bare `1` elaborates as `HPow … ℕ` and
    the lemma's `ℝ`-exponent will not match, which reports as a type mismatch that looks like a wrong
    base rather than a wrong exponent type.  Also: the monotonicity lemmas are
    `Real.rpow_le_rpow_left_iff (1 < x) : x^y ≤ x^z ↔ y ≤ z` and
    `Real.rpow_le_rpow_left_iff_of_base_lt_one (0 < x) (x < 1) : x^y ≤ x^z ↔ z ≤ y` — **the direction
    flips for a base below 1**, and picking the wrong one proves the opposite inequality silently in
    the `↔`'s orientation.

51. **`simpa` cannot unfold an UNAPPLIED `Function.comp`, so a `Tendsto.comp` chain will not
    re-associate.**  Measured 2026-09-28: `Real.continuousAt_const_rpow … |>.tendsto.comp h` returns
    `Tendsto ((fun x => c ^ x) ∘ (fun n => 1 / n)) atTop (𝓝 (c ^ 0))`, and the goal
    `Tendsto (fun n => c ^ (1 / n)) atTop (𝓝 1)` cannot be reached with
    `simpa only [Function.comp_apply, one_div, Real.rpow_zero]` — `Function.comp_apply` fires only on
    an application `(f ∘ g) x`, and here the composition is not applied to an argument.  Full `simpa`
    fails the same way, and the error reads as a *function* mismatch rather than a rewriting gap.
    **Fix and rule: rewrite the LIMIT in the hypothesis, then close with `exact`.**
    `have hcomp := …comp h; rw [Real.rpow_zero] at hcomp; exact hcomp` — the remaining difference
    between `(f ∘ g)` and `fun n => f (g n)` is definitional, so `exact` accepts it once the `𝓝`
    arguments agree.  Related traps met in the same build: `Real.lt_sqrt (hx : 0 ≤ x) : x < √y ↔ x² < y`
    has its hypothesis on the **left** operand while `Real.sqrt_lt' (hy : 0 < y) : √x < y ↔ x < y²`
    has it on the right, and passing the wrong side reports "did not find an occurrence of the pattern"
    instead of an unsatisfied-hypothesis message; `max_div_div_right'` is not what `rw` finds — the
    usable form carries the hypothesis, `max_div_div_right (hc : 0 ≤ c) a b`; `div_lt_iff` does not
    exist, it is `div_lt_iff₀` / `lt_div_iff₀`; and `positivity` will not derive `(n:ℝ) - 1 ≥ 0` from
    a *bound on* `n` in context (nor `0 ≤ J2` from a hypothesis of the same name) — write an explicit
    `Nat.cast_nonneg` / `div_nonneg` and `linarith`.
52. **A table whose column was computed from a FORMULA you never measured is the printing rule's
    cleanest failure — and here measuring it reversed the row's conclusion.**  Measured 2026-09-28: an
    instrument printed an `eps`-window column from the assumed law `2 eps / n` (i.e. `n^{-1}`) while
    the code that would have measured it was a `for eps in (…): pass` loop.  The exact solution is
    `2 eps J² (n-1) / n`, i.e. **`O(1)`** — the column's *stated scaling law* was wrong, not just its
    digits.  The same first draft carried three other members of the shape (a tautological `assert
    2*M**1 == 2*M`, an `… if False else None` dead expression, a check ending in `or True`): **four in
    one draft, in the fifth consecutive window of the campaign's same recurring shape.**  Two
    consequences for a probe script: (i) grep your own draft for `if False`, `pass` on the line after a
    loop head, `or True`, and any `assert a == a` before running it; (ii) when a table's column is a
    *scaling law* rather than a number, treat it as a claim to be measured at two or more sizes, never
    as a formula to be printed — the measurement is what changed the conclusion here.

53. **`Finset.sum_fiberwise` splits a sum into the fibres of ANY map into a `Fintype`, and it is the
    whole of "do it for `m` classes".**  Measured 2026-09-29: the shape is

        Finset.sum_fiberwise (s : Finset ι) (g : ι → κ) (f : ι → M) :
            ∑ j, ∑ i ∈ s with g i = j, f i  =  ∑ i ∈ s, f i          [DecidableEq κ] [Fintype κ]

    (and `Finset.sum_fiberwise_of_maps_to (∀ i ∈ s, g i ∈ t)`, `Fintype.sum_fiberwise`).  A campaign had
    built a `Bool`-labelled two-class split across THREE windows, one `Finset` rewrite-order lesson at a
    time; the general `Fin m` case then closed in ONE lemma, with no induction on the class count —
    because the split is by the FIBRE of a map, not by a boolean predicate.  **Rule: when a proof
    inducts on the number of classes/predicates/sectors, look for the fibrewise identity first.**  The
    companion is that `Finset.sum_filter` and this lemma are DIFFERENT tools: `sum_filter` is the `m = 2`
    case written with a predicate, and it is what makes a two-class proof look like it needs the label
    to be a `Bool`.
54. **A TYPE ASCRIPTION on an application whose type is not yet fixed decides that application's
    elaboration.**  Measured 2026-09-29: `(Finset.univ.sup (fun c => (fibre c).card) : ℤ)` sets the
    EXPECTED type of `Finset.sup` to `ℤ`, so `sup` elaborates at `β := ℤ` and instance search fails with
    `failed to synthesize instance of type class OrderBot ℤ` — repeated FIVE times, once per occurrence,
    each error reading as "the wrong type" rather than "the ascription landed on the wrong side of the
    application".  **Fix and rule: name the intermediate at its OWN type (`def classCard … : ℕ`) and cast
    at the use site; never ascribe the type of a sub-term whose type is still a metavariable.**
55. **An implicit argument that a coercion tactic cannot pin reports as the inequaliTY being wrong.**
    Measured 2026-09-29: `exact_mod_cast Finset.le_sup (Finset.mem_univ c)` over a `ℕ`-valued
    `Finset.univ.sup (fun c => …)` produces

        mod_cast has type ?m.177 c ≤ univ.sup ?m.177 but is expected to have type
          #{j | cOf j = c} ≤ univ.sup fun c => #{j | cOf j = c}

    i.e. the message shows an UNIDENTIFIED `?m.177` and reads as a mathematical mismatch.  Fix: name the
    arguments — `Finset.le_sup (s := Finset.univ) (f := fun c => …) (Finset.mem_univ c)`.  Same family as
    §10b's `rw [← Finset.prod_univ_sum]` item: **an implicit argument the tactic cannot see looks exactly
    like a wrong statement.**
56. **A `rw` can be CORRECT and still land on the wrong SIDE, which looks like a broken tactic.**
    Measured 2026-09-29: to move `2^n` inside `∑ c, 2^n * f c` against a goal shaped
    `2^n * ∑ = 2^n * ∑`, `rw [← Finset.mul_sum]` rewrites the **first** match — the LEFT of the
    equation — and leaves the right alone, so the goal becomes `2^n * ∑ = 2^n * ∑`, the two sides now
    syntactically different, and the following `Finset.sum_congr` fails with a type mismatch between two
    sums.  The fix is the FORWARD direction on the right-hand side: `rw [Finset.mul_sum]`.  This is the
    same "which side does the step land on" family as the recorded `div_eq_iff`-before-`field_simp` and
    "sum each row first" items; it is a RECURRENCE, so check the side a `rw` will be applied to before
    blaming the lemma.
57. **A SHADOWED BINDER in a lemma's own statement makes a well-typed name look ill-typed.**  Measured
    2026-09-29 against `Finset.sum_fiberwise`, whose own statement binds its outer variable as `j` (of
    the LABEL type): writing `Finset.sum_congr rfl (fun j hj => …)` against the rewritten goal shadows
    the element (of type `Fin k`) with the label (of type `Fin m`), and the error is
    `The argument j has type Fin m but is expected to have type Fin k in the application cOf j` — which
    reads as a type error in the mathematics.  Fix: name the binders distinctly (`j` for the label sum,
    `i` for the element sum).  **When a Lean error quotes a term you believe is well-typed, check
    whether a binder of a LEMMA you just rewrote with is shadowing yours.**

58. **A claim whose deciding quantity is a DERIVATIVE AT A CRITICAL POINT is not a Sturm problem.**
    Measured 2026-09-29: a claim asserted "the polynomial `P` has exactly one positive real root AND the
    curvature at the critical point is negative", and the campaign's own handoff had booked it as needing
    a Sturm sequence because Mathlib has none.  Neither half of the *curvature* part needs one: at a
    critical point `P(t*) = 0`, so the second derivative of `R` (with `R' = 4P/(1+t²)³`) loses the
    second term of the quotient rule and equals `4 P'(t*)/(1+t*²)³` — **the curvature's SIGN is `P'(t*)`'s
    sign, and `P'(t*)` is a two-line ring identity**.  Sturm is needed only where the root COUNT is
    itself the content.  **Rule: before building a Sturm sequence, ask whether the claim's quantity is a
    derivative at a point or a count on an interval.**
59. **A CONJUNCTION's clauses can have DIFFERENT thresholds, and a check that "they coincide" is the
    cheapest way to find that out.**  Measured 2026-09-29: the same claim's two halves ("exactly one
    root" and "negative curvature") were assumed to fail together; a two-sided check
    (`(count == 1) != (curvature < 0) → FAIL`) reported 2 exceptions on a 15-point grid, and *the
    exceptions were the result*: the root count fails strictly EARLIER (`r3 ≈ 2.4624`) than the curvature
    (`r* ≈ 2.6829`).  A one-sided reading (`if count == 3: assert curvature > 0`) would have printed a
    clean run and missed the whole three-range structure.  **When a claim is a conjunction, write the
    check that FAILS if the clauses disagree, not the one that fails only if both are wrong.**
60. **A SINGLE FLOAT in an exact-arithmetic instrument is a NON-TERMINATION, and it looks like a bad
    bracket.**  Measured 2026-09-29: a Python Sturm sequence hung; the cause was one coefficient written
    `* (25/12)` — in Python 3 `25/12` is FLOAT division.  With a float coefficient, the long-division
    remainder's `a[-1] == 0` test never fires and the loop **never terminates**.  The symptom is a
    checker that produces NO output at all, which reads as "my bracket is right and the predicate is
    wrong".  **Rule: in an instrument that is supposed to be exact, every division that produces a
    COEFFICIENT must be `Fraction(n, d)`; `x/y` in a coefficient is a bug even when `y` divides `x`.**
    Companion: a wrong discriminant is detectable for free by testing it at a point where the
    discriminant MUST vanish (here: `r*`, where the critical point becomes a double root).
61. **`HasDerivAt.add` does not produce the function shape a human writes, and `simpa` reports the
    mismatch as if the GOAL were a different theorem.**  Measured 2026-09-29: with
    `h := (hasDerivAt_const (x := t) (c := 1)).add ((hasDerivAt_id t).pow 2)`,
    `h : HasDerivAt ((fun x => 1) + id ^ 2) (0 + ↑2 * id t ^ (2 - 1) * 1) t`, while the intended
    statement is `HasDerivAt (fun s => 1 + s^2) (2 * t) t`.  `simpa using h` fails, and the error quotes
    the EXPECTED type **after simplification**, which reads as though a different theorem were being
    proved.  Neither `exact h` nor `simpa [Pi.add_apply, id]` works.  What works is
    `convert h using 1` **followed by two bullets**: `ext s; simp` for the function equality and
    `simp [id]` (or `ring`) for the value.  Note also that in the VALUE goal `t * 2 = id t * 2`, `ring`
    fails because `id t` is not reduced — `simp [id]` is the right closer.  Record such a fact as a
    NAMED helper once it is needed twice.
62. **Two linters report the SAME written line as doing nothing, in opposite directions.**
    Measured 2026-09-29: `convert h using 1 <;> ring` produced `unnecessarySeqFocus` where `convert`
    leaves exactly one goal (write `;` instead of `<;>`) and `unreachableTactic` + `unusedTactic` where
    it leaves NONE (delete the `ring`).  In one five-occurrence block, two of the five `ring`s were dead.
    Since a carrier must be warning-free, these are not cosmetic: they tell you that the line you wrote
    is not the line you think it is.

63. **For a MONOTONICITY claim, try the DIFFERENCE FACTORISATION before the derivative.**  Measured
    2026-09-29: to show a quartic is increasing on an interval, two derivative routes failed and the
    algebraic one worked in three lines.  (a) `simp` does NOT compute `deriv` of an explicit polynomial
    — it rearranged the goal into unordered monomials and LEFT `deriv` in it, so the following `ring`
    had nothing to do and the error advises `ring_nf` on a goal that is not polynomial at all.  (b) The
    `HasDerivAt`-combinator route gives the value correctly, but `convert h.deriv using 1` leaves a goal
    comparing `deriv (fun x => ...)` with `deriv ((fun x => c) + fun x => ...)`, which neither `ring` nor
    `simp` closes because the difference is only `Pi.add_apply`.  (c) What works: prove
    `f y - f x = (y - x) * G x y` by `ring`, then `0 < G` on the region by `nlinarith`.  **A difference
    factorisation also tends to be STRONGER than the box version** — see the next item.
64. **THE `unusedVariables` LINTER IS A FINDER, and it fires in two opposite directions.**  Measured
    2026-09-29, twice in one hour.  (i) A theorem whose proof never uses one of its hypotheses is a
    DIFFERENT theorem than its author meant: `k1_lt_k0 (k) (hk : 5/2 ≤ k) (hroot : quartic k = 0) :
    k1 < k` with proof `lt_trans ... hk` asserts the comparison for EVERY `k ≥ 5/2`, not for the root.
    The fix is to NAME the object (`k0 := Classical.choose root_unique`, plus a `k0_spec` lemma), not to
    delete the hypothesis or rename it `_`.  (ii) A hypothesis that is unused may be unused because the
    statement is TRUE WITHOUT IT: `0 < G` needed no upper bound on `y`, so the box became a ray and the
    theorem got stronger.  **Never silence this linter with `_`; ask which of the two it is.**
65. **A DEFECT LOG IS A CLAIM LIKE ANY OTHER, and one written from memory of a discarded computation can
    be false.**  Measured 2026-09-29: a report section recorded that a docstring's `3895` had been `595`
    in an earlier draft and that the instrument caught it.  Re-reading the carrier showed **`595` had
    never been in it** — the two numbers were both mine, from working notes, and each was correct for its
    own statement (one a box lower bound, the other the value at the diagonal corner).  The false defect
    was replaced by the measurement it should have been (a grid scan reporting that the minimum of `G` on
    the ray IS at the diagonal corner).  **Before writing a defect, re-read the artefact; a defect entry
    that the artefact contradicts is worse than no entry.**
66. **A QUEUE ENTRY that no window re-checks becomes a false "cheapest item" that every later handoff
    copies.**  Measured 2026-09-29: a four-item queue labelled *"decided arithmetic on declared data —
    the cheapest, no new route needed"* had been re-stated in every handoff for ~35 windows.  Checking it
    against the artefacts: one item was ALREADY CLOSED by a later window, one was not decided arithmetic
    at all (the run's own certificates were irrational: `-5 sqrt66/66`, `-sqrt51/51`, `-3 sqrt59/59`, and
    the "pair" was one vector used twice), one was a 19683-member enumeration, and one could not be
    settled in the budget.  **When a handoff names the cheapest next item, spend the first minutes
    re-measuring that claim rather than trusting it — the record's own triage ages.**

67. **WHEN A CLAIM's DATA ARE PRINTED IRRATIONAL, ask whether a RESCALING makes them rational — the
    answer decides which class the item is in.**  Measured 2026-09-29: a run's five "exact rational
    certificates" were `-5 sqrt66/66`, `-sqrt51/51`, `-3 sqrt59/59` — irrational — and the handoff, the
    carrier's own NOT-CARRY line and the item's triage all called them rational.  They are rational
    AFTER clearing the norms: the unit vectors enter the functional only through `U/|U|`, so
    `F(u,u) = 4 U0^2 U1^2/(U.U)^2 + 2` and `F(v,v) = 4 V0^2 V1^2/(V.V)^2 + 2 (U.V)^2/((U.U)(V.V))` for the
    RAW triples, with the scale factor a positive product of squared norms.  Five inequalities that
    looked like real-algebra became five `norm_num`s.  **Rule: before filing an irrational-certificate
    item into the expensive class, check whether the functional is homogeneous — a ratio of homogeneous
    polynomials is rational on raw integral data.**
68. **A BRANCH-DEPENDENT certificate must be SCANNED BRANCH BY BRANCH, and the first version of a scan
    that ignores the branch reports a REFUTATION of a correct certificate.**  Measured 2026-09-29: the
    sharp supremum claim is `K = 2c^2` for `s <= c` and `K = 1/(2s^2)` for `c <= s`; scanning the first
    major minor with `K = 2c^2` unconditionally gave a minimum of `-1` at `c = 0, a = e_y` — exactly the
    point where the OTHER branch's `K` is smaller.  Branch by branch the minimum is `0` and attained.
    **The tell is that the reported minimum sits at a boundary of the parameter region** (here `c = 0`),
    which is where branches meet; a minimum of a "should be nonneg" quantity at a region boundary should
    be re-read as a branch question before it is written down as a counterexample.
69. **A BOUND and a VALUE look alike in prose, and the same wrong-corner defect recurred one window
    later.**  Measured 2026-09-29 (twice, windows 51 and 52): a hand computation using an interval
    hypothesis produced `595` where the quantity at the diagonal corner is `3895`.  Both numbers were
    correct for their own statements; only the instrument's grid says which one is the minimum.  **When a
    docstring carries a number, the instrument must print that number's identity (here: "the grid
    minimum, attained at (5/2,5/2)"), not merely a number in the same neighbourhood.**
70. **A "before" count remembered instead of measured is a defect waiting to be noticed.**  Measured
    2026-09-29: a report's first draft said `62 -> 72`; the measured pair (a `git show HEAD:<file>` piped
    through the same declaration regex the probe uses) is `61 -> 72`.  **Take delta counts from the
    repository, at the same commit boundary the probe measures, not from memory.**

71. **A CONTROL THAT IS DEAD CODE IS WORSE THAN NO CONTROL: it reads as evidence in the source.**  Measured
    2026-09-29: a run's docstring asserted "the interior critical point is the UNIQUE root in `(0,1)` of
    `Q`", and its script carried

        Q_num = Q.subs({t_: 1, l2_: 1})
        root_count_ok = True

    under the comment *"the unique-root control on the declared grid"*.  **Both identifiers occur exactly
    once in the file** — read by nothing — so the uniqueness was asserted and never measured, and the
    claim turned out to be FALSE.  **Rule: when a claim's evidence is a variable, grep for its second
    occurrence; `count(name) == 1` on a name that looks like a flag or a control is the whole check.**
72. **A SQUARED equation has TWICE the roots, and a claim of uniqueness about a squared equation is
    almost always wrong.**  Measured 2026-09-29: the run's `Q(gamma) = 0` was the square of the cleared
    critical equation `(2(t^2-1)g + L) w = 2 t (2 g^2 - 1)` (`w^2 = 1 - g^2`), so it also held at the
    opposite sign's solutions.  On 25 declared data the distinct-root count in `(0,1)` was 2 at fifteen,
    1 at seven and 3 at three — and the extra roots carried the OPPOSITE branch sign in 15 of 15 cases.
    **Before believing "the unique root of `p`", check whether `p` came from squaring something; the
    branch sign is the quantity that separates the two families.**
73. **A comparison against a ZERO sign is not a comparison, and an ENDPOINT is not an interior point.**
    Measured 2026-09-29, in the same instrument: the first version of a sign comparison counted data where
    the reference sign was `0` (the declared root was a DOUBLE root there) and counted a root at
    `gamma = 1` as an interior one.  Both were excluded in the second version — **and the exclusion was
    COUNTED and printed** (`1 degenerate datum`) rather than silently dropped, so a reader can see the
    scope of the comparison.
74. **A product of two polynomials of degrees `a` and `b` has `a + b + 1` coefficients — write the length
    from the operands, never from memory.**  Measured 2026-09-29: `A2 * (1 - g^2)` is degree 4 and the
    slot list was written `[F(0)] * 4`.  The `IndexError` was immediate and harmless; **the same
    off-by-one inside a `while` loop would have silently truncated the polynomial** — which is the same
    family as the single-float non-termination (item 60): a size, like a type, must come from the data.

75. **A defect found by hand is a CLASS until a sweep says otherwise — and the sweep must be CALIBRATED on
    the hand instance.**  Measured 2026-09-29: a run asserted a uniqueness while its own control for it was
    dead code (`Q_num`, `root_count_ok = True`, read by nothing).  Sweeping all **556** run scripts for the
    same shape — a name assigned `True`/`False` whose identifier occurs exactly once in its file — found
    **4** instances, and `[0]` of the sweep requires it to REDISCOVER the hand one with its line and the
    comment above it.  **A sweep whose calibration is not the instance you already know is measuring
    something else.**
76. **THE SAME SYMPTOM HAS SEVERAL SHAPES, and reporting only the symptom's count calls them all equally
    bad.**  Measured 2026-09-29, the four never-read flags were three shapes: **A1** the comment names a
    control the code never writes (the dangerous one — the source READS as evidence); **A3** a dangling
    entry in a property table whose siblings ARE read (here the one entry omitted was the property the
    claim is NAMED after); **A2** a leftover initialiser whose block computes its counters and then
    REPORTS A DIFFERENT predicate (harmless — the verdict is computed).  **Classify by what the code
    around the flag does, and compute the classification rather than narrating it.**
77. **A CODEBASE's own naming convention is a free classifier for its evidence.**  Measured 2026-09-29:
    the runs mark a legitimate literal check with `..._is_cited_not_claimed`; of 16 literal checks 3 carry
    the marker and 13 do not.  The marker is the difference between a DECLARED scope and an UNCOMPUTED
    verdict, and it costs one `"cited" in name` to split the family.  **Before calling every literal a
    defect, look for the convention that distinguishes them — and if none exists, say that a convention
    is missing, which is itself the finding.**

78. **EVERY MEMBER SET IN A RECORD MUST COME FROM A COMMAND RUN FOR IT — not from an earlier screen.**
    Measured 2026-09-29: a report's first draft listed four runs for a defect class, and **all four were
    wrong** — they had been transcribed from the tail of an earlier run's stdout instead of from the
    instrument's own output, which printed the true four with file names and line numbers ONE COMMAND AWAY.
    Nothing in the draft was checkable by the compiler.  **If a count is in the record, the members are
    too, and both come from the same invocation.**
79. **A CLASSIFIER THAT CAN SILENTLY DEFAULT IS THE SAME DEFECT AS A CHECK WHOSE VALUE IS A CONSTANT.**
    Measured 2026-09-29: the first version of a classifier fell through to "not a literal" whenever it
    could not find an enclosing header, so two genuine literals were silently reclassified by the ABSENCE
    of evidence.  The fix was to give the fall-through its own category (`P4`/`P5`) and **assert its count
    is zero**, so an unclassifiable item is a FAILURE.  **Give every default a name and make it a check.**
80. **WHEN A CLASSIFIER KEEPS BEING WRONG, ITS DISCRIMINATOR IS ON THE SURFACE OF THE CONDITION, NOT ITS
    SUBJECT.**  Measured 2026-09-29, three attempts at "is `checks[k] = True/False` a literal?": (a)
    *indentation* — wrong in both directions; (b) *"does the guard contain a comparison sign"* — counts
    `if MODE == "CITAUDIT_CIT":` as a data test, so two genuine literals became "computed verdicts"; (c)
    **the guard's SUBJECT** — a guard on a MODE SELECTOR leaves the value a constant; a guard on MEASURED
    DATA makes it computed.  **Ask what the condition is ABOUT, not what it is written with.**
81. **A TEXT FILTER ON WORDS CANNOT SEPARATE A DOCSTRING FROM A COMMENT THAT QUOTES IT — and the failure
    is a FALSE NEGATIVE about someone else's code.**  Measured 2026-09-29: a search for lines containing
    `(IE)` and `maximum` returned the code line `ie = max(2 * l2, 1 + t * t)  # row (IE)'s e_z maximum`,
    because the comment quotes the docstring's words; combined with a "normaliser" that stripped spaces
    but not `*`, the instrument reported that the run does NOT compute the control it names — the opposite
    of the truth.  **Fix both: exclude code by its own shape, cut expressions at the comment marker, and
    justify the normal form by the two syntaxes being compared (docs write `2 lambda^2`, code writes
    `2 * l2`).**

82. **A LIST OF VALUES IS NOT A LIST OF COEFFICIENTS — and the wrong one still COMPUTES.**  Measured
    2026-09-29: an instrument built two polynomials as `[p(j) for j in range(5)]` (evaluations at five
    points) and fed them to a gcd routine, so it computed the gcd of two VALUE VECTORS.  It returned
    `gcd = 1` at every parameter value — including the two where both polynomials visibly vanish at a
    known common root.  **The tell is not an error but a CONSTANT: an answer identical at every input,
    including inputs where the answer is visibly wrong, is the signature of an API mismatch.**  The fix:
    build coefficient lists by exact polynomial multiplication and CALIBRATE them against the closed form
    before the routine is used.
83. **EVALUATING A POLYNOMIAL AT A PARAMETER VALUE MUST BE COMPUTED, NOT READ OFF.**  Measured
    2026-09-29: a section asserted `Q(0,L,g) = L^2 (1-g^2)` on the reasoning that "the `t^2` in the term
    `4 t^2 (2g^2-1)^2` vanishes at `t = 0`" — forgetting that the OTHER coefficient is `2(t^2 - 1)`, which
    is `-2` at `t = 0`, not `0`.  `ring` refused the goal.  This is the same family as the wrong-corner
    defect (items 69 and the window-51 one): **a substitution at a boundary value changes every
    coefficient that depends on the parameter, not only the ones that look like they vanish.**
84. **A HARNESS THAT CHECKS A DERIVED ARTEFACT MUST COMPARE IT TO ITS SOURCE, not only to its own
    report.**  Measured 2026-09-29: the probe's teeth check compares the `-- TEETH:` marker count to the
    compiler error count.  A teeth file that had fallen **90 lines behind** its carrier — missing a whole
    later section — passed, because both counts were 1.  **The tooth was then an assertion about an older
    carrier.**  The missing check is a diff of the derived body against the source body, asserting exactly
    one flipped line.  Measured over a tree of 28 such pairs, **12 were not one-line flips.**
85. **A PHRASE LIKE "THE ONE X" IS A COUNT, and a count in prose must be printed as a member set.**
    Measured 2026-09-29: a docstring said a parameter value was *"the one `lambda^2` where the shared factor
    is not exactly `(g-1)`"*.  The instrument printed the gcd at each declared value and found **two**
    exceptions (`lambda^2 = 0` and `lambda^2 = 2`).  The code was right and the prose was wrong.  **A
    docstring is a claim like any other: `the one`, `always`, `exactly` and `never` each need a printed
    member set behind them.**
86. **A PATCH SCRIPT'S INDICES MUST BE ASSERTED AGAINST THE TEXT THEY EXPECT, and the file restored from
    git between attempts.**  Measured 2026-09-29: two of three line-surgery attempts on a 400-line carrier
    were wrong — one took `i_wit - 1` for "the last conjunct line" (it was `i_wit - 2`, and the wrong
    choice silently clobbered the term's witness list), and one shifted a header block by an insertion
    that happened AFTER it.  Both were caught only because the script asserted on the anchor text and the
    file was recompiled; `git checkout -- <file>` between attempts was cheaper than repairing.  **Assert
    the anchor, assert the expected trailing token (`:=`), and re-derive indices after every insertion
    rather than shifting them.**

87. **A SUFFICIENT-LOOKING PROOF ROUTE MUST BE TESTED AGAINST THE MAXIMISER, NOT AGAINST THE BOUND.**
    Measured 2026-09-29: to carry a sharp supremum grid-free, the natural route was Cauchy-Schwarz on the
    components of the point followed by a one-variable discriminant whose sign IS the case split.  It
    reads as a proof and it is LOSSY.  The test that killed it: **at the point that MAXIMISES the
    quantity, is the inequality you invoked TIGHT?**  Here Cauchy-Schwarz is tight iff a condition on the
    point alone (`k = 0`), and the maximisers fail it.  **Derive the criterion as an explicit condition,
    then measure the maximiser against it — a sufficient bound and a sharp value differ exactly at the
    maximiser, and nowhere else.**
88. **A MARGIN'S ZERO IS NOT ATTAINMENT when both sides vanish at the same point.**  Measured
    2026-09-29: an instrument reported the margin `a_0^2 a_1^2 - S(1-(u.a)^2)` as `0` at the grid's
    "maximiser" and the first draft read that as the sup being attained.  At `a = ±u` BOTH terms vanish,
    so the zero carries no information.  **Maximise the RATIO whose supremum is the value claimed, not the
    margin that only certifies it.**
89. **A SUPREMUM ATTAINED ONLY IN A LIMIT IS NOT MEASURABLE ON ANY FINITE GRID — which explains why the
    claim certifies it algebraically.**  Measured 2026-09-29: the ratio's supremum is approached as the
    point tends to a puncture, and on a 4912-point rational sphere the best ratio found was `64/101`
    against a claimed `S = 32/25`.  **If a grid cannot witness the value, do not read the grid as evidence
    FOR or AGAINST sharpness — say instead that the grid is the wrong instrument for that half.**
90. **`nlinarith` IS FORM-SENSITIVE FOR MATHEMATICALLY EQUIVALENT STATEMENTS.**  Measured 2026-09-29:
    `a^2 b^2 <= S (1 - t^2)` closed while the equivalent (multiply by 4) `4 a^2 b^2 <= 2 S (1 - t^2)` did
    not — and the pattern held across all nine data of the family.  **Try both normalisations, and MEASURE
    which members of a family close rather than assuming the route is uniform over them**; the measured
    member set is itself a reportable result.
91. **A PIECEWISE RULE IS NOT NECESSARILY A `max`/`min` OF ITS TWO VALUES — check it at one data point.**
    Measured 2026-09-29: a claim's two-case formula (`2c^2` for `s <= c`, `1/(2s^2)` for `s >= c`) was
    assumed to be `max` of the two, and a lemma built on that assumption was FALSE at `(4/5,3/5)`
    (`25/18 > 32/25` while `c^2 > 1/2`); the two values are EQUAL only at the switch point.  **Evaluate the
    two branches at one declared datum before writing any lemma that relates them.**

92. **A DIFF-LINE COUNT CANNOT TELL A FLIP FROM FORMATTING — classify by HUNKS.**  Measured 2026-09-29: a
    sweep that asked "is this derived file its source with exactly one assertion flipped?" counted diff
    LINES and thresholded at 2.  A one-line flip written inside a signature gives 2 lines; **the same flip
    with its marker on its OWN line gives 3**; a flip plus a re-wrapped docstring gives 4-6.  The sweep
    therefore reported **12** cases where the hunk metric (`difflib.SequenceMatcher` opcodes) finds **6**,
    and the sentence built on the number ("for each of those the tooth tests an OLDER carrier") was true of
    **one**.  **Print the METRIC next to the count, the way you print the members next to the count.**
93. **WHEN A DERIVED FILE MUST MIRROR A SOURCE, THE HEADER IS PART OF THE MIRROR.**  Measured 2026-09-29:
    the mirror check compared BODIES only, so a derived file whose header's "what this carries" list was a
    window old passed.  **Rebuild the header from the source's header** (keeping the derived file's own
    special paragraphs) rather than leaving it to drift.
94. **A FLIP IS ONLY A VALID TOOTH IF THE DECLARATIONS THAT USE THE FLIPPED ONE ARE FLIPPED TOO — and the
    harness's `errors == markers` test is what catches it.**  Measured 2026-09-29: flipping a lemma whose
    statement is consumed by a derived lemma either makes the derived one vacuous or produces a SECOND
    error.  The working pattern: flip the consumed statement (marked) AND the consumer's STATEMENT
    (unmarked, because it is the same tooth) so that exactly one declaration fails.  **The first attempt
    carried only the marked flip and the harness reported MISMATCH — that failure IS the calibration.**
95. **A GENERATED FILE'S OPENING TOKEN IS WORTH ITS OWN ASSERTION.**  Measured 2026-09-29: an assembly
    script opened a comment block with a single `/` instead of `/-`, so an entire Lean file became code and
    the compile produced nine parse errors (`unexpected token '/'`, `Failed to infer type of binder`).
    **Assert the generated file's shape (`startswith("/-\n")`, `"\n-/\nimport ..." in out`) before writing
    it — a one-character loss in a delimiter is silent everywhere except at compile time.**

96. **WHEN A CLAIM IS REFUTED BY A WRITTEN-DOWN CONTRACT, TRANSCRIBE THE CONTRACT — do not paraphrase
    it.**  Measured 2026-09-29: a census's contract reads `C_locus = B_locus \ {rank(M) = 1}`.  I wrote
    `rank <= 1` in my own independent walk and got `1920 / 1392 / 528` where the published counts are
    `1921 / 1441 / 480` — the ONE missing element is the ZERO matrix, which is rank 0 and therefore stays
    IN `C` and IN `A`.  The claim's prose ("a repeat not at the zero pair") invites the wrong reading.
    **Had the walk been checked only against itself, the off-by-one would have been recorded as a defect
    in the CLAIM.**  A calibration against an EXTERNAL published number is what caught it.
97. **A DEGENERATE CASE IS A SECOND BRANCH OF THE ALGORITHM, not an edge to skip.**  Measured 2026-09-29:
    reading a repeated root as the gcd of a cubic with its derivative handles a DOUBLE root (gcd of degree
    1) and silently drops a TRIPLE root (gcd of degree 2 — the root is `-b/2`).  The dropped case was the
    zero matrix, i.e. exactly the element the off-by-one above was about.  **Enumerate the degree cases of
    every gcd you take and say what each one means.**
98. **A CROSS-CHECK MUST COMPARE THE SAME QUANTITY, not the same-looking slice.**  Measured 2026-09-29: a
    comparison of my four-cell rank row against a printed five-column row called every row `DISAGREE` on
    the length alone — a false alarm that would have hidden a real disagreement had one existed.  **Slice
    both sides to the same fields, and assert the field list.**
99. **AN ASSERTION ON A GENERATED FILE MUST NAME THE QUANTITY, and "count of a substring" is usually the
    wrong one.**  Measured 2026-09-29, a SECOND window running of the window-58 lesson: asserting
    `out.count("\n-/\n") == 1` on a regenerated Lean file fired on a CORRECT file, because the BODY
    legitimately contains `/-! ... -/` section closings.  The right quantity was "the HEADER closes exactly
    once before the body begins" — i.e. a POSITIONAL condition, not a global count.

100. **EVERY REPLACEMENT IN A PATCH GETS AN ASSERTION — including the ones in a THIRD-PARTY file.**  Measured
     2026-09-29: a three-edit patch to an instrument asserted only the first anchor and left the other two
     `.replace()` calls bare, so **the script printed "instrument fixed" while two edits had not been
     applied**, and the instrument run next was the OLD one.  Window 56's rule (assert the anchor, re-derive
     indices, `git checkout` between attempts) applies to instrument and record patches, not only carriers.
101. **"THE TIE" AND "THE TIE'S VALUE" ARE TWO QUANTITIES, and conflating them turns a scoping fact into a
     refutation.**  Measured 2026-09-29: a run's sentence said a tie is "reached for `2^(N-1)` of the `2^N`".
     Measuring `tie AND value == N-1` together gave **0 of 4**, which would have been reported as the run's
     OWN sentence being false.  Separated: the tie holds for `2 of 4` and the value `N-1` for `1 of 4` —
     and the reason the tie holds at all is an algebraic identity (`-m_a^2 + 1 = 0`).  **So the sentence was
     UN-SCOPED rather than wrong: true in the family it was written about, false as a statement about the
     whole box.**  When a claim's sentence is quantified over a family, measure BOTH the family and the box.
102. **A SWEEP'S FILE FILTER MUST EXCLUDE THE DERIVED COMPANIONS.**  Measured 2026-09-29: a "which cells
     mention X" sweep over `*.lean` matched `<Cell>.axioms.lean` as a second cell, so an exact member-set
     assertion failed on a correct tree — a false alarm that would have hidden a real one.  Filter
     `.teeth.lean`, `.axioms.lean` and `.sibling.lean` explicitly, as the campaign's own probe does.

103. **A COMMIT HASH YOU WRITE BEFORE COMMITTING IS A NUMBER WITHOUT A COMMAND.**  Measured 2026-09-29: a
     window's beacon note ended with *"Bundle `20a2d4e`, root `0d7b1e2`"* — **both invented**, written
     before the commits existed.  The real pair came from `git rev-parse --short HEAD` in each repository.
     **This is the campaign's oldest rule (`每个数字都要有打印它的命令`) applied to its own bookkeeping**,
     and it is easy to break precisely when the note is written FIRST and the commit follows.  Either
     commit first and then quote, or omit the hashes and let the next reader run the command.
104. **A BARE CLAIM ID IS NOT A SEARCH KEY.**  Measured 2026-09-29: sweeping the carriers for the run
     `run-example` and for its claim ids `K1`-`K4` matched `C55GraphPlateau` on
     the bare string `K4` — which is the **graph** `K_4`, a completely different object.  The match was
     read by hand and rejected.  **Search on the run's directory name, and print the matched LINE before
     believing a match.**
105. **A BILINEAR OBJECT'S EXTREMUM IS A CORNER CHECK — look for that shape before reaching for calculus.**
     Measured 2026-09-29: a claim about where a bound is "maximal, and maximal ONLY there" had, on
     inspection, a right side that is bilinear in two variables on a box.  Its whole content is the four
     CORNERS (`1, t2, t2, 2 t2`), and the claim's threshold (`tau > 1/sqrt 2`) is exactly the corner
     comparison `2 t2 > 1` — which also explains the STRICTNESS (at `t2 = 1/2` two corners tie).  **Four
     `norm_num`s replaced a claim the queue had filed with the modulus itself.**  Statements of the form
     "maximal exactly at X" on a box are corner checks whenever the objective is multilinear.

106. **THE HYPOTHESES OF AN INFIMUM ARE NOT DECORATION.**  Measured 2026-09-29: the first draft of a
     `sInf`-based positivity statement dropped `Nonempty` and mis-ordered `le_csInf`'s arguments.  Without
     non-emptiness the statement is **about the EMPTY set's `sInf`**, which is a different (and vacuously
     true) proposition.  The working triple for a set `S : Set ℝ` is
     `csInf_le (hbd : BddBelow S) (hq : q ∈ S) : sInf S ≤ q`,
     `le_csInf (hne : S.Nonempty) (h : ∀ b ∈ S, a ≤ b) : a ≤ sInf S`,
     `le_antisymm` to pin a value.  **Check that each hypothesis is USED before believing the statement.**
107. **`ℚ` HAS NO `InfSet` INSTANCE IN MATHLIB — an infimum of rationals needs `ℝ` (or the instance built
     first).**  Measured 2026-09-29: `sInf` on `Set ℚ` fails to elaborate with *"failed to synthesize
     instance of type class `InfSet ℚ`"*, and the source tree contains **0** occurrences of `InfSet ℚ`,
     `InfSet Rat`, `ConditionallyCompleteLattice ℚ` or `... Rat`.  A campaign that works over `ℚ` for
     everything else must therefore state its infima over `ℝ` with the rational data cast in — and SAY SO
     in the header, because the next reader will otherwise "fix" it back to `ℚ`.
108. **`0 < every member` DOES NOT GIVE `0 < inf`: a positivity claim about an infimum needs a UNIFORM
     lower bound.**  Measured 2026-09-29: `{1/n : n > 0}` is all positive with infimum `0`.  So a claim
     phrased *"the drop holds with a POSITIVE modulus"* is a statement about the SHAPE of the domain (the
     degenerate point excluded from a compact piece), **not** a consequence of "the ratio is not attained
     at `0`".  **State the uniform bound as the hypothesis; it is the thing the row has to supply.**
109. **A STATEMENT THAT RESISTS LEAN BUT IS TRIVIAL IN EXACT ARITHMETIC BELONGS IN THE INSTRUMENT — and
     should be NAMED as such.**  Measured 2026-09-29: a `{1/n}` counterexample fought `le_of_forall_pos_le_add`
     for two rounds and was then measured in Python in three exact lines.  **Do not spend a window proving
     what a grid prints; record the split explicitly** ("the Lean side carries X; the instrument measures
     Y; they are not connected yet").

110. **THE TWO-PART SHAPE "v IS A MEMBER AND v BOUNDS EVERY MEMBER" IS SUFFICIENT, NOT NECESSARY -- the
     converse is FALSE.**  Measured 2026-09-29: `c* = v ↔ (v ∈ S ∧ ∀ s ∈ S, v ≤ s)` fails in the forward
     direction, because `{1/n}` has infimum `0` and `0` is not a member.  **And no compiler catches this
     kind of error**: the false statement sat in a draft until the forward direction was ASKED ABOUT.  What
     is true: the two-part shape gives `c* = v` (with `Nonempty` and `BddBelow` DERIVED from it), and if it
     holds for `v` then `c* = w ↔ w = v` -- the value is PINNED, which is what makes an evaluation
     well-posed.  **For a value-identification claim, ask which direction you can actually prove.**
111. **ASSERT WHAT THE HARNESS COUNTS, NOT WHAT THE TEXT LOOKS LIKE — third window running for this shape.**
     Measured 2026-09-29: a rebuild script required `out.count("-- TEETH:") == 2` for a flip whose marker
     appears once, so **the assertion fired on a CORRECT file and blocked the write**.  Earlier instances:
     a count of `-/` in a regenerated Lean file (window 58), a count of `\n-/\n` (window 59).  **Read the
     harness's counting rule from the harness (here: `markers = tsrc.count("-- TEETH:")`, then
     `errors == markers`), and assert THAT quantity.**
112. **AN ANONYMOUS-HYPOTHESIS PLACEHOLDER INSIDE A TYPE DOES NOT ELABORATE.**  Measured 2026-09-29: writing
     `∀ S : Finset ℝ, S.Nonempty → sInf ↑S = S.min' ‹S.Nonempty›` fails (`Tactic 'assumption' failed`);
     the hypothesis must be BOUND: `∀ S : Finset ℝ, ∀ h : S.Nonempty, sInf ↑S = S.min' h`.  The
     placeholders work in TACTIC position only.
113. **DO NOT WRITE A COUNT IN A REPORT OR A COMMIT MESSAGE BEFORE THE COMMAND THAT PRINTS IT HAS BEEN RUN.**
     Measured 2026-09-29: a report and two commit messages said "9 checks" for an instrument that reports
     **6**.  The report could be corrected; **the commit messages could not**.  This is the campaign's oldest
     rule, and it is broken most easily in the same breath as verifying ANOTHER file's count.

114. **A PAGE THAT CLAIMS TO RE-MEASURE MUST NOT INHERIT WHAT IT IS RE-MEASURING.**  Measured 2026-09-29: a new
     "standing frame" page described itself as the handoff head re-measured, then **reproduced the head's
     stale caveat verbatim** — that a whole-tree clean statement "cannot currently be printed" — while the
     append-only log had corrected that sixteen windows earlier and **the instrument's output was on disk**.
     **A fresh-looking page is the most dangerous place for a stale claim to hide, because it reads as
     though it were just checked.**  Before writing one: grep the log's LATER sections for every section you
     are about to call open, and run the instrument that exists.
115. **"EVERY `X` PASSES" AND "EVERY CELL HAS AN `X`" ARE DIFFERENT STATEMENTS — count the denominator.**
     Measured 2026-09-29: a status column read "every rider `markers = error-lines`", which was true and
     **misleading**: 7 of 52 cells have **no rider at all**, so the column implied a coverage that does not
     exist.  A passing check and a present check are two numbers; **print both** (`45 riders of 52 cells,
     46 markers`).  Same trap as window 44's "coverage 23.2 %" being a LOWER bound.
116. **A `SKIP` IS ABOUT THE MACHINE UNTIL PROVEN OTHERWISE — retry it and say which run you mean.**  Measured
     2026-09-29: a whole-tree probe reported `152 of 152 — OK 150 / BAD 0 / SKIP 2`, the two `SKIP`s being
     `hook-census-kernel` timeouts; a five-minute-later retry of exactly those two gave `2 of 2 — OK 2 /
     BAD 0 / SKIP 0`.  **So "the tree is clean" is printable — but it must be quoted WITH its run**, since
     the same instrument's neighbouring run says `OK 150 / SKIP 2`.  Quote the run's file, never the
     remembered verdict.
117. **AN INSTRUMENT THAT MIXES A FLOAT INTO AN EXACT-ARITHMETIC COMPARISON REFUTES ITS OWN TRUE CLAIM.**
     Measured 2026-09-29: an instrument transcribing a claim's formula with PYTHON int divisions
     (`9 / 16`, `3 / 4`, `25 / 16`) returned a `float`, and `float == Fraction` is `False` — so two checks
     reported FAILURE on a claim that is true, and the failure is indistinguishable from a refutation of
     the paper's own identity.  **`Fraction` never absorbs a literal you wrote as `a / b`; the
     contamination is SILENT.**  Transcribe with `F(a, b)` everywhere, and add one check that asserts the
     **types** of the transcription's return values — a type check is the only cheap defence, because the
     arithmetic itself never complains.
118. **A RIDER'S PROSE MUST NOT SPELL THE STRING THE HARNESS COUNTS — and a marker count can hide a file
     that does not compile.**  Measured 2026-09-29, **fourth** window for this shape: the rider's note block
     said "the harness counts error lines against <the marker>" and SPELLED the marker, so the count read 2;
     and the same edit had placed the note **outside** the comment block, so the file failed to compile —
     and the harness still printed a pass, because the two error lines (bare prose, then an invalid
     `import`) matched the inflated marker count while **the flipped assertion was never reached**.  Two
     rules: the harness's marker string must not appear in prose, and the note goes INSIDE the carrier's
     comment block — anchor on the comment's close (`-/\nimport Mathlib`), not on the `import` line.
119. **A TOOTH'S FALSEHOOD MUST BE IDENTICALLY FALSE — one that a hypothesis can rescue is a weaker
     tooth.**  Measured 2026-09-29: the first flip (a sign on a boundary statement) left the residual
     `302400 al be - 518400 al^2 + 518400 be^2`, which **VANISHES at `be/al = 3/4`**, so a reader could add
     that hypothesis and the flipped statement becomes true again.  The flip moved to a **calibration
     constant** (`98/625 -> 97/625`), whose residual is `⊢ False`.  **Prefer a flip whose residual is a
     numerical falsehood with no free variable** — the same reason the `1201 -> 1200` flip reads well.
125. **`rw` REWRITES *INSIDE* THE PATTERN IT IS REPLACING -- so a substitution whose right-hand side
     CONTAINS ITS OWN LEFT-HAND SIDE contaminates every other occurrence.**  Measured 2026-09-29: a lemma
     `chart_p_sq : p^2 = (p^2 + q^2) * H` used as `rw [chart_p_sq ...]` also rewrote the `p^2` **inside**
     `(p^2 + q^2)`, leaving `((p^2+q^2)*H + q^2)`, and the proof FAILED on a true identity.  **The repair is
     structural, not a tweak**: prove the WHOLE goal (or the whole branch) as ONE `field_simp; ring`
     equality between the two full expressions, and hand that equality to `linarith` -- then no `rw` ever
     sees the goal.  (`conv` also works, but it is easier to get wrong than a single `ring`.)
126. **A LEMMA'S NAME IS NOT ITS STATEMENT.**  Measured 2026-09-29: `both_boundary_bound` was used where
     `Ginf + Ginf <= L` was needed, but the lemma states `2 * Ginf <= L`; the branch failed on a type
     mismatch that was the PROOF's fault, not the lemma's.  When a carried lemma is reused in a NEW
     combination, read its statement (`#check`, or the source line) instead of recalling its name -- a name
     is a mnemonic for a subject, not for a bound.
127. **PROVE A CORNER ARGUMENT ONCE, ABSTRACTLY, AND INSTANTIATE IT PER CORNER FAMILY.**  Measured
     2026-09-29: a multi-affine box argument (`box_of_corners`) written with the four corner values as FREE
     VARIABLES then served three different corner families in the same development -- the in-plane pair, the
     mixed in-plane/boundary pair, and the two-boundary pair -- each instantiated by supplying its own four
     corner inequalities.  Had it been written in-line for the first family, the other two would have been
     two more proofs of the same algebra.  **After proving a bound by a structural argument, ask whether the
     argument is stated with enough of its inputs abstracted to be reused on the neighbouring case.**

121. **A BOUNDED CONTINUUM OVER A BOX, WITH A DEPENDENCE THAT IS MULTI-AFFINE, HAS ITS EXTREMES AT THE
     CORNERS -- look for THAT shape before reaching for a certificate or a CAD.**  Measured 2026-09-29: a
     statement over "every pair of unit axes" (a 4-dimensional continuum with a coupling term and two
     parameters) collapsed to FOUR inequalities because every unit axis is `cos psi * n(t) + sin psi * e3`
     -- so a pair is a point of `[0,1]^2 x (tilt line)^2` and the functional is linear in each of the two
     `cos^2 psi`.  Multilinear on a box means both extrema are at vertices; three of the four corners were
     then one-site problems.  **The reduction was exact: no loss, no hypothesis added, and the parameter
     count dropped from four to two.**  Before proving a continuum bound, ask whether the variables can be
     chosen so the dependence is affine in each of them.
122. **A GRID THAT DOES NOT CONTAIN THE EXTREMUM PRINTS A CLEAN GRID AND A WRONG MEMBER SET.**  Measured
     2026-09-29: an instrument's tilt grid was quarters (`i/4`), which does NOT contain the complementary
     tilt `4/3`, so a polynomial's zero set over the grid read `{3/4}` instead of `{3/4, 4/3}` and the check
     FAILED -- on a true statement.  **A member set is only as complete as the grid that printed it: put the
     claimed extremum IN the grid on purpose, and say which grid was used.**
123. **AN INSTRUMENT'S STORED OUTPUT IS EVIDENCE FOR EXACTLY THE REVISION THAT WROTE IT.**  Measured
     2026-09-29: a scripted edit inserted a raw newline inside a Python string, so the instrument would not
     parse (exit `1`, four lines of output) -- while `.out.txt` on disk was still the PREVIOUS run's, whose
     summary read `22 checks, FAILURES: 0`.  A report written from "the stored output" would have quoted
     numbers the current file cannot produce.  **Check the exit status, not the file's presence; re-run
     after every edit, and let the summary line be printed by the run that is being reported.**
124. **CHECK A REDUCTION IN BOTH DIRECTIONS AGAINST THE FORMULATION IT CAME FROM.**  Measured 2026-09-29:
     a reduction check compared the reduced box value against `F + c*D` and omitted the `- 2c*` that the
     reduction had introduced, so it reported a FAILURE on a true identity; the same instrument then
     FAILED a calibration because it divided by the PYTHON literal `98 / 625` (a float -- item 117).
     **Both were caught only because the checks were anchored to the DIRECT, unreduced formulation and to
     the run's own printed table.**  A reduction whose check is written from the reduction's own side is
     checked by nothing.

120. **WHETHER A CARRIER CAN HAVE A ONE-MARKER RIDER IS A PROPERTY OF ITS SHAPE, NOT OF ITS TRUTH.**
     Measured (by reading) 2026-09-29: a cell whose every statement is consumed by ONE summary theorem
     cannot be flipped anywhere without a cascade — a flip changes a statement's TYPE, so the consumer fails
     too, and `error-lines` then exceeds `markers` on a file that is correctly built.  **So a carrier
     designed to have a tooth should be given a few LEAF statements** — a calibration constant, a boundary
     value, a puncture — that nothing consumes.  The same fact then explains, without an excuse, why a
     neighbouring cell has no rider at all.

Instrument shape that follows from §1/§3b/§9 and worked here: one directory, one `probe.py` that per
carrier (a) compiles it to `<Name>.raw.txt`, (b) emits `<Name>.axioms.lean` with **namespace-qualified**
`#print axioms` lines and classifies them, (c) compiles `<Name>.teeth.lean` and requires
`error-count == '-- TEETH:' marker count`, and prints a one-line `OK/BAD` per carrier. One flipped
assertion per marker, and choose a **tactic-proved leaf** to flip: flipping a `:= rfl` definition or a
biconditional produces 2–3 error sites for one marker and the teeth test then reads as a mismatch.
For a claim whose content is a DECISION ("the bound holds, so no failing datum exists"), the strongest
tooth is the **direction of the deciding inequality** (`<=` flipped to `>=`): the failure lands where
`linarith` / `nlinarith` refuse the reversed bound, and the carrier's own computed sample refutes the
flip, so the tooth is a statement about the mathematics rather than about the script. Likewise, a flip
of a strict-vs-non-strict inequality is refuted exactly by the file's own attainment lemma.

## 11. "We cannot know what was meant" is not "we cannot know which is true"

Measured 2026-09-27. A queue row was DEFERRED for a reason stated as *"which way it was meant is not
established by any computation"* — and that framing had quietly replaced an **object** question with an
**intent** question. The object was computable, its criterion had already been frozen in the source, and
the computation forced the reading. The deferral had stood for three sessions.

- **Split the two questions before deferring.** *Intent* is often unknowable and never a session's to
  supply; *truth on the object* is usually decidable, and it is the one that determines the repair. When a
  row's deferral reason begins "which was meant", test whether the truth is computable — if it is, the row
  is not blocked.
- **Name the other candidate object when you resolve one.** Two objects can wear one noun phrase (here
  "the per-term charge": the *bound's availability*, decidable, versus the *route's uniform constant*,
  a different row's missing ingredient). Print both, decide the one with a criterion, and say why the
  other cannot rescue the sentence — otherwise the item gets re-opened on the other reading.
- **A queue row is a claim about a product, and must be re-measured against it.** This row said "not
  applied" while the product already carried the fix in a block added *hours after* the row was written.
  Two records disagreed; both were prose. `grep -c` on the rendered file and `--check`'s verdict settled it
  in three commands. **Same rule as §10: measure the claim, do not re-read it.**
- Corollary for the writer of a correction: if a block's own comment promises *"the numbers are printed
  here"*, ship the numbers. A declared reading that prints only quotations is an assertion with a
  bibliography; printing the member counts makes it checkable by the reader who doubts it.

Follow-on measured the same day: **when a count changes, RE-DERIVE it from the member set — do not
increment it.** A "claims carried completely" count was quoted `1/5`, `3/5`, and "three" in three
records; the member set was `{C2,C3,C4,C5}` = `4/5`. The error was not arithmetic — the baseline claim
had been complete all along and each updater added only what *their* work had closed. A count that is
maintained by addition drifts by exactly the members its maintainers did not think of. Store the SET and
print `|set|`.

Third, measured the same day on a **definition** rather than a number: **a calibration set that agrees on the
things you check is not a check on the definitions you did not check.** A roadmap's linchpin item was
recorded as verified; its instrument reproduced the roadmap's two published discriminants (`4` and `148`)
exactly, and its published exact mass and corner maximum exactly — and the linchpin still failed, because the
*object* was degenerate: the third element of the declared "Weyl/DFT triple" turned out to be a relabelling
of the first (`Y = F²ZF*²` is diagonal on `Z`'s eigenbasis), so the "three coordinate bases" were two.
Three green calibrations on a defective definition. **Before calibrating numbers, exhibit the defining
identities as equations and check them** (`Z³ = X³ = Y³ = 1`, `XZ = ωZX`, `tr(n·σ) = tr((n·σ)²) = 0`);
an identity that fails points at the definition, which no amount of numeric agreement will find.

And a companion rule about your own output: **read the print, not the exit status.** The first instrument
for that item printed `is disc a rational SQUARE? True` and three lines later concluded the opposite, on an
assumption its own output had just refuted. It exited 0. A transcript that contradicts itself is worse than
no transcript — check that the printed *conclusion* follows from the printed *evidence*, in the same file.

Two more, measured 2026-09-27 evening, both about **where a correction lives**:

- **A correction block goes stale the moment its source is fixed.** The campaign's practice was to leave
  a frozen source alone and put a *correction block* beside the quotation in every derived paper. That is
  fine only while the source stays frozen: the day the source was corrected (an author ruling, "do not
  freeze anything"), the block's own sentence *"the source contradicts itself"* became **false** — the
  block is now wrong about the state while still right about the quotation. **When you fix a source, grep
  every derived document for a block that corrects it, and re-read that block's *reason*, not just its
  numbers.** Retiring the freeze did not break the numbers; it broke the prose.
- **A declared constant compared against a live count is a snapshot, not an invariant.** A check read
  `rows - |DONE| == 42`, where `|DONE|` grows every time a work item finishes. Completing two items turned
  it red by exactly 2 — the check behaving correctly and the declaration being stale. Distinguish the two
  cases before touching either: *the checker is wrong about the state* (repair it) versus *the state moved*
  (re-take the snapshot) — and in both cases demonstrate the check still fires in its failing state.
  **Re-taking a snapshot is not greening, provided you say which one you are doing and prove it bites.**

53. **A calibration table can be HALF RIGHT and look fine, when two readings of the same quantity
    differ by a CONSTANT.**  Measured 2026-09-28: a calibration slot compared `max_S W(S)` against
    `max(h²n, J²m)` — but that second expression is the `Φ_V`-level quantity divided by `2ⁿ`, i.e.
    `h²n + max_S W(S)`, whereas `W`'s maximum is `max(0, J²m − h²n)`.  The two agree **exactly on the
    rows where `J²m − h²n = h²n`**, so a print-out showed some rows right and the rest wrong, with no
    visible pattern; the `check` on the row is what refused it.  **When a document states the same fact
    at two levels (here `W` and `Φ_V = 2ⁿ[H + max_S W]`), write the level explicitly in the table
    header and assert the CONVERTING identity as its own check*** — the failure mode of a constant
    offset is a table that is partly correct, which no amount of reading catches.
54. **A tooth on a `∀`-statement whose proof has `k` branches fires `k` times, and the marker wants
    exactly one.**  Measured 2026-09-28: flipping `tree_corner_is_max`'s conclusion from `≤` to `<`
    reported `markers=1 rc=1 error-lines=2`, because the proof's empty-set branch and its `rcases`
    branch each fail independently.  Fix: put the tooth on a statement whose proof is a SINGLE tactic
    (here `tree_threshold_defect`, proved by `field_simp; ring`), and check the flip is not reachable
    by a merely-weakened reading.  This is the same family as an earlier "flipping a headline cascades
    into the declarations that use it": **the tooth measures the proof's branching, not only the
    statement's truth.**
55. **`Finset.card_le_univ s` gives `s.card ≤ Fintype.card ι`, NOT `s.card ≤ Finset.univ.card`**, and a
    hypothesis of the form `Finset.univ.card = n` therefore does not rewrite it.  Bridge it explicitly:
    `have : Fintype.card ι = n := by rw [← Finset.card_univ, hncard]`, then
    `le_trans (Finset.card_le_univ s) (le_of_eq this)`.  Related, met in the same build: `Nat.cast_sub`
    needs the inequality explicit (`rw [Nat.cast_sub hk]` with `hk : k ≤ s.card`), and after it the
    cast of `1` still prints as `↑1`, so a `calc` with an explicit `hcast` is cleaner than `rwa`.
56. **`decide` does not unfold a `def` — and the error reads like a wrong VALUE TABLE.**  With
    `def d2 (A : Fin 2 × Fin 2) : ℚ := (if A.1 = 0 then 1 else 0) + (if A.2 = 0 then 1 else 0)
    + (if A.1 = 1 ∧ A.2 = 1 then 1 else 0)`, `theorem d2_xx : d2 (0,0) = 2 := by decide` fails with
    `Tactic \`decide\` failed to reduce ... After unfolding the instances instDecidableEqRat, Int.decEq,
    Int.instDecidableEq ... reduction got stuck at match (...) with | Int.ofNat a, Int.ofNat b => ...`
    — i.e. it unfolds the DECIDABILITY INSTANCES and never the DEFINITION, so the `if` on a `Fin`
    equality is never evaluated.  Four such errors in a row, at `d2_xx`/`d2_xz`/`d2_zx`/`d2_zz`, look
    exactly like a hand-written table that is wrong; the table was right.  Use **`norm_num [d2]`** (it
    simplifies with the definition, evaluates the `if`s, then does the arithmetic) — measured
    2026-09-28, and `rc 0` with a **zero-length transcript**.
57. **`by simp [def]; norm_num` leaves `No goals to be solved` when `simp [def]` already closed it.**
    `;` is a SEQUENCE: `norm_num` is then run on an empty goal list and errors.  Write `by simp [def]
    <;> norm_num` instead — but `<;>` triggers `linter.unnecessarySeqFocus` ("Used `tac1 <;> tac2`
    where `(tac1; tac2)` would suffice") whenever `tac1` leaves at most one goal, and the following
    `norm_num` is then reported by `linter.unreachableTactic` / `linter.unusedTactic`.  When some of a
    family of goals need arithmetic and some do not, **the single tactic `norm_num [def]` is the only
    form that is both correct and warning-free**; a carrier that compiles `rc 0` but leaves a
    non-empty transcript is one that a reader checking "zero warnings" will flag, and the probe's
    error count does not see it.
58. **`le_antisymm`'s arguments are `(a ≤ b) (b ≤ a)` toward the goal `a = b` — and a `rw` at the goal
    does not rewrite the terms you hand the tactic.**  In `have h2 : d2 A = 2 := by rw [← d2_xx]; exact
    le_antisymm (d2_le_two A) (hA (0,0))` the `rw` rewrote the goal's `2` but `d2_le_two A` still reads
    `d2 A ≤ 2`, so the application is ill-typed (`Application type mismatch`); the orientation that
    works is `le_antisymm (d2_le_two A) h1` with `h1 : 2 ≤ d2 A` obtained by rewriting **the
    hypothesis**.  Rewrite the hypothesis, not the goal, when the tactic's arguments mention the
    constant you are rewriting.
59. **A `rw` that cannot SEE an implicit metavariable fails exactly like a `rw` whose target is
    ABSENT, and the two expressions print identically.**  `Finset.prod_univ_sum`'s statement carries
    `Fintype.piFinset ?t` with `?t : ∀ i, Finset (?κ i)`, and `?κ` is determined by nothing else in
    the pattern.  Rewriting `∑ s : Fin n → ℤˣ, ∏ i, ↑(s i) ^ e i` against it — after `rw [← Fintype.
    piFinset_univ]`, so the target literally reads `∑ x ∈ Fintype.piFinset fun x => univ, ∏ i, ?f i
    (x i)` — fails with *"Did not find an occurrence of the pattern"* although the printed target and
    the printed pattern are visually the same.  Measured 2026-09-29.  Fix: supply the implicit
    arguments explicitly —
    `rw [← Finset.prod_univ_sum (κ := fun _ : Fin n => ℤˣ) (t := fun _ => (Finset.univ : Finset ℤˣ))
         (f := fun i (j : ℤˣ) => (j : ℤ) ^ (e i))]`.
    The same shape appeared twice more in that build: `![eZero 1, eSite 0]` with elements of type
    `Fin n → ℕ` elaborated as `Fin 2 → ℕ` (so the *elements* were reported ill-typed while the vectors
    were right), and `decide` could not discharge a `∀`-obligation whose terms were `if`-laden lambdas
    (stuck at `(... % 2).beq 1`) until the lambdas were written flat.  **When a term does not reduce,
    suspect the elaborator's inference of an implicit argument before suspecting the term.**

## Two ways a probe under-counts SILENTLY, and the assertion that catches both (2026-09-29)

Measured while adding a type and a layer to a carrier; the probe reported green while the tally was wrong.

1. **`#print axioms` has TWO output forms.** A declaration with an empty axiom set comes back as
   `'X' does not depend on any axioms`, not as `depends on axioms: []`. A counting regex that only matches
   the bracketed form drops those declarations entirely: adding an inductive type took the file to 13
   declarations while the probe still reported 6 of 6 elsewhere and, on the new file, `12 of 13` with no
   complaint. **Match both forms and record the empty set explicitly.**
2. **The declaration regex must know every top-level form the carrier uses.** `inductive` and `structure`
   are easy to forget (the usual list stops at `theorem|lemma|def|abbrev|instance`), and then the extractor
   quietly misses the type declarations while the file compiles and probes fine.

The assertion that caught it is the oldest one in this skill: **print the number of extracted names beside
the number of declarations probed, and require them to be equal.** Both counts were computed by the same
regex here, so they agreed with each other and were both wrong -- which is why the pair must be checked
against the FILE (the declaration-line count), not only against each other.

## Rearranging finite sums in Lean: read the goals, do not guess (2026-09-29)

A finite-sum rearrangement (sum of a square → double sum → group by a fibre → one squared group sum) took
**eight revisions**. Every single failure was bookkeeping, never mathematics, and the three revisions that
came from printing `trace_state` after each rewrite converged immediately while the five that came from
guessing did not. The concrete traps, all hit in one proof:

* **Where the constant sits.** `Finset.mul_sum` rewrites `a * ∑ f` into `∑ a * f`; using it twice moves a
  constant from outside a double sum to inside the summand, while `← Finset.mul_sum` pulls it back. If the
  two sides of one equation are normalised in *opposite* directions the goal is unprovable, and the symptom
  is "unsolved goals" with a sum-shape mismatch, not an error message about the rewrite.
* **`Finset.sum_ite_eq` versus `Finset.sum_ite_eq'`**: one is for `if a = x`, the other for `if x = a`.
  The error prints the pattern the lemma looked for, which is how the order becomes visible; read it.
* **Rewriting an `if` under a product** can hit the motive argument. A hypothesis in the wrong order should
  be turned into the right one (`have hs : ¬ (b = a) := fun hh => h hh.symm`) and then fed to
  `ite_eq_right`/`ite_eq_left` as a rewrite, rather than relying on `simp` to reorder it.
* **Deprecations in this Mathlib**: `if_pos`, `if_neg`, `if_true`, `if_false` are gone; the live names are
  `ite_eq_left`, `ite_eq_right`, `ite_true`, `ite_false`. A carrier must be warning-free, so these matter.
* **Split a step into named `have`s** when the goal is unclear: `trace_state` inside each stage prints the
  goal at that point, and the printed goal is the only reliable guide to which of the traps above is active.

## Merging an addition into an existing carrier (2026-09-29)

Cutting the file body from the `namespace` line **drops the `import Mathlib` line**, and the symptom is a
`Nat`-versus-`ℕ` type mismatch in the middle of a definition -- which reads like a wrong statement rather
than a missing import. Reassemble from the `import` line, and re-probe after every edit to a carrier.

## Lane delivery verification: fresh root, artifact attribution, report staleness (2026-11-04)

A lane's report describes what it intended to deliver. Verify the files, not the prose:

- **Rebuild in a NEW root whose `LEAN_PATH` excludes the lane root**; otherwise the lane's oleans, not
  its sources, satisfy the imports. Require exit 0, zero `: error`, zero `declaration uses 'sorry'`, and
  reproduce the axiom census row by row.
- **Determinism.** Two builds in the same root are bit-identical; a cross-root olean can differ with
  byte-identical logs and sizes (an ordering/import artifact). Compare normalized logs and the
  declaration/census set, and state which modules matched bit-identically instead of claiming
  bit-identity everywhere.
- **Concurrent writers.** Two executions can share one lane root. Attribute every file by sha256 and by
  the receipt/report that names it; a foreign receipt beside your files is evidence of a second writer.
  A report older than the last source mtime certifies nothing, and a green build table can sit next to a
  red current log: check both mtimes and current logs before accepting either.
- **A green conditional is not progress if its hypothesis has no models.** Check satisfiability at a
  non-degenerate object; a reduction to a false hypothesis is a dead route even when the implication is
  kernel-checked.
