# Retrospective: run 2027-10-02-masa-letter-quantifier

- run closed: see the close event in `runs/registry.jsonl` (this retrospective is written
  immediately before `close`)
- terminal state: SOLVED
- written by: verification-recorder (the orchestrator of the run)
- written: 2026-09-25
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, `review/*`, the deliverable

## 1. What the run established

On a sha256-pinned snapshot of the note's nine numbered sections, a declared-grammar sweep of
quantified sentences (29 found) classified 26 TESTED, 2 NARROWED, 1 UNTESTED against the note's
own rows, found both adjudicated controls and both at the record's verdicts, and returned the
named negative control TESTED.

**Would the claims answer the criterion as it was written before those claims existed?** On the
letter of the rule, yes: the criterion was written into `anchor.json` before the first claim was
registered, and C1-C4 check exactly what it names. But the retrospective has to say the harder
thing: the criterion embedded the counts (26/2/1), and those counts were obtained by a manual run
of the same sweep **earlier in the same session, before SCOPE**. The anchor's ordering guard stops
a criterion being fitted to *claims*; it can neither see nor stop prior manual reconnaissance. So
the ordering was honoured in form and partly hollowed in substance, and that is the most important
thing this retrospective can report. The counts themselves are not in doubt -- they are regenerated
by a script with recorded provenance and reproduce byte-identically -- but a reader should know the
criterion was not written answer-blind.

## 2. Where the workflow cost time

Durations from `progress.log` (elapsed minutes from launch at 21:50):

| span | cost | note |
|---|---|---|
| launch (21:50) -> first command (22:19) | **28.4 min idle** | the run was created and then sat; the orchestrator did not drive it until later. The single largest cost, and pure latency. |
| SCOPE | 0.27 min | anchor write, lit pass, G0 |
| LITERATURE | 0.69 min | reading the appendix rows to establish the negative finding at `body` |
| HYPOTHESIS | 0.34 min | four claims registered |
| EXECUTE | 0.21 min | one `ar exec` |
| VERIFY | 0.69 min | battery: 4 claims, 8 reruns + 4 probes + 4 counterexample runs |
| REVIEW | 0.42 min | adversarial pass + dispatch records |
| PAPER | 0.14 min | lit pass + G6 |

Two costs worth naming. First, the 28-minute idle gap: nothing about the run required it, and it is
invisible in every artifact except `progress.log`. Second, **the engine's phase machine timed about
four minutes, and the substantive work is not in it at all**: the grammar declaration, the sweep
script and the 29 adjudications were written before the first heartbeat. A reader who reads only
`progress.log` would conclude the run cost four minutes; it cost substantially more, and none of
that cost is measured by the instrument.

## 3. What the run got wrong

Each defect with the **false verdict** it would have produced.

1. **The criterion embedded counts obtained before SCOPE.** The ordering rule was honoured (no
   claim existed when the anchor was written) but the counts were already known from a manual run
   of the same script in the same session.
   *False verdict*: a reader would believe the criterion was fixed independently of the answer,
   when it was written with the numbers in hand -- making the discharge a confirmation of a
   pre-computed result rather than a test of one.
2. **The two mandatory controls lie outside the audited range** (ISSUE-1, layer `question`).
   *False verdict*: that the controls are entries drawn from the inventory, so finding them
   certifies the inventory. They are appendix entries; their agreement says nothing about whether
   the 29 inventory entries were adjudicated correctly.
3. **`hardcode_scan` passed vacuously on an integer-only artifact** (ISSUE-2, layer `engine`).
   *False verdict*: that `hardcode_scan PASS` evidences the numbers were computed, when the
   detector matched zero literals. (`probe_sensitivity` is what actually carried the weight.)
4. **The declared grammar excludes derived-object universals and the counts do not say so**
   (ISSUE-3, layer `workflow`).
   *False verdict*: that "29 found; 26 TESTED" is a statement about *all* universal-quantified
   sentences in the nine sections, when it is about quantifiers over six declared object kinds.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| criterion embedded pre-SCOPE counts | question | no (recorded here; needs a rule about recording reconnaissance) |
| controls outside the audited range | question | no (filed as ISSUE-1) |
| `hardcode_scan` vacuous on integer-only artifacts | engine | no (filed as ISSUE-2; this run may not land engine changes) |
| grammar excludes derived-object universals silently | workflow | no (filed as ISSUE-3) |
| 28-minute idle gap between launch and driving | workflow | no (orchestration latency, not a code defect) |
| phase machine does not time work done outside it | engine / ledger | no (named here for the weekly job) |

Default is *question*: four of six findings are a hard question or a recording gap, not a broken
workflow.

## 5. Would the amendment have been right *before* this run?

| amendment | right before this run? | why |
|---|---|---|
| state each control's location in the freeze | **yes** | a control should share a range with the deliverable it certifies; the mismatch was decidable at freeze time |
| count integer literals in `hardcode_scan` | **yes** | the defect is in the detector's regex, not in this run; it would have caught any integer-only artifact |
| report the excluded class's size on the counts line | **yes** | the grammar's limitation was declared up front; only its *visibility in the counts* was missing |
| record whether a criterion's numbers were known before SCOPE | **yes** | the reconnaissance predated the anchor; recording it would make the hollowing visible instead of leaving it for a retrospective |
| change the anchor ordering rule itself | **no** | the rule is right; it is the reconnaissance *around* it that needs recording, so this stays in the ledger |

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `runs/2027-10-02-masa-letter-quantifier/RECORD.md` | outcome, gates, discharge, summary | n/a |
| `runs/2027-10-02-masa-letter-quantifier/ISSUES.md` | 3 issues, each with a false verdict | n/a |
| `runs/2027-10-02-masa-letter-quantifier/OUTPUTS.md` | 8 outputs with sha256 | n/a |
| `retro/2027-10-02-masa-letter-quantifier.md` | this file, filled | n/a |

No engine, workflow or template file was changed: this run may not land them, and none of the
findings is a same-day fix.

## Deliberately not landed

| finding | why not |
|---|---|
| `hardcode_scan` integer detector | engine layer; belongs to the weekly job, and a detector change alters what every past battery's PASS meant |
| the freeze control/range mismatch | the freeze is the orchestrator's object; the run reports the tension and does not edit the freeze |
| the anchor ordering rule | the rule is correct; the remedy is a recording requirement, not a rule change |

## For the weekly job

Cluster these with other runs, by the layer that must land them:

- **ISSUE-2** (`engine`) with any run whose artifact is integer-only and whose `hardcode_scan`
  reported `{literals: 0}` -- the same vacuous PASS will appear, and the number of such runs is the
  size of the blind spot.
- **ISSUE-1** (`question`) with any other run whose freeze attaches a control to a deliverable
  drawn from a different range.
- **ISSUE-3** (`workflow`) with any declared-grammar census whose counts could be read as total.
- **new (`engine`/`ledger`)**: no artifact times the work done outside the phase machine; cluster
  with any run whose `progress.log` span is far shorter than its real cost.
