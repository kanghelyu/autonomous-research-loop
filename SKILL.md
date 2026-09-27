---
name: autonomous-research-loop
description: Fully autonomous, non-interactive research loop for mathematics and mathematical physics, under a strict OUTPUT SHAPE. A run's outputs are exactly three kinds of thing — the full-record notes, the Lean formalisation, and the journal-submittable papers — plus ONE folder of `.md` records; anything else is not an output. The author's own sentence is the standard and is not to be re-derived or widened. An unproved hypothesis is stated as a named conjecture and carried by NO theorem. Plans, handoffs, briefs, runbooks and retrospectives are consolidated into that one records folder, never scattered one-per-session. Off-goal but meaningful results are PARKED in a `tbd` folder outside the workspace, never deleted; pure redundancy goes to the platform trash, never `rm`. Includes the five measured failure modes of a restructure (nested mv, hardcoded generator paths, destroyed generated cross-reference files, orphaned state files, renamed label paths) and the rule that every restructure ends by rebuilding every product and reprinting its numbers. Evidence rules: every count printed at write time, a classification prints its member SET, Lean counters from Lean's own diagnostics plus a per-declaration `#print axioms` probe, and grep the RENDERED artefact rather than only the source. Eight role-scoped sub-agents live under `agents/` (counted 2026-09-26 — `ls agents/*.md | wc -l`; re-count rather than trusting this number); the engine keeps every verdict, never a sub-agent's report. This file carries the output contract and the evidence rules; the engine mechanics live in `$ARL_WORKSPACE/WORKFLOW.md`. Use for unattended question-to-paper pipelines, a Lean formalisation stalled on a Mathlib lemma, a long run that risks answering a question nobody asked, or tidying a research workspace to a publishable shape. Triggers (English): autonomous research, automated paper, unattended pipeline, never ask me, run until solved, autoformalization, Lean formalization loop, statement fidelity, Mathlib gap, sub-agents for research, output shape, park not delete, consolidate records. Triggers (Chinese, kept as match aliases, not prose): 全自动科研, 自动出论文, 子agent, 只留notes和Lean和文章, 计划只放一个文件夹, 跑偏的移出去, 不要问我, 一直做别停, 别偏离我的问题, 跑偏.
agent_created: true
version: 4.0.0
---

# autonomous-research-loop — the output shape, and the rules that keep it

This file carries the **contract for what a run may produce**, and the evidence rules. The engine
mechanics — channels, gates, the battery, the ledger — live in one shared file read by every agent on
the machine:

    WS="${ARL_WORKSPACE:-$HOME/ARL}"      # then read $WS/WORKFLOW.md

Read `$WS/WORKFLOW.md` for *how a run is executed*. Read **this** file for *what it may leave behind*.
Where they disagree about outputs, this file wins.

---

## 1. The output shape — three kinds of thing, plus one records folder

    note/      the full-record notes: the mathematics, with its machine-check table. The source of truth.
    lean/      the Lean formalisation: the sources, and the machine-check evidence bundle they cite.
    papers/    the journal-submittable documents. One directory each, with its own builder.
    records/   ONE folder. `.md` only. Plans, decisions, positioning, corrections, indices.

**Nothing else is an output.** Not a companion volume, not a process record, not a split index, not a
per-run summary. If a result belongs in none of the four, it belongs in `tbd` (§4).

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

All five were hit in a single afternoon. Each one compiles and reports success while the artefact is
broken.

1. **Nested `mv`.** `mkdir -p lean; mv verification-repo lean` does **not** rename — it moves the
   directory *inside* `lean/`, giving `lean/verification-repo/`. Use `mkdir` and move the **contents**,
   or test whether the destination exists first. Symptom: paths one level deeper than expected.
2. **Hardcoded generator paths.** Scripts assemble paths from components, e.g. `PROJ / "workspaces" / name`.
   **Renaming a directory breaks them at run time, not at compile time**, and grepping for the literal
   path finds nothing. Grep for the **component**, not the path.
3. **A generated inter-file artefact is a forward dependency, not a leftover.** A `.aux` snapshot that
   another document cross-references (`xr` / `\externaldocument`) is generated *and* required. A blanket
   `*.aux` sweep destroys the cross-references while **every individual compile still reports success** —
   it surfaces only as hundreds of `Reference ... undefined`. Regenerate via the generator's own entry
   point (`sh build.sh`), never by hand.
