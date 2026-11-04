import {
  Activity as ActivityIcon,
  ArrowUpRight,
  Bot,
  FlaskConical,
  GitBranch,
  MessageSquare,
  Radio,
  ScanLine,
  Search,
  Settings2,
  ShieldCheck,
  Sparkles,
  Waypoints,
} from 'lucide-react';
import { useState } from 'react';
import { clockTime, relativeDate, timeAgo } from '../../lib/format';
import { useStore } from '../../state/store';
import type { SwarmEvent } from '../../types';
import type { Route } from '../../lib/routes';
import { Avatar, Empty, Panel, Segmented } from '../ui';

const GROUPS = [
  { value: 'all', label: 'All' },
  { value: 'task', label: 'Tasks' },
  { value: 'agent', label: 'Agents' },
  { value: 'lean', label: 'Lean' },
  { value: 'review', label: 'Reviews' },
  { value: 'session', label: 'Sessions' },
  { value: 'system', label: 'System' },
];

function groupOf(type: string): string {
  if (type.startsWith('task.') || type === 'mission.seeded' || type === 'mission.updated') return 'task';
  if (type.startsWith('agent.')) return 'agent';
  if (type.startsWith('lean.')) return 'lean';
  if (type.startsWith('review.')) return 'review';
  if (type.startsWith('session.')) return 'session';
  return 'system';
}

function EventIcon({ type }: { type: string }) {
  const group = groupOf(type);
  if (group === 'task') return <GitBranch size={14} />;
  if (group === 'agent') return <Bot size={14} />;
  if (group === 'lean') return <FlaskConical size={14} />;
  if (group === 'review') return <ShieldCheck size={14} />;
  if (group === 'session') return <ScanLine size={14} />;
  if (type.startsWith('message.')) return <MessageSquare size={14} />;
  return <Settings2 size={14} />;
}

function describe(event: SwarmEvent): string {
  const payload = event.payload as Record<string, unknown>;
  const bits = [
    payload.message,
    payload.title,
    payload.name,
    payload.id,
    payload.status,
  ].filter((value) => typeof value === 'string' && value);
  return bits.length ? String(bits[0]) : event.type;
}

export function ActivityView({ onNavigate }: { onNavigate: (route: Route, param?: string) => void }) {
  const { state } = useStore();
  const [group, setGroup] = useState('all');
  const [query, setQuery] = useState('');
  const [expanded, setExpanded] = useState<string | null>(null);

  if (!state) return null;
  const events = state.events;
  const filtered = events.filter((event) => {
    if (group !== 'all' && groupOf(event.type) !== group) return false;
    if (query.trim()) {
      const text = `${event.type} ${event.entity} ${JSON.stringify(event.payload)}`.toLowerCase();
      if (!text.includes(query.trim().toLowerCase())) return false;
    }
    return true;
  });

  const grouped = filtered.reduce<Record<string, SwarmEvent[]>>((acc, event) => {
    const day = relativeDate(event.createdAt);
    (acc[day] ||= []).push(event);
    return acc;
  }, {});

  const counts = GROUPS.map((row) => ({
    ...row,
    count: row.value === 'all' ? events.length : events.filter((event) => groupOf(event.type) === row.value).length,
  }));

  return (
    <div className="view view--activity">
      <div className="toolbar">
        <Segmented value={group} options={counts.map((row) => ({ value: row.value, label: row.label, count: row.count }))} onChange={setGroup} />
        <div className="toolbar__right">
          <label className="search-field search-field--sm">
            <Search size={14} />
            <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search events…" />
          </label>
          <span className="live-pill"><Radio size={12} /> streaming</span>
        </div>
      </div>

      <div className="grid grid--2-1">
        <Panel title="Event stream" hint={`${filtered.length} events · newest first`} flush>
          <div className="timeline">
            {Object.entries(grouped).map(([day, rows]) => (
              <div key={day} className="timeline__day">
                <div className="timeline__day-label"><span>{day}</span><em>{rows.length}</em></div>
                {rows.map((event) => {
                  const agent = state.agents.find((row) => row.id === event.payload.agentId);
                  const isOpen = expanded === event.id;
                  return (
                    <button
                      type="button"
                      key={event.id}
                      className={`timeline__row${isOpen ? ' is-open' : ''}`}
                      onClick={() => setExpanded(isOpen ? null : event.id)}
                    >
                      <span className={`timeline__icon timeline__icon--${groupOf(event.type)}`}><EventIcon type={event.type} /></span>
                      <span className="timeline__main">
                        <span className="timeline__type">{event.type}</span>
                        <span className="timeline__desc">{describe(event)}</span>
                        {isOpen && (
                          <pre className="timeline__raw">{JSON.stringify(event.payload, null, 2)}</pre>
                        )}
                      </span>
                      <span className="timeline__who">
                        {agent ? <><Avatar name={agent.name} kind={agent.kind} size={18} accent={agent.accent} /> {agent.name}</> : event.entity}
                      </span>
                      <time title={new Date(event.createdAt).toLocaleString()}>{clockTime(event.createdAt)}</time>
                    </button>
                  );
                })}
              </div>
            ))}
            {!filtered.length && <Empty title="No events" hint="Change the filter or let the swarm run." />}
          </div>
        </Panel>

        <div className="activity-side">
          <Panel
            title="Handoffs & notes"
            hint="What agents actually said to each other"
            action={<button type="button" className="link-btn" onClick={() => onNavigate('agents')}>Agents <ArrowUpRight size={12} /></button>}
          >
            <div className="feed feed--compact">
              {state.messages.slice(0, 12).map((message) => {
                const agent = state.agents.find((row) => row.id === message.agentId);
                return (
                  <div className="feed__row" key={message.id}>
                    {agent ? <Avatar name={agent.name} kind={agent.kind} size={26} accent={agent.accent} /> : <span className="feed__system"><Waypoints size={13} /></span>}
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
              {!state.messages.length && <Empty title="No notes yet" />}
            </div>
          </Panel>

          <Panel title="Stream composition" hint="Where the signal comes from">
            <div className="composition">
              {counts.filter((row) => row.value !== 'all').map((row) => {
                const max = Math.max(...counts.filter((item) => item.value !== 'all').map((item) => item.count), 1);
                return (
                  <div key={row.value} className="composition__row">
                    <span>{row.label}</span>
                    <div><i style={{ width: `${(row.count / max) * 100}%` }} /></div>
                    <em>{row.count}</em>
                  </div>
                );
              })}
            </div>
          </Panel>

          <div className="activity-quote">
            <ActivityIcon size={16} />
            <p>“The board is the source of truth. A session window is just one worker’s view of it.”</p>
            <span>SwarmDesk operating rule</span>
          </div>
        </div>
      </div>
    </div>
  );
}
