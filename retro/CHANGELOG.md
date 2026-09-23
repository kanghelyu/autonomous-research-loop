# CHANGELOG -- changes to the workflow layer

One line per change, appended by whoever landed it: the retrospective that proposed it, or
the weekly maintenance job. **A change with no line here did not happen.**

The format is the one this repository uses everywhere: not "the gate check was improved"
but *what changed*, and *the false verdict the old behaviour would have produced*. The
second half is what makes an entry usable a year later; the first half alone is a diff
summary.

Newest first.

| date | version | run that demonstrated it | what changed | the false verdict the old behaviour produced |
|---|---|---|---|---|
| 2026-09-23 | 3.2.4 | -- (weekly maintenance, measured on the host) | the concurrency policy in `workflow/parallelism.md`, `SKILL.md` and `scripts/parallel_lean.sh` now charges **1 GB per worker with 3 GB headroom and a default cap of 6**, instead of 7 GB per worker with the old `N = 1`; the `6.6 GB` figure is documented as shared mmap of the Mathlib oleans rather than a per-worker cost, and the five clean re-measurements (1 → 3.84, 4 → 1.33, 8 → 0.83–0.98 s/file) replace the earlier curve whose "knee at 6, 8 degrades to 2.38 s/file" point was taken while the zram experiment was churning the host and is not reproduced | the old model computed `workers=1` on a 20-core host and left 19 cores idle for a whole round — the measured cause of "the machine is always cool" — and the intermediate curve's knee-at-6 claim would have capped a host that measurably keeps improving to 8 |
| 2026-09-23 | 3.2.4 | `2026-10-09-masa-ce-unique` | the ordering rule now says the criteria freeze hashes each claim's `script`/`artifact`/`counterexample_search` as well as its statement, so the full channel spec is decided at `HYPOTHESIS`; a new hard rule requires a local weak-tactic probe of **every** registered claim, since the engine's generator replicates only the last declaration | a run that froze with Lean-only criteria could not wire the numeric channel it had promised, and a multi-claim file shipped statements whose "no weak tactic closes it" was unbacked — run 20 reported the first as a criterion-wording gap and the second would have hidden three unprobed theorems |
| 2026-09-20 | 3.0.0 | -- (architecture, no run) | the workflow moved into one shared workspace; `SKILL.md` became a pointer; the ledger, the retrospective and the weekly review were added | the skill existed as a full copy per agent, so a workflow update reached whichever copy that agent happened to load; that is how five releases of a guard stayed invisible to the runs that needed it |
