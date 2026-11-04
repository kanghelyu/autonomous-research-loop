import {
  useEffect,
  useRef,
  useState,
  type CSSProperties,
  type ReactNode,
} from 'react';
import { Check, Copy, X } from 'lucide-react';
import { fmtPct, initials, KIND_COLOR, STATUS_COLOR, STATUS_LABEL } from '../lib/format';
import type { AgentKind, ToastTone } from '../types';

export function StatusDot({ status, pulse }: { status: string; pulse?: boolean }) {
  const color = STATUS_COLOR[status] || '#8fa3bf';
  const animate = pulse ?? ['working', 'running', 'checking', 'reviewing'].includes(status);
  return (
    <span
      className={`status-dot${animate ? ' is-pulsing' : ''}`}
      style={{ '--dot': color } as CSSProperties}
      aria-hidden
    />
  );
}

export function Pill({
  children,
  tone = 'muted',
  dot = false,
  className = '',
}: {
  children: ReactNode;
  tone?: string;
  dot?: boolean;
  className?: string;
}) {
  return (
    <span className={`pill pill--${tone} ${className}`.trim()}>
      {dot && <StatusDot status={tone} />}
      {children}
    </span>
  );
}

export function StatusPill({ status, label }: { status: string; label?: string }) {
  return (
    <span className={`pill pill--status pill--${status}`}>
      <StatusDot status={status} />
      {label || STATUS_LABEL[status] || status}
    </span>
  );
}

export function Avatar({
  name,
  kind,
  size = 34,
  accent,
}: {
  name: string;
  kind?: AgentKind | string;
  size?: number;
  accent?: string;
}) {
  const color = accent || KIND_COLOR[kind || 'custom'] || '#8fa3bf';
  return (
    <span
      className="avatar"
      style={{
        width: size,
        height: size,
        fontSize: Math.max(10, size * 0.34),
        '--avatar': color,
      } as CSSProperties}
      title={name}
    >
      {initials(name)}
    </span>
  );
}

export function Progress({
  value,
  tone = 'blue',
  thin = false,
}: {
  value: number;
  tone?: 'blue' | 'green' | 'violet' | 'amber' | 'red';
  thin?: boolean;
}) {
  const clamped = Math.max(0, Math.min(100, value || 0));
  return (
    <div className={`progress${thin ? ' progress--thin' : ''}`} role="progressbar" aria-valuenow={clamped} aria-valuemin={0} aria-valuemax={100}>
      <span className={`progress__fill progress__fill--${tone}`} style={{ width: `${clamped}%` }} />
    </div>
  );
}

export function Sparkline({
  values,
  color = '#5b9dff',
  width = 120,
  height = 32,
  fill = true,
}: {
  values: number[];
  color?: string;
  width?: number;
  height?: number;
  fill?: boolean;
}) {
  const data = values.length ? values : [0, 0];
  const max = Math.max(...data, 1);
  const min = Math.min(...data, 0);
  const span = Math.max(1, max - min);
  const points = data.map((value, index) => {
    const x = (index / Math.max(1, data.length - 1)) * (width - 2) + 1;
    const y = height - 3 - ((value - min) / span) * (height - 7);
    return [x, y] as const;
  });
  const line = points.map(([x, y], index) => `${index === 0 ? 'M' : 'L'}${x.toFixed(1)},${y.toFixed(1)}`).join(' ');
  const area = `${line} L${width - 1},${height} L1,${height} Z`;
  const id = `spark-${color.replace('#', '')}-${width}-${height}`;
  return (
    <svg width={width} height={height} viewBox={`0 0 ${width} ${height}`} className="sparkline" aria-hidden>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={color} stopOpacity="0.35" />
          <stop offset="100%" stopColor={color} stopOpacity="0" />
        </linearGradient>
      </defs>
      {fill && <path d={area} fill={`url(#${id})`} />}
      <path d={line} fill="none" stroke={color} strokeWidth="1.7" strokeLinejoin="round" strokeLinecap="round" />
    </svg>
  );
}

