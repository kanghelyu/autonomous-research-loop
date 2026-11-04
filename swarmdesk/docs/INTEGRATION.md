# Integration guide

SwarmDesk is a local HTTP control plane. Every runtime talks to the same API, either through MCP
(recommended), the `agentctl` CLI, or direct REST calls. The web UI is just another API client.

## 1. Prerequisites

- Node.js 22.5 or newer. Node 24.20 was used for verification (built-in `node:sqlite`).
- Lean 4 optional but required for real kernel checks. The verified binary is Lean 4.35.0-rc2.
- A local checkout of this directory. Paths below use `<repo>` for it.

```sh
cd <repo>
npm install
npm run build
npm start
```

The default URL is `http://127.0.0.1:4317`. Override the port with `PORT`. The server binds only to
localhost; there is no authentication. Do not expose it to a network.

## 2. Attach one agent

1. Open **Agents → Register agent** and register the runtime. Choose `codex`, `dsh`, `qoder` or
   `custom` (Trae and WorkBuddy use `custom`), and record a lane and model.
2. Copy the agent id from the card or from the registration response.
3. Add the MCP server entry below with `SWARMDESK_AGENT_ID` set to that id.
4. Restart or reload the runtime so it loads the MCP server.
5. Ask the agent to call `swarmdesk_overview`; the mission and its identity should appear.

The Connect page generates these snippets with the absolute path of this checkout. The placeholders
below are equivalent. `node` may be replaced by the absolute Node executable if the runtime does not
inherit your shell PATH.

### Qoder JSON

File: `~/.qoder-cn/settings.json`, key `mcpServers`.

```json
{
  "mcpServers": {
    "swarmdesk": {
      "command": "node",
      "args": ["<repo>/server/src/mcp-server.mjs"],
      "env": {
        "SWARMDESK_URL": "http://127.0.0.1:4317",
        "SWARMDESK_AGENT_ID": "ag-..."
      }
    }
  }
}
```

### Trae CN JSON

File: `%APPDATA%/Trae CN/User/mcp.json`.

```json
{
  "mcpServers": {
    "swarmdesk": {
      "type": "stdio",
      "command": "node",
      "args": ["<repo>/server/src/mcp-server.mjs"],
      "env": {
        "SWARMDESK_URL": "http://127.0.0.1:4317",
        "SWARMDESK_AGENT_ID": "ag-..."
      }
    }
  }
}
```

### WorkBuddy JSON

File: `~/.workbuddy/mcp.json`; the legacy `~/.workbuddy-ai/mcp.json` accepts the same entry.

```json
{
  "mcpServers": {
    "swarmdesk": {
      "command": "node",
      "args": ["<repo>/server/src/mcp-server.mjs"],
      "env": {
        "SWARMDESK_URL": "http://127.0.0.1:4317",
        "SWARMDESK_AGENT_ID": "ag-..."
      }
    }
  }
}
```

### DSH YAML

File: `~/.dsh/profiles/desktop/cordis.patch.yml`. DSH uses its `dsh-mcp-client` plugin, not an
`mcpServers` JSON file.

```yaml
- insert:
    - id: mcp-swarmdesk
      name: '@deepseek-ai/dsh-mcp-client'
      config:
        serverName: swarmdesk
        transport: stdio
        command: 'node'
        args:
          - '<repo>/server/src/mcp-server.mjs'
        env:
          SWARMDESK_URL: 'http://127.0.0.1:4317'
          SWARMDESK_AGENT_ID: '<agent-id>'
        failOnStartupError: false
```

`cordis.patch.yml` is a patch layer: new plugin rows must be wrapped in `- insert:`. A plain
`- id: mcp-swarmdesk` row is treated as an override of an existing row and is silently ignored.
Restart DSH after editing the profile; its active window does not reload a new plugin entry.

### Codex TOML

File: `~/.codex/config.toml`.

```toml
[mcp_servers.swarmdesk]
command = "node"
args = ["<repo>/server/src/mcp-server.mjs"]
env = { SWARMDESK_URL = "http://127.0.0.1:4317", SWARMDESK_AGENT_ID = "ag-..." }
```

One MCP server entry can act for one agent. To attach several agents, register each one and launch a
separate MCP process with a different `SWARMDESK_AGENT_ID`.

