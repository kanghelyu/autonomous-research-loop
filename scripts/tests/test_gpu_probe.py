#!/usr/bin/env python3
"""No CUDA dependency; check real failure/readiness boundaries with subprocess fixtures."""
import contextlib
import io
import json
import os
import shlex
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gpu_probe as g


class ProbeTests(unittest.TestCase):
    def test_inventory(self):
        p = subprocess.CompletedProcess([], 0, 'GPU-test, Example GPU, 12288, 10000, 595.99.02\n', '')
        with patch.object(g.subprocess, 'run', return_value=p):
            self.assertEqual(g.inventory()['devices'][0]['free_mib'], 10000)

    def test_unavailable_and_invalid_inventory(self):
        with patch.object(g.subprocess, 'run', side_effect=FileNotFoundError('missing')):
            self.assertEqual(g.inventory()['status'], 'UNAVAILABLE')
        p = subprocess.CompletedProcess([], 0, 'GPU-test, GPU, 12, 13, driver\n', '')
        with patch.object(g.subprocess, 'run', return_value=p):
            self.assertEqual(g.inventory()['status'], 'UNAVAILABLE')

    def test_probe_timeout(self):
        with patch.object(g.subprocess, 'run', side_effect=subprocess.TimeoutExpired('probe', 1)):
            self.assertEqual(g.probe(sys.executable)['status'], 'PROBE_FAILED')

    def test_smoke_readiness_and_preservation(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / 'receipt.json'
            with patch.object(g, 'inventory', return_value={'status': 'DETECTED', 'devices': []}), \
                 patch.object(g, 'probe', return_value={'results': [{'status': 'INSTALLED_UNTESTED'}]}), \
                 contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(g.main(['--smoke', '--out', str(out)]), 2)
            self.assertEqual(json.loads(out.read_text())['scientific_acceptance'], 'NOT_DECIDED')
            before = out.read_bytes()
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                g.main(['--out', str(out)])
            self.assertEqual(out.read_bytes(), before)
            with patch.object(g, 'inventory', return_value={'status': 'DETECTED', 'devices': []}), \
                 patch.object(g, 'probe', return_value={'results': [{'status': 'CUDA_SMOKE_OK'}]}), \
                 contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(g.main(['--smoke']), 0)

    def test_invalid_timeout(self):
        for value in ['nan', 'inf', '0', '-1']:
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                g.main(['--timeout', value])

    def test_interpreter_binding_and_receipt_source(self):
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop('AR_GPU_PYTHON', None)
            self.assertEqual(g.resolve_python(None), (sys.executable, 'sys.executable'))
            self.assertEqual(g.resolve_python('/explicit/python'), ('/explicit/python', 'flag'))
            os.environ['AR_GPU_PYTHON'] = '/bound/python'
            self.assertEqual(g.resolve_python(None), ('/bound/python', 'AR_GPU_PYTHON'))
            # An explicit flag still wins over the host-wide binding.
            self.assertEqual(g.resolve_python('/explicit/python'), ('/explicit/python', 'flag'))
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / 'bound.json'
            with patch.dict(os.environ, {'AR_GPU_PYTHON': '/bound/python'}), \
                 patch.object(g, 'inventory', return_value={'status': 'DETECTED', 'devices': []}), \
                 patch.object(g, 'probe', return_value={'results': []}) as probed, \
                 contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(g.main(['--out', str(out)]), 0)
            probed.assert_called_once_with('/bound/python', 'auto', False, 30)
            report = json.loads(out.read_text())
            self.assertEqual(report['interpreter_source'], 'AR_GPU_PYTHON')
            self.assertEqual(report['python'], '/bound/python')

    def test_malformed_backend_response(self):
        for payload in ('[]', '{}', '{"results":[null]}', ''):
            p = subprocess.CompletedProcess([], 0, payload, '')
            with patch.object(g.subprocess, 'run', return_value=p):
                self.assertEqual(g.probe(sys.executable)['status'], 'PROBE_FAILED')

    def test_real_absent_backend(self):
        if os.name != 'posix':
            self.skipTest('isolated shell interpreter fixture requires POSIX')
        # -S hides site packages; this exercises the actual child protocol.
        with tempfile.TemporaryDirectory() as d:
            wrapper = Path(d) / 'python'
            wrapper.write_text('#!/bin/sh\nexec ' + shlex.quote(sys.executable) + ' -S "$@"\n')
            wrapper.chmod(0o700)
            report = g.probe(str(wrapper))
            self.assertEqual([r['status'] for r in report['results']], ['NOT_INSTALLED'] * 2)


if __name__ == '__main__':
    unittest.main()
