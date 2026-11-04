import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import puppeteer from 'puppeteer-core';

const EDGE = process.env.EDGE_PATH || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const BASE = process.env.SWARMDESK_URL || 'http://127.0.0.1:4317';
const OUT = path.resolve('data/ui');
const PORT = 9334;
fs.mkdirSync(OUT, { recursive: true });

const errors = [];
const profile = path.resolve('data/edge-ui');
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

async function shot(name, fullPage = false) {
  await new Promise((resolve) => setTimeout(resolve, 900));
  await page.screenshot({ path: path.join(OUT, `${name}.png`), fullPage });
  console.log('shot', name);
}

async function go(route) {
  await page.goto(`${BASE}/#/${route}`, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector('.shell', { timeout: 15000 });
  await new Promise((resolve) => setTimeout(resolve, 900));
}

const report = {};

await go('overview');
await page.waitForSelector('.hero');
report.overview = await page.evaluate(() => ({
  agents: document.querySelectorAll('.agent-mini').length,
  metrics: document.querySelectorAll('.metric').length,
  overflow: document.documentElement.scrollWidth - window.innerWidth,
}));
await shot('overview', true);

await go('agents');
await page.waitForSelector('.agent-card');
report.agents = await page.evaluate(() => ({ cards: document.querySelectorAll('.agent-card').length }));
await shot('agents');
await page.click('.agent-card');
await page.waitForSelector('.drawer');
await shot('agents-drawer');
await page.keyboard.press('Escape');

await go('missions');
await page.waitForSelector('.kanban');
report.missions = await page.evaluate(() => ({
  columns: document.querySelectorAll('.kanban__col').length,
  cards: document.querySelectorAll('.task-card').length,
  kanbanScroll: (() => {
    const el = document.querySelector('.kanban');
    return el ? el.scrollWidth - el.clientWidth : null;
  })(),
}));
report.missionAdjust = await page.evaluate(() => Boolean(
  [...document.querySelectorAll('.mission-bar .btn')].find((button) => button.textContent?.includes('Adjust direction')),
));
await page.evaluate(() => {
  [...document.querySelectorAll('.mission-bar .btn')].find((button) => button.textContent?.includes('Adjust direction'))?.click();
});
await page.waitForSelector('.modal');
await shot('mission-adjust');
await page.keyboard.press('Escape');
await shot('missions');
await page.click('.task-card');
await page.waitForSelector('.drawer');
await shot('missions-drawer');
await page.keyboard.press('Escape');

await go('graph');
await page.waitForSelector('.react-flow__node');
report.graph = await page.evaluate(() => ({
  nodes: document.querySelectorAll('.react-flow__node').length,
  edges: document.querySelectorAll('.react-flow__edge').length,
}));
await shot('graph');
await page.evaluate(() => {
  const buttons = [...document.querySelectorAll('.segmented button')];
  buttons.find((button) => button.textContent?.includes('Agent topology'))?.click();
});
await new Promise((resolve) => setTimeout(resolve, 900));
report.graphTopology = await page.evaluate(() => ({ nodes: document.querySelectorAll('.react-flow__node').length }));
await shot('graph-topology');
await page.evaluate(() => {
  const buttons = [...document.querySelectorAll('.segmented button')];
  buttons.find((button) => button.textContent?.includes('Proof'))?.click();
});
await new Promise((resolve) => setTimeout(resolve, 900));
await shot('graph-proofs');

await go('lean');
await page.waitForSelector('.unit-head');
report.lean = await page.evaluate(() => ({
  units: document.querySelectorAll('.unit-row').length,
  panes: document.querySelectorAll('.code-pane, .nl-pane, .bt-pane').length,
  gate: document.querySelector('.gate-banner')?.textContent?.slice(0, 100),
}));
await shot('lean');
await page.evaluate(() => {
  const button = [...document.querySelectorAll('.unit-head__actions button')].find((item) => item.textContent?.includes('Run kernel'));
  button?.click();
});
await new Promise((resolve) => setTimeout(resolve, 2500));
report.leanAfterCheck = await page.evaluate(() => ({
  diagnostics: document.querySelectorAll('.diagnostic').length,
  toast: document.querySelector('.toast')?.textContent,
}));
await shot('lean-checked');

await go('reviews');
await page.waitForSelector('.review-stack');
report.reviews = await page.evaluate(() => ({
  cards: document.querySelectorAll('.review-card').length,
  accept: [...document.querySelectorAll('.review-card')].map((card) => ({
    unit: card.querySelector('.review-card__unit strong')?.textContent,
    disabled: [...card.querySelectorAll('button')].find((button) => button.textContent === 'Accept')?.disabled ?? null,
  })),
}));
await shot('reviews');

await go('activity');
await page.waitForSelector('.timeline');
report.activity = await page.evaluate(() => ({ events: document.querySelectorAll('.timeline__row').length }));
await shot('activity');

await go('connect');
await page.waitForSelector('.connect-hero');
await page.waitForFunction(() => !document.querySelector('.app-card__path')?.textContent?.includes('no local binary') || true);
report.connect = await page.evaluate(() => ({
  apps: document.querySelectorAll('.app-card').length,
  sessions: document.querySelectorAll('.session-table__row').length,
  mcp: document.querySelector('.code-snippet')?.textContent?.slice(0, 80),
}));
await shot('connect');
await page.evaluate(() => {
  const buttons = [...document.querySelectorAll('.code-tabs button')];
  buttons.find((button) => button.textContent?.includes('Codex'))?.click();
});
await new Promise((resolve) => setTimeout(resolve, 300));
await shot('connect-codex');

await go('overview');
await page.keyboard.down('Control');
await page.keyboard.press('k');
await page.keyboard.up('Control');
await page.waitForSelector('.palette');
await page.type('.palette__input input', 'nat_sub');
await new Promise((resolve) => setTimeout(resolve, 400));
report.palette = await page.evaluate(() => ({ items: document.querySelectorAll('.palette__item').length }));
await shot('palette');
await page.keyboard.press('Escape');

await page.setViewport({ width: 1024, height: 900 });
await go('overview');
await shot('responsive-1024');
report.tabletOverflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);

await page.setViewport({ width: 390, height: 844 });
await go('overview');
await shot('responsive-390');
await page.evaluate(() => {
  document.querySelector('.menu-btn')?.dispatchEvent(new MouseEvent('click', { bubbles: true }));
});
await new Promise((resolve) => setTimeout(resolve, 400));
await shot('mobile-menu');

report.errors = errors;
console.log(JSON.stringify(report, null, 2));
await browser.close();
browserProcess.kill();
if (errors.length) process.exitCode = 1;
