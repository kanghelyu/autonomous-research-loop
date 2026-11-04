import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';
import { execFileSync } from 'node:child_process';

const BASE = 'http://127.0.0.1:4317';
const api = async (route, options) => {
  const response = await fetch(`${BASE}/api${route}`, options);
  const text = await response.text();
  const body = text ? JSON.parse(text) : null;
  if (!response.ok) throw new Error(`${route}: ${body?.error || response.status}`);
  return body;
};
const post = (route, body) => api(route, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body ?? {}) });

const transport = new StdioClientTransport({
  command: process.execPath,
  args: ['server/src/mcp-server.mjs'],
  env: { ...process.env, SWARMDESK_URL: BASE },
});
const client = new Client({ name: 'flow-probe', version: '0.0.1' });
await client.connect(transport);

async function call(name, args = {}) {
  const result = await client.callTool({ name, arguments: args });
  const text = result.content?.[0]?.text || '';
  if (result.isError) return { error: text.replace(/^error:\s*/, '') };
  try { return JSON.parse(text); } catch { return text; }
}

const report = {};
report.overview = (await call('swarmdesk_overview')).stats?.tasks;

const agent = await call('register_agent', {
  name: `MCP-Probe-${Date.now().toString(36)}`,
  kind: 'codex',
  role: 'MCP integration probe',
  model: 'gpt-5.1-codex-mini',
  lane: 'lean',
  capabilities: ['backtranslation', 'adversarial-review'],
});
report.agent = agent;

const ready = await api('/tasks?status=ready');
let target = ready.find((task) => !task.assigneeId);
if (!target) {
  const createdTask = await call('create_task', {
    title: `MCP lane probe ${Date.now().toString(36)}`, lane: 'lean', kind: 'build', priority: 3,
  });
  target = createdTask;
}
const claimed = await call('claim_task', { taskId: target.id, agentId: agent.id });
report.claim = claimed.task ? { id: claimed.task.id, status: claimed.task.status, assignee: claimed.agent.name } : claimed;

const foreign = (await api('/tasks')).find((task) => task.assigneeId && task.assigneeId !== agent.id && ['running', 'review'].includes(task.status));
report.foreignReportRejected = foreign
  ? await call('report_task', { taskId: foreign.id, agentId: agent.id, outcome: 'done', summary: 'must be refused' })
  : 'no foreign leased task available';

const reported = await call('report_task', {
  taskId: target.id, agentId: agent.id, outcome: 'review',
  summary: 'MCP probe: implementation complete, evidence attached in the lane log.', progress: 100,
});
report.report = { id: reported.id, status: reported.status, progress: reported.progress };

const requested = await call('request_backtranslation', { unitId: 'lu-09' });
report.requestedJob = { id: requested.id, assignee: requested.assigneeId, tags: requested.tags };

report.producerRejected = await call('submit_backtranslation', {
  unitId: 'lu-09',
  agentId: 'ag-scribe',
  text: 'For all natural numbers a and b, subtracting b from a and adding b back returns a.',
});
report.producerReviewRejected = await call('open_review', {
  unitId: 'lu-09', reviewerId: 'ag-scribe', notes: 'producer self-review should be refused',
});

const submitted = await call('submit_backtranslation', {
  unitId: 'lu-09',
  agentId: agent.id,
  text: 'For all natural numbers a and b satisfying b ≤ a, subtracting b from a and then adding b back returns a.',
});
report.submitted = { status: submitted.status, fidelity: submitted.fidelity };

report.check = (() => null)();
const checked = await call('check_lean', { unitId: 'lu-09' });
report.check = { status: checked.status, diagnostics: checked.diagnostics?.length, axioms: checked.axioms, durationMs: checked.check?.durationMs };

const review = await call('open_review', { unitId: 'lu-09', reviewerId: agent.id, notes: 'MCP probe independent review.' });
report.review = review.error || { id: review.id, verdict: review.verdict, reviewer: review.reviewerId };
if (review.id) {
  const verdict = await call('record_verdict', {
    reviewId: review.id, verdict: 'repair', notes: 'MCP probe: verified the side condition and the diff.',
  });
  report.verdict = verdict.error || { review: verdict.review?.verdict, unit: verdict.unit?.status };
}

const scan = await call('scan_sessions');
report.scan = { inserted: scan.inserted, updated: scan.updated, errors: scan.errors };
const heartbeat = await call('heartbeat', { agentId: agent.id });
report.heartbeat = heartbeat.ok === true;

const cli = (args) => execFileSync(process.execPath, ['server/cli/agentctl.mjs', ...args], { encoding: 'utf8' }).trim();
report.cli = {
  overview: cli(['overview']).slice(0, 160),
  lean: JSON.parse(cli(['lean', '--status', 'mismatch'])).map((unit) => `${unit.id}:${unit.status}:${unit.fidelity}`),
  heartbeat: cli(['heartbeat', '--agent', agent.id]).includes('"ok": true'),
};

console.log(JSON.stringify(report, null, 2));
await client.close();
await post('/demo/reset', { confirm: 'reset' });
await post('/demo/pause', { paused: true });
