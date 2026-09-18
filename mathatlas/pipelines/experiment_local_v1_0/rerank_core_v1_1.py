"""Reusable ranking contract, metrics and content-bound disk checkpoints."""
import hashlib
import json
import math
import os
import re
import tempfile
from pathlib import Path


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def file_digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def atomic_json(path, value):
    """Atomic derived output; callers must hold the run's single-writer lock."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix="tmp_", suffix=".json", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(canonical(value))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


class RunLock:
    def __init__(self, directory):
        self.path = Path(directory) / "RUNNING.lock"

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        # A stale lock is explicit, never silently stolen from another process.
        with self.path.open("x", encoding="ascii") as stream:
            stream.write(str(os.getpid()))
        return self

    def __exit__(self, *unused):
        self.path.unlink()


def parse_ids(raw, n_candidates=20, k=8):
    text = raw.strip()
    if text.startswith("```"):
        match = re.fullmatch(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
        if match is None:
            raise ValueError("invalid JSON fence")
        text = match.group(1)
    value = json.loads(text)
    if type(value) is dict and len(value) == 1:
        key = next(iter(value))
        if key in ("ids", "ranking", "order", "result", "answer", "candidates"):
            value = value[key]
    if (type(value) is not list or len(value) != k
            or any(type(v) is not int or not 0 <= v < n_candidates for v in value)
            or len(set(value)) != k):
        raise ValueError("expected exactly k unique candidate integers")
    return value


def metrics(ranked, relevant, k=8):
    if len(set(ranked)) != len(ranked):
        raise ValueError("duplicate ranked card")
    ranked = ranked[:k]
    rel = set(relevant)
    if not rel:
        raise ValueError("no relevance labels")
    hits = [int(card in rel) for card in ranked]
    dcg = sum(hit / math.log2(i + 2) for i, hit in enumerate(hits))
    ideal = sum(1 / math.log2(i + 2) for i in range(min(k, len(rel))))
    return {"recall": sum(hits) / len(rel),
            "mrr": next((1 / (i + 1) for i, hit in enumerate(hits) if hit), 0.0),
            "ndcg": dcg / ideal}


def build_prompt(question, texts):
    lines = ["[" + str(i) + "] " + " ".join(t.split())[:240] for i, t in enumerate(texts)]
    return ("You are a retrieval re-ranker for a math card system.\nQuestion:\n" + question + "\n\n"
            "Candidate cards (id | statement):\n" + "\n".join(lines) + "\n\n"
            "Select the 8 most useful cards for solving this question. "
            "Output ONLY a JSON array of their ids in usefulness order, e.g. [3, 0, 7, 1, 2, 4, 5, 6]. "
            "Do not write anything else.")


def validate_cached(row, expected_request_id, candidate_ids):
    if row.get("request_id") != expected_request_id:
        raise ValueError("checkpoint fingerprint mismatch")
    ranked = row["ranked"]
    if (len(ranked) != 8 or len(set(ranked)) != 8
            or not set(ranked).issubset(candidate_ids)
            or type(row.get("fallback")) is not bool):
        raise ValueError("invalid checkpoint ranking")
    return row
