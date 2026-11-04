import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import puppeteer from 'puppeteer-core';

const EDGE = process.env.EDGE_PATH || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const BASE = process.env.SWARMDESK_URL || 'http://127.0.0.1:4317';
const OUT = path.resolve('data/ui');
const PORT = 9335;
fs.mkdirSync(OUT, { recursive: true });

const reset = () => fetch(`${BASE}/api/demo/reset`, {
  method: 'POST',
  headers: { 'content-type': 'application/json' },
  body: JSON.stringify({ confirm: 'reset' }),
});
const post = (route, body) => fetch(`${BASE}/api${route}`, {
  method: 'POST',
  headers: { 'content-type': 'application/json' },
  body: JSON.stringify(body),
});

const sections = ['Ingest', 'Fidelity', 'Review', 'Interface', 'Infrastructure', 'Scale'];
const plan = sections
  .map((section) => `# ${section}\n${Array.from({ length: 20 }, (_, index) => `- ${section} item ${index + 1} with evidence and an acceptance criterion`).join('\n')}`)
  .join('\n\n');

await reset();
await post('/demo/pause', { paused: true });

const decompose = await (await post('/missions/ms-atlas/decompose', { text: plan, lane: 'plan' })).json();

const lanes = ['swarm-a', 'swarm-b', 'swarm-c', 'swarm-d', 'swarm-e', 'swarm-f'];
for (let batch = 0; batch < 4; batch += 1) {
  await Promise.all(Array.from({ length: 30 }, (_, index) => {
    const number = batch * 30 + index + 1;
    return post('/agents', {
      name: `Swarm-${String(number).padStart(3, '0')}`,
      kind: 'custom',
      role: 'Scale-test worker',
      model: 'qwen3-coder-plus',
      lane: lanes[number % lanes.length],
    });
  }));
}

const errors = [];
const profile = path.resolve('data/edge-scale');
fs.rmSync(profile, { recursive: true, force: true });
const browserProcess = spawn(EDGE, [
  '--headless', '--disable-gpu', '--no-sandbox', '--no-first-run',
  `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`,
  '--hide-scrollbars', 'about:blank',
], { stdio: 'ignore' });

async function waitForCdp() {
  for (let attempt = 0; attempt < 40; attempt += 1) {
    try {
      const response = await fetch(`http://127.0.0.1:${PORT}/json/version`);
      if (response.ok) return;
    } catch {
      /* not up yet */
    }
    await new Promise((resolve) => setTimeout(resolve, 250));
  }
  throw new Error('Edge CDP did not open');
}
await waitForCdp();
const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${PORT}`, defaultViewport: { width: 1600, height: 1000, deviceScaleFactor: 1 } });
const page = await browser.newPage();
await page.setViewport({ width: 1600, height: 1000, deviceScaleFactor: 1 });
page.on('console', (message) => {
  if (message.type() === 'error') errors.push(`console: ${message.text()}`);
});
page.on('pageerror', (error) => errors.push(`pageerror: ${error.message}`));
page.on('requestfailed', (request) => {
  if (!request.url().includes('favicon')) errors.push(`requestfailed: ${request.url()} ${request.failure()?.errorText}`);
});

async function go(route, selector) {
  await page.goto(`${BASE}/#/${route}`, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector(selector, { timeout: 20000 });
  await new Promise((resolve) => setTimeout(resolve, 1200));
}

const report = { decomposed: decompose.created, registered: 120 };
await go('missions', '.kanban');
await page.evaluate(() => {
  [...document.querySelectorAll('.lane-tabs button')].find((button) => button.textContent?.includes('Plan'))?.click();
});
await new Promise((resolve) => setTimeout(resolve, 700));
report.board = await page.evaluate(() => ({
  cards: document.querySelectorAll('.task-card').length,
  scroll: (() => {
    const el = document.querySelector('.kanban');
    return el ? el.scrollWidth - el.clientWidth : null;
  })(),
}));
await page.screenshot({ path: path.join(OUT, 'missions-plan-lane.png') });

await go('agents', '.agent-card');
report.agents = await page.evaluate(() => ({
  cards: document.querySelectorAll('.agent-card').length,
  overflow: document.documentElement.scrollWidth - window.innerWidth,
}));
await page.screenshot({ path: path.join(OUT, 'agents-scale.png') });

await go('graph', '.react-flow__node');
await page.evaluate(() => {
  [...document.querySelectorAll('.btn')].find((button) => button.textContent?.includes('Active subgraph'))?.click();
});
await page.waitForFunction(
  () => document.querySelectorAll('.react-flow__edge').length > 0,
  { timeout: 20000 },
).catch(() => {});
await new Promise((resolve) => setTimeout(resolve, 600));
report.graph = await page.evaluate(() => ({
  nodes: document.querySelectorAll('.react-flow__node').length,
  edges: document.querySelectorAll('.react-flow__edge').length,
}));
await page.screenshot({ path: path.join(OUT, 'graph-full-board.png') });

await page.evaluate(() => {
  [...document.querySelectorAll('.segmented button')].find((button) => button.textContent?.includes('Agent topology'))?.click();
});
await page.waitForFunction(
  () => document.querySelectorAll('.react-flow__edge').length > 0,
  { timeout: 20000 },
).catch(() => {});
await new Promise((resolve) => setTimeout(resolve, 600));
report.agentGraph = await page.evaluate(() => ({
  nodes: document.querySelectorAll('.react-flow__node').length,
  edges: document.querySelectorAll('.react-flow__edge').length,
}));
await page.screenshot({ path: path.join(OUT, 'graph-swarm.png') });

const state = await (await fetch(`${BASE}/api/state`)).json();
report.totals = {
  tasks: state.tasks.length,
  agents: state.agents.length,
  planTasks: state.tasks.filter((task) => task.lane === 'plan').length,
};
report.errors = errors;
console.log(JSON.stringify(report, null, 2));

await browser.close();
browserProcess.kill();
await reset();
await post('/demo/pause', { paused: true });
if (errors.length || report.board.cards !== 126 || decompose.created !== 126) process.exitCode = 1;
