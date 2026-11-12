#!/usr/bin/env python3
"""Concurrency governor for the K0 Lean farm: cells (commit) and CPU work, separately.

WHAT THIS IS
------------
A closed-loop controller that decides, once per strip, how many Lean build cells may run
at once, and on a faster clock how many *pure-CPU* workers the idle cores can take.  It
writes one decision file, `policy.json`, atomically.  The farm is the only reader and the
only process that talks to the kernel job object, so there is exactly one writer of the
policy and one owner of the job constants.  A second governor refuses to start (WriterLock).

WHY TWO AXES AND NOT ONE
------------------------
The census on this machine: 24 schedulable CPUs at ~21 % busy, three Lean cells running.
Memory is the scarce resource and CPU is the idle one, so they are modelled separately:

  cells  commit-bounded.  A cell commits 8.3-8.5 GB and dies mid-build if the job ceiling
         is exceeded, so admission is slow (strip boundary, clean prior strip, rollback).
  cpu    bounded by schedulable CPUs and almost free in commit.  Admission is a core count
         and can change on a 5-minute clock.  Adding CPU work requires nothing else.

The asymmetry is deliberate and is recorded in every published policy: raising cells needs a
strip boundary, a full clean strip and a rollback rule; adding CPU workers needs only a count
of free cores.  They do not share a decision interval.

THE SIGNAL
----------
Every 60 s: commit headroom (`GlobalMemoryStatusEx` ullAvailPageFile = commit limit minus
committed, not RSS), the shared job's commit (sum of `PagefileUsage` over its member pids,
the way `build/scratch/farm.py:job_commit_mb` does it), member count, CPU busy fraction, and
per-cell peak (max `peak_commit_mb` in the ledger tail).

`U = committed / (commit_limit - reserve)`, where committed is machine-wide
(`commit_limit - headroom`) and `reserve` is the launch gate (12,288 MB): the denominator is
the commit envelope the machine may actually use.  The job's own commit is sampled and logged
but is *not* U, because the thing that hard-powered-off the box on 2026-11-11 was machine-wide
commit including foreign members.

The index is `RSI = 100 * avgGain / (avgGain + avgLoss)` over the last 14 samples of dU.
This is a *shape borrowed from RSI, not a market claim*: the property being used is that it
measures the rate of pressure change, saturates at 0/100, and its 30/70 thresholds are
scale-free -- the units of U cancel.  A steady rise gives 100, a steady fall 0, a flat
series 50.

THE POLICY (cells)
------------------
  warmup   fewer than 96 samples or fewer than 2 complete strips: hold at the conservative
           count (the floor, 2) and say in the log that it is holding for lack of data,
           not for lack of room.
  mature   RSI < 30 and headroom >= gate + one cell's worth: raise by one.
           30..70: hold.  RSI > 70: lower by one.  At most one step per strip.
  caps     K <= floor(0.8 * usable / peak_per_cell)
           K <= floor(engine JOB_TOTAL_COMMIT_LIMIT / engine JOB_COMMIT_LIMIT)
           K <= floor(engine JOB_MAX_PROCESSES / processes_per_cell)
           The engine's two numbers are read from `lean_delivery.py` on *every* cell
           decision -- never cached -- because `_install_policy` re-applies them
           unconditionally on every launch and a divergent writer is silently shrunk back,
           killing cells mid-build.  The controller never writes kernel job constants;
           it publishes the derived numbers and the farm applies them.
  floor    K >= 2, but the hard caps win: if the engine's ceiling only admits 1, the
           controller proposes 1 and logs `cap-below-floor`.  A floor must never override
           a hard ceiling.
  raise    only at a strip boundary, only after a full strip with zero holds, zero 1816
           events, and peak < 8,700 MB; a raise is rolled back on the next dirty strip
           and recorded with the numbers that failed.  A failed raise is retried at most
           once (after a cooldown), then that target K is retired.  Emergency drops are
           allowed mid-strip when headroom - peak < gate; they are safety, not index.

THE POLICY (cpu)
----------------
  workers = max(0, floor(cores * (1 - busy) - reserve)), reserve = 1 core for the farm's
  own threads and the OS.  Recomputed every `cpu_interval_samples` (5 samples = 300 s).  If
  the CPU reading is missing the controller publishes 0 workers rather than inventing
  capacity.  Commit is not consulted: the two resources are disjoint.

FAIL-SAFE
---------
If the memory reading fails, or the engine source cannot be parsed, no cell decision is made
(hold at the current K) and the failure is logged.  The sampler is read-only: it opens the
shared job with JOB_OBJECT_QUERY only, reads `PagefileUsage` per member pid, and writes
nothing outside this directory.  It never launches a Lean process and never allocates more
than a JSON line.

USAGE
-----
    python governor.py --probe-once                 # one read-only sample, JSON to stdout
    python governor.py --live --publish <dir>\\policy.json
    python governor.py --live --duration-s 3600 --publish ...
The production `--publish` path is the lane's `build\\ledger\\policy.json`; this module's
default stays inside its own directory so a test can never touch the running lane.
"""

from __future__ import annotations

import argparse
import ast
import ctypes
import hashlib
import json
import math
import os
import re
import sys
import time
from dataclasses import dataclass, asdict
from typing import Optional, Sequence

