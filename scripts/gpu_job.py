#!/usr/bin/env python3
"""Run one admitted foreground command under a shared Linux GPU device lease.

Coordinates cooperating callers only; not a hard VRAM limit, a host CPU/RAM
scheduler or a scientific validator. Never installs, retries or launches research
unless explicitly invoked with a command. Retain lock files; unlinking defeats flock.
"""
from __future__ import annotations
import argparse
import datetime
import fcntl
import hashlib
import json
import math
import os
import re
from pathlib import Path
import signal
import subprocess
import sys
import time

from gpu_probe import inventory
from parallel_lean import active_group_members, kill_group

THREAD_VARS = ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
               'NUMEXPR_NUM_THREADS', 'BLIS_NUM_THREADS')


def interpreter_binding(program, env_path):
    """Classify how the launched program relates to the host's bound GPU interpreter.

    Advisory, and deliberately not a refusal: the helper cannot know whether an opaque
    command needs CUDA, and refusing a non-Python GPU caller would be a false verdict.
    A recorded ``DIFFERENT`` is the visible form of the failure this catches -- a task
    launched on the engine's interpreter (no backend) while the host has bound one that
    has it, which otherwise reports only as an unhelpful runtime import error.
    """
    if not env_path:
        return 'UNSET'
    if os.path.realpath(program) == os.path.realpath(env_path):
        return 'MATCH'
    return 'DIFFERENT' if os.path.basename(program).startswith('python') else 'NOT_AN_INTERPRETER'


def default_lease_dir():
    return Path(os.environ.get('XDG_CACHE_HOME', str(Path.home() / '.cache'))) / 'arl/gpu-leases'


