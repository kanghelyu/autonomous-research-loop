"""Create immutable, allowlisted public judging packets and a separate local map.

This module does not perform network calls, infer authorization, inspect gold, or
promise OS-level access control or complete double blinding. Exact-content
authorization must be supplied by the caller after reviewing material for egress.
Question/answer text itself can disclose authorship; metadata removal cannot
prevent that. Never place the local-private directory in an external upload.

Both output parents must already exist. Both output directories must be new,
disjoint, and free of symlink/junction ancestors. Manifests are written last;
interrupted partial directories remain for inspection, not implicit resumption.
"""

import hashlib
import json
import os
from pathlib import Path
import random
import secrets
import stat


SCHEMA = "mathatlas.blind_packet.v1"
PUBLIC_FIELDS = frozenset({"blind_id", "question", "answer"})
AUTH_FIELDS = frozenset({"external_allowed", "question_sha256", "answer_sha256"})
SUCCESS_STATUSES = frozenset({"ok", "success", "completed"})


def text_sha256(value):
    """Hash the exact UTF-8 text, without whitespace or Unicode normalization."""
    if type(value) is not str:
        raise ValueError("hash input must be a string")
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _canonical(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def _required_text(row, field, *, empty_allowed=False):
    value = row.get(field)
    if type(value) is not str or (not empty_allowed and not value.strip()):
        raise ValueError("invalid string field: " + field)
    # Reject unencodable input before any output directory is created.
    value.encode("utf-8")
    return value


def _rows_by_id(rows, field):
    if type(rows) not in (list, tuple):
        raise ValueError("rows must be a list or tuple")
    result = {}
    for row in rows:
        if type(row) is not dict:
            raise ValueError("each row must be a dictionary")
        identifier = _required_text(row, field)
        if identifier in result:
            raise ValueError("duplicate " + field)
        result[identifier] = row
    return result


def _new_id(seen):
    for _ in range(100):
        identifier = secrets.token_hex(16)
        if identifier not in seen:
            seen.add(identifier)
            return identifier
    raise RuntimeError("could not allocate a unique opaque identifier")


def _authorization(record, question_hash, answer_hash):
    if type(record) is not dict or set(record) - AUTH_FIELDS:
        raise ValueError("authorization must use only the explicit contract fields")
    allowed = record.get("external_allowed", False)
    if type(allowed) is not bool:
        raise ValueError("external_allowed must be a boolean")
    for key in ("question_sha256", "answer_sha256"):
        if key in record:
            value = record[key]
            if (type(value) is not str or len(value) != 64
                    or any(c not in "0123456789abcdef" for c in value)):
                raise ValueError("authorization hash must be lowercase SHA256")
    if allowed and (record.get("question_sha256") != question_hash
                    or record.get("answer_sha256") != answer_hash):
        raise ValueError("authorization missing or stale for exact question/answer")
    return allowed


def _checked_root(value):
    if not isinstance(value, (str, os.PathLike)):
        raise ValueError("output root must be a path")
    raw = Path(value)
    if not raw.is_absolute():
        raw = Path.cwd() / raw
    # Check the lexical components before resolve() can hide a symlink. Reject
    # Windows reparse points as well as ordinary POSIX symbolic links.
    for component in (raw, *raw.parents):
        try:
            info = component.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(info.st_mode)
                or getattr(info, "st_file_attributes", 0)
                & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)):
            raise ValueError("output root or ancestor is a symlink/reparse point")
    resolved = raw.resolve()
    if resolved.exists():
        raise FileExistsError("output directory already exists")
    return resolved


def _checked_roots(public_dir, private_dir):
    public = _checked_root(public_dir)
    private = _checked_root(private_dir)
    if (public == private or public in private.parents or private in public.parents):
        raise ValueError("public and local-private roots must be disjoint")
    if not public.parent.is_dir() or not private.parent.is_dir():
        raise ValueError("output parents must already exist")
    return public, private


