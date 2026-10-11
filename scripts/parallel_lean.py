#!/usr/bin/env python3
"""Rolling milestone pool, standard library only. PASS = invocation success.

No theorem/axiom/fidelity certification and no host-wide scheduler. Concurrent
callers must coordinate CPU_SLOTS/MAX and memory reservations themselves; live
resource checks are not a global lock. This never builds the whole project.
Commands must complete all foreground work before their leader exits and must
not detach children or create new process sessions. Cleanup addresses only the
owned invocation process group; it cannot clean independently detached sessions.
Live same-group children after leader exit violate this contract and fail the
invocation. Every terminal outcome cleans that group before releasing admission.

Defaults: eligible affinity/cgroup CPU quota minus two (minimum one on tiny
hosts), LEAN_THREADS=1, HEADROOM_GB=6, PER_WORKER_GB=1. The marginal estimate is a
conservative INITIAL estimate, not measured proof; calibrate for actual imports.
Admission caps total estimated active reservations using an available-memory
snapshot taken while this pool is idle, and requires live host/cgroup available
memory >= headroom plus the NEXT worker estimate. It does not deduct active
workers again from live availability. The idle snapshot refreshes after pressure
recovery. Estimates are admission guidance, not enforced per-process RAM limits.
CPU_SLOTS supplies the caller's allocated CPU budget,
bounded by eligible CPUs; otherwise CPU_RESERVE=2. MAX caps worker count.
LEAN_THREADS is passed as -j, verified supported by local Lean 4.35.0-rc2.
JOB_TIMEOUT=600 seconds per invocation; QUEUE_WAIT_TIMEOUT=600 seconds without
memory admission and no active workers. Both are overrideable.

AR_LAKE, AR_MATHLIB retain defaults. Relative inputs resolve caller cwd when
present, otherwise project cwd. LOG_DIR optionally names a NEW retained run
directory; default /tmp/parallel_lean-* is retained. Every argument receives a
terminal summary record; each invoked job has a distinct log. Silent successful
Lean may produce an empty log. Missing logs/results fail; summary.json preserves
input ordering and outcomes. No automatic cleanup.
"""
from __future__ import annotations
import concurrent.futures as futures
import datetime
import json
import math
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import threading
import time

GIB = 1024 ** 3


def number(name, default, integer=False, zero=False):
    raw = os.environ.get(name, str(default))
    value = int(raw) if integer else float(raw)
    if not math.isfinite(value) or value < 0 or (not zero and value == 0):
        raise ValueError(f'{name} must be {"nonnegative" if zero else "positive"}')
    return value


def cgroups():
    memberships = []
    for line in Path('/proc/self/cgroup').read_text().splitlines():
        _, controllers, relative = line.split(':', 2)
        memberships.append((set(controllers.split(',')) if controllers else set(), relative))
    groups = []
    def unescape(s):
        for a, b in [('\\040', ' '), ('\\011', '\t'), ('\\012', '\n'), ('\\134', '\\')]:
            s = s.replace(a, b)
        return s
    for line in Path('/proc/self/mountinfo').read_text().splitlines():
        left, right = line.split(' - ', 1)
        fields, mount = left.split(), right.split()
        if mount[0] not in ('cgroup', 'cgroup2'):
            continue
        root, base = unescape(fields[3]), Path(unescape(fields[4]))
        available = set(mount[2].split(',')) | set(fields[5].split(','))
        for controllers, relative in memberships:
            if mount[0] == 'cgroup2' and controllers:
                continue
            if mount[0] == 'cgroup' and not (controllers & available):
                continue
            if relative == root:
                target = base
            elif root == '/' or relative.startswith(root.rstrip('/') + '/'):
                target = base / relative[len(root):].lstrip('/')
            else:
                continue
            if not target.is_dir():
                continue
            while True:
                groups.append((target, 2 if mount[0] == 'cgroup2' else 1, controllers))
                if target == base:
                    break
                target = target.parent
    return groups


def eligible_cpus(groups):
    eligible = len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else os.cpu_count() or 1
    for directory, version, controllers in groups:
        try:
            if version == 2:
                quota, period = (directory / 'cpu.max').read_text().split()
                cap = None if quota == 'max' else int(quota) / int(period)
            elif 'cpu' in controllers:
                quota = int((directory / 'cpu.cfs_quota_us').read_text())
                period = int((directory / 'cpu.cfs_period_us').read_text())
                cap = None if quota < 0 else quota / period
            else:
                continue
            if cap is not None:
                eligible = min(eligible, max(1, math.floor(cap)))
        except FileNotFoundError:
            continue
    return max(1, eligible)


