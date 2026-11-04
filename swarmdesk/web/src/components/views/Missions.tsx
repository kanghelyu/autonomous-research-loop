import {
  AlertTriangle,
  ArrowRight,
  GitBranch,
  FileUp,
  GitPullRequest,
  Layers,
  Plus,
  Search,
  SlidersHorizontal,
  Trash2,
  UserRound,
  X,
} from 'lucide-react';
import { useEffect, useMemo, useState } from 'react';
import {
  fmtPct,
  laneLabel,
  STATUS_COLOR,
  STATUS_LABEL,
  timeAgo,
} from '../../lib/format';
import { useStore } from '../../state/store';
import type { Mission, Task, TaskStatus } from '../../types';
import type { Route } from '../../lib/routes';
import {
  Avatar,
  Drawer,
  Empty,
  Modal,
  Progress,
  StatusDot,
  StatusPill,
} from '../ui';

const COLUMNS: { status: TaskStatus; label: string }[] = [
  { status: 'backlog', label: 'Backlog' },
  { status: 'ready', label: 'Ready' },
  { status: 'running', label: 'Running' },
  { status: 'review', label: 'In review' },
  { status: 'blocked', label: 'Blocked' },
  { status: 'done', label: 'Done' },
];

export function Missions({
  param,
  onNavigate,
}: {
  param: string;
  onNavigate: (route: Route, param?: string) => void;
}) {
  const { state, mutate, toast } = useStore();
  const [lane, setLane] = useState('all');
  const [query, setQuery] = useState('');
  const [composer, setComposer] = useState(false);
  const [importer, setImporter] = useState(false);
  const [adjusting, setAdjusting] = useState(false);
  const [dragging, setDragging] = useState<Task | null>(null);
  const [dropTarget, setDropTarget] = useState<TaskStatus | null>(null);

  useEffect(() => {
    const open = () => setComposer(true);
    window.addEventListener('swarmdesk:new-task', open);
    return () => window.removeEventListener('swarmdesk:new-task', open);
  }, []);

  if (!state) return null;
  const selected = param ? state.tasks.find((task) => task.id === param) || null : null;
  const lanes = [...new Set(state.tasks.map((task) => task.lane))];

  const filtered = state.tasks.filter((task) => {
    if (lane !== 'all' && task.lane !== lane) return false;
    if (query.trim()) {
      const text = `${task.title} ${task.id} ${task.description}`.toLowerCase();
      if (!text.includes(query.trim().toLowerCase())) return false;
    }
    return true;
  });

  const move = async (task: Task, status: TaskStatus) => {
    if (task.status === status) return;
    setDragging(null);
    setDropTarget(null);
    await mutate(`/tasks/${task.id}`, 'PATCH', { status });
    toast(`${task.id} → ${STATUS_LABEL[status] || status}`, 'info');
  };

  return (
    <div className="view view--missions">
      <div className="mission-bar">
        <div>
          <div className="eyebrow"><span className="live-dot" /> {state.mission?.status}</div>
          <h2>{state.mission?.title}</h2>
          <p>{state.mission?.brief}</p>
        </div>
        <div className="mission-bar__stats">
          <div><strong>{state.tasks.filter((task) => task.status === 'running').length}</strong><span>running</span></div>
          <div><strong>{state.tasks.filter((task) => task.status === 'review').length}</strong><span>in review</span></div>
          <div><strong>{fmtPct(state.tasks.filter((task) => task.status === 'done').length / Math.max(1, state.tasks.length))}</strong><span>complete</span></div>
          <button type="button" className="btn" onClick={() => setAdjusting(true)}><SlidersHorizontal size={16} /> Adjust direction</button>
          <button type="button" className="btn" onClick={() => setImporter(true)}><FileUp size={16} /> Import plan</button>
          <button type="button" className="btn btn--primary" onClick={() => setComposer(true)}><Plus size={16} /> New task</button>
        </div>
      </div>

      <div className="toolbar">
        <div className="lane-tabs">
          <button type="button" className={lane === 'all' ? 'is-active' : ''} onClick={() => setLane('all')}>
            All lanes <em>{state.tasks.length}</em>
          </button>
          {lanes.map((row) => (
            <button type="button" key={row} className={lane === row ? 'is-active' : ''} onClick={() => setLane(row)}>
              {laneLabel(row)} <em>{state.tasks.filter((task) => task.lane === row).length}</em>
            </button>
          ))}
        </div>
        <label className="search-field">
          <Search size={15} />
          <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Filter issues…" />
        </label>
      </div>

      <div className="kanban">
        {COLUMNS.map((column) => {
          const rows = filtered.filter((task) => task.status === column.status);
          return (
            <div
              key={column.status}
              className={`kanban__col kanban__col--${column.status}${dropTarget === column.status ? ' is-drop' : ''}`}
              onDragOver={(event) => { event.preventDefault(); setDropTarget(column.status); }}
              onDragLeave={(event) => {
                if (!event.currentTarget.contains(event.relatedTarget as Node)) setDropTarget(null);
              }}
              onDrop={(event) => {
                event.preventDefault();
                if (dragging) void move(dragging, column.status);
              }}
            >
              <header className="kanban__head">
                <span className="kanban__dot" style={{ background: STATUS_COLOR[column.status] }} />
                <strong>{column.label}</strong>
                <em>{rows.length}</em>
                {column.status === 'running' && <span className="kanban__wip">WIP {String(state.settings.maxConcurrent ?? 8)}</span>}
              </header>
              <div className="kanban__body">
                {rows.map((task) => (
                  <TaskCard
                    key={task.id}
                    task={task}
                    assignee={state.agents.find((agent) => agent.id === task.assigneeId)}
                    onOpen={() => onNavigate('missions', task.id)}
                    onDragStart={() => setDragging(task)}
                    onDragEnd={() => { setDragging(null); setDropTarget(null); }}
                    dragging={dragging?.id === task.id}
                  />
                ))}
                {!rows.length && <div className="kanban__empty">Drop issues here</div>}
              </div>
            </div>
          );
        })}
      </div>

      {selected && (
        <Drawer
          title={<span className="drawer-title">{selected.title}</span>}
          subtitle={<><span className="mono">{selected.id}</span> · {laneLabel(selected.lane)} lane</>}
          onClose={() => onNavigate('missions')}
          width={520}
        >
          <TaskDetail
            task={selected}
            onNavigate={onNavigate}
            onMove={(status) => void move(selected, status)}
            onAssign={async (assigneeId) => {
              await mutate(`/tasks/${selected.id}`, 'PATCH', { assigneeId: assigneeId || null });
              toast('Assignee updated', 'success');
            }}
          />
        </Drawer>
      )}

      {composer && (
        <TaskComposer
          onClose={() => setComposer(false)}
          onSubmit={async (body) => {
            const task = await mutate<Task>('/tasks', 'POST', body);
            setComposer(false);
            toast(`${task.id} created`, 'success');
            onNavigate('missions', task.id);
          }}
        />
      )}

      {importer && (
        <PlanImporter
          missionId={state.mission?.id || ''}
          onClose={() => setImporter(false)}
          onSubmit={async (text, planLane) => {
            const result = await mutate<{ created: number }>(
              `/missions/${state.mission?.id}/decompose`, 'POST', { text, lane: planLane },
            );
            setImporter(false);
            toast(`${result.created} issues imported into ${planLane}`, 'success');
            onNavigate('missions');
          }}
        />
      )}

      {adjusting && state.mission && (
        <MissionAdjuster
          mission={state.mission}
          onClose={() => setAdjusting(false)}
          onSubmit={async (body) => {
            await mutate<Mission>(`/missions/${state.mission?.id}`, 'PATCH', body);
            setAdjusting(false);
            toast('Mission direction updated', 'success');
          }}
        />
      )}
    </div>
  );
}

