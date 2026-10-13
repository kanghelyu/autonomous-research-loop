#!/usr/bin/env python3
"""Exercise lease/admission/cleanup with actual CPU subprocesses; no GPU required."""
import fcntl
import hashlib
import json
import os
import signal
import subprocess
import time
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gpu_job as g


class JobTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.args = SimpleNamespace(out=self.root / 'out', lease_dir=self.root / 'locks',
            device='GPU-fixture', task_id='fixture', cwd=self.root, vram_gib=2,
            headroom_gib=2, threads=1, timeout=3,
            command=[sys.executable, '-c', 'print("completed")'])
        self.info = {'status': 'DETECTED', 'devices': [dict(uuid='GPU-fixture',
            name='fixture GPU', total_mib=12288, free_mib=10000, driver='fixture')]}

    def receipt(self):
        return json.loads((self.args.out / 'receipt.json').read_text())

    def test_success_env_and_reuse(self):
        self.args.command = [sys.executable, '-c',
            'import os; print(os.environ["CUDA_VISIBLE_DEVICES"],os.environ["OMP_NUM_THREADS"])']
        with patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 0)
            self.assertEqual((self.args.out / 'command.log').read_text().strip(), 'GPU-fixture 1')
            self.assertEqual(self.receipt()['scientific_acceptance'], 'NOT_DECIDED')
            self.args.out = self.root / 'second'
            self.assertEqual(g.run(self.args), 0)
        self.assertEqual(self.receipt()['status'], 'COMMAND_OK')

    def test_busy_lease_does_not_launch(self):
        self.args.lease_dir.mkdir()
        lockpath = self.args.lease_dir / (hashlib.sha256(self.args.device.encode()).hexdigest() + '.lock')
        with lockpath.open('a+') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with patch.object(g, 'inventory', return_value=self.info):
                self.assertEqual(g.run(self.args), 2)
        self.assertIn('lease busy', self.receipt()['reason'])
        self.assertIsNone(self.receipt()['pid'])
        self.assertTrue(lockpath.exists())

    def test_vram_refusal_and_unknown_device(self):
        self.args.vram_gib = 11
        with patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 2)
        self.assertIn('insufficient', self.receipt()['reason'])
        self.assertIsNone(self.receipt()['pid'])
        self.args.out = self.root / 'unknown'
        self.args.device = 'GPU-other'
        with patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 2)
        self.assertIn('UUID absent', self.receipt()['reason'])

    def test_timeout_cleans_and_releases(self):
        self.args.timeout = .1
        self.args.command = [sys.executable, '-c', 'import time; time.sleep(10)']
        with patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 2)
        report = self.receipt()
        self.assertEqual(report['status'], 'TIMEOUT')
        self.assertFalse((Path('/proc') / str(report['pid'])).exists())
        self.args.out = self.root / 'retry'
        self.args.command = [sys.executable, '-c', 'pass']
        self.args.timeout = 3
        with patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 0)

    def test_orphan_child_fails_foreground_contract(self):
        self.args.command = [sys.executable, '-c',
            'import subprocess,sys; subprocess.Popen([sys.executable,"-c","import time; time.sleep(10)"])']
        with patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 2)
        self.assertIn('foreground contract', self.receipt()['reason'])

    def test_sigterm_cleans_owned_command(self):
        device = 'GPU-00000000-0000-0000-0000-000000000001'
        bindir = self.root / 'bin'; bindir.mkdir()
        fake = bindir / 'nvidia-smi'
        fake.write_text('#!/bin/sh\necho "' + device + ', fixture GPU, 12288, 10000, fixture"\n')
        fake.chmod(0o700)
        env = os.environ.copy(); env['PATH'] = str(bindir) + os.pathsep + env.get('PATH', '')
        command = [sys.executable, str(Path(g.__file__)), '--device', device,
                   '--task-id', 'cancellation-fixture', '--vram-gib', '2', '--timeout', '10',
                   '--out', str(self.args.out), '--lease-dir', str(self.args.lease_dir),
                   '--', sys.executable, '-c', 'import time; time.sleep(20)']
        process = subprocess.Popen(command, env=env, stdout=subprocess.DEVNULL,
                                   stderr=subprocess.PIPE)
        try:
            deadline = time.monotonic() + 3
            while time.monotonic() < deadline:
                try:
                    report = self.receipt()
                    if report['status'] == 'RUNNING':
                        break
                except (OSError, ValueError):
                    pass
                time.sleep(.01)
            else:
                self.fail('helper did not record its running child')
            process.send_signal(signal.SIGTERM)
            _, stderr = process.communicate(timeout=3)
            self.assertEqual(process.returncode, 130, stderr.decode())
            self.assertEqual(self.receipt()['status'], 'CANCELLED')
            self.assertFalse((Path('/proc') / str(report['pid'])).exists())
        finally:
            if process.poll() is None:
                process.kill(); process.communicate()

    def test_excess_output_fails_and_retains_bounded_log(self):
        self.args.max_log_bytes = 1024
        self.args.command = [sys.executable, '-c', 'print("x" * 200000)']
        with patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 2)
        report = self.receipt()
        self.assertEqual(report['status'], 'FAIL')
        self.assertTrue(report['log_truncated'])
        self.assertEqual((self.args.out / 'command.log').stat().st_size, 1024)

    def test_records_gpu_interpreter_binding(self):
        # Advisory record, not a refusal: the binding is visible without blocking a
        # legitimate non-Python or differently-provisioned caller.
        with patch.dict(os.environ, {}, clear=False), \
             patch.object(g, 'inventory', return_value=self.info):
            os.environ.pop('AR_GPU_PYTHON', None)
            self.assertEqual(g.run(self.args), 0)
        self.assertEqual(self.receipt()['interpreter_binding'], 'UNSET')
        self.assertIsNone(self.receipt()['gpu_python_env'])
        self.args.out = self.root / 'bound-match'
        with patch.dict(os.environ, {'AR_GPU_PYTHON': sys.executable}), \
             patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 0)
        self.assertEqual(self.receipt()['interpreter_binding'], 'MATCH')
        self.args.out = self.root / 'bound-other'
        with patch.dict(os.environ, {'AR_GPU_PYTHON': '/opt/other/bin/python3'}), \
             patch.object(g, 'inventory', return_value=self.info):
            self.assertEqual(g.run(self.args), 0)
        self.assertEqual(self.receipt()['interpreter_binding'], 'DIFFERENT')
        self.assertEqual(g.interpreter_binding('/usr/bin/nvcc', '/opt/other/bin/python3'),
                         'NOT_AN_INTERPRETER')

    def test_existing_evidence_preserved(self):
        self.args.out.mkdir()
        evidence = self.args.out / 'receipt.json'
        evidence.write_text('prior evidence')
        with self.assertRaises(FileExistsError):
            g.run(self.args)
        self.assertEqual(evidence.read_text(), 'prior evidence')


if __name__ == '__main__':
    unittest.main()
