import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import cors from 'cors';
import express from 'express';
import { WebSocketServer } from 'ws';
import {
  ROOT,
  db,
  emitEvent,
  getSetting,
  nowIso,
  setBroadcast,
  snapshot,
} from './db.mjs';
import { attachApi } from './api.mjs';
import { ensureSeeded } from './seed.mjs';
import { checkAll, leanAvailable } from './lean.mjs';
import { reconcilePids, supervised } from './supervisor.mjs';
import { demoState, tick } from './simulator.mjs';
import { scanSessions } from './sessions.mjs';

const PORT = Number(process.env.PORT || 4317);
const HOST = process.env.HOST || '127.0.0.1';
const TICK_POLL_MS = 500;

const app = express();
app.disable('x-powered-by');
app.use(cors({ origin: true }));
app.use(express.json({ limit: '2mb' }));
attachApi(app);

const dist = path.join(ROOT, 'web', 'dist');
if (fs.existsSync(path.join(dist, 'index.html'))) {
  app.use(express.static(dist, { index: false, maxAge: '1h' }));
  app.use((req, res, next) => {
    if (req.method !== 'GET' || req.path.startsWith('/api') || req.path.startsWith('/ws')) return next();
    res.sendFile(path.join(dist, 'index.html'));
  });
} else {
  app.get('/', (_req, res) => {
    res.type('text').send(
      'SwarmDesk control plane is running. Start the Vite dev server with `npm run dev:web` (http://localhost:5173), or build with `npm run build`.',
    );
  });
}

const server = http.createServer(app);
const wss = new WebSocketServer({ server, path: '/ws' });

let clientSeq = 0;
function broadcast(payload) {
  const text = JSON.stringify(payload);
  for (const client of wss.clients) {
    if (client.readyState === 1) {
      try { client.send(text); } catch { /* socket raced its close */ }
    }
  }
}

function invalidate(reason = 'change') {
  broadcast({ kind: 'invalidate', reason, at: nowIso() });
}

setBroadcast((payload) => {
  broadcast(payload);
  broadcast({ kind: 'invalidate', reason: 'event', at: nowIso() });
});

wss.on('connection', (socket) => {
  clientSeq += 1;
  const id = clientSeq;
  socket.isAlive = true;
  socket.on('pong', () => { socket.isAlive = true; });
  socket.send(JSON.stringify({ kind: 'hello', client: id, at: nowIso(), demo: demoState() }));
  socket.send(JSON.stringify({ kind: 'invalidate', reason: 'connect', at: nowIso() }));
  socket.on('error', () => {});
});

const pingTimer = setInterval(() => {
  for (const socket of wss.clients) {
    if (socket.isAlive === false) {
      socket.terminate();
      continue;
    }
    socket.isAlive = false;
    try { socket.ping(); } catch { /* ignore */ }
  }
}, 30_000);
pingTimer.unref();

reconcilePids();
const seeded = ensureSeeded();
if (seeded) console.log(`[seed] ${seeded.agents} agents, ${seeded.tasks} tasks, ${seeded.leanUnits} Lean units`);

let lastTick = 0;
let ticking = false;
const clock = setInterval(() => {
  if (ticking) return;
  const paused = demoState().paused;
  const interval = Number(getSetting('tickMs', 2400));
  if (paused || Date.now() - lastTick < interval) return;
  lastTick = Date.now();
  ticking = true;
  try {
    const result = tick();
    if (result.changed) {
      broadcast({ kind: 'invalidate', reason: 'tick', at: nowIso() });
    }
  } finally {
    ticking = false;
  }
}, TICK_POLL_MS);
clock.unref();

const lean = leanAvailable();
if (lean.ok && getSetting('leanAutocheck', true)) {
  const stale = db
    .prepare('SELECT COUNT(*) AS n FROM lean_units WHERE last_checked_at IS NULL')
    .get().n;
  if (stale > 0) {
    setTimeout(async () => {
      try {
        const results = await checkAll({ onlyStale: true });
        console.log(`[lean] checked ${results.length} unit(s) in the background`);
        invalidate('lean-sweep');
      } catch (error) {
        console.error('[lean] background sweep failed:', error.message);
      }
    }, 800).unref();
  }
}

setTimeout(() => {
  try {
    const result = scanSessions();
    if (result.inserted || result.updated) console.log(`[scan] ${result.inserted} new, ${result.updated} updated session(s)`);
    invalidate('session-scan');
  } catch (error) {
    console.error('[scan] initial session scan failed:', error.message);
  }
}, 1200).unref();

server.listen(PORT, HOST, () => {
  console.log('');
  console.log('  SwarmDesk control plane');
  console.log(`  api      http://${HOST}:${PORT}/api/state`);
  console.log(`  ws       ws://${HOST}:${PORT}/ws`);
  console.log(`  ui       ${fs.existsSync(path.join(dist, 'index.html')) ? `http://${HOST}:${PORT}/` : 'http://localhost:5173 (vite dev)'}`);
  console.log(`  lean     ${lean.ok ? lean.version : `unavailable (${lean.error})`}`);
  console.log(`  demo     ${getSetting('demoMode', true) ? 'running' : 'paused'}`);
  console.log('');
});

function shutdown() {
  console.log('\n[swarmdesk] shutting down');
  clearInterval(clock);
  clearInterval(pingTimer);
  for (const socket of wss.clients) socket.terminate();
  wss.close();
  server.close(() => process.exit(0));
  setTimeout(() => process.exit(0), 3_000).unref();
}

process.on('SIGINT', shutdown);
process.on('SIGTERM', shutdown);

export { app, server, broadcast, invalidate };
