import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {
  DATA_DIR,
  ROOT,
  db,
  emitEvent,
  nowIso,
  toAgent,
} from './db.mjs';

const LOG_DIR = path.join(DATA_DIR, 'logs');
fs.mkdirSync(LOG_DIR, { recursive: true });

const IS_WIN = process.platform === 'win32';
const children = new Map();

const APP_CANDIDATES = {
  qoder: [
    'D:/Qoder CN/Qoder CN.exe',
    path.join(os.homedir(), 'AppData/Local/Programs/Qoder CN/Qoder CN.exe'),
    path.join(os.homedir(), 'AppData/Local/Programs/Qoder/Qoder.exe'),
  ],
  dsh: [
    'D:/dsh/DeepSeek Harness.exe',
    path.join(os.homedir(), 'AppData/Local/Programs/DeepSeek Harness/DeepSeek Harness.exe'),
  ],
  codex: [
    path.join(os.homedir(), 'AppData/Local/Programs/Codex/Codex.exe'),
    'D:/Codex/Codex.exe',
  ],
  trae: [
    'D:/Trae CN/Trae CN.exe',
    path.join(os.homedir(), 'AppData/Local/Programs/Trae CN/Trae CN.exe'),
    'D:/Trae/Trae.exe',
  ],
  workbuddy: [
    'D:/WorkBuddy/WorkBuddy.exe',
    path.join(os.homedir(), 'AppData/Local/Programs/WorkBuddy/WorkBuddy.exe'),
  ],
};

const FIRST_EXIST = (list) => list.find((candidate) => fs.existsSync(candidate)) || null;

function codexLocalBins() {
  const root = path.join(os.homedir(), 'AppData/Local/OpenAI/Codex/bin');
  try {
    return fs.readdirSync(root)
      .map((entry) => path.join(root, entry, 'codex.exe'))
      .filter((candidate) => fs.existsSync(candidate));
  } catch {
    return [];
  }
}

function where(binary) {
  const probe = spawnSync(IS_WIN ? 'where' : 'which', [binary], { encoding: 'utf8', timeout: 8_000 });
  if (probe.status !== 0) return null;
  return (probe.stdout || '').split(/\r?\n/).map((line) => line.trim()).filter(Boolean)[0] || null;
}

export function detectApps() {
  const qoder = FIRST_EXIST(APP_CANDIDATES.qoder);
  const dsh = FIRST_EXIST(APP_CANDIDATES.dsh);
  const codex = FIRST_EXIST([...APP_CANDIDATES.codex, ...codexLocalBins()]);
  const trae = FIRST_EXIST(APP_CANDIDATES.trae);
  const workbuddy = FIRST_EXIST(APP_CANDIDATES.workbuddy);
  const codexCli = where('codex');
  return [
    {
      id: 'qoder', label: 'Qoder CN', kind: 'qoder',
      available: Boolean(qoder), path: qoder, transport: 'mcp + session scan',
      note: 'Launch the desktop app, then add the MCP entry from the Connect panel. Sessions are discovered from ~/.qoder-cn/projects.',
    },
    {
      id: 'dsh', label: 'DSH (DeepSeek Harness)', kind: 'dsh',
      available: Boolean(dsh), path: dsh, transport: 'mcp + session scan',
      note: 'Launch with a clean ELECTRON_RUN_AS_NODE environment. Sessions are read from ~/.dsh/session_projcache.',
    },
    {
      id: 'codex', label: 'Codex', kind: 'codex',
      available: Boolean(codex || codexCli), path: codex || codexCli, transport: 'mcp + session scan',
      note: codexCli
        ? 'Codex CLI found on PATH; add the MCP server via config.toml or run agentctl from a hook.'
        : codex
          ? 'Codex runtime found. Add the MCP server through ~/.codex/config.toml.'
          : 'No Codex binary found on this host. Add the MCP entry manually once Codex is installed.',
    },
    {
      id: 'trae', label: 'Trae CN', kind: 'custom',
      available: Boolean(trae), path: trae, transport: 'mcp + skill tree',
      note: 'Add the MCP entry to the Trae CN user mcp.json, or use the Trae tab in the connection panel.',
    },
    {
      id: 'workbuddy', label: 'WorkBuddy', kind: 'custom',
      available: Boolean(workbuddy), path: workbuddy, transport: 'mcp + connector runtime',
      note: 'WorkBuddy reads mcpServers from its profile mcp.json. Restart WorkBuddy after changing the entry.',
    },
  ];
}

