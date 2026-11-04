import { DatabaseSync } from 'node:sqlite';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

export const ROOT = path.resolve(import.meta.dirname, '..', '..');
export const DATA_DIR = path.join(ROOT, 'data');
export const DB_FILE = process.env.SWARMDESK_DB || path.join(DATA_DIR, 'swarmdesk.db');

fs.mkdirSync(DATA_DIR, { recursive: true });
fs.mkdirSync(path.join(DATA_DIR, 'lean'), { recursive: true });

export const db = new DatabaseSync(DB_FILE);
db.exec('PRAGMA journal_mode = WAL');
db.exec('PRAGMA foreign_keys = ON');

db.exec(`
CREATE TABLE IF NOT EXISTS missions (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  objective TEXT NOT NULL,
  brief TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active',
  target TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS agents (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  kind TEXT NOT NULL,
  role TEXT NOT NULL,
  model TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'idle',
  lane TEXT NOT NULL DEFAULT 'general',
  current_task_id TEXT,
  session_id TEXT,
  pid INTEGER,
  cwd TEXT,
  tokens_in INTEGER NOT NULL DEFAULT 0,
  tokens_out INTEGER NOT NULL DEFAULT 0,
  cost REAL NOT NULL DEFAULT 0,
  progress REAL NOT NULL DEFAULT 0,
  throughput TEXT NOT NULL DEFAULT '[]',
  capabilities TEXT NOT NULL DEFAULT '[]',
  accent TEXT NOT NULL DEFAULT '#7c8cff',
  origin TEXT NOT NULL DEFAULT 'demo',
  last_heartbeat TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS tasks (
  id TEXT PRIMARY KEY,
  mission_id TEXT NOT NULL,
  title TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  lane TEXT NOT NULL,
  kind TEXT NOT NULL DEFAULT 'build',
  status TEXT NOT NULL DEFAULT 'backlog',
  priority INTEGER NOT NULL DEFAULT 3,
  assignee_id TEXT,
  depends_on TEXT NOT NULL DEFAULT '[]',
  issue_number INTEGER,
  pr_url TEXT,
  branch TEXT,
  progress REAL NOT NULL DEFAULT 0,
  estimate TEXT,
  tags TEXT NOT NULL DEFAULT '[]',
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  started_at TEXT,
  completed_at TEXT
);
CREATE TABLE IF NOT EXISTS lean_units (
  id TEXT PRIMARY KEY,
  task_id TEXT,
  name TEXT NOT NULL,
  file TEXT NOT NULL,
  statement_lean TEXT NOT NULL,
  statement_nl TEXT NOT NULL,
  backtranslation TEXT,
  status TEXT NOT NULL DEFAULT 'pending',
  diagnostics TEXT NOT NULL DEFAULT '[]',
  axioms TEXT NOT NULL DEFAULT '[]',
  fidelity REAL,
  hash TEXT,
  reviewer_id TEXT,
  last_checked_at TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS reviews (
  id TEXT PRIMARY KEY,
  unit_id TEXT,
  task_id TEXT,
  reviewer_id TEXT,
  verdict TEXT NOT NULL DEFAULT 'pending',
  notes TEXT NOT NULL DEFAULT '',
  fidelity REAL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS messages (
  id TEXT PRIMARY KEY,
  mission_id TEXT,
  agent_id TEXT,
  task_id TEXT,
  kind TEXT NOT NULL DEFAULT 'note',
  body TEXT NOT NULL,
  created_at TEXT NOT NULL,
  meta TEXT NOT NULL DEFAULT '{}'
);
CREATE TABLE IF NOT EXISTS sessions (
  id TEXT PRIMARY KEY,
  source TEXT NOT NULL,
  path TEXT NOT NULL,
  title TEXT NOT NULL,
  model TEXT NOT NULL DEFAULT '',
  cwd TEXT NOT NULL DEFAULT '',
  tokens INTEGER NOT NULL DEFAULT 0,
  turns INTEGER NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'observed',
  origin TEXT NOT NULL DEFAULT 'scan',
  last_activity TEXT NOT NULL,
  imported_agent_id TEXT
);
CREATE TABLE IF NOT EXISTS events (
  id TEXT PRIMARY KEY,
  type TEXT NOT NULL,
  entity TEXT NOT NULL DEFAULT '',
  payload TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS settings (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status);
CREATE INDEX IF NOT EXISTS idx_tasks_lane ON tasks(lane);
CREATE INDEX IF NOT EXISTS idx_events_created ON events(created_at);
CREATE INDEX IF NOT EXISTS idx_messages_created ON messages(created_at);
`);

let broadcastFn = () => {};
export function setBroadcast(fn) {
  broadcastFn = fn;
}

export function nowIso() {
  return new Date().toISOString();
}

export function uid(prefix) {
  return `${prefix}-${crypto.randomUUID().slice(0, 8)}`;
}

export function emitEvent(type, entity = '', payload = {}, { silent = false } = {}) {
  const event = {
    id: uid('ev'),
    type,
    entity,
    payload,
    createdAt: nowIso(),
  };
  db.prepare(
    'INSERT INTO events (id, type, entity, payload, created_at) VALUES (?, ?, ?, ?, ?)',
  ).run(event.id, type, entity, JSON.stringify(payload), event.createdAt);
  if (!silent) {
    try {
      broadcastFn({ kind: 'event', event });
    } catch {
      /* a dead socket must never break a write */
    }
  }
  return event;
}

const parseJson = (value, fallback) => {
  if (value == null) return fallback;
  try {
    return JSON.parse(value);
  } catch {
    return fallback;
  }
};

