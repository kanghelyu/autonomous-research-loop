# SwarmDesk

Local-first mission control for a swarm of heterogeneous coding agents. Qoder, Trae, WorkBuddy, DSH,
Codex and any MCP-capable client share one board: tasks are decomposed into a dependency graph,
claimed under lease, executed in parallel, checked by a real Lean kernel, backtranslated by an
independent agent, and only then admitted.

![Mission control](docs/assets/overview.png)

## Why this exists

The hard part of formal research with many agents is not raw generation; it is **fidelity over time**.
A natural-language claim and its Lean statement drift apart, definitions get reused with slightly
different meanings, and a model that verified a fact yesterday silently edits the statement today.
SwarmDesk makes the board — not any one agent window — the source of truth, and it makes language
drift visible before a unit can be accepted.

## What it does

- **One board for every runtime.** Qoder, Trae, WorkBuddy, DSH and Codex join over MCP, the REST API,
  or the `agentctl` CLI. Local Qoder, Codex and DSH session stores are scanned and can be imported as
  board agents; Trae and WorkBuddy attach through their MCP configuration.
- **Leases, not vibes.** A task must be claimed before it can be reported. Reporting on another
  agent's lease is refused. Heartbeats and stale-writer handling are built in.
- **Mission decomposition.** Issues carry dependencies; the desk computes the live DAG, critical path,
  lane load and progress. Drag a card to change state, adjust the mission direction, or import a
  Markdown plan: headings become milestones, bullets become parallel issues, and sections chain by
  dependency.
- **A real Lean gate.** Each unit is compiled with `lean` or `lake env lean`. Diagnostics, source
  positions, statement hashes, and a `#print axioms` audit are recorded. `sorryAx` blocks admission
  even when Lean exits zero.
- **Independent backtranslation.** A reviewer reconstructs the natural-language claim from the Lean
  statement. The server computes a word-level diff and lexical fidelity; an independent verdict is
  required. The producer cannot review its own unit or submit its own "independent" backtranslation.
- **Visual control.** Overview cockpit, agent mesh, kanban, three graph views (task dependencies,
  agent topology, proof ↔ review), Lean workbench, review gate, activity stream, command palette, and
  copy-paste connection snippets.

| Mission board | Lean workbench |
| --- | --- |
| ![Kanban](docs/assets/missions.png) | ![Lean workbench](docs/assets/lean.png) |

| Task dependency field | Agent topology |
| --- | --- |
| ![Graph](docs/assets/graph.png) | ![Agent topology](docs/assets/agent-topology.png) |

## Quick start

Requires **Node.js >= 22.5** (uses the built-in `node:sqlite`; tested on Node 24.20). Lean is
optional for the demo but required for real kernel checks.

```sh
cd swarmdesk
npm install
npm run build
npm start
```

Open <http://127.0.0.1:4317>. The server binds to `127.0.0.1` by default.

Development (Vite on 5173, API/WS on 4317 with proxy):

```sh
npm run dev
```

Useful scripts:

| Command | Purpose |
| --- | --- |
| `npm start` | Serve API, WebSocket and the built UI |
| `npm run dev` | Vite UI + watched server |
| `npm run seed` | Reset the demo database |
| `npm run scan` | Scan Qoder / Codex / DSH session stores |
| `npm run mcp` | Run the MCP stdio server |
| `npm run agentctl -- --help` | CLI for agents and hooks |
| `npm test` | Headless UI regression (requires the server) |
| `npm run test:flow` | Full UI workflow: create, claim, report, backtranslation, review, import |
| `npm run test:mcp` | MCP tools, lease integrity and independence checks |
| `npm run test:import` | Plan importer through the browser |
| `npm run test:scale` | 126 issues plus 120 extra agents on the board and graph |
| `npm run test:drag` | Drag a card between kanban columns |

## Connecting an agent

1. Register the agent in **Agents → Register agent** (or via `agentctl create-agent`).
2. Copy the MCP entry from **Connect → Attach the MCP server** into Qoder, Trae, WorkBuddy, DSH,
   Codex or another MCP client.
3. Set `SWARMDESK_AGENT_ID` in the MCP server environment so mutating tools act as that agent.
4. The agent can now `list_tasks`, `claim_task`, `report_task`, `check_lean`,
   `submit_backtranslation`, `open_review`, `record_verdict` and `heartbeat`.

Qoder CN, Trae CN, WorkBuddy, DSH and Codex are detected automatically when present and can be
launched from the Connect page. WorkBuddy and Codex may need a first launch to load their MCP
entries. Session scanning does not require the app to be launched by SwarmDesk.

