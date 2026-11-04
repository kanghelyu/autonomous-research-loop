import {
  ArrowUpRight,
  Bot,
  CheckCircle2,
  GitBranch,
  Radio,
  ShieldCheck,
  Sparkles,
  Waypoints,
} from 'lucide-react';
import { useMemo } from 'react';
import {
  Area,
  AreaChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';
import {
  fmtCost,
  fmtNum,
  fmtPct,
  laneLabel,
  STATUS_COLOR,
  timeAgo,
} from '../../lib/format';
import { useStore } from '../../state/store';
import type { Agent, LeanUnit, Task } from '../../types';
import type { Route } from '../../lib/routes';
import {
  Avatar,
  Empty,
  MetricCard,
  Panel,
  Progress,
  ScoreRing,
  Sparkline,
  StatusDot,
  StatusPill,
} from '../ui';

const STATUS_TONE: Record<string, 'blue' | 'green' | 'violet' | 'amber' | 'red'> = {
  working: 'green',
  reviewing: 'violet',
  blocked: 'red',
  idle: 'blue',
};

export function Overview({ onNavigate }: { onNavigate: (route: Route, param?: string) => void }) {
  const { state } = useStore();
  if (!state) return null;

  const { agents, tasks, leanUnits, reviews, messages } = state;
  const online = agents.filter((agent) => agent.status !== 'offline');
  const working = agents.filter((agent) => agent.status === 'working').length;
  const reviewing = agents.filter((agent) => agent.status === 'reviewing').length;
  const done = tasks.filter((task) => task.status === 'done').length;
  const running = tasks.filter((task) => task.status === 'running').length;
  const ready = tasks.filter((task) => task.status === 'ready').length;
  const blocked = tasks.filter((task) => task.status === 'blocked').length;
  const review = tasks.filter((task) => task.status === 'review').length;
  const verified = leanUnits.filter((unit) => unit.status === 'verified').length;
  const attention = leanUnits.filter((unit) => ['mismatch', 'failing', 'pending'].includes(unit.status));
  const pendingReviews = reviews.filter((row) => row.verdict === 'pending').length;
  const scored = leanUnits.filter((unit) => unit.fidelity != null);
  const avgFidelity = scored.length
    ? scored.reduce((sum, unit) => sum + (unit.fidelity || 0), 0) / scored.length
    : null;
  const tokens = agents.reduce((sum, agent) => sum + agent.tokensIn + agent.tokensOut, 0);
  const cost = agents.reduce((sum, agent) => sum + agent.cost, 0);

  const throughput = useMemo(() => {
    const series: number[] = [];
    for (let index = 0; index < 12; index += 1) {
      series.push(agents.reduce((sum, agent) => sum + (agent.throughput[index] || 0), 0));
    }
    return series.map((value, index) => ({ tick: `T-${11 - index}`, value }));
  }, [agents]);

  const lanes = useMemo(() => {
    const order = ['running', 'review', 'ready', 'backlog', 'done', 'blocked'];
    const map = new Map<string, Record<string, number>>();
    for (const task of tasks) {
      const row = map.get(task.lane) || {};
      row[task.status] = (row[task.status] || 0) + 1;
      map.set(task.lane, row);
    }
    return [...map.entries()]
      .map(([lane, counts]) => ({
        lane,
        counts,
        total: Object.values(counts).reduce((sum, value) => sum + value, 0),
      }))
      .sort((a, b) => b.total - a.total)
      .slice(0, 7);
  }, [tasks]);

  const path = useMemo(() => criticalPath(tasks), [tasks]);

  return (
    <div className="view view--overview">
      <section className="hero">
        <div className="hero__glow" aria-hidden />
        <div className="hero__content">
          <div className="hero__eyebrow">
            <span className="live-dot" />
            mission {state.mission?.status || 'running'}
          </div>
          <h1>{state.mission?.title}</h1>
          <p>{state.mission?.objective}</p>
          <div className="hero__chips">
            <span>{online.length} agents online</span>
            <span>{tasks.length} issues</span>
            <span>{leanUnits.length} Lean units</span>
            <span>{leanUnits.filter((unit) => unit.backtranslation).length} backtranslated</span>
            <span className="hero__chip--accent">{state.server.lean.split(' ')[0].toLowerCase()} {state.server.lean.split(' ')[1] || ''}</span>
          </div>
          <div className="hero__actions">
            <button type="button" className="btn btn--primary" onClick={() => onNavigate('graph')}>
              <Waypoints size={16} /> Open live graph
            </button>
            <button type="button" className="btn" onClick={() => onNavigate('lean')}>
              <ShieldCheck size={16} /> Fidelity workbench
            </button>
            <button type="button" className="btn btn--ghost" onClick={() => onNavigate('connect')}>
              <Radio size={16} /> Connect a runtime
            </button>
          </div>
        </div>
        <div className="hero__stats">
          <div className="hero__ring">
            <ScoreRing value={done / Math.max(1, tasks.length)} threshold={0} size={132} label="issue completion" />
          </div>
          <div className="hero__mini">
            <div><strong>{done}</strong><span>of {tasks.length} issues closed</span></div>
            <div><strong>{online.length}</strong><span>agent runtimes online</span></div>
            <div><strong>{fmtPct(avgFidelity)}</strong><span>average lexical fidelity</span></div>
          </div>
        </div>
      </section>

      <div className="metric-grid">
        <MetricCard
          label="Agent mesh"
          value={`${online.length}`}
          suffix={`/ ${agents.length}`}
          tone="green"
          icon={<Bot size={17} />}
          detail={<>{working} working · {reviewing} reviewing · {online.length - working - reviewing} idle</>}
        >
          <div className="metric__foot">
            <div className="avatar-stack">
              {online.slice(0, 6).map((agent) => <Avatar key={agent.id} name={agent.name} kind={agent.kind} size={24} accent={agent.accent} />)}
              {online.length > 6 && <span className="avatar-more">+{online.length - 6}</span>}
            </div>
            <span className="metric__tokens">{fmtNum(tokens)} tokens · {fmtCost(cost)}</span>
          </div>
        </MetricCard>

        <MetricCard
          label="In flight"
          value={running + review}
          tone="blue"
          icon={<GitBranch size={17} />}
          detail={<>{running} running · {review} in review · {ready} ready</>}
        >
          <div className="metric__foot">
            <Progress value={(running / Math.max(1, tasks.length)) * 100} tone="blue" thin />
            <span className="metric__tokens">{blocked} blocked</span>
          </div>
        </MetricCard>

        <MetricCard
          label="Kernel verified"
          value={verified}
          suffix={`/ ${leanUnits.length}`}
          tone="violet"
          icon={<CheckCircle2 size={17} />}
          detail={<>{attention.length} need attention · {pendingReviews} reviews pending</>}
        >
          <div className="metric__foot">
            <Progress value={(verified / Math.max(1, leanUnits.length)) * 100} tone="violet" thin />
            <span className="metric__tokens">{leanUnits.reduce((sum, unit) => sum + unit.diagnostics.length, 0)} diagnostics</span>
          </div>
        </MetricCard>

        <MetricCard
          label="Fidelity gate"
          value={avgFidelity == null ? '—' : fmtPct(avgFidelity)}
          tone="amber"
          icon={<Sparkles size={17} />}
          detail={<>threshold {fmtPct(Number(state.settings.fidelityThreshold ?? 0.9))} · {scored.length} scored units</>}
        >
          <div className="metric__foot">
            <div className="gate-track">
              <span style={{ width: `${(avgFidelity || 0) * 100}%` }} />
              <i style={{ left: `${Number(state.settings.fidelityThreshold ?? 0.9) * 100}%` }} />
            </div>
            <span className="metric__tokens">lexical triage</span>
          </div>
        </MetricCard>
      </div>

      <div className="grid grid--2-1">
        <Panel
          title="Agent mesh"
          hint="Every runtime is a first-class worker under the same lease"
          action={<button type="button" className="link-btn" onClick={() => onNavigate('agents')}>All agents <ArrowUpRight size={13} /></button>}
        >
          <div className="agent-mini-grid">
            {agents.slice(0, 8).map((agent) => (
              <AgentMini key={agent.id} agent={agent} task={tasks.find((task) => task.id === agent.currentTaskId)} onOpen={() => onNavigate('agents', agent.id)} />
            ))}
          </div>
        </Panel>

        <Panel
          title="Live activity"
          hint="Handoffs, verdicts and kernel results"
          action={<button type="button" className="link-btn" onClick={() => onNavigate('activity')}>Stream <ArrowUpRight size={13} /></button>}
        >
          <div className="feed">
            {messages.slice(0, 7).map((message) => {
              const agent = agents.find((row) => row.id === message.agentId);
              return (
                <div className="feed__row" key={message.id}>
                  {agent
                    ? <Avatar name={agent.name} kind={agent.kind} size={28} accent={agent.accent} />
                    : <span className="feed__system"><ShieldCheck size={14} /></span>}
                  <div className="feed__body">
                    <div className="feed__head">
                      <strong>{agent?.name || 'Control plane'}</strong>
                      <span className={`feed__kind feed__kind--${message.kind}`}>{message.kind}</span>
                      <time>{timeAgo(message.createdAt)}</time>
                    </div>
                    <p>{message.body}</p>
                  </div>
                </div>
              );
            })}
            {!messages.length && <Empty title="No handoffs yet" hint="Agents will post here as they claim and report work." />}
          </div>
        </Panel>
      </div>

      <div className="grid grid--2-1">
        <Panel title="Swarm throughput" hint="Aggregate tool calls per tick across every runtime">
          <div className="chart-wrap">
            <ResponsiveContainer width="100%" height={220}>
              <AreaChart data={throughput} margin={{ top: 8, right: 8, bottom: 0, left: -18 }}>
                <defs>
                  <linearGradient id="throughputFill" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0%" stopColor="#6ea8ff" stopOpacity={0.45} />
                    <stop offset="100%" stopColor="#6ea8ff" stopOpacity={0.02} />
                  </linearGradient>
                </defs>
                <CartesianGrid stroke="rgba(255,255,255,0.05)" vertical={false} />
                <XAxis dataKey="tick" tick={{ fill: '#67768f', fontSize: 11 }} axisLine={false} tickLine={false} />
                <YAxis tick={{ fill: '#67768f', fontSize: 11 }} axisLine={false} tickLine={false} />
                <Tooltip
                  contentStyle={{ background: '#101827', border: '1px solid rgba(255,255,255,.12)', borderRadius: 10, fontSize: 12 }}
                  labelStyle={{ color: '#9fb0c8' }}
                  itemStyle={{ color: '#dce7f5' }}
                />
                <Area type="monotone" dataKey="value" stroke="#6ea8ff" strokeWidth={2} fill="url(#throughputFill)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
          <div className="chart-legend">
            <span><i style={{ background: '#6ea8ff' }} /> tool calls / tick</span>
            <span className="chart-legend__right">{fmtNum(throughput.at(-1)?.value || 0)} current</span>
          </div>
        </Panel>

        <Panel
          title="Fidelity gate"
          hint="Lean is verified; language must reconstruct it"
          action={<button type="button" className="link-btn" onClick={() => onNavigate('lean')}>Workbench <ArrowUpRight size={13} /></button>}
        >
          <div className="fidelity-summary">
            <ScoreRing value={avgFidelity} size={92} label="lexical" />
            <div className="fidelity-summary__counts">
              <span><i className="dot dot--green" /> {verified} verified</span>
              <span><i className="dot dot--amber" /> {leanUnits.filter((unit) => unit.status === 'mismatch').length} mismatch</span>
              <span><i className="dot dot--red" /> {leanUnits.filter((unit) => unit.status === 'failing').length} failing</span>
              <span><i className="dot dot--blue" /> {leanUnits.filter((unit) => unit.status === 'pending').length} pending</span>
            </div>
          </div>
          <div className="attention-list">
            {attention.slice(0, 4).map((unit) => (
              <button type="button" key={unit.id} className="attention-row" onClick={() => onNavigate('lean', unit.id)}>
                <StatusDot status={unit.status} />
                <span className="attention-row__name">{unit.name}</span>
                <StatusPill status={unit.status} />
                <em>{unit.fidelity == null ? '—' : fmtPct(unit.fidelity)}</em>
              </button>
            ))}
            {!attention.length && <p className="muted">Every unit is verified. The gate is clear.</p>}
          </div>
        </Panel>
      </div>

      <div className="grid grid--2-1">
        <Panel title="Lane load" hint="Work distribution across the seven lanes">
          <div className="lane-load">
            {lanes.map(({ lane, counts, total }) => (
              <div className="lane-row" key={lane}>
                <span className="lane-row__name">{laneLabel(lane)}</span>
                <div className="lane-row__bar">
                  {['running', 'review', 'ready', 'backlog', 'done', 'blocked'].map((status) => {
                    const value = counts[status] || 0;
                    if (!value) return null;
                    return (
                      <span
                        key={status}
                        style={{ width: `${(value / total) * 100}%`, background: STATUS_COLOR[status] }}
                        title={`${value} ${status}`}
                      />
                    );
                  })}
                </div>
                <span className="lane-row__total">{total}</span>
              </div>
            ))}
          </div>
          <div className="lane-legend">
            {['running', 'review', 'ready', 'backlog', 'done', 'blocked'].map((status) => (
              <span key={status}><i style={{ background: STATUS_COLOR[status] }} /> {status}</span>
            ))}
          </div>
        </Panel>

        <Panel title="Critical path" hint="The longest dependency chain still shaping delivery">
          <div className="path">
            {path.slice(0, 8).map((task, index) => (
              <button type="button" key={task.id} className="path__node" onClick={() => onNavigate('missions', task.id)}>
                <span className="path__index">{String(index + 1).padStart(2, '0')}</span>
                <span className="path__body">
                  <strong>{task.title}</strong>
                  <small>{laneLabel(task.lane)} · {task.status}</small>
                </span>
                <span className="path__dot" style={{ background: STATUS_COLOR[task.status] }} />
              </button>
            ))}
            {!path.length && <p className="muted">No dependency chain yet.</p>}
          </div>
        </Panel>
      </div>
    </div>
  );
}

function AgentMini({ agent, task, onOpen }: { agent: Agent; task?: Task; onOpen: () => void }) {
  return (
    <button type="button" className="agent-mini" onClick={onOpen} style={{ '--agent': agent.accent } as React.CSSProperties}>
      <div className="agent-mini__head">
        <Avatar name={agent.name} kind={agent.kind} size={32} accent={agent.accent} />
        <div className="agent-mini__id">
          <strong>{agent.name}</strong>
          <span>{agent.role}</span>
        </div>
        <StatusDot status={agent.status} />
      </div>
      <div className="agent-mini__task">
        {task ? <><span>{task.id}</span>{task.title}</> : <em>{agent.status === 'offline' ? 'offline' : 'awaiting lease'}</em>}
      </div>
      <div className="agent-mini__foot">
        <Progress value={task ? task.progress : agent.status === 'working' ? agent.progress : 0} tone={STATUS_TONE[agent.status] || 'blue'} thin />
        <span>{fmtNum(agent.tokensIn + agent.tokensOut)}</span>
      </div>
    </button>
  );
}

function criticalPath(tasks: Task[]): Task[] {
  const byId = new Map(tasks.map((task) => [task.id, task]));
  const depth = new Map<string, number>();
  const visiting = new Set<string>();
  const compute = (id: string): number => {
    if (depth.has(id)) return depth.get(id) as number;
    if (visiting.has(id)) return 0;
    visiting.add(id);
    const task = byId.get(id);
    if (!task) return 0;
    let best = 0;
    for (const dep of task.dependsOn) best = Math.max(best, compute(dep));
    visiting.delete(id);
    const value = 1 + best;
    depth.set(id, value);
    return value;
  };
  let leaf: Task | null = null;
  let max = 0;
  for (const task of tasks) {
    const value = compute(task.id);
    if (value > max) { max = value; leaf = task; }
  }
  const chain: Task[] = [];
  let cursor = leaf;
  while (cursor && chain.length < 14) {
    chain.unshift(cursor);
    let next: Task | null = null;
    let best = -1;
    for (const dep of cursor.dependsOn) {
      const candidate = byId.get(dep);
      const value = candidate ? depth.get(candidate.id) || 0 : -1;
      if (candidate && value > best) { best = value; next = candidate; }
    }
    cursor = next;
  }
  return chain;
}
