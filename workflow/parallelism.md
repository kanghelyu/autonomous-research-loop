# Parallelism: what to run wide, what must stay serial, and how to pick N

A run that leaves the machine idle is a run that is slower than it has to be — but
**cores are not the budget on this class of machine: memory is.** The measurements below
are the reason this file exists, and the policy is a consequence of them, not a taste.

## The measurements that set the budget

Taken on this host (20 cores, 14 GiB RAM, 11 GiB swap; the machine's own values live in
`$WS/LOCAL.md`):

| what | wall | peak RSS |
|---|---|---|
| one batch compile, `lake env lean FILE` (file imports Mathlib) | **5.7 s** | **6.6 GB** |
| four batch compiles at once (`&` + `wait`) | 17.0 s wall, 2m11 s CPU | ~4 × 6.6 GB → swap |
| one **warm** Lean LSP session (`lean-lsp-mcp` + its `lean --server`) | — | **7.8 GB** (6.54 + 1.16 + 0.07) |
| first query in a session (Mathlib load, file elaborated) | **16.6 s** | — |
| every later query in the same session (`lean_goal`, `lean_diagnostic_messages`) | **0.0 s** | — |

Two consequences, and they point in opposite directions:

* **Lean work is memory-bound, not CPU-bound.** A 20-core machine runs *one* Mathlib-loaded
  Lean process comfortably, *two* if it is otherwise idle, and **four is a mistake**: the
  four-way row above is 17 s of wall clock for 4 × 5.7 s of serial work plus 2m11 s of CPU —
  the extra CPU time is the swap thrash, and it makes every other process on the machine slow.
  So "more parallelism" for Lean means **one warm server answering many questions**, not many
  cold compiles.
* **Everything that is not Lean should run wide.** Numeric sweeps, the ledger, the archive,
  document work and sub-agent research cost tens of megabytes each; there the board's cores are
  the budget and N can go to `cores - 2` (18 here) before anything else is true.

## Tier 1 — the proof loop: one warm LSP session, not a compile per edit

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
printf 'goal 620\nattempt 620 nlinarith ring positivity\nquit\n' \
  | python3 "$WS/scripts/lean_mcp_query.py" session PATH/TO/File.lean
```

The first query pays ~17 s; every query after it is free (measured 0.0 s). Compare the
alternative the runs were using — edit the file, insert `trace_state`, `lake env lean`, read
the goal — at 5.7 s *per iteration* and with the whole file re-elaborated each time. The same
server is what the IDE agents reach through the `lean-lsp` MCP server (twenty-three tools:
`lean_goal`, `lean_diagnostic_messages`, `lean_multi_attempt`, `lean_minimal_hypotheses`,
`lean_hammer_premise`, `lean_loogle`, `lean_local_search`, `lean_verify`, `lean_profile_proof`,
…), configured in `~/.config/Trae CN/mcp.json` for the IDE and reachable headless through the
helper above.

Two rules that come from how the LSP resolves projects:

* the file must live **inside** a Lean project (a `lean-toolchain` ancestor); a run directory is
  not one. Query a copy under the project, e.g. `$AR_MATHLIB/arl-scratch/<run>/File.lean`, and
  keep the artifact in the run directory as the source of truth;
* one session per file that is being edited. Two sessions on the same file fight over the same
  LSP state; two sessions on *different* files are two 7.8 GB processes and do not fit together.

## Tier 2 — milestones: batch compiles, bounded by memory

`lake env lean` is still what the kernel check reads (0 errors, 0 warnings, no `sorry`), so it
is run at milestones — after a proof is complete, and once at the end of the artifact. When
several **independent** files must be compiled (a probe battery, an artifact plus its probes),
use the wrapper, which computes N from *measured free memory* rather than from the core count:

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
sh "$WS/scripts/parallel_lean.sh" file1.lean file2.lean ...   # prints per-file verdict + N
```

`parallel_lean.sh` assumes 7 GB per worker and never exceeds `(free - 2 GB) / 7 GB`: on the
reference machine that is **N = 1** with the IDE open, 2 on a quiet machine. If a run really
needs more Lean throughput than that, the answer is Tier 1 (one warm server), not a bigger N.

## Tier 3 — everything else: run it as wide as the cores allow

* **Numeric sweeps.** Independent instances go to a process pool; `OMP_NUM_THREADS=1` (and
  `OPENBLAS_NUM_THREADS=1`) inside each worker, so a pool of N does not spawn N × cores threads:

  ```python
  import os
  os.environ.setdefault("OMP_NUM_THREADS", "1")
  from multiprocessing import Pool
  with Pool(processes=min(os.cpu_count() - 2, 18)) as pool:
      rows = pool.map(one_instance, seeds)
  ```

  A sweep of 10 000 seeds that took minutes single-threaded finishes in seconds here; the
  channel's own JSON output is unchanged, so the ledger sees the same artifact.
* **Sub-agents.** Independent workstreams (a literature pass, a documentation rewrite, a numeric
  channel, a retraction hunt) go out **in one message** as concurrent dispatches; the engine's
  `ar dispatch` fan-out already assumes several roles per phase. Cap the number of *Lean-heavy*
  sub-agents at one — see the memory row above — and keep the rest non-Lean.
* **Local housekeeping** (ledger append, Obsidian archive, `check_docs`, index regeneration) is
  append-only or idempotent and may run concurrently with anything; it is also cheap, so it needs
  no policy beyond "do it while the long job runs".

## What must stay serial — the invariants parallelism may not break

1. **One writer per run directory.** Two `ar` commands against the same `--run` concurrently
   corrupt the phase machine's view of the world; the artifacts, the freeze and the battery are
   all keyed to one run. Fan out *inside* a run through `ar exec` and sub-agents, never by
   launching a second engine process on the same directory.
2. **Freeze before building, verify after.** `ar dispatch --freeze` hashes the criteria and the
   anchor; the battery refuses if anything moved. Concurrency does not change this order.
3. **Append-only ledgers** (`progress.log`, `archive/failures.jsonl`, `artifacts/provenance.jsonl`,
   `registry.jsonl`) are safe to append to from several processes; nothing else in a run
   directory is.
4. **A claim is one artifact.** A phase's artifacts may be built in parallel across *claims*,
   but each claim's numeric channel writes its own `$AR_OUT`; two channels writing the same
   artifact id is a race, not a speed-up.
5. **Record the budget.** The settled numbers go into the run's assumption ledger:

   ```sh
   sh "$WS/scripts/ar" decision --run RUN --question "how wide may this run go?" \
     --assumption "N_lean=1 (7 GB/worker measured), N_cpu=min(cores-2,18), sub-agents: 1 Lean-heavy + rest non-Lean" \
     --risk "a second Lean worker swaps and slows the whole machine; the budget is re-measured when free memory changes"
   ```

## How to pick N when the machine is unknown

Measure, do not guess — four commands, any of which changes the answer:

```sh
nproc; free -g; uptime          # cores, RAM, load
ps -eo rss,comm --sort=-rss | head -5    # who is already holding memory
```

then `N_lean = max(1, (avail_GB - 2) // 7)`, `N_cpu = max(1, cores - 2)`, and raise N in steps
(4 → 8 → 12 → 16) while watching `free -g` and `uptime` in a second terminal: if swap-in moves
or the load average passes twice the core count, step back one notch and keep the step where the
machine still felt instant. That step, not the theoretical maximum, is the budget — a run whose
own concurrency makes the laptop sluggish pays for it in the next run's latency.

The one-line check before every wide push:

```sh
watch -n2 'uptime; free -g | head -2'
```