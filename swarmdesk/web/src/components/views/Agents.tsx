import {
  ArrowUpRight,
  Bot,
  Clock3,
  Cpu,
  Fingerprint,
  MessageSquare,
  Plus,
  Search,
  Send,
  Square,
  Terminal,
  UserPlus,
  Zap,
} from 'lucide-react';
import { useEffect, useState } from 'react';
import {
  fmtCost,
  fmtNum,
  laneLabel,
  STATUS_COLOR,
  timeAgo,
} from '../../lib/format';
import { useStore } from '../../state/store';
import type { Agent, AgentKind } from '../../types';
import type { Route } from '../../lib/routes';
import {
  Avatar,
  Drawer,
  Empty,
  Modal,
  Panel,
  Progress,
  Segmented,
  Sparkline,
  StatusDot,
  StatusPill,
} from '../ui';

const KINDS: { value: 'all' | AgentKind; label: string }[] = [
  { value: 'all', label: 'All' },
  { value: 'codex', label: 'Codex' },
  { value: 'qoder', label: 'Qoder' },
  { value: 'dsh', label: 'DSH' },
  { value: 'custom', label: 'Custom' },
];

export function Agents({
  param,
  onNavigate,
}: {
  param: string;
  onNavigate: (route: Route, param?: string) => void;
}) {
  const { state, mutate, toast } = useStore();
  const [kind, setKind] = useState<'all' | AgentKind>('all');
  const [status, setStatus] = useState('all');
  const [query, setQuery] = useState('');
  const [composer, setComposer] = useState(false);
  const [messageFor, setMessageFor] = useState<Agent | null>(null);

  useEffect(() => {
    const open = () => setComposer(true);
    window.addEventListener('swarmdesk:new-agent', open);
    return () => window.removeEventListener('swarmdesk:new-agent', open);
  }, []);

  if (!state) return null;
  const selected = param ? state.agents.find((agent) => agent.id === param) || null : null;

  const filtered = state.agents.filter((agent) => {
    if (kind !== 'all' && agent.kind !== kind) return false;
    if (status !== 'all' && agent.status !== status) return false;
    if (query.trim()) {
      const text = `${agent.name} ${agent.role} ${agent.model} ${agent.lane}`.toLowerCase();
      if (!text.includes(query.trim().toLowerCase())) return false;
    }
    return true;
  });

  const totals = {
    working: state.agents.filter((agent) => agent.status === 'working').length,
    reviewing: state.agents.filter((agent) => agent.status === 'reviewing').length,
    idle: state.agents.filter((agent) => agent.status === 'idle').length,
    tokens: state.agents.reduce((sum, agent) => sum + agent.tokensIn + agent.tokensOut, 0),
    cost: state.agents.reduce((sum, agent) => sum + agent.cost, 0),
  };

  const close = () => onNavigate('agents');

  return (
    <div className="view view--agents">
      <div className="stat-strip">
        <div><span>Registered</span><strong>{state.agents.length}</strong></div>
        <div><span>Working</span><strong className="tone-green">{totals.working}</strong></div>
        <div><span>Reviewing</span><strong className="tone-violet">{totals.reviewing}</strong></div>
        <div><span>Idle</span><strong>{totals.idle}</strong></div>
        <div><span>Tokens</span><strong>{fmtNum(totals.tokens)}</strong></div>
        <div><span>Spend</span><strong>{fmtCost(totals.cost)}</strong></div>
        <div className="stat-strip__right">
          <button type="button" className="btn btn--primary" onClick={() => setComposer(true)}>
            <UserPlus size={16} /> Register agent
          </button>
        </div>
      </div>

      <div className="toolbar">
        <Segmented value={kind} options={KINDS} onChange={setKind} />
        <div className="toolbar__right">
          <label className="search-field">
            <Search size={15} />
            <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Filter agents…" />
          </label>
          <select className="select" value={status} onChange={(event) => setStatus(event.target.value)}>
            <option value="all">Any status</option>
            <option value="working">Working</option>
            <option value="reviewing">Reviewing</option>
            <option value="idle">Idle</option>
            <option value="blocked">Blocked</option>
            <option value="offline">Offline</option>
          </select>
        </div>
      </div>

      {filtered.length ? (
        <div className="agent-grid">
          {filtered.map((agent) => (
            <AgentCard
              key={agent.id}
              agent={agent}
              taskTitle={state.tasks.find((task) => task.id === agent.currentTaskId)?.title}
              onOpen={() => onNavigate('agents', agent.id)}
            />
          ))}
        </div>
      ) : (
        <Panel>
          <Empty title="No agents match" hint="Change the filter or register a new runtime." />
        </Panel>
      )}

      {selected && (
        <Drawer
          title={<span className="drawer-title"><Avatar name={selected.name} kind={selected.kind} size={38} accent={selected.accent} /> {selected.name}</span>}
          subtitle={<>{selected.role} · <span className="mono">{selected.id}</span></>}
          onClose={close}
        >
          <AgentDetail
            agent={selected}
            onMessage={() => setMessageFor(selected)}
            onStop={async () => {
              await mutate(`/agents/${selected.id}/stop`, 'POST', {});
              toast(`${selected.name} stopped`, 'warn');
            }}
            onHeartbeat={async () => {
              await mutate(`/agents/${selected.id}/heartbeat`, 'POST', {});
              toast('Heartbeat refreshed', 'success');
            }}
            onConnect={() => onNavigate('connect')}
          />
        </Drawer>
      )}

      {composer && (
        <AgentComposer
          onClose={() => setComposer(false)}
          onSubmit={async (body) => {
            const agent = await mutate<Agent>('/agents', 'POST', body);
            setComposer(false);
            toast(`${agent.name} registered`, 'success');
            onNavigate('agents', agent.id);
          }}
        />
      )}

      {messageFor && (
        <MessageComposer
          title={`Message ${messageFor.name}`}
          onClose={() => setMessageFor(null)}
          onSubmit={async (body) => {
            await mutate('/messages', 'POST', { body, agentId: messageFor.id, kind: 'note' });
            setMessageFor(null);
            toast('Message posted to the board', 'success');
          }}
        />
      )}
    </div>
  );
}

