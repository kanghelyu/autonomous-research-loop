import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from 'react';
import { api } from '../lib/api';
import type { Snapshot, ToastTone } from '../types';

export interface Toast {
  id: number;
  text: string;
  tone: ToastTone;
}

interface Store {
  state: Snapshot | null;
  loading: boolean;
  error: string | null;
  connected: boolean;
  lastUpdated: number | null;
  refresh: (quiet?: boolean) => Promise<void>;
  mutate: <T>(path: string, method: 'POST' | 'PATCH' | 'DELETE', body?: unknown) => Promise<T>;
  toast: (text: string, tone?: ToastTone) => void;
  toasts: Toast[];
  dismissToast: (id: number) => void;
}

const StoreContext = createContext<Store | null>(null);

let toastSeq = 0;

export function StoreProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<Snapshot | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [connected, setConnected] = useState(false);
  const [lastUpdated, setLastUpdated] = useState<number | null>(null);
  const [toasts, setToasts] = useState<Toast[]>([]);
  const refreshing = useRef(false);
  const queued = useRef(false);
  const debounceTimer = useRef<number | null>(null);

  const dismissToast = useCallback((id: number) => {
    setToasts((rows) => rows.filter((row) => row.id !== id));
  }, []);

  const toast = useCallback((text: string, tone: ToastTone = 'info') => {
    const id = ++toastSeq;
    setToasts((rows) => [...rows.slice(-3), { id, text, tone }]);
    window.setTimeout(() => dismissToast(id), 4400);
  }, [dismissToast]);

  const refresh = useCallback(async (quiet = false) => {
    if (refreshing.current) {
      queued.current = true;
      return;
    }
    refreshing.current = true;
    if (!quiet) setLoading(true);
    try {
      const next = await api.state();
      setState(next);
      setError(null);
      setLastUpdated(Date.now());
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to reach the control plane';
      setError(message);
      if (!quiet) toast(message, 'error');
    } finally {
      refreshing.current = false;
      setLoading(false);
      if (queued.current) {
        queued.current = false;
        window.setTimeout(() => { void refresh(true); }, 120);
      }
    }
  }, [toast]);

  const scheduleRefresh = useCallback(() => {
    if (debounceTimer.current) window.clearTimeout(debounceTimer.current);
    debounceTimer.current = window.setTimeout(() => { void refresh(true); }, 140);
  }, [refresh]);

  const mutate = useCallback(async <T,>(
    path: string,
    method: 'POST' | 'PATCH' | 'DELETE',
    body?: unknown,
  ): Promise<T> => {
    try {
      const result = await api.send<T>(path, method, body ?? {});
      await refresh(true);
      return result;
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Request failed';
      toast(message, 'error');
      throw err;
    }
  }, [refresh, toast]);

  useEffect(() => {
    void refresh(false);
    const poll = window.setInterval(() => { void refresh(true); }, 12_000);
    return () => window.clearInterval(poll);
  }, [refresh]);

  useEffect(() => {
    let socket: WebSocket | null = null;
    let retry = 0;
    let timer: number | null = null;
    let closed = false;

    const connect = () => {
      if (closed) return;
      const protocol = window.location.protocol === 'https:' ? 'wss' : 'ws';
      socket = new WebSocket(`${protocol}://${window.location.host}/ws`);
      socket.onopen = () => {
        retry = 0;
        setConnected(true);
      };
      socket.onmessage = (event) => {
        try {
          const message = JSON.parse(event.data as string) as { kind?: string };
          if (message.kind === 'hello') {
            setConnected(true);
            return;
          }
          if (message.kind === 'invalidate') scheduleRefresh();
        } catch {
          /* ignore malformed frames */
        }
      };
      socket.onclose = () => {
        setConnected(false);
        if (closed) return;
        retry += 1;
        timer = window.setTimeout(connect, Math.min(8000, 600 * retry));
      };
      socket.onerror = () => {
        setConnected(false);
        socket?.close();
      };
    };

    connect();
    return () => {
      closed = true;
      if (timer) window.clearTimeout(timer);
      socket?.close();
    };
  }, [scheduleRefresh]);

  return (
    <StoreContext.Provider
      value={{
        state, loading, error, connected, lastUpdated,
        refresh, mutate, toast, toasts, dismissToast,
      }}
    >
      {children}
    </StoreContext.Provider>
  );
}

export function useStore(): Store {
  const value = useContext(StoreContext);
  if (!value) throw new Error('useStore must be used inside StoreProvider');
  return value;
}