function TaskCard({
  task,
  assignee,
  onOpen,
  onDragStart,
  onDragEnd,
  dragging,
}: {
  task: Task;
  assignee?: { id: string; name: string; kind: string; accent: string };
  onOpen: () => void;
  onDragStart: () => void;
  onDragEnd: () => void;
  dragging: boolean;
}) {
  return (
    <article
      className={`task-card${dragging ? ' is-dragging' : ''}`}
      draggable
      onDragStart={onDragStart}
      onDragEnd={onDragEnd}
      onClick={onOpen}
      style={{ '--status': STATUS_COLOR[task.status] } as React.CSSProperties}
    >
      <div className="task-card__top">
        <span className="task-card__id">{task.id}</span>
        <span className={`task-card__priority task-card__priority--${task.priority <= 2 ? 'high' : task.priority === 3 ? 'mid' : 'low'}`}>
          P{task.priority}
        </span>
        {task.prUrl && <GitPullRequest size={13} className="task-card__pr" />}
      </div>
      <h4>{task.title}</h4>
      <div className="task-card__tags">
        <span>{laneLabel(task.lane)}</span>
        <span>{task.kind}</span>
        {task.dependsOn.length > 0 && <span><GitBranch size={11} /> {task.dependsOn.length}</span>}
      </div>
      {task.status === 'running' || task.status === 'review' ? (
        <div className="task-card__progress">
          <Progress value={task.progress} tone={task.status === 'review' ? 'violet' : 'green'} thin />
          <span>{Math.round(task.progress)}%</span>
        </div>
      ) : null}
      <footer className="task-card__foot">
        {assignee
          ? <span className="task-card__assignee"><Avatar name={assignee.name} kind={assignee.kind as never} size={20} accent={assignee.accent} /> {assignee.name}</span>
          : <span className="task-card__unassigned"><UserRound size={12} /> unassigned</span>}
        <time>{timeAgo(task.updatedAt)}</time>
      </footer>
    </article>
  );
}