# ----------------------------------------------------------------------------------------
# Win32 structures, copied from build/scratch/farm.py rather than imported: that file
# belongs to a running lane and importing it would resolve LEAN paths and read its tree.
# ----------------------------------------------------------------------------------------
JOB_OBJECT_BASIC_PROCESS_ID_LIST = 3
JOB_OBJECT_QUERY = 0x0004                     # query-only: we never set job constants
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
ERROR_FILE_NOT_FOUND = 2
ERROR_PATH_NOT_FOUND = 3


class _MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32),
                ("ullTotalPhys", ctypes.c_uint64), ("ullAvailPhys", ctypes.c_uint64),
                ("ullTotalPageFile", ctypes.c_uint64), ("ullAvailPageFile", ctypes.c_uint64),
                ("ullTotalVirtual", ctypes.c_uint64), ("ullAvailVirtual", ctypes.c_uint64),
                ("ullAvailExtendedVirtual", ctypes.c_uint64)]


class _PROCESS_MEMORY_COUNTERS(ctypes.Structure):
    _fields_ = [("cb", ctypes.c_uint32), ("PageFaultCount", ctypes.c_uint32),
                ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]


if sys.platform == "win32":
    _K32 = ctypes.WinDLL("kernel32", use_last_error=True)
    _PSAPI = ctypes.WinDLL("psapi", use_last_error=True)
    _K32.GlobalMemoryStatusEx.restype = ctypes.c_int
    _K32.GlobalMemoryStatusEx.argtypes = [ctypes.c_void_p]
    _K32.OpenJobObjectW.restype = ctypes.c_void_p
    _K32.OpenJobObjectW.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_wchar_p]
    _K32.QueryInformationJobObject.restype = ctypes.c_int
    _K32.QueryInformationJobObject.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p,
                                               ctypes.c_uint32, ctypes.c_void_p]
    _K32.OpenProcess.restype = ctypes.c_void_p
    _K32.OpenProcess.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32]
    _K32.CloseHandle.restype = ctypes.c_int
    _K32.CloseHandle.argtypes = [ctypes.c_void_p]
    _PSAPI.GetProcessMemoryInfo.restype = ctypes.c_int
    _PSAPI.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32]
else:
    _K32 = None
    _PSAPI = None

JOB_NAME = "Local\\ARL_LEAN_COMMIT"
MB = 1024 * 1024
# Read-only default: the running lane's ledger.  Nothing in this module writes there; the
# policy path stays in this directory unless --publish says otherwise.
DEFAULT_LANE_LEDGER = (r"D:\ARL\masa-selection-2026-09-20\records"
                       r"\trae-lane-2026-11-08-k0-lean\build\ledger")


# ----------------------------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Config:
    # sampling
    sample_period_s: float = 60.0
    rsi_window: int = 14
    warmup_samples: int = 96
    warmup_strips: int = 2
    # cpu axis: its own clock, not the strip clock
    cpu_interval_samples: int = 5
    cpu_min_samples: int = 2
    cpu_reserve_cores: int = 1
    cores: Optional[int] = None                 # None -> os.cpu_count()
    # memory axis
    gate_mb: float = 12_288.0                   # engine JOB_COMMIT_LIMIT (12 GiB) at 2026-11-12
    reserve_mb: float = 12_288.0                # U denominator: commit limit - this
    mem_safety: float = 0.8
    peak_stop_mb: float = 8_700.0
    default_peak_per_cell_mb: float = 8_500.0
    k_min: int = 2
    rsi_low: float = 30.0
    rsi_high: float = 70.0
    rollback_cooldown_strips: int = 3
    max_raise_attempts: int = 2
    # engine source of truth: read on EVERY cell decision, never cached
    delivery_source: str = r"D:\ARL\engine\scripts\arlib\lean_delivery.py"
    processes_per_cell: int = 3                 # launcher/shim + real lean, per engine comment
    # holdings
    job_name: str = JOB_NAME


@dataclass(frozen=True)
class Sample:
    ts: float
    commit_limit_mb: Optional[float]            # ullTotalPageFile
    headroom_mb: Optional[float]                # ullAvailPageFile = limit - committed
    committed_job_mb: Optional[float]           # sum of PagefileUsage over job member pids
    members: Optional[int]
    cpu_busy: Optional[float]                   # 0..1
    peak_per_cell_mb: Optional[float]           # ledger tail, max peak_commit_mb
    strip: Optional[int] = None
    source: str = "live"


@dataclass(frozen=True)
class StripReport:
    strip: int
    holds: int = 0
    quota_1816: int = 0
    peak_mb: Optional[float] = None
    cells: int = 0

    def dirty(self, peak_stop_mb: float) -> bool:
        if self.holds > 0 or self.quota_1816 > 0:
            return True
        return self.peak_mb is not None and self.peak_mb >= peak_stop_mb


@dataclass(frozen=True)
class DeliveryBudget:
    path: str
    sha256: str
    job_total_mb: int
    per_process_mb: int
    max_processes: int
    read_at: float

    @property
    def cell_cap(self) -> int:
        """Largest K whose K x per_process commitment fits the engine's job ceiling."""
        if self.per_process_mb <= 0:
            return 0
        return int(self.job_total_mb // self.per_process_mb)


# ----------------------------------------------------------------------------------------
# Engine source of truth
# ----------------------------------------------------------------------------------------
def _int_expr(text: str) -> int:
    """Evaluate the small integer expressions the engine writes (e.g. `12 << 30`)."""
    node = ast.parse(text.strip(), mode="eval")

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, int):
            return int(n.value)
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Mult):
                return a * b
            if isinstance(n.op, ast.LShift):
                return a << b
            if isinstance(n.op, ast.Add):
                return a + b
            if isinstance(n.op, ast.Sub):
                return a - b
        raise ValueError("unsupported expression in %r" % text)

    return ev(node)


