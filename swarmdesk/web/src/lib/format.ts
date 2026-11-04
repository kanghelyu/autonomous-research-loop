export function timeAgo(iso: string | null | undefined): string {
  if (!iso) return 'never';
  const then = new Date(iso).getTime();
  if (Number.isNaN(then)) return 'unknown';
  const seconds = Math.max(0, Math.round((Date.now() - then) / 1000));
  if (seconds < 10) return 'just now';
  if (seconds < 60) return `${seconds}s ago`;
  const minutes = Math.round(seconds / 60);
  if (minutes < 60) return `${minutes}m ago`;
  const hours = Math.round(minutes / 60);
  if (hours < 24) return `${hours}h ago`;
  const days = Math.round(hours / 24);
  if (days < 30) return `${days}d ago`;
  return new Date(iso).toLocaleDateString();
}

export function clockTime(iso: string): string {
  return new Date(iso).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
}

export function fmtNum(value: number | null | undefined): string {
  if (value == null || Number.isNaN(value)) return '0';
  if (Math.abs(value) >= 1_000_000) return `${(value / 1_000_000).toFixed(1)}M`;
  if (Math.abs(value) >= 1_000) return `${(value / 1_000).toFixed(1)}k`;
  return String(Math.round(value));
}

export function fmtCost(value: number): string {
  if (value >= 100) return `$${value.toFixed(0)}`;
  if (value >= 1) return `$${value.toFixed(2)}`;
  return `$${value.toFixed(3)}`;
}

export function fmtPct(value: number | null | undefined, digits = 0): string {
  if (value == null || Number.isNaN(value)) return '—';
  return `${(value * 100).toFixed(digits)}%`;
}

export function initials(name: string): string {
  const words = name.split(/[^A-Za-z0-9\u4e00-\u9fa5]+/).filter(Boolean);
  if (!words.length) return '??';
  if (words.length === 1) return words[0].slice(0, 2).toUpperCase();
  return (words[0][0] + words[1][0]).toUpperCase();
}

export function laneLabel(lane: string): string {
  return lane
    .split('-')
    .map((part) => part.charAt(0).toUpperCase() + part.slice(1))
    .join(' ');
}

export const KIND_COLOR: Record<string, string> = {
  codex: '#39d98a',
  qoder: '#5b9dff',
  dsh: '#b18cff',
  custom: '#ffc861',
  sim: '#8fa3bf',
};

export const STATUS_COLOR: Record<string, string> = {
  working: '#39d98a',
  running: '#39d98a',
  verified: '#39d98a',
  accept: '#39d98a',
  idle: '#8fa3bf',
  ready: '#5b9dff',
  backlog: '#64748b',
  reviewing: '#b18cff',
  review: '#b18cff',
  pending: '#ffc861',
  mismatch: '#ffc861',
  repair: '#ffc861',
  blocked: '#ff6b81',
  failing: '#ff6b81',
  reject: '#ff6b81',
  offline: '#475569',
  done: '#8fa3bf',
  check: '#5b9dff',
  checking: '#5b9dff',
};

export const STATUS_LABEL: Record<string, string> = {
  backlog: 'Backlog',
  ready: 'Ready',
  running: 'Running',
  review: 'In review',
  done: 'Done',
  blocked: 'Blocked',
  working: 'Working',
  reviewing: 'Reviewing',
  idle: 'Idle',
  offline: 'Offline',
  pending: 'Pending',
  checking: 'Checking',
  verified: 'Verified',
  mismatch: 'Mismatch',
  failing: 'Failing',
  accept: 'Accepted',
  repair: 'Repair',
  reject: 'Rejected',
};

export function relativeDate(iso: string): string {
  const date = new Date(iso);
  const today = new Date();
  const yesterday = new Date(Date.now() - 86_400_000);
  const sameDay = (a: Date, b: Date) => a.toDateString() === b.toDateString();
  if (sameDay(date, today)) return 'Today';
  if (sameDay(date, yesterday)) return 'Yesterday';
  return date.toLocaleDateString(undefined, { month: 'short', day: 'numeric' });
}

export function groupBy<T>(rows: T[], key: (row: T) => string): Record<string, T[]> {
  const out: Record<string, T[]> = {};
  for (const row of rows) {
    const k = key(row);
    (out[k] ||= []).push(row);
  }
  return out;
}

export function shortId(id: string | null | undefined): string {
  if (!id) return '—';
  return id.length > 12 ? id.slice(0, 12) : id;
}
