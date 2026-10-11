#!/usr/bin/env python3
"""Run already-ready local Lean/Python/other commands in one rolling resource pool.

This does not spawn model agents, decide mathematical readiness, or certify claims.
The receiving research coordinator supplies independent ready commands, actual resource
estimates and its allocation after external jobs/LSP. Process success is invocation
evidence only. Source pins are checked immediately before admission. All command
arguments are passed directly, without a shell. Native-library limits precede imports.
Commands must remain foreground: finish all child work before leader exit, and
never detach children or start separate child sessions. Cleanup is restricted to
the owned invocation process group; independently detached groups are unsupported.
Live group children after leader exit fail the foreground contract. All terminal
outcomes clean the owned group before releasing its resource reservation.
"""
from __future__ import annotations

import argparse
import concurrent.futures as futures
import datetime
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import subprocess
import threading
import time

from parallel_lean import cgroups, eligible_cpus, memory_available, kill_group, active_group_members, GIB

THREAD_VARS = ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
               'NUMEXPR_NUM_THREADS', 'BLIS_NUM_THREADS')


def positive(value, label):
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) or value <= 0:
        raise ValueError(f'{label} must be a positive finite number')
    return value


def load_jobs(path):
    document = json.loads(path.read_text())
    jobs = document['jobs']
    if not isinstance(jobs, list) or not jobs:
        raise ValueError('jobs must be a nonempty list')
    seen = set()
    for job in jobs:
        ident = job['id']
        if not isinstance(ident, str) or not ident or ident in seen:
            raise ValueError('job IDs must be unique nonempty strings')
        seen.add(ident)
        command = job['command']
        if not isinstance(command, list) or not command or not all(isinstance(a, str) and a for a in command):
            raise ValueError(f'{ident}: command must be a nonempty argv list')
        threads = positive(job.get('threads', 1), f'{ident}.threads')
        if not isinstance(threads, int):
            raise ValueError(f'{ident}: threads must be an integer')
        job['threads'] = threads
        job['memory_gb'] = positive(job['memory_gb'], f'{ident}.memory_gb')
        job['timeout'] = positive(job.get('timeout', 600), f'{ident}.timeout')
        limit = positive(job.setdefault('max_log_bytes', 5 * 1024 * 1024), f'{ident}.max_log_bytes')
        if not isinstance(limit, int):
            raise ValueError(f'{ident}: max_log_bytes must be an integer')
        cwd = Path(job.get('cwd', path.parent)).expanduser()
        job['cwd'] = str((path.parent / cwd).resolve() if not cwd.is_absolute() else cwd.resolve())
        if not Path(job['cwd']).is_dir():
            raise ValueError(f'{ident}: cwd does not exist')
        for pin in job.get('inputs', []):
            pin['path'] = str((Path(job['cwd']) / pin['path']).resolve())
            if (not isinstance(pin['sha256'], str) or len(pin['sha256']) != 64 or
                    any(c not in '0123456789abcdefABCDEF' for c in pin['sha256'])):
                raise ValueError(f'{ident}: invalid input SHA256')
            pin['sha256'] = pin['sha256'].lower()
    return jobs


