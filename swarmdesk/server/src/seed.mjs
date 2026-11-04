import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  db,
  resetDb,
  setSetting,
  uid,
  emitEvent,
} from './db.mjs';
import { similarity } from './text.mjs';

const ago = (minutes) => new Date(Date.now() - minutes * 60_000).toISOString();
const json = (value) => JSON.stringify(value);

const MISSION = {
  id: 'ms-atlas',
  title: 'Lean ↔ NL Fidelity at Swarm Scale',
  objective:
    'Ship a control plane where heterogeneous coding agents decompose a research mission into a provably consistent Lean library, keep natural-language and formal statements in lockstep, and repair drift through independent backtranslation review.',
  brief:
    'One mission, many runtimes. Codex, DSH and Qoder agents share a single board: issues are decomposed into a dependency graph, claimed under lease, executed in parallel, backtranslated by an independent agent, and only then admitted. Every accept carries a Lean diagnostic, an axiom audit and a fidelity score. The desk is the source of truth — not any one agent window.',
  status: 'active',
  target: '12 agents · 62 issues · 100% backtranslated',
};

const AGENTS = [
  {
    id: 'ag-atlas', name: 'Codex-Atlas', kind: 'codex', role: 'Swarm Orchestrator',
    model: 'gpt-5.1-codex', lane: 'orchestrator', accent: '#39d98a',
    capabilities: ['planning', 'routing', 'lease', 'escalation'],
    tokensIn: 482_140, tokensOut: 91_320, cost: 7.84, progress: 62,
    throughput: [18, 22, 19, 31, 28, 35, 41, 38, 46, 52, 49, 57],
  },
  {
    id: 'ag-loom', name: 'Codex-Loom', kind: 'codex', role: 'Graph Engineer',
    model: 'gpt-5.1-codex-mini', lane: 'graph', accent: '#39d98a',
    capabilities: ['dag', 'scheduling', 'layout', 'critical-path'],
    tokensIn: 311_800, tokensOut: 56_400, cost: 3.12, progress: 74,
    throughput: [12, 16, 15, 24, 22, 27, 33, 31, 36, 40, 44, 42],
  },
  {
    id: 'ag-forge', name: 'Qoder-Forge', kind: 'qoder', role: 'Control-plane Engineer',
    model: 'qwen3-coder-plus', lane: 'infra', accent: '#5b9dff',
    capabilities: ['node', 'sqlite', 'rest', 'express'],
    tokensIn: 508_900, tokensOut: 132_700, cost: 2.16, progress: 58,
    throughput: [20, 24, 21, 26, 32, 30, 37, 43, 41, 48, 51, 55],
  },
  {
    id: 'ag-pulse', name: 'Qoder-Pulse', kind: 'qoder', role: 'Realtime Engineer',
    model: 'qwen3-coder-plus', lane: 'ui', accent: '#5b9dff',
    capabilities: ['websocket', 'react', 'react-flow', 'state'],
    tokensIn: 421_300, tokensOut: 118_900, cost: 1.88, progress: 47,
    throughput: [9, 14, 18, 17, 25, 23, 29, 34, 32, 39, 43, 47],
  },
  {
    id: 'ag-scribe', name: 'DSH-Scribe', kind: 'dsh', role: 'Lean Translator',
    model: 'deepseek-v3.2', lane: 'lean', accent: '#b18cff',
    capabilities: ['lean4', 'backtranslation', 'notation'],
    tokensIn: 692_500, tokensOut: 184_200, cost: 0.94, progress: 69,
    throughput: [16, 21, 25, 24, 30, 36, 34, 41, 45, 43, 50, 54],
  },
  {
    id: 'ag-verity', name: 'DSH-Verity', kind: 'dsh', role: 'Independent Reviewer',
    model: 'deepseek-v3.2', lane: 'review', accent: '#b18cff',
    capabilities: ['adversarial-review', 'axioms', 'counterexample'],
    tokensIn: 388_600, tokensOut: 77_100, cost: 0.61, progress: 35,
    throughput: [7, 9, 12, 11, 15, 18, 17, 21, 24, 23, 28, 31],
  },
  {
    id: 'ag-judge', name: 'Qwen-Judge', kind: 'custom', role: 'Fidelity Judge',
    model: 'qwen3-27b', lane: 'lean', accent: '#ffc861',
    capabilities: ['semantic-diff', 'nl-lean', 'adjudication'],
    tokensIn: 754_200, tokensOut: 96_800, cost: 0.42, progress: 81,
    throughput: [22, 25, 28, 34, 31, 38, 42, 40, 47, 51, 56, 61],
  },
  {
    id: 'ag-argus', name: 'Codex-Argus', kind: 'codex', role: 'Integration Scout',
    model: 'gpt-5.1-codex-mini', lane: 'ingest', accent: '#39d98a',
    capabilities: ['mcp', 'adapters', 'probe', 'session-scan'],
    tokensIn: 143_900, tokensOut: 28_400, cost: 1.24, progress: 0,
    throughput: [6, 8, 7, 10, 12, 9, 11, 14, 13, 15, 12, 10],
  },
  {
    id: 'ag-mosaic', name: 'Qoder-Mosaic', kind: 'qoder', role: 'Interface Designer',
    model: 'qwen3-coder-plus', lane: 'ui', accent: '#5b9dff',
    capabilities: ['information-design', 'canvas', 'motion'],
    tokensIn: 366_400, tokensOut: 88_600, cost: 1.52, progress: 44,
    throughput: [11, 15, 19, 18, 23, 27, 26, 31, 35, 38, 41, 45],
  },
  {
    id: 'ag-kernel', name: 'DSH-Kernel', kind: 'dsh', role: 'Kernel Runner',
    model: 'deepseek-v3.2', lane: 'lean', accent: '#b18cff',
    capabilities: ['lean-kernel', 'lake', 'axioms', 'oleans'],
    tokensIn: 289_700, tokensOut: 51_300, cost: 0.38, progress: 53,
    throughput: [8, 12, 10, 16, 19, 17, 22, 25, 23, 28, 31, 34],
  },
  {
    id: 'ag-curator', name: 'Claude-Curator', kind: 'custom', role: 'PR Curator',
    model: 'claude-sonnet-4.5', lane: 'review', accent: '#ffc861',
    capabilities: ['pr-review', 'merge-queue', 'release-notes'],
    tokensIn: 233_500, tokensOut: 61_200, cost: 4.05, progress: 28,
    throughput: [5, 8, 11, 9, 14, 16, 15, 19, 22, 20, 24, 26],
  },
  {
    id: 'ag-nomad', name: 'Qoder-Nomad', kind: 'qoder', role: 'Session Ingestion',
    model: 'qwen3-coder-plus', lane: 'ingest', accent: '#5b9dff',
    capabilities: ['jsonl', 'rollouts', 'resume', 'dedupe'],
    tokensIn: 198_100, tokensOut: 40_700, cost: 0.72, progress: 0,
    throughput: [4, 6, 5, 8, 9, 7, 10, 12, 11, 13, 12, 14],
  },
];