def _write_new(path, payload):
    with path.open("xb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())


def build_blind_packet(tasks, answers, authorizations=None, *, public_dir, private_dir):
    """Build a public packet from in-memory records, defaulting to no egress.

    Tasks require ``task_id`` and ``question``. Answers require ``run_id``,
    ``task_id``, ``model``, ``arm`` and ``answer``; optional failure flags must be
    booleans. Additional task/answer fields are never serialized or traversed.
    Authorizations are keyed by answer ``run_id`` and bind both exact texts.
    Missing authorization excludes a row, not the row's local audit record.
    Malformed or stale authorization aborts before writing any output.

    Non-success source statuses fail closed, even if they carry an answer.
    Returned manifests contain no question/answer text or private mapping rows.
    """
    task_map = _rows_by_id(tasks, "task_id")
    answer_map = _rows_by_id(answers, "run_id")
    for task in task_map.values():
        _required_text(task, "question")
    if authorizations is None:
        authorizations = {}
    if type(authorizations) is not dict:
        raise ValueError("authorizations must be a dictionary")
    if any(type(key) is not str for key in authorizations):
        raise ValueError("authorization keys must be run_id strings")
    if set(authorizations) - set(answer_map):
        raise ValueError("authorization refers to an unknown run_id")

    seen = set()
    package_id = _new_id(seen)
    public_rows = []
    mapping_rows = []
    for run_id, answer_row in answer_map.items():
        task_id = _required_text(answer_row, "task_id")
        if task_id not in task_map:
            raise ValueError("answer refers to a missing task")
        model = _required_text(answer_row, "model")
        arm = _required_text(answer_row, "arm")
        answer = _required_text(answer_row, "answer", empty_allowed=True)
        question = task_map[task_id]["question"]
        failure_flags = [answer_row.get(key, False)
                         for key in ("gen_failed", "generation_failed")]
        if any(type(flag) is not bool for flag in failure_flags):
            raise ValueError("generation failure flags must be booleans")
        source_status = (_required_text(answer_row, "status")
                         if "status" in answer_row else "ok")
        question_hash, answer_hash = text_sha256(question), text_sha256(answer)
        allowed = _authorization(authorizations.get(run_id, {}), question_hash, answer_hash)
        status = source_status
        if any(failure_flags) or source_status in {"generation_failed", "failed"}:
            status, disposition = "generation_failed", "not_outbound_generation_failed"
        elif not answer.strip():
            status, disposition = "empty_answer", "not_outbound_empty_answer"
        elif source_status not in SUCCESS_STATUSES:
            disposition = "not_outbound_status"
        elif not allowed:
            status, disposition = "ok", "not_outbound_unauthorized"
        else:
            status, disposition = "ok", "outbound_authorized"
        blind_id = _new_id(seen)
        mapping_rows.append({
            "blind_id": blind_id, "run_id": run_id, "task_id": task_id,
            "model": model, "arm": arm, "status": status,
            "source_status": source_status, "disposition": disposition,
            "external_allowed": allowed,
            "question_sha256": question_hash, "answer_sha256": answer_hash,
        })
        if disposition == "outbound_authorized":
            public_rows.append({"blind_id": blind_id, "question": question, "answer": answer})

    random.SystemRandom().shuffle(public_rows)
    public, private = _checked_roots(public_dir, private_dir)
    # mkdir and xb fail on existing targets; there is no overwrite/resume path.
    public.mkdir()
    private.mkdir()
    packet_bytes = b"".join(_canonical(row) for row in public_rows)
    mapping_bytes = b"".join(_canonical(row) for row in mapping_rows)
    public_manifest = {
        "schema": SCHEMA, "data_scope": "PUBLIC_AUTHORIZED",
        "package_id": package_id, "records_file": "packets.jsonl",
        "n_records": len(public_rows),
        "packets_sha256": hashlib.sha256(packet_bytes).hexdigest(),
    }
    public_manifest_bytes = _canonical(public_manifest)
    private_manifest = {
        "schema": "mathatlas.blind_packet.local_map.v1", "data_scope": "LOCAL_PRIVATE",
        "package_id": package_id, "records_file": "mapping.jsonl",
        "n_records": len(mapping_rows), "n_outbound_records": len(public_rows),
        "mapping_sha256": hashlib.sha256(mapping_bytes).hexdigest(),
        "public_manifest_sha256": hashlib.sha256(public_manifest_bytes).hexdigest(),
        "packets_sha256": public_manifest["packets_sha256"],
        "contract": {
            "public_record_fields": sorted(PUBLIC_FIELDS),
            "authorization": "per_run_id_exact_utf8_sha256_default_deny",
            "identifiers_and_order": "fresh_opaque_ids_and_system_random_shuffle",
            "output_policy": "create_new_disjoint_directories_manifests_written_last",
            "limitations": ["not_os_access_control", "not_complete_double_blinding",
                            "caller_must_review_authorized_text_for_egress",
                            "not_hardened_against_concurrent_filesystem_mutation"],
        },
    }
    _write_new(private / "mapping.jsonl", mapping_bytes)
    _write_new(public / "packets.jsonl", packet_bytes)
    _write_new(private / "manifest.json", _canonical(private_manifest))
    _write_new(public / "manifest.json", public_manifest_bytes)
    return {"package_id": package_id, "public_manifest": public_manifest,
            "private_manifest": private_manifest}
