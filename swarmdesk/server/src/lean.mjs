import { spawn, spawnSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import {
  DATA_DIR,
  db,
  emitEvent,
  nowIso,
  getSetting,
  toLeanUnit,
} from './db.mjs';
import { similarity } from './text.mjs';

const LEAN_DIR = path.join(DATA_DIR, 'lean');
fs.mkdirSync(LEAN_DIR, { recursive: true });

let chain = Promise.resolve();

export function leanAvailable() {
  const mode = getSetting('leanMode', 'file');
  if (mode === 'lake') {
    const root = getSetting('leanRoot', '');
    if (!root || !fs.existsSync(root)) {
      return { ok: false, bin: 'lake', mode, root, error: 'Lake root is not configured or does not exist' };
    }
    const probe = spawnSync('lake', ['--version'], { encoding: 'utf8', timeout: 15_000, cwd: root });
    if (probe.status !== 0) {
      return { ok: false, bin: 'lake', mode, root, error: probe.stderr || probe.error?.message || 'lake not found' };
    }
    const version = `${probe.stdout || ''}${probe.stderr || ''}`.trim().split('\n')[0];
    return { ok: true, bin: 'lake', mode, root, version: `lake env lean @ ${root} · ${version}` };
  }
  const bin = getSetting('leanBin', process.env.SWARMDESK_LEAN || 'lean');
  const probe = spawnSync(bin, ['--version'], { encoding: 'utf8', timeout: 10_000 });
  if (probe.status !== 0) return { ok: false, bin, mode, error: probe.stderr || probe.error?.message || 'not found' };
  return { ok: true, bin, mode, version: `${probe.stdout || ''}${probe.stderr || ''}`.trim().split('\n')[0] };
}

function theoremName(code) {
  const matches = [...String(code).matchAll(/\b(?:theorem|lemma|def)\s+([A-Za-z_][A-Za-z0-9_'.]*)/g)];
  return matches.length ? matches[matches.length - 1][1] : null;
}

const DIAG_RE = /^(.*?):(\d+):(\d+):\s*(error|warning|info|trace)(?:\(([^)]*)\))?:\s*(.*)$/;

export function parseLeanOutput(stdout, stderr) {
  const diagnostics = [];
  const axioms = new Set();
  let sawSorry = false;
  let current = null;
  const addAxioms = (list) => {
    for (const axiom of list.split(',')) {
      const name = axiom.trim();
      if (name) axioms.add(name);
    }
  };
  for (const line of `${stderr || ''}\n${stdout || ''}`.split(/\r?\n/)) {
    const match = line.match(DIAG_RE);
    if (match) {
      const [, , lineNo, column, severity, code, message] = match;
      current = {
        severity,
        line: Number(lineNo),
        column: Number(column),
        code: code || '',
        message: message.trim(),
      };
      diagnostics.push(current);
      if (severity === 'warning' && /sorry/i.test(message)) sawSorry = true;
      const axiomMatch = message.match(/depends on axioms:\s*\[([^\]]*)\]/);
      if (axiomMatch) addAxioms(axiomMatch[1]);
      if (/sorryAx/.test(message)) axioms.add('sorryAx');
      continue;
    }
    const bareAxioms = line.match(/'([^']+)' depends on axioms:\s*\[([^\]]*)\]/);
    if (bareAxioms) {
      addAxioms(bareAxioms[2]);
      current = null;
      continue;
    }
    if (/depends on axioms:\s*\[([^\]]*)\]/.test(line)) {
      const inline = line.match(/depends on axioms:\s*\[([^\]]*)\]/);
      addAxioms(inline[1]);
      current = null;
      continue;
    }
    if (/declaration uses [`'"]sorry[`'"]/.test(line)) sawSorry = true;
    if (!line.trim()) {
      current = null;
    } else if (current) {
      current.message += `\n${line.trimEnd()}`;
    }
  }
  return { diagnostics, axioms: [...axioms], sawSorry };
}

function leanInvocation(file) {
  if (getSetting('leanMode', 'file') === 'lake') {
    const root = getSetting('leanRoot', '');
    if (!root || !fs.existsSync(root)) return { error: 'lake mode is enabled but the Lake root is missing' };
    return { bin: 'lake', args: ['env', 'lean', file], cwd: root };
  }
  return { bin: getSetting('leanBin', process.env.SWARMDESK_LEAN || 'lean'), args: [file], cwd: LEAN_DIR };
}

function runLean(file, { timeoutMs = 120_000 } = {}) {
  return new Promise((resolve) => {
    const invocation = leanInvocation(file);
    const bin = invocation.bin || 'lean';
    const args = invocation.args || [];
    const started = Date.now();
    const child = spawn(bin, args, {
      cwd: invocation.cwd || LEAN_DIR,
      windowsHide: true,
      env: { ...process.env, LEAN_PATH: process.env.LEAN_PATH || '' },
    });
    let stdout = '';
    let stderr = '';
    let timedOut = false;
    const timer = setTimeout(() => {
      timedOut = true;
      child.kill('SIGKILL');
    }, timeoutMs);
    child.stdout.on('data', (chunk) => { stdout += chunk; });
    child.stderr.on('data', (chunk) => { stderr += chunk; });
    child.on('error', (error) => {
      clearTimeout(timer);
      resolve({
        ok: false, stdout, stderr: `${stderr}\n${error.message}`,
        durationMs: Date.now() - started, timedOut, spawnError: true,
      });
    });
    child.on('close', (code) => {
      clearTimeout(timer);
      resolve({
        ok: code === 0 && !timedOut,
        code,
        stdout,
        stderr: timedOut ? `${stderr}\nlean check timed out after ${timeoutMs}ms` : stderr,
        durationMs: Date.now() - started,
        timedOut,
      });
    });
  });
}

function enqueue(task) {
  const next = chain.then(task, task);
  chain = next.catch(() => {});
  return next;
}

export function checkUnit(unitId, { force = false } = {}) {
  return enqueue(async () => {
    const row = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId);
    if (!row) throw new Error(`unknown Lean unit ${unitId}`);
    const unit = toLeanUnit(row);
    const name = theoremName(unit.statementLean);
    const hash = crypto.createHash('sha256').update(unit.statementLean).digest('hex');
    const file = path.join(LEAN_DIR, `${unit.id.replace(/[^a-z0-9_-]/gi, '_')}-${hash.slice(0, 8)}.lean`);
    const audit = name ? `\n\n#print axioms ${name}\n` : '\n';
    fs.writeFileSync(file, `${unit.statementLean}\n${audit}`, 'utf8');

    db.prepare("UPDATE lean_units SET status = 'checking', updated_at = ? WHERE id = ?")
      .run(nowIso(), unitId);
    emitEvent('lean.checking', 'lean', { id: unitId, name: unit.name }, { silent: true });

    const result = await runLean(file);
    const parsed = parseLeanOutput(result.stdout, result.stderr);
    const threshold = Number(getSetting('fidelityThreshold', 0.9));
    let status = 'verified';
    if (parsed.diagnostics.some((d) => d.severity === 'error') || result.spawnError) status = 'failing';
    else if (parsed.sawSorry) status = 'pending';
    else if (unit.backtranslation && unit.fidelity != null && unit.fidelity < threshold) status = 'mismatch';
    if (result.timedOut) status = 'failing';

    db.prepare(
      `UPDATE lean_units SET status = ?, diagnostics = ?, axioms = ?, hash = ?,
         last_checked_at = ?, updated_at = ? WHERE id = ?`,
    ).run(
      status,
      JSON.stringify(parsed.diagnostics),
      JSON.stringify(parsed.axioms),
      hash,
      nowIso(),
      nowIso(),
      unitId,
    );
    const updated = toLeanUnit(db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId));
    emitEvent(status === 'verified' ? 'lean.verified' : 'lean.checked', 'lean', {
      id: unitId,
      name: unit.name,
      status,
      diagnostics: parsed.diagnostics.length,
      axioms: parsed.axioms,
      durationMs: result.durationMs,
      hash: hash.slice(0, 12),
    });
    return { ...updated, check: { durationMs: result.durationMs, exitCode: result.code ?? null } };
  });
}

