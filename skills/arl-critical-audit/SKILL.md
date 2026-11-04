---
name: arl-critical-audit
description: >-
  The critical audit layer over the autonomous-research-loop (ARL) workflow: environment preflight so a Lean channel cannot silently report SKIP, the six audit gates a run must pass before its result may be called verified, the measured defect corpus behind each gate, and read-only scripts that measure a run corpus (retrospective completeness, stale passes, close events with no reason, prose whose strength exceeds its measured scope). Use when driving an ARL run or campaign, when asked whether a machine-checked result actually holds, or when a formalization "compiles" but the claim looks weaker than the original. Triggers: ARL, autonomous-research-loop, 自动科研, Lean 形式化, Mathlib 缺口, 陈述保真, SKIP 不是通过, 回顾未填写, 结果强度审计.
metadata:
  agent_created: true
  version: 1.1.0
---

# arl-critical-audit — the audit layer, not a second workflow

## Current authority and historical measurement scope — 2026-10-17

The latest user instruction and current ARL owner policies control scope. The dated
measurements below do not require Lean during a no-Lean conventional-proof phase or
override the single shared scientific record. A short proof, range extension or new
quantifier is not by itself evidence of weakening or lack of scientific value: compare
the original statement, actual model and consequence. A failed method/search is not a
universal impossibility result. Read the canonical plan's current historical-recovery
frontier before treating an old scope lock or completion label as an admission decision.
Independent code agreement must be supplemented by target-to-predicate/domain fidelity.

**This skill is not a copy of ARL and must never become one.** The ARL workflow lives in exactly
one place — `WS="${ARL_WORKSPACE:-$HOME/ARL}"` — and a second copy of it is a **fork**. The
repository has already produced one: two skills directories held full copies, they diverged, and
five releases of a guard were invisible to the runs that needed it. So:

- **Read** the workflow at `$WS/WORKFLOW.md` and run it from there.
- **Never** copy `WORKFLOW.md`, `workflow/`, `references/`, `agents/` or `scripts/` into this skill.
- This skill holds only what the workflow **cannot say about itself**: the audit gates, the measured
  defect corpus behind them, and read-only instruments.

## The one sentence this skill exists for

An apparatus that only asks *"is it true?"* will verify a trivial question all the way to `SOLVED`.
The measured instance: **377 run directories, 1447 registered claims, 341 machine-checked rows — and
the headline theorem still conditional on one unproved hypothesis, and the paper's central negative
claim with no quantifier at all**, because the class of candidate principles it is asserted over was
never defined. None of the 341 rows was wrong. They were cheap to verify, which is a different thing
from hard to answer.

**And the second half of the same measurement, which is the one that changes the SOP:** that campaign
ended with **no paper**. Every round had produced a verified claim, closed a gate and lengthened a
document, and the deliverable the author asked for — *"能投的几篇和一篇 prl"* — did not exist. A
campaign can therefore be locally correct in every round and still produce nothing, because **every
gate is local to a claim and no gate can see a product that is missing.**

So the ordering is fixed, and it is now longer than it was:

    aim before produce        substance before truth
    product before claim      anchor before claim
    reprint before announce   preflight before `PASS`

The first three are new, and they are the ones the measured failure was invisible to.

## The eight audit gates

Run these in order. A gate that cannot be answered is a FAIL, not a WARN — this is the whole point,
because every failure below was invisible from inside the run that committed it.

### A1 — Preflight: no channel may be `SKIP` when a `PASS` is claimed

```sh
sh scripts/preflight.sh            # resolves WS, exports the four variables, probes each one
```

`SKIP` is never a pass. Three of the eleven channels are Lean; when a toolchain is absent they report
`SKIP` and the run **degrades to `PARTIAL` instead of reaching `SOLVED` by omission**. Measured
consequence: a battery that reports every claim `verified` at a reduced scope **with nothing red**.
`AR_PYTHON` unset does the same to *every symbolic channel* silently.

Acceptance: `lean_kernel=PASS`, not `SKIP`; the interpreter actually has `sympy`; the pointer check
reports `ok-pointer` for every agent skills directory (a diverging copy is a fork).

### A2 — Substance test, written before any claim existed

Four sentences, inside `anchor.json` at `SCOPE`, hashed with the criterion freeze and printed beside
the result: `S1` non-triviality, `S2` depth, `S3` completeness, `S4` consequence. Template:
`templates/substance-test.md`.

