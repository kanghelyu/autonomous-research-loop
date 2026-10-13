# Explicit eight-agent allocation — 2026-10-13

Version: 4.14.0 -> 4.14.1. Scope: user-requested allocation guidance for hosts permitting
eight-way concurrency. Existing dirty work and all scientific evidence were preserved.
No worker was launched, stopped or reassigned by this policy-maintenance task.

The earlier current plan explained five-agent capacity but left eight-way assignment
unspecified. New references/agent-allocation.md distinguishes aggregate and child caps,
provides root plus seven worker roles at an eight-agent aggregate cap, and splits the
exact-computation/formalisation role when eight child agents are available. Two separate
review functions and one manuscript/source worker remain explicit. Root retains the
shared integration lease; an exclusive manuscript-file lease may be transferred without
concurrent writing. Reduced four/five aggregate profiles and rolling reassignment are
stated. SKILL.md and workflow/parallelism.md route to this detail only when allocating
roles, keeping the main scheduling policy within its routine-read budget. The added child
can instead become a second mathematical reviewer when review
backlog is the bottleneck.

Ultimate Plan section 21.6.1 maps every slot to the actual MASA priorities: Q3 analytic
closure, exact feasibility/certificates, operational-class provenance, windowed Q6 noise,
mathematical review, physical/source review and affected paper delivery. The former
five-agent paragraph was replaced; all other current plan content, including changes by
other writers since the previous revision, was preserved. No criterion or scientific
acceptance changed. Section 21.6.2 retains current status/product guidance.

Validation uses check_docs.py, check_prompt_contract.py, check_shared.py,
write_agents.py --check and task-specific whitespace checks. No generated role body,
engine gate or verification channel changed. Capacity arithmetic is explicit: eight
aggregate agents = root + seven workers; eight children = root + eight workers, nine
overall. Role availability and host grants still require actual receipts; live loaded
context adoption remains PENDING_SAFE_CHECKPOINT.

NOT_PUBLISHED. No commit, remote push, schedule or scientific execution was requested
or performed. Owned before/after copies, diff and plan hashes are retained in the editing
chat's work/outputs directories.
