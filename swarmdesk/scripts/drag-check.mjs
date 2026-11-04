import path from 'node:path';
import { spawn } from 'node:child_process';
import puppeteer from 'puppeteer-core';

const EDGE = process.env.EDGE_PATH || 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const PORT = 9336;
const profile = path.resolve('data/edge-drag');
const proc = spawn(EDGE, ['--headless','--disable-gpu','--no-sandbox','--no-first-run',`--remote-debugging-port=${PORT}`,`--user-data-dir=${profile}`,'--hide-scrollbars','about:blank'], { stdio: 'ignore' });
for (let i=0;i<40;i++){ try { if ((await fetch(`http://127.0.0.1:${PORT}/json/version`)).ok) break; } catch {} await new Promise(r=>setTimeout(r,250)); }
const browser = await puppeteer.connect({ browserURL: `http://127.0.0.1:${PORT}` });
const page = await browser.newPage();
await page.setViewport({ width: 1600, height: 1000 });
const errors = [];
page.on('pageerror', (error) => errors.push(error.message));
page.on('console', (message) => { if (message.type()==='error') errors.push(message.text()); });
await page.goto('http://127.0.0.1:4317/#/missions', { waitUntil: 'domcontentloaded' });
await page.waitForSelector('.kanban');
await new Promise(r=>setTimeout(r,900));
const picked = await page.evaluate(() => {
  const card = [...document.querySelectorAll('.kanban__col--ready .task-card')][0];
  if (!card) return null;
  const id = card.querySelector('.task-card__id')?.textContent;
  const dt = new DataTransfer();
  card.dispatchEvent(new DragEvent('dragstart', { bubbles: true, cancelable: true, dataTransfer: dt }));
  return id;
});
await new Promise(r=>setTimeout(r,300));
const dropped = await page.evaluate(() => {
  const col = document.querySelector('.kanban__col--running');
  if (!col) return false;
  const dt = new DataTransfer();
  col.dispatchEvent(new DragEvent('dragover', { bubbles: true, cancelable: true, dataTransfer: dt }));
  col.dispatchEvent(new DragEvent('drop', { bubbles: true, cancelable: true, dataTransfer: dt }));
  return true;
});
await new Promise(r=>setTimeout(r,1200));
const status = picked ? (await (await fetch('http://127.0.0.1:4317/api/tasks')).json()).find(t=>t.id===picked)?.status : null;
console.log(JSON.stringify({ picked, dropped, status, errors }, null, 2));
await fetch('http://127.0.0.1:4317/api/demo/reset', { method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({confirm:'reset'}) });
await fetch('http://127.0.0.1:4317/api/demo/pause', { method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({paused:true}) });
await browser.close();
proc.kill();
if (status !== 'running' || errors.length) process.exitCode = 1;
