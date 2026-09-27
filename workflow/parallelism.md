# Parallelism: what to run wide, what must stay serial, and how to pick N

A run that leaves the machine idle is a run that is slower than it has to be — but
**cores are not the budget on this class of machine: memory is.** The measurements below
are the reason this file exists, and the policy is a consequence of them, not a taste.

**This file sizes workers inside a run.** For how many *agents* to run at once — and why a
serial queue of pre-frozen questions beats a fan-out of delegates over dependent work — see
`workflow/campaigns.md`.

## The measurements that set the budget

Taken on this host (20 cores, 16 GB RAM, 15.5 GB swap of which 11.1 GB is zram; the machine's
own values live in `$WS/LOCAL.md`):

| what | wall | peak RSS |
|---|---|---|
| one batch compile, `lake env lean FILE` (file imports Mathlib) | **4.5–5.7 s** | **6.6 GB** — but see the note under the table |
| four batch compiles at once (`&` + `wait`) | **7.0 s wall (2.6x)**, 2026-09-23 re-measurement | MemAvailable −0.1 GB; spill into zram |
| the same four, as first measured (2026-09-22) | 17.0 s wall, 2m11 s CPU | this was read as "swap thrash"; the wall clock already beat 4 × 5.7 s |
| concurrency curve, s/file (2026-09-23) | 1 → 3.84, 2 → 2.07, 4 → 1.33, 6 → 0.94–1.02, **8 → 0.83–0.98** | five measurements, warm oleans, idle host: **no knee up to 8**; MemAvailable stayed above 6 GB |
| one **warm** Lean LSP session (`lean-lsp-mcp` + its `lean --server`) | — | **7.8 GB** (6.54 + 1.16 + 0.07) |
| first query in a session (Mathlib load, file elaborated) | **16.6 s** | — |
| every later query in the same session (`lean_goal`, `lean_diagnostic_messages`) | **0.0 s** | — |

**The 6.6 GB row is not a per-worker cost.** That RSS is dominated by memory-mapped Mathlib
oleans, which every worker shares: one compile moved `MemAvailable` by under 0.1 GB, and the 4-
and 6-way runs left ~10 GB available while the spill went to zram (5.9 GB logical → 1.4 GB
compressed). Treating 6.6 GB as private is what produced the old `N = 1` policy and left a
20-core machine running one core. The other trap in the same direction: the first batch after
the oleans leave page cache costs **5–30 s/file** (measured 32.5 s/file cold vs 4.5 s warm) — a
cache refill, not a concurrency penalty, and keeping the LSP session or a warm batch around is
what avoids paying it repeatedly.

Two consequences, and they point in opposite directions:

* **Lean compiles are throughput-bound, and the earlier "memory-bound, N = 1" reading was
  wrong.** Serial `lake env lean` costs 3.8–5.7 s/file; 4 at once cost 1.33 s/file (2.9x) and 8 at
  once 0.83–0.98 s/file (4.3x), so on this host **more workers keep paying up to 8** and the cap is
  a memory guard rather than a throughput knee. An earlier reading of this file claimed a knee at 6
  with 8 degrading to 2.38 s/file; that number was taken while the zram experiment was churning the
  same host and **is not reproduced** — five clean re-measurements all put 8 ahead of 6, which is
  why the wrapper's `MAX=6` is documented as a conservative default and not as an optimum. So "more
  Lean throughput" means **several independent milestone compiles at once**, plus a warm server
  answering many questions for the iteration loop — never a compile per edit.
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

`parallel_lean.sh` charges 1 GB per worker with 3 GB headroom and caps N at 6 by default. On this
host with the IDE open that is N ≈ 6 when memory is free and N = 1–2 when it is not, which is the
intent: the wrapper is a memory guard that happens to be wide, not a core counter. The cap is a
default, not a measured optimum — 8 workers measured *better* than 6 (0.83–0.98 vs 0.94–1.02 s/file)
on an idle host, so `MAX=8` is a reasonable local choice when nothing else is running. If a run
needs more Lean throughput than that, the answer is still Tier 1 (one warm server) for iteration.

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
     --assumption "N_lean=6 (1 GB marginal per worker measured, 6.6 GB RSS is shared mmap; knee at 6), N_cpu=min(cores-2,18), sub-agents: 1 Lean-heavy + rest non-Lean" \
     --risk "8-way compiles degrade to 1.9x; the cold-olean first batch costs 5-30 s/file; the budget is re-measured when free memory changes"
   ```

## The machine is part of the run's state — nothing outlives its run

Concurrency is bounded from below by what is already running, and a run's footprint does not end
when its phase machine closes. The measured incident (`references/pitfalls.md` item 60): two scripts
of a run that had already reached `SOLVED` kept two cores and **6.3 GB** busy for another hour,
until `earlyoom` killed the larger one with the host at **8.46 % memory / 9.84 % swap free** — the
next kill could have been the desktop, the IDE or another agent's compile. Three rules follow, and
they cost nothing:

* every launched script that is not the channel itself carries a wall-clock bound:
  `timeout 1800 python3 …` (a symbolic resultant with free parameters is the usual offender; it has
  no heartbeat and no channel watching it);
* a heavy script is run **awaited**, never orphaned; if it must go to the background, the same shell
  that started it collects it, and the run's close runs `pgrep -f '<slug>'` — it must print nothing
  — besides reading `free -g` before and after the heaviest step;
* when `earlyoom` fires it is an incident to record, not background noise: it means memory and swap
  were both under 10 %, which is the state in which the next kill lands on something the user needs.

## How to pick N when the machine is unknown

Measure, do not guess — four commands, any of which changes the answer:

```sh
nproc; free -g; uptime          # cores, RAM, load
ps -eo rss,comm --sort=-rss | head -5    # who is already holding memory
```

then `N_lean = min(6, max(1, (avail_GB - 3) // 1))`, `N_cpu = max(1, cores - 2)`, and raise N in steps
(4 → 8 → 12 → 16) while watching `free -g` and `uptime` in a second terminal: if swap-in moves
or the load average passes twice the core count, step back one notch and keep the step where the
machine still felt instant. That step, not the theoretical maximum, is the budget — a run whose
own concurrency makes the laptop sluggish pays for it in the next run's latency.

The one-line check before every wide push:

```sh
watch -n2 'uptime; free -g | head -2'
```