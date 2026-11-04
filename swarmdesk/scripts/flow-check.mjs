import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import puppeteer from 'puppeteer-core';

const EDGE = process.env.EDGE_PATH || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const BASE = 'http://127.0.0.1:4317';
const PORT = 9335;
const OUT = path.resolve('data/ui');
fs.mkdirSync(OUT, { recursive: true });

const errors = [];
const profile = path.resolve('data/edge-flow');
fs.rmSync(profile, { recursive: true, force: true });
const browserProcess = spawn(EDGE, [
  '--headless', '--disable-gpu', '--no-sandbox', '--no-first-run',
  `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, '--hide-scrollbars', 'about:blank',
], { stdio: 'ignore' });

for (let attempt = 0; attempt < 40; attempt += 1) {
  try {
    const response = await fetch(`http://127.0.0.1:${PORT}/json/version`);
    if (response.ok) break;
  } catch { /* wait */ }
  await new Promise((resolve) => setTimeout(resolve, 250));
}
const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${PORT}` });
const page = await browser.newPage();
await page.setViewport({ width: 1600, height: 1000 });
page.on('console', (message) => { if (message.type() === 'error') errors.push(`console: ${message.text()}`); });
page.on('pageerror', (error) => errors.push(`pageerror: ${error.message}`));

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const api = async (route, options) => {
  const response = await fetch(`${BASE}/api${route}`, options);
  const text = await response.text();
  const body = text ? JSON.parse(text) : null;
  if (!response.ok) throw new Error(`${route}: ${body?.error || response.status}`);
  return body;
};
const post = (route, body) => api(route, {
  method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body ?? {}),
});
const patch = (route, body) => api(route, {
  method: 'PATCH', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body ?? {}),
});

async function go(route) {
  await page.goto(`${BASE}/#/${route}`, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector('.shell', { timeout: 15000 });
  await wait(700);
}

async function clickText(selector, text, index = 0) {
  const ok = await page.evaluate(({ selector, text, index }) => {
    const rows = [...document.querySelectorAll(selector)].filter((el) => el.textContent?.includes(text) && !el.disabled);
    const el = rows[index];
    if (!el) return false;
    el.click();
    return true;
  }, { selector, text, index });
  if (!ok) throw new Error(`no clickable ${selector} containing "${text}" at index ${index}`);
  await wait(350);
}

async function clickSelector(selector) {
  const ok = await page.evaluate((selector) => {
    const el = document.querySelector(selector);
    if (!el) return false;
    el.click();
    return true;
  }, selector);
  if (!ok) throw new Error(`missing ${selector}`);
  await wait(300);
}

async function waitToast(text) {
  await page.waitForFunction((needle) => {
    return [...document.querySelectorAll('.toast')].some((toast) => toast.textContent?.includes(needle));
  }, { timeout: 20000 }, text);
}

const stamp = Date.now().toString(36);
const taskTitle = `UI flow probe ${stamp}`;
const report = {};

// 1. create a task through the composer
await go('missions');
await clickText('button', 'New task');
await page.waitForSelector('.modal');
await page.type('.modal input[placeholder^="Harden"]', taskTitle);
await page.evaluate(() => {
  const select = document.querySelectorAll('.modal select')[1];
  if (select) select.value = 'lean';
});
await page.screenshot({ path: path.join(OUT, 'flow-new-task.png') });
await clickText('.modal button[type="submit"]', 'Create issue');
await waitToast('created');
const tasks = await api('/tasks?status=backlog');
const created = tasks.find((task) => task.title === taskTitle);
if (!created) throw new Error('created task not found');
report.created = { id: created.id, status: created.status, lane: created.lane };
await wait(700);

