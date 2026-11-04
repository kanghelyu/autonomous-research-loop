import {
  allAgents,
  db,
  emitEvent,
  getSetting,
  nowIso,
  uid,
} from './db.mjs';

let paused = false;
let tickCount = 0;

const TASK_TITLES = [
  'Backtranslate lu-{n} on an independent runtime',
  'Repair NL side condition drift',
  'Regression test for the fidelity gate',
  'Harden reviewer independence check',
  'Re-run axiom audit after Lean edit',
  'Add graph edge for cross-lane handoff',
  'Document the lease fallback path',
];

const byId = (id) => db.prepare('SELECT * FROM agents WHERE id = ?').get(id);

export function setPaused(value) {
  paused = Boolean(value);
  return paused;
}

function depsDone(task) {
  if (!task.depends_on) return true;
  let deps = [];
  try {
    deps = JSON.parse(task.depends_on);
  } catch {
    return true;
  }
  if (!deps.length) return true;
  const placeholders = deps.map(() => '?').join(',');
  const done = db
    .prepare(`SELECT COUNT(*) AS n FROM tasks WHERE id IN (${placeholders}) AND status = 'done'`)
    .get(...deps).n;
  return done === deps.length;
}

function claimNext(agent) {
  const candidates = db
    .prepare(
      `SELECT * FROM tasks
       WHERE status = 'ready' AND (assignee_id IS NULL OR assignee_id = ?)
       ORDER BY (lane = ?) DESC, priority ASC, created_at ASC`,
    )
    .all(agent.id, agent.lane);
  const task = candidates.find((candidate) => {
    if (!depsDone(candidate)) return false;
    try {
      if ((JSON.parse(candidate.tags || '[]')).includes('backtranslation')) return false;
    } catch {
      /* unparseable tags do not block a lease */
    }
    return true;
  });
  if (!task) return null;
  db.prepare(
    `UPDATE tasks SET status = 'running', assignee_id = ?, started_at = COALESCE(started_at, ?),
       progress = MAX(progress, 4), updated_at = ? WHERE id = ?`,
  ).run(agent.id, nowIso(), nowIso(), task.id);
  db.prepare(
    `UPDATE agents SET current_task_id = ?, status = 'working', updated_at = ? WHERE id = ?`,
  ).run(task.id, nowIso(), agent.id);
  emitEvent('task.started', 'task', { id: task.id, title: task.title, agentId: agent.id, lane: task.lane });
  return task;
}

function bumpThroughput(value) {
  let list = [];
  try {
    list = JSON.parse(value || '[]');
  } catch {
    list = [];
  }
  const last = list[list.length - 1] || 8;
  const next = Math.max(2, Math.round(last + (Math.random() * 10 - 4)));
  return JSON.stringify([...list.slice(-11), next]);
}

function finishTask(task, agentId) {
  const now = nowIso();
  const inReview = getSetting('autoReview', true);
  if (inReview) {
    db.prepare(
      "UPDATE tasks SET status = 'review', progress = 100, updated_at = ? WHERE id = ?",
    ).run(now, task.id);
    db.prepare(
      "UPDATE agents SET status = 'reviewing', current_task_id = ?, updated_at = ? WHERE id = ?",
    ).run(task.id, now, agentId);
    emitEvent('task.review', 'task', { id: task.id, title: task.title, agentId });
  } else {
    db.prepare(
      "UPDATE tasks SET status = 'done', progress = 100, completed_at = ?, updated_at = ? WHERE id = ?",
    ).run(now, now, task.id);
    db.prepare(
      "UPDATE agents SET status = 'idle', current_task_id = NULL, updated_at = ? WHERE id = ?",
    ).run(now, agentId);
    emitEvent('task.completed', 'task', { id: task.id, title: task.title, agentId });
  }
}

function reviewTask(task, agentId) {
  if (Math.random() > 0.34) return;
  const now = nowIso();
  const pr = `https://github.com/swarmdesk/atlas/pull/${900 + Math.floor(Math.random() * 90)}`;
  db.prepare(
    `UPDATE tasks SET status = 'done', progress = 100, completed_at = ?, pr_url = ?,
       updated_at = ? WHERE id = ?`,
  ).run(now, pr, now, task.id);
  db.prepare(
    "UPDATE agents SET status = 'idle', current_task_id = NULL, updated_at = ? WHERE id = ?",
  ).run(now, agentId);
  emitEvent('review.accepted', 'task', { id: task.id, title: task.title, prUrl: pr, agentId });
}

function promoteBacklog() {
  const rows = db.prepare("SELECT * FROM tasks WHERE status = 'backlog' ORDER BY priority ASC").all();
  for (const task of rows) {
    if (!depsDone(task)) continue;
    db.prepare("UPDATE tasks SET status = 'ready', updated_at = ? WHERE id = ?").run(nowIso(), task.id);
    emitEvent('task.ready', 'task', { id: task.id, title: task.title, lane: task.lane });
    return true;
  }
  return false;
}