export const toAgent = (row) =>
  row && {
    id: row.id,
    name: row.name,
    kind: row.kind,
    role: row.role,
    model: row.model,
    status: row.status,
    lane: row.lane,
    currentTaskId: row.current_task_id,
    sessionId: row.session_id,
    pid: row.pid,
    cwd: row.cwd,
    tokensIn: row.tokens_in,
    tokensOut: row.tokens_out,
    cost: row.cost,
    progress: row.progress,
    throughput: parseJson(row.throughput, []),
    capabilities: parseJson(row.capabilities, []),
    accent: row.accent,
    origin: row.origin,
    lastHeartbeat: row.last_heartbeat,
    createdAt: row.created_at,
    updatedAt: row.updated_at,
  };

export const toTask = (row) =>
  row && {
    id: row.id,
    missionId: row.mission_id,
    title: row.title,
    description: row.description,
    lane: row.lane,
    kind: row.kind,
    status: row.status,
    priority: row.priority,
    assigneeId: row.assignee_id,
    dependsOn: parseJson(row.depends_on, []),
    issueNumber: row.issue_number,
    prUrl: row.pr_url,
    branch: row.branch,
    progress: row.progress,
    estimate: row.estimate,
    tags: parseJson(row.tags, []),
    createdAt: row.created_at,
    updatedAt: row.updated_at,
    startedAt: row.started_at,
    completedAt: row.completed_at,
  };

export const toLeanUnit = (row) =>
  row && {
    id: row.id,
    taskId: row.task_id,
    name: row.name,
    file: row.file,
    statementLean: row.statement_lean,
    statementNl: row.statement_nl,
    backtranslation: row.backtranslation,
    status: row.status,
    diagnostics: parseJson(row.diagnostics, []),
    axioms: parseJson(row.axioms, []),
    fidelity: row.fidelity,
    hash: row.hash,
    reviewerId: row.reviewer_id,
    lastCheckedAt: row.last_checked_at,
    createdAt: row.created_at,
    updatedAt: row.updated_at,
  };

export const toReview = (row) =>
  row && {
    id: row.id,
    unitId: row.unit_id,
    taskId: row.task_id,
    reviewerId: row.reviewer_id,
    verdict: row.verdict,
    notes: row.notes,
    fidelity: row.fidelity,
    createdAt: row.created_at,
    updatedAt: row.updated_at,
  };

export const toMessage = (row) =>
  row && {
    id: row.id,
    missionId: row.mission_id,
    agentId: row.agent_id,
    taskId: row.task_id,
    kind: row.kind,
    body: row.body,
    createdAt: row.created_at,
    meta: parseJson(row.meta, {}),
  };

export const toSession = (row) =>
  row && {
    id: row.id,
    source: row.source,
    path: row.path,
    title: row.title,
    model: row.model,
    cwd: row.cwd,
    tokens: row.tokens,
    turns: row.turns,
    status: row.status,
    origin: row.origin,
    lastActivity: row.last_activity,
    importedAgentId: row.imported_agent_id,
  };

export const toMission = (row) =>
  row && {
    id: row.id,
    title: row.title,
    objective: row.objective,
    brief: row.brief,
    status: row.status,
    target: row.target,
    createdAt: row.created_at,
    updatedAt: row.updated_at,
  };

export const toEvent = (row) =>
  row && {
    id: row.id,
    type: row.type,
    entity: row.entity,
    payload: parseJson(row.payload, {}),
    createdAt: row.created_at,
  };

export function getSetting(key, fallback = null) {
  const row = db.prepare('SELECT value FROM settings WHERE key = ?').get(key);
  return row ? parseJson(row.value, fallback) : fallback;
}

export function setSetting(key, value) {
  db.prepare(
    'INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value',
  ).run(key, JSON.stringify(value));
}

export function allAgents() {
  return db.prepare('SELECT * FROM agents ORDER BY name').all().map(toAgent);
}

export function allTasks() {
  return db
    .prepare('SELECT * FROM tasks ORDER BY priority ASC, created_at ASC')
    .all()
    .map(toTask);
}

export function snapshot() {
  return {
    mission: toMission(db.prepare('SELECT * FROM missions WHERE status = ? LIMIT 1').get('active')),
    agents: allAgents(),
    tasks: allTasks(),
    leanUnits: db
      .prepare('SELECT * FROM lean_units ORDER BY created_at ASC')
      .all()
      .map(toLeanUnit),
    reviews: db
      .prepare('SELECT * FROM reviews ORDER BY updated_at DESC')
      .all()
      .map(toReview),
    messages: db
      .prepare(
        "SELECT * FROM messages WHERE created_at >= datetime('now', '-7 days') ORDER BY created_at DESC LIMIT 120",
      )
      .all()
      .map(toMessage),
    sessions: db
      .prepare('SELECT * FROM sessions ORDER BY last_activity DESC LIMIT 40')
      .all()
      .map(toSession),
    events: db
      .prepare('SELECT * FROM events ORDER BY created_at DESC LIMIT 200')
      .all()
      .map(toEvent),
    settings: Object.fromEntries(
      db
        .prepare('SELECT key, value FROM settings')
        .all()
        .map((row) => [row.key, parseJson(row.value, null)]),
    ),
    server: {
      now: nowIso(),
      pid: process.pid,
      lean: process.env.SWARMDESK_LEAN || 'lean',
      db: DB_FILE,
    },
  };
}

export function resetDb() {
  for (const table of [
    'events',
    'messages',
    'reviews',
    'lean_units',
    'tasks',
    'agents',
    'sessions',
    'missions',
    'settings',
  ]) {
    db.exec(`DELETE FROM ${table}`);
  }
}
