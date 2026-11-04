import {
  ArrowRight,
  CheckCircle2,
  ClipboardCheck,
  GitCompare,
  History,
  ShieldCheck,
  Sparkles,
  XCircle,
} from 'lucide-react';
import { useState } from 'react';
import { fmtPct, laneLabel, timeAgo } from '../../lib/format';
import { useStore } from '../../state/store';
import type { Review, Verdict } from '../../types';
import type { Route } from '../../lib/routes';
import {
  Avatar,
  Empty,
  MetricCard,
  Modal,
  Panel,
  ScoreRing,
  Segmented,
  StatusPill,
} from '../ui';

const FILTERS: { value: 'all' | Verdict; label: string }[] = [
  { value: 'all', label: 'All' },
  { value: 'pending', label: 'Pending' },
  { value: 'accept', label: 'Accepted' },
  { value: 'repair', label: 'Repair' },
  { value: 'reject', label: 'Rejected' },
];

export function Reviews({ onNavigate }: { onNavigate: (route: Route, param?: string) => void }) {
  const { state, mutate, toast } = useStore();
  const [filter, setFilter] = useState<'all' | Verdict>('all');
  const [target, setTarget] = useState<{ review: Review; verdict: 'accept' | 'repair' | 'reject' } | null>(null);

  if (!state) return null;
  const threshold = Number(state.settings.fidelityThreshold ?? 0.9);
  const reviews = state.reviews;
  const pending = reviews.filter((row) => row.verdict === 'pending');
  const accepted = reviews.filter((row) => row.verdict === 'accept');
  const repair = reviews.filter((row) => row.verdict === 'repair');
  const rejected = reviews.filter((row) => row.verdict === 'reject');
  const rows = filter === 'all' ? reviews : reviews.filter((row) => row.verdict === filter);
  const acceptanceRate = reviews.length ? accepted.length / reviews.length : 0;

  const reviewers = [...new Set(reviews.map((row) => row.reviewerId).filter(Boolean))] as string[];

  const record = async (notes: string, override: boolean) => {
    if (!target) return;
    try {
      await mutate(`/reviews/${target.review.id}/verdict`, 'POST', {
        verdict: target.verdict, notes, overrideFidelity: override,
      });
      toast(`Verdict recorded: ${target.verdict}`, target.verdict === 'accept' ? 'success' : 'warn');
      setTarget(null);
    } catch {
      /* store toasts the refusal */
    }
  };

  return (
    <div className="view view--reviews">
      <div className="metric-grid metric-grid--4">
        <MetricCard label="Pending verdicts" value={pending.length} tone="amber" icon={<ClipboardCheck size={17} />} detail={<>oldest {pending.length ? timeAgo(pending[pending.length - 1].createdAt) : '—'}</>} />
        <MetricCard label="Accepted" value={accepted.length} tone="green" icon={<CheckCircle2 size={17} />} detail={<>{fmtPct(acceptanceRate)} acceptance rate</>} />
        <MetricCard label="Repair requested" value={repair.length} tone="violet" icon={<GitCompare size={17} />} detail="language-side drift, usually" />
        <MetricCard label="Rejected" value={rejected.length} tone="red" icon={<XCircle size={17} />} detail="kernel or statement-level defects" />
      </div>

      <div className="toolbar">
        <Segmented value={filter} options={FILTERS.map((row) => ({ ...row, count: row.value === 'all' ? reviews.length : reviews.filter((review) => review.verdict === row.value).length }))} onChange={setFilter} />
        <div className="toolbar__right">
          <span className="muted small">Gate {fmtPct(threshold)} · independent review is authoritative</span>
        </div>
      </div>

      <div className="grid grid--2-1">
        <div className="review-stack">
          {rows.map((review) => {
            const unit = state.leanUnits.find((row) => row.id === review.unitId);
            const reviewer = state.agents.find((agent) => agent.id === review.reviewerId);
            return (
              <article key={review.id} className={`review-card review-card--${review.verdict}`}>
                <header className="review-card__head">
                  <div className="review-card__unit">
                    <span className={`review-card__mark review-card__mark--${review.verdict}`}>
                      {review.verdict === 'accept' ? <CheckCircle2 size={18} /> : review.verdict === 'reject' ? <XCircle size={18} /> : review.verdict === 'pending' ? <ShieldCheck size={18} /> : <GitCompare size={18} />}
                    </span>
                    <div>
                      <strong>{unit?.name || review.unitId}</strong>
                      <small>{unit?.id} · {unit ? laneLabel(state.tasks.find((task) => task.id === unit.taskId)?.lane || 'lean') : 'lean'}</small>
                    </div>
                  </div>
                  <div className="review-card__score">
                    <ScoreRing value={review.fidelity} threshold={threshold} size={50} />
                  </div>
                </header>
                <p className="review-card__notes">{review.notes || 'No reviewer notes recorded.'}</p>
                <footer className="review-card__foot">
                  <div className="review-card__who">
                    {reviewer ? <Avatar name={reviewer.name} kind={reviewer.kind} size={24} accent={reviewer.accent} /> : <span className="feed__system"><ShieldCheck size={12} /></span>}
                    <span>{reviewer?.name || 'unassigned'}</span>
                    <time>{timeAgo(review.updatedAt)}</time>
                  </div>
                  <div className="review-card__actions">
                    <span className={`pill pill--${review.verdict === 'accept' ? 'green' : review.verdict === 'pending' ? 'amber' : 'red'}`}>{review.verdict}</span>
                    {review.verdict === 'pending' && (
                      <>
                        <button
                          type="button"
                          className="btn btn--xs btn--green"
                          disabled={!unit || unit.status === 'pending' || unit.status === 'failing' || unit.diagnostics.some((diagnostic) => diagnostic.severity === 'error')}
                          title={!unit ? 'No unit bound' : unit.status === 'pending' ? 'Blocked: proof still contains sorry' : unit.status === 'failing' ? 'Blocked: kernel errors' : 'Accept this review'}
                          onClick={() => setTarget({ review, verdict: 'accept' })}
                        >Accept</button>
                        <button type="button" className="btn btn--xs" onClick={() => setTarget({ review, verdict: 'repair' })}>Repair</button>
                        <button type="button" className="btn btn--xs btn--danger" onClick={() => setTarget({ review, verdict: 'reject' })}>Reject</button>
                      </>
                    )}
                    {unit && <button type="button" className="link-btn" onClick={() => onNavigate('lean', unit.id)}>Open unit <ArrowRight size={12} /></button>}
                  </div>
                </footer>
              </article>
            );
          })}
          {!rows.length && <Panel><Empty title="No reviews in this filter" hint="Open a review from the Lean workbench." /></Panel>}
        </div>

        <div className="review-side">
          <Panel title="Gate policy" hint="What must be true before a unit is admitted">
            <ol className="policy-list">
              <li><strong>Kernel first.</strong> A real Lean diagnostic, not a plan or a promise.</li>
              <li><strong>Axiom audit.</strong> <code>sorryAx</code> blocks admission even when Lean exits 0.</li>
              <li><strong>Independent backtranslation.</strong> The reviewer must not be the producer.</li>
              <li><strong>Fidelity or override.</strong> Below {fmtPct(threshold)} needs a written override that every agent can see.</li>
              <li><strong>Two-key rule.</strong> Automated gate + independent verdict, never one alone.</li>
            </ol>
          </Panel>

          <Panel title="Reviewer load" hint="Independence is capacity-aware">
            <div className="reviewer-load">
              {reviewers.map((id) => {
                const agent = state.agents.find((row) => row.id === id);
                const count = reviews.filter((row) => row.reviewerId === id).length;
                const open = reviews.filter((row) => row.reviewerId === id && row.verdict === 'pending').length;
                return (
                  <div key={id} className="reviewer-row">
                    {agent ? <Avatar name={agent.name} kind={agent.kind} size={28} accent={agent.accent} /> : <span className="feed__system"><ShieldCheck size={12} /></span>}
                    <div>
                      <strong>{agent?.name || id}</strong>
                      <small>{agent?.role || 'reviewer'}</small>
                    </div>
                    <span className="reviewer-row__count">{open} open</span>
                    <span className="reviewer-row__total">{count} total</span>
                  </div>
                );
              })}
              {!reviewers.length && <p className="muted">No reviewer activity yet.</p>}
            </div>
          </Panel>

          <Panel title="Admission shape" hint="Why the gate is not a formality">
            <div className="admission-diagram">
              <div><Sparkles size={15} /><span>Producer</span><em>writes Lean</em></div>
              <ArrowRight size={14} />
              <div><GitCompare size={15} /><span>Kernel</span><em>checks + axioms</em></div>
              <ArrowRight size={14} />
              <div><ShieldCheck size={15} /><span>Reviewer</span><em>backtranslates</em></div>
              <ArrowRight size={14} />
              <div className="is-final"><History size={15} /><span>Admitted</span><em>on the board</em></div>
            </div>
            <p className="muted small">No path skips a node. The same rule applies whether the producer is Codex, DSH or Qoder.</p>
          </Panel>
        </div>
      </div>

      <Panel title="Verdict history" hint="Every decision remains on the record" flush>
        <div className="history-table">
          <div className="history-table__head">
            <span>Unit</span><span>Reviewer</span><span>Verdict</span><span>Fidelity</span><span>Updated</span><span>Notes</span>
          </div>
          {reviews.map((review) => {
            const unit = state.leanUnits.find((row) => row.id === review.unitId);
            const reviewer = state.agents.find((agent) => agent.id === review.reviewerId);
            return (
              <div key={review.id} className="history-table__row">
                <button type="button" className="link-btn" onClick={() => unit && onNavigate('lean', unit.id)}>{unit?.name || review.unitId}</button>
                <span>{reviewer?.name || review.reviewerId || '—'}</span>
                <span className={`pill pill--${review.verdict === 'accept' ? 'green' : review.verdict === 'pending' ? 'amber' : 'red'}`}>{review.verdict}</span>
                <span>{fmtPct(review.fidelity)}</span>
                <span>{timeAgo(review.updatedAt)}</span>
                <span className="history-table__notes">{review.notes}</span>
              </div>
            );
          })}
        </div>
      </Panel>

      {target && (
        <VerdictModal
          review={target.review}
          verdict={target.verdict}
          unitName={state.leanUnits.find((row) => row.id === target.review.unitId)?.name || target.review.unitId || ''}
          fidelity={target.review.fidelity}
          threshold={threshold}
          onClose={() => setTarget(null)}
          onSubmit={record}
        />
      )}
    </div>
  );
}