export function Panel({
  title,
  hint,
  action,
  children,
  className = '',
  flush = false,
}: {
  title?: string;
  hint?: string;
  action?: ReactNode;
  children: ReactNode;
  className?: string;
  flush?: boolean;
}) {
  return (
    <section className={`panel ${className}`.trim()}>
      {(title || action) && (
        <header className="panel__head">
          <div>
            {title && <h2 className="panel__title">{title}</h2>}
            {hint && <p className="panel__hint">{hint}</p>}
          </div>
          {action && <div className="panel__action">{action}</div>}
        </header>
      )}
      <div className={flush ? 'panel__body panel__body--flush' : 'panel__body'}>{children}</div>
    </section>
  );
}

export function MetricCard({
  label,
  value,
  suffix,
  detail,
  tone = 'blue',
  icon,
  children,
}: {
  label: string;
  value: ReactNode;
  suffix?: string;
  detail?: ReactNode;
  tone?: 'blue' | 'green' | 'violet' | 'amber' | 'red';
  icon?: ReactNode;
  children?: ReactNode;
}) {
  return (
    <div className={`metric metric--${tone}`}>
      <div className="metric__top">
        <span className="metric__label">{label}</span>
        {icon && <span className="metric__icon">{icon}</span>}
      </div>
      <div className="metric__value">
        {value}
        {suffix && <small>{suffix}</small>}
      </div>
      {detail && <div className="metric__detail">{detail}</div>}
      {children}
    </div>
  );
}

export function CopyButton({ text, label = 'Copy' }: { text: string; label?: string }) {
  const [copied, setCopied] = useState(false);
  const timer = useRef<number | null>(null);
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const area = document.createElement('textarea');
      area.value = text;
      document.body.appendChild(area);
      area.select();
      document.execCommand('copy');
      area.remove();
    }
    setCopied(true);
    if (timer.current) window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => setCopied(false), 1600);
  };
  useEffect(() => () => { if (timer.current) window.clearTimeout(timer.current); }, []);
  return (
    <button type="button" className={`copy-btn${copied ? ' is-copied' : ''}`} onClick={() => void copy()}>
      {copied ? <Check size={14} /> : <Copy size={14} />}
      {copied ? 'Copied' : label}
    </button>
  );
}

export function Modal({
  title,
  subtitle,
  children,
  onClose,
  width = 560,
}: {
  title: string;
  subtitle?: string;
  children: ReactNode;
  onClose: () => void;
  width?: number;
}) {
  useEffect(() => {
    const handler = (event: KeyboardEvent) => { if (event.key === 'Escape') onClose(); };
    document.addEventListener('keydown', handler);
    document.body.classList.add('no-scroll');
    return () => {
      document.removeEventListener('keydown', handler);
      document.body.classList.remove('no-scroll');
    };
  }, [onClose]);
  return (
    <div className="overlay" onMouseDown={(event) => { if (event.target === event.currentTarget) onClose(); }}>
      <div className="modal" style={{ maxWidth: width }} role="dialog" aria-modal aria-label={title}>
        <header className="modal__head">
          <div>
            <h2>{title}</h2>
            {subtitle && <p>{subtitle}</p>}
          </div>
          <button type="button" className="icon-btn" onClick={onClose} aria-label="Close"><X size={18} /></button>
        </header>
        <div className="modal__body">{children}</div>
      </div>
    </div>
  );
}