def invoke(index, job, logs, stop, record):
    started = time.monotonic()
    result = {'index': index, 'id': job['id'], 'kind': job.get('kind', 'command'),
              'status': 'FAIL', 'returncode': None, 'reason': '', 'seconds': 0,
              'log': str(logs / f'{index + 1:05d}.log')}
    process = None
    try:
        env = os.environ.copy()
        env.update({str(k): str(v) for k, v in job.get('env', {}).items()})
        # Set these after inherited/per-job env, before any child imports.
        env.update({key: str(job['threads']) for key in THREAD_VARS})
        with Path(result['log']).open('xb') as stream:
            process = subprocess.Popen(job['command'], cwd=job['cwd'], env=env,
                stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
            result['pid'] = process.pid
            try:
                result['process_start_ticks'] = (Path('/proc') / str(process.pid) / 'stat').read_text().rsplit(') ', 1)[1].split()[19]
            except (OSError, IndexError):
                result['process_start_ticks'] = 'UNAVAILABLE'
            record('STARTED', job['id'], pid=process.pid, start_ticks=result['process_start_ticks'], threads=job['threads'], memory_gb=job['memory_gb'])
            deadline = time.monotonic() + job['timeout']
            while True:
                limit = job.get('max_log_bytes', 5 * 1024 * 1024)
                if limit is not None and Path(result['log']).stat().st_size > limit:
                    kill_group(process)
                    result.update(status='FAIL', returncode=process.returncode,
                                  reason='command output exceeded max_log_bytes')
                    break
                remaining = deadline - time.monotonic()
                if stop.is_set() or remaining <= 0:
                    kill_group(process)
                    result.update(status='CANCELLED' if stop.is_set() else 'TIMEOUT',
                                  returncode=process.returncode, reason='cancelled' if stop.is_set() else 'timeout')
                    break
                try:
                    code = process.wait(timeout=min(remaining, 0.1))
                except subprocess.TimeoutExpired:
                    continue
                result.update(status='COMMAND_OK' if code == 0 else 'FAIL', returncode=code,
                              reason='' if code == 0 else f'exit {code}')
                leftovers = active_group_members(process)
                if code == 0 and leftovers:
                    result.update(status='FAIL',
                        reason=f'foreground contract violated: live child group members {leftovers}')
                break
    except KeyboardInterrupt:
        stop.set()
        result.update(status='CANCELLED', reason='user/host interrupted invocation')
    except Exception as exc:
        result.update(status='FAIL', reason=f'{type(exc).__name__}: {exc}')
    finally:
        if process is not None:
            kill_group(process)
            result['returncode'] = process.returncode
        limit = job.get('max_log_bytes', 5 * 1024 * 1024)
        log_path = Path(result['log'])
        if limit is not None and log_path.is_file() and log_path.stat().st_size > limit:
            result.update(status='FAIL', reason='command output exceeded max_log_bytes', log_truncated=True)
            with log_path.open('r+b') as f:
                f.truncate(limit)
    result['seconds'] = round(time.monotonic() - started, 3)
    if not Path(result['log']).is_file():
        result.update(status='FAIL', reason='missing invocation log')
    record('FINISHED', job['id'], status=result['status'])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--out', type=Path, required=True, help='new retained output directory')
    parser.add_argument('--cpu-slots', type=int, help="coordinator's allocation; default effective CPUs minus two")
    parser.add_argument('--memory-gb', type=float, help="coordinator's total reservation allocation")
    parser.add_argument('--headroom-gb', type=float, default=6)
    parser.add_argument('--admission-timeout', type=float, default=30)
    args = parser.parse_args()
    jobs = load_jobs(args.manifest.expanduser().resolve())
    groups = cgroups()
    eligible = eligible_cpus(groups)
    cpu = min(eligible, args.cpu_slots if args.cpu_slots is not None else max(1, eligible - 2))
    positive(cpu, 'cpu-slots')
    if args.headroom_gb < 0 or not math.isfinite(args.headroom_gb):
        raise ValueError('headroom-gb must be finite and nonnegative')
    headroom = args.headroom_gb * GIB
    positive(args.admission_timeout, 'admission-timeout')
    available = memory_available(groups)
    explicit_memory = positive(args.memory_gb, 'memory-gb') * GIB if args.memory_gb is not None else None
    budget = max(0, available - headroom)
    if explicit_memory is not None:
        budget = min(budget, explicit_memory)
    logs = args.out.expanduser().resolve()
    logs.mkdir(parents=True, exist_ok=False)
    stop, event_lock = threading.Event(), threading.Lock()

    def record(event, ident, **extra):
        row = {'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'monotonic': time.monotonic(), 'event': event, 'id': ident, **extra}
        with event_lock:
            with (logs / 'events.jsonl').open('a') as stream:
                stream.write(json.dumps(row) + '\n')

    remaining = list(range(len(jobs)))
    pending, results = {}, [None] * len(jobs)
    peak_jobs, peak_threads, idle_since, interrupted = 0, 0, None, False
    pool = futures.ThreadPoolExecutor(max_workers=min(cpu, len(jobs)))
    try:
        while remaining or pending:
            used_cpu = sum(jobs[i]['threads'] for i in pending.values())
            used_ram = sum(jobs[i]['memory_gb'] * GIB for i in pending.values())
            if not pending:
                budget = max(0, memory_available(groups) - headroom)
                if explicit_memory is not None:
                    budget = min(budget, explicit_memory)
            for index in remaining[:]:
                job = jobs[index]
                need_ram = job['memory_gb'] * GIB
                if job['threads'] + used_cpu > cpu or need_ram + used_ram > budget:
                    continue
                # Live availability already includes active allocation: only next increment.
                if memory_available(groups) < headroom + need_ram:
                    continue
                try:
                    for pin in job.get('inputs', []):
                        if hashlib.sha256(Path(pin['path']).read_bytes()).hexdigest() != pin['sha256']:
                            raise ValueError(f"stale input: {pin['path']}")
                except (OSError, ValueError) as exc:
                    results[index] = {'index': index, 'id': job['id'], 'status': 'STALE_INPUT', 'reason': str(exc)}
                    remaining.remove(index)
                    record('NOT_STARTED', job['id'], status='STALE_INPUT')
                    continue
                task = pool.submit(invoke, index, job, logs, stop, record)
                pending[task] = index
                remaining.remove(index)
                used_cpu += job['threads']
                used_ram += need_ram
                peak_jobs = max(peak_jobs, len(pending))
                peak_threads = max(peak_threads, used_cpu)
                idle_since = None
            if pending:
                done, _ = futures.wait(pending, timeout=0.1, return_when=futures.FIRST_COMPLETED)
                for task in done:
                    index = pending.pop(task)
                    results[index] = task.result()
                idle_since = None
            elif remaining:
                idle_since = idle_since or time.monotonic()
                if time.monotonic() - idle_since >= args.admission_timeout:
                    break
                time.sleep(0.05)
    except KeyboardInterrupt:
        interrupted = True
        stop.set()
    except Exception:
        stop.set()
        raise
    finally:
        pool.shutdown(wait=True)
        for task, index in pending.items():
            if task.done() and not task.cancelled():
                results[index] = task.result()
    for index, result in enumerate(results):
        if result is None:
            results[index] = {'index': index, 'id': jobs[index]['id'],
                'status': 'CANCELLED' if interrupted else 'RESOURCE_BLOCKED',
                'reason': 'not admitted; checkpoint and reschedule through the research coordinator'}
        elif result['status'] == 'COMMAND_OK' and not Path(result['log']).is_file():
            result.update(status='FAIL', reason='missing invocation log at final accounting')
    summary = {'cpu_budget': cpu, 'memory_budget_gb': budget / GIB,
        'peak_reserved_jobs': peak_jobs, 'peak_reserved_threads': peak_threads,
        'interrupted': interrupted, 'scientific_acceptance': 'NOT_DECIDED', 'results': results}
    (logs / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps({'output': str(logs), 'peak_reserved_jobs': peak_jobs,
                      'command_ok': sum(r['status'] == 'COMMAND_OK' for r in results),
                      'total': len(jobs), 'scientific_acceptance': 'NOT_DECIDED'}))
    return 0 if not interrupted and all(r['status'] == 'COMMAND_OK' for r in results) else 1


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, lambda _s, _f: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'parallel_jobs: {type(exc).__name__}: {exc}', file=__import__('sys').stderr)
        raise SystemExit(2)
