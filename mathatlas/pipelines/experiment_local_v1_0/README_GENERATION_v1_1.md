# Modular local development generation v1.1

The current integration uses actual retrieval and local model requests, not a
prompt-only mock. It is DEVELOPMENT/DEVELOPMENT_SMOKE and LOCAL_DEV_NO_WEB;
it does not establish mathematical improvement, complete blinding or OS isolation.

## Modules

- `retrieval_engine_v1_0.py`: read-only source/index validation, optional source
  parity view, sparse/dense/hybrid retrieval, question-only routing, optional
  reranking. Encoder and model callbacks are injected; no identities or gold.
- `model_transport_v1_0.py`: one request, full visible answer, nullable observed
  metadata, explicit termination state, safe errors and exact request-body hash.
  Local routing/reranking explicitly request JSON. Hidden thinking is ignored.
- `run_generation_v1_1.py`: local-only generation controller, tier budgets shared
  by all arms, randomized frozen control plan, model digest checks, stage timing,
  atomic resumable records, completed-preparation reuse and terminal sealing.
- `generation_to_blind_v1_0.py`: verify the generation seal and exact task/answer
  projection locally before calling the existing default-deny blind packet builder.
  Exact-text authorization remains separate; this command never sends requests.
- `summarize_generation_v1_1.py`: read-only engineering summary, not a quality score.

## Reproduce the bounded smoke

From workspace root, use the existing bge runtime (not .venv_exp, which lacks ONNX).
The smoke input is an explicit question/tier-only projection of an old DEVELOPMENT
task. It is not a new hidden task and contains no gold. The taxonomy projection
uses mathematical parent descriptions/topics only.

```powershell
& 'D:/MA_RT/bge_m3_v1/.venv/Scripts/python.exe' -I -B 'work/nuu_mathatlas/pipelines/experiment_local_v1_0/run_generation_v1_1.py' --root 'work/nuu_mathatlas' --encoder-dir 'D:/MA_RT/bge_m3_v1/model_snapshot/onnx' --config 'work/nuu_mathatlas/benchmark_private/generation_smoke_v1_1/config.json' --tasks 'work/nuu_mathatlas/benchmark_private/generation_smoke_v1_1/tasks.jsonl' --taxonomy 'work/nuu_mathatlas/manifests/domain_taxonomy_seed_v0_1.json' --selection-view 'work/nuu_mathatlas/outputs/source_parity_view_v1_0.json' --output-dir 'work/nuu_mathatlas/benchmark_private/outputs_v2_0/g11s1'
```

Default: zero model calls and no output writes. Add `--run --max-new-samples 5`
only for a new bounded run. For complete/partial validation use
`--run --max-new-samples 0`. A complete frozen run with a positive bound also makes
zero new requests. Never modify code, inputs or config belonging to a live run.

The completed g11s1 run produced five length-truncated answers at a uniform 512
output tokens. DR-0141 therefore defines a separate bounded budget calibration:
replace config.json with config_2048.json and output g11s1 with g11s2. Only the D1
output budget changes to 2048, for all five arms; this is not candidate selection.

No API credentials are read by the local runner. The generic transport has an
API adapter with separate explicit authorization and lazy environment credentials,
but it is not wired into this generation lane or claimed end-to-end verified.

## Records and recovery

The output root is private. `control.json` stores model/task/arm identities and
random sample IDs; `answers.json` projects only sample_id/status/visible answer.
That surface is not itself a judge packet: the separate bridge checks the full
sealed run and creates a fresh public/private packet pair.

Checkpoints bind code, tasks, taxonomy, corpus/index, encoder assets/wrapper,
Python/library versions, model digests, prompts and budgets. Exact installed model
digests are checked before actual inference. Interrupted or service/protocol errors
remain infrastructure_pending; explicit resume is bounded by max_attempts_total.
Completed preparation is reused after generation failure. Mid-preparation failures
may repeat preparation; successful and failed component receipts remain local.

All partial checkpoints are validated before new calls. Nonempty unowned output
directories, missing control files, changed plans, unknown checkpoints and corrupt
seals are rejected. A stale lock is never stolen; verify its exact process first.
These are accidental-corruption protections, not hostile-local-user OS ACLs.

The historical query encoder is reused unchanged. Existing indices lack a reliable
independent encoder-asset binding, so legacy_encoder_index_binding_verified=false.
New asset hashes do not retroactively certify how old vectors were built.

## Timing and scope limits

Encoder session initialization occurs outside randomized request timing and has
a separate setup receipt. Model load durations are retained when the backend
reports them. Per-request timings include embedding, retrieval, routing, reranking,
generation and end-to-end; verification is null until actually performed.

On interrupted preparation, unobserved phase totals remain null; safe component
receipts retain known call time/request hash. Reused preparation contributes zero
new preparation cost, with the source attempt retained. This is not TTVC, an
exclusive-host latency benchmark, or proof of network isolation.

The integrated reranker uses a routed hybrid pool and one JSON parsing attempt;
the historical dense-top20 ablation uses its own frozen three-attempt policy.
Do not attribute the ablation's measured effect to this untested integrated pool.

The source view selects 467 cards/7741 chunks from 15 common source IDs. Full
2545-card resources remain untouched; statistics/ML/computation is still uncovered.
Scientific use next needs calibrated scoring, representative fresh problem
families, frozen selection/budgets and independent confirmatory experiments.
