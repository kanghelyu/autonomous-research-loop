---
name: standing-order
description: >-
  The standing order a lightweight research unit runs under. Carries the campaign's declared
  standard, the admission gate that comes before the protocol's own three tests, the output
  workspace, the one-records-folder rule, the hard evidence rules the protocol inherits, the
  liveness handshake and the work that has no further meaning. Load it before freezing any
  criterion. Triggers: standing order, output shape, park don't delete, admission, records root,
  beacon ALIVE.
metadata:
  agent_created: true
  version: 2.0.0
---

# standing-order — what this unit must not drift from

The unit's own protocol is `lwp-protocol`. **This file says what the campaign owes its author**, and
it overrides the protocol wherever the two touch the same question. The campaign-level output contract
is `publication-standard`; on outputs, that file wins. Read this before freezing anything.

## 0. The standard, verbatim

Quote the campaign's current author instruction exactly; do not re-derive, widen, or argue with it:

> `<the author's current sentence, copied byte-for-byte>`

A goal is usually a **conjunction**: when one conjunct is a declared reading, name that clause in the
same sentence as the claim and keep the rest unweakened.

## 1. Admission — a fourth test, and it comes first

The protocol's own three tests (a criterion short enough to check by reading, a verdict another
reader can reproduce, an adversary worth more than more process) stay. **Before any of them, answer:
does this question move a declared product?**

Name the campaign's products and their current state in the plan; for example:

    papers/<letter>          the target letter
    papers/<main-paper>      the main paper; it may absorb a companion
    papers/<supplement>      a supplement, not an article on its own
    note/ lean/ evidence/    supporting outputs named by the plan

The only work that moves a product is the plan's current work table. **If the question is none of
those rows, do not open the apparatus.** Say so, fold the question into a product, or park it in
`../tbd/`. A result that belongs to no product is not a result; it is a row.

Also do not spend a run on gaps that **cannot** be closed by compute: a scope lock, an open
conjecture, or a physical judgement. Name each one in the reply.

## 2. The one scientific record

All units and agents append to `$ARL_WORKSPACE/RESEARCH-RECORD.md` under the current ARL
`workflow/ledgers.md` contract. Q, R, A and STATE become sections of the shared entry; do not create
separate Q.md, R.md, A.md, REPORT.md or a private Markdown. Code, raw outputs and machine-required
schemas remain artifacts with source pins. Existing historical unit files are preserved as evidence
and are not rewritten.

## 3. The hard rules the protocol inherits

1. **Every number is printed by a command at the moment it is written down.** No number in prose that
   a command did not print.
2. **A classification claim prints its member set**, not only its size — two independent routes can
   both return the same count while the sets differ by one element each way.
3. **Lean counters come from Lean's own diagnostics** plus a **per-declaration `#print axioms`
   probe** — never a token scan. A raw grep can report a number smaller than the truth, and
   `native_decide` introduces an axiom with no token to count (a false PASS in the dangerous
   direction).
4. **Grep the RENDERED artefact**, not only the source. A phrase deleted from the `.tex` can survive
   a line break and stay visible to the reader while the source grep returns zero.
5. `SKIP` is never a pass. `PARTIAL` is reported as `PARTIAL`; the only real failure is a `PARTIAL`
   reported as done.
6. **An unproved hypothesis is a named conjecture**, carried by no theorem, with the sentence that
   nothing depends on it.
7. **Never `rm`.** All deletions go to the platform trash. `../tbd/` is never touched or cited.
8. **Never edit** frozen sources, a closed run's files, the claims registry, or the engine's internals.
   A required repair is a new round with its own record entry.
9. **Never ask the author.** A decision that is theirs is stated in the reply; then take the next
   unblocked item.
10. **Liveness first:**

    ```sh
    cd <campaign> && python3 tooling/night15h.py status     # ALIVE / YIELD / STALE-DEAD
    ```

    On **`ALIVE`** a session is live — **write no file at all**, not even a memory line, and stop. On
    **`YIELD` / `STALE-DEAD`**, take over: beat, freeze, dispatch. The helper's "minutes to close"
    constant is informational and is **not** a stop condition.

## 4. What has no further meaning

Index tidying, re-pinning a hash, a page count whose product is parked, and more rows on an existing
census family. Not one of these moves a product.

## 5. What only the author decides — state it, do not decide it

1. The target venue and the one scientific sentence the venue requires.
2. Whether a supplement is a third product or is parked.
3. Whether the verification apparatus itself is written up as its own methodology paper.

## 6. Campaign amendments

A dated author instruction may widen or relax the rules above. Record it as an amendment with its
date and exact words; never edit an earlier ruling silently.

1. **A computation campaign's output set is wider than the named products.** A run whose deliverable
   is a decided number also produces scripts and raw transcripts, and those are output, not droppings:
   a printed number that cannot be traced to the exact command that printed it is not evidence. They
   live in one designated evidence directory, one script and one `.out.txt` per artefact, never edited
   after the fact. This does not license per-session notes, ledgers or retrospectives.
2. **One shared computation and scientific record.** Each computation and its interpretation is
   recorded in the same `$ARL_WORKSPACE/RESEARCH-RECORD.md` as every other contribution. No separate
   unit, campaign computation or retrospective Markdown is created.
3. **Page and venue caps belong to the author.** A result whose placement is appropriate may be
   written into a product directly; whether the product carries a scope qualifier stays the author's
   decision to state, not this process's to take.
4. **Widest-first still binds.** Relaxing placement does not relax the standing instruction: attack
   the widest version, descend only when the widest is refuted or unavailable AND the conclusion does
   not use the missing strength, and when you descend name the clause given up and print the forcing
   object in the same sentence.
5. **The admission gate widens only by explicit author order.** "Does it move a product?" stays the
   first question, but the admissible answers now include a work-table row, an author-issued work
   order, and an item on the author's own computation-deficit list (a quantity the campaign's own text
   calls decided-but-only-on-a-grid, or cited-not-proved). An author order to compute such an item is
   enough; "it is only a new row on an existing census" is not a refusal ground when the author has
   ordered the row.