const LANES = [
  {
    id: 'ingest', name: 'Ingest', owners: ['ag-nomad', 'ag-argus'],
    tasks: [
      ['Adapter contract for Qoder session JSONL', 'build', 'done', 'S'],
      ['Codex session index + rollout parser', 'build', 'done', 'M'],
      ['DSH runtime.json + workspace.json reader', 'build', 'done', 'S'],
      ['Unified SessionEvent normalizer', 'build', 'done', 'M'],
      ['Incremental tail with byte offsets', 'build', 'running', 'M'],
      ['Session → Agent auto-binding', 'build', 'review', 'M'],
      ['Deduplicate resumed sessions', 'fix', 'ready', 'S'],
      ['Session replay + token accounting', 'build', 'backlog', 'L'],
      ['File-watch ingest without chokidar', 'build', 'backlog', 'M'],
    ],
  },
  {
    id: 'orchestrator', name: 'Orchestrator', owners: ['ag-atlas', 'ag-forge'],
    tasks: [
      ['Agent registry + capability routing', 'build', 'done', 'M'],
      ['Lease-based task claiming', 'build', 'done', 'M'],
      ['Heartbeat + stale writer detection', 'build', 'running', 'S'],
      ['Concurrency governor (max in-flight)', 'build', 'running', 'M'],
      ['Retry with escalation ladder', 'build', 'review', 'M'],
      ['Cost budget guard per mission', 'build', 'ready', 'S'],
      ['Backpressure when review queue is full', 'build', 'backlog', 'M'],
      ['Graceful drain + checkpoint on stop', 'build', 'backlog', 'L'],
      ['Multi-mission scheduler', 'research', 'blocked', 'L'],
    ],
  },
  {
    id: 'graph', name: 'Graph', owners: ['ag-loom', 'ag-judge'],
    tasks: [
      ['Mission → issue decomposition', 'build', 'done', 'M'],
      ['Task DAG validation (cycle check)', 'build', 'done', 'S'],
      ['Dagre layout contract for UI', 'design', 'done', 'S'],
      ['Critical-path priority boost', 'build', 'running', 'M'],
      ['Live progress rollup from children', 'build', 'running', 'M'],
      ['Dynamic re-plan on blocker', 'research', 'ready', 'L'],
      ['Cross-lane dependency transfer', 'build', 'backlog', 'M'],
      ['Graph diff between plan revisions', 'build', 'backlog', 'M'],
    ],
  },
  {
    id: 'lean', name: 'Lean', owners: ['ag-scribe', 'ag-kernel', 'ag-judge'],
    tasks: [
      ['Lean runner abstraction (lean | lake env lean)', 'build', 'done', 'M'],
      ['Diagnostic parser (file:line:col)', 'build', 'done', 'S'],
      ['Axiom audit via #print axioms', 'build', 'done', 'M'],
      ['Fidelity scorer (token LCS)', 'build', 'done', 'S'],
      ['Backtranslation task template', 'build', 'running', 'M'],
      ['Independent reviewer pool', 'build', 'running', 'M'],
      ['Mismatch → repair proposal loop', 'lean', 'review', 'M'],
      ['Statement hash pinning', 'build', 'done', 'S'],
      ['Lean file cache + warm oleans', 'build', 'ready', 'M'],
      ['Batch fidelity sweep (nightly)', 'research', 'backlog', 'L'],
    ],
  },
  {
    id: 'review', name: 'Review', owners: ['ag-verity', 'ag-curator'],
    tasks: [
      ['Review queue with verdict enum', 'build', 'done', 'S'],
      ['Two-key rule for accept', 'build', 'running', 'S'],
      ['Reviewer independence check', 'build', 'ready', 'M'],
      ['Review SLA timer', 'build', 'ready', 'S'],
      ['Repair PR checklist', 'docs', 'backlog', 'S'],
      ['Adversarial review prompts', 'research', 'backlog', 'M'],
      ['Disagreement adjudication', 'research', 'backlog', 'M'],
      ['Review metrics (accept rate, dwell)', 'build', 'backlog', 'M'],
    ],
  },
  {
    id: 'ui', name: 'Experience', owners: ['ag-mosaic', 'ag-pulse'],
    tasks: [
      ['Mission control shell + navigation', 'build', 'done', 'M'],
      ['Live agent cards with throughput', 'build', 'done', 'M'],
      ['Kanban with lane swimlanes', 'build', 'running', 'L'],
      ['Task dependency graph (React Flow)', 'build', 'running', 'L'],
      ['Agent topology graph', 'build', 'running', 'M'],
      ['Lean workbench split view', 'build', 'review', 'L'],
      ['Review queue cards', 'build', 'review', 'M'],
      ['Command palette + shortcuts', 'build', 'ready', 'M'],
      ['Connect panel with copyable configs', 'build', 'ready', 'S'],
      ['Responsive / mobile pass', 'design', 'backlog', 'M'],
    ],
  },
  {
    id: 'infra', name: 'Infra', owners: ['ag-forge', 'ag-pulse', 'ag-argus'],
    tasks: [
      ['SQLite schema + migrations', 'build', 'done', 'M'],
      ['REST snapshot endpoint', 'build', 'done', 'S'],
      ['WebSocket event bus', 'build', 'done', 'M'],
      ['MCP server (stdio)', 'build', 'running', 'L'],
      ['agentctl CLI', 'build', 'ready', 'M'],
      ['Process supervisor (spawn/stop/tree-kill)', 'build', 'ready', 'L'],
      ['Port + data-dir configuration', 'build', 'done', 'S'],
      ['Integration health probes', 'build', 'backlog', 'S'],
    ],
  },
];