See [docs/INTEGRATION.md](docs/INTEGRATION.md) for exact configs, the full tool/CLI/API surface, Lean
modes and hook recipes.

## Demo vs real

The seeded mission has 12 simulated agents, 62 dependency-linked issues and 12 Lean units. The demo
clock advances demo agents only; **Lean checks are never simulated**. Reset or pause the clock in the
sidebar or Connect page.

Session scanning reads the real local stores:

| Runtime | Path |
| --- | --- |
| Qoder | `~/.qoder-cn/projects/**/*.jsonl` |
| Codex | `~/.codex/sessions/**/rollout-*.jsonl` + `session_index.jsonl` |
| DSH | `~/.dsh/storages/session_projcache/sessions/*.json` |

Scanned sessions are metadata-only; transcript contents are not uploaded anywhere.

## Architecture

```
Browser (React 19 + React Flow + Recharts)
        │  REST /api + WebSocket /ws (invalidate events)
        ▼
Control plane (Express 5, Node 24)
        ├── SQLite (node:sqlite, WAL)      agents, tasks, lean_units, reviews, sessions, events
        ├── Lean runner                     lean <file> | lake env lean <file>
        ├── Session scanners                Qoder / Codex / DSH stores
        ├── Process supervisor              only processes it spawned; tree-kill on stop
        └── MCP stdio server + agentctl     same API, for agents and hooks
```

- **Server:** `server/src/` — `index.mjs`, `api.mjs`, `db.mjs`, `lean.mjs`, `sessions.mjs`,
  `supervisor.mjs`, `simulator.mjs`, `mcp-server.mjs`.
- **Web:** `web/src/` — eight views, shared UI primitives, a small store with WebSocket invalidation.
- **Data:** `data/swarmdesk.db`, generated Lean files under `data/lean/`, logs under `data/logs/`.
  Everything is local and gitignored.

## Verification performed

- Real Lean 4.35 sweep of all 12 units: 8 verified, 1 lexical mismatch, 1 pending (`sorry`), 2
  failing; real diagnostics and axiom audits populated from Lean.
- `lake env lean` with Mathlib verified on a Mathlib Lake root (1.77 s per unit), plus a direct
  `import Mathlib` probe with zero axioms.
- 89 live sessions imported across Qoder, Codex and DSH with zero parse errors (30 newest files per
  runtime; the Connect table shows the 40 most recent).
- Plan importer: 126 issues and 6 milestones from an 8 KB Markdown plan, 125 dependency links; the
  browser flow was verified separately with 8 items, 2 milestones and 7 links.
- Board scale: 188 tasks and 243 dependency edges rendered in Full board; 132 registered agents and
  146 agent-topology nodes; zero console errors, no horizontal overflow at 1600 px.
- Headless browser regression at 1600 / 1024 / 390 px: zero console errors; all routes, drawers,
  modals, mission adjust, palette and graph modes render.
- End-to-end UI flow: create issue → ready → running; request backtranslation (independent assignee
  verified); open review and record repair; scan and import a session; register an agent; drag a card
  between columns; import a plan.
- MCP flow with 16 tools: claim, report, producer-refused backtranslation and review, real kernel
  check, verdict, session scan, heartbeat. CLI `overview`, `lean`, `heartbeat` verified.
- Lease integrity: reporting on a foreign or unclaimed task is refused with 409.

## Limitations

- Single-user localhost tool; there is no authentication or multi-tenant isolation. Do not expose the
  port publicly.
- "Independent" is enforced by task assignment (producer ≠ reviewer/backtranslator), not by
  cryptographic identity. A malicious local process can still act as any agent id.
- PR fields (`branch`, `prUrl`) are recorded, not created; SwarmDesk does not push branches or merge
  GitHub PRs.
- The demo's 12 agents are simulated. The orchestration paths are real; board scale was tested with
  132 registered agents and 188 issues, but concurrent real-agent execution was not stress-tested.
- The plan importer consumes Markdown plan text, not a repository tree. Repository-to-issue ingestion
  and Git provider writes are integration points, not implemented here.
- The "sheaf" framing and any model-preset/plugin packaging from the source discussion are not
  implemented as formal machinery here; what is implemented is the shared-board control plane,
  fidelity gate and visualization.
- MCP clients launch the stdio server themselves; the Connect snippets therefore contain an absolute
  path to `server/src/mcp-server.mjs`.
- Trae and WorkBuddy attach over MCP, but session scanning currently covers only the Qoder, Codex and
  DSH stores.

## Docs

- [PRD and requirement mapping](docs/PRD.md)
- [Integration guide (MCP, CLI, API, hooks, Lean)](docs/INTEGRATION.md)
- [Demo runbook](docs/DEMO.md)
