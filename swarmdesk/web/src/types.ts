export type AgentKind = 'codex' | 'qoder' | 'dsh' | 'custom' | 'sim';
export type AgentStatus = 'idle' | 'working' | 'reviewing' | 'blocked' | 'offline';
export type TaskStatus = 'backlog' | 'ready' | 'running' | 'review' | 'done' | 'blocked';
export type LeanStatus = 'pending' | 'checking' | 'verified' | 'mismatch' | 'failing';
export type Verdict = 'pending' | 'accept' | 'repair' | 'reject';
export type ToastTone = 'info' | 'success' | 'error' | 'warn';

export interface Mission {
  id: string;
  title: string;
  objective: string;
  brief: string;
  status: string;
  target: string | null;
  createdAt: string;
  updatedAt: string;
}

export interface Agent {
  id: string;
  name: string;
  kind: AgentKind;
  role: string;
  model: string;
  status: AgentStatus;
  lane: string;
  currentTaskId: string | null;
  sessionId: string | null;
  pid: number | null;
  cwd: string | null;
  tokensIn: number;
  tokensOut: number;
  cost: number;
  progress: number;
  throughput: number[];
  capabilities: string[];
  accent: string;
  origin: string;
  lastHeartbeat: string;
  createdAt: string;
  updatedAt: string;
}

export interface Task {
  id: string;
  missionId: string;
  title: string;
  description: string;
  lane: string;
  kind: string;
  status: TaskStatus;
  priority: number;
  assigneeId: string | null;
  dependsOn: string[];
  issueNumber: number | null;
  prUrl: string | null;
  branch: string | null;
  progress: number;
  estimate: string | null;
  tags: string[];
  createdAt: string;
  updatedAt: string;
  startedAt: string | null;
  completedAt: string | null;
}

export interface Diagnostic {
  severity: 'error' | 'warning' | 'info' | 'trace';
  line: number;
  column: number;
  code: string;
  message: string;
}

export interface LeanUnit {
  id: string;
  taskId: string | null;
  name: string;
  file: string;
  statementLean: string;
  statementNl: string;
  backtranslation: string | null;
  status: LeanStatus;
  diagnostics: Diagnostic[];
  axioms: string[];
  fidelity: number | null;
  hash: string | null;
  reviewerId: string | null;
  lastCheckedAt: string | null;
  createdAt: string;
  updatedAt: string;
}

export interface Review {
  id: string;
  unitId: string | null;
  taskId: string | null;
  reviewerId: string | null;
  verdict: Verdict;
  notes: string;
  fidelity: number | null;
  createdAt: string;
  updatedAt: string;
}

export interface Message {
  id: string;
  missionId: string | null;
  agentId: string | null;
  taskId: string | null;
  kind: string;
  body: string;
  createdAt: string;
  meta: Record<string, unknown>;
}

export interface ObservedSession {
  id: string;
  source: 'codex' | 'qoder' | 'dsh' | string;
  path: string;
  title: string;
  model: string;
  cwd: string;
  tokens: number;
  turns: number;
  status: string;
  origin: string;
  lastActivity: string;
  importedAgentId: string | null;
}

export interface SwarmEvent {
  id: string;
  type: string;
  entity: string;
  payload: Record<string, unknown>;
  createdAt: string;
}

export interface Snapshot {
  mission: Mission | null;
  agents: Agent[];
  tasks: Task[];
  leanUnits: LeanUnit[];
  reviews: Review[];
  messages: Message[];
  sessions: ObservedSession[];
  events: SwarmEvent[];
  settings: Record<string, unknown>;
  server: { now: string; pid: number; lean: string; db: string };
  demo?: { paused: boolean; tickCount: number; demoMode: boolean; agents: number };
}

export interface DiffWord {
  type: 'same' | 'add' | 'del';
  value: string;
}

export interface LeanDetail extends LeanUnit {
  producerId?: string | null;
  source: { path: string | null; content: string };
  diff: { tokens: number; words: DiffWord[] } | null;
}

export interface AppIntegration {
  id: string;
  label: string;
  kind: string;
  available: boolean;
  path: string | null;
  transport: string;
  note: string;
}

export interface IntegrationInfo {
  apps: AppIntegration[];
  snippets: {
    url: string;
    mcpPath: string;
    cliPath: string;
    qoderJson: string;
    traeJson: string;
    workbuddyJson: string;
    dshYaml: string;
    codexToml: string;
    cli: string;
    rest: string;
  };
  lean: { ok: boolean; bin: string; version?: string; error?: string };
  sessions: { source: string; n: number }[];
  supervised: { agentId: string; pid: number; alive: boolean }[];
}
