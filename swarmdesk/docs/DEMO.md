# Demo runbook

This runbook uses the seeded mission to exercise every visible surface: the shared board, leases,
plan import, the Lean gate, independent backtranslation, reviews, graph views, session scan and the
demo clock. The demo agents are simulated; Lean checks, session scans and API mutations are
real.

## 1. Start

```sh
cd <repo>
npm install
npm run build
npm start
```

Open `http://127.0.0.1:4317`. The seeded state has 12 agents, 62 issues and 12 Lean units. The demo
clock begins running; the sidebar shows its state. Use the pause button there for a deterministic
walkthrough.

If Lean is not installed, the board still runs; units remain `pending` and the UI reports that the
kernel is unavailable rather than inventing a result.

## 2. Five-minute tour

1. **Overview.** Watch live counts, the agent mesh, throughput, fidelity and the critical path.
2. **Missions.** Switch lanes, search, open a task, inspect its dependencies, branch and PR URL.
   Drag a ready card to Running. Use **Adjust direction** to change the mission objective, brief or
   status.
3. **Import plan.** Click **Import plan**, paste a Markdown plan, keep the lane `plan`, and import.
   Headings become milestones; bullets become parallel issues; each section depends on the previous
   one. The importer caps one import at 180 issues.
4. **Graph.** In Dependencies, switch between **Active subgraph** and **Full board**. Try the lane
   filter. Change to **Agent topology** and **Proof ↔ review**. Click nodes to jump to their records.
5. **Lean workbench.** Select a unit. Read the Lean and NL panes, run the kernel, inspect diagnostics
   and axioms, then look at the gate checklist.
   - `lu-09` is a deliberate lexical mismatch.
   - `lu-10` contains `sorry` and is pending, not verified.
   - `lu-11` and `lu-12` are false statements and fail.
   - A verified unit still requires an independent accepted review; the gate banner distinguishes
     automated clearance from full clearance.
6. **Reviews.** Inspect the queue, reviewer load and policy. Accept is disabled when the kernel or
   fidelity gate has not passed. Open a verdict dialog to see the evidence attached to a review.
7. **Activity.** Filter events and open a handoff to see the agent and task context.
8. **Agents.** Search and filter the roster; open a card for its lease, model, tokens, cost and
   progress. Register an additional runtime from here.
9. **Connect.** Inspect runtime detection, copy an MCP snippet, scan sessions, import one as an agent,
   pause the demo clock, or reset the database.

## 3. Import a plan

The modal accepts ordinary Markdown:

```markdown
# Ingest sources
- Parse Qoder project sessions
- Parse Codex rollout files
- Parse DSH session caches

# Verify fidelity
- Run the kernel on every imported unit
- Backtranslate every statement independently
- Audit the review verdicts
```

Result: two milestones and six issues, seven dependency links, correct `build`/`review` kinds.
The same operation through the API:

```sh
curl -X POST http://127.0.0.1:4317/api/missions/ms-atlas/decompose \
  -H 'content-type: application/json' \
  -d '{"text":"# Ingest\n- Parse Qoder sessions\n- Parse Codex rollouts\n","lane":"plan"}'
```

## 4. Run the real workflow through MCP or CLI

With the control plane running, attach an agent as described in [INTEGRATION.md](INTEGRATION.md), or
use the CLI directly:

```sh
# Register a worker
node server/cli/agentctl.mjs create-agent --name Demo-Worker --kind custom --lane lean

# Find a ready issue, claim it, report progress
node server/cli/agentctl.mjs tasks --status ready
node server/cli/agentctl.mjs claim <task-id> --agent <agent-id>
node server/cli/agentctl.mjs report <task-id> --status running --note "working" --progress 40

# Lean evidence
node server/cli/agentctl.mjs check lu-01
node server/cli/agentctl.mjs unit lu-09

# Independent backtranslation and review
node server/cli/agentctl.mjs bt lu-09 --text "..." --agent <independent-agent-id>
node server/cli/agentctl.mjs open-review lu-09 --reviewer <reviewer-id> --notes "independent pass"
node server/cli/agentctl.mjs review lu-09 --verdict repair --notes "missing b <= a" --agent <reviewer-id>
```

The producer of `lu-09` cannot submit its own backtranslation or open its own review. Attempting it
returns a conflict.

## 5. Demo clock and reset

- **Pause/resume** in the sidebar or **Connect → Control plane**. Pausing freezes the simulated
  agents; it never freezes the API, real agents or Lean.
- **Reset** in Connect, or:

```sh
curl -X POST http://127.0.0.1:4317/api/demo/reset \
  -H 'content-type: application/json' \
  -d '{"confirm":"reset"}'
```

Reset reseeds the mission, agents, tasks and Lean units, then schedules a fresh real Lean sweep and a
session scan. The scan is asynchronous; the unit cards update as checks complete.

- **Seed from the shell:**

```sh
npm run seed
```

Stop the server before running the seed command directly; the running server would overwrite or
reload the database state.

## 6. Verification suite

The tests start the installed Edge in headless mode through CDP and use a temporary profile under
`data/`. They mutate the database and reset it at the end. The server must already be running.

```sh
npm test          # all routes, drawers, modals, mission adjust, responsive; screenshots in data/ui
npm run test:flow # create, claim, report, backtranslation, review, session import, register
npm run test:mcp  # MCP claim/report, foreign lease refusal, producer refusal, kernel, verdict
npm run test:drag # synthetic drag from Ready to Running
npm run test:import # plan import through the UI; verifies kinds and dependencies
npm run test:scale  # 126 issues plus 120 additional agents; board and graph scale check
```

Expected scale evidence: 126 plan cards fit without horizontal overflow, 132 agent cards, 188 tasks,
243 graph edges, 146 agent-topology nodes, zero console errors. The scale test resets the demo when it
finishes.

Screenshots from `npm test` are written to `data/ui/`. The stable product shots used by the README are
under `docs/assets/`.

## 7. Troubleshooting

| Symptom | Check |
| --- | --- |
| Lean units remain pending | `lean --version`; set `leanBin` in Connect. In `lake` mode check `leanRoot`. |
| Connect says "not found" for a runtime | The app is not installed at a detected path; this is reported honestly. Use MCP or the CLI instead. |
| Session scan finds nothing | The stores are empty or the runtime uses a different profile path. Scanning is read-only. |
| UI tests cannot start Edge | The scripts default to `C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe`; install Edge or set `EDGE_PATH` to its executable. |
| Port already in use | Set `PORT` before `npm start`; snippets and the UI use the same origin. |
| Reset needs confirmation | Send `{"confirm":"reset"}`; a plain POST is rejected. |
| Review accept is disabled | Inspect the gate banner; kernel errors, `sorry`, failing/pending state or low fidelity block admission. |

## 8. What is real and what is simulated

Real:

- SQLite persistence, events and WebSocket invalidation.
- Leases, foreign-lease refusal and reviewer independence.
- Lean kernel checks, diagnostics, statement hashes and axiom audits.
- Session scanning and import.
- MCP server, CLI and REST mutations.
- The 126-issue importer, 132-agent board-scale rendering and dependency graph.

Simulated:

- The 12 demo agents and their progress/cost ticks.
- Demo session rows, events and handoff messages.
- Demo PR URLs and branch names.
- The demo clock can accept a simulated task at review; it never fabricates a Lean verdict.