def read_delivery_budget(path: str) -> DeliveryBudget:
    """Read the job ceiling from the engine source *now*.

    `_install_policy` re-applies these constants unconditionally on every launch, so a
    cached value is a value that can already be wrong.  Raises if the file or any of the
    three assignments is missing -- the caller then holds instead of guessing.
    """
    with open(path, "rb") as f:
        raw = f.read()
    src = raw.decode("utf-8", errors="replace")

    def one(name):
        m = re.search(r"^%s\s*=\s*([^#\n]+)" % re.escape(name), src, re.M)
        if not m:
            raise ValueError("%s not found in %s" % (name, path))
        return _int_expr(m.group(1))

    return DeliveryBudget(
        path=path,
        sha256=hashlib.sha256(raw).hexdigest(),
        job_total_mb=one("JOB_TOTAL_COMMIT_LIMIT") // MB,
        per_process_mb=one("JOB_COMMIT_LIMIT") // MB,
        max_processes=one("JOB_MAX_PROCESSES"),
        read_at=time.time(),
    )


# ----------------------------------------------------------------------------------------
# Index and caps (pure functions, so the synthetic test drives the same code the live loop does)
# ----------------------------------------------------------------------------------------
def rsi(values: Sequence[float], window: int = 14) -> Optional[float]:
    """RSI-shaped index over the last `window` changes of the series.

    Borrowed *shape*, not a market claim: it is a saturating measure of the rate of change,
    with scale-free thresholds.  Returns None until `window` deltas exist.  Both legs zero
    (a perfectly flat series) is neutral, 50.
    """
    if len(values) < window + 1:
        return None
    deltas = [values[i] - values[i - 1] for i in range(len(values) - window, len(values))]
    gains = sum(d for d in deltas if d > 0.0)
    losses = sum(-d for d in deltas if d < 0.0)
    avg_gain = gains / float(window)
    avg_loss = losses / float(window)
    if avg_gain == 0.0 and avg_loss == 0.0:
        return 50.0
    if avg_loss == 0.0:
        return 100.0
    if avg_gain == 0.0:
        return 0.0
    return 100.0 * avg_gain / (avg_gain + avg_loss)


def utilization(s: Sample, cfg: Config) -> Optional[float]:
    """U = committed / (commit limit - reserve).  None when the reading is unavailable."""
    if s.commit_limit_mb is None or s.headroom_mb is None:
        return None
    denom = float(s.commit_limit_mb) - cfg.reserve_mb
    if denom <= 0.0:
        return None
    committed = float(s.commit_limit_mb) - float(s.headroom_mb)
    return committed / denom


def memory_cap(usable_mb: float, peak_mb: float, cfg: Config) -> int:
    return int(math.floor(cfg.mem_safety * usable_mb / max(peak_mb, 1.0)))


def cpu_workers(cores: Optional[int], busy: Optional[float], cfg: Config) -> Optional[int]:
    """Free-core count for pure-CPU work.  None when the reading is missing."""
    if cores is None or busy is None:
        return None
    idle = float(cores) * max(0.0, 1.0 - float(busy))
    return max(0, int(math.floor(idle - cfg.cpu_reserve_cores)))