export function integrationSnippets() {
  const mcp = path.join(ROOT, 'server', 'src', 'mcp-server.mjs').replace(/\\/g, '/');
  const cli = path.join(ROOT, 'server', 'cli', 'agentctl.mjs').replace(/\\/g, '/');
  const node = process.execPath.replace(/\\/g, '/');
  const url = `http://127.0.0.1:${process.env.PORT || 4317}`;
  const jsonEntry = { command: node, args: [mcp], env: { SWARMDESK_URL: url, SWARMDESK_AGENT_ID: '<agent-id>' } };
  return {
    url,
    mcpPath: mcp,
    cliPath: cli,
    qoderJson: JSON.stringify({ mcpServers: { swarmdesk: jsonEntry } }, null, 2),
    traeJson: JSON.stringify(
      { mcpServers: { swarmdesk: { type: 'stdio', ...jsonEntry } } },
      null,
      2,
    ),
    workbuddyJson: JSON.stringify({ mcpServers: { swarmdesk: jsonEntry } }, null, 2),
    dshYaml: [
      '- insert:',
      '    - id: mcp-swarmdesk',
      "      name: '@deepseek-ai/dsh-mcp-client'",
      '      config:',
      '        serverName: swarmdesk',
      '        transport: stdio',
      `        command: '${node}'`,
      '        args:',
      `          - '${mcp}'`,
      '        env:',
      `          SWARMDESK_URL: '${url}'`,
      "          SWARMDESK_AGENT_ID: '<agent-id>'",
      '        failOnStartupError: false',
    ].join('\n'),
    codexToml: [
      '[mcp_servers.swarmdesk]',
      `command = "${node}"`,
      `args = ["${mcp}"]`,
      `env = { SWARMDESK_URL = "${url}", SWARMDESK_AGENT_ID = "<agent-id>" }`,
    ].join('\n'),
    cli: [
      `node "${cli}" tasks --status ready`,
      `node "${cli}" claim tk-lean-05 --agent <agent-id>`,
      `node "${cli}" report tk-lean-05 --status review --note "backtranslation submitted"`,
      `node "${cli}" bt lu-09 --text "For b ≤ a, (a − b) + b = a." --agent <agent-id>`,
      `node "${cli}" review lu-09 --verdict accept --notes "token diff clean" --agent <agent-id>`,
    ].join('\n'),
    rest: [
      `curl ${url}/api/state`,
      `curl -X POST ${url}/api/sessions/scan`,
      `curl -X POST ${url}/api/lean/lu-01/check`,
    ].join('\n'),
  };
}

function appendLog(agentId, stream, chunk) {
  const file = path.join(LOG_DIR, `${agentId}.log`);
  fs.appendFileSync(file, `[${nowIso()}] ${stream}: ${chunk}`, 'utf8');
}

function shellFor(command) {
  if (IS_WIN) return ['cmd.exe', ['/d', '/s', '/c', command]];
  return ['/bin/sh', ['-lc', command]];
}

