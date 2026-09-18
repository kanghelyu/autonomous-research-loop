"""Fabricated transport tests; no model, network, real credential, or task files."""
import hashlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model_transport_v1_0 as adapter


def local(content="  ANSWER: 2\n", **extra):
    return {"message": {"role": "assistant", "content": content},
            "done": True, "done_reason": "stop", **extra}


def api(content="ANSWER: 2", finish="stop", **extra):
    return {"choices": [{"index": 0, "message": {"role": "assistant", "content": content},
                         "finish_reason": finish}], **extra}


class TransportTests(unittest.TestCase):
    def invoke(self, response, **kwargs):
        captured = []
        def transport(endpoint, raw, headers, timeout):
            captured.append((endpoint, json.loads(raw), headers, timeout))
            captured_hashes.append(hashlib.sha256(raw).hexdigest())
            return response
        captured_hashes = []
        result = adapter.generate("fixture-model", "Find 1 + 1.", transport=transport, **kwargs)
        self.assertEqual(len(captured), 1)
        self.assertGreaterEqual(result["wall_ms"], 0)
        self.assertEqual(result["request_sha256"], captured_hashes[0])
        return result, captured[0]

    def invoke_api(self, response, **kwargs):
        with patch.dict(adapter.os.environ, {"MATHATLAS_API_KEY": "FAKE_TEST_ONLY"}):
            return self.invoke(response, lane="api", endpoint="https://example.invalid/v1/chat/completions",
                               external_authorized=True, **kwargs)

    def test_local_preserves_answer_and_never_reads_api_environment(self):
        with patch.object(adapter.os.environ, "get", side_effect=AssertionError("local read credentials")):
            result, (_, body, headers, timeout) = self.invoke(local(), max_tokens=512, seed=7)
        self.assertEqual(result["answer"], "  ANSWER: 2\n")
        self.assertEqual(result["status"], "completed")
        self.assertEqual(body, {"model": "fixture-model", "messages": [{"role": "user", "content": "Find 1 + 1."}],
                                "stream": False, "options": {"temperature": 0, "seed": 7, "num_predict": 512}})
        self.assertNotIn("Authorization", headers)
        self.assertEqual(timeout, 900)

    def test_missing_metadata_stays_null(self):
        for response, lane in (({"message": {"content": "2"}}, "local"),
                               ({"choices": [{"message": {"content": "2"}}]}, "api")):
            with self.subTest(lane=lane):
                result, _ = self.invoke(response) if lane == "local" else self.invoke_api(response)
                for key in ("actual_model", "finish_reason", "prompt_tokens", "completion_tokens",
                            "total_tokens", "total_duration_ns", "load_duration_ns",
                            "prompt_eval_duration_ns", "eval_duration_ns"):
                    self.assertIsNone(result[key], key)

    def test_json_format_is_explicit_local_component_only(self):
        _, (_, body, _, _) = self.invoke(local("[]"), json_output=True)
        self.assertEqual(body["format"], "json")
        for value in (1, None, "json"):
            with self.assertRaises(adapter.GenerationError):
                self.invoke(local(), json_output=value)
        with self.assertRaises(adapter.GenerationError):
            self.invoke_api(api(), json_output=True)

    def test_metadata_and_visible_content_only(self):
        response = local(model="actual", prompt_eval_count=10, eval_count=3, total_duration=99,
                         load_duration=1, prompt_eval_duration=20, eval_duration=78)
        response["message"].update(thinking="HIDDEN_LOCAL", reasoning_content="HIDDEN_API")
        result, _ = self.invoke(response)
        self.assertEqual((result["prompt_tokens"], result["completion_tokens"], result["total_tokens"]), (10, 3, 13))
        self.assertEqual(result["actual_model"], "actual")
        self.assertEqual(result["eval_duration_ns"], 78)
        self.assertNotIn("HIDDEN", json.dumps(result))
        result, _ = self.invoke_api(api(model="actual-api", usage={"prompt_tokens": 4, "completion_tokens": 2, "total_tokens": 6}))
        self.assertEqual((result["prompt_tokens"], result["completion_tokens"], result["total_tokens"]), (4, 2, 6))
        self.assertEqual(result["actual_model"], "actual-api")

    def test_empty_never_uses_reasoning_fallback(self):
        for content in (None, "", " \n"):
            response = local(content)
            response["message"]["thinking"] = "PRIVATE_HIDDEN_ANSWER"
            response["message"]["reasoning_content"] = "PRIVATE_HIDDEN_ANSWER"
            result, _ = self.invoke(response)
            self.assertEqual(result["status"], "empty_output")
            self.assertEqual(result["answer"], "" if content is None else content)
            self.assertNotIn("PRIVATE", json.dumps(result))

    def test_termination_is_not_collapsed_to_completed(self):
        for content in ("partial", ""):
            result, _ = self.invoke(local(content, done_reason="length"))
            self.assertEqual(result["status"], "truncated_output")
            result, _ = self.invoke_api(api(content, finish="length"))
            self.assertEqual(result["status"], "truncated_output")
        result, _ = self.invoke_api(api(None, finish="content_filter"))
        self.assertEqual(result["status"], "refused")
        response = api(None)
        response["choices"][0]["message"]["refusal"] = "Cannot fulfill."
        result, _ = self.invoke_api(response)
        self.assertEqual(result["status"], "refused")
        self.assertEqual(result["answer"], "")

    def test_malformed_envelopes_raise_protocol_not_empty(self):
        malformed = [None, [], {}, {"error": "SENSITIVE_ERROR"}, local(done=False), local(done=1),
                     local([], done_reason="stop"), local(eval_count=True), local(eval_count=-1),
                     local(total_duration=3.5), local(model=4), local(done_reason="tool_calls"),
                     {"message": {"thinking": "secret"}}, {"message": {"role": "user", "content": "2"}},
                     {"message": {"content": "2", "tool_calls": [{"function": "run"}]}},
                     {"message": {"content": "2", "refusal": True}}]
        for response in malformed:
            with self.subTest(response=response), self.assertRaises(adapter.GenerationError) as caught:
                self.invoke(response)
            self.assertEqual(caught.exception.error_type, "PROTOCOL_ERROR")
            self.assertFalse(caught.exception.delivery_unknown)
        api_bad = [{"choices": []}, {"choices": [None]}, {"choices": [{"message": {"content": "2"}}] * 2},
                   api(usage=[]), api(usage={"prompt_tokens": True}), api(finish="tool_calls"),
                   {"choices": [{"index": True, "message": {"content": "2"}}]}]
        for response in api_bad:
            with self.subTest(response=response), self.assertRaises(adapter.GenerationError) as caught:
                self.invoke_api(response)
            self.assertEqual(caught.exception.error_type, "PROTOCOL_ERROR")

    def test_external_requires_exact_authorization_before_key_access(self):
        for authorization in (False, None, 1, "true"):
            with patch.object(adapter.os.environ, "get", side_effect=AssertionError("read before authorization")):
                with self.assertRaises(adapter.GenerationError) as caught:
                    adapter.generate("fixture", "question", lane="api", endpoint="https://example.invalid/v1/chat/completions",
                                     external_authorized=authorization, transport=lambda *args: self.fail("sent unauthorized request"))
            self.assertEqual(caught.exception.error_type, "AUTHORIZATION_REQUIRED")

    def test_missing_or_invalid_key_does_not_send(self):
        for key in (None, "", " \n", "FAKE\rHEADER"):
            with patch.object(adapter.os.environ, "get", return_value=key), self.assertRaises(adapter.GenerationError) as caught:
                adapter.generate("fixture", "question", lane="api", endpoint="https://example.invalid/v1/chat/completions",
                                 external_authorized=True, transport=lambda *args: self.fail("sent without key"))
            self.assertEqual(caught.exception.error_type, "CREDENTIALS_MISSING_OR_INVALID")

    def test_api_key_is_only_in_header_and_errors_are_redacted(self):
        result, (_, body, headers, _) = self.invoke_api(api())
        self.assertEqual(headers["Authorization"], "Bearer FAKE_TEST_ONLY")
        self.assertNotIn("FAKE_TEST_ONLY", json.dumps(body))
        self.assertNotIn("FAKE_TEST_ONLY", json.dumps(result))
        calls = []
        def explode(*args):
            calls.append(1)
            hashes.append(hashlib.sha256(args[1]).hexdigest())
            raise RuntimeError("secretkey=FAKE_TEST_ONLY privateprompt")
        hashes = []
        with patch.dict(adapter.os.environ, {"MATHATLAS_API_KEY": "FAKE_TEST_ONLY"}):
            with self.assertRaises(adapter.GenerationError) as caught:
                adapter.generate("fixture", "privateprompt", lane="api", endpoint="https://example.invalid/v1/chat/completions",
                                 external_authorized=True, transport=explode)
        self.assertEqual(len(calls), 1)
        self.assertEqual(caught.exception.error_type, "TRANSPORT_ERROR")
        self.assertTrue(caught.exception.delivery_unknown)
        self.assertNotIn("FAKE", str(caught.exception))
        self.assertIsNone(caught.exception.__context__)
        self.assertEqual(caught.exception.request_sha256, hashes[0])

    def test_http_timeout_protocol_failures_are_distinct_without_retries(self):
        failures = [(urllib.error.HTTPError("https://secret.invalid", 429, "secret", {}, None), "HTTP_ERROR", 429, False),
                    (TimeoutError("secret"), "TIMEOUT_ERROR", None, True),
                    (adapter.ProtocolError("secret"), "PROTOCOL_ERROR", None, False)]
        for failure, error_type, status, unknown in failures:
            calls = []
            def explode(*args):
                calls.append(1)
                raise failure
            with self.subTest(error_type=error_type), self.assertRaises(adapter.GenerationError) as caught:
                adapter.generate("fixture", "question", transport=explode)
            self.assertEqual(len(calls), 1)
            self.assertEqual(caught.exception.error_type, error_type)
            self.assertEqual(caught.exception.status, status)
            self.assertEqual(caught.exception.http_status, status)
            self.assertEqual(caught.exception.delivery_unknown, unknown)
            self.assertNotIn("secret", str(caught.exception))
            self.assertGreaterEqual(caught.exception.wall_ms, 0)

    def test_bad_configuration_rejected_before_transport(self):
        variants = [{"lane": "other"}, {"endpoint": "http://example.invalid/api/chat"},
                    {"endpoint": "http://127.0.0.1:11434/api/chat?key=SECRET"},
                    {"endpoint": "http://user:SECRET@127.0.0.1:11434/api/chat"},
                    {"endpoint": "http://127.0.0.1:70000/api/chat"},
                    {"lane": "api", "endpoint": "http://example.invalid/v1/chat/completions"},
                    {"lane": "api", "endpoint": "https://example.invalid/not-completions"},
                    {"max_tokens": True}, {"max_tokens": 0}, {"timeout": float("nan")}, {"seed": True}]
        for kwargs in variants:
            with self.subTest(kwargs=kwargs), self.assertRaises(adapter.GenerationError) as caught:
                adapter.generate("fixture", "question", transport=lambda *args: self.fail("sent invalid request"), **kwargs)
            self.assertEqual(caught.exception.error_type, "CONFIGURATION_ERROR")
            self.assertNotIn("SECRET", str(caught.exception))

    def test_default_transport_has_no_proxies_or_redirects(self):
        # Reuse the tested judge HTTP primitive instead of maintaining another client.
        self.assertIs(adapter.post_json, __import__("safe_judge_v1_0").post_json)
        with patch("safe_judge_v1_0.urllib.request.build_opener") as build:
            handle = build.return_value.open.return_value.__enter__.return_value
            handle.read.return_value = json.dumps(local()).encode()
            result = adapter.generate("fixture", "question")
        self.assertEqual(result["status"], "completed")
        handlers = build.call_args.args
        self.assertEqual(handlers[0].proxies, {})
        with self.assertRaises(ValueError):
            handlers[1].redirect_request(None, None, None, None, None, None)


if __name__ == "__main__":
    unittest.main()
