# Maintenance: 2026-10-08 runtime v4.13 (host GPU interpreter binding)

- Recorded UTC: 2026-10-08T15:45:00+00:00
- Starting HEAD: `4a77ec07f73d`; dirty shared tree (v4.11 and v4.12 uncommitted, plus the
  helper scripts those rounds added and never staged).
- Runs in flight: none in this workspace -- no `runs/*/progress.log` was written after
  18:00 local. The ledger's 8 open runs are not live lanes here.
- Mode: user-authorized bounded instruction/runtime repair; no research execution.
- Live campaign: protected; no plan, beacon, evidence, manuscript or owner edited or taken over.
- Publication: NOT_PUBLISHED.

## Health check

| check | result |
|---|---|
| `ledger.py check` | OK -- 429 run(s), 8 open, 542 issue(s), all records complete |
| `check_shared.py` | OK -- every entry points at the one workspace (7 entries) |
| `check_docs.py` | OK -- 11 channels, 8 gates, all subcommands, run layout, MathAtlas bridge, pointer, ledger contract; budgets 66/75 and 64/80 |
| `check_guards.py` (isolated fixture; every guard fired) | OK -- 19 guards fired, tree restored after each |
| `check_prompt_contract.py` | OK -- policy routes, generated roles, delegation probes |
| `write_agents.py --check` | OK -- 8 agent definitions match the generator |
| test suites (4 regressions) | anchor / delegation-gate / gate-guard / lean-path all pass; one optional historical-ledger probe SKIP; lean-path uses fixture compilers |
| test suites (3 runtime/GPU) | task-guard 15, gpu-probe 8, gpu-job 9 -- all pass |
| fixtures (`exhausted`, `fabrication`) | both terminal `EXHAUSTED`; the fabricated candidate table is refused by the anti-fabrication channels |
| fixture `solved` | not run -- this change does not touch the Lean path, gates, terminal logic or the anchor |
| `install/attach.sh --check`, `sh -n install/install-check.sh` | OK / syntax clean |

## Material read

The published state of the GPU surface (`references/gpu-compute.md`, `workflow/parallelism.md`,
`scripts/gpu_probe.py`, `scripts/gpu_job.py`), the v4.11 and v4.12 maintenance notes, the
CHANGELOG, and this host's own profile (LOCAL.md). The finding below is one this machine
demonstrates immediately and the documents did not cover.

## Clusters

| cluster | runs citing it | layer | bar met? | action |
|---|---|---|---|---|
| The backend interpreter is retyped per dispatch, and the default is the engine's non-CUDA interpreter | user authorization for GPU use on this host; one measured before/after control (below) | engine helpers (`gpu_probe.py`, `gpu_job.py`) + `references/gpu-compute.md`, `workflow/parallelism.md` | user authorized; a false verdict is demonstrated, not assumed | landed |
| Host values for the GPU interpreter and the measured batched-solver workspace are absent from LOCAL.md | LOCAL.md's own contract ("machine observations belong here") | machine profile | as above | landed |

## Landed

| file | what changed | false verdict the old behaviour would have produced |
|---|---|---|
| `scripts/gpu_probe.py` | The target interpreter resolves as `--python`, then `AR_GPU_PYTHON`, then this helper's own interpreter; the receipt records `interpreter_source`, `AR_GPU_PYTHON` and `AR_PYTHON`. Unset environment behaves exactly as before. | Measured control: with no binding and no flag, the probe ran `/usr/bin/python3` (the engine's symbolic interpreter, no torch) and reported `NOT_ESTABLISHED` / `NOT_INSTALLED`, exit 2 -- on a host whose campaign virtualenv answers `CUDA_SMOKE_OK` on the same device. That is the false verdict "this host cannot run CUDA work". |
| `scripts/gpu_job.py` | Each invocation records `gpu_python_env` and an advisory `interpreter_binding` (`MATCH` / `DIFFERENT` / `NOT_AN_INTERPRETER` / `UNSET`) for the launched program. Never a refusal. | A task launched on the engine interpreter while the host has bound a provisioned one failed only as an unhelpful import error, with nothing in the receipt saying which interpreter was used. |
| `references/gpu-compute.md` | The readiness section documents the resolution order and `interpreter_source`; the RTX 3080 Ti paragraph carries the measured per-element solver workspace. | An author sizing a batch from input arrays alone would size it from the wrong quantity and read the resulting OOM as "the card is too small". |
| `workflow/parallelism.md` | The shared admission table's GPU row now names the bound backend interpreter. | The joint allocation table described device UUID, lease, backend, dtype, batch and VRAM -- everything except which interpreter can import the backend. |
| `scripts/tests/test_gpu_probe.py`, `scripts/tests/test_gpu_job.py` | Resolution precedence, the receipt's `interpreter_source`, and the four binding verdicts. | The binding was untested, so a later edit could have silently reverted the default to `sys.executable`. |
| `LOCAL.md` (gitignored) | The measured interpreter path, versions, UUID, capability, smoke receipt, and the measured batched-FP64 eigensolver workspace. | The machine file still said, from v4.10.0, that no backend was found and none could be established -- true of `/usr/bin/python3` and false of the host. |
| `SKILL.md` | `version: 4.12.0` -> `4.13.0`. | -- |

