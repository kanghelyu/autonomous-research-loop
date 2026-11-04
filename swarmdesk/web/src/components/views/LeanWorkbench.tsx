import {
  AlertTriangle,
  ArrowRight,
  Check,
  CheckCircle2,
  ChevronDown,
  CircleSlash,
  FileCode2,
  FlaskConical,
  GitCompare,
  Loader2,
  Play,
  Plus,
  RefreshCw,
  Save,
  ScanLine,
  Send,
  ShieldCheck,
  Sparkles,
  Terminal,
  XCircle,
} from 'lucide-react';
import { useEffect, useMemo, useRef, useState } from 'react';
import { api } from '../../lib/api';
import { fmtPct, timeAgo } from '../../lib/format';
import { useStore } from '../../state/store';
import type { LeanDetail, LeanStatus, Review } from '../../types';
import type { Route } from '../../lib/routes';
import {
  Avatar,
  CopyButton,
  Empty,
  Modal,
  Panel,
  ScoreRing,
  Segmented,
  StatusDot,
  StatusPill,
} from '../ui';

const FILTERS: { value: 'all' | LeanStatus; label: string }[] = [
  { value: 'all', label: 'All' },
  { value: 'verified', label: 'Verified' },
  { value: 'mismatch', label: 'Mismatch' },
  { value: 'pending', label: 'Pending' },
  { value: 'failing', label: 'Failing' },
];

const STATUS_ICON: Record<string, React.ReactNode> = {
  verified: <CheckCircle2 size={15} />,
  mismatch: <GitCompare size={15} />,
  pending: <AlertTriangle size={15} />,
  failing: <XCircle size={15} />,
  checking: <Loader2 size={15} className="spin" />,
};