export function checkAll({ onlyStale = true } = {}) {
  const units = db.prepare('SELECT * FROM lean_units ORDER BY created_at').all().map(toLeanUnit);
  const targets = onlyStale ? units.filter((u) => !u.lastCheckedAt) : units;
  return (async () => {
    const results = [];
    for (const unit of targets) {
      // checkUnit serialises itself; awaiting keeps memory flat on large sweeps
      // eslint-disable-next-line no-await-in-loop
      const result = await checkUnit(unit.id);
      results.push({ id: unit.id, status: result.status, diagnostics: result.diagnostics.length });
    }
    emitEvent('lean.sweep', 'mission', { checked: results.length });
    return results;
  })();
}

export function recomputeFidelity(unitId) {
  const row = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId);
  if (!row) throw new Error(`unknown Lean unit ${unitId}`);
  const unit = toLeanUnit(row);
  if (!unit.backtranslation) return unit;
  const fidelity = similarity(unit.statementNl, unit.backtranslation);
  const threshold = Number(getSetting('fidelityThreshold', 0.9));
  let status = unit.status;
  if (!['failing', 'pending', 'checking'].includes(status)) {
    status = fidelity < threshold ? 'mismatch' : 'verified';
  }
  db.prepare('UPDATE lean_units SET fidelity = ?, status = ?, updated_at = ? WHERE id = ?')
    .run(fidelity, status, nowIso(), unitId);
  emitEvent('lean.fidelity', 'lean', { id: unitId, name: unit.name, fidelity, status });
  return toLeanUnit(db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId));
}

