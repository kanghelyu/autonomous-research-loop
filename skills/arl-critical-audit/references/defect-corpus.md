# Defect corpus — the measured defects, each with the false verdict it produced

Every entry below was paid for by at least one run. The second half of each line is what makes it
usable a year later: *what the old behaviour would have reported*. An entry without a false verdict
is not landed.

Read this before arguing that a guard is unnecessary. Nothing here is hypothetical.

## 1. The apparatus asked "is it true?" and never "is it worth being true?"

| | |
|---|---|
| measured | 377 run directories, 1447 registered claims, 341 machine-checked rows; the headline theorem still conditional on one unproved hypothesis; the central negative claim's class never defined |
| verdict the old behaviour produced | a campaign that had spent ~300 runs closing residues of its own table, indistinguishable from a campaign that had made progress — because every individual round was a verified claim, a closed gap, a longer paper |
| the observable signature | a **range extension**: the same technique on a wider parameter, a larger `n`, a bigger grid, reported as progress. Real work, not progress, and invisible because every gate is local to a claim. |
| guard now | the substance test (`S1`–`S4`) recorded in `anchor.json` at `SCOPE`, hashed with the criterion freeze, printed beside the result. |
| residue of the residue | the test is in the workflow but the engine's `decide_terminal` and `G7` still cannot see it, so `SOLVED` remains reachable by a run that verified a small question very well. |

## 2. Statement fidelity — five ways a green file lies

| defect | false verdict |
|---|---|
| an LLM asked to formalize silently weakens the statement until something compiles | "formalized and proved" for a theorem that is now trivial |
| `sorry` compiles with exit code 0 in Lean 4.x | "the build succeeded" as evidence that anything was proved |
| a hand-written anchor instead of one copied verbatim from `extract_statement` | a false "the statement was silently weakened", four instances, against statements that were fine |
| a boilerplate back-translation field | the claim ships with its English reading unexamined — a channel that defaults to pass on an uninformative back-translation cannot catch the silent weakening it exists for |
| a wrapped signature (the extractor cuts at the first line break followed by two spaces) | the anchors are read off an argument list, and the claim is registered with a statement that is not the declaration's type |

Also measured, same family: a declaration whose binders came from a `variable` command is registered
with a statement that is not the declaration's type, because the extractor reads **source text** —
two rounds lost; and a helper that does not mention `DecidableEq` needs `omit … in` **before** the
docstring, not after.

## 3. Falsification — a search that finds nothing, a teeth test that cannot bite

| defect | false verdict |
|---|---|
| three consecutive runs shipped a numeric channel whose first version passed while one teeth condition was structurally unable to bite | "the channel verifies the phenomenon" — a predicate that skipped the very site it was asked about; a sub-count needing a random sample within `1e-9` of a maximum in dimension three (it never lands); an inflated-constant test whose violating direction was *sampled* and so found only `75/300` near-degenerate instances |
| the same three runs' checks printed counts that were not mutually consistent ("60 starts at the maximum" beside "0 of the expected shape") | a green channel certifying the wrong locus, because the inconsistency was the only evidence of a functional/gradient sign mismatch |
| a counterexample search declared as a claim of its own (the channel is not in `INDEPENDENT`, so it can never be `verified`) | the claim stayed `open` forever, blocking every terminal state: a run with four verified claims and a discharged criterion would have been rendered `EXHAUSTED` with `paper/negative_result.md` |
| three FAILs in one battery, all in the helpers | "the mathematics is wrong" — against a "traceless Hermitian basis" that was a basis only for `n = 2` (36 of 63 dimensions at `n = 3`), a conditional expectation implemented as the identity map, and a normalisation mismatch between the two sides of a check |
| a docstring and the deliverable both said a rank identity was checked for `n = 2,3,4, k = 1..n` while the case list omitted `(n,k) = (4,3)` | claimed coverage exceeding actual coverage; the fix is to add the missing case, never to narrow the sentence |

## 4. The freeze hole: prose that is not in the hashed projection

`CRITERIA_FIELDS` covers `kind, script, artifact, statement, latex, columns, params, sympy, limits,
counterexample_search, lean`. It does **not** cover `comment` or `gaps` — the two free-text fields
that in practice carry the run's argument and its scope caveats.

| | |
|---|---|
| measured instance | one claim's frozen `latex` was a true statement about a single instance; its unfrozen `comment` presented that instance as the entire computational content of a theorem and sketched an **invalid** inference (a neighbourhood of `V₀` avoiding `E` carries no information about `int E`). The claim measured `finite`. |
| false verdict | the claim is `verified` (true — the `latex` is a true statement), the deliverable prints a measured-scope distribution showing it is `finite`, and the prose a human reads asserts a false theorem. **Rewriting the `comment` would not move a single hashed byte.** |
| guard | a prose-vs-scope channel: a claim measured `finite` may not use theorem-level wording (`THEOREM`, `proved`, `for every n`) unless it declares a `lean` block. Not landed in the engine; enforced by hand here. |

## 5. Literature — the negative verdict

| defect | false verdict |
|---|---|
| a non-existence claim checked at the **abstract** level | "the precedent does not exist", which *raises* the novelty claim while looking like diligence. The precedent existed, at §5.1, and the corrected verdict reduced the novelty claim. |
| the same paper judged three ways by three sessions | each session's verdict looked independent; two of them shared one cause — checking one level above the claim |
| a report-level "closest precedent" with a fabricated-sounding description | a non-existent prior art that would have suppressed a real novelty claim, had it been accepted |

## 6. Ordering, ledger and staleness — defects in the record, not the mathematics

