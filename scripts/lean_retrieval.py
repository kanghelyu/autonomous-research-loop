"""Version-bound candidate cache and source lookup; never proof evidence.

No Lean process is started here. An explicit cache directory is required for
persistent caching. Content pins, not mtimes, invalidate edited source trees.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import time


def source_files(root: Path):
    for directory, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in {'.git', '.lake', '__pycache__'})
        for name in sorted(files):
            if name.endswith('.lean') or name in {'lean-toolchain', 'lake-manifest.json'}:
                yield Path(directory) / name


def source_pin(roots: list[str], backend: dict | None = None) -> dict:
    """Pin selected Lean sources, toolchain/manifests, and backend identity.

    A changing live tree is not an atomic snapshot: callers compare before and
    after and skip cache writes on drift. Cache consumers still confirm in Lean.
    """
    entries = []
    for raw in sorted(set(roots)):
        root = Path(raw).expanduser().resolve(strict=True)
        h = hashlib.sha256()
        count = 0
        for path in source_files(root):
            relative = str(path.relative_to(root))
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            h.update(json.dumps([relative, digest]).encode())
            count += 1
        cp = subprocess.run(['git', '-C', str(root), 'rev-parse', 'HEAD'],
                            capture_output=True, text=True, timeout=10)
        entries.append({'root': str(root), 'sha256': h.hexdigest(),
                        'files': count, 'commit': cp.stdout.strip() if cp.returncode == 0 else None})
    return {'schema': 1, 'sources': entries, 'backend': backend or {}}


class CandidateCache:
    def __init__(self, directory: str, ttl: float = 3600):
        if ttl <= 0:
            raise ValueError('cache TTL must be positive')
        self.ttl = ttl
        directory_path = Path(directory).expanduser().resolve()
        directory_path.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(directory_path / 'candidates.sqlite3', timeout=5)
        self.db.execute('CREATE TABLE IF NOT EXISTS candidates '
                        '(key TEXT PRIMARY KEY, created REAL, response TEXT)')
        self.db.execute('CREATE TABLE IF NOT EXISTS events '
                        '(created REAL, tool TEXT, hit INTEGER, elapsed REAL, error INTEGER)')
        self.db.commit()

    @staticmethod
    def key(tool: str, arguments: dict, pin: dict) -> str:
        payload = json.dumps([tool, arguments, pin], sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(payload.encode()).hexdigest()

    def get(self, key: str):
        row = self.db.execute('SELECT created, response FROM candidates WHERE key=?', (key,)).fetchone()
        if row and 0 <= time.time() - row[0] <= self.ttl:
            return json.loads(row[1])
        return None

    def put(self, key: str, response: dict):
        self.db.execute('INSERT OR REPLACE INTO candidates VALUES (?, ?, ?)',
                        (key, time.time(), json.dumps(response, ensure_ascii=False)))
        self.db.commit()

    def event(self, tool: str, hit: bool, elapsed: float, error: bool):
        self.db.execute('INSERT INTO events VALUES (?, ?, ?, ?, ?)',
                        (time.time(), tool, int(hit), elapsed, int(error)))
        self.db.commit()

    def close(self):
        self.db.close()


def cacheable(response: dict) -> bool:
    """Do not cache errors, empty hits, or incomplete index observations."""
    if response.get('isError') or 'error' in response:
        return False
    payload = response.get('structuredContent')
    if payload is None:
        for item in response.get('content', []):
            if item.get('type') == 'text':
                try:
                    payload = json.loads(item['text'])
                except (ValueError, KeyError):
                    continue
                break
    if not isinstance(payload, dict):
        return False
    # Tool versions differ; unknown schemas are returned but not persisted.
    if payload.get('index') in {'warming', 'unavailable', 'error'}:
        return False
    return bool(payload.get('items'))


def source_search(query: str, roots: list[str], limit: int = 10) -> dict:
    """Literal bounded source hits, not a declaration parser or completeness proof."""
    if not query.strip() or limit < 1:
        raise ValueError('nonempty query and positive limit required')
    items = []
    for raw in roots:
        root = str(Path(raw).expanduser().resolve(strict=True))
        command = ['rg', '--json', '--fixed-strings', '--glob', '*.lean',
                   '--glob', '!.lake/**', '--', query, root]
        with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              text=True) as process:
            try:
                assert process.stdout is not None
                for line in process.stdout:
                    record = json.loads(line)
                    if record.get('type') != 'match':
                        continue
                    data = record['data']
                    path = data['path'].get('text')
                    if path is None:
                        continue
                    items.append({'file': path, 'line': data['line_number'],
                                  'source': data['lines'].get('text', '').rstrip(),
                                  'status': 'source-candidate'})
                    if len(items) >= limit:
                        process.terminate()
                        break
                rc = process.wait(timeout=10)
                if rc not in (0, 1, -15):
                    raise RuntimeError(f'source search failed (rc={rc})')
            finally:
                if process.poll() is None:
                    process.kill()
                    process.wait()
        if len(items) >= limit:
            break
    return {'content': [{'type': 'text', 'text': json.dumps({'items': items})}],
            'structuredContent': {'items': items, 'scope': roots,
                                  'complete': False, 'limit': limit}}