const EXTRA_DEPS = {
  'tk-lean-01': ['tk-ingest-04'],
  'tk-lean-05': ['tk-ingest-04'],
  'tk-lean-07': ['tk-lean-04'],
  'tk-review-02': ['tk-lean-03'],
  'tk-ui-04': ['tk-graph-03'],
  'tk-ui-05': ['tk-orchestrator-01'],
  'tk-infra-04': ['tk-orchestrator-01'],
  'tk-orchestrator-09': ['tk-graph-05'],
};

const FORCED = {
  'tk-orchestrator-04': 'ag-atlas',
  'tk-graph-05': 'ag-loom',
  'tk-infra-04': 'ag-forge',
  'tk-ui-04': 'ag-pulse',
  'tk-lean-05': 'ag-scribe',
  'tk-lean-06': 'ag-kernel',
  'tk-ui-06': 'ag-mosaic',
  'tk-review-02': 'ag-curator',
  'tk-review-01': 'ag-curator',
};

const KIND_ACCENT = {
  codex: '#39d98a',
  qoder: '#5b9dff',
  dsh: '#b18cff',
  custom: '#ffc861',
  sim: '#8fa3bf',
};

const LEAN_UNITS = [
  {
    id: 'lu-01', name: 'nat_add_comm', task: 'tk-lean-01', file: 'lean/SwarmDesk/Fidelity/NatAddComm.lean',
    lean: 'theorem nat_add_comm (a b : Nat) : a + b = b + a :=\n  Nat.add_comm a b',
    nl: 'For all natural numbers a and b, addition is commutative: a + b = b + a.',
    bt: 'For all natural numbers a and b, addition is commutative: a + b = b + a.',
    status: 'verified', axioms: [], reviewer: 'ag-verity',
  },
  {
    id: 'lu-02', name: 'nat_add_assoc', task: 'tk-lean-01', file: 'lean/SwarmDesk/Fidelity/NatAddAssoc.lean',
    lean: 'theorem nat_add_assoc (a b c : Nat) : a + b + c = a + (b + c) :=\n  Nat.add_assoc a b c',
    nl: 'For all natural numbers a, b and c, addition is associative: a + b + c = a + (b + c).',
    bt: 'For all natural numbers a, b and c, addition is associative: (a + b) + c = a + (b + c).',
    status: 'verified', axioms: [], reviewer: 'ag-judge',
  },
  {
    id: 'lu-03', name: 'nat_mul_comm', task: 'tk-lean-02', file: 'lean/SwarmDesk/Fidelity/NatMulComm.lean',
    lean: 'theorem nat_mul_comm (a b : Nat) : a * b = b * a :=\n  Nat.mul_comm a b',
    nl: 'For all natural numbers a and b, multiplication commutes: a * b = b * a.',
    bt: 'For all natural numbers a and b, multiplication commutes: a * b = b * a.',
    status: 'verified', axioms: [], reviewer: 'ag-verity',
  },
  {
    id: 'lu-04', name: 'list_length_append', task: 'tk-lean-02', file: 'lean/SwarmDesk/Fidelity/ListLengthAppend.lean',
    lean: 'theorem list_length_append (xs ys : List α) :\n    (xs ++ ys).length = xs.length + ys.length :=\n  List.length_append',
    nl: 'Appending two lists adds their lengths: for all lists xs and ys, (xs ++ ys).length = xs.length + ys.length.',
    bt: 'Appending two lists adds their lengths: for all lists xs and ys, (xs ++ ys).length = xs.length + ys.length.',
    status: 'verified', axioms: [], reviewer: 'ag-judge',
  },
  {
    id: 'lu-05', name: 'list_reverse_reverse', task: 'tk-lean-03', file: 'lean/SwarmDesk/Fidelity/ListReverseReverse.lean',
    lean: 'theorem list_reverse_reverse (xs : List α) :\n    xs.reverse.reverse = xs :=\n  List.reverse_reverse xs',
    nl: 'For any list, reversing it twice returns the original list.',
    bt: 'For any list, reversing it twice returns the original list.',
    status: 'verified', axioms: [], reviewer: 'ag-verity',
  },
  {
    id: 'lu-06', name: 'list_append_assoc', task: 'tk-lean-03', file: 'lean/SwarmDesk/Fidelity/ListAppendAssoc.lean',
    lean: 'theorem list_append_assoc (xs ys zs : List α) :\n    (xs ++ ys) ++ zs = xs ++ (ys ++ zs) :=\n  List.append_assoc xs ys zs',
    nl: 'For all lists xs, ys and zs, appending is associative: (xs ++ ys) ++ zs = xs ++ (ys ++ zs).',
    bt: 'For all lists xs, ys and zs, appending is associative: (xs ++ ys) ++ zs = xs ++ (ys ++ zs).',
    status: 'verified', axioms: [], reviewer: 'ag-curator',
  },
  {
    id: 'lu-07', name: 'list_append_nil', task: 'tk-lean-04', file: 'lean/SwarmDesk/Fidelity/ListAppendNil.lean',
    lean: 'theorem list_append_nil (xs : List α) : xs ++ [] = xs :=\n  List.append_nil xs',
    nl: 'For every list, appending the empty list on the right leaves it unchanged: xs ++ [] = xs.',
    bt: 'For every list, appending the empty list on the right leaves it unchanged: xs ++ [] = xs.',
    status: 'verified', axioms: [], reviewer: 'ag-verity',
  },
  {
    id: 'lu-08', name: 'double_eq_add', task: 'tk-lean-04', file: 'lean/SwarmDesk/Fidelity/DoubleEqAdd.lean',
    lean: 'def double (n : Nat) : Nat := n + n\n\ntheorem double_eq_add (n : Nat) : double n = n + n := rfl',
    nl: 'For every natural number n, twice n equals n + n, i.e. double n = n + n.',
    bt: 'For every natural number n, twice n equals n + n, i.e. double n = n + n.',
    status: 'verified', axioms: [], reviewer: 'ag-judge',
  },
  {
    id: 'lu-09', name: 'nat_sub_add_cancel', task: 'tk-lean-07', file: 'lean/SwarmDesk/Fidelity/NatSubAddCancel.lean',
    lean: 'theorem nat_sub_add_cancel (a b : Nat) (h : b ≤ a) :\n    a - b + b = a :=\n  Nat.sub_add_cancel h',
    nl: 'For all natural numbers a and b, subtracting b from a and adding b back returns a.',
    bt: 'For all natural numbers a and b satisfying b ≤ a, subtracting b from a and then adding b back returns a.',
    status: 'mismatch', axioms: [], reviewer: 'ag-judge',
  },
  {
    id: 'lu-10', name: 'pending_sorry', task: 'tk-lean-07', file: 'lean/SwarmDesk/Fidelity/Pending.lean',
    lean: 'theorem pending_sorry (a b : Nat) : a + b = b + a := by\n  sorry',
    nl: 'For all natural numbers a and b, addition is commutative: a + b = b + a.',
    bt: 'For all natural numbers a and b, addition is commutative: a + b = b + a.',
    status: 'pending', axioms: [], reviewer: 'ag-verity',
  },
  {
    id: 'lu-11', name: 'bad_reverse_self', task: 'tk-lean-06', file: 'lean/SwarmDesk/Fidelity/BadReverse.lean',
    lean: 'theorem bad_reverse_self (xs : List Nat) : xs.reverse = xs := by\n  rfl',
    nl: 'Reversing any list of natural numbers returns the same list.',
    bt: 'For every list of natural numbers xs, xs.reverse = xs.',
    status: 'failing', axioms: [], reviewer: 'ag-verity',
  },
  {
    id: 'lu-12', name: 'bad_zero', task: 'tk-lean-06', file: 'lean/SwarmDesk/Fidelity/BadZero.lean',
    lean: 'theorem bad_zero (n : Nat) : n = 0 := by\n  rfl',
    nl: 'Every natural number is equal to zero.',
    bt: 'For every natural number n, n = 0.',
    status: 'failing', axioms: [], reviewer: 'ag-judge',
  },
];