function TaskDetail({
  task,
  onNavigate,
  onMove,
  onAssign,
}: {
  task: Task;
  onNavigate: (route: Route, param?: string) => void;
  onMove: (status: TaskStatus) => void;
  onAssign: (assigneeId: string) => Promise<void>;
}) {
  const { state, mutate, toast } = useStore();
  const assignee = state?.agents.find((agent) => agent.id === task.assigneeId);
  const deps = (state?.tasks || []).filter((row) => task.dependsOn.includes(row.id));
  const dependants = (state?.tasks || []).filter((row) => row.dependsOn.includes(task.id));
  const linkedUnit = state?.leanUnits.find((unit) => unit.taskId === task.id);

  return (
    <div className="detail">
      <div className="detail__status">
        <StatusPill status={task.status} />
        <span className="detail__heartbeat">updated {timeAgo(task.updatedAt)}</span>
      </div>

      <div className="detail__actions">
        {task.status === 'backlog' && <button type="button" className="btn btn--sm" onClick={() => onMove('ready')}>Mark ready</button>}
        {task.status === 'ready' && <button type="button" className="btn btn--sm" onClick={() => onMove('running')}>Start</button>}
        {task.status === 'running' && <button type="button" className="btn btn--sm" onClick={() => onMove('review')}>Send to review</button>}
        {task.status === 'review' && <button type="button" className="btn btn--sm" onClick={() => onMove('done')}>Accept</button>}
        {task.status === 'done' && <button type="button" className="btn btn--sm" onClick={() => onMove('ready')}>Reopen</button>}
        <button type="button" className="btn btn--sm btn--ghost" onClick={() => { void mutate(`/tasks/${task.id}/retry`, 'POST', {}); toast('Task reset to ready', 'info'); }}>
          <Trash2 size={13} /> Reset
        </button>
      </div>

      <p className="detail__description">{task.description}</p>

      <div className="detail__grid">
        <div><span>Lane</span><strong>{laneLabel(task.lane)}</strong></div>
        <div><span>Kind</span><strong>{task.kind}</strong></div>
        <div><span>Priority</span><strong>P{task.priority}</strong></div>
        <div><span>Estimate</span><strong>{task.estimate || '—'}</strong></div>
        <div><span>Issue</span><strong className="mono">{task.issueNumber ? `#${task.issueNumber}` : '—'}</strong></div>
        <div><span>Started</span><strong>{timeAgo(task.startedAt)}</strong></div>
      </div>

      <div className="detail__block">
        <h4>Assignee</h4>
        <div className="assign-row">
          {assignee && <Avatar name={assignee.name} kind={assignee.kind} size={30} accent={assignee.accent} />}
          <select className="select" value={task.assigneeId || ''} onChange={(event) => void onAssign(event.target.value)}>
            <option value="">Unassigned</option>
            {(state?.agents || []).map((agent) => <option key={agent.id} value={agent.id}>{agent.name} · {agent.kind}</option>)}
          </select>
        </div>
      </div>

      <div className="detail__block">
        <h4>Dependencies <em>{deps.length}</em></h4>
        <div className="dep-list">
          {deps.map((dep) => (
            <button type="button" key={dep.id} className="dep-row" onClick={() => onNavigate('missions', dep.id)}>
              <StatusDot status={dep.status} />
              <span className="mono">{dep.id}</span>
              <span>{dep.title}</span>
              <ArrowRight size={12} />
            </button>
          ))}
          {!deps.length && <p className="muted">This issue has no upstream dependency.</p>}
        </div>
      </div>

      {dependants.length > 0 && (
        <div className="detail__block">
          <h4>Unblocks</h4>
          <div className="dep-list">
            {dependants.map((dep) => (
              <button type="button" key={dep.id} className="dep-row" onClick={() => onNavigate('missions', dep.id)}>
                <StatusDot status={dep.status} />
                <span className="mono">{dep.id}</span>
                <span>{dep.title}</span>
              </button>
            ))}
          </div>
        </div>
      )}

      <div className="detail__block">
        <h4>Branch & artifacts</h4>
        {task.branch && <code className="code-line"><GitBranch size={12} /> {task.branch}</code>}
        {task.prUrl && <a className="link-line" href={task.prUrl} target="_blank" rel="noreferrer"><GitPullRequest size={13} /> {task.prUrl}</a>}
        {!task.branch && !task.prUrl && <p className="muted">No branch recorded.</p>}
      </div>

      {linkedUnit && (
        <div className="detail__block">
          <h4>Linked Lean unit</h4>
          <button type="button" className="dep-row" onClick={() => onNavigate('lean', linkedUnit.id)}>
            <StatusDot status={linkedUnit.status} />
            <span className="mono">{linkedUnit.id}</span>
            <span>{linkedUnit.name}</span>
            <ArrowRight size={12} />
          </button>
        </div>
      )}
    </div>
  );
}

