#!/usr/bin/env python3
"""Validate task bindings/load acknowledgments; run bounded foreground commands.

No agent launches, scientific acceptance or hard RAM/write sandbox is implied.
The coordinator still owns host-wide reservations and actual model acknowledgment.
"""
from __future__ import annotations
import argparse
import datetime
import hashlib
import json
import math
from pathlib import Path
import re
import signal
import sys
import threading
from parallel_jobs import invoke

ROOT = Path(__file__).resolve().parent.parent
CONTRACTS = ('SKILL.md', 'workflow/runtime.md', 'workflow/parallelism.md', 'workflow/ledgers.md')


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def write_new(path, value):
    with Path(path).open('x') as stream:
        stream.write(json.dumps(value, indent=2) + '\n')


def check_pin(pin):
    path = Path(pin['path'])
    if not path.is_absolute():
        raise ValueError('input pin paths must be absolute')
    if 'start_line' in pin or 'end_line' in pin:
        start, end = pin['start_line'], pin['end_line']
        if (not isinstance(start, int) or isinstance(start, bool) or not isinstance(end, int)
                or isinstance(end, bool) or start < 1 or end < start):
            raise ValueError('invalid plan line range')
        lines = path.read_bytes().splitlines(keepends=True)
        if end > len(lines):
            raise ValueError('plan pin exceeds file')
        actual = hashlib.sha256(b''.join(lines[start - 1:end])).hexdigest()
    else:
        actual = digest(path)
    if actual != pin['sha256']:
        raise ValueError(f'consumed source changed: {path}')


def load_task(path):
    task = json.loads(Path(path).read_text())
    for key in ('task_id', 'goal_id', 'node_id', 'agent_instance', 'return_to', 'scope', 'acceptance'):
        if not isinstance(task.get(key), str) or not task[key].strip():
            raise ValueError(f'task requires concrete {key}')
    if task.get('readiness') not in ('READY', 'CONDITIONAL'):
        raise ValueError('task must be READY or explicitly CONDITIONAL')
    root = Path(task['owned_root'])
    if not root.is_absolute() or not root.is_dir():
        raise ValueError('owned_root must be an existing absolute directory')
    for key in ('role_path',):
        p = Path(task[key])
        if not p.is_absolute() or not p.is_file():
            raise ValueError(f'{key} must be an existing absolute file')
    capacity = task['host_capacity']
    if (not isinstance(capacity['limit'], int) or isinstance(capacity['limit'], bool)
            or capacity['limit'] < 1 or not isinstance(capacity['source'], str)
            or not capacity['source'].strip()):
        raise ValueError('observed host agent capacity/source required')
    res = task['resources']
    for key in ('cpu_threads', 'memory_gib'):
        value = res[key]
        if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) or value <= 0:
            raise ValueError(f'positive finite {key} required')
    if not isinstance(res['cpu_threads'], int) or res.get('agent_slots') != 1 or isinstance(res.get('agent_slots'), bool):
        raise ValueError('integer native threads and one agent slot required')
    value = task['timeout_s']
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) or value <= 0:
        raise ValueError('positive finite command timeout required')
    # Bind only the consumed plan ranges: an unrelated appended history need not invalidate work.
    plan = task['plan_pin']
    if 'start_line' not in plan or 'end_line' not in plan:
        raise ValueError('plan_pin must select the actual consumed line range')
    pins = task['input_pins']
    if not isinstance(pins, list):
        raise ValueError('input_pins must be a list')
    for pin in [plan, *pins]:
        check_pin(pin)
    for dep in task.get('prerequisites', []):
        if not isinstance(dep, dict) or not dep.get('receipt_id') or not re.fullmatch('[0-9a-fA-F]{64}', str(dep.get('sha256', ''))):
            raise ValueError('prerequisite needs receipt ID/hash')
        if dep.get('status') not in ('ACCEPTED', 'CANDIDATE', 'REVIEW_PENDING'):
            raise ValueError('prerequisite is not usable')
        if dep['status'] != 'ACCEPTED' and task['readiness'] != 'CONDITIONAL':
            raise ValueError('unaccepted prerequisites require CONDITIONAL readiness')
    route = task.get('compute_route', 'CPU_ONLY')
    gpu = res.get('gpu')
    if route not in ('CPU_ONLY', 'GPU_PILOT', 'GPU_READY') or (gpu is not None) != (route != 'CPU_ONLY'):
        raise ValueError('compute_route/GPU reservation mismatch')
    if gpu is not None:
        for key in ('device_uuid', 'lease_id', 'backend', 'dtype'):
            if not isinstance(gpu.get(key), str) or not gpu[key].strip():
                raise ValueError('GPU reservation missing ' + key)
        if not re.fullmatch('GPU-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}', gpu['device_uuid']):
            raise ValueError('full device UUID required')
        for key in ('vram_gib', 'headroom_gib'):
            value = gpu[key]
            if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) or value < 0 or (key == 'vram_gib' and value == 0):
                raise ValueError('invalid GPU ' + key)
        if not isinstance(gpu.get('batch_size'), int) or isinstance(gpu.get('batch_size'), bool) or gpu['batch_size'] < 1:
            raise ValueError('positive GPU batch_size required')
    return task