function insertMission() {
  db.prepare(
    `INSERT INTO missions (id, title, objective, brief, status, target, created_at, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).run(
    MISSION.id,
    MISSION.title,
    MISSION.objective,
    MISSION.brief,
    MISSION.status,
    MISSION.target,
    ago(2_880),
    ago(2),
  );
}

function insertAgents() {
  const stmt = db.prepare(
    `INSERT INTO agents (id, name, kind, role, model, status, lane, current_task_id, session_id,
       pid, cwd, tokens_in, tokens_out, cost, progress, throughput, capabilities, accent, origin,
       last_heartbeat, created_at, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  );
  for (const agent of AGENTS) {
    const status =
      agent.id === 'ag-argus' ? 'idle' : agent.id === 'ag-nomad' ? 'offline' : 'working';
    stmt.run(
      agent.id,
      agent.name,
      agent.kind,
      agent.role,
      agent.model,
      status,
      agent.lane,
      null,
      null,
      null,
      null,
      agent.tokensIn,
      agent.tokensOut,
      agent.cost,
      agent.progress,
      json(agent.throughput),
      json(agent.capabilities),
      agent.accent || KIND_ACCENT[agent.kind] || '#8fa3bf',
      'demo',
      ago(Math.floor(Math.random() * 3) + 1),
      ago(2_800),
      ago(1),
    );
  }
}

function insertTasks() {
  const stmt = db.prepare(
    `INSERT INTO tasks (id, mission_id, title, description, lane, kind, status, priority,
       assignee_id, depends_on, issue_number, pr_url, branch, progress, estimate, tags,
       created_at, updated_at, started_at, completed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  );
  let issue = 101;
  for (const lane of LANES) {
    lane.tasks.forEach((entry, index) => {
      const [title, kind, status, estimate] = entry;
      const id = `tk-${lane.id}-${String(index + 1).padStart(2, '0')}`;
      const prev = index > 0 ? `tk-${lane.id}-${String(index).padStart(2, '0')}` : null;
      const depends = [...(prev ? [prev] : []), ...(EXTRA_DEPS[id] || [])];
      const assignee =
        FORCED[id] ||
        (status === 'backlog' ? null : lane.owners[index % lane.owners.length]);
      const progress =
        status === 'done' ? 100 :
        status === 'running' ? 35 + ((index * 13) % 44) :
        status === 'review' ? 92 : status === 'blocked' ? 60 : 0;
      const created = ago(2_400 - issue * 22);
      const started = ['running', 'review', 'done', 'blocked'].includes(status)
        ? ago(1_100 - issue * 9)
        : null;
      const completed = status === 'done' ? ago(900 - issue * 8) : null;
      stmt.run(
        id,
        MISSION.id,
        title,
        `${lane.name} lane work item. Acceptance: source-bound evidence, no silent scope change, reviewer sign-off before merge.`,
        lane.id,
        kind,
        status,
        status === 'blocked' ? 1 : 2 + (index % 3),
        assignee,
        json([...new Set(depends)]),
        issue,
        status === 'done' ? `https://github.com/swarmdesk/atlas/pull/${700 + issue}` : null,
        `swarm/${lane.id}/${String(index + 1).padStart(2, '0')}-${title
          .toLowerCase()
          .replace(/[^a-z0-9]+/g, '-')
          .replace(/^-|-$/g, '')
          .slice(0, 28)}`,
        progress,
        estimate,
        json([lane.id, kind]),
        created,
        ago(Math.floor(Math.random() * 40) + 2),
        started,
        completed,
      );
      issue += 1;
    });
  }
}

