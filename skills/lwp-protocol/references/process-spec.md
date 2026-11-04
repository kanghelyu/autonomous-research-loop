# The LWP shape, and what it drops

## Shape

| | heavy (multi-role apparatus) | **LWP** |
|---|---|---|
| roles | 5 + lead | **2** — one `producer`, one `attacker`; the lead adjudicates |
| phases / gates | phases, gate evidence, engine prerequisites | **none**; a single `STATE` line |
| criterion | anchor file + freeze hash + scope enum | **`Q.md` + one `sha256`** (the hash is the freeze) |
| substance test `S1`–`S4` | in the anchor file, hashed with the freeze | **in `Q.md`**, written and hashed with the criterion — same four sentences, same ordering rule, same prohibition on writing them late |
| evidence | a many-channel battery per claim | **name the reached tier and the command that printed it** |
| literature | literature passes with levels, per phase | **the reconnaissance hash, with ≥1 prediction absent from it** |
| dispatch | dispatch record + role ledger | **the two names in `STATE`** |
| records | ledger cycle + outputs + retro template | **three files** + one mandatory line |
| per-question cost | 5 roles × N phases + engine artifacts | **1 producer turn + 1 attacker turn + 1 lead adjudication** |

## Per-question layout

    <campaign>/records/<slug>/
      Q.md  R.md  A.md  STATE
      <producer-scripts>/   <attacker-scripts>/   <lead>/

`records/` is the campaign's **only** records folder and it holds `.md` only — the four files go there,
one directory per question, never a second records folder.

Keeping the members' scripts on disk is a declared deviation from "three files and one line", and the
reason is concrete: `R.md` must name the exact command that printed every number, which requires the
command to still exist. The **record** remains the three files plus `STATE`; the scripts are the
reproducibility layer, not a fourth record.

## Admission, before the protocol's own three tests

| question | verdict |
|---|---|
| it moves `papers/letter`, `papers/companion-a-…`, `papers/companion-b-…` (→ merges into A) or `papers/companion-c-…` | **open the apparatus** |
| it is one of the four work-table rows (merge B into A / Letter → REVTeX / raise Lean coverage / the Letter's one physical sentence) | **open it** — except the last, which is the author's |
| it is one more census row on an existing family, or any other side result with no carrying gap | **do not open it.** Fold into A, into the Letter, or park in `../tbd/`, and say so |
| it would need the `d = 2` scope lock lifted, or `(RH)` proved | **do not open it.** `d ≥ 3` is a proved failure with an exact rational witness; `(RH)` is open mathematics and is already a **named conjecture** carried by no theorem |

## Dropped, and why dropping it is safe here

| dropped | why it is safe to drop on these questions |
|---|---|
| the multi-role split | the scope work *is* the producer's reading; splitting it adds a handoff, not a check |
| phase gates and engine gate prerequisites | the sha256-before-claim rule preserves the only thing the gates protected (no claim before a criterion). The gates additionally produced a real defect: a gate command that was **not** read-only and silently closed a passing gate |
| the many-channel evidence battery | the channel that carried the value was always nameable; the battery's own failures were mostly helper defects |
| a literature/dispatch record cycle | replaced by the reconnaissance hash, which is the part of those records that was ever checked |
| the ledger record/outputs/close cycle and the retro template | one directory with three files *is* the record; the template's measured failure rate was the large majority left empty |
| a frozen scope enum | the honest tier for some questions has no enum value; LWP lets it be said in words |

## What LWP gives up, said plainly

It has **no engine-enforced refusal**. In the heavy apparatus, "criterion met" is *checked by the
engine*; in LWP the discipline is *documented and audited by the attacker, and recomputed by the
lead*. That is a real reduction in enforcement, and it is exactly why LWP is only for criteria short
enough to check by reading. Users must be told this, not reassured about it.

## Roles, precisely

- **producer** — owns the criterion's application after the lead seeds it, produces `R.md`, never
  edits `A.md`.
- **attacker** — owns `A.md` only, is a separate instance, attacks the space with or without the
  producer's artifacts, may retract its own findings (that is a feature).
- **lead** — freezes `Q.md` and its hashes, adjudicates the terminal state, is the **only** writer of
  `STATE`, and is the **only** channel between members; members never talk directly.

## Routing rule

Check that the question has not already been run before freezing it. A question may legitimately be
re-run **when its residue is named** (what the earlier run left undecided, and why that is now
answerable). "It is still on the shelf" is not a reason.

**And check that it moves a product.** The product test is not a routing preference, it is the admission
gate: if the result belongs to no product, the honest action is to **not open the apparatus**, say where it
should be folded in, and take the next unblocked item. A run that answers a question nobody's paper asks is
the exact shape of the measured failure — *every gate green, 341 machine-checked rows, no paper.*
