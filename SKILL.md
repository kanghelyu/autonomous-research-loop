---
name: autonomous-research-loop
description: Fully autonomous, non-interactive research loop for mathematics and mathematical physics, under a strict OUTPUT SHAPE. A run's outputs are exactly three kinds of thing — full-record notes, Lean formalisation, journal-submittable papers — plus ONE `.md` records folder; nothing else is an output. The author's own sentence is the standard; do not re-derive or widen it. An unproved hypothesis is stated as a named conjecture and carried by NO theorem. Plans and retrospectives go into that one records folder (`$ARL_WORKSPACE/workflow/ledgers.md`), never one-per-session. Off-goal but meaningful results are PARKED in a `tbd` folder outside the workspace; redundancy goes to the trash, never `rm`. The five failure modes of a restructure, and its acceptance test, are in `references/restructure-failure-modes.md`. The evidence rules are in `references/evidence-rules.md`. Eight role-scoped sub-agents live under `agents/`; every verdict stays with the engine. This file carries the output contract and the evidence rules; the engine mechanics are in `$ARL_WORKSPACE/WORKFLOW.md`. Use for unattended question-to-paper pipelines, a Lean formalisation stalled on a Mathlib lemma, a long run that risks answering a question nobody asked, or tidying a research workspace to a publishable shape. Triggers (English): autonomous research, automated paper, unattended pipeline, never ask me, run until solved, autoformalization, Lean formalization loop, statement fidelity, Mathlib gap, sub-agents for research, output shape, park not delete, consolidate records. Triggers (Chinese, match aliases): 全自动科研, 自动出论文, 子agent, 只留notes和Lean和文章, 计划只放一个文件夹, 跑偏的移出去, 不要问我, 一直做别停.
agent_created: true
version: 4.0.0
---

# autonomous-research-loop — the output shape, and the rules that keep it

This file carries the **contract for what a run may produce**, and the evidence rules. The engine
mechanics — channels, gates, the battery, the ledger — live in one shared file read by every agent on
the machine:

    WS="${ARL_WORKSPACE:-$HOME/ARL}"      # then read $WS/WORKFLOW.md

Read `$WS/WORKFLOW.md` for *how a run is executed*, `$WS/workflow/ledgers.md` for *what the run
must record and where*, and **this** file for *what it may leave behind*. Where they disagree
about outputs, this file wins.

---

## 1. The output shape — three kinds of thing, plus one records folder

    note/      the full-record notes: the mathematics, with its machine-check table. The source of truth.
    lean/      the Lean formalisation: the sources, and the machine-check evidence bundle they cite.
    papers/    the journal-submittable documents. One directory each, with its own builder.
    records/   ONE folder. `.md` only. Plans, decisions, positioning, corrections, indices.

**Nothing else is an output.** Not a companion volume, not a process record, not a split index, not a
per-run summary. If a result belongs in none of the four, it belongs in `tbd` (§4).

**One standing exception.** A report's directory may also hold its instrument and its saved output — the
report's evidence, not a fifth output; "`.md` only" does not bar them, and they must not be moved or deleted.

**No new products.** A component serves a deliverable; it is not itself a deliverable. A hook written to
support a Letter is part of that Letter's evidence — it is not a fifth paper and it gets no volume of its
own. Before creating anything, name which of the four it is. If the answer is "none", do not create it.

## 2. The standard is the author's sentence

Take the goal as the author states it, **verbatim**, and put it at the top of the records folder. Do not
re-derive it, widen it, or improve it. Do not re-litigate whether it is reachable: when it is closed by
two independent routes, print both routes once and stop arguing about them.

A goal is usually a **conjunction**. When one conjunct is unreachable, do not quietly drop it and do not
keep grinding: name the clause that is a declared reading, keep the rest unweakened, and say so in the
same sentence as the claim.

## 3. A hypothesis is not a theorem

An unproved hypothesis may **not** stand among a theorem's hypotheses. State it as a **named conjecture**,
keep it out of every hypothesis list, and add the sentence *"nothing in this paper depends on it"*. A
theorem true only under a conjecture is not a theorem.

Corollary: an exact **identity** to an object already in the literature is worth more than a derivation
from your own premises — it says the object was never a choice. Prefer it, and lead with it.

## 4. Park, don't destroy