## New guard demonstration

**No new guard was landed, deliberately.** The interpreter binding is recorded and not
enforced: the helper cannot know whether an opaque argv needs CUDA, and a refusal would
reject legitimate non-Python GPU callers -- a false refusal is worse than a recorded
mismatch. The fault is instead demonstrated end to end, under the real device lease:

```
before: env -u AR_GPU_PYTHON  gpu_job.py ... gpu_probe.py --backend torch --smoke
        -> interpreter_source=sys.executable  python=/usr/bin/python3
        -> readiness=NOT_ESTABLISHED  backend=[{'backend':'torch','status':'NOT_INSTALLED'}]  exit 2
after:  AR_GPU_PYTHON=<venv>/bin/python  gpu_job.py ... gpu_probe.py --backend torch --smoke
        -> interpreter_source=AR_GPU_PYTHON
        -> readiness=BACKEND_SMOKE_OK  torch 2.14.1+cu130, runtime 13.0,
           NVIDIA GeForce RTX 3080 Ti, capability [8, 6], float64 1240.0 == expected  exit 0
```

Both receipts acquired and released the lease (`lease_acquired`/`lease_released` true) and
the second records `interpreter_binding: DIFFERENT` for its own child -- correct and harmless,
since the child is the probe helper on the engine interpreter while the *probe target* is the
bound one. That row is exactly why the field is advisory.

## Rejected, and why

- **Refusing a mismatched interpreter.** Would fire on every legitimate wrapper, `env`, or
  non-Python GPU caller. Recorded instead; the enforceable refusal already exists where it can
  be decided (the probe's exit 2 when no backend answers).
- **A `resources.gpu.interpreter` field in the dispatch envelope.** The dispatcher would have
  to carry a field it cannot verify, and `AR_GPU_PYTHON` already binds it host-wide. Revisit
  only if a campaign needs two provisioned interpreters at once.
- **Searching for CUDA interpreters automatically.** Guessing an interpreter is how a helper
  picks a stale venv. One explicit host binding, recorded.
- **A measured CPU/GPU speedup for a scientific workload.** Out of scope for instruction/
  runtime maintenance, and the numbers would belong to a run, not to the skill.

## Deferred

| issue | why | what would unblock it |
|---|---|---|
| Batched-solver workspace is not consulted at admission | `gpu_job.py` checks free VRAM against the declared `--vram-gib`/headroom, not against a per-element workspace the caller knows better than the helper | a campaign that hits the limit twice, with the per-element cost recorded in its envelope |
| Live adoption by the running lanes | adoption is a safe-checkpoint reread by each owner; this maintenance sends no message to another chat | the owner's own reread and acknowledgment |

## Publication state

NOT_AUTHORIZED / NOT_PUBLISHED. The working tree is dirty with v4.11, v4.12 and this round;
nothing was staged, committed or pushed, and no unrelated dirty work was touched.

- version: 4.13.0
- Report: /home/andy-lyu/Documents/Codex/2026-10-08/c/outputs/arl-runtime-update-v4.13.md
- Validation with hashes and command output: /home/andy-lyu/Documents/Codex/2026-10-08/c/outputs/arl-v4.13-validation.json
- Raw GPU receipts: /home/andy-lyu/Documents/Codex/2026-10-08/c/work/arl-v413-calibration/