def run(args):
    # A fresh evidence directory is required even for refusals; no old receipt is overwritten.
    args.out.mkdir(parents=True, exist_ok=False)
    report = {'schema': 1, 'time_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'task_id': args.task_id, 'device_uuid': args.device, 'command': args.command,
              'cwd': str(args.cwd.resolve()), 'requested_vram_gib': args.vram_gib,
              'headroom_gib': args.headroom_gib, 'threads': args.threads,
              'timeout_s': args.timeout, 'status': 'REFUSED', 'reason': '',
              'gpu_python_env': os.environ.get('AR_GPU_PYTHON'),
              'interpreter_binding': interpreter_binding(
                  args.command[0], os.environ.get('AR_GPU_PYTHON')),
              'scientific_acceptance': 'NOT_DECIDED', 'pid': None, 'returncode': None}
    log_limit = getattr(args, 'max_log_bytes', 5 * 1024 * 1024)
    if not isinstance(log_limit, int) or isinstance(log_limit, bool) or log_limit < 1:
        raise ValueError('positive integer max_log_bytes required')
    report['max_log_bytes'] = log_limit
    process = None
    lock = None
    acquired = False
    started = time.monotonic()
    try:
        args.lease_dir.mkdir(parents=True, exist_ok=True)
        lock_path = args.lease_dir / (hashlib.sha256(args.device.encode()).hexdigest() + '.lock')
        lock = lock_path.open('a+')
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            report['reason'] = 'device lease busy; choose another ready task'
            return 2
        acquired = True
        report['lease_path'] = str(lock_path.resolve())
        lock.seek(0); lock.truncate()
        lock.write(json.dumps({'pid': os.getpid(), 'task_id': args.task_id,
                               'start': report['time_utc'], 'out': str(args.out.resolve())}) + '\n')
        lock.flush()
        info = inventory(min(10, args.timeout))
        report['inventory'] = info
        device = next((d for d in info['devices'] if d['uuid'] == args.device), None)
        if device is None:
            report['reason'] = 'requested UUID absent or GPU inventory unavailable'
            return 2
        required_mib = (args.vram_gib + args.headroom_gib) * 1024
        if required_mib > device['free_mib']:
            report['reason'] = 'insufficient free VRAM for requested budget plus headroom'
            return 2
        env = os.environ.copy()
        env['CUDA_VISIBLE_DEVICES'] = args.device
        env.update({name: str(args.threads) for name in THREAD_VARS})
        with (args.out / 'command.log').open('xb') as stream:
            process = subprocess.Popen(args.command, cwd=args.cwd, env=env,
                                       stdout=stream, stderr=subprocess.STDOUT,
                                       start_new_session=True)
            report.update(status='RUNNING', pid=process.pid)
            # Linux start ticks bind the PID against later reuse, when readable.
            try:
                report['process_start_ticks'] = (Path('/proc') / str(process.pid) / 'stat').read_text().rsplit(') ', 1)[1].split()[19]
            except (OSError, IndexError):
                report['process_start_ticks'] = 'UNAVAILABLE'
            (args.out / 'receipt.json').write_text(json.dumps(report, indent=2) + '\n')
            deadline = time.monotonic() + args.timeout
            while True:
                if (args.out / 'command.log').stat().st_size > log_limit:
                    report.update(status='FAIL', reason='command output exceeded max_log_bytes')
                    break
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    report.update(status='TIMEOUT', reason='command exceeded task bound')
                    break
                try:
                    code = process.wait(timeout=min(remaining, 0.1))
                except subprocess.TimeoutExpired:
                    continue
                report.update(returncode=code, status='COMMAND_OK' if code == 0 else 'FAIL')
                if code:
                    report['reason'] = f'exit {code}'
                elif active_group_members(process):
                    report.update(status='FAIL', reason='foreground contract violated: live child group members')
                if (args.out / 'command.log').stat().st_size > log_limit:
                    report.update(status='FAIL', reason='command output exceeded max_log_bytes')
                break
            return 0 if report['status'] == 'COMMAND_OK' else 2
    except KeyboardInterrupt:
        report.update(status='CANCELLED', reason='user/host interrupted the invocation')
        return 130
    except Exception as exc:
        report.update(status='FAIL', reason=type(exc).__name__ + ': ' + str(exc))
        return 2
    finally:
        # Release the GPU lease only after owned process-group cleanup on every outcome.
        if process is not None:
            kill_group(process)
            report['returncode'] = process.returncode
        log = args.out / 'command.log'
        if log.is_file() and log.stat().st_size > log_limit:
            with log.open('r+b') as stream:
                stream.truncate(log_limit)
            report['log_truncated'] = True
        report['seconds'] = time.monotonic() - started
        report['lease_acquired'] = acquired
        report['lease_released'] = acquired
        try:
            (args.out / 'receipt.json').write_text(json.dumps(report, indent=2) + '\n')
        finally:
            if lock is not None:
                lock.close()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--device', required=True, help='full NVIDIA GPU UUID')
    ap.add_argument('--task-id', required=True)
    ap.add_argument('--vram-gib', required=True, type=float)
    ap.add_argument('--headroom-gib', type=float, default=2)
    ap.add_argument('--threads', type=int, default=1)
    ap.add_argument('--timeout', required=True, type=float)
    ap.add_argument('--max-log-bytes', type=int, default=5 * 1024 * 1024)
    ap.add_argument('--cwd', type=Path, default=Path.cwd())
    ap.add_argument('--out', type=Path, required=True, help='fresh invocation directory')
    ap.add_argument('--lease-dir', type=Path, default=default_lease_dir(),
                    help='same host-wide directory for every cooperating coordinator')
    ap.add_argument('command', nargs=argparse.REMAINDER)
    args = ap.parse_args(argv)
    if args.command[:1] == ['--']:
        args.command = args.command[1:]
    if not re.fullmatch('GPU-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}', args.device) or not args.task_id.strip() or not args.command:
        ap.error('full GPU UUID, task ID and command argv are required')
    for key in ('vram_gib', 'timeout'):
        value = getattr(args, key)
        if not math.isfinite(value) or value <= 0:
            ap.error(f'--{key.replace("_", "-")} must be positive and finite')
    if not math.isfinite(args.headroom_gib) or args.headroom_gib < 0 or args.threads < 1:
        ap.error('headroom must be nonnegative and finite; threads must be positive')
    if args.max_log_bytes < 1:
        ap.error('max-log-bytes must be positive')
    if not args.cwd.is_dir() or args.out.exists() or args.out.is_symlink():
        ap.error('cwd must exist and out must be new')
    # Convert SIGTERM into the same owned cleanup path as Ctrl-C.
    previous = signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        return run(args)
    finally:
        signal.signal(signal.SIGTERM, previous)


if __name__ == '__main__':
    raise SystemExit(main())
