import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  db,
  emitEvent,
  nowIso,
  toSession,
  uid,
} from './db.mjs';

const HOME = os.homedir();
const HEAD_BYTES = 192 * 1024;
const TAIL_BYTES = 192 * 1024;
const MAX_PER_SOURCE = 30;

function readSlice(file, start, length) {
  const fd = fs.openSync(file, 'r');
  try {
    const buffer = Buffer.alloc(length);
    const read = fs.readSync(fd, buffer, 0, length, start);
    return buffer.subarray(0, read).toString('utf8');
  } finally {
    fs.closeSync(fd);
  }
}

function readHead(file) {
  const size = fs.statSync(file).size;
  return readSlice(file, 0, Math.min(size, HEAD_BYTES));
}

function readTail(file) {
  const size = fs.statSync(file).size;
  return readSlice(file, Math.max(0, size - TAIL_BYTES), Math.min(size, TAIL_BYTES));
}

function parseJsonLines(text) {
  const rows = [];
  for (const line of text.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed.startsWith('{')) continue;
    try {
      rows.push(JSON.parse(trimmed));
    } catch {
      /* a slice can cut the first or last line; skip it */
    }
  }
  return rows;
}

function listFiles(root, extension, depth = 6) {
  const out = [];
  const walk = (dir, level) => {
    if (level > depth) return;
    let entries;
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      if (entry.isSymbolicLink()) continue;
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(full, level + 1);
      else if (entry.name.endsWith(extension)) out.push(full);
    }
  };
  walk(root, 0);
  return out;
}

function newest(files, limit = MAX_PER_SOURCE) {
  return files
    .map((file) => {
      try {
        return { file, stat: fs.statSync(file) };
      } catch {
        return null;
      }
    })
    .filter(Boolean)
    .sort((a, b) => b.stat.mtimeMs - a.stat.mtimeMs)
    .slice(0, limit);
}

function activityStatus(mtimeMs) {
  const age = Date.now() - mtimeMs;
  if (age < 15 * 60_000) return 'active';
  if (age < 48 * 3600_000) return 'observed';
  return 'stale';
}

function textOf(content) {
  if (typeof content === 'string') return content;
  if (Array.isArray(content)) {
    return content
      .filter((part) => part && (part.type === 'text' || part.type === 'input_text'))
      .map((part) => part.text || '')
      .join(' ')
      .trim();
  }
  return '';
}

