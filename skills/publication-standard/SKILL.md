---
name: publication-standard
description: >-
  A portable standing order for a campaign that must end in publishable products. Defines the
  declared standard, the output workspace, the admission rule, the ordered work table, the hard
  evidence rules, the liveness handshake and the decisions that belong to the author alone.
  Load it before work on a campaign, and re-read it whenever a task starts to look like a new
  research line. Triggers: publication standard, output shape, park don't delete, rebuild and
  reprint, beacon ALIVE, admission.
metadata:
  agent_created: true
  version: 2.0.0
---

# publication-standard — the campaign's output contract

This file carries **what a campaign owes its author**. It does not carry how the engine runs: read
`$ARL_WORKSPACE/WORKFLOW.md` for that. Where the two disagree about **outputs**, this file wins.
Replace every `<...>` placeholder with the campaign's own value before the first round.

## 0. The standard is the campaign's declared sentence

Quote the current author instruction verbatim in the campaign record; do not paraphrase it, widen
it, or argue with it:

> `<the author's current sentence, copied byte-for-byte>`

When the goal is a **conjunction** and one conjunct is a declared reading, name that clause in the
same sentence as the claim, keep the rest of the goal unweakened, and move on.

## 1. The workspace, and the only outputs

    note/       full-record notes: the mathematics, with its machine-check table
    lean/       the formalisation and the machine-check evidence bundle it cites
    papers/     journal-submittable documents, one directory per product, each with a builder
    records/    ONE folder, `.md` only: plans, decisions, positioning, corrections, indices

Support files that products cite by path and that must not move: `evidence/ literature/ tooling/
README.md`.

**Nothing else is an output.** Not a companion, a volume, a process record, a per-run or per-round
summary, or a second index. Off-goal but meaningful material goes to `../tbd/`, is never touched and
is never cited from a deliverable. Pure redundancy and regenerable build artifacts go to the platform
trash. **Never `rm`.**

## 2. What is publishable — measure the set, not the count

For each product print the current **pages / LaTeX errors / undefined references / PDF hash** and
classify it as one of:

| product | target | status |
|---|---|---|
| `<letter>` | `<venue and length>` | `<measured>` |
| `<main paper>` | `<venue and length>` | `<measured>` |
| `<supplement>` | `<what it supports>` | `<measured>` |
| `<other>` | `<why it is not a product>` | `<parked>` |

The publishable set is a **member set**, not a headline count. Merge overlapping papers, park what
is not a product, and state which gap remains large. A count that agrees with another count is not
agreement about the set.

## 3. The only work that moves a product

Work this table in order. Nothing on the list is negotiable, and **nothing off the list is work.**

| # | item | new mathematics |
|---|---|---|
| 1 | `<merge / restructure / submit the product that is closest to publishable>` | no |
| 2 | `<move the target product to its venue class, if that is what blocks it>` | no |
| 3 | `<raise formal coverage of the named claims, with the member set printed>` | computation |
| 4 | `<settle the one scientific sentence the target venue requires>` | physics / mathematics |

Name the gaps that **cannot be closed by compute** — a scope lock, an open conjecture, a physical
judgement — and do not spend a run on them.

## 4. The ten hard rules

1. **Record every round in the one shared record** at `$ARL_WORKSPACE/RESEARCH-RECORD.md` through
   `scripts/research_record.py`; verify the committed entry before returning. No private, per-round
   or parallel narrative Markdown.
2. **No new products, companions, volumes or research lines.** Before creating a thing, name which
   output it is; if the answer is "none", do not create it. Fold it into an existing product or
   park it in `../tbd/`.
3. **Never `rm`.** Deletions go to the platform trash. `../tbd/` is never touched and never cited.
4. **Every number is printed by a command at the moment it is written down.** A classification
   claim prints its **member set**, not only its size — two routes can return the same count while
   the sets differ by one element each way.
5. **Lean counters come from Lean's own diagnostics** (`declaration uses 'sorry'`) **plus a
   per-declaration `#print axioms` probe.** Never a token scan: `native_decide` introduces an axiom
   carrying no token to count, which is a false PASS in the dangerous direction.
6. **Grep the rendered artefact, not only the source.** A sentence deleted from the `.tex` can
   survive a line break and stay visible to the reader while the source grep returns zero.
7. **Every restructure ends by rebuilding every product and re-printing pages / LaTeX errors /
   undefined references**, with two passes per paper. The same numbers coming back is the acceptance
   test; a restructure that "looks right" and was not rebuilt has verified nothing.
8. **Never edit** frozen sources, a closed run's files, the claims registry, or the engine's
   internals. A required repair is a new round with its own record entry.
9. **Ask the author nothing.** A decision that is theirs is stated in the reply; then take the next
   unblocked item.
10. **Liveness first.** `python3 tooling/night15h.py status` → `ALIVE` / `YIELD` / `STALE-DEAD`.
    On `ALIVE`, write no file at all and stop. On `YIELD`/`STALE-DEAD`, take over, beat, and re-beat
    at least every 20 minutes.

## 5. What has no further meaning

Index tidying, re-pinning a hash, a page count whose product is parked, and more rows on an existing
census family. Not one of these moves a product. The only thing that moves a paper is §3.

## 6. What only the author decides — state it, do not decide it

1. The target venue and the one scientific sentence the venue requires.
2. Whether a supplement is a third product or is parked.
3. Whether the verification apparatus itself is written up as a methodology paper.

## 7. Campaign amendments

A later dated author instruction may relax placement, scope or format. Record it as a **campaign
amendment** with its date and exact words; never edit an earlier ruling silently.

- **A computation campaign's output set is wider than the four directories.** A run whose deliverable
  is a decided number also produces scripts and raw transcripts; those are output, not droppings. They
  live in one evidence directory, one script and one `.out.txt` per artefact, and are never edited
  after the fact. This does not license per-session notes, ledgers or retrospectives.
- **One shared record.** Every computation and its interpretation is recorded in the same
  `$ARL_WORKSPACE/RESEARCH-RECORD.md` as every other contribution.
- **Page and venue caps belong to the author.** A result whose placement is appropriate may be
  written into the product directly; whether the product carries a scope qualifier stays the author's
  decision to state, not the process's to take.
- **Widest-first still binds.** Relaxing placement does not relax the standing instruction: attack the
  widest version, descend only when the widest is refuted or unavailable and the conclusion does not
  use the missing strength, and name the clause given up in the same sentence.
- **The admission gate widens only by explicit author order.** "Does it move a declared product?"
  remains the first question; the admissible answers include a work-table row, an author-issued work
  order, and an item on the author's own computation-deficit list.