function MissionAdjuster({
  mission,
  onClose,
  onSubmit,
}: {
  mission: Mission;
  onClose: () => void;
  onSubmit: (body: Record<string, unknown>) => Promise<void>;
}) {
  const [title, setTitle] = useState(mission.title);
  const [objective, setObjective] = useState(mission.objective);
  const [brief, setBrief] = useState(mission.brief);
  const [status, setStatus] = useState(mission.status);
  const [target, setTarget] = useState(mission.target || '');
  const [busy, setBusy] = useState(false);
  return (
    <Modal
      title="Adjust mission direction"
      subtitle="Update the objective and brief. Existing issues keep their dependencies; import a new plan to add work."
      onClose={onClose}
      width={720}
    >
      <form
        className="form"
        onSubmit={async (event) => {
          event.preventDefault();
          setBusy(true);
          try {
            await onSubmit({ title, objective, brief, status, target });
          } finally {
            setBusy(false);
          }
        }}
      >
        <label>
          <span>Mission title</span>
          <input value={title} onChange={(event) => setTitle(event.target.value)} />
        </label>
        <label>
          <span>Objective</span>
          <textarea value={objective} onChange={(event) => setObjective(event.target.value)} rows={4} />
        </label>
        <label>
          <span>Brief</span>
          <textarea value={brief} onChange={(event) => setBrief(event.target.value)} rows={4} />
        </label>
        <div className="form__row">
          <label>
            <span>Status</span>
            <select value={status} onChange={(event) => setStatus(event.target.value)}>
              <option value="active">active</option>
              <option value="paused">paused</option>
              <option value="complete">complete</option>
            </select>
          </label>
          <label>
            <span>Target</span>
            <input value={target} onChange={(event) => setTarget(event.target.value)} placeholder="12 agents · 62 issues · 100% backtranslated" />
          </label>
        </div>
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn--primary" disabled={busy || !title.trim()}>
            <SlidersHorizontal size={15} /> {busy ? 'Saving…' : 'Save direction'}
          </button>
        </footer>
      </form>
    </Modal>
  );
}

