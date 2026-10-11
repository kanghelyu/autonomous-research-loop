# RTX 3080 Ti practical workflow improvement — 2026-10-08

User requested a stronger version of the previous GPU skill improvement.
Version 4.9.0 → 4.10.0. Existing dirty work preserved; no commit/publication.

Added scripts/gpu_probe.py: bounded NVIDIA inventory, explicit interpreter selection,
package inspection, optional synchronized tiny FP64 torch/cupy CUDA smoke test,
non-overwriting JSON receipts and explicit NOT_ESTABLISHED readiness without a smoke pass.
It neither reserves a device nor establishes workload correctness/speedup.
Added six independent boundary tests, including unavailable inventory, invalid VRAM,
timeout, refusal to overwrite receipts, insufficient smoke evidence and a real child
interpreter with site packages hidden. All six passed.

Expanded references/gpu-compute.md with ready-task dispositions, CPU/GPU/verification
pipeline, porting break-even calculation, adaptive batch memory sizing and environment
discovery. Added the GPU contract to the generated role source and regenerated eight roles.
Updated LOCAL.md with the observed absence of torch/cupy in /usr/bin/python3.

Checks passed: check_docs.py, check_prompt_contract.py, write_agents.py --check,
check_shared.py, quick_validate.py and git diff --check. Real inventory detects the
12,288 MiB RTX 3080 Ti; backend inspection finds neither supported package. The opt-in
smoke invocation correctly returns exit 2 and readiness NOT_ESTABLISHED in this environment.
No packages installed, scientific experiments run or acceleration claimed.
Existing receivers need safe-checkpoint reload of v4.10.0; adoption remains unverified.
