# Retrospective: run 2026-09-27-dream-rsi-replay

- run closed: 2026-09-27T20:3x
- terminal state: SOLVED (against `Q3.md` sha256 `5ef8eb86...` + `ERRATUM-Q3.md` +
  `ERRATUM-Q3-BOUNDARY.md`; PARTIAL against the first freeze `Q.md`, see §1)
- written by: the lead of the closing session, **which did not produce the run**
- written: 2026-09-27
- material read: `Q.md`, `Q2.md`, `Q3.md`, both errata, `R.md`, `A.md`, `STATE`, `RECORD.md`,
  `OUTPUTS.md`, `ISSUES.md`, and the code and tests as they stand (re-run, not recalled)

## 1. What the run established

The Dream-RSI replay loop is in the engine as code with a document and 64 assertions: a run's
discovery tree rebuilt from three recorded logs; a **prefix-only** evaluator that returns the
recorded children and regenerates nothing; the `V` objective with its true coefficient printed
beside the criterion-named form, labelled a defect; mandatory grid planning; a batch rule with at
most one recovery; and an incumbent-protected comparison that refuses a strictly worse challenger
and prints the pool bias on every comparison.

**Would the claims answer the criterion as it was written before those claims existed? Against the
first freeze, NO.** `Q.md` left two things undefined that measurement then found in the corpus: a
claim declaring no channel scored `0` (indistinguishable from a claim that declared five and passed
none -- measured in five runs), and in three of those five *every* claim is unscored, so `best` is
a maximum over the empty set. The criterion was rewritten twice before its clauses could be
discharged, so the honest statement is: **`Q.md` is not answered; `Q3.md` + both errata is.** That
is recorded against both texts, as `Q3.md` §0.1 required.

## 2. Where the workflow cost time

- **Three criterion freezes.** Two of the six repairs in `Q3.md` §0.0 were found by the attacker,
  and one clause (`K3`) was unsatisfiable *in the direction that mattered* at the first freeze. A
  criterion whose pool rule is undefined cannot be discharged by any amount of work, so the second
  and third freezes were the price of writing the pool rule down before the code existed.
- **One repair round** after the first filing came back `PARTIAL` on two added conjuncts.
- **The largest single cost was after the work, not during it: ~4.5 hours with no terminal.** The
  code was committed at 16:17; both reports were written at 15:38/15:39, i.e. **before** the last
  commit, so every sha in `R.md` §3 and `A.md` §9.7 is stale, and the one sentence the attacker named
  as the loop's closing condition was never re-measured after it was fixed. Nothing was wrong with
  the work; the run simply had no terminal. This retrospective and the terminal block in `STATE` are
  written by a session that re-ran the measurements instead of copying the numbers.

## 3. What the run got wrong

Six findings, each with the false verdict it would have produced -- filed as `ISSUE-1` .. `ISSUE-6`.
The three that could have been published:

| finding | the false verdict a reader would have believed |
|---|---|
| the criterion's tree-size bound is `<= 31` nodes | that the engine's trees are at most 31 nodes, so the scale gap to the paper is documented -- it is 43, with seven runs over 31, and the sentence was copied into two documents |
| the volume coefficient is `b2 - b1/kbar` | that the objective flips at `kbar = b1/b2` rather than `b2/b1`, i.e. the reciprocal |
| an unscored claim scored `0` | that a policy selecting unscored work "avoids low-scoring work", and that the pool was the whole corpus |

Two of the six are about **checks that could not fail**: the recorded tree agrees with the
reconstruction because it serialises it (now declared tautological in `references/replay.md:68`), and
the guard suite aborts inside its stale case, so "otherwise green" was never measured. One is about
a gate red the criterion did not name, caused by the unit's own `ledger.py open`.

Both reports also carry their own instrument errors in writing (`R.md` §7; `A.md` §5, §9.8) -- and
`A.md`'s **E8 retracts a verdict it had already filed**, which is the behaviour the record is for.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| tree-size bound in the wrong unit | question | yes -- `ERRATUM-Q3-BOUNDARY.md`, and both documents corrected |
| volume coefficient | question | yes -- `Q3.md` K4, both forms printed |
| unscored claim / undefined `best` | question | yes -- `Q3.md` K3, the pool rule |
| recorded tree tautological | engine | declared, not repaired (a recording path driven by the engine's own events is not written) |
| stale index from `ledger.py open` | ledger | yes -- `ledger.py check` rc 0 at this sitting |
| guard suite aborts in its stale case | engine | repaired at its cause (the guard was not deleted) |

## 5. Would the amendment have been right *before* this run?

Yes, all six, and each is stated as a rule that does not mention this unit: re-derive a boundary
numeral with the command that prints it; print a derived coefficient beside any named one; make a
count carry its member set and print what an aggregate does when the set is empty; declare a check
tautological when both sides come from one code path; regenerate a registry's views when the registry
is appended to; and have an aborting suite report the count it reached.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `STATE` | the terminal block, with the re-measured numbers, the artefact shas, and the verdict against `Q.md` recorded separately | - |
| `RECORD.md`, `OUTPUTS.md`, `ISSUES.md`, this file | the ledger record closed: terminal `SOLVED`, six outputs with hashes, six issues | - |

## Deliberately not landed

| finding | why not |
|---|---|
| a recording path driven by the engine's own events (`K2`) | it is a design change to the engine, and the criterion explicitly permits the tautology *if it is declared*; it is not a repair to make at closing time |
| the attacker's D1-D11 as ledger issues | only the six with a false verdict are filed; the rest are observations about a criterion that has since been rewritten twice |

## For the weekly job

Cluster `ISSUE-1`..`ISSUE-6` of `2026-09-27-dream-rsi-replay`. Four are `question` (already landed in
`Q3.md` + `ERRATUM-Q3-BOUNDARY.md`), two are `engine` (`ISSUE-4` tautological check, `ISSUE-6`
aborting suite) and are **not this run's to land**. `ISSUE-5` names a tool behaviour worth clustering
across every run that has ever been opened with `ledger.py open`: an append that leaves the generated
index stale turns a green gate into a false one.