function TaskComposer({
  onClose,
  onSubmit,
}: {
  onClose: () => void;
  onSubmit: (body: Record<string, unknown>) => Promise<void>;
}) {
  const { state, toast } = useStore();
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [lane, setLane] = useState('lean');
  const [kind, setKind] = useState('build');
  const [priority, setPriority] = useState(3);
  const [dependsOn, setDependsOn] = useState<string[]>([]);
  const [busy, setBusy] = useState(false);
  const [depQuery, setDepQuery] = useState('');

  const lanes = useMemo(() => [...new Set((state?.tasks || []).map((task) => task.lane))], [state]);
  const candidates = (state?.tasks || [])
    .filter((task) => task.status !== 'done')
    .filter((task) => `${task.id} ${task.title}`.toLowerCase().includes(depQuery.toLowerCase()))
    .slice(0, 40);

  const submit = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!title.trim()) return;
    setBusy(true);
    try {
      await onSubmit({ title, description, lane, kind, priority, dependsOn });
    } catch {
      toast('Could not create task', 'error');
    } finally {
      setBusy(false);
    }
  };

  return (
    <Modal title="New issue" subtitle="Every issue enters the board before any agent may work on it." onClose={onClose} width={640}>
      <form className="form" onSubmit={submit}>
        <label>
          <span>Title</span>
          <input value={title} onChange={(event) => setTitle(event.target.value)} placeholder="Harden the fidelity gate for side conditions" autoFocus />
        </label>
        <label>
          <span>Description</span>
          <textarea value={description} onChange={(event) => setDescription(event.target.value)} rows={3} placeholder="Acceptance criterion and evidence expected…" />
        </label>
        <div className="form__row form__row--3">
          <label>
            <span>Lane</span>
            <input value={lane} onChange={(event) => setLane(event.target.value)} list="lane-options" />
            <datalist id="lane-options">{lanes.map((row) => <option key={row} value={row} />)}</datalist>
          </label>
          <label>
            <span>Kind</span>
            <select value={kind} onChange={(event) => setKind(event.target.value)}>
              {['build', 'research', 'review', 'lean', 'fix', 'docs', 'design'].map((row) => <option key={row} value={row}>{row}</option>)}
            </select>
          </label>
          <label>
            <span>Priority</span>
            <select value={priority} onChange={(event) => setPriority(Number(event.target.value))}>
              <option value={1}>P1 — critical</option>
              <option value={2}>P2 — high</option>
              <option value={3}>P3 — normal</option>
              <option value={4}>P4 — low</option>
              <option value={5}>P5 — someday</option>
            </select>
          </label>
        </div>
        <div className="form__deps">
          <div className="form__deps-head">
            <span>Dependencies <em>{dependsOn.length}</em></span>
            <label className="search-field search-field--sm">
              <Search size={13} />
              <input value={depQuery} onChange={(event) => setDepQuery(event.target.value)} placeholder="Find issue…" />
            </label>
          </div>
          <div className="dep-picker">
            {candidates.map((task) => (
              <label key={task.id} className={`dep-pick${dependsOn.includes(task.id) ? ' is-checked' : ''}`}>
                <input
                  type="checkbox"
                  checked={dependsOn.includes(task.id)}
                  onChange={(event) => setDependsOn((rows) => event.target.checked ? [...rows, task.id] : rows.filter((row) => row !== task.id))}
                />
                <span className="mono">{task.id}</span>
                <span>{task.title}</span>
                <StatusDot status={task.status} />
              </label>
            ))}
            {!candidates.length && <p className="muted">No matching open issues.</p>}
          </div>
        </div>
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn--primary" disabled={busy || !title.trim()}>
            <Plus size={15} /> {busy ? 'Creating…' : 'Create issue'}
          </button>
        </footer>
      </form>
    </Modal>
  );
}

function PlanImporter({
  missionId,
  onClose,
  onSubmit,
}: {
  missionId: string;
  onClose: () => void;
  onSubmit: (text: string, lane: string) => Promise<void>;
}) {
  const [text, setText] = useState('');
  const [lane, setLane] = useState('plan');
  const [busy, setBusy] = useState(false);
  const lines = text.split(/\r?\n/).filter((line) => /^\s*(?:[-*+]|\d+[.)]|#{1,4}\s)/.test(line)).length;
  return (
    <Modal
      title="Import a plan"
      subtitle="Markdown headings become milestones; bullets become parallel issues under the current milestone."
      onClose={onClose}
      width={680}
    >
      <form
        className="form"
        onSubmit={async (event) => {
          event.preventDefault();
          if (!text.trim()) return;
          setBusy(true);
          try { await onSubmit(text, lane); } finally { setBusy(false); }
        }}
      >
        <label>
          <span>Plan text (Markdown)</span>
          <textarea
            value={text}
            onChange={(event) => setText(event.target.value)}
            rows={12}
            autoFocus
            placeholder={`# Ingest
- Parse Qoder sessions
- Parse Codex rollouts

# Fidelity
- Run the kernel on every unit
- Backtranslate every unit independently`}
          />
        </label>
        <div className="form__row">
          <label>
            <span>Lane for imported issues</span>
            <input value={lane} onChange={(event) => setLane(event.target.value)} />
          </label>
          <label>
            <span>Recognised items</span>
            <input value={String(lines)} readOnly />
          </label>
        </div>
        {!missionId && <p className="form-note">No active mission is loaded.</p>}
        <p className="form-note">
          Each section milestone depends on the previous section's issues. Bullets inside a section run in parallel,
          so a 100-item plan becomes a real dependency graph rather than a numbered list.
        </p>
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn--primary" disabled={busy || !text.trim() || !missionId}>
            <FileUp size={15} /> {busy ? 'Importing…' : 'Import issues'}
          </button>
        </footer>
      </form>
    </Modal>
  );
}
