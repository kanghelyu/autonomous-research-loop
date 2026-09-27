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

One recurring tick per hour, and it **measures first**:

    <workspace>/tooling/… status      # beacon age + a state token: ALIVE / YIELD / STALE-DEAD

- **ALIVE** → a session is live. **Write no file, not even a memory line.** Stop. This is the cheap path.
- **YIELD / STALE-DEAD** → take over: work the first unfinished item of the plan in the records folder,
  re-claim liveness with a beat, and re-beat at least every 20 minutes.
- **The step, not the age, decides.** A beacon can print `age ALIVE` with `step YIELD`: the age is when the
  file was written, the step is what the writer did. Take over on `YIELD` regardless — measured 2026-09-27.
- On stopping, beat with `YIELD` in the note so the next firing takes over at once rather than waiting out
  a staleness window.

**The tick writes no records.** It reports in its reply. A record that exists only to prove a tick ran is
the noise this doctrine exists to prevent.

## 8. If the workspace is not there

`$ARL_WORKSPACE` unset or absent: say so, create nothing, ask nothing. If the shared workflow file cannot
be read, **do not infer the workflow from this file** — this file states the output contract and the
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