**A2 asks one more question, and until it is answered the gate is not closed: *is there a discharge
channel for these four sentences?*** `WORKFLOW.md` states the requirement twice and makes it a condition
of `SOLVED`, and the engine has **no slot for it** — `ar anchor`'s flags are
`--sharpened/--criterion/--scope/--met/--claims/--how`, `arlib/anchor.py` writes four keys that do not
include them, `state.py` decides `SOLVED` from channel verdicts alone, and `grep -n 'substance\|S1'
scripts/arlib/*.py` returns nothing. So the requirement is **unexecutable as written**, and that is not
a hypothetical: measured 2026-09-26, **0 of 381** `anchor.json` in a live campaign carried `S1`–`S4`,
while that campaign's own prompt stated the rule. Until the engine gains the slots, the **freeze file is
the carrier** (`templates/substance-test.md`, or a campaign's freeze template) and it is hashed with the
criterion. A requirement recorded only in prose is not a requirement: prose can be reworded after the
result is known, which is the one thing the freeze exists to prevent.

A wave justified by *"it closes a residue of an earlier table"* is **not aimed**. Range extension —
the same technique on a wider parameter, a larger `n`, a bigger grid — is real work and not progress,
and no gate catches it because every gate is local to a claim.

### A3 — Literature at a recorded level, negative verdicts included

Every source row carries *how it was verified* **and at which level**: `abstract` / `body` /
`section` / `verbatim`. **A non-existence claim requires `body` or deeper.** A negative citation
verdict is as unverified as a positive one and more dangerous, because it silently *raises* novelty
while looking like diligence. Measured: one paper was judged three ways by three sessions — "the
closest precedent", "no such theorem exists", "the theorem exists, §5.1". The first two verdicts were
not independent mistakes: they were **the same mistake — checking one level above the claim —
producing opposite outputs.** The corrected net effect was a **reduction** in the novelty claim.

### A4 — Statement fidelity: three checks, all of them

- **anchors**, copied **verbatim** from `extract_statement`'s output — a hand-written anchor produces
  a false "the statement was silently weakened" FAIL;
- the **weak-tactic probe** — `rfl, trivial, simp, simp_all, decide, norm_num, omega, tauto,
  positivity, ring`; any one closing your statement means your statement is weaker than the original;
- **back-translation** — compared on quantifiers, range, constants, inequality direction,
  hypotheses and strictness. A boilerplate back-translation is a real refusal, and the fix is a
  genuine back-translation, **not** editing the hashed `statement`/`latex`/`lean`.

`sorry` compiles with exit code 0. **A green compile is not a proof of anything**; the `sorry` and
custom-`axiom` scans are separate checks and both must be reported.

### A5 — Falsification with teeth, and helper-first triage

Every counterexample search carries at least one **teeth test**: a nearby false statement on which
the same search must fail. Build the failing configuration **exactly** — the eigenvector, not a
sample near it. Measured: three runs in a row shipped a numeric channel that passed while a teeth
condition was structurally unable to bite (a predicate that skipped the very site it was asked
about; a sub-count relying on a random sample landing within `1e-9` of a maximum in dimension
three; a violating direction that was *sampled*). After constructing the configuration exactly, the
detection was `300/300`.

A failing check has four suspects and **mathematics is only one of them**. In one battery three FAILs
were all in the helpers: a "traceless Hermitian basis" listing only 1- and 2-body Pauli strings (a
basis for `n = 2` only — 36 of 63 dimensions at `n = 3`); a conditional expectation implemented as
`P X P` with `P = 1`, i.e. the identity map; a right-hand side fed raw vectors while the left-hand
side normalised internally. Print the dimension of every basis you build, the rank of every operator,
and the value on a case you already know — **then** classify: `mathematics` / `threshold` /
`polarity` / `helper`.

### A6 — The write-up states the real strength, and **no record is written for its own sake**

The write-up half, unchanged:

- `verified` is not `proved`. **Lean coverage as a fraction, WITH its member set and the files named.**
  If four of thirty-five claims are formalized and none of the headline theorems are, write that
  sentence. A count is a lossy summary of a set: two independent routes both returned `12` here while
  the sets differed by one element each way.
- The anchored criterion is copied from the frozen artefact, not paraphrased.
- Open problems and the gaps come **verbatim from the claims**, not rewritten in the author's voice.
- An unproved hypothesis is a **named conjecture**, never a hypothesis of a theorem, and the sentence
  *"nothing in this paper depends on it"* sits beside it.
- If a run is opened at all, the engine's own ordering is hard: `ar finish` → `ar anchor --met` →
  **`ar finish` again** → `ar render`. Getting it wrong writes `PARTIAL` over a `SOLVED` and does not
  self-correct.

The records half, **inverted from what this gate used to demand**:

- **Write no records.** No run-directory triple, no issue-ledger entry, no `OUTPUTS.md`, no
  retrospective, no receipt, no new `.md` record file. `records/` is one folder of `.md` and is
  updated only when its content actually changed. **The report is the reply.**
- The measured reason, from this corpus: **312 of 378 `retro/*.md` are still unfilled templates (82%)**
  while the workflow asserted that "a run that leaves no record has taught it nothing". A record that
  exists only to prove a tick ran is the noise this doctrine exists to prevent. Demanding one per run
  produced 312 pieces of noise and no learning.
- A defect found during work is **reported in the reply** and fixed if it is a product defect. It does
  not become an issue-ledger entry — that ledger's own measured state was 471 entries and a corpus
  that only looked like a learning system.

### A7 — Every product is rebuilt, and its three numbers are re-printed

```sh
sh scripts/product-census.sh <campaign-root>
```

Read-only. Prints per product: pages · LaTeX errors · undefined references · the PDF's `sha16` ·
`STALE?` (the `.tex` is newer than the `.pdf`, so the rendered numbers are not the source's). It also
prints the **product directories themselves**, one per line, so a classification has a member set.

- The three numbers are printed **beside the numbers taken at the start of the round.** A change must be
  this round's and must be explained. **The same numbers coming back is the acceptance test.**
- A product marked `STALE? = YES` is a product whose numbers mean nothing yet. Rebuild it before
  quoting any of them.
- A restructure is not finished until **every** product is rebuilt, not only the one that was edited.
  A generated inter-file artefact (`.aux` snapshot read by `xr` / `\externaldocument`) is a **forward
  dependency**: a blanket `*.aux` sweep destroys the cross-references while every individual compile
  still reports success, surfacing only as hundreds of `Reference ... undefined` at the reader. Regenerate
  through the generator's own entry point, never by hand.

### A8 — Grep the RENDERED artefact, not only the source

```sh
RESIDUAL=<file-of-phrases> sh scripts/product-census.sh <campaign-root>
```

Converts each product's PDF to text, collapses whitespace, and counts each phrase. The measurement that
forced this gate: a phrase deleted from the `.tex` **survived a line break** and remained visible to the
reader while the source grep returned `0`. Any wording-level edit — re-polarising an abstract, deleting
an apology, demoting a hypothesis — is verified **here**, on the rendered text, or it is not verified.

**A8 also owns the classification rule:** when a claim's content is a *set* (which claims are formalized,
which rows are kernel-checked, which members are in the family), print the **members**, not only the
count. Two routes agreeing on the number is not agreement.

## Instruments

```sh
sh    scripts/preflight.sh                     # A1; read-only apart from exports
python3 scripts/audit_corpus.py --ws "$WS"     # read-only corpus audit; see below
python3 scripts/audit_corpus.py --ws "$WS" --engine-root <dir> --strict
```

`audit_corpus.py` measures, and prints a command for each number:

| measurement | why it is the one that matters |
|---|---|
| terminal-state census by unique run id | a `SOLVED` count with no Lean evidence anywhere is the silent-degrade signature |
| close events whose `reason` is empty | the ledger records *that* a run closed, not why |
| `RECORD.md` claiming `SOLVED` while the reason cites `SKIP` | the exact false verdict this skill exists to catch |
| retrospective completeness (template marker still present) | the workflow's learning claim |
| runs whose `OUTPUTS.md` names no deliverable | instrument mistaken for result |
| claims whose measured scope is `finite` but whose prose reads theorem-level | the freeze hole: `comment`/`gaps` are outside the hashed projection, so a claim can be `verified` with a true `latex` and a false theorem in its `comment` **without moving a single hashed byte** |

## Reference material

- `references/defect-corpus.md` — the measured defects, each with **the false verdict it produced**.
  Read this before arguing that a guard is unnecessary; every guard here was paid for.
- `references/environment.md` — the four variables, why a non-interactive shell cannot see them, and
  the exact symptoms of each unset.
- `references/campaign-shape.md` — the orchestration shapes with their measured outcomes, and the
  stop-condition sentence a campaign must carry.

## Hard boundaries (inherited, do not re-derive)

- **Never ask the user anything during a run.** Record the assumption and continue.
- **Never edit the engine from a run** — not `scripts/arlib/**`, not a gate, not a channel, not
  `check_docs.py`, not the tests. Write the finding to the issue ledger instead. This overrides any
  general instruction to patch a skill in the same turn.
- **Never finish a round silently**: say in the reply what was done, what the re-printed numbers are,
  what was **not** done, and which products changed. Say it once, in the reply — **not** in a new
  record file. Writing a file whose only content is that round N happened is the noise the doctrine
  exists to prevent.
- **Never relax a criterion to make something pass.** Adjusting the criterion to pass is the single
  defect the whole freeze apparatus was built to make impossible.
- **Write every workflow document in English** (the one shared workspace is read by several agents
  and machines; a bilingual document is the one a later agent cannot grep, diff or summarise). Two
  exceptions only: non-English trigger aliases inside a `description:` frontmatter, and a quoted
  artefact, marked as a quotation.
