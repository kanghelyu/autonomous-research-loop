import {
  Activity,
  Bot,
  FlaskConical,
  Network,
  Play,
  ScanLine,
  Search,
  ShieldCheck,
  Sparkles,
  SquareKanban,
  Users,
  PlugZap,
  LayoutDashboard,
} from 'lucide-react';
import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react';
import { useStore } from '../state/store';
import type { Route } from '../lib/routes';

interface Item {
  id: string;
  label: string;
  hint: string;
  group: 'Navigate' | 'Agents' | 'Tasks' | 'Lean units' | 'Actions';
  icon: ReactNode;
  run: () => void;
}

export function CommandPalette({
  open,
  onClose,
  onNavigate,
}: {
  open: boolean;
  onClose: () => void;
  onNavigate: (route: Route, param?: string) => void;
}) {
  const { state, mutate, toast } = useStore();
  const [query, setQuery] = useState('');
  const [active, setActive] = useState(0);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (open) {
      setQuery('');
      setActive(0);
      window.setTimeout(() => inputRef.current?.focus(), 20);
    }
  }, [open]);

  useEffect(() => {
    if (!open) return;
    const handler = (event: KeyboardEvent) => { if (event.key === 'Escape') onClose(); };
    document.addEventListener('keydown', handler);
    return () => document.removeEventListener('keydown', handler);
  }, [open, onClose]);

  const items = useMemo<Item[]>(() => {
    const nav: Item[] = [
      { id: 'nav-overview', label: 'Mission control', hint: 'Overview', group: 'Navigate', icon: <LayoutDashboard size={15} />, run: () => onNavigate('overview') },
      { id: 'nav-agents', label: 'Agent mesh', hint: 'Roster and sessions', group: 'Navigate', icon: <Users size={15} />, run: () => onNavigate('agents') },
      { id: 'nav-missions', label: 'Mission board', hint: 'Kanban', group: 'Navigate', icon: <SquareKanban size={15} />, run: () => onNavigate('missions') },
      { id: 'nav-graph', label: 'Live graph', hint: 'Dynamic topology', group: 'Navigate', icon: <Network size={15} />, run: () => onNavigate('graph') },
      { id: 'nav-lean', label: 'Lean workbench', hint: 'Formal ↔ NL', group: 'Navigate', icon: <FlaskConical size={15} />, run: () => onNavigate('lean') },
      { id: 'nav-reviews', label: 'Review gate', hint: 'Verdicts', group: 'Navigate', icon: <ShieldCheck size={15} />, run: () => onNavigate('reviews') },
      { id: 'nav-activity', label: 'Activity', hint: 'Event stream', group: 'Navigate', icon: <Activity size={15} />, run: () => onNavigate('activity') },
      { id: 'nav-connect', label: 'Connect runtimes', hint: 'MCP, sessions, apps', group: 'Navigate', icon: <PlugZap size={15} />, run: () => onNavigate('connect') },
    ];
    const actions: Item[] = [
      {
        id: 'act-sweep', label: 'Run Lean sweep', hint: 'Check every unchecked unit with the kernel',
        group: 'Actions', icon: <Sparkles size={15} />,
        run: () => { void mutate('/lean/check-all', 'POST', { onlyStale: true }).then((result) => toast(`Checked ${(result as { checked: number }).checked} unit(s)`, 'success')); },
      },
      {
        id: 'act-scan', label: 'Scan local agent sessions', hint: 'Qoder, Codex and DSH stores',
        group: 'Actions', icon: <ScanLine size={15} />,
        run: () => { void mutate('/sessions/scan', 'POST', {}).then((result) => toast(`Imported ${(result as { inserted: number }).inserted} session(s)`, 'success')); },
      },
      {
        id: 'act-demo', label: state?.demo?.paused ? 'Resume demo clock' : 'Pause demo clock',
        hint: 'Simulated agents only; Lean is never simulated',
        group: 'Actions', icon: <Play size={15} />,
        run: () => { void mutate('/demo/pause', 'POST', { paused: !state?.demo?.paused }).then(() => toast('Demo clock toggled', 'info')); },
      },
      {
        id: 'act-task', label: 'New task', hint: 'Open the task composer',
        group: 'Actions', icon: <SquareKanban size={15} />,
        run: () => { onNavigate('missions'); window.setTimeout(() => window.dispatchEvent(new CustomEvent('swarmdesk:new-task')), 120); },
      },
      {
        id: 'act-agent', label: 'Register an agent', hint: 'Bind a Codex / DSH / Qoder runtime',
        group: 'Actions', icon: <Bot size={15} />,
        run: () => { onNavigate('agents'); window.setTimeout(() => window.dispatchEvent(new CustomEvent('swarmdesk:new-agent')), 120); },
      },
    ];
    const agents: Item[] = (state?.agents || []).map((agent) => ({
      id: `agent-${agent.id}`,
      label: agent.name,
      hint: `${agent.kind} · ${agent.status} · ${agent.role}`,
      group: 'Agents',
      icon: <Bot size={15} />,
      run: () => onNavigate('agents', agent.id),
    }));
    const tasks: Item[] = (state?.tasks || []).map((task) => ({
      id: `task-${task.id}`,
      label: task.title,
      hint: `${task.id} · ${task.lane} · ${task.status}`,
      group: 'Tasks',
      icon: <SquareKanban size={15} />,
      run: () => onNavigate('missions', task.id),
    }));
    const units: Item[] = (state?.leanUnits || []).map((unit) => ({
      id: `unit-${unit.id}`,
      label: unit.name,
      hint: `${unit.id} · ${unit.status} · fidelity ${unit.fidelity == null ? '—' : Math.round(unit.fidelity * 100) + '%'}`,
      group: 'Lean units',
      icon: <FlaskConical size={15} />,
      run: () => onNavigate('lean', unit.id),
    }));
    return [...nav, ...actions, ...agents, ...tasks, ...units];
  }, [state, onNavigate, mutate, toast]);

  const filtered = useMemo(() => {
    const text = query.trim().toLowerCase();
    if (!text) return items.filter((item) => item.group === 'Navigate' || item.group === 'Actions');
    return items
      .map((item) => {
        const haystack = `${item.label} ${item.hint} ${item.group}`.toLowerCase();
        const index = haystack.indexOf(text);
        return { item, score: index < 0 ? Infinity : index + (item.label.toLowerCase().startsWith(text) ? -20 : 0) };
      })
      .filter((row) => Number.isFinite(row.score))
      .sort((a, b) => a.score - b.score)
      .slice(0, 24)
      .map((row) => row.item);
  }, [items, query]);

  useEffect(() => {
    setActive(0);
  }, [query]);

  if (!open) return null;

  const grouped = filtered.reduce<Record<string, Item[]>>((acc, item) => {
    (acc[item.group] ||= []).push(item);
    return acc;
  }, {});
  const ordered = Object.values(grouped).flat();

  const choose = (item: Item | undefined) => {
    if (!item) return;
    item.run();
    onClose();
  };

  const onKeyDown = (event: React.KeyboardEvent) => {
    if (event.key === 'ArrowDown') {
      event.preventDefault();
      setActive((index) => Math.min(ordered.length - 1, index + 1));
    } else if (event.key === 'ArrowUp') {
      event.preventDefault();
      setActive((index) => Math.max(0, index - 1));
    } else if (event.key === 'Enter') {
      event.preventDefault();
      choose(ordered[active]);
    }
  };

  let index = -1;

  return (
    <div className="palette-overlay" onMouseDown={(event) => { if (event.target === event.currentTarget) onClose(); }}>
      <div className="palette" role="dialog" aria-label="Command palette">
        <div className="palette__input">
          <Search size={18} />
          <input
            ref={inputRef}
            value={query}
            placeholder="Jump to an agent, task or unit, or run an action…"
            onChange={(event) => setQuery(event.target.value)}
            onKeyDown={onKeyDown}
          />
          <kbd>esc</kbd>
        </div>
        <div className="palette__results">
          {filtered.length === 0 && <div className="palette__empty">No matches for “{query}”.</div>}
          {Object.entries(grouped).map(([group, rows]) => (
            <div className="palette__group" key={group}>
              <div className="palette__group-label">{group}</div>
              {rows.map((item) => {
                index += 1;
                const isActive = index === active;
                return (
                  <button
                    type="button"
                    key={item.id}
                    className={`palette__item${isActive ? ' is-active' : ''}`}
                    onMouseEnter={() => setActive(ordered.indexOf(item))}
                    onClick={() => choose(item)}
                  >
                    <span className="palette__icon">{item.icon}</span>
                    <span className="palette__label">{item.label}</span>
                    <span className="palette__hint">{item.hint}</span>
                  </button>
                );
              })}
            </div>
          ))}
        </div>
        <footer className="palette__foot">
          <span><kbd>↑</kbd><kbd>↓</kbd> navigate</span>
          <span><kbd>↵</kbd> open</span>
          <span>{items.length} indexed entries</span>
        </footer>
      </div>
    </div>
  );
}