// 2. move it through the drawer buttons
await go(`missions/${created.id}`);
await page.waitForSelector('.drawer');
await clickText('.drawer button', 'Mark ready');
await wait(500);
let fresh = (await api('/tasks')).find((task) => task.id === created.id);
report.afterReady = fresh.status;
await clickText('.drawer button', 'Start');
await wait(500);
fresh = (await api('/tasks')).find((task) => task.id === created.id);
report.afterStart = fresh.status;
await page.screenshot({ path: path.join(OUT, 'flow-task-drawer.png') });

// 3. request an independent backtranslation for the unit with drift
await go('lean/lu-09');
await page.waitForSelector('.unit-head');
const diffAdds = await page.evaluate(() => document.querySelectorAll('.diff-word--add').length);
await clickText('button', 'Request backtranslation');
await waitToast('Backtranslation job');
const allTasks = await api('/tasks');
const job = allTasks.filter((task) => task.title.includes('Backtranslate nat_sub_add_cancel')).at(-1);
const producer = (await api('/lean/lu-09')).producerId;
report.backtranslationJob = job
  ? { id: job.id, assignee: job.assigneeId, producer, independent: job.assigneeId !== producer, tags: job.tags }
  : null;
report.diffAdds = diffAdds;

// 4. open an independent review, then record a repair verdict
await clickText('button', 'Open review');
await page.waitForSelector('.modal');
await page.select('.modal select', 'ag-judge');
await page.type('.modal textarea', 'UI probe: verify the side condition and the word diff.');
await clickText('.modal button[type="submit"]', 'Open review');
await waitToast('Review opened');
await wait(700);
await page.waitForSelector('.review-row--pending');
await clickText('.review-row--pending .verdict-actions button', 'Repair');
await page.waitForSelector('.modal');
await page.type('.modal textarea', 'UI probe repair verdict: NL must include b ≤ a.');
await page.screenshot({ path: path.join(OUT, 'flow-verdict.png') });
await clickText('.modal button[type="submit"]', 'Record repair');
await waitToast('Verdict recorded');
await wait(500);
const reviews = await api(`/reviews?verdict=repair`);
report.review = reviews.find((review) => review.notes.includes('UI probe repair verdict'))
  ? { recorded: true, unit: reviews.find((review) => review.notes.includes('UI probe repair verdict')).unitId }
  : { recorded: false };

// 5. scan local sessions and import one through the UI
await go('connect');
await clickText('button', 'Scan now');
await waitToast('Scan complete');
await wait(600);
const importable = await page.evaluate(() => {
  const rows = [...document.querySelectorAll('.session-table__row')];
  const row = rows.find((item) => [...item.querySelectorAll('button')].some((button) => button.textContent?.includes('Import')));
  const button = row ? [...row.querySelectorAll('button')].find((item) => item.textContent?.includes('Import')) : null;
  if (!button) return null;
  button.click();
  return row.querySelector('.session-table__title strong')?.textContent;
});
await wait(1500);
report.importedSession = importable;
report.afterImportHash = await page.evaluate(() => window.location.hash);
const importedId = String(report.afterImportHash).split('/').pop();
report.importedAgent = (await api('/agents')).find((agent) => agent.id === importedId)?.name || null;
await page.screenshot({ path: path.join(OUT, 'flow-imported-agent.png') });

// 6. register an agent through the modal
await go('agents');
await clickText('button', 'Register agent');
await page.waitForSelector('.modal');
await page.type('.modal input[placeholder="Codex-Orion"]', `UI-Probe-${stamp}`);
await clickText('.modal button[type="submit"]', 'Register agent');
await waitToast('registered');
await wait(500);
const agents = await api('/agents');
report.registeredAgent = agents.find((agent) => agent.name === `UI-Probe-${stamp}`)?.id || null;

report.errors = errors;
console.log(JSON.stringify(report, null, 2));

// 7. restore a clean demo state
await post('/demo/reset', { confirm: 'reset' });
await post('/demo/pause', { paused: true });

await browser.close();
browserProcess.kill();
if (errors.length) process.exitCode = 1;
