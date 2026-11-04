---
name: lwp-research-unit
description: "Pointer to the LWP (lightweight research unit) expert package. Use when a research question has a criterion short enough to check by reading and you need the freeze-before-claim discipline without selecting the expert, or when you need the protocol text quickly. The canonical protocol lives in the expert package — load that instead of re-deriving it here. Triggers: 轻量科研单元, LWP, 冻结判据, 判据先于 claim, producer/attacker, 独立攻击者, 非咬合的兄弟, 假判决."
agent_created: true
version: 2.1.0
---

# lwp-research-unit — a pointer

**This file is deliberately short. It is not the protocol.** The protocol lives in the expert package,
so that the agents, the templates and the reference material stay in one place and an update reaches
every reader at once:

    ${WORKBUDDY_CONFIG_DIR:-$HOME/.workbuddy}/plugins/marketplaces/my-experts/plugins/lwp-research-unit/

Read there:

| what you need | file |
|---|---|
| the protocol itself (admission, record contract, disciplines, closing) | `skills/lwp-protocol/SKILL.md` |
| the shape and what it drops versus a heavy apparatus | `skills/lwp-protocol/references/process-spec.md` |
| four-way attribution + the catalogue of observed instrument errors | `skills/lwp-protocol/references/defect-taxonomy.md` |
| terminal states, how to write `PARTIAL`, defective-criterion handling | `skills/lwp-protocol/references/adjudication.md` |
| one complete worked run with all its numbers | `skills/lwp-protocol/references/worked-example.md` |
| templates: `Q.md` `R.md` `A.md` `STATE` `DISPATCH-BRIEF.md` | `skills/lwp-protocol/templates/` |
| roles: 判据主裁 / 结论产出人 / 独立攻击者 | `agents/lwp-research-unit-team-lead.md`, `agents/lwp-producer.md`, `agents/lwp-attacker.md` |

**To use it as a team**, select 轻量科研单元 in the expert centre rather than hand-rolling the two
roles here: the expert package carries the collaboration rules and the member prompts.

## The four things worth remembering without opening anything

1. **Order**: criterion → `sha256` → `STATE` → dispatch. A `STATE` written after the members start is
   not a freeze.
2. **No number in prose that a command did not print**, and every number in the result carries the
   command beside it.
3. **Validate any instrument that maximises over a continuous space against a case with a known exact
   answer** — a control that passes on a broken evaluation is the worst outcome available.
4. **`PARTIAL` is not a failure to hide**: name the item that was not discharged, and say what
   `SOLVED` would have required.

## Before you freeze a criterion — four pre-flight checks

Each of these was paid for by one 15-hour window, on two units that looked well-formed when they were
frozen. They are cheap here and expensive later.

1. **Grep for the question before writing it.** Search the project's own assessment files for the
   question's own vocabulary — **including text inside table rows**. A phrase sitting in a `| … |` cell
   is invisible to a pattern that expects a fixed run of characters on either side, and a question already
   closed in such a cell costs a whole unit and reads as new work. *(Cost: a unit re-asked a question an
   earlier audit had already answered `NOT-A-DEFECT`, and the lead's reconnaissance missed it inside a
   markdown table.)*
2. **Say whether each candidate constraint is internal or imported.** When the question is *"does `X`
   force `Y`?"*, the criterion must label every candidate *derivable from the project's own definitions*
   or *carried by a citation*, **and must fix which of the two counts as imposed — before any verdict.**
   Otherwise the producer and the attacker can both be right on the same text. *(Cost: the producer called
   one constraint an external import; the attacker read the same sentence as internal and argued the
   answer flipped to the larger result. The criterion, not the mathematics, was the gap.)*
3. **Make the closure claim falsifiable.** If the criterion asks for an enumeration to be exhaustive, it
   must say what would falsify that. Without it, a candidate is excluded by *redescription* rather than by
   failing the test, and the closure cannot fail.
4. **Require a control near the frontier, and require restatement to be marked.** A control trivially far
   from the bound proves nothing; and a criterion that never asks whether a step is **new** or a
   **restatement of a landed carrier** will report the latter as an increment. *(Cost: a whole-manifold
   result that was substantially a restatement of an existing kernel theorem, unpackaged, and only the
   attacker said so.)*

**And one that is not about the criterion at all: verify the artefact, not the report.** A member's
receipt can record an edit as applied when the file does not contain it; a pinned `sha256` can be
superseded by another writer mid-flight. Read the file, print the hash, run the count — the same
discipline the criterion demands of the members applies to the lead.
