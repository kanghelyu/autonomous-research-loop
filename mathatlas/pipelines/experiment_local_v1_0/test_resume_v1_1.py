import json
import tempfile
import unittest
from argparse import Namespace
from unittest.mock import patch
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rerank_core_v1_1 import parse_ids, metrics, validate_cached, atomic_json, RunLock
from analysis_core_v1_1 import paired_cluster_interval, join_scores
from d1_matcher_v1_1 import d1_match, public_judge_payload
import run_rerank_ablation_v1_1 as runner
from summarize_rerank_v1_1 import compare
from scoring_fixtures_v1_1 import CASES


class RankingTests(unittest.TestCase):
    def test_same_pool_comparison_complete_only(self):
        rows = [{"qid": "q", "src": "tasks", "candidates": list(range(20)), "rel": [19]}]
        with self.assertRaises(ValueError):
            compare(rows, {})
        record = {"ranked": [19] + list(range(7)), "fallback": False, "wall_ms": 12,
                  "attempts": [{"status": "PARSED", "metadata": {"done_reason": "stop", "eval_count": 20}}]}
        result = compare(rows, {"q": record})
        self.assertEqual(result["subsets"]["ALL"]["delta"]["ndcg"], 1)
        self.assertEqual(result["rerank_wall_ms"]["p95_nearest_rank"], 12)
        self.assertEqual(result["tokens"]["prompt_eval_count"]["observed_attempts"], 0)
        self.assertFalse(result["goal_evidence"])

    def test_valid_formats(self):
        expected = list(range(8))
        for raw in (json.dumps(expected), json.dumps({"ids": expected}), "```json\n" + json.dumps(expected) + "\n```"):
            self.assertEqual(parse_ids(raw), expected)

    def test_invalid_rankings(self):
        for obj in ([0]*8, [0], [True]+list(range(1,8)), [0.5]+list(range(1,8)), [20]+list(range(1,8)), ["0"]+list(range(1,8))):
            with self.subTest(obj=obj), self.assertRaises(ValueError): parse_ids(json.dumps(obj))
        with self.assertRaises(ValueError): parse_ids("Scratch [7] then [0,1,2,3,4,5,6,7]")

    def test_metric_at_k_and_bounds(self):
        self.assertEqual(metrics(list(range(20)), [19])["recall"], 0)
        self.assertEqual(metrics(list(range(8)), [0])["ndcg"], 1)
        with self.assertRaises(ValueError): metrics([0]*8, [0])

    def test_checkpoint_and_lock(self):
        row = {"request_id": "a", "ranked": list(range(8)), "fallback": False}
        self.assertEqual(validate_cached(row, "a", list(range(20))), row)
        with self.assertRaises(ValueError): validate_cached(row, "b", list(range(20)))
        with tempfile.TemporaryDirectory() as directory:
            with RunLock(directory):
                with self.assertRaises(FileExistsError):
                    with RunLock(directory): pass
                dest = Path(directory)/"row.json"
                atomic_json(dest, row)
                self.assertEqual(json.loads(dest.read_text()), row)


class AnalysisTests(unittest.TestCase):
    def test_task_order_invariance(self):
        left = {"b": 1, "a": 0, "c": 1}
        right = {"a": 1, "c": 0, "b": 0}
        family = {"a": "x", "b": "x", "c": "y"}
        first = paired_cluster_interval(left, right, family, draws=200)
        self.assertEqual(first, paired_cluster_interval(dict(reversed(list(left.items()))), right, family, draws=200))
        self.assertAlmostEqual(first["mean"], 1/3)

    def test_unequal_cluster_ratio(self):
        left = {str(i): int(i<9) for i in range(10)}
        right = {str(i): int(i==9) for i in range(10)}
        result = paired_cluster_interval(left, right, {str(i): "a" if i<9 else "b" for i in range(10)}, draws=500)
        self.assertEqual(result["mean"], .8)
        self.assertEqual(result["lb95"], -1)
        self.assertEqual(result["ub95"], 1)

    def test_coverage_rejected(self):
        with self.assertRaises(ValueError):
            join_scores([{"task_id":"t", "tier":"D1"}], [{"run_id":"x", "task_id":"t", "tier":"D1", "model":"m", "arm":"K0"}], [])