| what | where |
|---|---|
| off-goal but **meaningful** — a strayed result, an abandoned line, an unfinished workspace | a `tbd` folder **outside** the workspace. Never deleted. Never mentioned in the deliverable. |
| **pure redundancy** — a byte-identical copy, a tarball of a directory that still exists, an old snapshot | the platform trash: `gio trash`, macOS Trash, Windows Recycle Bin. **Never `rm`.** |
| **regenerable build artifacts** (`*.aux`, `*.log`, `*.out`, `*.toc`, `__pycache__`) | the trash — but **read §5.3 first** |

**Before any move or delete: measure.** Establish the set, then establish who depends on it. To call
something a duplicate, hash a sample as well as matching names, and say which you did — name-matching is
strong evidence and not proof.

## 5. The five measured failure modes of a restructure

All five -- nested `mv`, hardcoded generator paths, a destroyed generated cross-reference
file, an orphaned state file, and renamed label/prose paths -- are tabled with their
symptoms and the acceptance test in `references/restructure-failure-modes.md`. The rule
that survives here in one line: **a restructure is not finished until every product is
rebuilt and its numbers re-printed.**

## 6. Evidence, not assertion

Four rules stand between a claim and a reader: every count is printed by a command run at
the moment of writing; a classification prints its member **set**, not only its size; Lean
counters come from Lean's own `declaration uses 'sorry'` warning plus a per-declaration
`#print axioms` probe, never a token scan; and you grep the **rendered** artefact, not only
the source. The rules and the measurements behind each -- including that a criterion must be
satisfiable before it is frozen, and that `S1`-`S4` are written at the same sitting as the
criterion -- are in `references/evidence-rules.md`. **None of them is optional.**

## 7. The loop

**WHERE THE WORKSPACE IS, WHEN NOBODY SAYS.**  `$ARL_WORKSPACE` is usually **unset** in this
environment, and `$HOME/ARL` is the ENGINE's repository (`WORKFLOW.md`, `runs/`, `scripts/`,
`mathatlas/`) — it is **not** the campaign.  The campaign root is its own git repository under
`$HOME/TRAE/`, one directory per campaign (`masa-selection-2026-09-20` is the live one), holding
`note/ lean/ papers/ records/ evidence/ tooling/`.  It is the campaign root — not the engine — that
carries the output shape of §1 and the plan the loop works.  Its **one** handoff page
(`records/HANDOFF.md` — **one file, overwritten, never appended**, and written only when the author asks for
one) names the state, and the plan's own next-step table is the pointer: read the step before re-deriving
anything.
`lean/` inside it is a NESTED git repository with its own history and version numbers; a commit that
touches a carrier belongs to the bundle first, then to the campaign root as a gitlink.

One recurring tick per hour, and it **measures first**.  In this environment the beacon is a FILE, not
a subcommand:

    <campaign-root>/tooling/.beacon.json      # {ts, writer, step, note}; step is ALIVE / YIELD / …
    date                                      # compare against ts to get the age

- **ALIVE** → a session is live. **Write no file, not even a memory line.** Stop. This is the cheap path.
- **YIELD / STALE-DEAD** → take over: work the first unfinished item of the plan in the records folder,
  **then keep taking the next one until the hour is spent** (see the budget bullet below — the item is not
  the unit), re-claim liveness with a beat, and re-beat at least every 20 minutes.
- **The step, not the age, decides.** A beacon can print `age ALIVE` with `step YIELD`: the age is when the
  file was written, the step is what the writer did. Take over on `YIELD` regardless — measured 2026-09-27.
- On stopping, beat with `YIELD` in the note so the next firing takes over at once rather than waiting out
  a staleness window. **But a beat that closes ONE ITEM is not a stop, and the reply must not be written
  there.** The unit is **one reply, not one session** — the author's ruling, 2026-09-29, verbatim: *"我说的
  一小时不是一个session总的一小时，是每次回复一小时"*. Each message he sends buys one hour of work; the
  window opens at the start of the turn (`beat --open`), the steps chain inside it, and the reply is written
  only when the window's own tool says `RELEASED`. Measured on the live campaign, 2026-09-29: a window's
  receipts sat ~4 minutes apart across **56 minutes of wall clock, and the author was typing `continue`
  between every one of them** — so wall clock cannot be read as "the session worked an hour", and what he
  actually experiences is the **return of the reply**. Three beats, and confusing the first two is what
  turns a campaign into a run of three-minute replies: `--open` opens the window and stamps `started`;
  `--step ALIVE` is a **receipt** — one item done *and this turn is continuing*; `--step YIELD` means **this
  reply is ending**, and is allowed only once the hour is spent or a blocker is named. The clock is carried
  by every beat and moved only by `--open`, so no beat pattern can reset it, and an early YIELD is counted as
  a hand-back rather than honoured as a new window. **And the discipline is enforced from outside the model**
  by a `Stop` hook (`~/.codebuddy/hooks/arl-hour-gate.py`): it returns `continue:false` while the window this
  session owns is fresh and the hour is unspent, so the reply does not go out. A contract, a warning and a
  counter all live inside the thing that decides to answer; the hook does not. The one early exit it lets
  through is a **named blocker** on the beacon (`--step BLOCKED --note "..."`).
