# Complete GPU skill integration — 2026-10-08

Updated the canonical autonomous-research-loop tree from v4.10.0 to v4.11.0.
The update connects planning, execution, evidence, dispatch, concurrency, launch prompts,
installation and all eight generated roles to the same GPU policy. Scientific gates,
claim criteria and historical research artifacts were not changed.

New practical behavior:
- GPU task briefs require a concrete full device UUID, logical lease ID, VRAM/headroom,
  backend, dtype and batch size; legacy CPU envelopes continue to work.
- Linux gpu_job.py runs admitted foreground argv under a shared cooperative device lock,
  refuses contention/insufficient VRAM, bounds commands, cleans its process group,
  preserves logs and records invocation receipts. External applications and hard VRAM
  enforcement remain outside this cooperative helper.
- gpu_probe.py distinguishes detection/package presence from tested CUDA operation,
  validates malformed child responses and preserves existing receipts.
- Installer runs hardware-free GPU helper tests; CUDA hardware/backends remain optional.
- Documentation includes concrete envelopes/commands, CPU/GPU/exact-validation overlap,
  adaptive batches, porting break-even, fallback and safe reload requirements.

Validation passed: 7 probe tests, 7 leased-command tests (including real SIGTERM cleanup),
CPU/GPU envelope positive and negative controls, documentation/prompt routing checks,
generated role comparison, skill metadata, attachment checks and whitespace checks.
Anchor, delegation, gate-guard and Lean-cache regression suites passed; two optional
historical-ledger checks were skipped because their fixtures are absent. The Lean-cache
suite uses stub compilers; this update claims no scientific kernel verification.
Installer syntax passed and its added test commands were run; full installation
acceptance was not rerun against the live research ledger.

A before/after replay demonstrates the previous dispatcher accepted incomplete GPU
resources; the new dispatcher refuses them. Actual hardware inspection detects the
12,288 MiB RTX 3080 Ti. A leased backend smoke invocation correctly returns exit 2:
/usr/bin/python3 has neither torch nor cupy, so CUDA readiness is NOT_ESTABLISHED.
The helper releases the lease and retains that failure. Other environments/backends
were not exhaustively searched. No CUDA kernel speedup, scientific experiment,
package installation, scheduler or campaign takeover was claimed or performed.

Current receivers must reload v4.11.0 at a safe checkpoint. Disk attachments resolve
the canonical tree; adoption by other running models remains unverified.
Publication: NOT_PUBLISHED; no commit/push or portable export requested.

Starting HEAD: 4a77ec07f73db1e6282b2bfe543fc26cfa112267 (existing dirty work preserved).

Owned current hashes:

- SKILL.md: 183527b01311da0e2117deb227fe77ffca64294e21cce32eb24f20415e46c696
- README.md: f1367d03ce24ea905332326585264c35d9495dd313b3bf0b34f2f0dccc669ea9
- WORKFLOW.md: d486c24d4a76f81aaea2334f1efa9730bf0c18d0b11be14de4a73b179216a54a
- RELEASING.md: 74b419f1ebd4bd043baaba563048141a98b1b70d88c9156c3af10f91480baca5
- references/gpu-compute.md: 3b7bd5fd25562ac2abf07cd82005aba47f3598e4b92abff9859ec4e42247eb6e
- references/research-planning.md: d0b5f383218bd2a0d0fd96cd6d849c4951bb554d667457333fffefb969d0e123
- references/autonomous-execution.md: 99e2efc93bb09f0a67bfba7ef67685bc371d5e0d02bd24479fd038f2d6e822ea
- references/evidence-rules.md: 5e0f52f45c6fd6bc396b008ab289a185ae64fb8a2cc8d7d268dea7c931fe4337
- references/dispatch.md: 976dc53585d533ffcb8837dfa47a5e4390587025f3fb01949a0f314717ce468c
- workflow/parallelism.md: 679ada49d5686bd282ce5387fee5217f9c8c494a742f847d4dfe0bc97a6e3585
- workflow/window.md: 3c943e5d00baec2bb340d65a57b0190dc20a6775d48fee3ef04d40ccd13f917f
- workflow/campaigns.md: db9cf94ef9ec13a9fb9948ed11fb1d4faa493105230dc81fc3afdda20b213225
- install/PROMPT.txt: ca2a7017b00f0be6ee360321f67abf2f28e6584f2ccebf6db54f1d42cc055592
- install/WINDOW-PROMPT.md: 85fb0107cfd36d3081045248cb63af54b532a4fd35826cacd62e2c404b5688c7
- install/START-HERE.md: 31cb03ad4bf4f542ca8c7587006268dc04973244ebcc1b7cfad4b3b1b1fe941e
- scripts/arlib/dispatch.py: 086787a274ec9bcda7316fe77dfd3c798f800647be2bd69ba6a0b70c03237717
- scripts/gpu_probe.py: a5af43c530affe76baf8bbba6eb2ddd0de4c012ef41689787eebe0923f747a7e
- scripts/check_prompt_contract.py: a6c44daf2c874dc814d69057ed7b0fb3330f22819a503ff2785423ae27cd170d
- scripts/write_agents.py: 4b92868ceb04194600478a1ad238b0b38fe14502e90230d158ec3c062def00e8
- agents/arl-writer.md: 95a76b96f8b4378a1499378b3cc37cfcae68433781396c5a52727d6941fd99c1
- agents/arl-formalizer.md: 880d39424dd9edaa4fc6d45327c3199184c21bb12737693d6b1f437ebe29d393
- agents/arl-scope-keeper.md: a52fdff9b74c526a46385229befc2920dd19394db2e25cbd30111f8042223ea9
- agents/arl-literature.md: d5701deac4f4236988be1b77fe260942ad0f0a2a094bde70a1db2e9f67202b4b
- agents/arl-scoper.md: 3828c75b7beddbde5916d3e37bf5ff1c6fa9a5d0086f5cc4e4bfefac85dc4db4
- agents/arl-artifact-builder.md: e94de5b477d1257af37246a8dad502b856ee4db6850763206d8b67a5fc6df66d
- agents/arl-hypothesist.md: ba89f18e0731d4d3fd125fc0a091b0615640bd57fd8d0633420af1cb9fd8ad64
- agents/arl-adversary.md: 1b57b1c71a2a44e63db9b09f3eba52a8c99cb40f7ca09994fbea4fc9e4288d56
- install/install-check.sh: ae0ba2f4bd02f6adc6c7c04e9318dd31c3bb68b2c139bfd0ebf184e3cf825770
- scripts/tests/test_gpu_probe.py: d852af80244ee6bc6e2dbb246010592c05d8bdd98e3c2cd875ea3fb13e419e05
- scripts/gpu_job.py: e50f6ff96fe1c2338a2fed94d0bf10f104e017eb3201bee8455069729f55e216
- scripts/tests/test_gpu_job.py: 2de5e27c8b6101c864795b1df6fc6bf24f2188c096b83a43fe40f12b3e55ce6e