export function Drawer({
  title,
  subtitle,
  children,
  onClose,
  width = 460,
}: {
  title: ReactNode;
  subtitle?: ReactNode;
  children: ReactNode;
  onClose: () => void;
  width?: number;
}) {
  useEffect(() => {
    const handler = (event: KeyboardEvent) => { if (event.key === 'Escape') onClose(); };
    document.addEventListener('keydown', handler);
    return () => document.removeEventListener('keydown', handler);
  }, [onClose]);
  return (
    <div className="overlay overlay--drawer" onMouseDown={(event) => { if (event.target === event.currentTarget) onClose(); }}>
      <aside className="drawer" style={{ maxWidth: width }} role="dialog" aria-modal>
        <header className="drawer__head">
          <div>
            <h2>{title}</h2>
            {subtitle && <div className="drawer__sub">{subtitle}</div>}
          </div>
          <button type="button" className="icon-btn" onClick={onClose} aria-label="Close"><X size={18} /></button>
        </header>
        <div className="drawer__body">{children}</div>
      </aside>
    </div>
  );
}

export function Empty({ title, hint, action }: { title: string; hint?: string; action?: ReactNode }) {
  return (
    <div className="empty">
      <div className="empty__mark" aria-hidden />
      <h3>{title}</h3>
      {hint && <p>{hint}</p>}
      {action}
    </div>
  );
}

export function Segmented<T extends string>({
  value,
  options,
  onChange,
}: {
  value: T;
  options: { value: T; label: string; count?: number }[];
  onChange: (value: T) => void;
}) {
  return (
    <div className="segmented" role="tablist">
      {options.map((option) => (
        <button
          key={option.value}
          type="button"
          role="tab"
          aria-selected={value === option.value}
          className={value === option.value ? 'is-active' : ''}
          onClick={() => onChange(option.value)}
        >
          {option.label}
          {option.count != null && <em>{option.count}</em>}
        </button>
      ))}
    </div>
  );
}

export function Toggle({
  checked,
  onChange,
  label,
  hint,
  disabled,
}: {
  checked: boolean;
  onChange: (checked: boolean) => void;
  label: string;
  hint?: string;
  disabled?: boolean;
}) {
  return (
    <label className={`toggle-row${disabled ? ' is-disabled' : ''}`}>
      <span>
        <strong>{label}</strong>
        {hint && <small>{hint}</small>}
      </span>
      <button
        type="button"
        role="switch"
        aria-checked={checked}
        className={`toggle${checked ? ' is-on' : ''}`}
        onClick={() => onChange(!checked)}
        disabled={disabled}
      >
        <span />
      </button>
    </label>
  );
}

export function ScoreRing({
  value,
  threshold = 0.9,
  size = 74,
  label,
}: {
  value: number | null;
  threshold?: number;
  size?: number;
  label?: string;
}) {
  const score = value ?? 0;
  const color = value == null ? '#475569' : score >= threshold ? '#39d98a' : score >= 0.75 ? '#ffc861' : '#ff6b81';
  const radius = (size - 10) / 2;
  const circumference = 2 * Math.PI * radius;
  const dash = circumference * Math.max(0, Math.min(1, score));
  return (
    <div className="score-ring" style={{ width: size, height: size }}>
      <svg width={size} height={size} aria-hidden>
        <circle cx={size / 2} cy={size / 2} r={radius} stroke="rgba(255,255,255,0.08)" strokeWidth="6" fill="none" />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          stroke={color}
          strokeWidth="6"
          fill="none"
          strokeDasharray={`${dash} ${circumference}`}
          strokeLinecap="round"
          transform={`rotate(-90 ${size / 2} ${size / 2})`}
        />
      </svg>
      <div className="score-ring__text">
        <strong style={{ color }}>{value == null ? '—' : fmtPct(value, 0)}</strong>
        {label && <span>{label}</span>}
      </div>
    </div>
  );
}

export function Toasts({
  toasts,
  dismiss,
}: {
  toasts: { id: number; text: string; tone: ToastTone }[];
  dismiss: (id: number) => void;
}) {
  return (
    <div className="toasts" aria-live="polite">
      {toasts.map((toast) => (
        <div key={toast.id} className={`toast toast--${toast.tone}`}>
          <span>{toast.text}</span>
          <button type="button" className="icon-btn" onClick={() => dismiss(toast.id)} aria-label="Dismiss">
            <X size={14} />
          </button>
        </div>
      ))}
    </div>
  );
}
