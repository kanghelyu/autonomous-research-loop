# Retrospective: run 2027-02-11-masa-binding-general-graph

- run closed: 2026-09-24 (lane K2, launched 21:20, landed 21:29)
- terminal state: SOLVED (4/4 claims verified at symbolic scope)
- written by: the lane runner (lane K2)
- written: 2026-09-24
- material read: `RECORD.md`, `ISSUES.md`, `claims.jsonl`, `review/SCOPE.md`, `review/REVIEW.md`,
  the artifact `BIND.json`, rows (DT)/(BQ)/(DS) of the note

## 1. What the run established

Row (DT)'s binding-site criterion is extended to a non-path graph and row (BQ)'s reading "binding site
= maximal coupling degree" is **refuted by an exact datum on each of the two declared graphs**: the
binding set is exactly the degree-1 leaves on `P_4` (couplings `(1,1,1)`, magnitudes `(1,2,2,1)`) and
exactly the three leaves on `K_{1,3}` (couplings `(1,1,1)`, magnitudes `(3,1,1,1)`), disjoint from the
max-degree set in both. The reading fails in 4114 of 4374 data and is disjoint in 63. The exact
condition is given, and the run records that the binding set and the argmin set of `rho` --- two
objects row (DT) names in one sentence --- coincide in only 189 of 4374 data.

**Would the claims answer the criterion as written before the claims existed?** Yes, with the one
boundary the claim states: the census is over two declared graphs at `n = 4`.

## 2. Where the workflow cost time

* Design reconnaissance: the *first* draft of the exact comparison rule was **wrong** (it squared
  `2 sqrt2 D - M` without handling the sign of `M`) and produced 4156 false mismatches against a
  50-digit numeric argmin. That cross-check is the reason the artifact is correct; it cost ten minutes
  and saved the run's headline.
* The battery **refused** the first time (see §3); the repair took one `add-claim` round.
* Everything else: SCOPE..EXECUTE 4 minutes, REVIEW..render 3 minutes.

## 3. What the run got wrong

1. **A boundary sentence in `gaps` tripped the engine's lexical proof-word detector.** B4's `gaps`
   said "not a theorem about all graphs"; the detector matches `theorem` with no negation handling and
   refused the whole battery (`claim asserting a proof but not declared formal`). False verdict it
   would have produced: none here, because `gaps` is not a `CRITERIA_FIELDS` entry and the sentence
   could be reworded with the criteria hash unchanged. **Had the same word been in the frozen
   `statement`, the run would have been unrepairable** --- exactly the fate of this lane's `n = 3`
   census run. Layer: **engine**. Landed as ISSUE-1.
2. **The sign error in the comparison rule** (draft, fixed before the artifact). False verdict it
   would have produced: an argmin set wrong on 4156 of 4374 data, i.e. the run's central object
   inverted. Not landed as an ISSUE: it was this run's own draft, and the tooth that caught it is in
   the artifact.
3. **The census borders are two graphs at `n = 4`.** Named in the claim's `gaps`.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `PROOF_WORDS` fires on a negated mention (`not a theorem`), refusing the battery on a non-criteria field | engine | yes, ISSUE-1 (medium) |
| a sign-blind squaring in the sign rule is only caught by an independent cross-check | workflow | no (this run's own tooth caught it; the pattern is in its REVIEW) |
| the binding set and the argmin set of `rho` are different objects, named together in row (DT) | question | no (reported in REVIEW with its count; the note's sentence is not false, just easily misread) |

## 5. Would the amendment have been right *before* this run?

* "**Handle the sign before squaring a comparison**" --- **yes**, and the general rule (an independent
  numeric cross-check on every datum) is what caught it; the tooth is now in the artifact.
* "**Do not quote a negated proof word in `gaps`**" --- **yes**, but as a workaround, not a fix: the
  detector should not fire on a negated mention, and this run files that.
* "**Declare the channel before the freeze**" --- **yes**, fourth confirmation in this window (4/4
  verified on the first successful battery).

## Landed in this retrospective

ISSUE-1 (engine, medium): the lexical proof-word detector refuses a run whose boundary says
"not a theorem".