export function submitBacktranslation(unitId, text, { agentId = null } = {}) {
  if (!text || !String(text).trim()) throw new Error('backtranslation text is required');
  const unitRow = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId);
  if (!unitRow) throw new Error(`unknown Lean unit ${unitId}`);
  const unit = toLeanUnit(unitRow);
  if (agentId) {
    const producer = unit.taskId
      ? db.prepare('SELECT assignee_id FROM tasks WHERE id = ?').get(unit.taskId)?.assignee_id
      : null;
    if (producer && producer === agentId) {
      throw new Error('the producer of this unit cannot submit an independent backtranslation');
    }
  }
  const fidelity = similarity(unit.statementNl, text);
  const threshold = Number(getSetting('fidelityThreshold', 0.9));
  let status = unit.status;
  if (!['failing', 'pending', 'checking'].includes(status)) {
    status = fidelity < threshold ? 'mismatch' : 'verified';
  }
  db.prepare(
    'UPDATE lean_units SET backtranslation = ?, fidelity = ?, status = ?, updated_at = ? WHERE id = ?',
  ).run(String(text).trim(), fidelity, status, nowIso(), unitId);
  db.prepare(
    `INSERT INTO messages (id, mission_id, agent_id, task_id, kind, body, created_at, meta)
     VALUES (?, ?, ?, ?, 'backtranslation', ?, ?, ?)`,
  ).run(
    `msg-${crypto.randomUUID().slice(0, 8)}`,
    'ms-atlas',
    agentId,
    unit.taskId,
    `Backtranslation for ${unit.name}: ${String(text).trim()}`,
    nowIso(),
    JSON.stringify({ unitId, fidelity }),
  );
  emitEvent('lean.backtranslation', 'lean', { id: unitId, name: unit.name, fidelity, agentId });
  return toLeanUnit(db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId));
}

export function readUnitFile(unitId) {
  const row = db.prepare('SELECT * FROM lean_units WHERE id = ?').get(unitId);
  if (!row) return null;
  const unit = toLeanUnit(row);
  const candidates = [
    path.join(LEAN_DIR, `${unit.id}-${(unit.hash || '').slice(0, 8)}.lean`),
    ...fs.existsSync(LEAN_DIR)
      ? fs.readdirSync(LEAN_DIR).filter((f) => f.startsWith(unit.id)).map((f) => path.join(LEAN_DIR, f))
      : [],
  ];
  for (const candidate of candidates) {
    if (candidate && fs.existsSync(candidate)) return { path: candidate, content: fs.readFileSync(candidate, 'utf8') };
  }
  return { path: null, content: `${unit.statementLean}\n` };
}
