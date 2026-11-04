# SwarmDesk PRD and requirement map

Version 1.0 · local-first single-user control plane · 2026-11-04

## 1. Problem

Formal research with several coding agents fails in a predictable way. Each runtime sees only its own
window, so work is duplicated or silently diverges. A natural-language claim and its Lean statement
drift apart. A model reports "verified" without a kernel diagnostic. Nobody can tell which agent owns
which issue, what was actually proved, or whether the reviewer was independent.

SwarmDesk makes a shared board the source of truth. Qoder, Trae, WorkBuddy, DSH, Codex and any
MCP-capable client claim issues under a lease, execute them, and submit evidence. Lean checks and
independent backtranslations are gates on the board, not claims inside an agent transcript.

## 2. Users and jobs

| User | Job |
| --- | --- |
| Research lead | Turn a mission or PRD into a dependency graph, watch progress, change direction |
| Agent runtime | Find claimable work, claim it, report progress and evidence, ask for review |
| Producer agent | Submit a Lean unit and a natural-language statement |
| Reviewer / judge | Backtranslate independently, compare meaning, accept or send back for repair |
| Operator | Attach runtimes, scan existing sessions, launch apps, pause or reset the demo |

There is no multi-tenant administration. This is a local operator tool.

## 3. Goals

1. One board for heterogeneous agent software.
2. Enforced leases and producer/reviewer independence.
3. A real Lean kernel gate with diagnostics and axiom audits.
4. Visible NL ↔ Lean fidelity drift with an independent backtranslation workflow.
5. Scale to hundreds of issues and registered agents without losing the graph or the board.
6. One-click integration through MCP, REST and a CLI.

## 4. Non-goals

- Hosted multi-user service, authentication or tenant isolation.
- Creating or merging GitHub pull requests.
- Calling an LLM from the server. Judge and reviewer verdicts come from attached agents through the
  API; the server records and enforces them.
- A general theorem prover. Lean is the kernel; decomposition is human/agent planning.
- A vector-memory product. Long-horizon reuse is implemented as a local session registry plus an
  append-only event history.

## 5. Requirement map

Statuses: **Done** means usable and verified on this machine. **Boundary** means the control-plane
part is implemented but a named integration is deliberately outside the server.

| Requirement from the source discussion | Implementation | Evidence | Status |
| --- | --- | --- | --- |
| One dashboard for Qoder, Trae, WorkBuddy, DSH, Codex and similar software | Agent registry with runtime kind, lane, model, status; MCP/REST/CLI attachment; five runtime cards, launch presets and per-runtime snippets | 5/5 runtime cards detected; Qoder and Trae spawned live MCP children; 16 MCP tools; 132-agent board test | Done |
| Hundreds of agents and issues | Registration APIs, lane filters, search, kanban, three graph modes, plan importer | 126 imported issues + 120 extra agents; 188 tasks and 243 edges rendered with zero console errors | Done at board scale; real concurrent runtimes were not load-tested |
| Three hooks per agent | Claim, heartbeat, report. Optional messages and backtranslation/review tools | Lease integrity test refuses foreign and unclaimed reports | Done |
| Automatic running | Demo clock advances demo agents; real agents self-drive through MCP tools | Simulator ticks; demo never simulates Lean | Done |
| PRD/repository to 100+ issues with dependencies | Markdown plan import: headings become milestones, bullets become parallel issues, sections chain by dependency | UI import test: 8 items, 7 linked; API test: 126 items | Done for plan text; repository-to-issue ingestion is not included |
| Theorem / mission decomposition | Issues carry dependencies; milestones chain sections; task composer; drag and drop states | Dependency field, critical path and plan importer | Done |
| Agent count, progress, direction adjustment, dynamic graph | Live counts, progress, editable mission objective/brief/status, plan import, task editing, dependency graph | Mission adjust modal; full-board graph 188 nodes / 243 edges | Done |
| Lean preset and real kernel evidence | `lean` and `lake env lean` modes, Lean root, autocheck, diagnostics, statement hashes, `#print axioms` | 12-unit real sweep: 8 verified, 1 mismatch, 1 pending (`sorry`), 2 failing | Done |
| Small models / spend tokens on accuracy | Per-agent model field, heterogeneous seed models, real kernel and backtranslation gates, token and cost metrics | Model and cost visible per agent; gates block unsupported checks | Boundary: no automatic budget or model router |
| NL ↔ Lean fidelity | Mirrored NL/Lean pairs, word-level diff, lexical fidelity, threshold gate | Workbench diff and score; mismatch unit at 71.4%; threshold 90% | Done |
| Long-horizon memory, reuse and cost | Qoder/Codex/DSH session scan (metadata only), event timeline, messages, tokens and spend | 89 live sessions scanned with zero parse errors; events and cost panels | Boundary: registry and history, not semantic vector memory |
| Independent backtranslation workbench | Separate backtranslation job and text submission; producer excluded; word diff; independent verdict | Producer rejection tested through MCP and REST | Done |
| Agents submit PRs and review each other | Tasks record branch and PR URL; independent reviews; producer cannot review own unit | PR fields in card and drawer; independence checks | Boundary: records PRs, does not push or merge |
| AI judge such as Qwen3-27B | Seeded Qwen-Judge reviewer agent; any MCP agent can record a verdict | Review API and reviewer load; judge is a real agent identity | Boundary: no embedded model call |
| PKU sheaf and other domain presets | Mission, issues and Lean units are data; attach a domain by importing a plan and Lean sources | Seed mission and units; importer | Boundary: no built-in sheaf domain pack |