export function launchAgent(agentId, options = {}) {
  const row = db.prepare('SELECT * FROM agents WHERE id = ?').get(agentId);
  if (!row) throw new Error(`unknown agent ${agentId}`);
  const agent = toAgent(row);
  if (children.has(agentId)) throw new Error(`${agent.name} already has a supervised process`);

  const mode = options.mode || 'command';
  let command;
  let args;
  let shellCommand = null;
  let display;

  if (mode === 'app') {
    const preset = detectApps().find((app) => app.id === options.preset);
    if (!preset?.available) throw new Error(`app preset ${options.preset} is not installed`);
    command = preset.path;
    args = Array.isArray(options.args) ? options.args : [];
    display = [command, ...args].join(' ');
  } else if (mode === 'command') {
    const raw = String(options.command || '').trim();
    if (!raw) throw new Error('command is required');
    [command, args] = shellFor(raw);
    shellCommand = raw;
    display = raw;
  } else {
    throw new Error(`unsupported launch mode ${mode}`);
  }

  const cwd = options.cwd && fs.existsSync(options.cwd) ? options.cwd : ROOT;
  const child = spawn(command, args, {
    cwd,
    windowsHide: true,
    detached: !IS_WIN,
    stdio: ['ignore', 'pipe', 'pipe'],
    env: { ...process.env, SWARMDESK_AGENT_ID: agent.id, SWARMDESK_URL: `http://127.0.0.1:${process.env.PORT || 4317}` },
  });
  children.set(agentId, child);

  db.prepare(
    `UPDATE agents SET pid = ?, status = 'working', cwd = ?, origin = 'local',
       last_heartbeat = ?, updated_at = ? WHERE id = ?`,
  ).run(child.pid ?? null, cwd, nowIso(), nowIso(), agentId);

  child.stdout?.on('data', (chunk) => appendLog(agentId, 'out', chunk.toString()));
  child.stderr?.on('data', (chunk) => appendLog(agentId, 'err', chunk.toString()));
  child.on('error', (error) => {
    appendLog(agentId, 'spawn-error', error.message);
    children.delete(agentId);
    db.prepare(
      "UPDATE agents SET status = 'offline', pid = NULL, updated_at = ? WHERE id = ?",
    ).run(nowIso(), agentId);
    emitEvent('agent.error', 'agent', { id: agentId, error: error.message });
  });
  child.on('close', (code, signal) => {
    children.delete(agentId);
    const current = db.prepare('SELECT * FROM agents WHERE id = ?').get(agentId);
    if (current) {
      db.prepare(
        `UPDATE agents SET pid = NULL, status = ?, updated_at = ?, last_heartbeat = ? WHERE id = ?`,
      ).run(code === 0 ? 'idle' : 'blocked', nowIso(), nowIso(), agentId);
    }
    appendLog(agentId, 'exit', `code=${code} signal=${signal}`);
    emitEvent('agent.exited', 'agent', { id: agentId, code, signal });
  });

  emitEvent('agent.launched', 'agent', { id: agentId, pid: child.pid, command: display, cwd });
  return { agentId, pid: child.pid, command: display, cwd, log: path.join(LOG_DIR, `${agentId}.log`) };
}

function killTree(pid) {
  if (!pid) return;
  if (IS_WIN) {
    spawnSync('taskkill', ['/PID', String(pid), '/T', '/F'], { encoding: 'utf8', timeout: 20_000 });
  } else {
    try {
      process.kill(-pid, 'SIGTERM');
    } catch {
      try { process.kill(pid, 'SIGTERM'); } catch { /* already gone */ }
    }
  }
}

export function stopAgent(agentId, { force = false } = {}) {
  const child = children.get(agentId);
  const row = db.prepare('SELECT * FROM agents WHERE id = ?').get(agentId);
  if (!row) throw new Error(`unknown agent ${agentId}`);
  const pid = child?.pid ?? row.pid;
  if (!pid) {
    db.prepare("UPDATE agents SET status = 'offline', updated_at = ? WHERE id = ?").run(nowIso(), agentId);
    return { agentId, killed: false, reason: 'no supervised pid' };
  }
  if (!child && row.origin !== 'local') {
    throw new Error('refusing to kill a process this server did not spawn');
  }
  killTree(pid);
  if (force && child) child.kill('SIGKILL');
  db.prepare(
    "UPDATE agents SET status = 'offline', pid = NULL, progress = 0, updated_at = ? WHERE id = ?",
  ).run(nowIso(), agentId);
  emitEvent('agent.stopped', 'agent', { id: agentId, pid });
  return { agentId, killed: true, pid };
}

export function reconcilePids() {
  // Pids do not survive a server restart; only keep the ones still alive and ours.
  const rows = db.prepare('SELECT id, pid FROM agents WHERE pid IS NOT NULL').all();
  for (const row of rows) {
    let alive = false;
    if (row.pid) {
      try {
        process.kill(row.pid, 0);
        alive = children.has(row.id);
      } catch {
        alive = false;
      }
    }
    if (!alive) db.prepare('UPDATE agents SET pid = NULL WHERE id = ?').run(row.id);
  }
}

export function supervised() {
  return [...children.entries()].map(([agentId, child]) => ({
    agentId,
    pid: child.pid,
    alive: child.exitCode == null,
  }));
}