function AgentCard({ agent, taskTitle, onOpen }: { agent: Agent; taskTitle?: string; onOpen: () => void }) {
  return (
    <button type="button" className="agent-card" onClick={onOpen} style={{ '--agent': agent.accent } as React.CSSProperties}>
      <header className="agent-card__head">
        <Avatar name={agent.name} kind={agent.kind} size={42} accent={agent.accent} />
        <div className="agent-card__id">
          <strong>{agent.name}</strong>
          <span>{agent.role}</span>
        </div>
        <StatusDot status={agent.status} />
      </header>
      <div className="agent-card__badges">
        <span className={`pill pill--kind pill--kind-${agent.kind}`}>{agent.kind}</span>
        <span className="pill pill--muted">{laneLabel(agent.lane)}</span>
        {agent.origin === 'session' && <span className="pill pill--muted">imported</span>}
        {agent.origin === 'demo' && <span className="pill pill--muted">simulated</span>}
        <span className="agent-card__model">{agent.model}</span>
      </div>
      <div className="agent-card__task">
        <span>current lease</span>
        <p>{taskTitle || (agent.status === 'offline' ? 'Runtime offline' : 'Awaiting a ready issue')}</p>
      </div>
      <div className="agent-card__progress">
        <Progress value={agent.progress} tone={agent.status === 'blocked' ? 'red' : agent.status === 'reviewing' ? 'violet' : 'green'} />
        <span>{Math.round(agent.progress)}%</span>
      </div>
      <footer className="agent-card__foot">
        <div>
          <span>{fmtNum(agent.tokensIn + agent.tokensOut)} tokens</span>
          <span>{fmtCost(agent.cost)}</span>
        </div>
        <Sparkline values={agent.throughput} color={agent.accent} width={84} height={26} />
        <span className="agent-card__heartbeat"><Clock3 size={12} /> {timeAgo(agent.lastHeartbeat)}</span>
      </footer>
    </button>
  );
}