def acknowledgment(task_path, task):
    skill = (ROOT / 'SKILL.md').read_text()
    version = re.search(r'^\s+version:\s*(\S+)', skill, re.M).group(1)
    paths = [ROOT / rel for rel in CONTRACTS] + [Path(task['role_path'])]
    return {'schema': 1, 'task_id': task['task_id'], 'agent_instance': task['agent_instance'],
            'task_sha256': digest(task_path), 'skill_version': version,
            'contracts': [{'path': str(p.resolve()), 'sha256': digest(p)} for p in paths]}


def verify_ack(task_path, task, ack_path):
    actual = json.loads(Path(ack_path).read_text())
    expected = acknowledgment(task_path, task)
    if any(actual.get(key) != value for key, value in expected.items()):
        raise ValueError('acknowledgment is stale/wrong; reread changed contracts/task and acknowledge at a safe checkpoint')
    if actual.get('declaration') != 'I read the pinned task, plan slice and current contracts':
        raise ValueError('missing agent load declaration')


def checkpoint(state, owner, wave, route):
    errors = []
    if state.get('owner') != owner:
        errors.append('owner mismatch')
    actual_wave = state.get('wave', state.get('new_window', {}).get('wave'))
    if actual_wave != wave:
        errors.append('wave mismatch')
    if state.get('current_route') != route:
        errors.append('route mismatch')
    if state.get('status') not in ('RUNNING', 'YIELDED', 'BLOCKED', 'PAUSED', 'COMPLETED', 'INTERRUPTED'):
        errors.append('missing/unknown status')
    if not isinstance(state.get('jobs'), list):
        errors.append('current owned job inventory missing (an empty list is valid)')
    else:
        for job in state['jobs']:
            if not isinstance(job, dict):
                errors.append('malformed job row'); continue
            if job.get('status') == 'RUNNING':
                try:
                    fields = (Path('/proc') / str(job['pid']) / 'stat').read_text().rsplit(') ', 1)[1].split()
                    if fields[19] != str(job['start_ticks']) or fields[0] == 'Z':
                        raise ValueError('PID identity changed or zombie')
                except (OSError, ValueError, KeyError, IndexError):
                    errors.append('running job identity unavailable/stale: ' + str(job.get('task_id')))
    return {'status': 'CONSISTENT' if not errors else 'INCONSISTENT', 'errors': errors,
            'checked_at_utc': now(), 'scientific_acceptance': 'NOT_DECIDED',
            'agent_liveness': 'NOT_ESTABLISHED'}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='action', required=True)
    for name in ('ack', 'check', 'run'):
        p = sub.add_parser(name); p.add_argument('--task', type=Path, required=True)
        if name == 'ack':
            p.add_argument('--out', type=Path, required=True)
        else:
            p.add_argument('--ack', type=Path, required=True)
        if name == 'run':
            p.add_argument('--out', type=Path, required=True)
            p.add_argument('--cwd', type=Path, required=True)
            p.add_argument('--max-log-bytes', type=int, default=5 * 1024 * 1024)
            p.add_argument('command', nargs=argparse.REMAINDER)
    p = sub.add_parser('finish-round')
    p.add_argument('--task', type=Path, required=True)
    p.add_argument('--ack', type=Path, required=True)
    p.add_argument('--round-id', required=True)
    p = sub.add_parser('checkpoint')
    p.add_argument('--state', type=Path, required=True); p.add_argument('--owner', required=True)
    p.add_argument('--wave', type=int, required=True); p.add_argument('--route', required=True)
    p.add_argument('--out', type=Path, required=True)
    args = ap.parse_args(argv)
    if args.action == 'checkpoint':
        report = checkpoint(json.loads(args.state.read_text()), args.owner, args.wave, args.route)
        write_new(args.out, report); print(json.dumps(report)); return 0 if not report['errors'] else 2
    task = load_task(args.task)
    if args.action == 'ack':
        report = acknowledgment(args.task, task)
        report.update(acknowledged_at_utc=now(), declaration='I read the pinned task, plan slice and current contracts')
        write_new(args.out, report); print('ACK_RECORDED (agent declaration; reading comprehension unverified)'); return 0
    verify_ack(args.task, task, args.ack)
    if args.action == 'finish-round':
        from research_record import check_record, default_record
        if task.get('round_id') != args.round_id:
            raise ValueError('round_id must match the exact current task envelope')
        record = default_record().resolve()
        if task.get('research_record') and Path(task['research_record']).resolve() != record:
            raise ValueError('task targets a private/wrong record; all agents must share one record')
        campaign = task.get('campaign_root') or str(Path(task['plan_pin']['path']).parent.parent)
        report = check_record(record, args.round_id, task['agent_instance'], campaign)
        report.update(record=str(record), round_id=args.round_id,
                      recording_gate='COMMITTED', scientific_acceptance='NOT_DECIDED')
        print(json.dumps(report)); return 0
    if args.action == 'check':
        print('BINDINGS_CURRENT (not a launch or scientific acceptance)'); return 0
    if task.get('compute_route', 'CPU_ONLY') != 'CPU_ONLY':
        raise ValueError('GPU acknowledgment checked; execute via gpu_job directly, not nested CPU wrappers')
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if any(Path(arg).name == 'lean' for arg in command):
        widths = [int(command[i + 1]) for i, arg in enumerate(command[:-1]) if arg == '-j']
        widths += [int(arg[2:]) for arg in command if re.fullmatch('-j[0-9]+', arg)]
        if not widths or any(width < 1 or width > task['resources']['cpu_threads'] for width in widths):
            raise ValueError('Lean requires an explicit -j limit within its native-thread reservation')
    owned = Path(task['owned_root']).resolve(); out = args.out.resolve()
    if not command or args.max_log_bytes < 1 or owned not in out.parents or not args.cwd.is_dir():
        raise ValueError('command, positive output limit, existing cwd and fresh output below owned_root required')
    out.mkdir(parents=True, exist_ok=False)
    launched_task_hash, launched_ack_hash = digest(args.task), digest(args.ack)
    job = {'id': task['task_id'], 'command': command, 'cwd': str(args.cwd.resolve()),
           'threads': task['resources']['cpu_threads'], 'memory_gb': task['resources']['memory_gib'],
           'timeout': task['timeout_s'], 'max_log_bytes': args.max_log_bytes}
    def record(event, ident, **extra):
        with (out / 'events.jsonl').open('a') as f:
            f.write(json.dumps({'event': event, 'task_id': ident, 'at_utc': now(), **extra}) + '\n')
    stop = threading.Event()
    result = invoke(0, job, out, stop, record)
    try:
        if digest(args.task) != launched_task_hash or digest(args.ack) != launched_ack_hash:
            raise ValueError('task/ack changed while command ran')
        load_task(args.task)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result.update(status='FAIL', reason='binding changed during command: ' + str(exc))
    result.update(task_sha256=launched_task_hash, acknowledgment_sha256=launched_ack_hash,
                  resources=task['resources'], scientific_acceptance='NOT_DECIDED')
    write_new(out / 'receipt.json', result)
    print(json.dumps({'status': result['status'], 'receipt': str(out / 'receipt.json')}))
    return 0 if result['status'] == 'COMMAND_OK' else 2


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(130)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f'task_guard: {type(exc).__name__}: {exc}', file=sys.stderr); raise SystemExit(2)
