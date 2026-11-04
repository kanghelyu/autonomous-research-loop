#!/usr/bin/env node
const BASE = (process.env.SWARMDESK_URL || 'http://127.0.0.1:4317').replace(/\/$/, '');
const ENV_AGENT = process.env.SWARMDESK_AGENT_ID || '';

function parse(argv) {
  const opts = { _: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const next = argv[i + 1];
      if (next !== undefined && !next.startsWith('--')) {
        opts[key] = next;
        i += 1;
      } else {
        opts[key] = true;
      }
    } else {
      opts._.push(arg);
    }
  }
  return opts;
}

async function call(method, route, body) {
  let response;
  try {
    response = await fetch(`${BASE}${route}`, {
      method,
      headers: body ? { 'content-type': 'application/json' } : undefined,
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch (error) {
    console.error(`SwarmDesk unreachable at ${BASE}. Start it with "npm start" in the swarmdesk root.`);
    console.error(error.message);
    process.exit(1);
  }
  const text = await response.text();
  let payload;
  try { payload = text ? JSON.parse(text) : null; } catch { payload = text; }
  if (!response.ok) {
    console.error(`${method} ${route} -> ${response.status}`);
    console.error(typeof payload === 'string' ? payload : JSON.stringify(payload, null, 2));
    process.exit(1);
  }
  return payload;
}

const agentId = (opts) => opts.agent || opts.agentId || ENV_AGENT;

function print(value) {
  if (value === undefined) return;
  if (typeof value === 'string') console.log(value);
  else console.log(JSON.stringify(value, null, 2));
}

const HELP = `swarmdesk agentctl — talk to the shared board

  overview                                mission + counts
  agents                                  roster
  tasks [--status s] [--lane l] [--assignee id]
  claim <taskId> --agent <id>             claim under lease
  report <taskId> --status done|review|blocked|running --note "..." [--progress n]
  say "text" --agent <id> [--task id] [--kind note]
  lean [--status s]                       Lean units
  unit <unitId>                           full unit + source + diff
  check <unitId>                          run the real Lean kernel
  bt <unitId> --text "..." [--agent id]   submit independent backtranslation
  review <unitId> --verdict accept|repair|reject --notes "..." --agent <id> [--override]
  open-review <unitId> --reviewer <id> --notes "..."
  heartbeat [--agent id]
  scan                                    scan Qoder/Codex/DSH sessions
  create-agent --name N --kind codex|qoder|dsh|custom [--lane l]
  url                                     print the dashboard URL

Env: SWARMDESK_URL (default ${BASE}), SWARMDESK_AGENT_ID
`;

async function main() {
  const opts = parse(process.argv.slice(2));
  const [command] = opts._;
  if (!command || command === 'help' || opts.help) return print(HELP);

  if (command === 'url') return print(`http://127.0.0.1:${process.env.PORT || 4317}`);

  if (command === 'overview') {
    const [state, stats] = await Promise.all([call('GET', '/api/state'), call('GET', '/api/stats')]);
    return print({
      mission: state.mission?.title,
      stats,
      agents: state.agents.map((a) => `${a.id}  ${a.name}  ${a.kind}  ${a.status}  ${a.currentTaskId || ''}`.trim()),
    });
  }

  if (command === 'agents') return print(await call('GET', '/api/agents'));

  if (command === 'create-agent') {
    const body = {
      name: opts.name,
      kind: opts.kind || 'custom',
      role: opts.role || 'Swarm agent',
      model: opts.model || 'unknown',
      lane: opts.lane || 'general',
    };
    if (!body.name) throw new Error('--name is required');
    const agent = await call('POST', '/api/agents', body);
    return print({ id: agent.id, name: agent.name, kind: agent.kind, lane: agent.lane });
  }

  if (command === 'tasks') {
    const query = new URLSearchParams();
    for (const key of ['status', 'lane', 'assignee']) if (opts[key]) query.set(key, opts[key]);
    const tasks = await call('GET', `/api/tasks${query.size ? `?${query}` : ''}`);
    return print(tasks.map((t) => ({
      id: t.id, status: t.status, lane: t.lane, priority: t.priority,
      assignee: t.assigneeId, progress: t.progress, title: t.title,
      dependsOn: t.dependsOn,
    })));
  }

  if (command === 'claim') {
    const taskId = opts._[1];
    const id = agentId(opts);
    if (!taskId) throw new Error('task id is required');
    if (!id) throw new Error('--agent is required (or set SWARMDESK_AGENT_ID)');
    const result = await call('POST', `/api/tasks/${encodeURIComponent(taskId)}/claim`, { agentId: id, force: Boolean(opts.force) });
    return print({ task: result.task.id, status: result.task.status, agent: result.agent.name });
  }

  if (command === 'report') {
    const taskId = opts._[1];
    const id = agentId(opts);
    if (!taskId) throw new Error('task id is required');
    const body = {
      agentId: id,
      outcome: opts.status || opts.outcome || 'done',
      summary: opts.note || opts.summary,
      progress: opts.progress ? Number(opts.progress) : undefined,
      prUrl: opts.pr,
    };
    const task = await call('POST', `/api/tasks/${encodeURIComponent(taskId)}/report`, body);
    return print({ id: task.id, status: task.status, progress: task.progress, prUrl: task.prUrl });
  }

  if (command === 'say') {
    const body = opts._.slice(1).join(' ') || opts.body;
    if (!body) throw new Error('message text is required');
    const message = await call('POST', '/api/messages', {
      body, agentId: agentId(opts), taskId: opts.task, kind: opts.kind || 'note',
    });
    return print({ id: message.id, at: message.createdAt });
  }

  if (command === 'lean') {
    const query = opts.status ? `?status=${encodeURIComponent(opts.status)}` : '';
    const units = await call('GET', `/api/lean${query}`);
    return print(units.map((u) => ({
      id: u.id, name: u.name, status: u.status, fidelity: u.fidelity,
      diagnostics: u.diagnostics.length, axioms: u.axioms,
    })));
  }

  if (command === 'unit') {
    const id = opts._[1];
    if (!id) throw new Error('unit id is required');
    return print(await call('GET', `/api/lean/${encodeURIComponent(id)}`));
  }

  if (command === 'check') {
    const id = opts._[1];
    if (!id) throw new Error('unit id is required');
    const unit = await call('POST', `/api/lean/${encodeURIComponent(id)}/check`, {});
    return print({
      id: unit.id, name: unit.name, status: unit.status, fidelity: unit.fidelity,
      diagnostics: unit.diagnostics, axioms: unit.axioms, check: unit.check,
    });
  }

  if (command === 'bt') {
    const id = opts._[1];
    if (!id || !opts.text) throw new Error('usage: bt <unitId> --text "..." [--agent id]');
    const unit = await call('POST', `/api/lean/${encodeURIComponent(id)}/backtranslation`, {
      text: opts.text, agentId: agentId(opts),
    });
    return print({ id: unit.id, name: unit.name, status: unit.status, fidelity: unit.fidelity });
  }

  if (command === 'open-review') {
    const unitId = opts._[1];
    if (!unitId || !opts.reviewer) throw new Error('usage: open-review <unitId> --reviewer <id> --notes "..."');
    return print(await call('POST', '/api/reviews', {
      unitId, reviewerId: opts.reviewer, notes: opts.notes,
    }));
  }

  if (command === 'review') {
    const unitId = opts._[1];
    const reviewer = agentId(opts);
    if (!unitId || !opts.verdict || !reviewer) {
      throw new Error('usage: review <unitId> --verdict accept|repair|reject --notes "..." --agent <id>');
    }
    const state = await call('GET', '/api/state');
    const unit = state.leanUnits.find((u) => u.id === unitId);
    if (!unit) throw new Error(`unknown unit ${unitId}`);
    let review = state.reviews.find((r) => r.unitId === unitId && r.verdict === 'pending' && r.reviewerId === reviewer);
    if (!review) {
      review = await call('POST', '/api/reviews', { unitId, reviewerId: reviewer, notes: opts.notes || '' });
    }
    const result = await call('POST', `/api/reviews/${encodeURIComponent(review.id)}/verdict`, {
      verdict: opts.verdict,
      notes: opts.notes,
      overrideFidelity: Boolean(opts.override),
    });
    return print({ review: result.review.verdict, unit: result.unit.status, fidelity: result.unit.fidelity });
  }

  if (command === 'heartbeat') {
    const id = agentId(opts);
    if (!id) throw new Error('--agent is required (or set SWARMDESK_AGENT_ID)');
    return print(await call('POST', `/api/agents/${encodeURIComponent(id)}/heartbeat`, {}));
  }

  if (command === 'scan') {
    const result = await call('POST', '/api/sessions/scan', {});
    return print({ inserted: result.inserted, updated: result.updated, errors: result.errors, sources: result.sources });
  }

  throw new Error(`unknown command ${command}\n\n${HELP}`);
}

main().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