function AgentDetail({
  agent,
  onMessage,
  onStop,
  onHeartbeat,
  onConnect,
}: {
  agent: Agent;
  onMessage: () => void;
  onStop: () => void;
  onHeartbeat: () => void;
  onConnect: () => void;
}) {
  const { state } = useStore();
  const task = state?.tasks.find((row) => row.id === agent.currentTaskId);
  const messages = (state?.messages || []).filter((message) => message.agentId === agent.id).slice(0, 5);
  const history = (state?.tasks || []).filter((row) => row.assigneeId === agent.id).slice(0, 6);
  return (
    <div className="detail">
      <div className="detail__status">
        <StatusPill status={agent.status} />
        <span className="detail__heartbeat"><Zap size={13} /> heartbeat {timeAgo(agent.lastHeartbeat)}</span>
      </div>

      <div className="detail__actions">
        <button type="button" className="btn btn--sm" onClick={onHeartbeat}><Zap size={14} /> Heartbeat</button>
        <button type="button" className="btn btn--sm" onClick={onMessage}><MessageSquare size={14} /> Message</button>
        {agent.pid && <button type="button" className="btn btn--sm btn--danger" onClick={onStop}><Square size={13} /> Stop pid {agent.pid}</button>}
        <button type="button" className="btn btn--sm btn--ghost" onClick={onConnect}><Terminal size={14} /> Connect</button>
      </div>

      {task && (
        <div className="detail__block">
          <h4>Current lease</h4>
          <div className="lease-card">
            <div className="lease-card__top">
              <strong>{task.title}</strong>
              <StatusPill status={task.status} />
            </div>
            <p>{task.description}</p>
            <div className="lease-card__meta">
              <span>{task.id}</span>
              <span>{laneLabel(task.lane)}</span>
              <span>P{task.priority}</span>
            </div>
            <Progress value={task.progress} tone="blue" />
          </div>
        </div>
      )}

      <div className="detail__grid">
        <div><span>Model</span><strong>{agent.model}</strong></div>
        <div><span>Lane</span><strong>{laneLabel(agent.lane)}</strong></div>
        <div><span>Origin</span><strong>{agent.origin}</strong></div>
        <div><span>Session</span><strong className="mono">{agent.sessionId || '—'}</strong></div>
        <div><span>PID</span><strong className="mono">{agent.pid || '—'}</strong></div>
        <div><span>Tokens in</span><strong>{fmtNum(agent.tokensIn)}</strong></div>
        <div><span>Tokens out</span><strong>{fmtNum(agent.tokensOut)}</strong></div>
        <div><span>Spend</span><strong>{fmtCost(agent.cost)}</strong></div>
      </div>

      {agent.cwd && (
        <div className="detail__block">
          <h4>Working directory</h4>
          <code className="code-line">{agent.cwd}</code>
        </div>
      )}

      <div className="detail__block">
        <h4>Capabilities</h4>
        <div className="chips">
          {agent.capabilities.length
            ? agent.capabilities.map((capability) => <span key={capability}>{capability}</span>)
            : <span className="muted">Not declared</span>}
        </div>
      </div>

      <div className="detail__block">
        <h4>Throughput</h4>
        <div className="detail__spark">
          <Sparkline values={agent.throughput} color={agent.accent} width={320} height={54} />
          <span>{agent.throughput.at(-1) || 0} calls / tick</span>
        </div>
      </div>

      <div className="detail__block">
        <h4>Recent leases</h4>
        <div className="mini-table">
          {history.map((row) => (
            <div key={row.id} className="mini-table__row">
              <span className="mono">{row.id}</span>
              <span>{row.title}</span>
              <StatusPill status={row.status} />
            </div>
          ))}
          {!history.length && <p className="muted">No leases yet.</p>}
        </div>
      </div>

      <div className="detail__block">
        <h4>Recent notes</h4>
        {messages.map((message) => (
          <div className="note-row" key={message.id}>
            <span className={`feed__kind feed__kind--${message.kind}`}>{message.kind}</span>
            <p>{message.body}</p>
            <time>{timeAgo(message.createdAt)}</time>
          </div>
        ))}
        {!messages.length && <p className="muted">No notes posted by this agent.</p>}
      </div>
    </div>
  );
}

function AgentComposer({
  onClose,
  onSubmit,
}: {
  onClose: () => void;
  onSubmit: (body: Record<string, unknown>) => Promise<void>;
}) {
  const [name, setName] = useState('');
  const [kind, setKind] = useState<AgentKind>('codex');
  const [role, setRole] = useState('Swarm agent');
  const [model, setModel] = useState('gpt-5.1-codex');
  const [lane, setLane] = useState('general');
  const [busy, setBusy] = useState(false);
  const { toast } = useStore();

  const submit = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!name.trim()) return;
    setBusy(true);
    try {
      await onSubmit({ name, kind, role, model, lane });
    } catch {
      toast('Could not register agent', 'error');
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal title="Register an agent" subtitle="Any MCP-capable runtime can join the board." onClose={onClose}>
      <form className="form" onSubmit={submit}>
        <label>
          <span>Display name</span>
          <input value={name} onChange={(event) => setName(event.target.value)} placeholder="Codex-Orion" autoFocus />
        </label>
        <div className="form__row">
          <label>
            <span>Runtime kind</span>
            <select value={kind} onChange={(event) => setKind(event.target.value as AgentKind)}>
              <option value="codex">Codex</option>
              <option value="qoder">Qoder</option>
              <option value="dsh">DSH</option>
              <option value="custom">Custom / other</option>
            </select>
          </label>
          <label>
            <span>Preferred lane</span>
            <input value={lane} onChange={(event) => setLane(event.target.value)} placeholder="lean" />
          </label>
        </div>
        <label>
          <span>Role</span>
          <input value={role} onChange={(event) => setRole(event.target.value)} />
        </label>
        <label>
          <span>Model</span>
          <input value={model} onChange={(event) => setModel(event.target.value)} />
        </label>
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn--primary" disabled={busy || !name.trim()}>
            <Plus size={15} /> {busy ? 'Registering…' : 'Register agent'}
          </button>
        </footer>
      </form>
    </Modal>
  );
}

function MessageComposer({
  title,
  onClose,
  onSubmit,
}: {
  title: string;
  onClose: () => void;
  onSubmit: (body: string) => Promise<void>;
}) {
  const [body, setBody] = useState('');
  const [busy, setBusy] = useState(false);
  return (
    <Modal title={title} subtitle="Visible on the activity stream and to every connected agent." onClose={onClose}>
      <form
        className="form"
        onSubmit={async (event) => {
          event.preventDefault();
          if (!body.trim()) return;
          setBusy(true);
          try { await onSubmit(body.trim()); } finally { setBusy(false); }
        }}
      >
        <label>
          <span>Message</span>
          <textarea value={body} onChange={(event) => setBody(event.target.value)} rows={5} placeholder="Handoff, blocker, or review note…" autoFocus />
        </label>
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn--primary" disabled={busy || !body.trim()}>
            <Send size={15} /> {busy ? 'Posting…' : 'Post message'}
          </button>
        </footer>
      </form>
    </Modal>
  );
}
