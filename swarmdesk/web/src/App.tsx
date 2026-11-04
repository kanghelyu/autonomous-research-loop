import { useCallback, useEffect, useState } from 'react';
import { Shell } from './components/Shell';
import { CommandPalette } from './components/CommandPalette';
import { Toasts } from './components/ui';
import { Overview } from './components/views/Overview';
import { Agents } from './components/views/Agents';
import { Missions } from './components/views/Missions';
import { GraphView } from './components/views/GraphView';
import { LeanWorkbench } from './components/views/LeanWorkbench';
import { Reviews } from './components/views/Reviews';
import { ActivityView } from './components/views/ActivityView';
import { Connect } from './components/views/Connect';
import { hrefFor, ROUTE_META, readRoute, type Route } from './lib/routes';
import { useStore } from './state/store';

export default function App() {
  const { state, toasts, dismissToast } = useStore();
  const [routeState, setRouteState] = useState(readRoute);
  const [paletteOpen, setPaletteOpen] = useState(false);

  const onNavigate = useCallback((route: Route, param?: string) => {
    const hash = hrefFor(route, param);
    if (window.location.hash === hash) {
      setRouteState(readRoute());
    } else {
      window.location.hash = hash;
    }
    setPaletteOpen(false);
  }, []);

  useEffect(() => {
    const onHash = () => {
      setRouteState(readRoute());
      window.scrollTo({ top: 0, behavior: 'smooth' });
    };
    window.addEventListener('hashchange', onHash);
    return () => window.removeEventListener('hashchange', onHash);
  }, []);

  useEffect(() => {
    document.title = `SwarmDesk · ${ROUTE_META[routeState.route].title}`;
  }, [routeState.route]);

  useEffect(() => {
    const handler = (event: KeyboardEvent) => {
      const target = event.target as HTMLElement | null;
      const typing = target && ['INPUT', 'TEXTAREA', 'SELECT'].includes(target.tagName);
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
        event.preventDefault();
        setPaletteOpen((open) => !open);
      } else if (event.key === '/' && !typing) {
        event.preventDefault();
        setPaletteOpen(true);
      }
    };
    window.addEventListener('keydown', handler);
    return () => window.removeEventListener('keydown', handler);
  }, []);

  const { route, param } = routeState;

  return (
    <>
      <Shell route={route} onNavigate={onNavigate} onPalette={() => setPaletteOpen(true)}>
        {route === 'overview' && <Overview onNavigate={onNavigate} />}
        {route === 'agents' && <Agents param={param} onNavigate={onNavigate} />}
        {route === 'missions' && <Missions param={param} onNavigate={onNavigate} />}
        {route === 'graph' && <GraphView onNavigate={onNavigate} />}
        {route === 'lean' && <LeanWorkbench param={param} onNavigate={onNavigate} />}
        {route === 'reviews' && <Reviews onNavigate={onNavigate} />}
        {route === 'activity' && <ActivityView onNavigate={onNavigate} />}
        {route === 'connect' && <Connect onNavigate={onNavigate} />}
      </Shell>
      <CommandPalette open={paletteOpen} onClose={() => setPaletteOpen(false)} onNavigate={onNavigate} />
      <Toasts toasts={toasts} dismiss={dismissToast} />
      {!state && <span className="sr-only" aria-live="polite">Connecting to the SwarmDesk control plane</span>}
    </>
  );
}
