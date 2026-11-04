# LWP DISPATCH BRIEF — `<slug>` (`<id>`)

Written by the lead **before either member was spawned**. Both members read this file; neither member
may edit it, `Q.md`, or the other member's file. Frozen criterion: `<Q.md path>` (`sha256` first 16 =
`<sha16>`, taken by the lead after the criterion was written). Frozen question: `<path>`.
Records root: `<campaign>/records/<slug>/` — the campaign's **only** records folder; no fifth file.

## 0. Standing order (read before anything else)

This run exists because it moves a product. Both members load the `standing-order` skill. The four rules
that bite hardest here:

- **Every number** is printed by a command at the moment it is written down; a classification claim prints
  its **member set**, not only its size.
- **Lean counters** come from Lean's own diagnostics plus a per-declaration `#print axioms` probe — never a
  token scan (`native_decide` carries an axiom with no token to count).
- A claim about the **finished document** is checked on the **rendered** artefact, not on the source.
- **Never `rm`** (deletions go to `gio trash`), **never edit** `note/*.tex`, `tooling/freeze/**`,
  `tooling/queue/**`, `claims.jsonl`, `ARL/scripts/arlib/**`, and **never ask the author**.

**This product:** `<which of the four, from Q.md §0>`.

## 1. Roles and the file contract

- `<producer-id>` — owns the criterion's application; writes `<R.md path>`; never edits `A.md`.
- `<attacker-id>` — owns `<A.md path>`; a separate instance; attacks the space with or without the
  producer's artifacts; may retract its own findings; never edits `R.md` or `Q.md`.
- The lead — froze `Q.md` + its hash, adjudicates `TERMINAL`, is the **only** writer of `STATE`, and is
  the **only** channel between members.

Working scripts: producer → `<producer-scripts>/`, attacker → `<attacker-scripts>/`, lead →
`<lead-dir>/`. Declared deviation from "three files and one line", because `R.md` must name the exact
command that printed every number.

Out of scope, do not touch: <frozen anchors, live runs, source documents>. Read-only is fine.
All deletions go to the trash, never `rm`.

## 1. The criterion, and what a discharge looks like

<Paste the five items and the mandatory controls from `Q.md` §2, and §4's refutation list. This section
must be self-contained: the members never see the lead's conversation.>

## 2. The declared setting

<Every convention the members must share: spaces, dimensions, trace conventions, parameterisations,
what "the same object" means, and which quantities are normalised how. State that any change must be
declared, and that a disagreement with the lead's pre-analysis is a finding.>

## 3. The declared objects (each family/instance written out in full)

<…>

## 4. Standard of evidence

<The kept disciplines from the protocol, plus: no number in prose that a command did not print; `SKIP`
is never a pass; every defect carries its false verdict; teeth must be constructed exactly and the
non-firing sibling printed; a conjunction criterion is discharged only as a whole; the record exists.>

**Add:** any instrument that maximises over a continuous space must first reproduce at least one
declared case whose exact answer is known.

## 5. Environment, verified by the lead

<Interpreter paths and package versions, verified by running an import — not assumed. Which runtime
must NOT be used. Where the numeric work must declare its resolution.>

## 6. Deliverables

<The two files, their required sections, and the mandatory final line in `R.md`. Both members: the
boundary — a verdict here is not a verdict about any adjacent question.>