class ResumeTests(unittest.TestCase):
    def setup_run(self, directory):
        ids = [str(i) for i in range(20)]
        pools = {"pool_id":"fixed", "rows":[{"qid":str(i), "query":"q", "rel":["0"], "src":"tasks", "candidates":ids} for i in range(2)]}
        cards = [{"card_id":i, "statement":"text"} for i in ids]
        args = Namespace(models="qwen2.5:7b", output_dir=Path(directory), root=Path(directory),
                         encoder_dir=Path(directory), pools_only=False, ollama="http://127.0.0.1:11434",
                         timeout=300, api_endpoint="https://example.invalid", max_new_rows=1)
        return args, pools, cards

    def test_partial_resume_zero_new_calls(self):
        with tempfile.TemporaryDirectory() as directory:
            args, pools, cards = self.setup_run(directory)
            with patch.object(runner, "materialize_pools", return_value=(pools,cards)), patch.object(runner, "http_json", return_value={"models":[{"name":"qwen2.5:7b", "digest":"fixed"}]}), patch.object(runner, "request_ranking", return_value=("[0,1,2,3,4,5,6,7]", {})) as request:
                runner.execute(args)
                self.assertEqual(request.call_count, 1)
                args.max_new_rows = None
                runner.execute(args)
                self.assertEqual(request.call_count, 2)
                runner.execute(args)
                self.assertEqual(request.call_count, 2)
            report = json.loads(next(Path(directory).glob("models/*/summary.json")).read_text())
            self.assertEqual(report["status"], "COMPLETE")
            self.assertEqual(report["new_rows_this_invocation"], 0)

    def test_infrastructure_failure_stays_pending(self):
        with tempfile.TemporaryDirectory() as directory:
            args, pools, cards = self.setup_run(directory)
            with patch.object(runner, "materialize_pools", return_value=(pools,cards)), patch.object(runner, "http_json", return_value={"models":[{"name":"qwen2.5:7b", "digest":"fixed"}]}), patch.object(runner, "request_ranking", side_effect=TimeoutError):
                with self.assertRaises(RuntimeError): runner.execute(args)
            self.assertFalse(list(Path(directory).glob("models/*/summary.json")))
            incident = json.loads(next(Path(directory).glob("models/*/interruption.json")).read_text())
            self.assertTrue(incident["pending"])
            self.assertEqual(incident["error_type"], "TimeoutError")


class ScoringTests(unittest.TestCase):
    def test_fifteen_synthetic_format_cases(self):
        for name, answer, gold, expected in CASES:
            with self.subTest(name=name): self.assertEqual(d1_match(answer, gold), expected)

    def test_exact_expression_and_trailing_answers(self):
        self.assertFalse(d1_match("ANSWER: x+0.0000005", {"answer_format":"expression", "value":"x"}))
        self.assertFalse(d1_match("ANSWER: [[1]] [[2]]", {"answer_format":"matrix", "value":[[1]]}))
        self.assertFalse(d1_match("ANSWER: {1,2} {3,4}", {"answer_format":"set", "value":[1,2]}))
        self.assertFalse(d1_match("ANSWER: (9**100)**100", {"answer_format":"numeric", "value":1}))

    def test_final_answer_over_scratch(self):
        self.assertFalse(d1_match('Scratch: [[1]]\nANSWER: [[2]]', {"answer_format":"matrix", "value":[[1]]}))
        self.assertFalse(d1_match('Scratch: {"a":1}\nANSWER: {"a":2}', {"answer_format":"json", "value":{"a":1}}))
        self.assertTrue(d1_match('ANSWER: [[1]]\nANSWER:\n[[2]]', {"answer_format":"matrix", "value":[[2]]}))

    def test_invalid_members_not_dropped(self):
        for raw in ("[1,2,null]", "[1,2,true]", '[1,2,"bad("]'):
            self.assertFalse(d1_match("ANSWER: " + raw, {"answer_format":"set", "value":[1,2]}))

    def test_symbolic_and_safe_numeric(self):
        self.assertTrue(d1_match("ANSWER: 2*c + 6*L_0", {"answer_format":"expression", "value":"6*L_0 + 2*c"}))
        self.assertTrue(d1_match("The answer is 4.", {"answer_format":"numeric", "value":4}))
        self.assertFalse(d1_match("ANSWER: __import__('os').getpid()", {"answer_format":"numeric", "value":1}))

    def test_public_projection(self):
        payload = public_judge_payload({"question":"q", "gold":{"secret":"answer"}}, {"answer":"x", "model":"m", "arm":"K2"})
        self.assertEqual(payload, {"question":"q", "answer":"x"})


if __name__ == "__main__": unittest.main()
