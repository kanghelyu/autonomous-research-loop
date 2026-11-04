import {
  Background,
  BackgroundVariant,
  Controls,
  Handle,
  MarkerType,
  MiniMap,
  Position,
  ReactFlow,
  type Edge,
  type Node,
  type NodeProps,
} from '@xyflow/react';
import dagre from 'dagre';
import { GitBranch, Network, ShieldCheck, Sparkles } from 'lucide-react';
import { useMemo, useState } from 'react';
import { laneLabel, STATUS_COLOR } from '../../lib/format';
import { useStore } from '../../state/store';
import type { Route } from '../../lib/routes';
import { Segmented } from '../ui';

type GraphMode = 'tasks' | 'agents' | 'proofs';

type SwarmData = {
  label: string;
  meta: string;
  status: string;
  kind: 'task' | 'agent' | 'unit' | 'lane' | 'mission';
  progress?: number;
  accent?: string;
  detail?: string;
};

type SwarmNode = Node<SwarmData, 'swarm'>;
type DraftNode = { id: string; type: 'swarm'; data: SwarmData };

const NODE_SIZE: Record<GraphMode, { width: number; height: number }> = {
  tasks: { width: 214, height: 88 },
  agents: { width: 214, height: 82 },
  proofs: { width: 214, height: 90 },
};

function SwarmNodeView({ data }: NodeProps<SwarmNode>) {
  const color = data.accent || STATUS_COLOR[data.status] || '#5b9dff';
  return (
    <div className={`flow-node flow-node--${data.kind}`} style={{ '--accent': color } as React.CSSProperties}>
      <Handle type="target" position={Position.Left} />
      <div className="flow-node__top">
        <span className="flow-node__dot" />
        <span className="flow-node__kind">{data.kind}</span>
        <em>{data.status}</em>
      </div>
      <strong>{data.label}</strong>
      <div className="flow-node__meta">
        <span>{data.meta}</span>
        {data.progress != null && <span>{Math.round(data.progress)}%</span>}
      </div>
      {data.progress != null && (
        <span className="flow-node__bar"><i style={{ width: `${data.progress}%`, background: color }} /></span>
      )}
      <Handle type="source" position={Position.Right} />
    </div>
  );
}

const nodeTypes = { swarm: SwarmNodeView };

function layout(nodes: DraftNode[], edges: Edge[], mode: GraphMode): SwarmNode[] {
  const graph = new dagre.graphlib.Graph();
  graph.setDefaultEdgeLabel(() => ({}));
  graph.setGraph({ rankdir: 'LR', nodesep: mode === 'agents' ? 18 : 20, ranksep: mode === 'proofs' ? 96 : 62, marginx: 20, marginy: 20 });
  const size = NODE_SIZE[mode];
  for (const node of nodes) {
    const height = node.data.kind === 'mission' ? 100 : node.data.kind === 'lane' ? 64 : size.height;
    graph.setNode(node.id, { width: size.width, height });
  }
  for (const edge of edges) graph.setEdge(edge.source, edge.target);
  dagre.layout(graph);
  return nodes.map((node) => {
    const point = graph.node(node.id);
    const height = node.data.kind === 'mission' ? 100 : node.data.kind === 'lane' ? 64 : size.height;
    return {
      ...node,
      position: { x: (point?.x || 0) - size.width / 2, y: (point?.y || 0) - height / 2 },
      sourcePosition: Position.Right,
      targetPosition: Position.Left,
    };
  });
}