- **A takeover is work; it is not the supervision tick, and its budget is an hour.** The word "tick"
  names two opposite contracts. `$WS/workflow/tick.md` is a **read-only** pass — clause 5 boxes it at
  *"Roughly ten minutes and thirty tool calls."*, and it says of itself *"It opens no question, freezes
  nothing, produces no claim, no verdict and no artifact of mathematics."* (Installing it adds a third
  wording of the same box: `install/TICK-PROMPT.md`, *"finish inside about ten minutes and thirty tool
  calls"*.) A beacon takeover is the other thing: it carries the campaign's work. **The author's ruling,
  2026-09-29, verbatim: "我是想一次1小时以上。"** So a working window runs **an hour or more, not one
  item**; it beats every 20 minutes while it runs; and its finish line is not the head item's first clean
  commit. Stopping when one item is committed is stopping at a tenth of the budget, and `YIELD` marks a
  window that **ended**, not one that was allowed to leave. **The hour is measured, not claimed**: the
  campaign's own instrument prints the elapsed time off the beacon's `started` field and exits non-zero
  while the hour is unspent (`night15h.py window` on the live campaign), and the window's first beat carries
  the start (`beat --started`; a beat after a `YIELD` opens a new window and re-stamps it). The working
  pass's contract is `$WS/workflow/window.md`, its host prompt is `install/WINDOW-PROMPT.md`.
- **The step of record is the campaign plan's own open step, not a handoff residue.** The author's
  second ruling, same day, verbatim: "我意思是要一直跟着最终计划走。" The campaign plan
  (`records/PLAN-ULTIMATE.md`) carries its own dependency order and, since that ruling, a **§11
  "下一步"** table at its end — the window reads that table and takes a step from it. The campaign's
  **residue tables** — the closed handoff logs, the carrier table, the formalisation ledger — hold what a
  given carrier does not carry and which instrument has lied. They are defect lists, not a plan; a window
  that works one every time is off the plan. And a **carrier-engineering queue is not a step at all** — the
  plan itself says of it *"它是每一步的收尾动作，不是独立项目"*, so it attaches to a step or it waits.

**The tick writes no records.** It reports in its reply. A record that exists only to prove a tick ran is
the noise this doctrine exists to prevent.

## 8. If the workspace is not there

`$ARL_WORKSPACE` unset is the NORMAL case, not an error — look under `$HOME/TRAE/` for the campaign
root as §7 says, and work there. **Only if no campaign root exists at all**: say so, create nothing,
ask nothing. If the shared workflow file cannot be read, **do not infer the workflow from this file** — this file states the output contract and the
evidence rules, not the engine's channels or gates.

## 9. Non-negotiable

- Never `rm`. Deletions go to the trash. The loop never empties a `tbd` folder.
- Never edit a frozen artefact (`tooling/freeze/**`, a closed run's files, `claims.jsonl`) or the engine
  library (`scripts/arlib/**`) — file an issue instead.
- Never ask the author anything. If a decision is his, state it in the reply and take the next unblocked
  item.
- A `SKIP` is never a pass. `PARTIAL` is reported as `PARTIAL`; the only real failure is a `PARTIAL`
  reported as done.


---

## AUTHOR RELAXATION, 2026-09-26 (binding, from the author's own words)

Four relaxations of the placement and scope restrictions above -- the wider output set of a
computation campaign, the one campaign-level computation record, the 10-page Letter cap, and
widest-first -- are recorded, with the author's verbatim sentences, in
`references/author-relaxation.md`. The evidence rules were not relaxed.

