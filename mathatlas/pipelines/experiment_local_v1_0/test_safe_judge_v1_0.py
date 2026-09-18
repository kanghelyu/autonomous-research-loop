"""Synthetic privacy/transport integration regressions; never calls a model."""
from argparse import Namespace
from contextlib import contextmanager
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import runpy
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import safe_judge_v1_0 as judge
from blind_packet_v1_0 import build_blind_packet, text_sha256
from rerank_core_v1_1 import atomic_json, canonical, digest

GOOD = {"correctness": 4, "completeness": 2, "abstain": False}


def package(root, n=1):
    directory = root / "public"
    directory.mkdir()
    rows = [{"blind_id": "blind" + str(i), "question": "Prove 1+1=2.", "answer": "By addition, 1+1=2."} for i in range(n)]
    raw = b"".join(canonical(row) for row in rows)
    (directory / "packets.jsonl").write_bytes(raw)
    atomic_json(directory / "manifest.json", {"schema": judge.SCHEMA, "data_scope": "PUBLIC_AUTHORIZED",
        "package_id": "opaque-package", "records_file": "packets.jsonl", "n_records": n,
        "packets_sha256": hashlib.sha256(raw).hexdigest()})
    return directory


def args_for(root, packet, **kwargs):
    values = dict(packet_dir=packet, output_dir=root / "judge", endpoint="http://127.0.0.1:11434/api/chat",
                  lane="local", model="fixture-model", max_tokens=300, timeout=10, max_new_rows=99, send=True)
    values.update(kwargs)
    return Namespace(**values)


def response(result=GOOD):
    return {"message": {"content": json.dumps(result), "thinking": "NEVER_READ_HIDDEN"},
            "done_reason": "stop", "eval_count": 12}


@contextmanager
def receiver(redirect=False):
    captured = []
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *unused):
            pass

        def do_POST(self):
            captured.append(self.rfile.read(int(self.headers["Content-Length"])))
            if redirect:
                self.send_response(307)
                self.send_header("Location", "https://example.invalid/forbidden")
                self.end_headers()
                return
            payload = canonical(response())
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        yield "http://127.0.0.1:" + str(server.server_port) + "/api/chat", captured
    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)


