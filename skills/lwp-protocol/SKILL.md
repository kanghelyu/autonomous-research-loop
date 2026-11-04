---
name: lwp-protocol
description: "The lightweight-process (LWP) protocol for turning a research question into a verifiable verdict. Load when a question has a criterion short enough to be checked by reading and you need to freeze it before any claim exists, run a producer and an independent attacker as two separate instances, recompute the decisive numbers yourself, and close with one terminal state. Covers the Q.md / R.md / A.md / STATE record contract, the disciplines that each prevent a specific paid-for defect, the four-way attribution of defects, the terminal-state rules, and the instrument-validation checks. Triggers: 轻量科研单元, LWP, 冻结判据, 判据先于 claim, producer/attacker, 独立攻击者, 攻击空间, 非咬合的兄弟, 假判决, SOLVED/PARTIAL/EXHAUSTED, 合取判据整体清偿."
---

# LWP protocol — criterion first, adversary second, adjudication last

A stripped process for questions whose **criterion is short enough to check by reading**. It is not a
fork of a heavy multi-role apparatus: the heavy apparatus keeps running, and LWP takes only the questions
routed to it.

**Read `standing-order` first.** It carries the author's criterion verbatim, the four product directories,
the only work table that moves a paper, the hard rules this protocol inherits, the liveness handshake, and
the records root. Where this file and that one touch the same question, **that one wins.**

Templates for the four record files are in `templates/`. The full shape and the drop-list are in
`references/process-spec.md`; the defect taxonomy is in `references/defect-taxonomy.md`; the
terminal-state rules are in `references/adjudication.md`; a worked example is in
`references/worked-example.md`.

## 1. Admission

**First, and before the other three: does this question move a product?**

    papers/letter                               the PRL target
    papers/companion-a-selection-machinery      the main paper — it absorbs B
    papers/companion-b-negatives-boundaries     MUST MERGE INTO A
    papers/companion-c-verification-record      a supplement, not an article

If it belongs to none of them, and it is not one of the four rows of the work table (**★ merge B into A /
Letter → REVTeX 4-2 / raise Lean coverage of the hook's five claims / the Letter's one physical sentence**),
then **do not open the apparatus**. Say where the result should be folded in, or park it in `../tbd/`.
A result that belongs to no product is not a product — **one more census row on the existing family is the
measured example of a question that is cheap to answer and moves nothing.**

Then open the apparatus only when all three of these hold:

1. the question has a **criterion** — a short conjunction, discharged **only as a whole**;
2. the criterion can be **read and checked by a human in minutes**;
3. an **independent adversary** is worth more than more process.

Otherwise do the task directly. Ordinary coding, writing, or a lookup does not belong here.

**And liveness comes before all of it:** `python3 tooling/night15h.py status` → `ALIVE` means a session is
live, so **write no file** and stop; `YIELD` / `STALE-DEAD` means take over, and `beat` before freezing.

## 2. The record contract

    <campaign>/records/<slug>/          ← the campaign's ONLY records folder. `.md` only.
      Q.md      the question verbatim; the four substance sentences S1--S4 (non-triviality, depth,
                completeness, consequence) written BEFORE any claim; the criterion written BEFORE any
                claim; the reconnaissance sha256 and ≥1 checkable prediction whose answer is ABSENT
                from it; the criterion's own sha256; what would refute the criterion; the boundary;
                WHICH PRODUCT this run's result lands in
      R.md      the result: what is exhibited · the reached tier IN WORDS · the exact command that
                printed every number · the gaps verbatim · what was NOT established · the mandatory
                final line "what this taught the process"
      A.md      the attack: per-target verdicts · teeth with the non-firing sibling printed ·
                four-way attribution · for every defect the false verdict it would have produced ·
                the attacker's own instrument errors, reported not buried
      STATE     one line: QUESTION <id> | CRITERION-SHA <sha16> | PRODUCT <which of the four> |
                PRODUCER <name> | ATTACKER <name> | TERMINAL <>
      lead/     the LEAD's own slot, and the only other permitted content of a unit:
                ADJUDICATION.md  the lead's ruling — which conjuncts are discharged, which is not and
                                 why, every defect with its false verdict and its disposition, the
                                 criterion's own defects, and the lead's OWN instrument errors
                <lead instruments>.py + .out.txt   the lead's independent recomputation: its numbers
                                 must be its own, and each transcript must sit beside its script

