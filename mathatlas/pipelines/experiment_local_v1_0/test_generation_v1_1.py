"""Real corpus-engine integration with synthetic data and captured transport bytes."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_generation_v1_1 as runner
import model_transport_v1_0 as transport
from test_retrieval_engine_v1_0 import CorpusFixture


def config(arms=None):
    return {"schema": "mathatlas.generation_config.v1", "run_kind": "DEVELOPMENT_SMOKE",
            "models": ["fixture"], "model_digests": {"fixture": "a" * 64},
            "endpoint": "http://127.0.0.1:11434/api/chat", "route_model": "fixture",
            "rerank_model": "fixture", "arms": arms or ["K0", "K1", "K2", "K2D", "K2D_RR"],
            "seed": 7, "generation_tokens": {"D1": 512, "D2": 1024}, "generation_timeout": 900,
            "max_attempts_total": 3, "route_tokens": 256, "rerank_tokens": 256,
            "component_timeout": 300, "top_k": 2, "pool_k": 3, "item_chars": 480}


class GenerationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        corpus = self.root / "corpus"
        corpus.mkdir()
        self.fixture = CorpusFixture(corpus)
        self.engine = self.fixture.engine()
        self.out = self.root / "run"
        self.tasks = [{"task_id": "SECRET_TASK_LABEL", "question": "Find 1 + 1.", "tier": "D1"}]
        self.domains = [{"id": "algebra", "description": "algebra"}, {"id": "geometry", "description": "geometry"}]
        self.requests, self.checks = [], []
        self.fail_main = False
        self.fail_component = False
        self.finish = "stop"
        self.content = "  ANSWER: 2\n"

    def generate(self, model, prompt, **kwargs):
        def fake(endpoint, raw, headers, timeout):
            body = json.loads(raw)
            self.requests.append({"body": body, "timeout": timeout, "headers": headers})
            if prompt.startswith("Classify"):
                if self.fail_component:
                    raise TimeoutError("SENSITIVE ERROR TEXT")
                answer = '{"domains":[0],"weights":[100],"confidence":95}'
            elif prompt.startswith("You are a retrieval"):
                self.assertIn("e.g. [0, 1]", prompt)
                answer = "[1,0]"
            else:
                if self.fail_main:
                    raise TimeoutError("SENSITIVE ERROR TEXT")
                answer = self.content
            return {"model": model, "message": {"role": "assistant", "content": answer, "thinking": "HIDDEN"},
                    "done": True, "done_reason": self.finish if prompt.startswith("Solve") else "stop",
                    "prompt_eval_count": 10, "eval_count": 5}
        return transport.generate(model, prompt, transport=fake, **kwargs)

    def execute(self, cfg=None, **kwargs):
        return runner.execute(cfg or config(), self.tasks, self.domains, self.engine, self.out,
                              generate_fn=self.generate, model_check=lambda cfg: self.checks.append(1), **kwargs)

    def records(self):
        return [json.loads(path.read_bytes()) for path in (self.out / "checkpoints").glob("*.json")]

    def test_default_dry_run_has_zero_calls_and_no_outputs(self):
        result = self.execute()
        self.assertEqual((result["status"], result["n_expected"], result["model_calls"]), ("DRY_RUN", 5, 0))
        self.assertEqual(self.requests + self.checks, [])
        self.assertFalse(self.out.exists())

    def test_gold_extra_fields_and_nonlocal_config_rejected(self):
        self.tasks[0]["gold"] = "FORBIDDEN"
        with self.assertRaises(ValueError):
            self.execute(run=True, max_new_samples=5)
        self.tasks[0].pop("gold")
        cfg = config()
        cfg["endpoint"] = "https://example.invalid/chat/completions"
        with self.assertRaises(ValueError):
            self.execute(cfg, run=True, max_new_samples=5)
        self.assertEqual(self.requests, [])
        self.assertFalse(self.out.exists())

    def test_real_engine_five_arms_uniform_budgets_and_projection(self):
        self.tasks.append({"task_id": "SECRET_D2", "question": "Prove 1 + 1 = 2.", "tier": "D2"})
        result = self.execute(run=True, max_new_samples=10)
        self.assertEqual((result["status"], result["n_terminal"]), ("COMPLETE", 10))
        self.assertEqual(self.checks, [1])
        self.assertEqual(len(self.requests), 16)  # ten answers, four routes, two reranks
        generations = [r for r in self.requests if r["body"]["messages"][0]["content"].startswith("Solve")]
        self.assertEqual(sorted(r["body"]["options"]["num_predict"] for r in generations), [512] * 5 + [1024] * 5)
        self.assertEqual({r["timeout"] for r in generations}, {900})
        for request in self.requests:
            self.assertNotIn("SECRET", json.dumps(request))
            self.assertNotIn("Authorization", request["headers"])
        surface = json.loads((self.out / "answers.json").read_bytes())
        for row in surface["records"]:
            self.assertEqual(set(row), {"sample_id", "status", "answer"})
            self.assertEqual(row["answer"], self.content)
        for row in self.records():
            final = row["attempts"][-1]
            self.assertIsNone(final["timings"]["verification_ms"])
            self.assertNotIn("HIDDEN", json.dumps(row))
            if row["control"]["arm"] == "K0":
                self.assertEqual(final["component_calls"], [])
                self.assertEqual(final["trace"]["final_ids"], [])
            if row["control"]["arm"] == "K2D_RR":
                self.assertEqual(final["trace"]["reranking"]["metadata"], {"attempts": 1})
                self.assertEqual(final["trace"]["routing"]["status"], "routed")

    def test_partial_and_sealed_resume_generate_zero_new_rows(self):
        self.assertEqual(self.execute(run=True, max_new_samples=2)["status"], "PARTIAL")
        before = len(self.requests)
        self.assertEqual(self.execute(run=True, max_new_samples=0)["n_terminal"], 2)
        self.assertEqual(len(self.requests), before)
        self.assertEqual(self.execute(run=True, max_new_samples=5)["n_terminal"], 5)
        before = len(self.requests)
        self.checks.clear()
        self.assertEqual(self.execute(run=True, max_new_samples=5)["new_samples_this_invocation"], 0)
        self.assertEqual(len(self.requests), before)
        self.assertEqual(self.checks, [])

    def test_config_and_seed_order_drift_rejected_before_calls(self):
        self.execute(run=True, max_new_samples=1)
        before = len(self.requests)
        cfg = config()
        cfg["generation_timeout"] += 1
        with self.assertRaisesRegex(ValueError, "configuration/input"):
            self.execute(cfg, run=True, max_new_samples=5)
        path = self.out / "control.json"
        control = json.loads(path.read_bytes())
        control["plan"].reverse()
        path.write_bytes(runner.canonical(control))
        with self.assertRaisesRegex(ValueError, "plan/order"):
            self.execute(run=True, max_new_samples=5)
        self.assertEqual(len(self.requests), before)

    def test_late_corrupt_partial_checkpoint_fails_before_any_new_call(self):
        self.execute(run=True, max_new_samples=2)
        rows = self.records()
        row = rows[-1]
        row["generation"]["answer"] = "   "
        (self.out / "checkpoints" / (row["sample_id"] + ".json")).write_bytes(runner.canonical(row))
        before = len(self.requests)
        with self.assertRaisesRegex(ValueError, "conflicts"):
            self.execute(run=True, max_new_samples=5)
        self.assertEqual(len(self.requests), before)

    def test_seal_change_rejected_before_inference(self):
        self.execute(config(["K0"]), run=True, max_new_samples=1)
        row = self.records()[0]
        row["generation"]["answer"] = "ANSWER: tampered"
        (self.out / "checkpoints" / (row["sample_id"] + ".json")).write_bytes(runner.canonical(row))
        before = len(self.requests)
        with self.assertRaisesRegex(ValueError, "sealed generation changed"):
            self.execute(config(["K0"]), run=True, max_new_samples=1)
        self.assertEqual(len(self.requests), before)

    def test_generation_failure_resume_reuses_completed_preparation(self):
        cfg = config(["K2D_RR"])
        self.fail_main = True
        with patch.object(self.engine, "prepare", wraps=self.engine.prepare) as prepare:
            result = self.execute(cfg, run=True, max_new_samples=1)
            self.assertEqual(result["status"], "INFRASTRUCTURE_PENDING")
            row = self.records()[0]
            self.assertIsNone(row["generation"])
            self.assertEqual(row["attempts"][-1]["failed_stage"], "generation")
            self.assertGreaterEqual(row["attempts"][-1]["timings"]["generation_ms"], 0)
            self.assertNotIn("SENSITIVE", json.dumps(row))
            self.fail_main = False
            self.assertEqual(self.execute(cfg, run=True, max_new_samples=1)["status"], "COMPLETE")
            self.assertEqual(prepare.call_count, 1)
        row = self.records()[0]
        self.assertTrue(row["attempts"][-1]["preparation_reused"])
        self.assertEqual(row["attempts"][-1]["component_calls"], [])
        self.assertEqual(len(self.requests), 4)

    def test_component_failure_keeps_receipt_without_raw_error(self):
        self.fail_component = True
        self.execute(config(["K2D"]), run=True, max_new_samples=1)
        attempt = self.records()[0]["attempts"][-1]
        receipt = attempt["component_calls"][0]
        self.assertEqual(receipt["purpose"], "routing")
        self.assertEqual(receipt["error"]["error_type"], "TIMEOUT_ERROR")
        self.assertTrue(runner.is_hash(receipt["error"]["request_sha256"]))
        self.assertGreaterEqual(receipt["wall_ms"], 0)
        self.assertIsNone(attempt["timings"]["generation_ms"])
        self.assertNotIn("SENSITIVE", json.dumps(attempt))

    def test_total_attempt_limit_no_silent_zero_score(self):
        self.fail_main = True
        cfg = config(["K0"])
        cfg["max_attempts_total"] = 2
        for _ in range(2):
            self.execute(cfg, run=True, max_new_samples=1)
        before = len(self.requests)
        result = self.execute(cfg, run=True, max_new_samples=1)
        self.assertEqual(result["pending"]["reason"], "total_attempt_limit_reached")
        self.assertEqual(result["n_terminal"], 0)
        self.assertEqual(len(self.requests), before)

    def test_distinct_terminal_statuses_preserved(self):
        for number, (content, finish, status) in enumerate((("", "stop", "empty_output"), ("part", "length", "truncated_output"))):
            self.out = self.root / ("status_" + str(number))
            self.content, self.finish = content, finish
            result = self.execute(config(["K0"]), run=True, max_new_samples=1)
            self.assertEqual(result["counts"], {status: 1})
            self.assertEqual(result["n_terminal"], 1)

    def test_foreign_output_and_input_overlap_rejected(self):
        self.out.mkdir()
        path = self.out / "answers.json"
        path.write_bytes(b"user owned")
        with self.assertRaisesRegex(ValueError, "refusing to adopt"):
            self.execute(run=True, max_new_samples=1)
        self.assertEqual(path.read_bytes(), b"user owned")
        self.out = self.fixture.root
        with self.assertRaisesRegex(ValueError, "overlaps"):
            self.execute(run=True, max_new_samples=1)
        self.assertEqual(self.requests, [])

    def test_orphan_checkpoint_rejected(self):
        self.execute(run=True, max_new_samples=1)
        (self.out / "checkpoints" / "orphan.json").write_bytes(b"{}")
        before = len(self.requests)
        with self.assertRaisesRegex(ValueError, "orphan"):
            self.execute(run=True, max_new_samples=5)
        self.assertEqual(len(self.requests), before)

    def test_route_fallback_contract_and_exact_boolean(self):
        with self.assertRaises(ValueError):
            runner.parse_route('{"abstain":1}', self.domains)
        for raw, reason in (("{\"abstain\":true}", "ROUTER_ABSTAINED"),
                            ('{"domains":[0],"weights":[100],"confidence":20}', "LOW_CONFIDENCE")):
            route = runner.parse_route(raw, self.domains)
            prepared = self.engine.prepare("question", "K2D", route_fn=lambda query: route)
            self.assertEqual(prepared["trace"]["routing"]["reason"], reason)

    def test_result_requires_request_provenance(self):
        result = self.generate("fixture", "Solve question")
        result.pop("request_sha256")
        with self.assertRaises(ValueError):
            runner.validate_result(result)


if __name__ == "__main__":
    unittest.main()