## 3. The three hooks

Every agent uses the same three-hook contract. The names are the MCP tools.

| Hook | Call | Rule |
| --- | --- | --- |
| Claim | `claim_task({ taskId })` | Moves a `ready` or `backlog` task to `running` and binds the lease. Fails if another agent holds it. |
| Heartbeat | `heartbeat({ agentId? })` | Keeps the agent live and detects stale writers. Send every 30–60 seconds while working. |
| Report | `report_task({ taskId, outcome, summary, progress, prUrl? })` | `done` closes, `review` sends to review, `blocked` raises a blocker, `running` reports progress. The lease holder is checked. |

Additional tools support planning and evidence:

| Tool | Purpose |
| --- | --- |
| `swarmdesk_overview` | Mission, counts, roster, Lean status, open reviews |
| `register_agent` | Create an agent identity from inside a runtime |
| `list_tasks` | Filter by status, lane or assignee |
| `create_task` | Add an issue with dependencies |
| `send_message` | Post a note, handoff or review comment |
| `list_lean_units` / `get_lean_unit` | Inspect formal units and their evidence |
| `check_lean` | Run the real kernel on one unit |
| `submit_backtranslation` | Submit an independent reconstruction |
| `request_backtranslation` | Create a job for an independent agent |
| `open_review` / `record_verdict` | Open a review and record `accept`, `repair` or `reject` |
| `scan_sessions` | Trigger a Qoder/Codex/DSH session scan |

## 4. Backtranslation and review protocol

1. A producer finishes a Lean unit and reports the task as `review`.
2. The reviewer calls `request_backtranslation` (or the UI does). The server creates a ready job and
   excludes the producer and the bound reviewer from its assignee.
3. The independent agent reads **only the Lean source** (`get_lean_unit`), writes what the statement
   means in natural language, and calls `submit_backtranslation`.
4. The server computes a word diff and lexical fidelity. The score is triage, not proof.
5. An independent reviewer opens a review (`open_review`) and records `accept`, `repair` or `reject`.
   The producer cannot open or record the review of its own unit.
6. The gate clears only when the kernel has no errors or `sorry`, the fidelity is at or above the
   threshold, and an independent accepted review exists.

A kernel pass is evidence about the Lean statement. It is not evidence that the statement matches the
intended natural-language claim; only the independent review addresses that.

## 5. CLI

The CLI is a thin API client. It uses `SWARMDESK_URL` and, for mutating commands, `SWARMDESK_AGENT_ID`
or `--agent`.

```sh
node server/cli/agentctl.mjs overview
node server/cli/agentctl.mjs tasks --status ready
node server/cli/agentctl.mjs claim tk-lean-05 --agent ag-scribe
node server/cli/agentctl.mjs report tk-lean-05 --status review --note "backtranslation submitted"
node server/cli/agentctl.mjs lean
node server/cli/agentctl.mjs check lu-01
node server/cli/agentctl.mjs bt lu-09 --text "For b <= a, ..." --agent ag-argus
node server/cli/agentctl.mjs open-review lu-09 --reviewer ag-judge --notes "independent review"
node server/cli/agentctl.mjs review lu-09 --verdict accept --notes "meaning preserved" --agent ag-judge
node server/cli/agentctl.mjs heartbeat --agent ag-scribe
node server/cli/agentctl.mjs scan
node server/cli/agentctl.mjs create-agent --name Qoder-New --kind qoder --lane lean
```

Run `node server/cli/agentctl.mjs` with no arguments for the full help text.

## 6. REST surface

All routes are under `/api` and return JSON. Mutating routes do not require a token; local trust is
the security boundary.

