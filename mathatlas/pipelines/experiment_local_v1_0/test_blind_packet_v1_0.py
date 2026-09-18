"""Fabricated-only packet-builder tests. No project data, credentials or network."""

import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    "blind_packet_v1_0", Path(__file__).with_name("blind_packet_v1_0.py"))
packet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(packet)


class Poison:
    def __repr__(self):
        raise AssertionError("private payload was inspected")


class PacketTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.tasks = [{"task_id": "t0", "question": "Compute 1 + 1.", "gold": Poison()}]
        self.answers = [{"run_id": "r0", "task_id": "t0", "model": "generator-secret",
                         "arm": "arm-secret", "answer": "2", "private_notes": Poison()}]

    def auth(self, answers=None):
        return {row["run_id"]: {"external_allowed": True,
                               "question_sha256": packet.text_sha256(self.tasks[0]["question"]),
                               "answer_sha256": packet.text_sha256(row["answer"])}
                for row in (self.answers if answers is None else answers)}

    def build(self, authorizations=None, *, tasks=None, answers=None, suffix=""):
        return packet.build_blind_packet(
            self.tasks if tasks is None else tasks,
            self.answers if answers is None else answers,
            authorizations, public_dir=self.root / ("public" + suffix),
            private_dir=self.root / ("private" + suffix))

    def read_rows(self, relative):
        return [json.loads(line) for line in (self.root / relative).read_text("utf-8").splitlines()]

    def test_allowlist_exact_contract_hashes_and_no_private_payload(self):
        result = self.build(self.auth())
        public = self.read_rows("public/packets.jsonl")
        mapping = self.read_rows("private/mapping.jsonl")
        self.assertEqual(set(public[0]), packet.PUBLIC_FIELDS)
        self.assertEqual(public[0]["answer"], "2")
        self.assertEqual(public[0]["blind_id"], mapping[0]["blind_id"])
        self.assertEqual(mapping[0]["run_id"], "r0")
        self.assertEqual(mapping[0]["disposition"], "outbound_authorized")
        manifest = result["public_manifest"]
        self.assertEqual(set(manifest), {"schema", "data_scope", "package_id", "records_file",
                                         "n_records", "packets_sha256"})
        self.assertEqual(manifest["schema"], "mathatlas.blind_packet.v1")
        self.assertEqual(manifest["packets_sha256"], hashlib.sha256(
            (self.root / "public/packets.jsonl").read_bytes()).hexdigest())
        self.assertEqual(result["private_manifest"]["mapping_sha256"], hashlib.sha256(
            (self.root / "private/mapping.jsonl").read_bytes()).hexdigest())
        self.assertEqual(result["private_manifest"]["public_manifest_sha256"], hashlib.sha256(
            (self.root / "public/manifest.json").read_bytes()).hexdigest())
        public_files = b"".join(path.read_bytes() for path in (self.root / "public").iterdir())
        for forbidden in (b"generator-secret", b"arm-secret", b"private_notes", b"gold", b"t0", b'"r0"'):
            self.assertNotIn(forbidden, public_files)

    def test_default_deny_preserves_local_coverage(self):
        result = self.build()
        self.assertEqual(result["public_manifest"]["n_records"], 0)
        self.assertEqual(self.read_rows("public/packets.jsonl"), [])
        row = self.read_rows("private/mapping.jsonl")[0]
        self.assertEqual(row["disposition"], "not_outbound_unauthorized")
        self.assertFalse(row["external_allowed"])

    def test_failed_empty_and_non_success_status_never_outbound(self):
        base = self.answers[0]
        rows = [dict(base, run_id="failed", gen_failed=True),
                dict(base, run_id="new_failed", generation_failed=True),
                dict(base, run_id="empty", answer=" \n"),
                dict(base, run_id="pending", status="infrastructure_failed"),
                dict(base, run_id="status_failed", status="generation_failed")]
        self.build(self.auth(rows), answers=rows)
        self.assertEqual(self.read_rows("public/packets.jsonl"), [])
        mapping = self.read_rows("private/mapping.jsonl")
        self.assertEqual(len(mapping), 5)
        self.assertEqual([row["status"] for row in mapping],
                         ["generation_failed", "generation_failed", "empty_answer",
                          "infrastructure_failed", "generation_failed"])

    def test_duplicate_ids_and_missing_task_fail_before_writes(self):
        cases = [(self.tasks * 2, self.answers), (self.tasks, self.answers * 2),
                 (self.tasks, [dict(self.answers[0], task_id="missing")])]
        for tasks, answers in cases:
            with self.subTest(tasks=len(tasks), answers=len(answers)):
                with self.assertRaises(ValueError):
                    self.build(tasks=tasks, answers=answers)
                self.assertEqual(list(self.root.iterdir()), [])

    def test_malformed_types_fail_before_writes(self):
        bad_answers = [dict(self.answers[0], **{key: value}) for key, value in (
            ("run_id", 3), ("task_id", False), ("model", None), ("arm", []),
            ("answer", None), ("gen_failed", 1), ("generation_failed", "false"),
            ("status", False))]
        for row in bad_answers:
            with self.subTest(keys=[key for key, value in row.items() if not isinstance(value, str)]):
                with self.assertRaises(ValueError):
                    self.build(answers=[row])
        with self.assertRaises(ValueError):
            self.build(tasks=[dict(self.tasks[0], question=[])])
        with self.assertRaises(ValueError):
            self.build(tasks={})
        with self.assertRaises(ValueError):
            self.build(answers=[None])
        self.assertEqual(list(self.root.iterdir()), [])

    def test_authorization_is_exact_and_fail_closed(self):
        valid = self.auth()
        cases = [{"unrelated": valid["r0"]}, {"r0": True},
                 {"r0": {"external_allowed": "true"}}, {"r0": {"external_allowed": True}},
                 {"r0": dict(valid["r0"], answer_sha256="0" * 64)},
                 {"r0": dict(valid["r0"], question_sha256="0" * 64)},
                 {"r0": dict(valid["r0"], question_sha256=0)},
                 {"r0": dict(valid["r0"], public=True)}, []]
        for auth in cases:
            with self.subTest(case=repr(auth)):
                with self.assertRaises(ValueError):
                    self.build(auth)
                self.assertEqual(list(self.root.iterdir()), [])
        with self.assertRaises(ValueError):
            self.build(valid, answers=[dict(self.answers[0], answer="2\n")])

    def test_unicode_and_long_text_not_normalized_or_truncated(self):
        text = "数学 e\u0301 \n" * 3000
        self.tasks[0]["question"] = text
        self.answers[0]["answer"] = text + "2\n"
        self.build(self.auth())
        row = self.read_rows("public/packets.jsonl")[0]
        self.assertEqual(row["question"], text)
        self.assertEqual(row["answer"], text + "2\n")

    def test_fresh_ids_and_system_random_shuffle(self):
        rows = [dict(self.answers[0], run_id=str(i), answer=str(i)) for i in range(4)]
        with patch.object(packet.random, "SystemRandom") as source:
            source.return_value.shuffle.side_effect = lambda items: items.reverse()
            first = self.build(self.auth(rows), answers=rows)
            source.return_value.shuffle.assert_called_once()
        first_rows = self.read_rows("public/packets.jsonl")
        self.assertEqual([row["answer"] for row in first_rows], ["3", "2", "1", "0"])
        second = self.build(self.auth(rows), answers=rows, suffix="2")
        self.assertNotEqual(first["package_id"], second["package_id"])
        second_rows = self.read_rows("public2/packets.jsonl")
        self.assertFalse({row["blind_id"] for row in first_rows}
                         & {row["blind_id"] for row in second_rows})
        for row in first_rows + second_rows:
            self.assertRegex(row["blind_id"], r"^[0-9a-f]{32}$")

    def test_equal_nested_and_existing_outputs_rejected(self):
        for public, private in (("same", "same"), ("outer", "outer/inner"),
                                ("outer/inner", "outer")):
            with self.subTest(public=public, private=private):
                with self.assertRaises(ValueError):
                    packet.build_blind_packet(self.tasks, self.answers,
                        public_dir=self.root / public, private_dir=self.root / private)
                self.assertEqual(list(self.root.iterdir()), [])
        self.build(self.auth())
        before = {str(path): path.read_bytes() for path in self.root.rglob("*") if path.is_file()}
        with self.assertRaises(FileExistsError):
            self.build(self.auth())
        after = {str(path): path.read_bytes() for path in self.root.rglob("*") if path.is_file()}
        self.assertEqual(before, after)

    def test_symlink_roots_and_ancestors_rejected(self):
        target = self.root / "target"
        target.mkdir()
        link = self.root / "link"
        try:
            link.symlink_to(target, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("filesystem does not permit test symlinks")
        for public in (link, link / "child", link / ".." / "child"):
            with self.subTest(path=str(public)):
                with self.assertRaises(ValueError):
                    packet.build_blind_packet(self.tasks, self.answers,
                        public_dir=public, private_dir=self.root / "private")
        self.assertEqual(list(target.iterdir()), [])

    def test_windows_reparse_ancestor_rejected_without_symlink_privilege(self):
        original = packet.Path.lstat

        def lstat(path):
            if path == self.root:
                return SimpleNamespace(st_mode=packet.stat.S_IFDIR,
                                       st_file_attributes=0x400)
            return original(path)

        with patch.object(packet.Path, "lstat", autospec=True, side_effect=lstat):
            with self.assertRaisesRegex(ValueError, "reparse"):
                self.build()
        self.assertEqual(list(self.root.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
