#!/usr/bin/env python3
"""Real bounded CPU invocations and binding failures in private temporary lanes."""
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import task_guard as g
import parallel_jobs


class TaskGuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name); self.owned = self.root / 'lane'; self.owned.mkdir()
        self.role = self.root / 'role.md'; self.role.write_text('fixture role\n')
        self.plan = self.root / 'PLAN.md'; self.plan.write_text('heading\nconsumed target\nhistory\n')
        self.source = self.root / 'input.txt'; self.source.write_text('frozen input\n')
        self.task = self.owned / 'TASK.json'; self.ack = self.owned / 'ACK.json'
        self.data = dict(task_id='T', goal_id='G', node_id='N', agent_instance='fixture',
            return_to='fixture-integrator', scope='fixture domain', acceptance='fixture result',
            readiness='READY', owned_root=str(self.owned), role_path=str(self.role),
            host_capacity=dict(limit=4, source='fixture, not a measured host capacity'),
            resources=dict(cpu_threads=1, memory_gib=1, agent_slots=1), timeout_s=3,
            plan_pin=dict(path=str(self.plan), start_line=2, end_line=2,
                          sha256=hashlib.sha256(b'consumed target\n').hexdigest()),
            input_pins=[dict(path=str(self.source), sha256=g.digest(self.source))])
        self.save()

    def save(self):
        self.task.write_text(json.dumps(self.data))

    def call(self, *argv):
        with contextlib.redirect_stdout(io.StringIO()):
            return g.main(list(map(str, argv)))

    def acknowledge(self):
        self.assertEqual(self.call('ack', '--task', self.task, '--out', self.ack), 0)

    def run_command(self, code, limit=4096):
        return self.call('run', '--task', self.task, '--ack', self.ack,
            '--cwd', self.root, '--out', self.owned / 'command', '--max-log-bytes', limit,
            '--', sys.executable, '-c', code)

    def receipt(self):
        return json.loads((self.owned / 'command/receipt.json').read_text())

    def test_current_ack_and_unconsumed_plan_append(self):
        self.acknowledge()
        self.plan.write_text(self.plan.read_text() + 'unrelated appended history\n')
        self.assertEqual(self.call('check', '--task', self.task, '--ack', self.ack), 0)
        self.assertEqual(self.run_command('import os; print(os.environ["OMP_NUM_THREADS"])'), 0)
        report = self.receipt()
        self.assertEqual(report['scientific_acceptance'], 'NOT_DECIDED')
        self.assertEqual(Path(report['log']).read_text().strip(), '1')
        self.assertNotEqual(report['process_start_ticks'], 'UNAVAILABLE')
        events = [json.loads(x)['event'] for x in (self.owned / 'command/events.jsonl').read_text().splitlines()]
        self.assertEqual(events, ['STARTED', 'FINISHED'])

    def test_changed_task_role_and_consumed_inputs_refused(self):
        self.acknowledge()
        for path in (self.role, self.task, self.plan, self.source):
            original = path.read_bytes(); path.write_bytes(original + b' ')
            if path == self.plan:
                path.write_text('heading\nchanged target\nhistory\n')
            try:
                with self.assertRaises((ValueError, json.JSONDecodeError)):
                    self.run_command('print("must not run")')
                self.assertFalse((self.owned / 'command').exists())
            finally:
                path.write_bytes(original)

    def test_changed_loaded_contract_refuses_launch(self):
        contracts = self.root / 'contracts'
        (contracts / 'workflow').mkdir(parents=True)
        for name in g.CONTRACTS:
            (contracts / name).write_bytes((g.ROOT / name).read_bytes())
        with patch.object(g, 'ROOT', contracts):
            self.acknowledge()
            runtime = contracts / 'workflow/runtime.md'
            runtime.write_text(runtime.read_text() + '\nchanged rule\n')
            with self.assertRaisesRegex(ValueError, 'stale/wrong'):
                self.run_command('print("must not run")')
        self.assertFalse((self.owned / 'command').exists())

    def test_missing_resources_and_nonfinite_bounds_refused(self):
        for change in ('memory', 'nan', 'threads', 'range', 'scope'):
            original = json.loads(json.dumps(self.data))
            if change == 'memory': del self.data['resources']['memory_gib']
            elif change == 'nan': self.data['timeout_s'] = float('nan')
            elif change == 'threads': self.data['resources']['cpu_threads'] = True
            elif change == 'range': self.data['plan_pin']['end_line'] = 999
            elif change == 'scope': self.data['scope'] = ''
            self.save()
            with self.assertRaises((ValueError, KeyError)):
                g.load_task(self.task)
            self.data = original

    def test_candidate_dependency_requires_conditional(self):
        self.data['prerequisites'] = [dict(receipt_id='fixture', sha256='a'*64, status='CANDIDATE')]
        self.save()
        with self.assertRaises(ValueError): g.load_task(self.task)
        self.data['readiness'] = 'CONDITIONAL'; self.save(); self.acknowledge()
        self.assertEqual(self.call('check', '--task', self.task, '--ack', self.ack), 0)

    def test_gpu_route_requires_budget_and_uses_separate_runner(self):
        self.data['compute_route'] = 'GPU_READY'; self.save()
        with self.assertRaises(ValueError): g.load_task(self.task)
        self.data['resources']['gpu'] = dict(device_uuid='GPU-00000000-0000-0000-0000-000000000001',
            lease_id='fixture', vram_gib=2, headroom_gib=2, backend='fixture', dtype='float64', batch_size=2)
        self.save(); self.acknowledge()
        self.assertEqual(self.call('check', '--task', self.task, '--ack', self.ack), 0)
        with self.assertRaisesRegex(ValueError, 'not nested'):
            self.run_command('pass')
        self.assertFalse((self.owned / 'command').exists())

    def test_timeout_and_child_cleanup(self):
        self.data['timeout_s'] = .15; self.save(); self.acknowledge()
        pidfile = self.owned / 'child.pid'
        code = ('import subprocess,sys,time; from pathlib import Path; '
                'p=subprocess.Popen([sys.executable,"-c","import time; time.sleep(20)"]); '
                f'Path({str(pidfile)!r}).write_text(str(p.pid)); time.sleep(20)')
        self.assertEqual(self.run_command(code), 2)
        report = self.receipt(); self.assertEqual(report['status'], 'TIMEOUT')
        self.assertFalse((Path('/proc') / str(report['pid'])).exists())
        child = Path('/proc') / pidfile.read_text() / 'stat'
        self.assertTrue(not child.exists() or child.read_text().rsplit(') ',1)[1].split()[0] == 'Z')

    def test_unjoined_child_refuses_success(self):
        self.acknowledge()
        self.assertEqual(self.run_command('import subprocess,sys; subprocess.Popen([sys.executable,"-c","import time; time.sleep(20)"])'), 2)
        self.assertIn('foreground contract', self.receipt()['reason'])

    def test_legacy_cpu_pool_gets_bounded_defaults(self):
        manifest = self.owned / 'jobs.json'
        manifest.write_text(json.dumps(dict(jobs=[dict(id='pool-fixture',
            command=[sys.executable, '-c', 'pass'], memory_gb=1)])))
        jobs = parallel_jobs.load_jobs(manifest)
        self.assertEqual(jobs[0]['max_log_bytes'], 5 * 1024 * 1024)
        jobs[0]['max_log_bytes'] = True
        manifest.write_text(json.dumps(dict(jobs=jobs)))
        with self.assertRaises(ValueError): parallel_jobs.load_jobs(manifest)

    def test_excess_output_cannot_be_a_clean_pass(self):
        self.acknowledge()
        self.assertEqual(self.run_command('print("x" * 200000)', limit=1024), 2)
        report = self.receipt()
        self.assertEqual(report['status'], 'FAIL'); self.assertTrue(report['log_truncated'])
        self.assertEqual(Path(report['log']).stat().st_size, 1024)

    def test_changed_pin_during_invocation_invalidates_output(self):
        self.acknowledge()
        self.assertEqual(self.run_command(f'from pathlib import Path; Path({str(self.source)!r}).write_text("changed"); print("completed")'), 2)
        self.assertIn('binding changed during command', self.receipt()['reason'])

    def test_explicit_lean_threads_required_before_launch(self):
        self.acknowledge()
        with self.assertRaisesRegex(ValueError, 'explicit -j'):
            self.call('run', '--task', self.task, '--ack', self.ack, '--cwd', self.root,
                      '--out', self.owned / 'command', '--', 'lake', 'env', 'lean', 'x.lean')
        self.assertFalse((self.owned / 'command').exists())

    def test_prior_evidence_and_escaped_output_preserved(self):
        self.acknowledge(); old = self.ack.read_bytes()
        with self.assertRaises(FileExistsError): self.acknowledge()
        self.assertEqual(self.ack.read_bytes(), old)
        with self.assertRaises(ValueError):
            self.call('run', '--task', self.task, '--ack', self.ack, '--cwd', self.root,
                      '--out', self.root / 'escaped', '--', sys.executable, '-c', 'pass')
        self.assertFalse((self.root / 'escaped').exists())
        out = self.owned / 'command'; out.mkdir(); (out / 'receipt.json').write_text('prior')
        with self.assertRaises(FileExistsError): self.run_command('pass')
        self.assertEqual((out / 'receipt.json').read_text(), 'prior')

    def test_checkpoint_stale_route_and_pid_controls(self):
        state = dict(owner='fixture', wave=18, current_route='current', status='RUNNING', jobs=[])
        self.assertEqual(g.checkpoint(state, 'fixture', 18, 'current')['status'], 'CONSISTENT')
        old = dict(state, owner='older-owner', new_window=dict(wave=7), current_route='wave7')
        report = g.checkpoint(old, 'fixture', 18, 'current')
        self.assertEqual(report['status'], 'INCONSISTENT'); self.assertEqual(len(report['errors']), 2)
        self.assertEqual(report['agent_liveness'], 'NOT_ESTABLISHED')
        ticks = (Path('/proc') / str(os.getpid()) / 'stat').read_text().rsplit(') ',1)[1].split()[19]
        state['jobs'] = [dict(task_id='T', status='RUNNING', pid=os.getpid(), start_ticks=ticks)]
        self.assertEqual(g.checkpoint(state, 'fixture', 18, 'current')['status'], 'CONSISTENT')
        state['jobs'][0]['start_ticks'] = '0'
        self.assertEqual(g.checkpoint(state, 'fixture', 18, 'current')['status'], 'INCONSISTENT')
        state['jobs'] = [None]
        self.assertEqual(g.checkpoint(state, 'fixture', 18, 'current')['status'], 'INCONSISTENT')

    def test_sigterm_retains_receipt_and_cleans_owned_child(self):
        self.data['timeout_s'] = 20; self.save(); self.acknowledge()
        out = self.owned / 'command'
        proc = subprocess.Popen([sys.executable, g.__file__, 'run', '--task', str(self.task),
            '--ack', str(self.ack), '--cwd', str(self.root), '--out', str(out), '--',
            sys.executable, '-c', 'import time; time.sleep(20)'], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        try:
            deadline = time.monotonic() + 3
            while time.monotonic() < deadline:
                events = out / 'events.jsonl'
                if events.exists() and events.read_text().strip():
                    pid = json.loads(events.read_text().splitlines()[0])['pid']; break
                time.sleep(.01)
            else: self.fail('no owned child launch recorded')
            proc.send_signal(signal.SIGTERM); _, err = proc.communicate(timeout=3)
            self.assertEqual(proc.returncode, 2, err.decode())
            self.assertEqual(self.receipt()['status'], 'CANCELLED')
            self.assertFalse((Path('/proc') / str(pid)).exists())
        finally:
            if proc.poll() is None: proc.kill(); proc.communicate()


if __name__ == '__main__': unittest.main()
