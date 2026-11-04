import express from 'express';
import {
  allAgents,
  allTasks,
  db,
  emitEvent,
  getSetting,
  nowIso,
  setSetting,
  snapshot,
  toAgent,
  toEvent,
  toLeanUnit,
  toMessage,
  toReview,
  toSession,
  toTask,
  uid,
} from './db.mjs';
import { checkAll, checkUnit, leanAvailable, readUnitFile, recomputeFidelity, submitBacktranslation } from './lean.mjs';
import { detectApps, integrationSnippets, launchAgent, stopAgent, supervised } from './supervisor.mjs';
import { importSession, scanSessions } from './sessions.mjs';
import { demoState, setPaused, tick } from './simulator.mjs';
import { similarity, wordDiff } from './text.mjs';

export const api = express.Router();

const fail = (res, message, code = 400, extra = {}) =>
  res.status(code).json({ error: message, ...extra });

const statusOf = (rows) => {
  const out = {};
  for (const row of rows) out[row.status] = (out[row.status] || 0) + 1;
  return out;
};

function activeMissionId() {
  return db.prepare("SELECT id FROM missions WHERE status = 'active' LIMIT 1").get()?.id
    || db.prepare('SELECT id FROM missions LIMIT 1').get()?.id;
}

function addMessage({ agentId = null, taskId = null, kind = 'note', body, meta = {} }) {
  const id = uid('msg');
  db.prepare(
    `INSERT INTO messages (id, mission_id, agent_id, task_id, kind, body, created_at, meta)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).run(id, activeMissionId(), agentId, taskId, kind, body, nowIso(), JSON.stringify(meta));
  emitEvent('message.sent', 'message', { id, agentId, taskId, kind });
  return toMessage(db.prepare('SELECT * FROM messages WHERE id = ?').get(id));
}

// ---------------------------------------------------------------- snapshot

api.get('/state', (_req, res) => {
  res.json({ ...snapshot(), demo: demoState() });
});

api.get('/stats', (_req, res) => {
  const agents = allAgents();
  const tasks = allTasks();
  const units = db.prepare('SELECT status FROM lean_units').all();
  const reviews = db.prepare('SELECT verdict FROM reviews').all();
  res.json({
    agents: {
      total: agents.length,
      online: agents.filter((a) => !['offline'].includes(a.status)).length,
      byStatus: statusOf(agents),
      tokens: agents.reduce((sum, a) => sum + a.tokensIn + a.tokensOut, 0),
      cost: Number(agents.reduce((sum, a) => sum + a.cost, 0).toFixed(2)),
    },
    tasks: {
      total: tasks.length,
      byStatus: statusOf(tasks),
      running: tasks.filter((t) => t.status === 'running').length,
      completion: tasks.length
        ? Number((tasks.filter((t) => t.status === 'done').length / tasks.length).toFixed(3))
        : 0,
    },
    lean: {
      total: units.length,
      byStatus: statusOf(units),
      verified: units.filter((u) => u.status === 'verified').length,
      axioms: db.prepare('SELECT axioms FROM lean_units').all()
        .reduce((sum, row) => {
          try { return sum + (JSON.parse(row.axioms) || []).length; } catch { return sum; }
        }, 0),
    },
    reviews: {
      total: reviews.length,
      pending: reviews.filter((r) => r.verdict === 'pending').length,
    },
    now: nowIso(),
  });
});

api.get('/health', (_req, res) => {
  res.json({
    ok: true,
    uptime: Math.round(process.uptime()),
    pid: process.pid,
    demo: demoState(),
    lean: leanAvailable(),
    supervised: supervised(),
  });
});

// ---------------------------------------------------------------- mission

api.get('/missions', (_req, res) => {
  res.json(db.prepare('SELECT * FROM missions ORDER BY created_at').all());
});

api.post('/missions/:id/decompose', (req, res) => {
  const mission = db.prepare('SELECT * FROM missions WHERE id = ?').get(req.params.id);
  if (!mission) return fail(res, 'unknown mission', 404);
  const text = String(req.body.text || '').trim();
  if (!text) return fail(res, 'text is required');
  const lane = String(req.body.lane || 'plan').toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-|-$/g, '') || 'plan';
  const lines = text.split(/\r?\n/);
  let nextIssue = (db.prepare('SELECT MAX(issue_number) AS n FROM tasks').get().n || 100) + 1;
  let currentMilestone = null;
  let currentSectionTasks = [];
  let lastSectionTasks = [];
  let section = 'Plan';
  const created = [];

  const insert = (title, kind, dependsOn, tags) => {
    const id = uid('tk');
    const now = nowIso();
    const deps = [...new Set(dependsOn)].slice(0, 12);
    db.prepare(
      `INSERT INTO tasks (id, mission_id, title, description, lane, kind, status, priority,
         assignee_id, depends_on, issue_number, pr_url, branch, progress, estimate, tags,
         created_at, updated_at, started_at, completed_at)
       VALUES (?, ?, ?, ?, ?, ?, 'backlog', 3, NULL, ?, ?, NULL, ?, 0, 'M', ?, ?, ?, NULL, NULL)`,
    ).run(
      id, mission.id, title, `Imported from plan section "${section}". Acceptance must name source-bound evidence.`,
      lane, kind, JSON.stringify(deps), nextIssue,
      `swarm/${lane}/${id}`, JSON.stringify(['imported', ...tags]),
      now, now,
    );
    nextIssue += 1;
    created.push({ id, title, dependsOn: deps, kind });
    return id;
  };

  for (const raw of lines) {
    const line = raw.trimEnd();
    const heading = line.match(/^#{1,4}\s+(.+?)\s*#*$/);
    if (heading) {
      lastSectionTasks = currentSectionTasks;
      section = heading[1].replace(/[*_`]/g, '').trim().slice(0, 120);
      const milestone = insert(section, 'research', lastSectionTasks, ['milestone']);
      currentMilestone = milestone;
      currentSectionTasks = [milestone];
      continue;
    }
    const bullet = line.match(/^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s*)?(.+)$/);
    if (!bullet) continue;
    const title = bullet[1].replace(/[*_`]/g, '').trim();
    if (title.length < 3) continue;
    let kind = 'build';
    if (/\b(verify|validate|test|audit|review)\b/i.test(title)) kind = 'review';
    else if (/\b(research|investigate|explore|compare)\b/i.test(title)) kind = 'research';
    else if (/\b(design|ui|interface)\b/i.test(title)) kind = 'design';
    else if (/\b(doc|docs|write|prd)\b/i.test(title)) kind = 'docs';
    const id = insert(title.slice(0, 180), kind, currentMilestone ? [currentMilestone] : lastSectionTasks, []);
    currentSectionTasks.push(id);
    if (created.length >= 180) break;
  }
  if (!created.length) return fail(res, 'no headings or bullet items were recognised');
  emitEvent('mission.decomposed', 'mission', { id: mission.id, created: created.length, lane });
  res.status(201).json({ created: created.length, lane, tasks: created });
});

api.patch('/missions/:id', (req, res) => {
  const row = db.prepare('SELECT * FROM missions WHERE id = ?').get(req.params.id);
  if (!row) return fail(res, 'unknown mission', 404);
  const fields = ['title', 'objective', 'brief', 'target', 'status'];
  const updates = [];
  const values = [];
  for (const field of fields) {
    if (req.body[field] != null) {
      updates.push(`${field} = ?`);
      values.push(String(req.body[field]));
    }
  }
  if (!updates.length) return fail(res, 'no supported fields');
  updates.push('updated_at = ?');
  values.push(nowIso(), req.params.id);
  db.prepare(`UPDATE missions SET ${updates.join(', ')} WHERE id = ?`).run(...values);
  emitEvent('mission.updated', 'mission', { id: req.params.id });
  res.json(db.prepare('SELECT * FROM missions WHERE id = ?').get(req.params.id));
});

// ---------------------------------------------------------------- agents

api.get('/agents', (_req, res) => {
  res.json(allAgents());
});

api.post('/agents', (req, res) => {
  const { name, kind = 'custom', role = 'Swarm agent', model = 'unknown', lane = 'general' } = req.body;
  if (!name || !String(name).trim()) return fail(res, 'name is required');
  if (!['codex', 'qoder', 'dsh', 'custom', 'sim'].includes(kind)) return fail(res, `unsupported kind ${kind}`);
  const id = uid('ag');
  const now = nowIso();
  const accent = { codex: '#39d98a', qoder: '#5b9dff', dsh: '#b18cff', custom: '#ffc861', sim: '#8fa3bf' }[kind];
  db.prepare(
    `INSERT INTO agents (id, name, kind, role, model, status, lane, current_task_id, session_id,
       pid, cwd, tokens_in, tokens_out, cost, progress, throughput, capabilities, accent, origin,
       last_heartbeat, created_at, updated_at)
     VALUES (?, ?, ?, ?, ?, 'idle', ?, NULL, NULL, NULL, NULL, 0, 0, 0, 0, '[]', ?, ?, 'local', ?, ?, ?)`,
  ).run(
    id, String(name).trim(), kind, String(role), String(model), String(lane),
    JSON.stringify(req.body.capabilities || []), accent, now, now, now,
  );
  emitEvent('agent.registered', 'agent', { id, name, kind });
  res.status(201).json(toAgent(db.prepare('SELECT * FROM agents WHERE id = ?').get(id)));
});

api.patch('/agents/:id', (req, res) => {
  const row = db.prepare('SELECT * FROM agents WHERE id = ?').get(req.params.id);
  if (!row) return fail(res, 'unknown agent', 404);
  const allowed = {
    name: 'name', role: 'role', model: 'model', lane: 'lane',
    status: 'status', currentTaskId: 'current_task_id', accent: 'accent',
  };
  const updates = [];
  const values = [];
  for (const [field, column] of Object.entries(allowed)) {
    if (req.body[field] !== undefined) {
      updates.push(`${column} = ?`);
      values.push(req.body[field]);
    }
  }
  if (req.body.capabilities !== undefined) {
    updates.push('capabilities = ?');
    values.push(JSON.stringify(req.body.capabilities));
  }
  if (!updates.length) return fail(res, 'no supported fields');
  updates.push('updated_at = ?');
  values.push(nowIso(), req.params.id);
  db.prepare(`UPDATE agents SET ${updates.join(', ')} WHERE id = ?`).run(...values);
  emitEvent('agent.updated', 'agent', { id: req.params.id });
  res.json(toAgent(db.prepare('SELECT * FROM agents WHERE id = ?').get(req.params.id)));
});

api.post('/agents/:id/heartbeat', (req, res) => {
  const row = db.prepare('SELECT * FROM agents WHERE id = ?').get(req.params.id);
  if (!row) return fail(res, 'unknown agent', 404);
  db.prepare('UPDATE agents SET last_heartbeat = ?, updated_at = ? WHERE id = ?')
    .run(nowIso(), nowIso(), req.params.id);
  res.json({ ok: true, agentId: req.params.id, at: nowIso() });
});

api.post('/agents/:id/spawn', (req, res) => {
  if (req.body.mode === 'simulate') {
    const row = db.prepare('SELECT * FROM agents WHERE id = ?').get(req.params.id);
    if (!row) return fail(res, 'unknown agent', 404);
    db.prepare(
      "UPDATE agents SET status = 'working', origin = 'demo', last_heartbeat = ?, updated_at = ? WHERE id = ?",
    ).run(nowIso(), nowIso(), req.params.id);
    emitEvent('agent.launched', 'agent', { id: row.id, mode: 'simulate' });
    return res.json({ agentId: row.id, mode: 'simulate' });
  }
  try {
    const result = launchAgent(req.params.id, req.body);
    res.json(result);
  } catch (error) {
    fail(res, error.message, 409);
  }
});

api.post('/agents/:id/stop', (req, res) => {
  try {
    res.json(stopAgent(req.params.id, { force: Boolean(req.body.force) }));
  } catch (error) {
    fail(res, error.message, 409);
  }
});

// ---------------------------------------------------------------- tasks

api.get('/tasks', (req, res) => {
  let rows = allTasks();
  if (req.query.status) rows = rows.filter((t) => t.status === req.query.status);
  if (req.query.lane) rows = rows.filter((t) => t.lane === req.query.lane);
  if (req.query.assignee) rows = rows.filter((t) => t.assigneeId === req.query.assignee);
  res.json(rows);
});

api.post('/tasks', (req, res) => {
  const { title, lane = 'general', kind = 'build', description = '', priority = 3, dependsOn = [], assigneeId = null } = req.body;
  if (!title || !String(title).trim()) return fail(res, 'title is required');
  const deps = Array.isArray(dependsOn) ? dependsOn : [];
  for (const dep of deps) {
    if (!db.prepare('SELECT id FROM tasks WHERE id = ?').get(dep)) return fail(res, `unknown dependency ${dep}`);
  }
  if (assigneeId && !db.prepare('SELECT id FROM agents WHERE id = ?').get(assigneeId)) {
    return fail(res, `unknown assignee ${assigneeId}`);
  }
  const id = uid('tk');
  const now = nowIso();
  const branch = `swarm/${String(lane).replace(/[^a-z0-9-]/gi, '-')}/${id}`;
  db.prepare(
    `INSERT INTO tasks (id, mission_id, title, description, lane, kind, status, priority,
       assignee_id, depends_on, issue_number, pr_url, branch, progress, estimate, tags,
       created_at, updated_at, started_at, completed_at)
     VALUES (?, ?, ?, ?, ?, ?, 'backlog', ?, ?, ?, NULL, NULL, ?, 0, ?, ?, ?, ?, NULL, NULL)`,
  ).run(
    id, activeMissionId(), String(title).trim(), String(description), String(lane), String(kind),
    Number(priority) || 3, assigneeId, JSON.stringify(deps), branch,
    req.body.estimate || 'M', JSON.stringify(req.body.tags || [lane, kind]), now, now,
  );
  emitEvent('task.created', 'task', { id, title, lane });
  res.status(201).json(toTask(db.prepare('SELECT * FROM tasks WHERE id = ?').get(id)));
});

api.patch('/tasks/:id', (req, res) => {
  const row = db.prepare('SELECT * FROM tasks WHERE id = ?').get(req.params.id);
  if (!row) return fail(res, 'unknown task', 404);
  const allowed = {
    title: 'title', description: 'description', lane: 'lane', kind: 'kind', status: 'status',
    priority: 'priority', assigneeId: 'assignee_id', prUrl: 'pr_url', progress: 'progress',
    estimate: 'estimate', branch: 'branch',
  };
  const updates = [];
  const values = [];
  for (const [field, column] of Object.entries(allowed)) {
    if (req.body[field] !== undefined) {
      updates.push(`${column} = ?`);
      values.push(req.body[field]);
    }
  }
  if (req.body.dependsOn !== undefined) {
    const deps = req.body.dependsOn || [];
    for (const dep of deps) {
      if (!db.prepare('SELECT id FROM tasks WHERE id = ?').get(dep)) return fail(res, `unknown dependency ${dep}`);
    }
    updates.push('depends_on = ?');
    values.push(JSON.stringify(deps));
  }
  if (req.body.tags !== undefined) {
    updates.push('tags = ?');
    values.push(JSON.stringify(req.body.tags));
  }
  if (!updates.length) return fail(res, 'no supported fields');
  if (req.body.status === 'done') {
    updates.push('completed_at = ?', 'progress = 100');
    values.push(nowIso());
  }
  updates.push('updated_at = ?');
  values.push(nowIso(), req.params.id);
  db.prepare(`UPDATE tasks SET ${updates.join(', ')} WHERE id = ?`).run(...values);
  emitEvent('task.updated', 'task', { id: req.params.id, status: req.body.status });
  res.json(toTask(db.prepare('SELECT * FROM tasks WHERE id = ?').get(req.params.id)));
});

api.post('/tasks/:id/claim', (req, res) => {
  const task = db.prepare('SELECT * FROM tasks WHERE id = ?').get(req.params.id);
  if (!task) return fail(res, 'unknown task', 404);
  const agentId = req.body.agentId;
  const agent = agentId ? db.prepare('SELECT * FROM agents WHERE id = ?').get(agentId) : null;
  if (!agent) return fail(res, 'agentId must name a registered agent');
  if (!['ready', 'backlog'].includes(task.status)) {
    return fail(res, `task is ${task.status}, not claimable`, 409);
  }
  if (task.assignee_id && task.assignee_id !== agent.id && !req.body.force) {
    return fail(res, `task is assigned to ${task.assignee_id}`, 409);
  }
  const now = nowIso();
  db.prepare(
    `UPDATE tasks SET status = 'running', assignee_id = ?, started_at = COALESCE(started_at, ?),
       updated_at = ? WHERE id = ?`,
  ).run(agent.id, now, now, task.id);
  db.prepare(
    "UPDATE agents SET current_task_id = ?, status = 'working', last_heartbeat = ?, updated_at = ? WHERE id = ?",
  ).run(task.id, now, now, agent.id);
  emitEvent('task.claimed', 'task', { id: task.id, title: task.title, agentId: agent.id });
  res.json({
    task: toTask(db.prepare('SELECT * FROM tasks WHERE id = ?').get(task.id)),
    agent: toAgent(db.prepare('SELECT * FROM agents WHERE id = ?').get(agent.id)),
  });
});

api.post('/tasks/:id/report', (req, res) => {
  const task = db.prepare('SELECT * FROM tasks WHERE id = ?').get(req.params.id);
  if (!task) return fail(res, 'unknown task', 404);
  const outcome = String(req.body.outcome || req.body.status || '').toLowerCase();
  const mapping = {
    done: 'done', completed: 'done', complete: 'done', success: 'done',
    review: 'review', submitted: 'review',
    blocked: 'blocked', failed: 'blocked', error: 'blocked',
    running: 'running', progress: 'running',
  };
  const status = mapping[outcome];
  if (!status) return fail(res, `unsupported outcome ${outcome}`);
  const agentId = req.body.agentId || task.assignee_id;
  const agent = agentId ? db.prepare('SELECT * FROM agents WHERE id = ?').get(agentId) : null;
  if (req.body.agentId) {
    if (task.assignee_id && task.assignee_id !== req.body.agentId) {
      return fail(res, `task is leased to ${task.assignee_id}; claim it before reporting`, 409);
    }
    if (!task.assignee_id) {
      return fail(res, 'task is unassigned; claim it before reporting', 409);
    }
    if (!['running', 'review', 'blocked'].includes(task.status)) {
      return fail(res, `task is ${task.status}; claim and start it before reporting`, 409);
    }
  }
  const now = nowIso();
  const progress = status === 'done' || status === 'review'
    ? 100
    : Math.max(task.progress, Number(req.body.progress) || task.progress);
  db.prepare(
    `UPDATE tasks SET status = ?, progress = ?, pr_url = COALESCE(?, pr_url),
       completed_at = COALESCE(?, completed_at), updated_at = ? WHERE id = ?`,
  ).run(status, progress, req.body.prUrl || null, status === 'done' ? now : null, now, task.id);
  if (agent) {
    const agentStatus = { done: 'idle', review: 'reviewing', blocked: 'blocked', running: 'working' }[status];
    db.prepare(
      `UPDATE agents SET status = ?, current_task_id = ?, last_heartbeat = ?, updated_at = ? WHERE id = ?`,
    ).run(
      agentStatus,
      status === 'done' ? null : task.id,
      now,
      now,
      agent.id,
    );
  }
  const summary = String(req.body.summary || req.body.note || '').trim();
  if (summary) {
    addMessage({
      agentId: agent?.id || null,
      taskId: task.id,
      kind: status === 'review' ? 'review' : 'handoff',
      body: summary,
      meta: { outcome: status, simulated: Boolean(req.body.simulated) },
    });
  }
  emitEvent(`task.${status}`, 'task', {
    id: task.id, title: task.title, agentId: agent?.id || null, outcome: status,
  });
  res.json(toTask(db.prepare('SELECT * FROM tasks WHERE id = ?').get(task.id)));
});

api.post('/tasks/:id/retry', (req, res) => {
  const task = db.prepare('SELECT * FROM tasks WHERE id = ?').get(req.params.id);
  if (!task) return fail(res, 'unknown task', 404);
  db.prepare(
    "UPDATE tasks SET status = 'ready', assignee_id = NULL, progress = 0, completed_at = NULL, updated_at = ? WHERE id = ?",
  ).run(nowIso(), task.id);
  if (task.assignee_id) {
    db.prepare(
      "UPDATE agents SET current_task_id = NULL, status = 'idle', updated_at = ? WHERE id = ? AND current_task_id = ?",
    ).run(nowIso(), task.assignee_id, task.id);
  }
  emitEvent('task.retried', 'task', { id: task.id, title: task.title });
  res.json(toTask(db.prepare('SELECT * FROM tasks WHERE id = ?').get(task.id)));
});

// ---------------------------------------------------------------- lean

api.get('/lean', (req, res) => {
  let units = db.prepare('SELECT * FROM lean_units ORDER BY created_at').all().map(toLeanUnit);
  if (req.query.status) units = units.filter((u) => u.status === req.query.status);
  res.json(units);
});

function producerOf(unit) {
  if (!unit?.taskId) return null;
  return db.prepare('SELECT assignee_id FROM tasks WHERE id = ?').get(unit.taskId)?.assignee_id || null;
}

api.get('/lean/:id', (req, res) => {
  const row = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(req.params.id);
  if (!row) return fail(res, 'unknown Lean unit', 404);
  const unit = toLeanUnit(row);
  res.json({
    ...unit,
    producerId: producerOf(unit),
    source: readUnitFile(unit.id),
    diff: unit.backtranslation ? diffText(unit.statementNl, unit.backtranslation) : null,
  });
});

api.post('/lean/:id/check', async (req, res) => {
  try {
    const result = await checkUnit(req.params.id);
    res.json(result);
  } catch (error) {
    fail(res, error.message, 409);
  }
});

api.post('/lean/check-all', async (req, res) => {
  try {
    const results = await checkAll({ onlyStale: req.body.onlyStale !== false });
    res.json({ checked: results.length, results });
  } catch (error) {
    fail(res, error.message, 500);
  }
});

api.patch('/lean/:id', (req, res) => {
  const row = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(req.params.id);
  if (!row) return fail(res, 'unknown Lean unit', 404);
  const unit = toLeanUnit(row);
  const updates = [];
  const values = [];
  if (req.body.statementNl !== undefined) {
    updates.push('statement_nl = ?');
    values.push(String(req.body.statementNl));
  }
  if (req.body.name !== undefined) {
    updates.push('name = ?');
    values.push(String(req.body.name));
  }
  let statementChanged = false;
  if (req.body.statementLean !== undefined && String(req.body.statementLean) !== unit.statementLean) {
    updates.push('statement_lean = ?', 'status = ?', 'hash = NULL', 'last_checked_at = NULL',
      'diagnostics = ?', 'axioms = ?');
    values.push(String(req.body.statementLean), 'pending', '[]', '[]');
    statementChanged = true;
  }
  if (!updates.length) return fail(res, 'no supported fields');
  const nextNl = req.body.statementNl !== undefined ? String(req.body.statementNl) : unit.statementNl;
  const nextBt = unit.backtranslation;
  const fidelity = nextBt ? similarity(nextNl, nextBt) : unit.fidelity;
  updates.push('fidelity = ?', 'updated_at = ?');
  values.push(fidelity, nowIso(), req.params.id);
  db.prepare(`UPDATE lean_units SET ${updates.join(', ')} WHERE id = ?`).run(...values);
  if (statementChanged) {
    emitEvent('lean.statement_changed', 'lean', { id: unit.id, name: unit.name });
  } else {
    emitEvent('lean.note_updated', 'lean', { id: unit.id, name: unit.name, fidelity });
  }
  res.json(toLeanUnit(db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unit.id)));
});

api.post('/lean/:id/fidelity', (req, res) => {
  try {
    res.json(recomputeFidelity(req.params.id));
  } catch (error) {
    fail(res, error.message, 404);
  }
});

api.post('/lean/:id/backtranslation', (req, res) => {
  try {
    const unit = submitBacktranslation(req.params.id, req.body.text, { agentId: req.body.agentId || null });
    res.json(unit);
  } catch (error) {
    fail(res, error.message, 409);
  }
});

api.post('/lean/:id/backtranslation-request', (req, res) => {
  const row = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(req.params.id);
  if (!row) return fail(res, 'unknown Lean unit', 404);
  const unit = toLeanUnit(row);
  const producer = producerOf(unit);
  const reviewers = allAgents().filter(
    (a) => !['offline'].includes(a.status) && a.id !== unit.reviewerId && a.id !== producer,
  );
  const chosen = req.body.agentId
    ? reviewers.find((a) => a.id === req.body.agentId)
    : reviewers.find((a) => a.capabilities.includes('backtranslation')) || reviewers[0];
  if (req.body.agentId && !chosen) {
    return fail(res, 'requested agent is the producer or the bound reviewer; independence would be violated', 409);
  }
  const id = uid('tk');
  const now = nowIso();
  db.prepare(
    `INSERT INTO tasks (id, mission_id, title, description, lane, kind, status, priority,
       assignee_id, depends_on, issue_number, pr_url, branch, progress, estimate, tags,
       created_at, updated_at, started_at, completed_at)
     VALUES (?, ?, ?, ?, 'lean', 'lean', 'ready', 2, ?, '[]', NULL, NULL, NULL, 0, 'M', ?, ?, ?, NULL, NULL)`,
  ).run(
    id,
    activeMissionId(),
    `Backtranslate ${unit.name} independently`,
    `Read only the Lean statement of ${unit.id}, reconstruct its natural-language meaning, then submit it via MCP (submit_backtranslation) or the CLI. Do not read the existing NL note before submitting.`,
    chosen?.id || null,
    JSON.stringify(['backtranslation', unit.id]),
    now,
    now,
  );
  addMessage({
    agentId: null,
    taskId: id,
    kind: 'system',
    body: `Independent backtranslation requested for ${unit.name}. Reviewer independence is enforced: the producer of the Lean statement is not eligible.`,
    meta: { unitId: unit.id },
  });
  emitEvent('lean.backtranslation_requested', 'lean', { id: unit.id, taskId: id, agentId: chosen?.id || null });
  res.status(201).json(toTask(db.prepare('SELECT * FROM tasks WHERE id = ?').get(id)));
});

// ---------------------------------------------------------------- reviews

api.get('/reviews', (req, res) => {
  let rows = db.prepare('SELECT * FROM reviews ORDER BY updated_at DESC').all().map(toReview);
  if (req.query.verdict) rows = rows.filter((r) => r.verdict === req.query.verdict);
  res.json(rows);
});

api.post('/reviews', (req, res) => {
  const { unitId, reviewerId, notes = '' } = req.body;
  const unit = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId);
  if (!unit) return fail(res, 'unknown Lean unit');
  const reviewer = db.prepare('SELECT * FROM agents WHERE id = ?').get(reviewerId);
  if (!reviewer) return fail(res, 'unknown reviewer');
  if (producerOf(toLeanUnit(unit)) === reviewerId) {
    return fail(res, 'reviewer is the producer of this unit; independence would be violated', 409);
  }
  const id = uid('rv');
  const now = nowIso();
  db.prepare(
    `INSERT INTO reviews (id, unit_id, task_id, reviewer_id, verdict, notes, fidelity, created_at, updated_at)
     VALUES (?, ?, ?, ?, 'pending', ?, ?, ?, ?)`,
  ).run(id, unitId, unit.task_id, reviewerId, String(notes), unit.fidelity, now, now);
  emitEvent('review.opened', 'review', { id, unitId, reviewerId });
  res.status(201).json(toReview(db.prepare('SELECT * FROM reviews WHERE id = ?').get(id)));
});

api.post('/reviews/:id/verdict', (req, res) => {
  const review = db.prepare('SELECT * FROM reviews WHERE id = ?').get(req.params.id);
  if (!review) return fail(res, 'unknown review', 404);
  const verdict = String(req.body.verdict || '').toLowerCase();
  if (!['accept', 'repair', 'reject', 'pending'].includes(verdict)) {
    return fail(res, 'verdict must be accept, repair, reject or pending');
  }
  const unitRow = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(review.unit_id);
  if (!unitRow) return fail(res, 'review has no Lean unit', 409);
  const unit = toLeanUnit(unitRow);
  const threshold = Number(getSetting('fidelityThreshold', 0.9));

  if (verdict === 'accept') {
    const kernelErrors = unit.diagnostics.filter((d) => d.severity === 'error');
    if (kernelErrors.length) {
      return fail(res, 'cannot accept: Lean diagnostics contain errors', 409, { diagnostics: kernelErrors });
    }
    if (unit.status === 'pending') {
      return fail(res, 'cannot accept: the statement was never kernel-checked or still contains sorry', 409);
    }
    if (unit.fidelity != null && unit.fidelity < threshold && !req.body.overrideFidelity) {
      return fail(
        res,
        `cannot accept: lexical fidelity ${unit.fidelity} is below the ${threshold} gate`,
        409,
        { fidelity: unit.fidelity, threshold, hint: 'set overrideFidelity with a written reason to override' },
      );
    }
    db.prepare("UPDATE lean_units SET status = 'verified', updated_at = ? WHERE id = ?")
      .run(nowIso(), unit.id);
  } else if (verdict === 'repair') {
    db.prepare("UPDATE lean_units SET status = 'mismatch', updated_at = ? WHERE id = ?")
      .run(nowIso(), unit.id);
  } else if (verdict === 'reject') {
    db.prepare("UPDATE lean_units SET status = 'failing', updated_at = ? WHERE id = ?")
      .run(nowIso(), unit.id);
  }

  const now = nowIso();
  db.prepare('UPDATE reviews SET verdict = ?, notes = ?, fidelity = ?, updated_at = ? WHERE id = ?')
    .run(verdict, String(req.body.notes ?? review.notes), unit.fidelity, now, review.id);
  addMessage({
    agentId: review.reviewer_id,
    taskId: review.task_id,
    kind: 'review',
    body: `Verdict ${verdict.toUpperCase()} on ${unit.name}${req.body.notes ? ` — ${req.body.notes}` : ''}`,
    meta: { unitId: unit.id, reviewId: review.id, verdict, override: Boolean(req.body.overrideFidelity) },
  });
  emitEvent(`review.${verdict}`, 'review', { id: review.id, unitId: unit.id, verdict });
  res.json({
    review: toReview(db.prepare('SELECT * FROM reviews WHERE id = ?').get(review.id)),
    unit: toLeanUnit(db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unit.id)),
  });
});

// ---------------------------------------------------------------- messages and events

api.get('/messages', (req, res) => {
  const limit = Math.min(Number(req.query.limit) || 100, 500);
  let rows = db.prepare('SELECT * FROM messages ORDER BY created_at DESC LIMIT ?').all(limit).map(toMessage);
  if (req.query.agent) rows = rows.filter((m) => m.agentId === req.query.agent);
  res.json(rows);
});

api.post('/messages', (req, res) => {
  const body = String(req.body.body || '').trim();
  if (!body) return fail(res, 'body is required');
  const agentId = req.body.agentId || null;
  if (agentId && !db.prepare('SELECT id FROM agents WHERE id = ?').get(agentId)) {
    return fail(res, 'unknown agent');
  }
  const message = addMessage({
    agentId,
    taskId: req.body.taskId || null,
    kind: req.body.kind || 'note',
    body,
    meta: req.body.meta || {},
  });
  res.status(201).json(message);
});

api.get('/events', (req, res) => {
  const limit = Math.min(Number(req.query.limit) || 100, 500);
  let rows = db.prepare('SELECT * FROM events ORDER BY created_at DESC LIMIT ?').all(limit).map(toEvent);
  if (req.query.type) rows = rows.filter((e) => e.type === req.query.type);
  if (req.query.since) rows = rows.filter((e) => e.createdAt > req.query.since);
  res.json(rows);
});

// ---------------------------------------------------------------- sessions

api.get('/sessions', (req, res) => {
  const limit = Math.min(Number(req.query.limit) || 60, 200);
  let rows = db.prepare('SELECT * FROM sessions ORDER BY last_activity DESC LIMIT ?').all(limit).map(toSession);
  if (req.query.source) rows = rows.filter((s) => s.source === req.query.source);
  res.json(rows);
});

api.post('/sessions/scan', (_req, res) => {
  try {
    res.json(scanSessions());
  } catch (error) {
    fail(res, error.message, 500);
  }
});

api.post('/sessions/:id/import', (req, res) => {
  try {
    const agent = importSession(req.params.id);
    res.status(201).json({ agent: toAgent(agent), session: toSession(db.prepare('SELECT * FROM sessions WHERE id = ?').get(req.params.id)) });
  } catch (error) {
    fail(res, error.message, 409);
  }
});

// ---------------------------------------------------------------- integrations

api.get('/integrations', (_req, res) => {
  res.json({
    apps: detectApps(),
    snippets: integrationSnippets(),
    lean: leanAvailable(),
    sessions: db.prepare('SELECT source, COUNT(*) AS n FROM sessions GROUP BY source').all(),
    supervised: supervised(),
  });
});

api.post('/integrations/launch', (req, res) => {
  const preset = detectApps().find((app) => app.id === req.body.preset);
  if (!preset || !preset.available) return fail(res, `app preset ${req.body.preset} is not installed`, 409);
  let agent = db
    .prepare("SELECT * FROM agents WHERE origin = 'local' AND role = 'Desktop runtime' AND kind = ? LIMIT 1")
    .get(preset.kind);
  if (!agent) {
    const id = uid('ag');
    const now = nowIso();
    const accent = { codex: '#39d98a', qoder: '#5b9dff', dsh: '#b18cff', custom: '#ffc861' }[preset.kind];
    db.prepare(
      `INSERT INTO agents (id, name, kind, role, model, status, lane, current_task_id, session_id,
         pid, cwd, tokens_in, tokens_out, cost, progress, throughput, capabilities, accent, origin,
         last_heartbeat, created_at, updated_at)
       VALUES (?, ?, ?, 'Desktop runtime', 'desktop', 'offline', 'general', NULL, NULL, NULL, NULL,
         0, 0, 0, 0, '[]', ?, ?, 'local', ?, ?, ?)`,
    ).run(id, `${preset.label} Desktop`, preset.kind, JSON.stringify(['desktop', 'mcp']), accent, now, now, now);
    agent = db.prepare('SELECT * FROM agents WHERE id = ?').get(id);
    emitEvent('agent.registered', 'agent', { id, name: agent.name, kind: preset.kind });
  }
  try {
    const launch = launchAgent(agent.id, { mode: 'app', preset: preset.id, args: req.body.args, cwd: req.body.cwd });
    res.json({ agent: toAgent(db.prepare('SELECT * FROM agents WHERE id = ?').get(agent.id)), launch });
  } catch (error) {
    fail(res, error.message, 409);
  }
});

api.get('/integrations/probe', (_req, res) => {
  res.json({
    lean: leanAvailable(),
    apps: detectApps().map((app) => ({ id: app.id, available: app.available, path: app.path })),
    scan: { qoder: true, codex: true, dsh: true, at: nowIso() },
  });
});

// ---------------------------------------------------------------- settings and demo

api.get('/settings', (_req, res) => {
  res.json(Object.fromEntries(
    db.prepare('SELECT key, value FROM settings').all().map((row) => {
      try { return [row.key, JSON.parse(row.value)]; } catch { return [row.key, row.value]; }
    }),
  ));
});

api.patch('/settings', (req, res) => {
  const allowed = ['demoMode', 'tickMs', 'fidelityThreshold', 'maxConcurrent', 'autoReview', 'leanAutocheck', 'leanBin', 'leanMode', 'leanRoot'];
  const updates = {};
  for (const key of allowed) {
    if (req.body[key] === undefined) continue;
    if (['tickMs', 'maxConcurrent'].includes(key)) {
      const value = Number(req.body[key]);
      if (!Number.isFinite(value) || value < 250) return fail(res, `${key} must be a number >= 250`);
      setSetting(key, value);
      updates[key] = value;
    } else if (key === 'fidelityThreshold') {
      const value = Number(req.body[key]);
      if (!Number.isFinite(value) || value < 0 || value > 1) return fail(res, 'fidelityThreshold must be 0..1');
      setSetting(key, value);
      updates[key] = value;
    } else if (key === 'leanBin' || key === 'leanRoot') {
      setSetting(key, String(req.body[key]));
      updates[key] = String(req.body[key]);
    } else if (key === 'leanMode') {
      if (!['file', 'lake'].includes(req.body[key])) return fail(res, 'leanMode must be file or lake');
      setSetting(key, req.body[key]);
      updates[key] = req.body[key];
    } else {
      setSetting(key, Boolean(req.body[key]));
      updates[key] = Boolean(req.body[key]);
    }
  }
  if (!Object.keys(updates).length) return fail(res, 'no supported settings');
  emitEvent('settings.updated', 'settings', updates);
  res.json(updates);
});

api.get('/demo', (_req, res) => {
  res.json(demoState());
});

api.post('/demo/tick', (_req, res) => {
  const result = tick();
  if (result.changed) emitEvent('demo.tick', 'settings', { tick: result.tickCount }, { silent: true });
  res.json(result);
});

api.post('/demo/pause', (req, res) => {
  setPaused(req.body.paused ?? true);
  emitEvent('demo.paused', 'settings', { paused: demoState().paused });
  res.json(demoState());
});

api.post('/demo/reset', (req, res) => {
  if ((req.body || {}).confirm !== 'reset') return fail(res, 'send {"confirm":"reset"} to reseed');
  import('./seed.mjs').then(({ seed }) => {
    const result = seed();
    emitEvent('demo.reset', 'mission', result);
    res.json(result);
    setTimeout(() => {
      checkAll({ onlyStale: true }).catch((error) => console.error('[lean] post-reset sweep failed:', error.message));
      try { scanSessions(); } catch (error) { console.error('[scan] post-reset scan failed:', error.message); }
    }, 300);
  }).catch((error) => fail(res, error.message, 500));
});

// ---------------------------------------------------------------- helpers

function diffText(left, right) {
  return { tokens: similarity(left, right), words: wordDiff(left, right) };
}

export function attachApi(app) {
  app.use('/api', api);
  app.use('/api', (_req, res) => res.status(404).json({ error: 'unknown API route' }));
  app.use((error, _req, res, _next) => {
    console.error(error);
    res.status(500).json({ error: error.message || 'internal error' });
  });
}
