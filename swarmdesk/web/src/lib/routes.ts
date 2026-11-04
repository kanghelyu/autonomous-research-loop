export const ROUTES = [
  'overview',
  'agents',
  'missions',
  'graph',
  'lean',
  'reviews',
  'activity',
  'connect',
] as const;

export type Route = (typeof ROUTES)[number];

export const ROUTE_META: Record<Route, { title: string; subtitle: string }> = {
  overview: { title: 'Mission control', subtitle: 'One board for every agent runtime' },
  agents: { title: 'Agent mesh', subtitle: 'Heterogeneous runtimes under one lease discipline' },
  missions: { title: 'Mission board', subtitle: 'Issues, dependencies and outcomes in one plane' },
  graph: { title: 'Live graph', subtitle: 'The mission as a dynamic, dependency-aware system' },
  lean: { title: 'Lean workbench', subtitle: 'Formal ↔ natural language fidelity, kernel-checked' },
  reviews: { title: 'Review gate', subtitle: 'Independent backtranslation before admission' },
  activity: { title: 'Activity', subtitle: 'Every handoff, verdict and kernel result' },
  connect: { title: 'Connect', subtitle: 'Bring Qoder, Trae, WorkBuddy, DSH, Codex and MCP clients onto the board' },
};

export function readRoute(): { route: Route; param: string } {
  const hash = window.location.hash.replace(/^#\/?/, '');
  const [head, ...rest] = hash.split('/');
  const route = (ROUTES as readonly string[]).includes(head) ? (head as Route) : 'overview';
  return { route, param: rest.join('/') };
}

export function hrefFor(route: Route, param?: string): string {
  return `#/${route}${param ? `/${param}` : ''}`;
}
