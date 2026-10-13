# Maintaining and releasing ARL

Instruction maintenance is authorized by the current user task. It does not authorize
scientific execution, a recurring job, public distribution, commit or push. Scope and
ownership follow SKILL.md and workflow/maintenance.md. Preserve unrelated dirty work.

## Classify and prepare the change

Generic corrections belong in their policy/code owner; scientific/project-specific
requirements belong in the campaign's sole plan or local records. Edit generated role
sources in scripts/write_agents.py and regenerate agents/*.md. Maintain English documents.
Keep before/after hashes, failure evidence and useful history. Do not rewrite frozen
scientific criteria to obtain a green result.

## Validate the affected contract

Run check_docs.py, check_prompt_contract.py and write_agents.py --check. Validate actual
attachments with check_shared.py; loaded-context adoption still needs receiver acknowledgment.
Run the tests affected by the change and preserve results. GPU policy/helper changes
also require test_gpu_probe.py and test_gpu_job.py; exercise CPU and GPU task-envelope
controls through check_prompt_contract.py. Runtime/binding changes also require test_task_guard.py. Hardware-free fixtures validate admission,
lease refusal and cleanup, not CUDA kernels or measured scientific speedup. A new guard needs a meaningful
negative control that demonstrates the previous failure and a valid positive control.
Use relevant historical cases when available; don't make unavailable history a reason to
omit a reproducible control. Fault injection/check_guards.py runs only in an isolated tree,
never in a live dirty checkout where restoration could overwrite another writer.

Engine criterion/phase/verification changes also require their corresponding scientific
regressions. Prompt wording alone does not require rebuilding all research or running a
SOLVED Lean fixture. A live campaign ledger finding is distinct from installation failure;
disclose each cause without closing an active campaign to make an installer green.

## Record the current local revision

Version metadata lives in SKILL.md. Record concrete changes, their purpose, tests and
limitations. A local validated revision is not automatically a remote publication. When
commit/push is authorized, review and stage only owned paths, inspect the full staged diff,
and use a body file for multiline descriptions. Respect vendor sharing boundaries.
If publishing is not authorized, record NOT_PUBLISHED and retain the local reviewed result.

## Attach and reload

Run install/attach.sh --check, refresh attachments when needed, then verify the canonical
path. Existing receivers must reread changed contracts/roles and acknowledge version/hash
at a safe checkpoint. Attachment is disk evidence, not model-obedience or execution evidence.
A standalone copied SKILL.md cannot resolve its relative policies and is incomplete.

## Optional portable bundle

Only when packaging is requested, use scripts/make-bundle.sh, optionally --zip.
Choose a fresh ARL_BUNDLE_OUT directory outside the engine tree. Existing directories and
archives are refused to preserve their evidence; choose a new path rather than deleting
history. The bundle is generated from the validated tree, excludes operational history and
LOCAL.md, and includes complete referenced policy/role resources and installation prompts.
Validate the generated manifest/install results within the receiving environment.
Building a local bundle does not authorize sending or publishing it.