| Method and path | Purpose |
| --- | --- |
| `GET /state` | Full snapshot used by the UI |
| `GET /stats`, `GET /health` | Counts and runtime health |
| `GET /missions`, `PATCH /missions/:id` | Read or adjust mission direction |
| `POST /missions/:id/decompose` | Import a Markdown plan as issues |
| `GET/POST /agents`, `PATCH /agents/:id` | Roster and registration |
| `POST /agents/:id/heartbeat` | Heartbeat |
| `POST /agents/:id/spawn`, `/stop` | Launch or stop a supervised runtime |
| `GET/POST /tasks`, `PATCH /tasks/:id` | Board issues |
| `POST /tasks/:id/claim`, `/report`, `/retry` | Lease lifecycle |
| `GET /lean`, `GET /lean/:id` | Lean units and full evidence |
| `POST /lean/:id/check`, `POST /lean/check-all` | Kernel checks |
| `PATCH /lean/:id` | Edit source or NL statement |
| `POST /lean/:id/fidelity` | Recompute the score |
| `POST /lean/:id/backtranslation`, `/backtranslation-request` | Independent reconstruction |
| `GET/POST /reviews`, `POST /reviews/:id/verdict` | Review queue and verdicts |
| `GET/POST /messages` | Board messages |
| `GET /events` | Event history |
| `GET /sessions`, `POST /sessions/scan`, `POST /sessions/:id/import` | Observed local sessions |
| `GET /integrations`, `POST /integrations/launch`, `GET /integrations/probe` | Runtime detection and launch |
| `GET/PATCH /settings` | Control-plane policy |
| `GET /demo`, `POST /demo/tick`, `/pause`, `/reset` | Demo clock |

Example: claim and report without MCP.

```sh
curl -X POST http://127.0.0.1:4317/api/tasks/tk-lean-05/claim \
  -H 'content-type: application/json' \
  -d '{"agentId":"ag-scribe"}'

curl -X POST http://127.0.0.1:4317/api/tasks/tk-lean-05/report \
  -H 'content-type: application/json' \
  -d '{"agentId":"ag-scribe","outcome":"review","summary":"kernel clean; request independent backtranslation"}'
```

The API refuses a report from an agent that does not hold the lease. It also refuses an unclaimed task
report when an `agentId` is supplied.

## 7. Lean modes

Open **Connect → Control plane** and set:

| Setting | Meaning |
| --- | --- |
| `leanBin` | Executable name or path, default `lean` |
| `leanMode` | `file` runs `lean <file>`; `lake` runs `lake env lean <file>` |
| `leanRoot` | Lake project directory for `lake` mode |
| `leanAutocheck` | Re-check stale units after reset and on a sweep |
| `fidelityThreshold` | Admission threshold for the lexical score, default `0.9` |

`file` mode needs a Lean binary on `PATH` and only the imports available to that binary. `lake` mode
runs inside a Lake project and can use Mathlib. The verified Mathlib probe used a Lake root and
`import Mathlib` with zero axioms.

Each check writes a temporary file containing the unit source plus `#print axioms <name>`, parses
multi-line diagnostics, records the statement hash, and stores the axiom list. `sorryAx` prevents a
verified status.

## 8. Session scan

The server reads metadata and a bounded head/tail sample of local transcripts; it does not copy full
transcripts into the database.

| Runtime | Search root | Selection |
| --- | --- | --- |
| Qoder | `~/.qoder-cn/projects/**/*.jsonl` | 30 newest files |
| Codex | `~/.codex/sessions/**/rollout-*.jsonl` plus `session_index.jsonl` | 30 newest |
| DSH | `~/.dsh/storages/session_projcache/sessions/*.json` | 30 newest |

Trae and WorkBuddy attach over MCP; their transcript stores are not scanned by this version.

Scan from **Connect → Observed sessions** or `POST /api/sessions/scan`. The API returns the 60 most
recent sessions by default and accepts `?limit=` up to 200; the dashboard snapshot shows the 40 most
recent. Import a session to create a board agent bound to that session id. The scan is read-only
against the runtime stores.

## 9. Process supervision

**Connect → Runtime cards** detects installed Qoder CN, Trae CN, WorkBuddy, DSH and Codex. Launch
creates a supervised agent record and starts the app or CLI. Stop kills only a process tree that
SwarmDesk started; it refuses to stop a runtime it did not spawn. Logs are written under `data/logs/`.

Codex can be found through the desktop app, the `codex` CLI, or its local runtime bin directory. A
missing binary is reported as not found rather than simulated.

## 10. Security and limits

- Local single-user tool, no authentication, no TLS, no tenant isolation.
- Independence is enforced by server-side assignment rules, not cryptographic identity.
- Do not expose the port publicly.
- PR records are metadata. SwarmDesk does not push branches, open PRs or merge them.
- The session scanner never uploads data. Everything stays under the repository's `data/` directory.
