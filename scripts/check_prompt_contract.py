#!/usr/bin/env python3
"""Validate ARL instruction routing and delegation invariants, not model obedience.

No research is run. Dispatch probes use a read-only in-memory run stand-in. This
complements check_docs: consistent files can still emit unbound or unsafe briefs.
"""
from __future__ import annotations
import copy
import pathlib
import sys
from types import SimpleNamespace
from arlib import dispatch
import write_agents

ROOT = pathlib.Path(__file__).resolve().parent.parent


def checks(root=ROOT):
    errors = []
    def require(ok, message):
        if not ok:
            errors.append(message)
    skill = (root / 'SKILL.md').read_text()
    for owner in ('references/ultimate-goal.md', 'references/research-planning.md',
                  'references/autonomous-execution.md', 'workflow/parallelism.md',
                  'references/evidence-rules.md', 'references/gpu-compute.md',
                  'workflow/runtime.md', 'references/task-guard.md'):
        require(owner in skill and (root / owner).is_file(), f'missing policy route: {owner}')
    require('All documents must be in English' in skill, 'entrypoint omits English document policy')
    for path in ('install/WINDOW-PROMPT.md', 'workflow/window.md'):
        body = (root / path).read_text()
        require('runtime.md' in body and 'task_guard.py' in body, f'{path}: missing runtime acknowledgment route')
        require('parallelism.md' in body, f'{path}: missing actual concurrency route')
        require('autonomous-execution.md' in body, f'{path}: missing scope/stop route')
    for name, text in write_agents.rendered().items():
        require((root / 'agents' / name).read_text() == text, f'generated role drift: {name}')
        require('runtime.md' in text and 'task_guard.py' in text, f'{name}: missing short startup/check route')
        require('parallelism.md' in text and 'English' in text, f'{name}: missing shared worker contract')
    for path in ('README.md', 'references/research-planning.md',
                 'references/autonomous-execution.md', 'references/evidence-rules.md',
                 'references/dispatch.md', 'workflow/parallelism.md', 'workflow/window.md',
                 'install/PROMPT.txt', 'install/WINDOW-PROMPT.md', 'install/START-HERE.md'):
        require('gpu-compute.md' in (root / path).read_text(), f'{path}: missing GPU policy route')
    for path in ('scripts/gpu_probe.py', 'scripts/gpu_job.py', 'scripts/task_guard.py', 'references/unit-workflow.md'):
        require((root / path).is_file(), f'missing executable GPU helper: {path}')
    run = SimpleNamespace(root=root / '__prompt_contract_probe__',
                          meta={'question': 'read-only prompt probe', 'phase': 'EXECUTE'},
                          claims=lambda: [{'id': 'C1', 'kind': 'formal'}])
    template = dispatch.delegation_message(run, 'arl-formalizer')
    require('UNBOUND TASK TEMPLATE' in template, 'default delegation masquerades as bound work')
    for field in ('goal_id', 'node_id', 'task_id', 'input_pins', 'owned_paths',
                  'host_capacity', 'resources', 'return_to'):
        require(field in template, f'delegation omits {field}')
    require('runtime.md' in template and 'task_guard.py' in template, 'delegation omits current worker acknowledgment')
    require('English' in template and 'actual launches' in template,
            'delegation omits document/runtime evidence contract')
    task = {'goal_id': 'G', 'node_id': 'N', 'task_id': 'T', 'claim_ids': ['C1'],
            'agent_instance': 'fixture-worker', 'return_to': 'fixture-coordinator',
            'readiness': 'READY', 'prerequisites': [], 'input_pins': [],
            'owned_paths': ['lean/prompt-probe.lean'],
            'host_capacity': {'limit': 4, 'source': 'fixture only, never Trae measurement', 'tools': ['shell']},
            'resources': {'cpu_threads': 1, 'memory_gib': 1, 'agent_slots': 1}, 'timeout_s': 10}
    try:
        bound = dispatch.delegation_message(run, 'arl-formalizer', task=task)
        require('BOUND TASK ENVELOPE' in bound and 'UNBOUND TASK TEMPLATE' not in bound,
                'valid bound envelope is not distinguished')
    except ValueError as exc:
        errors.append(f'valid fixture envelope refused: {exc}')
    gpu_task = copy.deepcopy(task)
    gpu_task["compute_route"] = "GPU_PILOT"
    gpu_task["resources"]["gpu"] = {
        "device_uuid": "GPU-00000000-0000-0000-0000-000000000001", "lease_id": "fixture-host-lease",
        "vram_gib": 2, "headroom_gib": 2, "backend": "cupy",
        "dtype": "float64", "batch_size": 64}
    try:
        gpu_brief = dispatch.delegation_message(run, 'arl-formalizer', task=gpu_task)
        require('GPU_PILOT' in gpu_brief and 'gpu-compute.md' in gpu_brief,
                'GPU envelope is not carried into the worker brief')
    except ValueError as exc:
        errors.append(f'valid GPU fixture envelope refused: {exc}')
    cases = []
    for key in ('device_uuid', 'lease_id', 'vram_gib', 'headroom_gib', 'backend', 'dtype', 'batch_size'):
        invalid = copy.deepcopy(gpu_task); invalid['resources']['gpu'].pop(key)
        cases.append(('missing GPU ' + key, invalid))
    for key, value in (('vram_gib', float('nan')), ('headroom_gib', -1),
                       ('batch_size', True), ('device_uuid', '0')):
        invalid = copy.deepcopy(gpu_task); invalid['resources']['gpu'][key] = value
        cases.append(('invalid GPU ' + key, invalid))
    invalid = copy.deepcopy(gpu_task); invalid.pop('compute_route')
    cases.append(('implicit GPU route', invalid))
    invalid = copy.deepcopy(task); invalid['compute_route'] = 'GPU_READY'
    cases.append(('GPU route without reservation', invalid))
    missing = copy.deepcopy(task); missing.pop('owned_paths'); cases.append(('missing ownership', missing))
    escaped = copy.deepcopy(task); escaped['owned_paths'] = ['../outside.lean']; cases.append(('escaped path', escaped))
    conditional = copy.deepcopy(task); conditional['prerequisites'] = [
        {'receipt_id': 'fixture', 'sha256': 'a'*64, 'status': 'CANDIDATE'}]
    cases.append(('candidate accepted as READY', conditional))
    wrong = copy.deepcopy(task); wrong['input_pins'] = [{'path': 'a', 'sha256': 'z'*64}]; cases.append(('invalid source hash', wrong))
    quota = copy.deepcopy(task); quota['resources']['agent_slots'] = 2; cases.append(('unadmitted nested agent', quota))
    unknown = copy.deepcopy(task); unknown['host_capacity']['limit'] = 'UNKNOWN'; cases.append(('unknown capacity presented as granted', unknown))
    nan = copy.deepcopy(task); nan['timeout_s'] = float('nan'); cases.append(('unbounded NaN timeout', nan))
    path_type = copy.deepcopy(task); path_type['input_pins'] = [{'path': 42, 'sha256': 'a'*64}]; cases.append(('nonstring input path', path_type))
    receipt_type = copy.deepcopy(task); receipt_type['prerequisites'] = [{'receipt_id': [42], 'sha256': 'a'*64, 'status': 'ACCEPTED'}]; cases.append(('nonstring receipt ID', receipt_type))
    source_type = copy.deepcopy(task); source_type['host_capacity']['source'] = [42]; cases.append(('nonstring capacity evidence', source_type))
    tools_type = copy.deepcopy(task); tools_type['host_capacity']['tools'] = [42]; cases.append(('nonstring tool inventory', tools_type))
    no_output = copy.deepcopy(task); no_output['owned_paths'] = []; cases.append(('producer lacks output ownership', no_output))
    for label, sample in cases:
        try:
            dispatch.delegation_message(run, 'arl-formalizer', task=sample)
        except ValueError:
            pass
        else:
            errors.append(f'unsafe task accepted: {label}')
    file_child = copy.deepcopy(task); file_child['owned_paths'] = ['anchor.json/child']
    try:
        dispatch.delegation_message(run, 'arl-scoper', task=file_child)
    except ValueError:
        pass
    else:
        errors.append('file write boundary incorrectly permits descendants')
    conditional['readiness'] = 'CONDITIONAL'
    try:
        dispatch.delegation_message(run, 'arl-formalizer', task=conditional)
    except ValueError as exc:
        errors.append(f'explicit conditional preparation refused: {exc}')
    return errors


if __name__ == '__main__':
    errors = checks()
    if errors:
        for error in errors:
            print('FAIL ' + error)
        raise SystemExit(1)
    print('OK -- policy routes, generated roles and delegation safety probes; host adoption/model obedience remain unverified')