export function GraphView({ onNavigate }: { onNavigate: (route: Route, param?: string) => void }) {
  const { state } = useStore();
  const [mode, setMode] = useState<GraphMode>('tasks');
  const [lane, setLane] = useState('all');
  const [activeOnly, setActiveOnly] = useState(true);

  const tasks = state?.tasks || [];
  const agents = state?.agents || [];
  const units = state?.leanUnits || [];
  const lanes = useMemo(() => [...new Set(tasks.map((task) => task.lane))], [tasks]);

  const { nodes, edges, stats } = useMemo(() => {
    if (!state) return { nodes: [] as SwarmNode[], edges: [] as Edge[], stats: [] as { label: string; value: number; color: string }[] };

    if (mode === 'tasks') {
      const rows = tasks.filter((task) => {
        if (lane !== 'all' && task.lane !== lane) return false;
        if (activeOnly && (task.status === 'done' || task.status === 'backlog')) return false;
        return true;
      });
      const ids = new Set(rows.map((task) => task.id));
      const nodes: DraftNode[] = rows.map((task) => ({
        id: `t-${task.id}`,
        type: 'swarm',
        data: {
          label: task.title,
          meta: `${task.id} · ${laneLabel(task.lane)}`,
          status: task.status,
          kind: 'task',
          progress: task.progress,
          detail: task.assigneeId || '',
        },
      }));
      const edges: Edge[] = [];
      for (const task of rows) {
        for (const dep of task.dependsOn) {
          if (!ids.has(dep)) continue;
          edges.push({
            id: `e-${dep}-${task.id}`,
            source: `t-${dep}`,
            target: `t-${task.id}`,
            animated: task.status === 'running',
            style: { stroke: task.status === 'blocked' ? '#ff6b81' : task.status === 'running' ? '#39d98a' : 'rgba(110,168,255,0.35)' },
            markerEnd: { type: MarkerType.ArrowClosed, width: 14, height: 14, color: 'rgba(150,180,220,0.55)' },
          });
        }
      }
      const stats = ['running', 'review', 'ready', 'blocked', 'done']
        .map((status) => ({ label: status, value: rows.filter((task) => task.status === status).length, color: STATUS_COLOR[status] }));
      return { nodes: layout(nodes, edges, mode), edges, stats };
    }

    if (mode === 'agents') {
      const nodes: DraftNode[] = [
        {
          id: 'mission', type: 'swarm',
          data: { label: state.mission?.title || 'Mission', meta: 'orchestrated swarm', status: 'active', kind: 'mission', accent: '#6ea8ff' },
        },
      ];
      const edges: Edge[] = [];
      const usedLanes = [...new Set(agents.map((agent) => agent.lane))];
      for (const row of usedLanes) {
        nodes.push({
          id: `lane-${row}`, type: 'swarm',
          data: { label: laneLabel(row), meta: `${agents.filter((agent) => agent.lane === row).length} agents`, status: 'lane', kind: 'lane', accent: '#8fa3bf' },
        });
        edges.push({
          id: `e-mission-${row}`, source: 'mission', target: `lane-${row}`,
          style: { stroke: 'rgba(110,168,255,0.3)' },
          markerEnd: { type: MarkerType.ArrowClosed, width: 12, height: 12, color: 'rgba(150,180,220,0.4)' },
        });
      }
      for (const agent of agents) {
        nodes.push({
          id: `a-${agent.id}`, type: 'swarm',
          data: {
            label: agent.name, meta: `${agent.kind} · ${agent.model}`, status: agent.status,
            kind: 'agent', accent: agent.accent, progress: agent.progress,
          },
        });
        edges.push({
          id: `e-${agent.lane}-${agent.id}`,
          source: `lane-${agent.lane}`,
          target: `a-${agent.id}`,
          animated: agent.status === 'working',
          style: { stroke: agent.status === 'offline' ? 'rgba(71,85,105,.35)' : agent.status === 'blocked' ? '#ff6b81' : `${agent.accent}66` },
          markerEnd: { type: MarkerType.ArrowClosed, width: 12, height: 12, color: `${agent.accent}99` },
        });
      }
      const stats = ['working', 'reviewing', 'idle', 'blocked', 'offline']
        .map((status) => ({ label: status, value: agents.filter((agent) => agent.status === status).length, color: STATUS_COLOR[status] }));
      return { nodes: layout(nodes, edges, mode), edges, stats };
    }

    const nodes: DraftNode[] = [];
    const edges: Edge[] = [];
    const taskIds = new Set<string>();
    const agentIds = new Set<string>();
    for (const unit of units) {
      const task = tasks.find((row) => row.id === unit.taskId);
      const reviewer = agents.find((agent) => agent.id === unit.reviewerId);
      if (task && !taskIds.has(task.id)) {
        taskIds.add(task.id);
        nodes.push({
          id: `t-${task.id}`, type: 'swarm',
          data: { label: task.title, meta: `${task.id} · producer lane`, status: task.status, kind: 'task', progress: task.progress },
        });
      }
      if (reviewer && !agentIds.has(reviewer.id)) {
        agentIds.add(reviewer.id);
        nodes.push({
          id: `a-${reviewer.id}`, type: 'swarm',
          data: { label: reviewer.name, meta: `${reviewer.kind} · independent reviewer`, status: reviewer.status, kind: 'agent', accent: reviewer.accent },
        });
      }
      nodes.push({
        id: `u-${unit.id}`, type: 'swarm',
        data: {
          label: unit.name, meta: `${unit.id} · fidelity ${unit.fidelity == null ? '—' : Math.round(unit.fidelity * 100) + '%'}`,
          status: unit.status, kind: 'unit',
        },
      });
      if (task) {
        edges.push({
          id: `e-${task.id}-${unit.id}`, source: `t-${task.id}`, target: `u-${unit.id}`,
          style: { stroke: 'rgba(110,168,255,0.3)' },
          markerEnd: { type: MarkerType.ArrowClosed, width: 12, height: 12, color: 'rgba(150,180,220,0.4)' },
        });
      }
      if (reviewer) {
        edges.push({
          id: `e-${unit.id}-${reviewer.id}`, source: `u-${unit.id}`, target: `a-${reviewer.id}`,
          animated: ['mismatch', 'pending'].includes(unit.status),
          style: { stroke: unit.status === 'verified' ? 'rgba(57,217,138,0.4)' : 'rgba(255,200,97,0.5)' },
          markerEnd: { type: MarkerType.ArrowClosed, width: 12, height: 12, color: 'rgba(255,200,97,0.7)' },
        });
      }
    }
    const stats = ['verified', 'mismatch', 'pending', 'failing']
      .map((status) => ({ label: status, value: units.filter((unit) => unit.status === status).length, color: STATUS_COLOR[status] }));
    return { nodes: layout(nodes, edges, mode), edges, stats };
  }, [mode, lane, activeOnly, tasks, agents, units, state]);

  const onNodeClick = (_event: React.MouseEvent, node: Node) => {
    if (node.id.startsWith('t-')) onNavigate('missions', node.id.slice(2));
    else if (node.id.startsWith('u-')) onNavigate('lean', node.id.slice(2));
    else if (node.id.startsWith('a-')) onNavigate('agents', node.id.slice(2));
  };

  return (
    <div className="view view--graph">
      <div className="toolbar toolbar--graph">
        <Segmented
          value={mode}
          options={[
            { value: 'tasks', label: 'Dependencies', count: tasks.length },
            { value: 'agents', label: 'Agent topology', count: agents.length },
            { value: 'proofs', label: 'Proof ↔ review', count: units.length },
          ]}
          onChange={(value) => setMode(value)}
        />
        <div className="toolbar__right">
          {mode === 'tasks' && (
            <>
              <select className="select" value={lane} onChange={(event) => setLane(event.target.value)}>
                <option value="all">All lanes</option>
                {lanes.map((row) => <option key={row} value={row}>{laneLabel(row)}</option>)}
              </select>
              <button type="button" className={`btn btn--sm${activeOnly ? ' btn--active' : ''}`} onClick={() => setActiveOnly((value) => !value)}>
                {activeOnly ? 'Active subgraph' : 'Full board'}
              </button>
            </>
          )}
          <span className="graph-count">{nodes.length} nodes · {edges.length} edges</span>
        </div>
      </div>

      <div className="graph-shell">
        <div className="graph-canvas">
          <ReactFlow
            key={`${mode}-${lane}-${activeOnly}`}
            nodes={nodes}
            edges={edges}
            nodeTypes={nodeTypes}
            onNodeClick={onNodeClick}
            fitView
            fitViewOptions={{ padding: 0.06, minZoom: 0.28, maxZoom: 1 }}
            minZoom={0.2}
            maxZoom={1.6}
            nodesDraggable={false}
            nodesConnectable={false}
            proOptions={{ hideAttribution: true }}
          >
            <Background variant={BackgroundVariant.Dots} gap={22} size={1} color="#1a2536" />
            <Controls showInteractive={false} />
            <MiniMap
              pannable
              zoomable
              nodeColor={(node) => (node.data as SwarmData)?.accent || STATUS_COLOR[(node.data as SwarmData)?.status] || '#334155'}
              maskColor="rgba(6,10,18,0.82)"
            />
          </ReactFlow>
        </div>

        <aside className="graph-side">
          <div className="graph-side__head">
            <h3>
              {mode === 'tasks' ? <><GitBranch size={15} /> Dependency field</> : mode === 'agents' ? <><Network size={15} /> Agent topology</> : <><ShieldCheck size={15} /> Proof gate</>}
            </h3>
            <p>
              {mode === 'tasks' && 'Every arrow is a real prerequisite. Running issues pulse along the critical path.'}
              {mode === 'agents' && 'Mission → lane → runtime. A runtime is just a worker; its window is not the source of truth.'}
              {mode === 'proofs' && 'A unit moves from its producer task to an independent reviewer. Amber edges are unresolved drift.'}
            </p>
          </div>
          <div className="graph-side__stats">
            {stats.map((row) => (
              <div key={row.label}>
                <i style={{ background: row.color }} />
                <span>{row.label}</span>
                <strong>{row.value}</strong>
              </div>
            ))}
          </div>
          <div className="graph-side__legend">
            <span><i className="edge edge--idle" /> prerequisite</span>
            <span><i className="edge edge--active" /> in flight</span>
            <span><i className="edge edge--warn" /> blocked / drift</span>
          </div>
          <div className="graph-side__tip">
            <Sparkles size={14} />
            <p>Click any node to open its task, unit, or agent. The canvas re-lays out when you switch views.</p>
          </div>
        </aside>
      </div>
    </div>
  );
}
