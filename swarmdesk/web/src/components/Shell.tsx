import {
  Activity,
  Command,
  FlaskConical,
  LayoutDashboard,
  Menu,
  Network,
  Pause,
  Play,
  PlugZap,
  Radio,
  RefreshCw,
  Search,
  ShieldCheck,
  Sparkles,
  SquareKanban,
  Users,
  Waypoints,
} from 'lucide-react';
import { useEffect, useState, type ReactNode } from 'react';
import { timeAgo, fmtNum } from '../lib/format';
import { ROUTE_META, type Route } from '../lib/routes';
import { useStore } from '../state/store';
import { StatusDot } from './ui';

const NAV: { route: Route; label: string; icon: ReactNode }[] = [
  { route: 'overview', label: 'Overview', icon: <LayoutDashboard size={17} /> },
  { route: 'agents', label: 'Agents', icon: <Users size={17} /> },
  { route: 'missions', label: 'Missions', icon: <SquareKanban size={17} /> },
  { route: 'graph', label: 'Graph', icon: <Network size={17} /> },
  { route: 'lean', label: 'Lean workbench', icon: <FlaskConical size={17} /> },
  { route: 'reviews', label: 'Reviews', icon: <ShieldCheck size={17} /> },
  { route: 'activity', label: 'Activity', icon: <Activity size={17} /> },
  { route: 'connect', label: 'Connect', icon: <PlugZap size={17} /> },
];