function shortTitle(text, fallback) {
  const clean = String(text || '')
    .replace(/\s+/g, ' ')
    .replace(/^#+\s*/, '')
    .trim();
  if (!clean) return fallback;
  return clean.length > 90 ? `${clean.slice(0, 87)}…` : clean;
}

function upsertSession(record) {
  const existing = db
    .prepare('SELECT * FROM sessions WHERE source = ? AND path = ?')
    .get(record.source, record.path);
  if (existing) {
    db.prepare(
      `UPDATE sessions SET title = ?, model = ?, cwd = ?, tokens = ?, turns = ?,
         status = ?, last_activity = ? WHERE id = ?`,
    ).run(
      record.title || existing.title,
      record.model || existing.model,
      record.cwd || existing.cwd,
      Math.max(record.tokens || 0, existing.tokens || 0),
      Math.max(record.turns || 0, existing.turns || 0),
      record.status,
      record.lastActivity,
      existing.id,
    );
    return { id: existing.id, inserted: false };
  }
  const id = uid('se');
  db.prepare(
    `INSERT INTO sessions (id, source, path, title, model, cwd, tokens, turns, status,
       origin, last_activity, imported_agent_id)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'scan', ?, NULL)`,
  ).run(
    id,
    record.source,
    record.path,
    record.title,
    record.model,
    record.cwd,
    record.tokens || 0,
    record.turns || 0,
    record.status,
    record.lastActivity,
  );
  return { id, inserted: true };
}

function scanQoder() {
  const roots = [
    path.join(HOME, '.qoder-cn', 'projects'),
    path.join(HOME, '.qoder', 'projects'),
  ];
  const files = roots.flatMap((root) => (fs.existsSync(root) ? listFiles(root, '.jsonl', 3) : []));
  const results = [];
  for (const { file, stat } of newest(files)) {
    try {
      const headRows = parseJsonLines(readHead(file));
      const tailRows = parseJsonLines(readTail(file));
      const workspace = headRows.find((row) => row.type === 'workspace-directories');
      const runtime = headRows.find((row) => row.type === 'runtime-config');
      const firstUser = headRows.find((row) => row.type === 'user' && textOf(row.message?.content));
      let tokens = 0;
      let turns = 0;
      for (const row of [...headRows, ...tailRows]) {
        if (row.type === 'user') turns += 1;
        const usage = row.message?.usage;
        if (usage) tokens = Math.max(tokens, (usage.input_tokens || 0) + (usage.output_tokens || 0));
      }
      const lastTimestamp = tailRows
        .map((row) => row.timestamp)
        .filter(Boolean)
        .map((value) => (typeof value === 'number' ? new Date(value).toISOString() : value))
        .sort()
        .pop();
      const sessionId = workspace?.sessionId || path.basename(file, '.jsonl');
      results.push(upsertSession({
        source: 'qoder',
        path: file,
        title: shortTitle(textOf(firstUser?.message?.content), `Qoder session ${sessionId.slice(0, 8)}`),
        model: runtime?.model || 'qwen3-coder-plus',
        cwd: workspace?.directories?.[0] || '',
        tokens,
        turns,
        status: activityStatus(stat.mtimeMs),
        lastActivity: lastTimestamp || new Date(stat.mtimeMs).toISOString(),
      }));
    } catch (error) {
      results.push({ error: `${file}: ${error.message}` });
    }
  }
  return results;
}

function codexTitles() {
  const map = new Map();
  const index = path.join(HOME, '.codex', 'session_index.jsonl');
  try {
    for (const row of parseJsonLines(fs.readFileSync(index, 'utf8'))) {
      if (row.id) map.set(row.id, row.thread_name || '');
    }
  } catch {
    /* no index is fine */
  }
  return map;
}

function scanCodex() {
  const root = path.join(HOME, '.codex', 'sessions');
  if (!fs.existsSync(root)) return [];
  const files = listFiles(root, '.jsonl', 5).filter((file) => path.basename(file).startsWith('rollout-'));
  const titles = codexTitles();
  const results = [];
  for (const { file, stat } of newest(files)) {
    try {
      const headRows = parseJsonLines(readHead(file));
      const tailRows = parseJsonLines(readTail(file));
      const meta = headRows.find((row) => row.type === 'session_meta')?.payload || {};
      const context = [...tailRows].reverse().find((row) => row.type === 'turn_context')?.payload;
      let usage = null;
      let turns = 0;
      for (const row of tailRows) {
        if (row.type === 'token_count') usage = row.info?.total_token_usage || usage;
        if (row.type === 'event_msg' && row.payload?.type === 'user_message') turns += 1;
      }
      const lastTimestamp = tailRows
        .map((row) => row.timestamp)
        .filter(Boolean)
        .sort()
        .pop();
      results.push(upsertSession({
        source: 'codex',
        path: file,
        title: shortTitle(titles.get(meta.id) || meta.thread_name, `Codex rollout ${String(meta.id || '').slice(0, 8)}`),
        model: context?.model || meta.model || 'gpt-5.1-codex',
        cwd: meta.cwd || context?.cwd || '',
        tokens: usage ? (usage.input_tokens || 0) + (usage.output_tokens || 0) : 0,
        turns,
        status: activityStatus(stat.mtimeMs),
        lastActivity: lastTimestamp || new Date(stat.mtimeMs).toISOString(),
      }));
    } catch (error) {
      results.push({ error: `${file}: ${error.message}` });
    }
  }
  return results;
}

function readDshTitle(record) {
  const title = record?.rows?.title?.val;
  if (typeof title === 'string' && title.trim()) return title;
  const first = record?.rows?.titleInput?.val?.first?.text;
  if (typeof first === 'string') return first;
  return '';
}

function scanDsh() {
  const root = path.join(HOME, '.dsh', 'storages', 'session_projcache', 'sessions');
  if (!fs.existsSync(root)) return [];
  const files = listFiles(root, '.json', 2);
  const results = [];
  for (const { file, stat } of newest(files)) {
    try {
      const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
      const record = parsed.record || parsed;
      const identity = record.identity || {};
      const title = readDshTitle(record) || `DSH session ${path.basename(file, '.json').slice(0, 8)}`;
      const createdAt = identity.createdAt
        ? new Date(identity.createdAt).toISOString()
        : new Date(stat.mtimeMs).toISOString();
      results.push(upsertSession({
        source: 'dsh',
        path: file,
        title: shortTitle(title, 'DSH session'),
        model: identity.model || 'deepseek-v3.2',
        cwd: identity.cwd || '',
        tokens: 0,
        turns: Number(record.rows?.title?.seq || record.rows?.titleInput?.seq || 0),
        status: activityStatus(stat.mtimeMs),
        lastActivity: stat.mtimeMs > (identity.createdAt || 0) ? new Date(stat.mtimeMs).toISOString() : createdAt,
      }));
    } catch (error) {
      results.push({ error: `${file}: ${error.message}` });
    }
  }
  return results;
}

export function scanSessions() {
  const bySource = {
    qoder: scanQoder(),
    codex: scanCodex(),
    dsh: scanDsh(),
  };
  const inserted = Object.values(bySource).flat().filter((r) => r.inserted).length;
  const updated = Object.values(bySource).flat().filter((r) => r && r.inserted === false).length;
  const errors = Object.values(bySource).flat().filter((r) => r.error).length;
  emitEvent('session.scanned', 'session', { inserted, updated, errors });
  return {
    inserted,
    updated,
    errors,
    sources: Object.fromEntries(
      Object.entries(bySource).map(([key, rows]) => [
        key,
        { found: rows.length, errors: rows.filter((r) => r.error).length },
      ]),
    ),
    sessions: db
      .prepare('SELECT * FROM sessions ORDER BY last_activity DESC LIMIT 60')
      .all()
      .map(toSession),
  };
}

export function importSession(sessionId) {
  const row = db.prepare('SELECT * FROM sessions WHERE id = ?').get(sessionId);
  if (!row) throw new Error(`unknown session ${sessionId}`);
  if (row.imported_agent_id) {
    return db.prepare('SELECT * FROM agents WHERE id = ?').get(row.imported_agent_id);
  }
  const sourceKind = ['codex', 'qoder', 'dsh'].includes(row.source) ? row.source : 'custom';
  const agentId = uid('ag');
  const base = {
    codex: 'Codex', qoder: 'Qoder', dsh: 'DSH', custom: 'Agent',
  }[sourceKind];
  const words = String(row.title || '')
    .replace(/https?:\/\/\S+/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/[^\p{L}\p{N} ]/gu, ' ')
    .trim()
    .split(/\s+/)
    .filter((word) => word.length > 1 && !['you', 'are', 'the', 'and', 'for', 'with', 'this', 'lane', 'in'].includes(word.toLowerCase()));
  let suffix = '';
  for (const word of words) {
    const candidate = suffix ? `${suffix}-${word}` : word;
    if (candidate.length > 26) break;
    suffix = candidate;
  }
  if (!suffix) suffix = (words[0] || 'Session').slice(0, 26).replace(/[-_]+$/, '');
  const name = `${base}-${suffix}`.slice(0, 40);
  const now = nowIso();
  db.prepare(
    `INSERT INTO agents (id, name, kind, role, model, status, lane, current_task_id, session_id,
       pid, cwd, tokens_in, tokens_out, cost, progress, throughput, capabilities, accent, origin,
       last_heartbeat, created_at, updated_at)
     VALUES (?, ?, ?, 'Imported session', ?, 'idle', 'general', NULL, ?, NULL, ?, 0, 0, 0, 0, '[]', '[]', ?, 'session', ?, ?, ?)`,
  ).run(
    agentId,
    name,
    sourceKind,
    row.model || 'unknown',
    row.id,
    row.cwd || null,
    { codex: '#39d98a', qoder: '#5b9dff', dsh: '#b18cff', custom: '#ffc861' }[sourceKind],
    now,
    now,
    now,
  );
  db.prepare('UPDATE sessions SET imported_agent_id = ? WHERE id = ?').run(agentId, sessionId);
  emitEvent('session.imported', 'agent', { id: agentId, sessionId, source: row.source, name });
  return db.prepare('SELECT * FROM agents WHERE id = ?').get(agentId);
}

const invokedDirectly =
  process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);

if (invokedDirectly) {
  const result = scanSessions();
  console.log(JSON.stringify({ inserted: result.inserted, updated: result.updated, errors: result.errors, sources: result.sources }, null, 2));
}
