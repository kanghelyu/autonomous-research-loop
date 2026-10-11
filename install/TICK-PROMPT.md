# Optional campaign supervision prompt

Use only after the user authorizes supervision and its schedule. This file creates no job.
The current contract is `workflow/tick.md`; concurrency ownership is `workflow/parallelism.md`.

> For the explicitly authorized campaign `<CAMPAIGN_DIR>`, read the canonical SKILL.md,
> record its loaded revision, then read workflow/tick.md and follow that contract.
> Use scripts/tick.sh only as an advisory legacy-queue diagnostic, not a liveness oracle.
> Keep the pass within its user/host-defined bounds. Do not launch research, steal leases,
> refresh shared views or export a PDF without authorization for that operation.
> Write English reports under the assigned exclusive paths. Keep unchanged, nonactionable
> state quiet; notify only meaningful failure, completion or required user action.

Reuse the existing engine. Do not blindly git-pull a live dirty checkout. Configure a
schedule only when requested, using the actual host's supported mechanism and user bounds.
A configured destination alone does not authorize export; the script also requires
`PDF_EXPORT_AUTHORIZED=yes` reflecting current permission for the exact destination/source.