export function LeanWorkbench({
  param,
  onNavigate,
}: {
  param: string;
  onNavigate: (route: Route, param?: string) => void;
}) {
  const { state, mutate, toast, refresh } = useStore();
  const [filter, setFilter] = useState<'all' | LeanStatus>('all');
  const [query, setQuery] = useState('');
  const [detail, setDetail] = useState<LeanDetail | null>(null);
  const [loading, setLoading] = useState(false);
  const [checking, setChecking] = useState(false);
  const [nlDraft, setNlDraft] = useState('');
  const [leanDraft, setLeanDraft] = useState('');
  const [editingLean, setEditingLean] = useState(false);
  const [showDiff, setShowDiff] = useState(true);
  const [saving, setSaving] = useState(false);
  const [submitFor, setSubmitFor] = useState<'backtranslation' | null>(null);
  const [reviewComposer, setReviewComposer] = useState(false);
  const [verdictTarget, setVerdictTarget] = useState<{ review: Review; verdict: 'accept' | 'repair' | 'reject' } | null>(null);
  const scrollRef = useRef<HTMLDivElement>(null);

  const units = state?.leanUnits || [];
  const selectedId = param || units[0]?.id || '';
  const selected = units.find((unit) => unit.id === selectedId) || null;

  const filtered = useMemo(() => units.filter((unit) => {
    if (filter !== 'all' && unit.status !== filter) return false;
    if (query.trim()) {
      const text = `${unit.name} ${unit.statementNl} ${unit.id}`.toLowerCase();
      if (!text.includes(query.trim().toLowerCase())) return false;
    }
    return true;
  }), [units, filter, query]);

  const loadDetail = async (id: string) => {
    if (!id) return;
    setLoading(true);
    try {
      const next = await api.get<LeanDetail>(`/lean/${id}`);
      setDetail(next);
      setNlDraft(next.statementNl);
      setLeanDraft(next.statementLean);
    } catch (error) {
      toast(error instanceof Error ? error.message : 'Could not load unit', 'error');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (!selectedId) return;
    void loadDetail(selectedId);
    setEditingLean(false);
    setShowDiff(true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selectedId]);

  useEffect(() => {
    if (!selected) return;
    if (detail?.id === selected.id && detail.updatedAt !== selected.updatedAt) {
      void loadDetail(selected.id);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [selected?.updatedAt]);

  if (!state) return null;

  const threshold = Number(state.settings.fidelityThreshold ?? 0.9);
  const unit = detail && detail.id === selectedId ? detail : selected;
  const reviews = state.reviews.filter((review) => review.unitId === selectedId);
  const pendingReview = reviews.find((review) => review.verdict === 'pending');
  const task = state.tasks.find((row) => row.id === unit?.taskId);
  const errors = unit?.diagnostics.filter((row) => row.severity === 'error') || [];
  const warnings = unit?.diagnostics.filter((row) => row.severity === 'warning') || [];
  const kernelClean = Boolean(unit?.lastCheckedAt) && errors.length === 0 && unit?.status !== 'pending' && unit?.status !== 'failing';
  const fidelityOk = unit?.fidelity != null && unit.fidelity >= threshold;
  const dirty = Boolean(unit) && (nlDraft !== unit?.statementNl || leanDraft !== unit?.statementLean);

  const reviewAccepted = reviews.some((review) => review.verdict === 'accept');
  const automatedClear = kernelClean && fidelityOk;
  const gateClear = automatedClear && reviewAccepted;
  const gateRows = [
    { label: 'Kernel check clean', ok: kernelClean, detail: unit?.lastCheckedAt ? `checked ${timeAgo(unit.lastCheckedAt)}` : 'not checked yet' },
    { label: 'No deferred proof (sorry)', ok: unit?.status !== 'pending' && unit?.status !== 'failing', detail: warnings.length ? `${warnings.length} warning(s)` : 'no warnings' },
    { label: `Lexical fidelity ≥ ${fmtPct(threshold)}`, ok: fidelityOk, detail: unit?.fidelity == null ? 'not scored' : fmtPct(unit.fidelity) },
    { label: 'Independent review accepted', ok: reviews.some((review) => review.verdict === 'accept'), detail: pendingReview ? 'review pending' : 'no open acceptance' },
  ];

  const save = async () => {
    if (!unit || !dirty) return;
    setSaving(true);
    try {
      const body: Record<string, unknown> = { statementNl: nlDraft };
      if (leanDraft !== unit.statementLean) body.statementLean = leanDraft;
      await mutate(`/lean/${unit.id}`, 'PATCH', body);
      await loadDetail(unit.id);
      setEditingLean(false);
      toast(`${unit.name} saved${body.statementLean ? ' · re-run the kernel' : ''}`, 'success');
    } finally {
      setSaving(false);
    }
  };

  const runCheck = async () => {
    if (!unit) return;
    if (dirty) {
      toast('Save your edits before checking', 'warn');
      return;
    }
    setChecking(true);
    try {
      const result = await mutate<LeanDetail & { check: { durationMs: number } }>(`/lean/${unit.id}/check`, 'POST', {});
      await loadDetail(unit.id);
      toast(
        `${unit.name}: ${result.status} · ${result.check.durationMs} ms · ${result.diagnostics.length} diagnostic(s)`,
        result.status === 'verified' ? 'success' : result.status === 'mismatch' ? 'warn' : 'error',
      );
    } finally {
      setChecking(false);
    }
  };

  const requestBacktranslation = async () => {
    if (!unit) return;
    const taskRow = await mutate<{ id: string }>(`/lean/${unit.id}/backtranslation-request`, 'POST', {});
    toast(`Backtranslation job ${taskRow.id} created`, 'success');
  };

  const submitBacktranslation = async (text: string) => {
    if (!unit) return;
    await mutate(`/lean/${unit.id}/backtranslation`, 'POST', { text });
    await loadDetail(unit.id);
    setSubmitFor(null);
    toast('Backtranslation scored and attached', 'success');
  };

  const openReview = async (reviewerId: string, notes: string) => {
    if (!unit) return;
    await mutate('/reviews', 'POST', { unitId: unit.id, reviewerId, notes });
    setReviewComposer(false);
    toast('Review opened', 'success');
  };

  const recordVerdict = async (notes: string, override: boolean) => {
    if (!verdictTarget) return;
    try {
      await mutate(`/reviews/${verdictTarget.review.id}/verdict`, 'POST', {
        verdict: verdictTarget.verdict, notes, overrideFidelity: override,
      });
      await loadDetail(selectedId);
      setVerdictTarget(null);
      await refresh(true);
      toast(`Verdict recorded: ${verdictTarget.verdict}`, verdictTarget.verdict === 'accept' ? 'success' : 'warn');
    } catch {
      /* store already toasts */
    }
  };

  return (
    <div className="view view--lean">
      <div className="workbench">
        <aside className="unit-rail">
          <div className="unit-rail__head">
            <div>
              <span className="eyebrow">Formal units</span>
              <h2>Lean gate</h2>
            </div>
            <button type="button" className="icon-btn" onClick={() => void refresh(true)} aria-label="Refresh"><RefreshCw size={15} /></button>
          </div>
          <label className="search-field search-field--sm">
            <ScanLine size={14} />
            <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Find a unit…" />
          </label>
          <Segmented value={filter} options={FILTERS} onChange={setFilter} />
          <div className="unit-list">
            {filtered.map((row) => (
              <button
                type="button"
                key={row.id}
                className={`unit-row${row.id === selectedId ? ' is-active' : ''}`}
                onClick={() => onNavigate('lean', row.id)}
              >
                <span className="unit-row__icon" style={{ color: row.status === 'verified' ? '#39d98a' : row.status === 'failing' ? '#ff6b81' : row.status === 'mismatch' ? '#ffc861' : '#5b9dff' }}>
                  {STATUS_ICON[row.status] || <FlaskConical size={15} />}
                </span>
                <span className="unit-row__body">
                  <strong>{row.name}</strong>
                  <small>{row.id} · {row.lastCheckedAt ? `${row.diagnostics.length} diag` : 'unchecked'}</small>
                </span>
                <span className="unit-row__score">{row.fidelity == null ? '—' : fmtPct(row.fidelity)}</span>
              </button>
            ))}
            {!filtered.length && <Empty title="No units" hint="Change the filter." />}
          </div>
          <div className="unit-rail__foot">
            <span><i className="dot dot--green" /> {units.filter((row) => row.status === 'verified').length}</span>
            <span><i className="dot dot--amber" /> {units.filter((row) => row.status === 'mismatch').length}</span>
            <span><i className="dot dot--red" /> {units.filter((row) => row.status === 'failing').length}</span>
            <span><i className="dot dot--blue" /> {units.filter((row) => row.status === 'pending').length}</span>
          </div>
        </aside>

        <main className="workbench__main" ref={scrollRef}>
          {!unit && <Empty title="Select a unit" hint="The workbench opens the first unit by default." />}
          {unit && (
            <>
              <header className="unit-head">
                <div className="unit-head__title">
                  <div className="eyebrow">
                    <FlaskConical size={13} /> {unit.file}
                  </div>
                  <h1>{unit.name}</h1>
                  <div className="unit-head__meta">
                    <StatusPill status={unit.status} />
                    <span className="mono">{unit.id}</span>
                    {unit.hash && <span className="mono hash">#{unit.hash.slice(0, 12)}</span>}
                    {task && (
                      <button type="button" className="link-btn" onClick={() => onNavigate('missions', task.id)}>
                        {task.id} <ArrowRight size={12} />
                      </button>
                    )}
                  </div>
                </div>
                <div className="unit-head__actions">
                  {dirty && (
                    <button type="button" className="btn btn--primary" onClick={() => void save()} disabled={saving}>
                      <Save size={15} /> {saving ? 'Saving…' : 'Save edits'}
                    </button>
                  )}
                  <button type="button" className="btn" onClick={() => void runCheck()} disabled={checking}>
                    {checking ? <Loader2 size={15} className="spin" /> : <Play size={15} />} {checking ? 'Kernel running…' : 'Run kernel'}
                  </button>
                  <button type="button" className="btn btn--ghost" onClick={() => void requestBacktranslation()}>
                    <Send size={15} /> Request backtranslation
                  </button>
                </div>
              </header>

              <div className={`gate-banner gate-banner--${gateClear ? 'clear' : automatedClear ? 'review' : unit.status}`}>
                <div className="gate-banner__icon">
                  {gateClear || automatedClear ? <ShieldCheck size={20} /> : STATUS_ICON[unit.status]}
                </div>
                <div className="gate-banner__body">
                  <strong>
                    {gateClear
                      ? 'Gate clear: admitted after independent review'
                      : automatedClear
                        ? 'Automated checks clear — awaiting independent review'
                        : unit.status === 'failing'
                          ? 'Kernel rejects this statement'
                          : unit.status === 'pending'
                            ? 'Proof is deferred — the gate is not clear'
                            : unit.status === 'mismatch'
                              ? 'Language drift detected — repair the weaker side'
                              : 'Waiting for a kernel check and independent review'}
                  </strong>
                  <p>
                    {gateClear
                      ? 'Kernel, axioms, fidelity and an independent verdict all agree.'
                      : automatedClear
                        ? pendingReview
                          ? 'The reviewer has an open verdict. Admission waits for it.'
                          : 'Kernel, axioms and lexical fidelity passed. Open an independent review before admission.'
                        : errors.length
                          ? errors[0].message.split('\n')[0]
                          : !unit.lastCheckedAt
                            ? 'Run the kernel first; a statement without a diagnostic is not evidence.'
                            : !fidelityOk
                              ? `Lexical fidelity ${fmtPct(unit.fidelity)} sits below the ${fmtPct(threshold)} gate. Inspect the word diff before overriding.`
                              : pendingReview
                                ? 'An independent reviewer has an open verdict.'
                                : 'No independent review has been opened for this unit yet.'}
                  </p>
                </div>
                <div className="gate-banner__ring">
                  <ScoreRing value={unit.fidelity} threshold={threshold} size={58} />
                </div>
              </div>

              <div className="workbench-grid">
                <section className="code-pane">
                  <header className="pane-head">
                    <div>
                      <FileCode2 size={15} />
                      <strong>Lean 4</strong>
                      <span className="pane-head__hint">kernel source of truth</span>
                    </div>
                    <div className="pane-head__actions">
                      <CopyButton text={leanDraft} label="Copy" />
                      <button type="button" className="icon-btn" onClick={() => setEditingLean((value) => !value)} aria-label="Edit Lean" title="Edit Lean">
                        <Terminal size={14} />
                      </button>
                    </div>
                  </header>
                  {editingLean ? (
                    <textarea
                      className="code-editor"
                      value={leanDraft}
                      onChange={(event) => setLeanDraft(event.target.value)}
                      spellCheck={false}
                      rows={Math.min(24, leanDraft.split('\n').length + 4)}
                    />
                  ) : (
                    <div className="code-block">
                      {leanDraft.split('\n').map((line, index) => (
                        <div className="code-line" key={index}>
                          <span className="code-line__no">{index + 1}</span>
                          <code>{highlightLean(line)}</code>
                        </div>
                      ))}
                    </div>
                  )}
                  {editingLean && (
                    <p className="pane-warning"><AlertTriangle size={13} /> Editing the statement invalidates its hash and last kernel result.</p>
                  )}
                  <footer className="pane-foot">
                    <span>{detail?.source?.path ? detail.source.path.split(/[\\/]/).pop() : `${unit.id}.lean`}</span>
                    <span>{unit.lastCheckedAt ? `checked ${timeAgo(unit.lastCheckedAt)}` : 'never checked'}</span>
                  </footer>
                </section>

                <section className="nl-pane">
                  <header className="pane-head">
                    <div>
                      <Sparkles size={15} />
                      <strong>Natural language</strong>
                      <span className="pane-head__hint">authored claim</span>
                    </div>
                    {dirty && <span className="pane-head__dirty">unsaved</span>}
                  </header>
                  <textarea
                    className="nl-editor"
                    value={nlDraft}
                    onChange={(event) => setNlDraft(event.target.value)}
                    spellCheck={false}
                    rows={10}
                  />
                  <footer className="pane-foot">
                    <span>This is the prose the formal unit must match.</span>
                    <span>{nlDraft.trim().split(/\s+/).filter(Boolean).length} words</span>
                  </footer>
                </section>

                <section className="bt-pane">
                  <header className="pane-head">
                    <div>
                      <GitCompare size={15} />
                      <strong>Backtranslation</strong>
                      <span className="pane-head__hint">independent reconstruction</span>
                    </div>
                    <button type="button" className={`icon-btn${showDiff ? ' is-active' : ''}`} onClick={() => setShowDiff((value) => !value)} title="Toggle diff">
                      <GitCompare size={14} />
                    </button>
                  </header>
                  {unit.backtranslation ? (
                    <div className="bt-body">
                      {showDiff && detail?.diff ? (
                        <p className="diff-text">
                          {detail.diff.words.map((word, index) => (
                            <span key={index} className={`diff-word diff-word--${word.type}`}>{word.value}</span>
                          ))}
                        </p>
                      ) : (
                        <p className="bt-text">{unit.backtranslation}</p>
                      )}
                      <div className="bt-score">
                        <ScoreRing value={unit.fidelity} threshold={threshold} size={64} label="fidelity" />
                        <div>
                          <span className="eyebrow">lexical overlap</span>
                          <p>{unit.fidelity != null && unit.fidelity >= threshold ? 'Above the gate.' : 'Below the gate — inspect the red tokens.'}</p>
                          <small>Triage only. The independent review is authoritative.</small>
                        </div>
                      </div>
                    </div>
                  ) : (
                    <div className="bt-empty">
                      <GitCompare size={22} />
                      <p>No independent backtranslation yet.</p>
                      <button type="button" className="btn btn--sm" onClick={() => setSubmitFor('backtranslation')}>Submit one</button>
                    </div>
                  )}
                  <footer className="pane-foot">
                    <span>{unit.reviewerId ? `reviewer ${unit.reviewerId}` : 'no reviewer bound'}</span>
                    <button type="button" className="link-btn" onClick={() => setSubmitFor('backtranslation')}><Plus size={12} /> replace</button>
                  </footer>
                </section>
              </div>

              <div className="diagnostics-grid">
                <Panel
                  title="Kernel diagnostics"
                  hint={unit.lastCheckedAt ? `Lean ${state.server.lean.replace('Lean ', '')} · ${timeAgo(unit.lastCheckedAt)}` : 'No kernel result yet'}
                  action={<span className={`pill ${errors.length ? 'pill--red' : warnings.length ? 'pill--amber' : 'pill--green'}`}>{errors.length} errors · {warnings.length} warnings</span>}
                >
                  {unit.diagnostics.length ? (
                    <div className="diagnostics">
                      {unit.diagnostics.map((diagnostic, index) => (
                        <div key={index} className={`diagnostic diagnostic--${diagnostic.severity}`}>
                          <span className="diagnostic__severity">
                            {diagnostic.severity === 'error' ? <XCircle size={14} /> : diagnostic.severity === 'warning' ? <AlertTriangle size={14} /> : <CircleSlash size={14} />}
                            {diagnostic.severity}
                          </span>
                          <span className="diagnostic__where">{diagnostic.line}:{diagnostic.column}{diagnostic.code ? ` · ${diagnostic.code}` : ''}</span>
                          <pre>{diagnostic.message}</pre>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <div className="kernel-clean">
                      <CheckCircle2 size={20} />
                      <div>
                        <strong>{unit.lastCheckedAt ? 'Kernel accepted the declaration' : 'Not checked yet'}</strong>
                        <p>{unit.lastCheckedAt ? 'No errors or warnings were emitted. Axiom audit below.' : 'Press “Run kernel” to produce real evidence.'}</p>
                      </div>
                    </div>
                  )}
                  <div className="axioms">
                    <span className="eyebrow">Axiom audit</span>
                    {!unit.lastCheckedAt
                      ? <span className="pill pill--muted">not audited</span>
                      : unit.axioms.length
                        ? unit.axioms.map((axiom) => (
                          <span key={axiom} className={`pill ${axiom === 'sorryAx' ? 'pill--red' : 'pill--muted'}`}>{axiom}</span>
                        ))
                        : <span className="pill pill--green">no axioms</span>}
                  </div>
                </Panel>

                <Panel
                  title="Gate checklist"
                  hint="Automated checks before a human/independent verdict"
                  action={<span className={`pill ${gateClear ? 'pill--green' : 'pill--amber'}`}>{gateClear ? 'clear' : 'open'}</span>}
                >
                  <div className="gate-list">
                    {gateRows.map((row) => (
                      <div key={row.label} className={`gate-row${row.ok ? ' is-ok' : ''}`}>
                        <span className="gate-row__check">{row.ok ? <Check size={13} /> : <XCircle size={13} />}</span>
                        <span>{row.label}</span>
                        <em>{row.detail}</em>
                      </div>
                    ))}
                  </div>
                </Panel>
              </div>

              <Panel
                title="Review gate"
                hint="Independent backtranslation is the admission mechanism, not a formality"
                action={<button type="button" className="btn btn--sm" onClick={() => setReviewComposer(true)}><ShieldCheck size={14} /> Open review</button>}
              >
                <div className="review-list">
                  {reviews.map((review) => {
                    const reviewer = state.agents.find((agent) => agent.id === review.reviewerId);
                    return (
                      <div key={review.id} className={`review-row review-row--${review.verdict}`}>
                        <div className="review-row__who">
                          {reviewer ? <Avatar name={reviewer.name} kind={reviewer.kind} size={30} accent={reviewer.accent} /> : <span className="feed__system"><ShieldCheck size={14} /></span>}
                          <div>
                            <strong>{reviewer?.name || review.reviewerId || 'Unassigned'}</strong>
                            <small>{reviewer?.role || 'reviewer'} · {timeAgo(review.updatedAt)}</small>
                          </div>
                        </div>
                        <p>{review.notes || 'No notes recorded.'}</p>
                        <div className="review-row__actions">
                          <span className={`pill pill--${review.verdict === 'accept' ? 'green' : review.verdict === 'pending' ? 'amber' : review.verdict === 'reject' ? 'red' : 'amber'}`}>{review.verdict}</span>
                          {review.verdict === 'pending' && (
                            <div className="verdict-actions">
                              <button
                                type="button"
                                className="btn btn--xs btn--green"
                                disabled={unit.status === 'pending' || unit.status === 'failing' || errors.length > 0}
                                title={unit.status === 'pending' ? 'Blocked: proof still contains sorry' : unit.status === 'failing' ? 'Blocked: kernel diagnostics contain errors' : 'Accept this review'}
                                onClick={() => setVerdictTarget({ review, verdict: 'accept' })}
                              >Accept</button>
                              <button type="button" className="btn btn--xs" onClick={() => setVerdictTarget({ review, verdict: 'repair' })}>Repair</button>
                              <button type="button" className="btn btn--xs btn--danger" onClick={() => setVerdictTarget({ review, verdict: 'reject' })}>Reject</button>
                            </div>
                          )}
                        </div>
                      </div>
                    );
                  })}
                  {!reviews.length && <p className="muted">No review has been opened for this unit.</p>}
                </div>
              </Panel>
            </>
          )}
        </main>
      </div>

      {submitFor && unit && (
        <BacktranslationComposer
          unitName={unit.name}
          onClose={() => setSubmitFor(null)}
          onSubmit={submitBacktranslation}
        />
      )}
      {reviewComposer && (
        <ReviewComposer
          agents={state.agents}
          producerId={detail?.producerId || null}
          onClose={() => setReviewComposer(false)}
          onSubmit={openReview}
        />
      )}
      {verdictTarget && (
        <VerdictComposer
          review={verdictTarget.review}
          verdict={verdictTarget.verdict}
          fidelity={unit?.fidelity ?? null}
          threshold={threshold}
          onClose={() => setVerdictTarget(null)}
          onSubmit={recordVerdict}
        />
      )}
    </div>
  );
}

function highlightLean(line: string) {
  const parts = line.split(/(\btheorem\b|\blemma\b|\bdef\b|\bby\b|\brfl\b|\bsorry\b|#print axioms|Nat\.\w+|List\.\w+|[(){}[\]]|:=|→|∀)/g);
  return parts.map((part, index) => {
    let className = '';
    if (/^(theorem|lemma|def)$/.test(part)) className = 'tok-keyword';
    else if (part === 'by') className = 'tok-by';
    else if (part === 'sorry') className = 'tok-sorry';
    else if (/^(rfl|#print axioms|Nat\.\w+|List\.\w+)$/.test(part)) className = 'tok-builtin';
    else if (/^[(){}[\]]$/.test(part)) className = 'tok-punct';
    else if (/^(:=|→|∀)$/.test(part)) className = 'tok-op';
    return <span key={index} className={className}>{part}</span>;
  });
}

function BacktranslationComposer({
  unitName,
  onClose,
  onSubmit,
}: {
  unitName: string;
  onClose: () => void;
  onSubmit: (text: string) => Promise<void>;
}) {
  const [text, setText] = useState('');
  const [busy, setBusy] = useState(false);
  return (
    <Modal
      title={`Backtranslate ${unitName}`}
      subtitle="Reconstruct the meaning from the Lean statement before reading the authored prose."
      onClose={onClose}
      width={620}
    >
      <form className="form" onSubmit={async (event) => {
        event.preventDefault();
        if (!text.trim()) return;
        setBusy(true);
        try { await onSubmit(text.trim()); } finally { setBusy(false); }
      }}>
        <label>
          <span>Independent natural-language reconstruction</span>
          <textarea value={text} onChange={(event) => setText(event.target.value)} rows={6} autoFocus placeholder="For all natural numbers a and b, …" />
        </label>
        <p className="form-note"><ShieldCheck size={13} /> Blind reconstruction only. The server scores lexical overlap; an independent reviewer decides.</p>
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn--primary" disabled={busy || !text.trim()}>
            <Send size={15} /> {busy ? 'Submitting…' : 'Submit backtranslation'}
          </button>
        </footer>
      </form>
    </Modal>
  );
}

function ReviewComposer({
  agents,
  producerId,
  onClose,
  onSubmit,
}: {
  agents: { id: string; name: string; role: string; capabilities?: string[] }[];
  producerId?: string | null;
  onClose: () => void;
  onSubmit: (reviewerId: string, notes: string) => Promise<void>;
}) {
  const reviewers = agents.filter(
    (agent) => agent.id !== producerId && (agent.role.toLowerCase().includes('review') || agent.capabilities?.includes('adversarial-review')),
  );
  const fallback = agents.find((agent) => agent.id !== producerId);
  const [reviewerId, setReviewerId] = useState(reviewers[0]?.id || fallback?.id || '');
  const [notes, setNotes] = useState('');
  const [busy, setBusy] = useState(false);
  return (
    <Modal title="Open an independent review" subtitle="The reviewer must not be the producer of the statement." onClose={onClose}>
      <form className="form" onSubmit={async (event) => {
        event.preventDefault();
        if (!reviewerId) return;
        setBusy(true);
        try { await onSubmit(reviewerId, notes); } finally { setBusy(false); }
      }}>
        <label>
          <span>Reviewer</span>
          <select value={reviewerId} onChange={(event) => setReviewerId(event.target.value)}>
            {agents.map((agent) => (
              <option key={agent.id} value={agent.id} disabled={agent.id === producerId}>
                {agent.name} · {agent.role}{agent.id === producerId ? ' · producer (not independent)' : ''}
              </option>
            ))}
          </select>
        </label>
        <label>
          <span>Review brief</span>
          <textarea value={notes} onChange={(event) => setNotes(event.target.value)} rows={4} placeholder="What must the reviewer test? Name the shortcut that is closed." />
        </label>
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn--primary" disabled={busy || !reviewerId}>
            <ShieldCheck size={15} /> {busy ? 'Opening…' : 'Open review'}
          </button>
        </footer>
      </form>
    </Modal>
  );
}

function VerdictComposer({
  review,
  verdict,
  fidelity,
  threshold,
  onClose,
  onSubmit,
}: {
  review: Review;
  verdict: 'accept' | 'repair' | 'reject';
  fidelity: number | null;
  threshold: number;
  onClose: () => void;
  onSubmit: (notes: string, override: boolean) => Promise<void>;
}) {
  const [notes, setNotes] = useState(review.notes || '');
  const [override, setOverride] = useState(false);
  const [busy, setBusy] = useState(false);
  const belowGate = fidelity != null && fidelity < threshold;
  return (
    <Modal
      title={`Record ${verdict} verdict`}
      subtitle={`Review ${review.id} · fidelity ${fmtPct(fidelity)} · gate ${fmtPct(threshold)}`}
      onClose={onClose}
      width={620}
    >
      <form className="form" onSubmit={async (event) => {
        event.preventDefault();
        setBusy(true);
        try { await onSubmit(notes, override); } finally { setBusy(false); }
      }}>
        <label>
          <span>Verdict notes</span>
          <textarea value={notes} onChange={(event) => setNotes(event.target.value)} rows={5} autoFocus placeholder="Cite the diagnostic, the diff, or the exact side condition." />
        </label>
        {verdict === 'accept' && belowGate && (
          <label className="check-row">
            <input type="checkbox" checked={override} onChange={(event) => setOverride(event.target.checked)} />
            <span>
              <strong>Override the fidelity gate</strong>
              <small>Fidelity {fmtPct(fidelity)} is below {fmtPct(threshold)}. The override is recorded and visible to every agent.</small>
            </span>
          </label>
        )}
        {verdict === 'accept' && !belowGate && (
          <p className="form-note"><CheckCircle2 size={13} /> Accepting will mark the unit verified on the board.</p>
        )}
        <footer className="form__foot">
          <button type="button" className="btn btn--ghost" onClick={onClose}>Cancel</button>
          <button type="submit" className={`btn ${verdict === 'accept' ? 'btn--primary' : verdict === 'reject' ? 'btn--danger' : 'btn--amber'}`} disabled={busy}>
            {busy ? 'Recording…' : `Record ${verdict}`}
          </button>
        </footer>
      </form>
    </Modal>
  );
}
