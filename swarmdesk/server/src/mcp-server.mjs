#!/usr/bin/env node
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

const BASE = (process.env.SWARMDESK_URL || 'http://127.0.0.1:4317').replace(/\/$/, '');
const ENV_AGENT = process.env.SWARMDESK_AGENT_ID || '';

async function call(method, route, body) {
  let response;
  try {
    response = await fetch(`${BASE}${route}`, {
      method,
      headers: body ? { 'content-type': 'application/json' } : undefined,
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch (error) {
    throw new Error(
      `SwarmDesk control plane unreachable at ${BASE}. Start it with "npm start" in the swarmdesk root. (${error.message})`,
    );
  }
  const text = await response.text();
  let payload = null;
  try {
    payload = text ? JSON.parse(text) : null;
  } catch {
    payload = { raw: text };
  }
  if (!response.ok) {
    throw new Error(`${method} ${route} -> ${response.status}: ${payload?.error || text}`);
  }
  return payload;
}

const ok = (value) => ({
  content: [{ type: 'text', text: JSON.stringify(value, null, 2) }],
});

const fail = (error) => ({
  isError: true,
  content: [{ type: 'text', text: `error: ${error.message}` }],
});

function guarded(handler) {
  return async (args) => {
    try {
      return ok(await handler(args));
    } catch (error) {
      return fail(error);
    }
  };
}

const withAgent = (agentId) => agentId || ENV_AGENT || undefined;

const server = new McpServer({
  name: 'swarmdesk',
  version: '0.1.0',
  instructions:
    'SwarmDesk is the shared control plane for the swarm. Read the board, claim work under a lease, report outcomes, and submit independent backtranslations or review verdicts. Never claim a task already assigned to another agent. Lean verdicts must come from a real kernel check.',
});

server.registerTool(
  'swarmdesk_overview',
  {
    title: 'SwarmDesk overview',
    description: 'Mission, agent roster, task counts, Lean fidelity counts and pending reviews.',
    inputSchema: {},
  },
  guarded(async () => {
    const [state, stats] = await Promise.all([call('GET', '/api/state'), call('GET', '/api/stats')]);
    return {
      mission: state.mission,
      stats,
      agents: state.agents.map((a) => ({ id: a.id, name: a.name, kind: a.kind, status: a.status, lane: a.lane, currentTaskId: a.currentTaskId })),
      lean: state.leanUnits.map((u) => ({ id: u.id, name: u.name, status: u.status, fidelity: u.fidelity })),
      openReviews: state.reviews.filter((r) => r.verdict === 'pending'),
    };
  }),
);

server.registerTool(
  'register_agent',
  {
    title: 'Register this agent',
    description: 'Register a Codex / DSH / Qoder / custom agent on the shared board. Returns the id used by every other tool.',
    inputSchema: {
      name: z.string().describe('Unique display name, e.g. Codex-Atlas'),
      kind: z.enum(['codex', 'dsh', 'qoder', 'custom']),
      role: z.string().optional(),
      model: z.string().optional(),
      lane: z.string().optional().describe('Preferred work lane, e.g. lean, ui, infra'),
      capabilities: z.array(z.string()).optional(),
    },
  },
  guarded(async (args) => call('POST', '/api/agents', args)),
);

server.registerTool(
  'list_tasks',
  {
    title: 'List tasks',
    description: 'List the shared task board, optionally filtered by status, lane, or assignee.',
    inputSchema: {
      status: z.enum(['backlog', 'ready', 'running', 'review', 'done', 'blocked']).optional(),
      lane: z.string().optional(),
      assignee: z.string().optional(),
    },
  },
  guarded(async ({ status, lane, assignee }) => {
    const query = new URLSearchParams();
    if (status) query.set('status', status);
    if (lane) query.set('lane', lane);
    if (assignee) query.set('assignee', assignee);
    return call('GET', `/api/tasks${query.size ? `?${query}` : ''}`);
  }),
);

server.registerTool(
  'claim_task',
  {
    title: 'Claim a task under lease',
    description: 'Atomically move a ready/backlog task to running and bind it to your agent id. Fails if another agent holds it.',
    inputSchema: {
      taskId: z.string(),
      agentId: z.string().optional().describe('Defaults to SWARMDESK_AGENT_ID'),
    },
  },
  guarded(async ({ taskId, agentId }) => {
    const id = withAgent(agentId);
    if (!id) throw new Error('agentId is required (or set SWARMDESK_AGENT_ID)');
    return call('POST', `/api/tasks/${encodeURIComponent(taskId)}/claim`, { agentId: id });
  }),
);

server.registerTool(
  'report_task',
  {
    title: 'Report task outcome',
    description: 'Report progress or an outcome. done closes it, review sends it to the review queue, blocked raises a blocker.',
    inputSchema: {
      taskId: z.string(),
      agentId: z.string().optional(),
      outcome: z.enum(['done', 'review', 'blocked', 'running']),
      summary: z.string().optional().describe('Evidence-bound handoff note'),
      progress: z.number().min(0).max(100).optional(),
      prUrl: z.string().optional(),
    },
  },
  guarded(async ({ taskId, agentId, ...rest }) => {
    const id = withAgent(agentId);
    if (!id) throw new Error('agentId is required (or set SWARMDESK_AGENT_ID)');
    return call('POST', `/api/tasks/${encodeURIComponent(taskId)}/report`, { ...rest, agentId: id });
  }),
);

server.registerTool(
  'create_task',
  {
    title: 'Create a task',
    description: 'Add a task to the shared board with optional dependencies. Dependencies must already exist.',
    inputSchema: {
      title: z.string(),
      lane: z.string().optional(),
      kind: z.enum(['build', 'research', 'review', 'lean', 'fix', 'docs', 'design']).optional(),
      description: z.string().optional(),
      priority: z.number().min(1).max(5).optional(),
      dependsOn: z.array(z.string()).optional(),
      assigneeId: z.string().optional(),
    },
  },
  guarded(async (args) => call('POST', '/api/tasks', args)),
);

server.registerTool(
  'send_message',
  {
    title: 'Send a board message',
    description: 'Post a handoff, note, or review comment visible to every agent and on the dashboard.',
    inputSchema: {
      body: z.string(),
      agentId: z.string().optional(),
      taskId: z.string().optional(),
      kind: z.enum(['note', 'handoff', 'review', 'system', 'backtranslation']).optional(),
    },
  },
  guarded(async ({ agentId, ...rest }) => call('POST', '/api/messages', { ...rest, agentId: withAgent(agentId) })),
);

server.registerTool(
  'list_lean_units',
  {
    title: 'List Lean units',
    description: 'List formal units with kernel status, fidelity score and open review state.',
    inputSchema: {
      status: z.enum(['pending', 'checking', 'verified', 'mismatch', 'failing']).optional(),
    },
  },
  guarded(async ({ status }) => {
    const state = await call('GET', '/api/state');
    return (state.leanUnits || []).filter((u) => !status || u.status === status);
  }),
);

server.registerTool(
  'get_lean_unit',
  {
    title: 'Read a Lean unit',
    description: 'Full Lean source, natural-language statement, existing backtranslation, diagnostics and word diff.',
    inputSchema: { unitId: z.string() },
  },
  guarded(async ({ unitId }) => call('GET', `/api/lean/${encodeURIComponent(unitId)}`)),
);

server.registerTool(
  'check_lean',
  {
    title: 'Run the Lean kernel',
    description: 'Compile the unit with the configured Lean binary, parse diagnostics, audit axioms and update the board.',
    inputSchema: { unitId: z.string() },
  },
  guarded(async ({ unitId }) => call('POST', `/api/lean/${encodeURIComponent(unitId)}/check`)),
);

server.registerTool(
  'submit_backtranslation',
  {
    title: 'Submit an independent backtranslation',
    description:
      'Submit a natural-language reconstruction of a Lean statement. Read the Lean source first; do not read the existing NL note. The fidelity score is computed server-side.',
    inputSchema: {
      unitId: z.string(),
      text: z.string(),
      agentId: z.string().optional(),
    },
  },
  guarded(async ({ unitId, text, agentId }) =>
    call('POST', `/api/lean/${encodeURIComponent(unitId)}/backtranslation`, { text, agentId: withAgent(agentId) }),
  ),
);

server.registerTool(
  'request_backtranslation',
  {
    title: 'Request an independent backtranslation',
    description: 'Create a ready-to-claim job for an independent agent (never the unit author).',
    inputSchema: { unitId: z.string(), agentId: z.string().optional() },
  },
  guarded(async ({ unitId, agentId }) =>
    call('POST', `/api/lean/${encodeURIComponent(unitId)}/backtranslation-request`, { agentId }),
  ),
);

server.registerTool(
  'open_review',
  {
    title: 'Open a review',
    description: 'Open a pending review for a Lean unit, assigned to a named reviewer agent.',
    inputSchema: {
      unitId: z.string(),
      reviewerId: z.string(),
      notes: z.string().optional(),
    },
  },
  guarded(async (args) => call('POST', '/api/reviews', args)),
);

server.registerTool(
  'record_verdict',
  {
    title: 'Record a review verdict',
    description:
      'Accept, repair or reject. Accept is refused on kernel errors, un-checked statements, or fidelity below the gate unless overrideFidelity is set with a reason.',
    inputSchema: {
      reviewId: z.string(),
      verdict: z.enum(['accept', 'repair', 'reject', 'pending']),
      notes: z.string().optional(),
      overrideFidelity: z.boolean().optional(),
    },
  },
  guarded(async ({ reviewId, ...rest }) => call('POST', `/api/reviews/${encodeURIComponent(reviewId)}/verdict`, rest)),
);

server.registerTool(
  'heartbeat',
  {
    title: 'Heartbeat',
    description: 'Refresh this agent’s liveness so the board does not mark it stale.',
    inputSchema: { agentId: z.string().optional() },
  },
  guarded(async ({ agentId }) => {
    const id = withAgent(agentId);
    if (!id) throw new Error('agentId is required (or set SWARMDESK_AGENT_ID)');
    return call('POST', `/api/agents/${encodeURIComponent(id)}/heartbeat`, {});
  }),
);

server.registerTool(
  'scan_sessions',
  {
    title: 'Scan local agent sessions',
    description: 'Scan Qoder, Codex and DSH session stores and import newly observed sessions.',
    inputSchema: {},
  },
  guarded(async () => call('POST', '/api/sessions/scan', {})),
);

const transport = new StdioServerTransport();
await server.connect(transport);
console.error(`[swarmdesk-mcp] connected; control plane ${BASE}`);