| defect | false verdict |
|---|---|
| rendering before the terminal state is fixed | a paper announcing `Terminal state IN-PROGRESS` and a report announcing `terminal state: None` |
| a discharge recorded **after** `ar finish` | the run is written down as `PARTIAL` and stays that way until `ar finish` is re-run (`decide_terminal` would have returned `SOLVED`) |
| `ar render` cannot finalise before `ar finish`, yet `G6` wants a rendered paper | a deliverable announcing `Terminal state: None` on a `SOLVED` run |
| a channel that raises `KeyError` out of `run_battery` | **the `verified=N failed=M open=K` line was never printed at all** — the single line the workflow treats as the measurement of proof integrity. A battery that prints nothing is indistinguishable from one that never ran, and one claim's *declaration* destroyed every other claim's recorded verdict |
| `ledger.py check` counting a run in flight as a defect for having no output | the skill's own definition of done was unreachable on any machine with a live run (`20 passed/1 failed, exit 1` → `21 passed/0 failed, exit 0` after the fix) |
| two writers on one output file, started minutes apart | truncation then interleaving at independent offsets — which reads as a **short** run rather than a corrupted one, so the numbers look plausible and are not |
| a cached audit file reading `pass: true` while the audited document's sha256 had moved; and two checkers disagreeing about whether an identifier exists | a **stale pass** read as a pass, and an audit's headline finding that does not reproduce |
| a local git hook / pointer copy going stale | a workflow update invisible to the runs that needed it — this is how five releases of a guard stayed unseen |

## 7. Instrument mistaken for result

| | |
|---|---|
| measured | 341 machine-checked rows, 377 run directories, 1447 registered claims, 26 audits of earlier rows, and a row-by-row cascade keeping them consistent |
| the author's own verdict | *"None of that is a result. It is the price of having asked roughly three hundred questions that were cheap to verify, which is a different thing from asking questions that are hard to answer."* |
| what it means for a write-up | row counts, run counts and claim counts belong in the **method and verification-record** section. A numeric channel existing shows the objects are *computable*; it does not show the answer is *forced*. |
| how it happened | the apparatus asked only "is it true?" — the word `depth`, `novel`, `significant` or `referee` appeared **zero** times in the ten files of the `workflow/` layer; 16 of 17 laziness-audit rows were about process. |

## 8. The retrospective layer

| | |
|---|---|
| measured | 378 `retro/*.md` files; **312 of them still contain the unfilled template marker** |
| the workflow's own rule | "a run that leaves no record has taught the workflow nothing"; the retrospective is a mandatory part of the loop rather than a closing formality |
| false verdict | a corpus that looks like a learning system — a CHANGELOG with versioned lessons, a weekly maintenance job, an issue ledger with 471 entries — while the per-run record that the lessons are supposed to be extracted from is 82% empty |
| guard | **inverted 2026-09-26.** The old guard was "a retrospective is either filled, or its absence is stated in `OUTPUTS.md`". That guard *manufactured* the noise: it demanded one record per run and got 312 empty ones. The guard now is gate **A6**: **write no records at all** — no run-directory triple, no issue ledger, no retrospective, no receipt. The defect is not the empty template; the defect is the template. What a round learned is stated once, in the reply. |

---

## 9. The publication layer — defects where every round succeeds and no paper appears

This section is the reason the SOP changed. All of these were visible from inside a round, and none of
them was visible from inside the *campaign*.

| defect | false verdict |
|---|---|
| a campaign that optimised the number of verified claims rather than the number of products | "we made progress" — 377 runs, 1447 claims, 341 machine-checked rows, and **no paper**, because every gate is local to a claim and no gate can see a product that is missing |
| **range extension presented as progress** — the same technique on a wider parameter, a larger `n`, a bigger grid | a campaign indistinguishable from one that had advanced. Real work; not progress; and no gate catches it |
| a companion written as "the boundaries of our other paper's assumptions" | a second paper whose own abstract reads *"Nothing here is a theorem about a class: every sentence carries its box and its counts"* — referees read it as "the limitations of their other paper" (measured verdict: **MERGE INTO A**) |
| a supplement counted as a product | an eleven-volume "output" where the publishable set is one paper, one letter and one supplement |
| **a phrase deleted from the `.tex` survived a line break** and stayed visible to the reader while the source grep returned `0` | "the residual negative phrasing is gone" — a claim about the source, printed as a claim about the paper. Fixed by gate **A8**: grep the rendered artefact |
| a wording-level repair announced without rebuilding | "the letter is re-polarised" — true of the source, unverified of the PDF. Fixed by gate **A7**: reprint pages / errors / undefined, and check `STALE?` |
| a classification reported as a count (`1/5`, `12`, `1458`) | a **lossy summary that agreed** with another lossy summary. Measured: two independent routes both returned `12` while the sets differed by one element each way. A count is not a certificate; the **member set** is |
| a Lean "truth of 2" measured by a raw token scan as `6`, and `native_decide` carrying an axiom with **no token to count** | a **false PASS**, in the dangerous direction, on the one number the whole verification story rests on. Counters now come from Lean's own diagnostics plus a per-declaration `#print axioms` probe |
| a **stale copy of the workflow / of the expert package itself** | a fix that is invisible to the run that needed it. Measured 2026-09-26: an expert package's source was edited at 10:10 and its *installed* copy still held the previous text, so the running team used the old prompts while the record said they had been fixed |
| an expert agent's prompt carrying paths that no longer exist (`assessments/`, `workspaces/`) | silent failure: every dispatch resolves a path that is not there. **Grep for the component, not the literal path** — a script that assembles `root / "workspaces" / name` breaks at run time, not at compile time, and grepping the literal full path finds nothing |
| "everything is on the shelf" while the deliverable does not exist | five templates, a 290-page supplement and an index, and a PRL that is still a 6-page `article` in the wrong document class |
