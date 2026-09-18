"""Run only the allowlisted synthetic tests; no model or external API requests."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "share_manifest.json").read_bytes())
for name in manifest["test_modules"]:
    relative = "pipelines/experiment_local_v1_0/" + name
    if relative not in manifest["files"] or Path(name).name != name:
        raise SystemExit("test module is outside the reviewed source set")
    print("TEST_MODULE " + name, flush=True)
    subprocess.run([sys.executable, "-I", "-B", str(ROOT / relative)], cwd=ROOT, check=True)
print("SHARED_SYNTHETIC_TESTS_PASS", flush=True)
