#!/usr/bin/env python3
"""Bounded GPU inventory / opt-in CUDA smoke test; never installs or schedules work."""
from __future__ import annotations
import argparse
import csv
import datetime
import json
import math
import os
from pathlib import Path
import subprocess
import sys

FIELDS = ['uuid', 'name', 'memory.total', 'memory.free', 'driver_version']

#: The backend lives in one interpreter on a host, and it is usually not the interpreter that
#: happens to run this helper: measured 2026-10-08 on the author's host, `/usr/bin/python3`
#: (`AR_PYTHON`, the engine's symbolic/numeric interpreter) has no torch, while a campaign
#: virtualenv has torch with a working CUDA 13.0 runtime. Retyping that path on every dispatch
#: is how a worker silently reports NOT_ESTABLISHED on a host that can run CUDA work, so the
#: host may bind it once through `AR_GPU_PYTHON`. Resolution order is flag, environment,
#: this process's own interpreter, and the receipt always names which one was used.
GPU_PYTHON_ENV = 'AR_GPU_PYTHON'


def resolve_python(explicit=None):
    """Return ``(path, source)`` for the interpreter to probe. Never invents a path."""
    if explicit:
        return explicit, 'flag'
    env = os.environ.get(GPU_PYTHON_ENV)
    if env:
        return env, GPU_PYTHON_ENV
    return sys.executable, 'sys.executable'


def inventory(timeout=10):
    try:
        p = subprocess.run(['nvidia-smi', '--query-gpu=' + ','.join(FIELDS),
                            '--format=csv,noheader,nounits'], capture_output=True,
                           text=True, timeout=timeout, check=True)
        devices = []
        for row in csv.reader(p.stdout.splitlines()):
            if len(row) != len(FIELDS):
                raise ValueError('unexpected nvidia-smi row')
            v = [x.strip() for x in row]
            total, free = int(v[2]), int(v[3])
            if not 0 <= free <= total or total <= 0:
                raise ValueError('invalid VRAM inventory')
            devices.append(dict(uuid=v[0], name=v[1], total_mib=total,
                                free_mib=free, driver=v[4]))
        return {'status': 'DETECTED' if devices else 'NO_DEVICE', 'devices': devices}
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return {'status': 'UNAVAILABLE', 'devices': [], 'reason': str(exc)}


# Executed in the explicitly selected interpreter, not this process. Imports and
# context allocation have a timeout; stdout is a machine-readable final record.
PROBE = r'''
import importlib.util, json, sys
backend, smoke = sys.argv[1], sys.argv[2] == 'yes'
names = ['torch', 'cupy'] if backend == 'auto' else [backend]
results = []
for name in names:
    r = {'backend': name, 'status': 'NOT_INSTALLED'}
    try:
        if importlib.util.find_spec(name) is not None:
            r['status'] = 'INSTALLED_UNTESTED'
            if smoke:
                if name == 'torch':
                    import torch
                    r.update(version=torch.__version__, runtime=torch.version.cuda)
                    if not torch.cuda.is_available():
                        raise RuntimeError('CUDA unavailable in this interpreter')
                    device = torch.cuda.current_device()
                    r.update(device_index=device, name=torch.cuda.get_device_name(device),
                             capability=list(torch.cuda.get_device_capability(device)))
                    x = torch.arange(16, dtype=torch.float64, device='cuda')
                    actual = float((x * x).sum().item())
                    torch.cuda.synchronize(device)
                else:
                    import cupy as cp
                    device = cp.cuda.runtime.getDevice()
                    props = cp.cuda.runtime.getDeviceProperties(device)
                    name_bytes = props['name']
                    r.update(version=cp.__version__, runtime=cp.cuda.runtime.runtimeGetVersion(),
                             device_index=device,
                             name=name_bytes.decode() if isinstance(name_bytes, bytes) else str(name_bytes),
                             capability=[props['major'], props['minor']])
                    x = cp.arange(16, dtype=cp.float64)
                    actual = float((x * x).sum().get())
                    cp.cuda.get_current_stream().synchronize()
                if actual != 1240.0:
                    raise RuntimeError('smoke result mismatch: ' + str(actual))
                r.update(status='CUDA_SMOKE_OK', dtype='float64', actual=actual,
                         expected=1240.0)
    except Exception as exc:
        r.update(status='FAILED', reason=type(exc).__name__ + ': ' + str(exc))
    results.append(r)
print(json.dumps({'results': results}))
'''


def probe(python, backend='auto', smoke=False, timeout=30):
    env = os.environ.copy()
    for name in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
                 'NUMEXPR_NUM_THREADS', 'BLIS_NUM_THREADS'):
        env[name] = '1'
    try:
        p = subprocess.run([python, '-c', PROBE, backend, 'yes' if smoke else 'no'],
                           capture_output=True, text=True, timeout=timeout, env=env, check=True)
        result = json.loads(p.stdout.strip().splitlines()[-1])
        if (not isinstance(result, dict) or not isinstance(result.get('results'), list)
                or any(not isinstance(r, dict) or r.get('backend') not in ('torch', 'cupy')
                       or r.get('status') not in ('NOT_INSTALLED', 'INSTALLED_UNTESTED',
                                                  'CUDA_SMOKE_OK', 'FAILED')
                       for r in result['results'])):
            raise ValueError('invalid backend response')
        return result
    except (OSError, ValueError, IndexError, subprocess.SubprocessError) as exc:
        return {'results': [], 'status': 'PROBE_FAILED', 'reason': str(exc)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--python', default=None,
                    help='target interpreter path (default: $' + GPU_PYTHON_ENV + ', then this interpreter)')
    ap.add_argument('--backend', choices=['auto', 'torch', 'cupy'], default='auto')
    ap.add_argument('--smoke', action='store_true', help='allocate a tiny CUDA tensor and synchronize')
    ap.add_argument('--timeout', type=float, default=30, help='per-subprocess timeout in seconds')
    ap.add_argument('--out', type=Path, help='new receipt file; existing files are refused')
    args = ap.parse_args(argv)
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        ap.error('--timeout must be positive and finite')
    if args.out and args.out.exists():
        ap.error('--out must be a new path')
    python, source = resolve_python(args.python)
    report = {'schema': 1, 'time_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'python': python, 'interpreter_source': source,
              GPU_PYTHON_ENV: os.environ.get(GPU_PYTHON_ENV),
              'AR_PYTHON': os.environ.get('AR_PYTHON'),
              'cuda_visible_devices': os.environ.get('CUDA_VISIBLE_DEVICES'),
              'smoke_requested': args.smoke,
              'inventory': inventory(min(10, args.timeout)),
              'backend': probe(python, args.backend, args.smoke, args.timeout),
              'reservation': 'NONE', 'scientific_acceptance': 'NOT_DECIDED',
              'speedup': 'NOT_MEASURED'}
    report['readiness'] = ('BACKEND_SMOKE_OK' if any(
        r.get('status') == 'CUDA_SMOKE_OK' for r in report['backend']['results'])
        else 'NOT_ESTABLISHED')
    text = json.dumps(report, indent=2)
    if args.out:
        with args.out.open('x') as f:
            f.write(text + '\n')
    print(text)
    # Inventory/package presence is deliberately insufficient for readiness.
    if args.smoke:
        return 0 if any(r.get('status') == 'CUDA_SMOKE_OK'
                        for r in report['backend']['results']) else 2
    return 0 if report['inventory']['status'] == 'DETECTED' and 'status' not in report['backend'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