function maybeGrowBoard() {
  const active = db
    .prepare("SELECT COUNT(*) AS n FROM tasks WHERE status IN ('ready','running','review')")
    .get().n;
  if (active >= 22) return false;
  const lanes = db
    .prepare("SELECT lane, COUNT(*) AS n FROM tasks GROUP BY lane ORDER BY n ASC LIMIT 1")
    .get();
  if (!lanes) return false;
  const units = db.prepare('SELECT id, name FROM lean_units ORDER BY RANDOM() LIMIT 1').get();
  const title = TASK_TITLES[Math.floor(Math.random() * TASK_TITLES.length)]
    .replace('lu-{n}', units ? units.name : 'a Lean unit');
  const last = db
    .prepare("SELECT id FROM tasks WHERE lane = ? ORDER BY created_at DESC LIMIT 1")
    .get(lanes.lane);
  const id = uid('tk-auto');
  const now = nowIso();
  db.prepare(
    `INSERT INTO tasks (id, mission_id, title, description, lane, kind, status, priority,
       assignee_id, depends_on, issue_number, pr_url, branch, progress, estimate, tags,
       created_at, updated_at, started_at, completed_at)
     VALUES (?, 'ms-atlas', ?, ?, ?, 'build', 'backlog', 3, NULL, ?, NULL, NULL, NULL, 0, 'S', ?, ?, ?, NULL, NULL)`,
  ).run(
    id,
    title,
    'Generated by the swarm scheduler from the live fidelity queue.',
    lanes.lane,
    JSON.stringify(last ? [last.id] : []),
    JSON.stringify(['auto', lanes.lane]),
    now,
    now,
  );
  emitEvent('task.generated', 'task', { id, title, lane: lanes.lane });
  return true;
}

function recoverBlocked(agent) {
  if (agent.status !== 'blocked') return false;
  if (Math.random() > 0.2) return false;
  db.prepare("UPDATE agents SET status = 'idle', updated_at = ? WHERE id = ?").run(nowIso(), agent.id);
  emitEvent('agent.recovered', 'agent', { id: agent.id, name: agent.name });
  return true;
}

export function tick() {
  if (!getSetting('demoMode', true) || paused) return { changed: false, paused, tickCount };
  tickCount += 1;
  const agents = allAgents().filter((agent) => agent.origin === 'demo');
  let changed = false;

  for (const agent of agents) {
    if (agent.status === 'offline') continue;
    recoverBlocked(agent);
    const fresh = byId(agent.id);
    if (!fresh) continue;
    const task = fresh.current_task_id
      ? db.prepare('SELECT * FROM tasks WHERE id = ?').get(fresh.current_task_id)
      : null;

    if (task && task.status === 'review') {
      reviewTask(task, agent.id);
      changed = true;
      continue;
    }
    if (task && task.status === 'running') {
      if (Math.random() > 0.72) continue;
      const step = 1 + Math.random() * 5;
      const progress = Math.min(100, task.progress + step);
      db.prepare('UPDATE tasks SET progress = ?, updated_at = ? WHERE id = ?')
        .run(progress, nowIso(), task.id);
      const inTokens = 900 + Math.floor(Math.random() * 2_600);
      const outTokens = 180 + Math.floor(Math.random() * 900);
      db.prepare(
        `UPDATE agents SET progress = ?, tokens_in = tokens_in + ?, tokens_out = tokens_out + ?,
           cost = cost + ?, throughput = ?, last_heartbeat = ?, updated_at = ? WHERE id = ?`,
      ).run(
        progress,
        inTokens,
        outTokens,
        Number(((inTokens + outTokens) * 0.0000012).toFixed(5)),
        bumpThroughput(fresh.throughput),
        nowIso(),
        nowIso(),
        agent.id,
      );
      if (progress >= 100) finishTask(task, agent.id);
      changed = true;
      continue;
    }

    const claimed = claimNext(fresh);
    if (claimed) changed = true;
    else if (fresh.status === 'working') {
      db.prepare(
        "UPDATE agents SET status = 'idle', current_task_id = NULL, updated_at = ?, last_heartbeat = ? WHERE id = ?",
      ).run(nowIso(), nowIso(), agent.id);
      changed = true;
    }
  }

  if (tickCount % 5 === 0) changed = promoteBacklog() || changed;
  if (tickCount % 11 === 0) changed = maybeGrowBoard() || changed;
  return { changed, paused, tickCount };
}

export function demoState() {
  return {
    paused,
    tickCount,
    demoMode: getSetting('demoMode', true),
    agents: db.prepare("SELECT COUNT(*) AS n FROM agents WHERE origin = 'demo'").get().n,
  };
}