# ----------------------------------------------------------------------------------------
# Atomic single-file publish + one-writer lock
# ----------------------------------------------------------------------------------------
def atomic_write_json(path: str, doc: dict) -> None:
    """Write one JSON document atomically: a reader never sees a half-written policy."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = "%s.tmp.%d" % (path, os.getpid())
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(doc, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def append_jsonl(path: str, row: dict) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def _pid_alive(pid: int) -> bool:
    if not pid:
        return False
    try:
        import psutil
        return psutil.pid_exists(pid)
    except Exception:
        return True                            # cannot tell -> assume a writer exists


class WriterLock:
    """One writer of policy.json.  A live holder makes a second governor refuse to start."""

    def __init__(self, path: str):
        self.path = path
        self.owned = False

    def acquire(self) -> None:
        if os.path.exists(self.path) and not self.owned:
            try:
                with open(self.path, encoding="utf-8") as f:
                    pid = int(f.read().strip() or 0)
            except (OSError, ValueError):
                pid = 0
            if _pid_alive(pid):
                raise RuntimeError("policy writer already running: pid %d holds %s"
                                   % (pid, self.path))
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        tmp = "%s.tmp.%d" % (self.path, os.getpid())
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(str(os.getpid()) + "\n")
        os.replace(tmp, self.path)
        self.owned = True

    def release(self) -> None:
        if not self.owned:
            return
        try:
            if os.path.exists(self.path):
                os.remove(self.path)
        except OSError:
            pass
        self.owned = False


# ----------------------------------------------------------------------------------------
# Governor
# ----------------------------------------------------------------------------------------
class Governor:
    def __init__(self, cfg: Config, publish_path: str, decision_path: str):
        self.cfg = cfg
        self.publish_path = publish_path
        self.decision_path = decision_path

        self.samples: list[Sample] = []
        self.us: list[float] = []
        self.sample_index = 0
        self.strips_done = 0

        self.k = cfg.k_min
        self.moves_this_strip = 0
        self.pending_raise_from: Optional[int] = None
        self.raise_attempts: dict[int, int] = {}
        self.retired_at: set[int] = set()
        self.cooldown_until = 0

        self.cpu_workers_value: Optional[int] = 0
        self.cells_rule = "cold-start"
        self.cells_ts = time.time()
        self.cpu_rule = "cold-start"
        self.cpu_ts = time.time()
        self.last_numbers: dict = {}
        self.generation = 0
        self.emergency_hold_logged = False

    # -- state helpers ------------------------------------------------------------------
    def peak_estimate(self) -> float:
        peaks = [s.peak_per_cell_mb for s in self.samples if s.peak_per_cell_mb is not None]
        if not peaks:
            return self.cfg.default_peak_per_cell_mb
        return max(float(p) for p in peaks)

    def cores(self) -> Optional[int]:
        return self.cfg.cores if self.cfg.cores is not None else os.cpu_count()

    def _hard_numbers(self, s: Sample, peak: float, k: int, budget: DeliveryBudget) -> dict:
        usable = float(s.commit_limit_mb) - self.cfg.reserve_mb
        mem = memory_cap(usable, peak, self.cfg)
        engine = budget.cell_cap
        proc = int(budget.max_processes // max(1, self.cfg.processes_per_cell))
        cap = min(mem, engine, proc)
        return {
            "usable_mb": round(usable, 1),
            "mem_cap": mem,
            "engine_cell_cap": engine,
            "process_cap": proc,
            "cell_cap": cap,
            "k_times_per_process_mb": k * budget.per_process_mb,
            "job_total_mb": budget.job_total_mb,
            "per_process_mb": budget.per_process_mb,
            "max_processes": budget.max_processes,
            "delivery_source": budget.path,
            "delivery_sha256": budget.sha256,
        }

    # -- emit ----------------------------------------------------------------------------
    def _publish(self) -> None:
        doc = {
            "schema": "farm-policy/2",
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "epoch": round(time.time(), 1),
            "generation": self.generation,
            "writer": "lean-farm-governor",
            "writer_pid": os.getpid(),
            "k": self.k,
            "cpu_workers": self.cpu_workers_value,
            "cells": {
                "k": self.k,
                "rule": self.cells_rule,
                "as_of_ts": self.cells_ts,
                "interval": "strip boundary; emergency drop mid-strip",
                "requires": [
                    "raise only at a strip boundary",
                    "raise only after a full strip: 0 holds, 0 events 1816, peak < 8700 MB",
                    "rollback on the next dirty strip, recorded with its numbers",
                    "K x per_process_limit <= engine JOB_TOTAL_COMMIT_LIMIT (read fresh)",
                    "K >= 2 unless the engine ceiling admits less",
                ],
            },
            "cpu": {
                "workers": self.cpu_workers_value,
                "rule": self.cpu_rule,
                "as_of_ts": self.cpu_ts,
                "interval": "every %d samples (%d s)"
                            % (self.cfg.cpu_interval_samples,
                               int(self.cfg.cpu_interval_samples * self.cfg.sample_period_s)),
                "requires": ["schedulable CPU count only", "commit is not consulted"],
            },
            "asymmetry": "cells: slow, gated, rollback; cpu: core count, no commit, faster clock",
            "numbers": self.last_numbers,
            "job_constants_owner": ("farm/engine: the governor never writes kernel job "
                                    "constants; this file is their only source"),
        }
        atomic_write_json(self.publish_path, doc)

    def _emit(self, kind: str, rule: str, before_k: int, note: str,
              s: Optional[Sample], extra: Optional[dict] = None) -> dict:
        self.generation += 1
        if kind == "cells":
            self.cells_rule = rule
            self.cells_ts = time.time()
        else:
            self.cpu_rule = rule
            self.cpu_ts = time.time()
        u = utilization(s, self.cfg) if s is not None else None
        idx = rsi(self.us, self.cfg.rsi_window)
        rec = {
            "schema": "farm-policy-decision/2",
            "kind": kind,
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "epoch": round(s.ts if s is not None else time.time(), 1),
            "generation": self.generation,
            "rule": rule,
            "note": note,
            "k_before": before_k,
            "k_after": self.k,
            "cpu_before": None,
            "cpu_after": self.cpu_workers_value,
            "u": round(u, 6) if u is not None else None,
            "rsi": round(idx, 3) if idx is not None else None,
            "samples": len(self.us),
            "strips_done": self.strips_done,
            "commit_limit_mb": round(s.commit_limit_mb, 1)
                               if s is not None and s.commit_limit_mb is not None else None,
            "headroom_mb": round(s.headroom_mb, 1)
                           if s is not None and s.headroom_mb is not None else None,
            "gate_mb": self.cfg.gate_mb,
            "committed_job_mb": s.committed_job_mb if s is not None else None,
            "members": s.members if s is not None else None,
            "cpu_busy": round(s.cpu_busy, 4) if s is not None and s.cpu_busy is not None else None,
            "cores": self.cores(),
            "peak_per_cell_mb": round(self.peak_estimate(), 1),
            "strip": s.strip if s is not None else None,
        }
        if extra:
            rec.update(extra)
        append_jsonl(self.decision_path, rec)
        self._publish()
        return rec

    def _record_failed_step(self, target: int, rule: str, detail: dict) -> int:
        self.raise_attempts[target] = self.raise_attempts.get(target, 0) + 1
        self.cooldown_until = self.strips_done + self.cfg.rollback_cooldown_strips
        if self.raise_attempts[target] >= self.cfg.max_raise_attempts:
            self.retired_at.add(target)
            rule = "raise-retired"
        detail["raise_attempts"] = {str(k): v for k, v in self.raise_attempts.items()}
        detail["retired_at"] = sorted(self.retired_at)
        detail["cooldown_until_strip"] = self.cooldown_until
        return rule

    # -- sampling -------------------------------------------------------------------------
    def observe(self, s: Sample) -> Optional[dict]:
        """One 60 s sample.  May emit an emergency cell drop, or a CPU decision."""
        self.samples.append(s)
        u = utilization(s, self.cfg)
        if u is not None:
            self.us.append(u)
        self.sample_index += 1

        peak = self.peak_estimate()

        # 1. cell emergency: the gate is about to be violated at the CURRENT k.
        #    headroom - peak < gate  <=>  headroom < gate + one cell's worth.
        #    A pending raise is always rolled back here, even though the one-step budget
        #    was already spent on it: the rollback restores the pre-raise count, it does not
        #    take a second degree of freedom.
        if s.headroom_mb is not None and float(s.headroom_mb) < self.cfg.gate_mb + peak:
            before = self.k
            if self.pending_raise_from is not None:
                back = self.pending_raise_from
                self.k = back
                self.pending_raise_from = None
                self.moves_this_strip = 1
                detail = {"headroom_mb": round(s.headroom_mb, 1),
                          "gate_plus_peak_mb": round(self.cfg.gate_mb + peak, 1)}
                rule = self._record_failed_step(before, "rollback", detail)
                return self._emit("cells", rule, before,
                                  "gate about to be breached mid-strip; raise rolled back",
                                  s, detail)
            if self.k > self.cfg.k_min and self.moves_this_strip == 0:
                self.k = before - 1
                self.moves_this_strip = 1
                return self._emit("cells", "gate-urgent-drop", before,
                                  "headroom below gate + one cell mid-strip; safety drop",
                                  s, {"gate_plus_peak_mb": round(self.cfg.gate_mb + peak, 1)})
            if not self.emergency_hold_logged:
                self.emergency_hold_logged = True
                return self._emit("cells", "gate-urgent-hold", before,
                                  "headroom below gate + peak and no step is available at "
                                  "K=%d (floor %d, one-step budget %d); the farm's per-launch "
                                  "gate holds the queue" % (self.k, self.cfg.k_min,
                                                            self.moves_this_strip),
                                  s, {"gate_plus_peak_mb": round(self.cfg.gate_mb + peak, 1)})

        # 2. cpu axis on its own clock -- not the strip clock, and not gated by commit.
        if (self.sample_index % self.cfg.cpu_interval_samples == 0
                and self.sample_index >= self.cfg.cpu_min_samples):
            return self._cpu_decision(s)
        return None

    def _cpu_decision(self, s: Sample) -> dict:
        before = self.cpu_workers_value
        val = cpu_workers(self.cores(), s.cpu_busy, self.cfg)
        if val is None:
            self.cpu_workers_value = 0
            self.cpu_rule = "cpu-hold-no-reading"
            note = "no CPU reading; publishing 0 workers rather than inventing capacity"
        elif val > (before or 0):
            self.cpu_workers_value = val
            self.cpu_rule = "cpu-raise"
            note = "idle cores admitted for pure-CPU work"
        elif val < (before or 0):
            self.cpu_workers_value = val
            self.cpu_rule = "cpu-lower"
            note = "cores no longer idle; CPU work lowered"
        else:
            self.cpu_workers_value = val
            self.cpu_rule = "cpu-hold"
            note = "idle-core count unchanged"
        rec = self._emit("cpu", self.cpu_rule, self.k, note, s,
                         {"cpu_before": before, "cpu_after": self.cpu_workers_value,
                          "idle_cores": (round(self.cores() * (1.0 - s.cpu_busy), 2)
                                         if self.cores() and s.cpu_busy is not None else None),
                          "cpu_reserve_cores": self.cfg.cpu_reserve_cores})
        return rec

    # -- strip boundary --------------------------------------------------------------------
    def end_strip(self, report: StripReport) -> dict:
        s = self.samples[-1] if self.samples else None
        moved_last_strip = self.moves_this_strip
        self.moves_this_strip = 0
        self.strips_done += 1
        before = self.k
        u = self.us[-1] if self.us else None
        idx = rsi(self.us, self.cfg.rsi_window)
        peak = max(self.peak_estimate(),
                   float(report.peak_mb) if report.peak_mb is not None else 0.0)
        strip_stats = {"strip_holds": report.holds, "strip_1816": report.quota_1816,
                       "strip_peak_mb": report.peak_mb, "strip_cells": report.cells}

        # 0. the raise made at the previous boundary is judged by this strip.
        self.emergency_hold_logged = False
        if self.pending_raise_from is not None:
            origin = self.pending_raise_from
            target = before
            if report.dirty(self.cfg.peak_stop_mb):
                self.k = origin
                self.pending_raise_from = None
                detail = dict(strip_stats, headroom_mb=(round(s.headroom_mb, 1)
                                                        if s and s.headroom_mb else None),
                              peak_stop_mb=self.cfg.peak_stop_mb,
                              failed_step={"from": origin, "to": target})
                rule = self._record_failed_step(target, "rollback", detail)
                return self._emit("cells", rule, before,
                                  "raise from %d to %d failed on strip %d; rolled back and "
                                  "recorded with its numbers"
                                  % (origin, target, report.strip), s, detail)
            self.pending_raise_from = None

        # 1. fail-safe: no sample, no U, no index -> hold.
        if s is None or u is None or idx is None:
            return self._emit("cells", "no-signal-hold", before,
                              "no complete sample/RSI; holding", s, strip_stats)

        # 2. engine budget, read fresh on every cell decision (never cached).
        try:
            budget = read_delivery_budget(self.cfg.delivery_source)
        except (OSError, ValueError) as exc:
            return self._emit("cells", "budget-unreadable-hold", before,
                              "engine job ceiling unreadable (%s); holding" % exc,
                              s, strip_stats)
        nums = self._hard_numbers(s, peak, self.k, budget)
        self.last_numbers = dict(nums, **strip_stats)
        cap = max(1, nums["cell_cap"])

        # 2b. the engine ceiling is absolute.  A floor of 2 must never be used to propose a
        # count the engine would shrink back on the next launch.  Lower first, explain after.
        if cap < 1:
            return self._emit("cells", "budget-zero-hold", before,
                              "engine ceiling admits no cell (%s MB / %s MB); holding"
                              % (nums["job_total_mb"], nums["per_process_mb"]),
                              s, dict(strip_stats, **nums))
        if self.k > cap and moved_last_strip == 0:
            self.k = cap
            below_floor = (" (cap below the floor of %d)" % self.cfg.k_min
                           if cap < self.cfg.k_min else "")
            return self._emit("cells", "cap-lower", before,
                              "K %d exceeds the hard cap %d; lowered before anything "
                              "else%s" % (before, cap, below_floor),
                              s, dict(strip_stats, **nums))

        # 3. warmup: not enough data to trust the index.  Say why, literally.
        if (len(self.us) < self.cfg.warmup_samples
                or self.strips_done < self.cfg.warmup_strips):
            return self._emit("cells", "warmup-hold", before,
                              "holding for lack of data, not for lack of room", s,
                              dict(strip_stats, **nums))

        # 4. boundary emergency: the gate is already breached.
        if s.headroom_mb is not None and float(s.headroom_mb) < self.cfg.gate_mb:
            if moved_last_strip == 0 and self.k > self.cfg.k_min:
                self.k -= 1
                return self._emit("cells", "gate-breach-drop", before,
                                  "headroom below the launch gate at the boundary", s,
                                  dict(strip_stats, **nums))
            return self._emit("cells", "gate-breach-hold", before,
                              "headroom below the gate but the one-step budget for this "
                              "strip is spent", s, dict(strip_stats, **nums))

        cap = nums["cell_cap"]

        # 5. index rules, at most one step per strip.
        if idx > self.cfg.rsi_high:
            if moved_last_strip > 0:
                return self._emit("cells", "one-step-hold", before,
                                  "a move already happened this strip", s,
                                  dict(strip_stats, **nums))
            if self.k > self.cfg.k_min:
                self.k -= 1
                return self._emit("cells", "index-drop", before,
                                  "RSI %.1f > %.1f: pressure rising, lower by one"
                                  % (idx, self.cfg.rsi_high), s,
                                  dict(strip_stats, **nums))
            return self._emit("cells", "floor-hold", before,
                              "RSI %.1f > %.1f but K is at the floor %d"
                              % (idx, self.cfg.rsi_high, self.cfg.k_min), s,
                              dict(strip_stats, **nums))

        if idx >= self.cfg.rsi_low:
            return self._emit("cells", "band-hold", before,
                              "RSI %.1f in [%.1f, %.1f]: hold"
                              % (idx, self.cfg.rsi_low, self.cfg.rsi_high), s,
                              dict(strip_stats, **nums))

        # RSI < 30: raise, if every condition holds.
        if self.k >= cap:
            return self._emit("cells", "cap-hold", before,
                              "RSI %.1f wants a raise; cap is %d (mem %d, engine %d, "
                              "process %d)" % (idx, cap, nums["mem_cap"],
                                               nums["engine_cell_cap"], nums["process_cap"]),
                              s, dict(strip_stats, **nums))
        if self.k + 1 in self.retired_at:
            return self._emit("cells", "raise-retired-hold", before,
                              "target K %d was retired after %d failed attempts"
                              % (self.k + 1, self.raise_attempts.get(self.k + 1, 0)),
                              s, dict(strip_stats, **nums))
        if self.strips_done < self.cooldown_until:
            return self._emit("cells", "cooldown-hold", before,
                              "cooldown after a failed step: %d of %d strips"
                              % (self.strips_done, self.cooldown_until),
                              s, dict(strip_stats, **nums))
        if report.dirty(self.cfg.peak_stop_mb):
            return self._emit("cells", "raise-blocked-hold", before,
                              "strip not clean: holds %d, 1816 %d, peak %s (stop %s)"
                              % (report.holds, report.quota_1816, report.peak_mb,
                                 self.cfg.peak_stop_mb), s, dict(strip_stats, **nums))
        if moved_last_strip > 0:
            return self._emit("cells", "one-step-hold", before,
                              "a move already happened this strip", s,
                              dict(strip_stats, **nums))
        if float(s.headroom_mb) < self.cfg.gate_mb + peak:
            return self._emit("cells", "headroom-hold", before,
                              "headroom %.0f MB is not above gate %.0f + peak %.0f MB"
                              % (s.headroom_mb, self.cfg.gate_mb, peak), s,
                              dict(strip_stats, **nums))

        # every condition passed: one step up, counted against the strip that just ended.
        self.k += 1
        self.pending_raise_from = before
        return self._emit("cells", "index-raise", before,
                          "RSI %.1f < %.1f, clean strip, headroom %.0f MB >= gate+peak %.0f MB"
                          % (idx, self.cfg.rsi_low, s.headroom_mb, self.cfg.gate_mb + peak),
                          s, dict(strip_stats, **nums))


# ----------------------------------------------------------------------------------------
# Live sampler (read-only)
# ----------------------------------------------------------------------------------------
class WinSampler:
    """Reads commit, job commit, member count, CPU busy and per-cell peak.  No writes."""

    def __init__(self, cfg: Config, ledger_dir: Optional[str]):
        self.cfg = cfg
        self.cells_log = os.path.join(ledger_dir, "cells.ndjson") if ledger_dir else None
        self._peak_cache: Optional[float] = None
        # psutil's first cpu_percent() call has no previous sample; prime and discard it.
        try:
            import psutil
            self._psutil = psutil
            psutil.cpu_percent(interval=None)
        except Exception:
            self._psutil = None

    def commit_status(self) -> tuple[Optional[float], Optional[float]]:
        if _K32 is None:
            return None, None
        m = _MEMORYSTATUSEX()
        m.dwLength = ctypes.sizeof(_MEMORYSTATUSEX)
        if not _K32.GlobalMemoryStatusEx(ctypes.byref(m)):
            return None, None
        return m.ullTotalPageFile / MB, m.ullAvailPageFile / MB

    def _job_handle(self):
        if _K32 is None:
            return None
        return _K32.OpenJobObjectW(JOB_OBJECT_QUERY, False, self.cfg.job_name)

    def job_commit(self) -> tuple[Optional[float], Optional[int]]:
        """Sum of PagefileUsage over the shared job's member pids, and their count.

        `JobObjectBasicAccountingInformation` has no TotalPagefile field, so this is the
        same computation farm.py does: enumerate members, read each process's commit.
        """
        if _K32 is None:
            return None, None
        job = self._job_handle()
        if not job:
            err = ctypes.get_last_error()
            if err in (ERROR_FILE_NOT_FOUND, ERROR_PATH_NOT_FOUND):
                return 0.0, 0          # job absent: nothing committed to it
            return None, None
        try:
            cap = 128
            buf = (ctypes.c_ubyte * (8 + 8 * cap))()
            if not _K32.QueryInformationJobObject(
                    ctypes.c_void_p(job), JOB_OBJECT_BASIC_PROCESS_ID_LIST,
                    buf, ctypes.sizeof(buf), None):
                return None, None
            n = ctypes.cast(buf, ctypes.POINTER(ctypes.c_uint32))[0]
            arr = ctypes.cast(ctypes.byref(buf, 8), ctypes.POINTER(ctypes.c_size_t))
            pids = [int(arr[i]) for i in range(min(n, cap))]
            total = 0
            for pid in pids:
                h = _K32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
                if not h:
                    continue
                try:
                    pmc = _PROCESS_MEMORY_COUNTERS()
                    pmc.cb = ctypes.sizeof(_PROCESS_MEMORY_COUNTERS)
                    if _PSAPI.GetProcessMemoryInfo(ctypes.c_void_p(h), ctypes.byref(pmc), pmc.cb):
                        total += pmc.PagefileUsage        # PagefileUsage == commit charge
                finally:
                    _K32.CloseHandle(ctypes.c_void_p(h))
            return total / MB, len(pids)
        finally:
            _K32.CloseHandle(ctypes.c_void_p(job))

    def recent_peak_mb(self) -> Optional[float]:
        """Max peak_commit_mb over the tail of cells.ndjson (cheap, read-only)."""
        if not self.cells_log or not os.path.exists(self.cells_log):
            return None
        try:
            size = os.path.getsize(self.cells_log)
            with open(self.cells_log, "rb") as f:
                f.seek(max(0, size - 4096))
                data = f.read().decode("utf-8", errors="replace")
            peaks = []
            for line in data.splitlines():
                line = line.strip()
                if not line.startswith("{"):
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                v = row.get("peak_commit_mb")
                if isinstance(v, (int, float)):
                    peaks.append(float(v))
            if peaks:
                self._peak_cache = max(peaks)
            return self._peak_cache
        except OSError:
            return self._peak_cache

    def cpu_busy(self) -> Optional[float]:
        if self._psutil is None:
            return None
        try:
            return float(self._psutil.cpu_percent(interval=None)) / 100.0
        except Exception:
            return None

    def sample(self, strip: Optional[int] = None) -> Sample:
        limit, avail = self.commit_status()
        job_mb, members = self.job_commit()
        return Sample(ts=time.time(), commit_limit_mb=limit, headroom_mb=avail,
                      committed_job_mb=job_mb, members=members,
                      cpu_busy=self.cpu_busy(), peak_per_cell_mb=self.recent_peak_mb(),
                      strip=strip, source="live")


# ----------------------------------------------------------------------------------------
# Farm ledger watcher (read-only): when did a strip end, and was it clean?
# ----------------------------------------------------------------------------------------
class FarmLedger:
    def __init__(self, ledger_dir: str, cfg: Config):
        self.cfg = cfg
        self.farm_path = os.path.join(ledger_dir, "farm.ndjson")
        self.cells_path = os.path.join(ledger_dir, "cells.ndjson")
        self.cells_off = 0
        self.stats: dict[int, dict] = {}
        self.last_done: Optional[int] = None

    def _scan_cells(self) -> None:
        try:
            size = os.path.getsize(self.cells_path)
        except OSError:
            return
        if size < self.cells_off:
            self.cells_off = 0                        # rotated/truncated
        if size == self.cells_off:
            return
        with open(self.cells_path, "r", encoding="utf-8", errors="replace") as f:
            f.seek(self.cells_off)
            data = f.read()
        if not data:
            return
        complete = data.endswith("\n")
        lines = data.split("\n")
        if not complete:
            lines = lines[:-1]                        # a partial write is not a row
        used = len("\n".join(lines)) + (1 if lines else 0)
        self.cells_off += used
        for line in lines:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except ValueError:
                continue
            sid = row.get("strip")
            if sid is None:
                continue
            st = self.stats.setdefault(sid, {"holds": 0, "q1816": 0, "peak": None, "cells": 0})
            if float(row.get("hold_s") or 0.0) >= 1.0:
                st["holds"] += 1
            err = str(row.get("error") or "")
            if "1816" in err or "ERROR_NOT_ENOUGH_QUOTA" in err \
                    or float(row.get("quota_wait_s") or 0.0) >= 10.0:
                st["q1816"] += 1
            pk = row.get("peak_commit_mb")
            if isinstance(pk, (int, float)):
                st["peak"] = max(st["peak"] or 0.0, float(pk))
            st["cells"] += 1

    def _last_done_strip(self) -> Optional[int]:
        try:
            size = os.path.getsize(self.farm_path)
            with open(self.farm_path, "rb") as f:
                f.seek(max(0, size - 4096))
                data = f.read().decode("utf-8", errors="replace")
        except OSError:
            return None
        last = None
        for line in data.splitlines():
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if row.get("status") == "done" and isinstance(row.get("strip"), int):
                last = row["strip"]
        return last

    def poll(self) -> Optional[StripReport]:
        """Return a report exactly once per newly completed strip, or None."""
        self._scan_cells()
        last = self._last_done_strip()
        if last is None:
            return None
        if self.last_done is None:
            self.last_done = last                     # baseline: do not decide on history
            return None
        if last == self.last_done:
            return None
        self.last_done = last
        st = self.stats.get(last, {})
        return StripReport(strip=last, holds=st.get("holds", 0),
                           quota_1816=st.get("q1816", 0),
                           peak_mb=st.get("peak"), cells=st.get("cells", 0))


# ----------------------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------------------
def _default_paths() -> tuple[str, str]:
    here = os.path.dirname(os.path.abspath(__file__))
    ledger = os.path.join(here, "ledger")
    return os.path.join(ledger, "policy.json"), os.path.join(ledger, "decisions.ndjson")


def main(argv: Optional[list[str]] = None) -> int:
    publish, decisions = _default_paths()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--probe-once", action="store_true",
                    help="one read-only sample as JSON, no files written")
    ap.add_argument("--live", action="store_true", help="run the sampling loop")
    ap.add_argument("--ledger-dir", default=DEFAULT_LANE_LEDGER,
                    help="lane ledger dir (farm.ndjson, cells.ndjson); read-only")
    ap.add_argument("--publish", default=publish, help="policy.json path (single writer)")
    ap.add_argument("--decision-log", default=decisions, help="decision ndjson path")
    ap.add_argument("--lock", default=None, help="writer lock path (default: publish + .lock)")
    ap.add_argument("--delivery-source", default=Config.delivery_source,
                    help="engine lean_delivery.py, read fresh on every cell decision")
    ap.add_argument("--duration-s", type=float, default=0, help="0 = forever")
    ap.add_argument("--period-s", type=float, default=Config.sample_period_s)
    ap.add_argument("--cores", type=int, default=None, help="override schedulable CPU count")
    args = ap.parse_args(argv)

    cfg = Config(delivery_source=args.delivery_source, sample_period_s=args.period_s,
                 cores=args.cores)
    sampler = WinSampler(cfg, args.ledger_dir)

    if args.probe_once:
        s = sampler.sample()
        out = asdict(s)
        out["u"] = utilization(s, cfg)
        out["cpu_workers_proposed"] = None
        out["cpu_note"] = ("a one-shot psutil window is too short to size CPU work; the "
                           "live loop acts only from sample %d" % cfg.cpu_min_samples)
        out["note"] = "single probe: no RSI history, so no cell decision is possible"
        try:
            b = read_delivery_budget(cfg.delivery_source)
            out["delivery"] = {"job_total_mb": b.job_total_mb,
                               "per_process_mb": b.per_process_mb,
                               "max_processes": b.max_processes,
                               "cell_cap": b.cell_cap, "sha256": b.sha256}
        except (OSError, ValueError) as exc:
            out["delivery"] = {"error": str(exc)}
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0

    if not args.live:
        ap.print_help()
        return 2

    lock = WriterLock(args.lock or (args.publish + ".lock"))
    lock.acquire()
    gov = Governor(cfg, args.publish, args.decision_log)
    watcher = FarmLedger(args.ledger_dir, cfg) if args.ledger_dir else None
    t_end = time.time() + args.duration_s if args.duration_s else None
    try:
        while t_end is None or time.time() < t_end:
            s = sampler.sample(strip=watcher.last_done if watcher else None)
            gov.observe(s)
            if watcher is not None:
                rep = watcher.poll()
                if rep is not None:
                    gov.end_strip(rep)
            time.sleep(cfg.sample_period_s)
    except KeyboardInterrupt:
        pass
    finally:
        lock.release()
    return 0


if __name__ == "__main__":
    sys.exit(main())