4. **An orphaned state file.** A liveness beacon, a lock, a cache may live inside a folder being emptied.
   Re-point it *before* emptying, or the keep-alive dies silently reporting `NO-BEACON`.
5. **Renamed label and prose paths.** If an identifier appears in `\label`, `\ref` or prose, renaming it
   breaks every reference to it — 452 undefined references in one case here. Grep the **rendered**
   artefact afterwards.

**A restructure is not finished until every product is rebuilt and its numbers re-printed:**

    pages / LaTeX errors / undefined references      (per paper, two passes of pdflatex)

The same numbers coming back is the acceptance test. A restructure that "looks right" and was not
rebuilt has verified nothing.

## 6. Evidence, not assertion

- Every count printed in prose comes from a command run **at the moment of writing**. Never recall one.
- A classification claim prints its **member set**, not only its size. Measured: two independent routes
  agreed on the number `12` while the sets differed by one element each way. A count is a lossy summary of
  a set, and a lossy summary that agrees is not agreement.
- **Lean counters come from Lean, not from a token scan.** Use its own `declaration uses 'sorry'` warning
  and a per-declaration `#print axioms` probe. Measured against a truth of 2: a naive grep said 6, a
  comment-stripping scanner said 3 — and the engine's own scan is a raw regex that fails a clean file for
  *stating* that it contains none of the forbidden tokens. Worse, `native_decide` introduces an axiom
  carrying no token to count, so the token scan misses it in the dangerous direction: a **false PASS**.
- **Grep the rendered artefact, not only the source.** A phrase deleted from the `.tex` survived a line
  break and stayed visible to the reader while the source grep returned zero.
- A criterion must be **satisfiable before it is frozen**: take one object of each kind, ask which verdict
  the criterion demands, and if any answer is "none" it is not yet a criterion. A criterion with a closed
  verdict set that *also* forbids leaving an object without a verdict makes the honest answer illegal —
  and therefore rewards inflating a headline number.
- Write the substance test `S1`–`S4` (non-triviality, depth, completeness, consequence) at the same
  sitting as the criterion, before any claim exists. An apparatus that asks only *"is it true?"* will
  verify a trivial question to the end.

## 7. The loop

One recurring tick per hour, and it **measures first**:

    <workspace>/tooling/… status      # beacon age + a state token: ALIVE / YIELD / STALE-DEAD

- **ALIVE** → a session is live. **Write no file, not even a memory line.** Stop. This is the cheap path.
- **YIELD / STALE-DEAD** → take over: work the first unfinished item of the plan in the records folder,
  re-claim liveness with a beat, and re-beat at least every 20 minutes.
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

The author's instruction, verbatim:

    “目前阶段没有什么不能放的，位置合适上下文有逻辑就直接放，有不让你放的规则直接删掉规则，letter随便动，10页以内都能接受。”
    “那开始算呀，没什么不能算的，和我的结果相关的都可以算，别那么死板，如果skill很死板稍微放容一些。”

Relaxed here (the evidence rules stay; only the placement/scope restrictions go):

1. **A COMPUTATION CAMPAIGN'S OUTPUT SET IS WIDER THAN THE THREE KINDS.** The shapes above were
   written for a question-to-paper run. A run whose deliverable is a *decided number* additionally
   produces scripts and raw transcripts, and those are OUTPUT, not droppings: a printed number that
   cannot be traced to the exact command that printed it is not evidence. They live in ONE designated
   evidence directory at the workspace root (`evidence/`), one script and one `.out.txt` per artefact,
   never edited after the fact. This does not license per-session notes, ledgers or retrospectives.
2. **THE RECORDS FOLDER MAY CARRY ONE CAMPAIGN-LEVEL COMPUTATION RECORD.** In addition to a unit's
   four files, the campaign's single records folder may hold one rolling computation record
   (`records/COMPUTATIONS-<items>-<date>.md`) appending one section per computation, in the order they
   were run. Still one folder, still `.md` only, still no per-round summaries.
3. **THE LETTER IS THE AUTHOR'S, AND THE CAP IS 10 PAGES.** The `<= 6` page predicate is deleted (it
   was a blocker, not a standard). A result whose placement is appropriate may be written into the
   Letter directly; whether the Letter carries a scope qualifier stays the author's decision to state,
   not this process's to take.
4. **WIDEST-FIRST STILL BINDS.** Relaxing placement does not relax the standing instruction: attack the
   widest version, descend only when the widest is refuted or unavailable AND the conclusion does not
   use the missing strength, and when you descend name the clause given up and print the forcing
   object in the same sentence.