def memory_available(groups):
    values = {parts[0].rstrip(':'): int(parts[1]) * 1024
              for line in Path('/proc/meminfo').read_text().splitlines()
              if len(parts := line.split()) >= 2}
    available = values['MemAvailable']
    for directory, version, controllers in groups:
        try:
            if version == 2:
                text = (directory / 'memory.max').read_text().strip()
                if text == 'max':
                    continue
                limit = int(text)
                current = int((directory / 'memory.current').read_text())
            elif 'memory' in controllers:
                limit = int((directory / 'memory.limit_in_bytes').read_text())
                current = int((directory / 'memory.usage_in_bytes').read_text())
            else:
                continue
            available = min(available, max(0, limit - current))
        except FileNotFoundError:
            continue
    return available


class MemoryAdmission:
    """Pool-local reservation cap plus live next-increment pressure gate."""

    def __init__(self, headroom, per_worker):
        self.headroom = headroom
        self.per_worker = per_worker
        self.capacity = 0

    def allows(self, available, active):
        if active == 0:
            self.capacity = max(0, math.floor((available - self.headroom) / self.per_worker))
        return (active + 1 <= self.capacity and
                available >= self.headroom + self.per_worker)


def kill_group(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        process.wait(timeout=2)
    except subprocess.TimeoutExpired:
        pass
    # A quickly exiting leader may have left descendants in the same group.
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.wait()


def active_group_members(process):
    """Identify live members of the owned invocation group on Linux.

    Excludes zombies, which cannot consume the released execution reservation.
    This intentionally does not promise ownership of independently detached groups.
    """
    members = []
    for entry in Path('/proc').iterdir():
        if not entry.name.isdigit():
            continue
        try:
            fields = (entry / 'stat').read_text().rsplit(') ', 1)[1].split()
            if fields[0] != 'Z' and int(fields[2]) == process.pid:
                members.append(int(entry.name))
        except (OSError, ValueError, IndexError):
            continue  # The process can disappear during the observation.
    return sorted(members)


def invoke(index, path, lake, project, threads, timeout, log, stop):
    result = dict(index=index, file=str(path), log=str(log), status='FAIL',
                  returncode=None, reason='', seconds=0.0)
    start = time.monotonic()
    process = None
    try:
        with log.open('xb') as stream:
            if not path.is_file():
                raise FileNotFoundError(f'input file is absent: {path}')
            process = subprocess.Popen([lake, 'env', 'lean', '-j', str(threads), str(path)],
                cwd=project, stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
            deadline = time.monotonic() + timeout
            while True:
                remaining = deadline - time.monotonic()
                if stop.is_set() or remaining <= 0:
                    kill_group(process)
                    result.update(returncode=process.returncode,
                                  status='FAIL' if stop.is_set() else 'TIMEOUT',
                                  reason='cancelled' if stop.is_set() else
                                  f'wall-time limit {timeout:g}s exceeded')
                    break
                try:
                    result['returncode'] = process.wait(timeout=min(0.25, remaining))
                except subprocess.TimeoutExpired:
                    continue
                result.update(status='PASS' if process.returncode == 0 else 'FAIL',
                              reason='' if process.returncode == 0 else f'exit {process.returncode}')
                leftovers = active_group_members(process)
                if process.returncode == 0 and leftovers:
                    result.update(status='FAIL',
                        reason=f'foreground contract violated: live child group members {leftovers}')
                break
    except Exception as exc:
        result['status'] = 'FAIL'
        result['reason'] = f'{type(exc).__name__}: {exc}'
        if log.exists():
            with log.open('ab') as stream:
                stream.write((result['reason'] + '\n').encode())
    finally:
        # Clean the owned group on every terminal path before freeing its budget.
        if process is not None:
            kill_group(process)
    result['seconds'] = round(time.monotonic() - start, 3)
    if not log.is_file():
        result.update(status='FAIL', reason='missing invocation log')
    return result


def main():
    if len(sys.argv) == 1:
        print(f'usage: {sys.argv[0]} FILE.lean [FILE.lean ...]', file=sys.stderr)
        return 2
    groups = cgroups()
    eligible = eligible_cpus(groups)
    reserve = number('CPU_RESERVE', 2, integer=True, zero=True)
    budget = (min(eligible, number('CPU_SLOTS', eligible, integer=True))
              if 'CPU_SLOTS' in os.environ else max(1, eligible - reserve))
    threads = number('LEAN_THREADS', 1, integer=True)
    if threads > budget:
        raise ValueError('LEAN_THREADS exceeds available/allocated CPU_SLOTS')
    workers = min(number('MAX', max(1, budget // threads), integer=True),
                  budget // threads, len(sys.argv) - 1)
    per_worker = number('PER_WORKER_GB', 1) * GIB
    headroom = number('HEADROOM_GB', 6, zero=True) * GIB
    timeout = number('JOB_TIMEOUT', 600)
    queue_timeout = number('QUEUE_WAIT_TIMEOUT', 600)
    project = Path(os.environ.get('AR_MATHLIB', '~/lean-mathlib4')).expanduser().resolve()
    if not project.is_dir():
        raise ValueError(f'AR_MATHLIB is not a directory: {project}')
    lake = os.path.expanduser(os.environ.get('AR_LAKE', '~/.elan/bin/lake'))
    if '/' in lake:
        lake = str(Path(lake).resolve())
    paths = []
    for argument in sys.argv[1:]:
        candidate = Path(argument).expanduser()
        if not candidate.is_absolute() and not candidate.exists():
            candidate = project / candidate
        paths.append(candidate.resolve())
    if 'LOG_DIR' in os.environ:
        logs = Path(os.environ['LOG_DIR']).expanduser().resolve()
        logs.mkdir(parents=True, exist_ok=False)
    else:
        logs = Path(tempfile.mkdtemp(prefix='parallel_lean-'))
    print(f'[parallel_lean] files={len(paths)} max_workers={workers} eligible_cpus={eligible} '
          f'cpu_budget={budget} lean_threads={threads} headroom={headroom / GIB:g}GiB '
          f'initial_marginal_estimate={per_worker / GIB:g}GiB', flush=True)
    print(f'[parallel_lean] lake={lake} project={project} retained_logs={logs}', flush=True)
    print('[parallel_lean] PASS means invocation succeeded; no theorem certification.', flush=True)
    outcomes = [None] * len(paths)
    pending = {}
    next_job, stalled_since, interrupted = 0, None, False
    stop = threading.Event()
    admission = MemoryAdmission(headroom, per_worker)
    pool = futures.ThreadPoolExecutor(max_workers=workers)
    try:
        while next_job < len(paths) or pending:
            while next_job < len(paths) and len(pending) < workers:
                if not admission.allows(memory_available(groups), len(pending)):
                    break
                index = next_job
                task = pool.submit(invoke, index, paths[index], lake, project, threads,
                                   timeout, logs / f'{index + 1:05d}.log', stop)
                pending[task] = index
                next_job += 1
                stalled_since = None
            if pending:
                done, _ = futures.wait(pending, timeout=0.5, return_when=futures.FIRST_COMPLETED)
                for task in done:
                    index = pending.pop(task)
                    try:
                        outcomes[index] = task.result()
                    except Exception as exc:
                        outcomes[index] = dict(index=index, file=str(paths[index]),
                            log=str(logs / f'{index + 1:05d}.log'), status='FAIL',
                            returncode=None, seconds=0, reason=f'missing worker result: {exc}')
                stalled_since = None
            elif next_job < len(paths):
                stalled_since = stalled_since or time.monotonic()
                if time.monotonic() - stalled_since >= queue_timeout:
                    break
                time.sleep(0.5)
    except KeyboardInterrupt:
        interrupted = True
        stop.set()
        print('[parallel_lean] interrupted; cancelling owned worker groups', file=sys.stderr)
    except Exception:
        stop.set()
        raise
    finally:
        pool.shutdown(wait=True)
        for task, index in pending.items():
            if task.done() and not task.cancelled():
                try:
                    outcomes[index] = task.result()
                except Exception:
                    pass
    for index, result in enumerate(outcomes):
        if result is None:
            reason = ('interrupted before terminal result' if interrupted else
                      'memory admission timeout or missing terminal result')
            outcomes[index] = dict(index=index, file=str(paths[index]), log=None,
                status='FAIL', returncode=None, seconds=0, reason=reason)
        elif result['status'] == 'PASS' and not Path(result['log']).is_file():
            result.update(status='FAIL', reason='missing invocation log at final accounting')
    passed = sum(result['status'] == 'PASS' for result in outcomes)
    summary = dict(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        expected=len(paths), terminal_results=len(outcomes), passed=passed,
        eligible_cpus=eligible, cpu_budget=budget, maximum_workers=workers,
        lean_threads=threads, interrupted=interrupted, results=outcomes)
    (logs / 'summary.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False) + '\n')
    for result in outcomes:
        print(f"{result['status']:<7} {result['seconds']:7.3f}s {result['file']}"
              + (f" ({result['reason']})" if result['reason'] else ''), flush=True)
    print(f'[parallel_lean] {passed}/{len(paths)} invocations passed; logs={logs}', flush=True)
    return 0 if passed == len(paths) and not interrupted else 1


if __name__ == '__main__':
    def terminate(_signum, _frame):
        raise KeyboardInterrupt
    signal.signal(signal.SIGTERM, terminate)
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f'[parallel_lean] configuration/resource error: {exc}', file=sys.stderr)
        sys.exit(2)
