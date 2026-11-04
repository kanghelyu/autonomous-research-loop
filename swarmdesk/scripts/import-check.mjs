import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import puppeteer from 'puppeteer-core';

const EDGE = process.env.EDGE_PATH || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const BASE = process.env.SWARMDESK_URL || 'http://127.0.0.1:4317';
const OUT = path.resolve('data/ui');
const PORT = 9336;
fs.mkdirSync(OUT, { recursive: true });

const plan = `# Ingest sources
- Parse Qoder project sessions
- Parse Codex rollout files
- Parse DSH session caches

# Verify fidelity
- Run the kernel on every imported unit
- Backtranslate every statement independently
- Audit the review verdicts
`;
const recognised = 8;

const reset = () => fetch(`${BASE}/api/demo/reset`, {
  method: 'POST',
  headers: { 'content-type': 'application/json' },
  body: JSON.stringify({ confirm: 'reset' }),
});
await reset();

const errors = [];
const profile = path.resolve('data/edge-import');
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

await page.goto(`${BASE}/#/missions`, { waitUntil: 'domcontentloaded' });
await page.waitForSelector('.kanban');
await new Promise((resolve) => setTimeout(resolve, 900));

await page.evaluate(() => {
  [...document.querySelectorAll('.mission-bar .btn')].find((button) => button.textContent?.includes('Adjust direction'))?.click();
});
await page.waitForSelector('.modal');
await page.$eval('.modal input[placeholder="12 agents · 62 issues · 100% backtranslated"]', (element) => {
  const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
  setter.call(element, 'ui-check target');
  element.dispatchEvent(new Event('input', { bubbles: true }));
});
await page.evaluate(() => {
  [...document.querySelectorAll('.modal button')].find((button) => button.textContent?.includes('Save direction'))?.click();
});
await page.waitForFunction(() => document.querySelector('.toast')?.textContent?.includes('Mission direction updated'), { timeout: 15000 });
await page.waitForSelector('.modal', { hidden: true });
const missions = await (await fetch(`${BASE}/api/missions`)).json();
const missionTarget = missions.find((mission) => mission.id === 'ms-atlas')?.target;

await page.evaluate(() => {
  [...document.querySelectorAll('.btn')].find((button) => button.textContent?.includes('Import plan'))?.click();
});
await page.waitForSelector('.modal textarea');
await page.$eval('textarea', (element, text) => {
  const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, 'value').set;
  setter.call(element, text);
  element.dispatchEvent(new Event('input', { bubbles: true }));
}, plan);
await new Promise((resolve) => setTimeout(resolve, 300));
const recognisedShown = await page.evaluate(() => {
  const inputs = [...document.querySelectorAll('.modal input')];
  return inputs.find((input) => input.readOnly)?.value;
});
await page.evaluate(() => {
  [...document.querySelectorAll('.modal button')].find((button) => button.textContent?.includes('Import issues'))?.click();
});
await page.waitForFunction(() => document.querySelector('.toast')?.textContent?.includes('imported'), { timeout: 15000 });
await new Promise((resolve) => setTimeout(resolve, 1200));
const toast = await page.evaluate(() => document.querySelector('.toast')?.textContent || '');
await page.evaluate(() => {
  [...document.querySelectorAll('.lane-tabs button')].find((button) => button.textContent?.includes('Plan'))?.click();
});
await new Promise((resolve) => setTimeout(resolve, 700));
const board = await page.evaluate(() => ({
  cards: document.querySelectorAll('.task-card').length,
  tab: document.querySelector('.lane-tabs .is-active')?.textContent,
  kinds: [...document.querySelectorAll('.task-card .pill')].map((node) => node.textContent).slice(0, 8),
}));
await page.screenshot({ path: path.join(OUT, 'import-plan.png') });

const tasks = await (await fetch(`${BASE}/api/tasks`)).json();
const imported = tasks.filter((task) => task.lane === 'plan');
const report = {
  missionTarget,
  recognisedShown,
  recognisedExpected: recognised,
  toast,
  board,
  imported: imported.length,
  milestones: imported.filter((task) => task.kind === 'research').length,
  bulletKinds: [...new Set(imported.filter((task) => task.kind !== 'research').map((task) => task.kind))],
  chained: imported.filter((task) => task.dependsOn.length > 0).length,
  errors,
};
console.log(JSON.stringify(report, null, 2));

await reset();
await browser.close();
browserProcess.kill();
if (errors.length || imported.length !== recognised) process.exitCode = 1;