## 6. Functional specification

### 6.1 Shared board

- Mission fields: title, objective, brief, status, target.
- Task fields: title, description, lane, kind, status, priority, assignee, dependencies, issue
  number, branch, PR URL, progress, estimate, tags.
- Task states: `backlog`, `ready`, `running`, `review`, `blocked`, `done`.
- Lanes group work visually; the mission view filters by lane and free text.
- Every mutation emits an event; the browser receives WebSocket invalidation and refreshes.

### 6.2 Leases and independence

- A task must be claimed before it can be reported.
- Reporting on another agent's lease is refused with HTTP 409.
- A finished producer task can move to review; independent review is a separate object.
- The producer of a Lean unit cannot open the review or submit its own backtranslation.
- Reviewer selection for requested backtranslations excludes the producer and any bound reviewer.

### 6.3 Planning

- The plan importer accepts Markdown headings and bullets or numbered items.
- Each heading becomes a milestone issue. Bullets in a section depend on that milestone and therefore
  run in parallel with one another.
- The next section's milestone depends on the previous section's issues, capped at 12 dependencies.
- The importer caps a single import at 180 created issues and records an imported tag, a lane,
  issue numbers, and a branch name.

### 6.4 Lean gate

- Each Lean unit stores source, NL statement, backtranslation, fidelity, reviewer, producer task,
  diagnostics, axioms, statement hash and check time.
- `lean` mode runs the configured binary on a temporary file; `lake env lean` mode runs inside a Lake
  project root.
- Errors and warnings are parsed with continuation lines. `sorryAx` marks a unit pending, not
  verified. Fidelity below threshold marks a unit mismatch.
- The workbench distinguishes automated clearance from full gate clearance: an independent accepted
  review is still required.

### 6.5 Independent backtranslation and review

- Requesting a backtranslation creates a task/job assigned to an agent other than the producer.
- Submitting text computes a word diff and lexical fidelity against the NL statement.
- Fidelity is triage evidence, not proof of meaning. The review verdict is the semantic gate.
- Accept is disabled while the kernel reports errors, `sorry`, or the unit is failing/pending.

### 6.6 Visualization

- Overview: mission hero, live counts, agent mesh, throughput, fidelity, lane load, critical path.
- Missions: six-column kanban, lane tabs, search, dependency drawer, drag and drop, mission adjust.
- Graph: task dependencies, agent topology, proof ↔ review; active subgraph or full board.
- Lean workbench: unit rail, Lean/NL/backtranslation panes, word diff, diagnostics, axioms, gate.
- Reviews: queue, reviewer load, policy, accept/repair/reject.
- Activity: event timeline, handoffs, category filters.
- Connect: runtime detection, MCP snippets, settings, session scan/import, reset.

### 6.7 Integration and operations

- MCP stdio server exposes 16 tools over HTTP to the control plane.
- CLI supports overview, agents, tasks, claim, report, messages, Lean units and checks,
  backtranslation, reviews, heartbeat, session scan, agent creation and URL printing.
- Session scanners read local Qoder, Codex and DSH stores, up to 30 newest files per runtime.
- The process supervisor launches only local app presets and stops only processes it spawned.
- Settings cover demo mode, tick interval, concurrency, fidelity threshold, autocheck, auto-review,
  Lean binary, Lean mode and Lake root.

## 7. Acceptance evidence

Measured on this host (Windows, Node 24.20, Lean 4.35.0-rc2):

| Check | Result |
| --- | --- |
| Real Lean sweep | 8 verified, 1 mismatch, 1 pending, 2 failing; diagnostics and axioms populated |
| Lake + Mathlib | `lake env lean` verified on a Mathlib project; `import Mathlib` probe with zero axioms |
| Plan import via UI | 8 recognised items, 2 milestones, 7 dependency links, correct build/review kinds |
| Plan import via API | 126 created issues, 6 milestones, 125 linked items |
| Board scale | 126 plan cards fit with zero horizontal overflow; 132 agent cards; 188 tasks |
| Graph scale | 188 task nodes / 243 edges; 146 agent-topology nodes; zero console errors |
| Session scan | 89 real sessions stored across Qoder, DSH and Codex; zero parse errors (Connect shows 40 most recent) |
| UI regression | All routes, drawers, modals, palette, responsive widths; zero console errors |
| Workflow | Create → claim → report, backtranslation, review, import, drag; all pass |
| Lease integrity | Foreign and unclaimed reports refused with 409 |

The commands are listed in [DEMO.md](DEMO.md). The integration surface is documented in
[INTEGRATION.md](INTEGRATION.md).

## 8. Roadmap

1. Runtime concurrency test with several real MCP agents executing in parallel, including backpressure.
2. Optional judge adapter that calls a configured model but stores its verdict as a normal agent
   verdict with provenance.
3. Semantic memory: embed accepted units and retrieve related definitions before planning.
4. Git provider adapter to create branches and PRs from recorded task branch fields.
5. Repository ingestion: map files and symbols to issues with the same importer semantics.
6. Domain packs, including a sheaf formalization pack, as data-only presets.

## 9. Risks

- Lexical fidelity can look high while meaning drifts. The independent semantic verdict is therefore
  mandatory; the score must never be presented as proof of fidelity.
- Agent identity is local and not cryptographic. A trusted local operator is assumed.
- Lean checks prove the submitted statement, not that the statement matches the NL claim. That is the
  reason the review gate exists and cannot be replaced by a kernel pass.
- The demo board is simulated. It exercises real persistence, leases and UI paths, but it is not a
  throughput benchmark.
