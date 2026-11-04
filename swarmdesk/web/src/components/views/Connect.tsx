import {
  CheckCircle2,
  ChevronRight,
  Cpu,
  ExternalLink,
  FileJson2,
  FlaskConical,
  Import,
  Laptop,
  Loader2,
  Play,
  PlugZap,
  RefreshCw,
  ScanLine,
  Settings2,
  ShieldAlert,
  Terminal,
  Wifi,
  WifiOff,
} from 'lucide-react';
import { useEffect, useMemo, useRef, useState } from 'react';
import { api } from '../../lib/api';
import { fmtNum, timeAgo } from '../../lib/format';
import { useStore } from '../../state/store';
import type { IntegrationInfo } from '../../types';
import type { Route } from '../../lib/routes';
import {
  Avatar,
  CopyButton,
  Empty,
  Modal,
  Panel,
  Segmented,
  StatusPill,
  Toggle,
} from '../ui';

type Tab = 'qoder' | 'trae' | 'workbuddy' | 'dsh' | 'codex' | 'cli';

export function Connect({ onNavigate }: { onNavigate: (route: Route, param?: string) => void }) {
  const { state, mutate, toast } = useStore();
  const [info, setInfo] = useState<IntegrationInfo | null>(null);
  const [loading, setLoading] = useState(true);
  const [tab, setTab] = useState<Tab>('qoder');
  const [source, setSource] = useState('all');
  const [launchPreset, setLaunchPreset] = useState<string | null>(null);
  const [resetting, setResetting] = useState(false);
  const [scanning, setScanning] = useState(false);
  const [saving, setSaving] = useState(false);

  const loadInfo = async () => {
    try {
      const next = await api.get<IntegrationInfo>('/integrations');
      setInfo(next);
    } catch (error) {
      toast(error instanceof Error ? error.message : 'Could not load integrations', 'error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => { void loadInfo(); }, []);

  const [settings, setSettings] = useState<Record<string, unknown>>({});
  const settingsInit = useRef(false);
  useEffect(() => {
    if (state && !settingsInit.current) {
      setSettings(state.settings);
      settingsInit.current = true;
    }
  }, [state]);

  const sessions = useMemo(() => (state?.sessions || []).filter((row) => source === 'all' || row.source === source).slice(0, 40), [state?.sessions, source]);
  const sessionCounts = useMemo(() => {
    const map: Record<string, number> = {};
    for (const row of state?.sessions || []) map[row.source] = (map[row.source] || 0) + 1;
    return map;
  }, [state?.sessions]);

  if (!state) return null;

  const scan = async () => {
    setScanning(true);
    try {
      const result = await mutate<{ inserted: number; updated: number; errors: number; sources: Record<string, { found: number; errors: number }> }>('/sessions/scan', 'POST', {});
      await loadInfo();
      toast(`Scan complete: ${result.inserted} new, ${result.updated} updated, ${result.errors} errors`, result.errors ? 'warn' : 'success');
    } finally {
      setScanning(false);
    }
  };

  const importSession = async (id: string) => {
    const result = await mutate<{ agent: { id: string; name: string } }>(`/sessions/${id}/import`, 'POST', {});
    toast(`${result.agent.name} imported onto the board`, 'success');
    onNavigate('agents', result.agent.id);
  };

  const saveSettings = async () => {
    setSaving(true);
    try {
      await mutate('/settings', 'PATCH', {
        demoMode: settings.demoMode,
        autoReview: settings.autoReview,
        tickMs: Number(settings.tickMs),
        fidelityThreshold: Number(settings.fidelityThreshold),
        maxConcurrent: Number(settings.maxConcurrent),
        leanBin: String(settings.leanBin || 'lean'),
        leanMode: String(settings.leanMode || 'file'),
        leanRoot: String(settings.leanRoot || ''),
      });
      toast('Settings saved', 'success');
      await loadInfo();
    } finally {
      setSaving(false);
    }
  };

  const launch = async () => {
    if (!launchPreset) return;
    const result = await mutate<{ agent: { id: string; name: string }; launch: { pid: number; command: string } }>('/integrations/launch', 'POST', { preset: launchPreset });
    setLaunchPreset(null);
    toast(`${result.agent.name} launched (pid ${result.launch.pid})`, 'success');
    await loadInfo();
  };

  const resetDemo = async () => {
    await mutate('/demo/reset', 'POST', { confirm: 'reset' });
    setResetting(false);
    toast('Demo data reseeded', 'warn');
  };

  const preset = info?.apps.find((app) => app.id === launchPreset);

  return (
    <div className="view view--connect">
      <div className="connect-hero">
        <div className="connect-hero__mark"><PlugZap size={24} /></div>
        <div>
          <span className="eyebrow">control plane</span>
          <h2>One board. Every runtime.</h2>
          <p>
            Point Qoder, Trae, WorkBuddy, DSH, Codex or any MCP client at this server. Agents claim issues under lease,
            report evidence, and submit independent backtranslations. No agent’s window is authoritative.
          </p>
        </div>
        <div className="connect-hero__endpoints">
          <div><span>REST</span><code>{info?.snippets.url || 'http://127.0.0.1:4317'}</code><CopyButton text={info?.snippets.url || 'http://127.0.0.1:4317'} label="" /></div>
          <div><span>MCP</span><code>{info?.snippets.mcpPath || 'server/src/mcp-server.mjs'}</code><CopyButton text={info?.snippets.mcpPath || ''} label="" /></div>
          <div><span>CLI</span><code>{info?.snippets.cliPath || 'server/cli/agentctl.mjs'}</code><CopyButton text={info?.snippets.cliPath || ''} label="" /></div>
        </div>
      </div>

      <div className="grid grid--3">
        {(info?.apps || []).map((app) => (
          <article key={app.id} className={`app-card${app.available ? '' : ' is-missing'}`}>
            <header>
              <span className={`app-card__mark app-card__mark--${app.kind}`}>
                {app.kind === 'qoder' ? <Laptop size={20} /> : app.kind === 'dsh' ? <Cpu size={20} /> : <Terminal size={20} />}
              </span>
              <div>
                <strong>{app.label}</strong>
                <small>{app.transport}</small>
              </div>
              <span className={`pill ${app.available ? 'pill--green' : 'pill--red'}`}>
                {app.available ? <><CheckCircle2 size={12} /> detected</> : <><WifiOff size={12} /> not found</>}
              </span>
            </header>
            <code className="app-card__path">{app.path || 'no local binary'}</code>
            <p>{app.note}</p>
            <footer>
              <button
                type="button"
                className="btn btn--sm"
                disabled={!app.available}
                onClick={() => setLaunchPreset(app.id)}
              >
                <Play size={13} /> Launch app
              </button>
              <button type="button" className="link-btn" onClick={() => setSource(app.id)}>
                Sessions <ChevronRight size={12} />
              </button>
            </footer>
          </article>
        ))}
        {loading && <Panel><div className="loading-row"><Loader2 size={16} className="spin" /> probing local runtimes…</div></Panel>}
      </div>

      <div className="grid grid--2-1">
        <Panel
          title="Attach the MCP server"
          hint="Qoder, Trae, WorkBuddy, DSH, Codex and any MCP client share one tool surface"
          action={<span className="pill pill--muted"><ShieldAlert size={12} /> local only</span>}
        >
          <div className="code-tabs">
            {([
              ['qoder', 'Qoder'],
              ['trae', 'Trae'],
              ['workbuddy', 'WorkBuddy'],
              ['dsh', 'DSH'],
              ['codex', 'Codex'],
              ['cli', 'CLI'],
            ] as [Tab, string][]).map(([value, label]) => (
              <button type="button" key={value} className={tab === value ? 'is-active' : ''} onClick={() => setTab(value)}>
                <FileJson2 size={13} /> {label}
              </button>
            ))}
            <CopyButton
              text={
                tab === 'qoder' ? info?.snippets.qoderJson || ''
                  : tab === 'trae' ? info?.snippets.traeJson || ''
                    : tab === 'workbuddy' ? info?.snippets.workbuddyJson || ''
                      : tab === 'dsh' ? info?.snippets.dshYaml || ''
                        : tab === 'codex' ? info?.snippets.codexToml || ''
                          : info?.snippets.cli || ''
              }
            />
          </div>
          <pre className="code-snippet">
            {tab === 'qoder' && (info?.snippets.qoderJson || 'loading…')}
            {tab === 'trae' && (info?.snippets.traeJson || 'loading…')}
            {tab === 'workbuddy' && (info?.snippets.workbuddyJson || 'loading…')}
            {tab === 'dsh' && (info?.snippets.dshYaml || 'loading…')}
            {tab === 'codex' && (info?.snippets.codexToml || 'loading…')}
            {tab === 'cli' && (info?.snippets.cli || 'loading…')}
          </pre>
          <div className="connect-note">
            <Wifi size={14} />
            <p>
              Set <code>SWARMDESK_AGENT_ID</code> in the MCP server environment after registering an agent.
              Mutating tools then act as that agent; no prompt needs to repeat its id.
            </p>
          </div>
        </Panel>

        <Panel title="Control plane" hint="Demo clock and gate policy">
          <div className="settings-form">
            <Toggle
              label="Demo clock"
              hint="Simulates only demo agents; Lean is never simulated."
              checked={Boolean(settings.demoMode)}
              onChange={(value) => setSettings((rows) => ({ ...rows, demoMode: value }))}
            />
            <Toggle
              label="Auto-review"
              hint="Completed demo work enters the review queue instead of closing."
              checked={Boolean(settings.autoReview)}
              onChange={(value) => setSettings((rows) => ({ ...rows, autoReview: value }))}
            />
            <div className="form__row">
              <label>
                <span>Tick (ms)</span>
                <input type="number" min={500} step={100} value={String(settings.tickMs ?? 2400)} onChange={(event) => setSettings((rows) => ({ ...rows, tickMs: event.target.value }))} />
              </label>
              <label>
                <span>Max concurrent</span>
                <input type="number" min={1} max={64} value={String(settings.maxConcurrent ?? 8)} onChange={(event) => setSettings((rows) => ({ ...rows, maxConcurrent: event.target.value }))} />
              </label>
            </div>
            <label>
              <span>Fidelity gate</span>
              <input
                type="number" min={0} max={1} step={0.01}
                value={String(settings.fidelityThreshold ?? 0.9)}
                onChange={(event) => setSettings((rows) => ({ ...rows, fidelityThreshold: event.target.value }))}
              />
            </label>
            <div className="form__row">
              <label>
                <span>Lean mode</span>
                <select value={String(settings.leanMode ?? 'file')} onChange={(event) => setSettings((rows) => ({ ...rows, leanMode: event.target.value }))}>
                  <option value="file">lean &lt;file&gt;</option>
                  <option value="lake">lake env lean</option>
                </select>
              </label>
              <label>
                <span>Lean binary</span>
                <input value={String(settings.leanBin ?? 'lean')} onChange={(event) => setSettings((rows) => ({ ...rows, leanBin: event.target.value }))} />
              </label>
            </div>
            <label>
              <span>Lake root {settings.leanMode === 'lake' ? '' : '(used in lake mode)'}</span>
              <input
                value={String(settings.leanRoot ?? '')}
                placeholder="/path/to/mathlib4"
                disabled={settings.leanMode !== 'lake'}
                onChange={(event) => setSettings((rows) => ({ ...rows, leanRoot: event.target.value }))}
              />
            </label>
            <button type="button" className="btn btn--primary" onClick={() => void saveSettings()} disabled={saving}>
              <Settings2 size={14} /> {saving ? 'Saving…' : 'Save settings'}
            </button>
            <div className="settings-status">
              <span><FlaskConical size={13} /> {info?.lean.ok ? info.lean.version : info?.lean.error || 'Lean unavailable'}</span>
              <span><RefreshCw size={13} /> auto-sync via WebSocket</span>
            </div>
          </div>
        </Panel>
      </div>

      <Panel
        title="Observed sessions"
        hint="Read directly from local Qoder, Codex and DSH stores — import to make one a board agent"
        action={
          <div className="panel-actions">
            <button type="button" className="btn btn--sm" onClick={() => void scan()} disabled={scanning}>
              {scanning ? <Loader2 size={13} className="spin" /> : <ScanLine size={13} />} {scanning ? 'Scanning…' : 'Scan now'}
            </button>
            <span className="muted small">{state.sessions.length} observed</span>
          </div>
        }
        flush
      >
        <div className="session-toolbar">
          <Segmented
            value={source}
            options={[
              { value: 'all', label: 'All', count: state.sessions.length },
              { value: 'qoder', label: 'Qoder', count: sessionCounts.qoder || 0 },
              { value: 'codex', label: 'Codex', count: sessionCounts.codex || 0 },
              { value: 'dsh', label: 'DSH', count: sessionCounts.dsh || 0 },
            ]}
            onChange={setSource}
          />
        </div>
        <div className="session-table">
          <div className="session-table__head">
            <span>Source</span><span>Session</span><span>Model</span><span>Usage</span><span>Last activity</span><span>Status</span><span />
          </div>
          {sessions.map((row) => {
            const agent = state.agents.find((item) => item.id === row.importedAgentId);
            return (
              <div key={row.id} className="session-table__row">
                <span className={`source-badge source-badge--${row.source}`}>{row.source}</span>
                <span className="session-table__title">
                  <strong>{row.title}</strong>
                  <small>{row.cwd || row.path}</small>
                </span>
                <span className="mono">{row.model}</span>
                <span>{row.tokens ? `${fmtNum(row.tokens)} tok` : `${row.turns} turns`}</span>
                <span>{timeAgo(row.lastActivity)}</span>
                <span><StatusPill status={row.status === 'active' ? 'running' : row.status === 'stale' ? 'blocked' : 'idle'} label={row.status} /></span>
                <span className="session-table__action">
                  {agent ? (
                    <button type="button" className="link-btn" onClick={() => onNavigate('agents', agent.id)}>
                      <Avatar name={agent.name} kind={agent.kind} size={18} accent={agent.accent} /> open
                    </button>
                  ) : (
                    <button type="button" className="btn btn--xs" onClick={() => void importSession(row.id)}>
                      <Import size={12} /> Import
                    </button>
                  )}
                </span>
              </div>
            );
          })}
          {!sessions.length && <Empty title="No sessions observed" hint="Scan local stores to find Qoder, Codex and DSH sessions." />}
        </div>
      </Panel>

      <div className="danger-zone">
        <div>
          <strong>Reset demo data</strong>
          <p>Replaces the mission, demo agents, tasks, Lean units and imported session bindings with a fresh seed. Original session files are never modified.</p>
        </div>
        <button type="button" className="btn btn--danger" onClick={() => setResetting(true)}>Reset demo</button>
      </div>

      {preset && (
        <Modal
          title={`Launch ${preset.label}`}
          subtitle="This opens a desktop application on this machine."
          onClose={() => setLaunchPreset(null)}
        >
          <div className="launch-confirm">
            <code>{preset.path}</code>
            <p>
              SwarmDesk will track the process it starts and can stop that process tree. The app still needs
              the MCP entry above to claim work. {preset.kind === 'dsh' ? 'DSH may require a clean ELECTRON_RUN_AS_NODE environment.' : ''}
            </p>
            <footer className="form__foot">
              <button type="button" className="btn btn--ghost" onClick={() => setLaunchPreset(null)}>Cancel</button>
              <button type="button" className="btn btn--primary" onClick={() => void launch()}><Play size={15} /> Launch</button>
            </footer>
          </div>
        </Modal>
      )}

      {resetting && (
        <Modal title="Reset demo data?" subtitle="This cannot be undone." onClose={() => setResetting(false)}>
          <div className="launch-confirm">
            <p>All imported session→agent bindings, messages and manual task edits on this board will be replaced by the seed. Local agent session files are untouched.</p>
            <footer className="form__foot">
              <button type="button" className="btn btn--ghost" onClick={() => setResetting(false)}>Cancel</button>
              <button type="button" className="btn btn--danger" onClick={() => void resetDemo()}>Reset board</button>
            </footer>
          </div>
        </Modal>
      )}
    </div>
  );
}