**No fifth file, and no second records folder.** A unit that writes a per-round summary, a ledger entry, a
retrospective or a receipt has stopped being this protocol and become the noise it was designed to avoid.
The `lead/` slot is **not** that fifth file: it is the adjudicator's own evidence, and the SOP requires it
(*"写一份主理人裁决记录"*). It is named here explicitly because three consecutive units had to infer that it
was legal rather than being told.
The measured reason: **312 of 378 retrospectives in the corpus this counter-measure comes from were still
unfilled templates.**

Roles: **producer** owns the criterion's application and `R.md`; **attacker** owns `A.md` only and is
a *separate instance*; **the lead** freezes `Q.md` and its hashes, is the **only** writer of `STATE`,
adjudicates the terminal state, and is the **only** channel between members.

Order of operations is part of the protocol: **criterion → hash → `STATE` → dispatch**. A `STATE`
written after the members start is not a freeze.

## 3. Kept disciplines, each traced to a defect it prevents

| kept | the defect it prevents |
|---|---|
| the criterion is written before any claim, and its `sha256` is taken | "criterion fitted to the result" |
| the pre-criterion reconnaissance is hashed, and the criterion contains ≥1 prediction whose answer is **absent** from it | a property-only criterion is writable post-hoc, exactly as a count-embedding one was |
| no count embedded in the criterion | the same; counts are produced by the script, afterwards |
| **no number in prose that a command did not print** | the most-repeated defect there is — including the orchestrator's own offset error |
| `SKIP` is never a pass; the reached tier is named **in words** | silent degrade: every claim "verified" at a reduced scope with nothing red |
| producer ≠ attacker, as separate instances | self-review is not evidence |
| the attacker reports **its own** instrument errors | helper defects misattributed to mathematics |
| every defect carries the **false verdict** it would have produced | an observation is otherwise not a reason to change anything, and review effort is unbounded |
| teeth are constructed exactly, and the **non-firing sibling is printed** | a channel that passes while its teeth are structurally unable to bite |
| a conjunction criterion is discharged **only as a whole** | five verified claims, criterion `NOT` discharged |
| one terminal state, and `PARTIAL` is not a failure to hide | reporting a positive result as negative, or "ran to exhaustion" as "done" |
| the record exists — three files, no template | a run that leaves no record taught the process nothing |
| the four substance sentences `S1`–`S4` are in `Q.md` before any claim, and hashed with the criterion | answering a trivial, special-case or repackaged question at full cost — the battery says *is it true*, never *is it worth being true*. No amount of checking supplies this, so it is the one thing the process cannot recover if it is skipped |

**Add this one, which the spec learned the hard way:** *any instrument that maximises over a
continuous space must first reproduce at least one declared case whose exact answer is known.* A
control that passes on a broken evaluation is the worst outcome available.

## 4. The lead's own audit is not optional

The lead recomputes, in its own directory with its own instrument, at least the two numbers the
adjudication turns on. In practice this is where the errors are found: in the first full run of this
protocol, all four instrument errors were caught by a **reader doing arithmetic** — three of them by
the lead, one by the attacker — and none by the process. LWP has **no engine-enforced refusal**; say
so to the user.

When the lead's number contradicts a member's, send a specific correction (value, formula, what to
re-run, what to report) and require the member to re-run rather than argue. Do not quietly hold two
numbers.

## 5. Certificate before search

Ask *"is a search required here?"* before *"what is the value?"*. An exact certificate — one nonzero
commutator, an exhibited witness pair, a closed form, a membership statement — decides a verdict
without any optimisation, and it survives every later dispute about resolution. A search may appear
only as a **negative control**, with its completeness argument stated, and with the direction of its
bias named (a grid can only under-estimate a maximum, hence over-estimate a gap).

## 6. Closing

Write the terminal state into `STATE` as its only writer — including **which product** the result lands in,
or that it is parked in `../tbd/`. Recompute nothing you did not recompute yourself. Close the team
gracefully. **Write no record beyond the four files**: no retrospective, no ledger entry, no receipt. What
the run taught the process goes in the reply (and, as one line, at the end of `R.md`, where the template
already asks for it). If the run reveals a gap in **this** file, write the gap in the reply — do not
silently edit the process. Never `rm`; deletions go to `gio trash`.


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

5. **A UNIT MAY WRITE ONE ADDITIONAL ARTEFACT: THE CAMPAIGN COMPUTATION RECORD.** The four-file
   contract (`Q.md` `R.md` `A.md` `STATE`) is unchanged for the unit's own bundle; in addition, a unit
   whose result is a decided number appends ONE section to the campaign's rolling computation record
   and keeps its scripts and raw transcripts in the workspace `evidence/` directory. Still no
   per-round summaries, no ledgers, no retrospectives, no per-unit record folders.
