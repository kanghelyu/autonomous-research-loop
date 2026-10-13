# RTX 3080 Ti skill maintenance — 2026-10-08

User-authorized instruction maintenance; version 4.8.0 → 4.9.0.
Starting HEAD: 4a77ec07f73db1e6282b2bfe543fc26cfa112267. Existing dirty work preserved.

Added useful GPU selection, measured end-to-end calibration, shared device/VRAM admission,
bounded batches, precision/overflow controls, CPU fallback and reproducible receipts.
Recorded detected 12,288 MiB RTX 3080 Ti and provisional headroom in LOCAL.md.
The existing command pool remains CPU/RAM-only; GPU leases are coordinator-managed.

Validation: quick_validate.py, check_docs.py, check_prompt_contract.py,
write_agents.py --check, check_shared.py and git diff --check all passed.
No scientific workload, GPU backend execution or speedup benchmark was run.
Live receivers must reread version 4.9.0 at a safe checkpoint; adoption is unverified.
Commit/publication: NOT_PUBLISHED. No research scheduler or engine change.

Owned file hashes (before → after):

- SKILL.md: 2f4a35e9b74df78571f32ae1f18b8373ce0b7cf9f2d7bc2c4d8fe3013efcbac7 → cb91bb23c1f99788b319b336d7777b02ff536307aa744371efaccd7fa5645684
- workflow/parallelism.md: e3fb3bd82febe4db6575e6310d5049e853f709cdcad7b595ce94f9ff6d45673e → 6d834eeb494622718ff812889accba5619d7e7dfb0122e5ab305d4f14dc43bcf
- references/gpu-compute.md: NEW → 1797b9690d810882023be29226ab8816b4ca9405d64e756d5853c1d2a288ea39
- LOCAL.md: dda08592e06c740b1066a07dfd179088f8f1ff96e1d4beca5178c6b90a7407f7 → 242a808525f2330dd2c51afe4ac23a9ac64e5c06d40b98b98df4ba341897c4e5