function bindAgentsToTasks() {
  for (const agent of AGENTS) {
    const row = db
      .prepare(
        `SELECT id, status FROM tasks WHERE assignee_id = ?
         ORDER BY CASE status WHEN 'running' THEN 0 WHEN 'review' THEN 1 ELSE 2 END LIMIT 1`,
      )
      .get(agent.id);
    if (row) {
      db.prepare(
        'UPDATE agents SET current_task_id = ?, status = ? WHERE id = ?',
      ).run(
        row.id,
        row.status === 'review' ? 'reviewing' : row.status === 'blocked' ? 'blocked' : 'working',
        agent.id,
      );
    }
  }
}

function insertLeanUnits() {
  const stmt = db.prepare(
    `INSERT INTO lean_units (id, task_id, name, file, statement_lean, statement_nl,
       backtranslation, status, diagnostics, axioms, fidelity, hash, reviewer_id,
       last_checked_at, created_at, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  );
  for (const unit of LEAN_UNITS) {
    const fidelity = unit.bt ? similarity(unit.nl, unit.bt) : null;
    stmt.run(
      unit.id,
      unit.task,
      unit.name,
      unit.file,
      unit.lean,
      unit.nl,
      unit.bt,
      'pending',
      '[]',
      json(unit.axioms),
      fidelity,
      null,
      unit.reviewer,
      null,
      ago(1_500),
      ago(5),
    );
  }
}

function insertReviews() {
  const rows = [
    {
      id: 'rv-01', unit: 'lu-09', task: 'tk-lean-07', reviewer: 'ag-judge',
      verdict: 'repair', fidelity: 0.79,
      notes:
        'Natural-language statement drops the side condition b ≤ a. Lean is the weaker claim; repair the prose, not the kernel. Re-run fidelity after edit.',
      at: 22,
    },
    {
      id: 'rv-02', unit: 'lu-04', task: 'tk-lean-02', reviewer: 'ag-verity',
      verdict: 'accept', fidelity: 1,
      notes: 'Token diff clean. Length semantics preserved both directions; no hidden hypothesis.',
      at: 64,
    },
    {
      id: 'rv-03', unit: 'lu-10', task: 'tk-lean-07', reviewer: 'ag-verity',
      verdict: 'pending', fidelity: 1,
      notes: 'Awaiting production agent. Proof contains sorry; kernel admits, fidelity does not.',
      at: 18,
    },
    {
      id: 'rv-04', unit: 'lu-12', task: 'tk-lean-06', reviewer: 'ag-judge',
      verdict: 'reject', fidelity: 1,
      notes: 'Statement is false at n = 1. Reject at kernel; open a new producer round with corrected statement.',
      at: 40,
    },
    {
      id: 'rv-05', unit: 'lu-06', task: 'tk-lean-03', reviewer: 'ag-curator',
      verdict: 'accept', fidelity: 0.92,
      notes: 'Backtranslation expands the shorthand "associative" into the full equation. Accept.',
      at: 96,
    },
    {
      id: 'rv-06', unit: 'lu-08', task: 'tk-lean-04', reviewer: 'ag-curator',
      verdict: 'repair', fidelity: 0.88,
      notes: 'Prose calls double a definition; backtranslation keeps it opaque. Expand the definition in NL.',
      at: 12,
    },
  ];
  const stmt = db.prepare(
    `INSERT INTO reviews (id, unit_id, task_id, reviewer_id, verdict, notes, fidelity, created_at, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  );
  for (const row of rows) {
    stmt.run(
      row.id, row.unit, row.task, row.reviewer, row.verdict, row.notes,
      row.fidelity, ago(row.at + 80), ago(row.at),
    );
  }
}

function insertMessages() {
  const rows = [
    ['ag-atlas', 'handoff', 'Mission seeded: 12 agents, 62 issues, 7 lanes. Router is leasing by capability, not by window.', 118, 'tk-orchestrator-01'],
    ['ag-loom', 'note', 'DAG validated, 0 cycles. Critical path is ingest → lean → review (9 hops). Layout contract frozen for the canvas.', 104, 'tk-graph-03'],
    ['ag-forge', 'note', 'SQLite WAL is on. Snapshot endpoint returns agents + tasks + units in one round trip; deltas ride the socket.', 96, 'tk-infra-02'],
    ['ag-pulse', 'note', 'Socket reconnects with backoff, event replay by cursor. Stop button is wired to the process supervisor, dry-run first.', 88, 'tk-ui-01'],
    ['ag-judge', 'review', 'Fidelity sweep: lu-09 NL is missing b ≤ a. Lean is strictly weaker than the prose. Flagged repair, not a proof gap.', 72, 'tk-lean-07'],
    ['ag-verity', 'review', 'Independent read agrees on lu-09. Also: lu-10 has a clean kernel trace but a sorry; do not accept on fidelity alone.', 66, 'tk-lean-07'],
    ['ag-scribe', 'note', 'Backtranslations submitted for lu-01…lu-08. Token LCS ≥ 0.94 except lu-07, where the prose is terse.', 60, 'tk-lean-05'],
    ['ag-kernel', 'note', 'Warm olean cache cut lu-04 check from 3.1 s to 0.7 s. Reusing the same Lake root; no shared package writes.', 54, 'tk-lean-09'],
    ['ag-mosaic', 'note', 'Workbench now shows Lean | NL | backtranslation in one fold, with the diff pinned to the mismatched token.', 47, 'tk-ui-06'],
    ['ag-curator', 'review', 'PR #767 is review-ready. Two-key rule satisfied; merge queue is waiting on the fidelity gate, not on tests.', 42, 'tk-review-02'],
    ['ag-nomad', 'note', 'Qoder session store has 3 active projects. Codex index adds 2 rollouts today. DSH runtime metadata is present but stale.', 36, 'tk-ingest-05'],
    ['ag-argus', 'note', 'Connect panel probes: Qoder CN found, DSH found, Codex CLI found. MCP config snippets emitted for all three.', 30, 'tk-infra-08'],
    ['ag-atlas', 'handoff', 'Rebalancing: Lean lane is 2 agents over capacity. Moving lu-07 repair to Scribe; Judge stays on fidelity scoring.', 24, 'tk-orchestrator-04'],
    ['ag-judge', 'note', 'Mismatch was prose-level. Repair proposal: “for b ≤ a, (a − b) + b = a”. Awaiting reviewer, no Lean edit.', 17, 'tk-lean-07'],
    ['ag-verity', 'system', 'Stale writer cleared on tk-lean-06 after 14 min without heartbeat. Lease returned to the pool.', 11, 'tk-lean-06'],
    ['ag-pulse', 'note', 'Graph canvas is live at 60 fps with 62 nodes. Edge highlighting follows the critical path, not hover.', 6, 'tk-ui-04'],
    ['ag-forge', 'note', 'MCP server is up on stdio. Tools: claim_task, report_task, submit_backtranslation, submit_review, heartbeat.', 3, 'tk-infra-04'],
    ['ag-scribe', 'note', 'Two backtranslation jobs queued behind the fidelity gate. Both independent of the producer; reviewers cannot see author notes.', 1, 'tk-lean-05'],
  ];
  const stmt = db.prepare(
    'INSERT INTO messages (id, mission_id, agent_id, task_id, kind, body, created_at, meta) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
  );
  for (const [agent, kind, body, minutes, task] of rows) {
    stmt.run(uid('msg'), MISSION.id, agent, task, kind, body, ago(minutes), '{}');
  }
}

function insertSessions() {
  const home = os.homedir().replace(/\\/g, '/');
  const project = `${home}/projects/swarmdesk`;
  const mathlib = `${home}/projects/lean-mathlib4`;
  const rows = [
    ['se-01', 'codex', `${home}/.codex/sessions/2026/11/04/rollout-2026-11-04T09-12-41-atlas.jsonl`, 'SwarmDesk orchestrator bootstrap', 'gpt-5.1-codex', project, 184_203, 96, 'active', 4],
    ['se-02', 'qoder', `${home}/.qoder-cn/projects/demo-swarmdesk/chat.jsonl`, 'Control plane + Lean runner', 'qwen3-coder-plus', project, 121_887, 143, 'active', 9],
    ['se-03', 'dsh', `${home}/.dsh/dsh-runtimes/8f2a/runtime.json`, 'Fidelity review — unit 09', 'deepseek-v3.2', mathlib, 67_410, 52, 'active', 18],
    ['se-04', 'qoder', `${home}/.qoder-cn/projects/demo-swarmdesk/chat-2.jsonl`, 'React Flow canvas pass', 'qwen3-coder-plus', `${project}/web`, 88_922, 71, 'observed', 44],
    ['se-05', 'codex', `${home}/.codex/sessions/2026/11/03/rollout-2026-11-03T21-40-08-loom.jsonl`, 'DAG layout + critical path', 'gpt-5.1-codex-mini', project, 54_361, 38, 'observed', 190],
    ['se-06', 'dsh', `${home}/.dsh/dsh-runtimes/1c77/runtime.json`, 'Kernel axioms audit', 'deepseek-v3.2', mathlib, 43_057, 29, 'stale', 640],
  ];
  const stmt = db.prepare(
    `INSERT INTO sessions (id, source, path, title, model, cwd, tokens, turns, status, origin, last_activity, imported_agent_id)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  );
  for (const row of rows) {
    stmt.run(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], row[8], 'demo', ago(row[9]), null);
  }
}

function insertEvents() {
  const rows = [
    ['mission.created', 'mission', 'ms-atlas', 'Mission opened with 7 lanes and 62 issues', 2_800],
    ['agent.registered', 'agent', 'ag-atlas', 'Codex-Atlas joined the swarm as orchestrator', 2_740],
    ['graph.validated', 'mission', 'ms-atlas', 'DAG validated: 0 cycles, critical path 9 hops', 2_600],
    ['task.completed', 'task', 'tk-ingest-01', 'Qoder session parser merged in PR #701', 2_380],
    ['agent.heartbeat', 'agent', 'ag-forge', 'Forge heartbeat, lease renewed', 2_200],
    ['task.completed', 'task', 'tk-graph-03', 'Dagre layout contract frozen', 1_940],
    ['lean.verified', 'lean', 'lu-01', 'nat_add_comm: kernel clean, axioms none', 1_680],
    ['task.completed', 'task', 'tk-lean-03', 'Axiom audit merged', 1_420],
    ['review.accepted', 'review', 'rv-02', 'lu-04 accepted after token diff', 1_180],
    ['agent.status', 'agent', 'ag-argus', 'Argus idle after integration probe', 980],
    ['task.review', 'task', 'tk-ui-06', 'Workbench moved to review', 860],
    ['lean.checked', 'lean', 'lu-11', 'bad_reverse_self: kernel error at rfl', 690],
    ['review.repair', 'review', 'rv-01', 'lu-09 flagged: NL missing side condition', 520],
    ['task.blocked', 'task', 'tk-orchestrator-09', 'Multi-mission scheduler needs graph re-plan', 460],
    ['agent.heartbeat', 'agent', 'ag-scribe', 'Scribe heartbeat, 2 jobs queued', 360],
    ['message.sent', 'agent', 'ag-judge', 'Judge posted fidelity split on lu-09', 240],
    ['session.scanned', 'session', 'se-03', 'DSH runtime matched to Verity', 190],
    ['task.started', 'task', 'tk-infra-04', 'MCP server implementation started', 120],
    ['lean.backtranslation', 'lean', 'lu-05', 'Backtranslation submitted by Scribe', 88],
    ['agent.heartbeat', 'agent', 'ag-pulse', 'Pulse reconnected socket with cursor 412', 44],
    ['review.opened', 'review', 'rv-06', 'lu-08 repair requested', 26],
    ['task.progress', 'task', 'tk-infra-04', 'MCP server 68% — tools wired', 9],
  ];
  const stmt = db.prepare(
    'INSERT INTO events (id, type, entity, payload, created_at) VALUES (?, ?, ?, ?, ?)',
  );
  for (const [type, entity, id, message, minutes] of rows) {
    stmt.run(uid('ev'), type, entity, json({ message, id }), ago(minutes));
  }
}

export function seed() {
  resetDb();
  insertMission();
  insertAgents();
  insertTasks();
  bindAgentsToTasks();
  insertLeanUnits();
  insertReviews();
  insertMessages();
  insertSessions();
  insertEvents();
  setSetting('demoMode', true);
  setSetting('tickMs', 2_400);
  setSetting('fidelityThreshold', 0.9);
  setSetting('maxConcurrent', 16);
  setSetting('leanAutocheck', true);
  setSetting('autoReview', true);
  setSetting('leanBin', process.env.SWARMDESK_LEAN || 'lean');
  setSetting('leanMode', 'file');
  setSetting('leanRoot', '');
  emitEvent('mission.seeded', 'mission', { id: MISSION.id, agents: AGENTS.length, tasks: countTasks() });
  return { agents: AGENTS.length, tasks: countTasks(), leanUnits: LEAN_UNITS.length };
}

function countTasks() {
  return db.prepare('SELECT COUNT(*) AS n FROM tasks').get().n;
}

export function ensureSeeded() {
  const count = db.prepare('SELECT COUNT(*) AS n FROM missions').get().n;
  if (count === 0) return seed();
  return null;
}

const invokedDirectly =
  process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);

if (invokedDirectly) {
  const result = seed();
  console.log(`Seeded SwarmDesk: ${result.agents} agents, ${result.tasks} tasks, ${result.leanUnits} Lean units.`);
}