function VerdictModal({
  review,
  verdict,
  unitName,
  fidelity,
  threshold,
  onClose,
  onSubmit,
}: {
  review: Review;
  verdict: 'accept' | 'repair' | 'reject';
  unitName: string;
  fidelity: number | null;
  threshold: number;
  onClose: () => void;
  onSubmit: (notes: string, override: boolean) => Promise<void>;
}) {
  const [notes, setNotes] = useState(review.notes || '');
  const [override, setOverride] = useState(false);
  const [busy, setBusy] = useState(false);
  const below = fidelity != null && fidelity < threshold;
  return (
    <Modal title={`Record ${verdict} verdict`} subtitle={`${unitName} · ${review.id} · fidelity ${fmtPct(fidelity)}`} onClose={onClose} width={600}>
      <form
        className="form"
        onSubmit={async (event) => {
          event.preventDefault();
          setBusy(true);
          try { await onSubmit(notes, override); } finally { setBusy(false); }
        }}
      >
        <label>
          <span>Verdict notes</span>
          <textarea value={notes} onChange={(event) => setNotes(event.target.value)} rows={5} autoFocus placeholder="Name the evidence and the exact repair, if any." />
        </label>
        {verdict === 'accept' && below && (
          <label className="check-row">
            <input type="checkbox" checked={override} onChange={(event) => setOverride(event.target.checked)} />
            <span>
              <strong>Override the fidelity gate</strong>
              <small>Below {fmtPct(threshold)}. The override is written to the board and every agent can see it.</small>
            </span>
          </label>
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