export function Shell({
  route,
  children,
  onNavigate,
  onPalette,
}: {
  route: Route;
  children: ReactNode;
  onNavigate: (route: Route, param?: string) => void;
  onPalette: () => void;
}) {
  const { state, connected, lastUpdated, refresh, mutate, toast } = useStore();
  const [menuOpen, setMenuOpen] = useState(false);
  const [refreshing, setRefreshing] = useState(false);

  useEffect(() => { setMenuOpen(false); }, [route]);

  if (!state) {
    return (
      <div className="boot">
        <div className="boot__mark">
          <span /><span /><span />
        </div>
        <p>Opening the control plane…</p>
      </div>
    );
  }

  const done = state.tasks.filter((task) => task.status === 'done').length;
  const total = state.tasks.length || 1;
  const counts: Partial<Record<Route, number>> = {
    agents: state.agents.filter((agent) => agent.status !== 'offline').length,
    missions: state.tasks.filter((task) => task.status === 'running').length,
    lean: state.leanUnits.filter((unit) => ['mismatch', 'failing', 'pending'].includes(unit.status)).length,
    reviews: state.reviews.filter((review) => review.verdict === 'pending').length,
  };
  const demoPaused = Boolean(state.demo?.paused);
  const meta = ROUTE_META[route];

  const manualRefresh = async () => {
    setRefreshing(true);
    await refresh(true);
    window.setTimeout(() => setRefreshing(false), 500);
  };

  const toggleDemo = async () => {
    await mutate('/demo/pause', 'POST', { paused: !demoPaused });
    toast(demoPaused ? 'Demo clock resumed' : 'Demo clock paused', 'info');
  };

  return (
    <div className={`shell${menuOpen ? ' shell--menu' : ''}`}>
      <aside className="sidebar">
        <button type="button" className="brand" onClick={() => onNavigate('overview')}>
          <span className="brand__mark" aria-hidden>
            <svg viewBox="0 0 40 40" width="34" height="34">
              <defs>
                <linearGradient id="brandGrad" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0%" stopColor="#6ea8ff" />
                  <stop offset="100%" stopColor="#b18cff" />
                </linearGradient>
              </defs>
              <path d="M20 4 33 11v18L20 36 7 29V11Z" fill="none" stroke="url(#brandGrad)" strokeWidth="1.4" opacity=".7" />
              <circle cx="20" cy="14" r="3" fill="url(#brandGrad)" />
              <circle cx="13" cy="25" r="2.4" fill="#39d98a" />
              <circle cx="27" cy="25" r="2.4" fill="#ffc861" />
              <path d="M20 17v5M18 21l-3.5 2.5M22 21l3.5 2.5" stroke="url(#brandGrad)" strokeWidth="1.2" />
            </svg>
          </span>
          <span className="brand__text">
            <strong>SwarmDesk</strong>
            <em>agent control plane</em>
          </span>
        </button>

        <div className="mission-chip">
          <div className="mission-chip__eyebrow">
            <span className="live-dot" />
            mission active
          </div>
          <h3>{state.mission?.title || 'No active mission'}</h3>
          <div className="mission-chip__bar">
            <span style={{ width: `${(done / total) * 100}%` }} />
          </div>
          <div className="mission-chip__meta">
            <span>{done}/{total} issues</span>
            <span>{state.agents.length} agents</span>
          </div>
        </div>

        <nav className="nav">
          {NAV.map((item) => (
            <button
              key={item.route}
              type="button"
              className={`nav__item${route === item.route ? ' is-active' : ''}`}
              onClick={() => onNavigate(item.route)}
            >
              <span className="nav__icon">{item.icon}</span>
              <span>{item.label}</span>
              {counts[item.route] ? (
                <em className={`nav__count${item.route === 'lean' || item.route === 'reviews' ? ' nav__count--warn' : ''}`}>
                  {counts[item.route]}
                </em>
              ) : null}
            </button>
          ))}
        </nav>

        <div className="sidebar__foot">
          <button type="button" className="clock" onClick={() => void toggleDemo()}>
            <span className={`clock__icon${demoPaused ? '' : ' is-live'}`}>
              {demoPaused ? <Play size={13} /> : <Pause size={13} />}
            </span>
            <span>
              <strong>{demoPaused ? 'Demo clock paused' : 'Demo clock live'}</strong>
              <small>{demoPaused ? 'agents frozen' : 'simulated agents ticking'}</small>
            </span>
          </button>
          <div className="runtime">
            <span><StatusDot status={connected ? 'working' : 'blocked'} /> {connected ? 'live channel' : 'reconnecting'}</span>
            <span>{state.server.lean}</span>
          </div>
        </div>
      </aside>

      {menuOpen && <button type="button" className="sidebar-scrim" aria-label="Close menu" onClick={() => setMenuOpen(false)} />}

      <main className="main">
        <header className="topbar">
          <button type="button" className="icon-btn menu-btn" onClick={() => setMenuOpen((open) => !open)} aria-label="Menu">
            <Menu size={19} />
          </button>
          <div className="topbar__title">
            <h1>{meta.title}</h1>
            <p>{meta.subtitle}</p>
          </div>
          <div className="topbar__right">
            <button type="button" className="search-trigger" onClick={onPalette}>
              <Search size={15} />
              <span>Search agents, tasks, units…</span>
              <kbd><Command size={11} />K</kbd>
            </button>
            <span className="heartbeat" title={`Last sync ${lastUpdated ? new Date(lastUpdated).toLocaleTimeString() : '—'}`}>
              <Radio size={14} className={connected ? 'heartbeat__icon is-live' : 'heartbeat__icon'} />
              <span>{connected ? 'live' : 'offline'}</span>
            </span>
            <button type="button" className="icon-btn" onClick={() => void manualRefresh()} aria-label="Refresh" title="Refresh">
              <RefreshCw size={17} className={refreshing ? 'spin' : ''} />
            </button>
            <button type="button" className="avatar-btn" onClick={() => onNavigate('agents')} title="Orchestrator">
              <span className="avatar avatar--sm" style={{ '--avatar': '#39d98a' } as React.CSSProperties}>CA</span>
              <span className="avatar-btn__text">
                <strong>Atlas</strong>
                <small>orchestrator</small>
              </span>
            </button>
          </div>
        </header>

        <div className="content">{children}</div>
      </main>

      <div className="statusbar">
        <span><StatusDot status={connected ? 'working' : 'blocked'} /> {connected ? 'WebSocket live' : 'polling fallback'}</span>
        <span><Waypoints size={12} /> {state.tasks.filter((task) => task.status === 'running').length} in flight</span>
        <span><Sparkles size={12} /> {fmtNum(state.agents.reduce((sum, agent) => sum + agent.tokensIn + agent.tokensOut, 0))} tokens</span>
        <span className="statusbar__right">{lastUpdated ? `synced ${timeAgo(new Date(lastUpdated).toISOString())}` : 'waiting for sync'}</span>
      </div>
    </div>
  );
}