class ContractTests(unittest.TestCase):
    def test_legacy_entrypoint_retired_or_deliberately_not_shared(self):
        legacy = Path(__file__).with_name("score_d2_api_v2_0.py")
        if not legacy.exists():
            # Clean source exports intentionally exclude the unsafe historical
            # implementation. The full local workspace still tests its hard stop.
            manifest = json.loads((Path(__file__).resolve().parents[2] / "share_manifest.json").read_bytes())
            self.assertNotIn("pipelines/experiment_local_v1_0/score_d2_api_v2_0.py", manifest["files"])
            return
        native_open = open
        def guarded(path, *args, **kwargs):
            if str(path).endswith(("tasks.jsonl", "botapi.txt", "apikeys.txt")):
                self.fail("legacy entrypoint read task or credential data")
            return native_open(path, *args, **kwargs)
        with patch("builtins.open", guarded), self.assertRaisesRegex(SystemExit, "RETIRED_UNSAFE_SCORER"):
            runpy.run_path(str(legacy), run_name="__main__")

    def test_score_parser_rejects_ambiguous_values(self):
        self.assertEqual(judge.parse_judgment(json.dumps(GOOD)), GOOD)
        self.assertTrue(judge.parse_judgment('{"correctness":null,"completeness":null,"abstain":true}')["abstain"])
        for raw in ('{"correctness":true,"completeness":2,"abstain":false}',
                    '{"correctness":4.0,"completeness":2,"abstain":false}',
                    '{"correctness":4,"correctness":0,"completeness":2,"abstain":false}',
                    '{"correctness":4,"completeness":2,"abstain":true}',
                    '{"correctness":4,"completeness":2,"abstain":false,"gold":0}',
                    'C:4 P:2', json.dumps(GOOD) + ' trailing'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                judge.parse_judgment(raw)

    def test_projection_ignores_extra_in_memory_fields(self):
        row = {"question": "Q", "answer": "A", "gold": "GOLD_SENTINEL", "arm": "ARM_SENTINEL",
               "model": "MODEL_SENTINEL", "blind_id": "ID_SENTINEL"}
        body = canonical(judge.make_request(row, "judge", "api", 300))
        for token in (b"GOLD_SENTINEL", b"ARM_SENTINEL", b"MODEL_SENTINEL", b"ID_SENTINEL"):
            self.assertNotIn(token, body)
        self.assertEqual(json.loads(json.loads(body)["messages"][1]["content"]), {"question": "Q", "answer": "A"})

    def test_unapproved_or_modified_packet_fails_before_transport(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = package(root)
            (packet / "packets.jsonl").write_bytes(b'{"gold":"SECRET"}\n')
            with self.assertRaises(ValueError):
                judge.execute(args_for(root, packet), transport=lambda *unused: self.fail("network called"))
            self.assertFalse((root / "judge").exists())

    def test_endpoint_rules(self):
        for endpoint, lane in (("https://example.invalid/api/chat", "local"),
                               ("http://example.invalid/chat", "api"),
                               ("https://user:password@example.invalid/chat", "api"),
                               ("https://example.invalid/chat?key=secret", "api")):
            with self.assertRaises(ValueError):
                judge.validate_endpoint(endpoint, lane)

    def test_terminal_checkpoint_cross_checks(self):
        item = {"blind_id": "b", "request_sha256": "q"}
        record = {**item, "spec_id": "s", "status": "SCORED", "judgment": GOOD,
                  "attempts": [{"status": "PARSED"}]}
        judge.validate_record(record, item, "s")
        for bad in ({**record, "status": "ABSTAIN"},
                    {**item, "spec_id": "s", "status": "JUDGE_OUTPUT_FAILED", "attempts": []},
                    {**record, "attempts": [{"status": "PARSE_FAILED"}]},
                    {**record, "status": "PENDING"}):
            with self.assertRaises(ValueError):
                judge.validate_record(bad, item, "s")

    def test_missing_service_fields_are_protocol_errors(self):
        for envelope in ({}, {"message": {}}, {"choices": []}, {"error": "quota"},
                         {"message": {"content": []}}):
            with self.assertRaises(judge.ProtocolError):
                judge.unpack_response(envelope, "local")


class IntegrationTests(unittest.TestCase):
    def test_api_serialized_body_key_redaction_and_keyless_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = package(root)
            args = args_for(root, packet, lane="api", endpoint="https://example.invalid/chat")
            captured = []
            def transport(endpoint, body, headers, timeout):
                captured.append((body, dict(headers)))
                return {"choices": [{"message": {"content": json.dumps(GOOD), "reasoning_content": "HIDDEN_API_SENTINEL"},
                                     "finish_reason": "stop"}], "usage": {"completion_tokens": 12}}
            with patch.dict(judge.os.environ, {"MATHATLAS_API_KEY": "SYNTHETIC_TEST_KEY"}):
                result = judge.execute(args, transport=transport)
            self.assertEqual(result["counts"], {"SCORED": 1})
            self.assertEqual(captured[0][1]["Authorization"], "Bearer SYNTHETIC_TEST_KEY")
            request = json.loads(captured[0][0])
            self.assertEqual(set(request), {"model", "messages", "temperature", "max_tokens"})
            self.assertEqual(set(json.loads(request["messages"][1]["content"])), {"question", "answer"})
            for path in (root / "judge").glob("*.json"):
                contents = path.read_bytes()
                self.assertNotIn(b"SYNTHETIC_TEST_KEY", contents)
                self.assertNotIn(b"HIDDEN_API_SENTINEL", contents)
            args.max_new_rows = 0
            with patch.dict(judge.os.environ, {"MATHATLAS_API_KEY": ""}):
                self.assertEqual(judge.execute(args, transport=lambda *unused: self.fail("network on resume"))["new_rows_this_invocation"], 0)

    def test_builder_to_real_receiver_end_to_end(self):
        with tempfile.TemporaryDirectory() as tmp, receiver() as (endpoint, captured):
            root = Path(tmp)
            tasks = [{"task_id": "private-task-id", "question": "Prove 1+1=2.", "gold": "GOLD_SENTINEL"}]
            answers = [{"run_id": "private-run-id", "task_id": "private-task-id", "model": "GENERATOR_SENTINEL",
                        "arm": "ARM_SENTINEL", "answer": "By addition, 1+1=2.", "notes": "PRIVATE_NOTES"}]
            auth = {"private-run-id": {"external_allowed": True,
                    "question_sha256": text_sha256(tasks[0]["question"]), "answer_sha256": text_sha256(answers[0]["answer"])}}
            build_blind_packet(tasks, answers, auth, public_dir=root / "public", private_dir=root / "private")
            result = judge.execute(args_for(root, root / "public", endpoint=endpoint))
            self.assertEqual(result["counts"], {"SCORED": 1})
            self.assertEqual(len(captured), 1)
            for sentinel in (b"GOLD_SENTINEL", b"GENERATOR_SENTINEL", b"ARM_SENTINEL", b"PRIVATE_NOTES", b"private-run-id", b"private-task-id"):
                self.assertNotIn(sentinel, captured[0])

    def test_dry_run_no_key_no_network_no_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = package(root)
            result = judge.execute(args_for(root, packet, send=False, lane="api", endpoint="https://example.invalid/chat"),
                                   transport=lambda *unused: self.fail("network called"))
            self.assertEqual(result["requests_sent"], 0)
            self.assertEqual(result["status"], "DRY_RUN")
            self.assertFalse((root / "judge").exists())

    def test_actual_http_body_has_only_projection_and_no_private_reads(self):
        with tempfile.TemporaryDirectory() as tmp, receiver() as (endpoint, captured):
            root = Path(tmp)
            packet = package(root)
            private = root / "private"
            private.mkdir()
            (private / "gold.json").write_text('{"gold":"GOLD_SENTINEL"}', encoding="utf-8")
            native_open = Path.open
            def guarded(path, *args, **kwargs):
                if private == path or private in path.parents:
                    self.fail("judge opened private data")
                return native_open(path, *args, **kwargs)
            with patch.object(Path, "open", guarded):
                result = judge.execute(args_for(root, packet, endpoint=endpoint))
            self.assertEqual(result["counts"], {"SCORED": 1})
            self.assertEqual(len(captured), 1)
            data = json.loads(json.loads(captured[0])["messages"][1]["content"])
            self.assertEqual(set(data), {"question", "answer"})
            self.assertNotIn(b"blind0", captured[0])
            self.assertNotIn(b"GOLD_SENTINEL", captured[0])
            for path in (root / "judge").glob("*.json"):
                self.assertNotIn("NEVER_READ_HIDDEN", path.read_text())
            seal = (root / "judge" / "seal.json").read_bytes()
            resumed = judge.execute(args_for(root, packet, endpoint=endpoint, max_new_rows=0),
                                    transport=lambda *unused: self.fail("resume called network"))
            self.assertEqual(resumed["new_rows_this_invocation"], 0)
            self.assertEqual((root / "judge" / "seal.json").read_bytes(), seal)

    def test_partial_resume_and_config_binding(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = package(root, 2)
            args = args_for(root, packet, max_new_rows=1)
            result = judge.execute(args, transport=lambda *unused: response())
            self.assertEqual(result["status"], "PARTIAL")
            self.assertFalse((root / "judge" / "seal.json").exists())
            with self.assertRaises(ValueError):
                judge.execute(args_for(root, packet, max_tokens=301), transport=lambda *unused: self.fail("network called"))
            self.assertEqual(judge.execute(args, transport=lambda *unused: response())["status"], "COMPLETE")

    def test_transport_pending_is_not_low_score(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = package(root)
            args = args_for(root, packet)
            with self.assertRaises(RuntimeError):
                judge.execute(args, transport=lambda *unused: (_ for _ in ()).throw(TimeoutError()))
            record = json.loads((root / "judge" / (digest("blind0")[:24] + ".json")).read_text())
            self.assertEqual(record["status"], "PENDING")
            self.assertNotIn("judgment", record)
            self.assertTrue(record["attempts"][0]["delivery_unknown"])
            self.assertEqual(judge.execute(args, transport=lambda *unused: response())["counts"], {"SCORED": 1})

    def test_seal_tampering_fails_before_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = package(root)
            args = args_for(root, packet)
            judge.execute(args, transport=lambda *unused: response())
            path = root / "judge" / (digest("blind0")[:24] + ".json")
            changed = json.loads(path.read_bytes())
            changed["judgment"]["correctness"] = 0
            atomic_json(path, changed)
            with self.assertRaises(ValueError):
                judge.execute(args, transport=lambda *unused: self.fail("network called"))

    def test_provider_error_envelope_leaves_pending(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            packet = package(root)
            with self.assertRaises(RuntimeError):
                judge.execute(args_for(root, packet), transport=lambda *unused: {"error": "quota"})
            record = json.loads((root / "judge" / (digest("blind0")[:24] + ".json")).read_bytes())
            self.assertEqual(record["status"], "PENDING")
            self.assertEqual(len(record["attempts"]), 1)
            self.assertEqual(record["attempts"][0]["status"], "PROTOCOL_INTERRUPTED")

    def test_parse_failure_and_abstain_are_not_incorrect(self):
        for result, expected in (({"bad": "output"}, "JUDGE_OUTPUT_FAILED"),
                                 ({"correctness": None, "completeness": None, "abstain": True}, "ABSTAIN")):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                packet = package(root)
                summary = judge.execute(args_for(root, packet), transport=lambda *unused: response(result))
                self.assertEqual(summary["counts"], {expected: 1})
                self.assertFalse(summary["goal_evidence"])

    def test_redirect_does_not_forward_payload(self):
        with tempfile.TemporaryDirectory() as tmp, receiver(redirect=True) as (endpoint, captured):
            root = Path(tmp)
            packet = package(root)
            with self.assertRaises(RuntimeError):
                judge.execute(args_for(root, packet, endpoint=endpoint))
            self.assertEqual(len(captured), 1)


if __name__ == "__main__":
    unittest.main()
