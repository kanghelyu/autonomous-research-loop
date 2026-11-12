#!/usr/bin/env python3
"""Synthetic tests for governor.py.  Nothing here reads the live farm or launches Lean.

The pressure series are scripted (ramp, plateau, spike, recover) and every sample is a
plain dataclass, so the loop is exercised without touching the running lane.  The engine
constant is a temporary file with the same two assignments the real
`lean_delivery.py` carries, which also lets the freshness test rewrite it mid-run.

Run:  python -m unittest -v test_governor.py
"""

from __future__ import annotations

import json
import os
import shutil
import tempfile
import unittest

import governor as g

LIMIT_MB = 85_504.0          # commit limit (RAM + pagefile) on the 2026-11-11 box
RESERVE_MB = 12_288.0        # the launch gate, and the U denominator's reserve
PEAK_MB = 8_450.0            # measured per-cell peak at strips 150-152


def write_engine(path: str, total_expr: str = "36864 * 1024 * 1024",
                 per_expr: str = "12 << 30", procs: int = 9) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("JOB_COMMIT_LIMIT = %s\n" % per_expr)
        f.write("JOB_MAX_PROCESSES = %d\n" % procs)
        f.write("JOB_TOTAL_COMMIT_LIMIT = %s\n" % total_expr)


def sample(u: float, peak: float = PEAK_MB, busy=0.21, strip=None, ts: float = 0.0,
           limit: float = LIMIT_MB) -> g.Sample:
    committed = u * (limit - RESERVE_MB)
    return g.Sample(ts=ts, commit_limit_mb=limit, headroom_mb=limit - committed,
                    committed_job_mb=min(3.0 * peak, committed), members=3,
                    cpu_busy=busy, peak_per_cell_mb=peak, strip=strip)


def lin(a: float, b: float, n: int) -> list[float]:
    return [a + (b - a) * (i / float(n - 1)) for i in range(n)]


def showcase_path() -> list[float]:
    """Ramp (thin data) -> recover/raise -> plateau/hold -> spike/back-off -> recover."""
    return (lin(0.55, 0.62, 25) + lin(0.62, 0.70, 25) + lin(0.70, 0.78, 25)
            + lin(0.78, 0.68, 25)                    # strip 3: pressure falling
            + [0.68] * 25                             # strip 4: plateau
            + [0.68] * 15 + lin(0.68, 0.86, 10)       # strip 5: spike into the boundary
            + [0.86] * 25                             # strip 6: high plateau
            + [0.86] * 5 + lin(0.86, 0.72, 20)        # strip 7: recover
            + [0.72] * 25)                            # strip 8: plateau


class Harness(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="governor-test-")
        self.engine = os.path.join(self.tmp, "lean_delivery.py")
        write_engine(self.engine)
        self.publish = os.path.join(self.tmp, "ledger", "policy.json")
        self.decisions = os.path.join(self.tmp, "ledger", "decisions.ndjson")
        self.cfg = g.Config(delivery_source=self.engine, cores=24, sample_period_s=60.0)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def governor(self, cfg=None) -> g.Governor:
        return g.Governor(cfg or self.cfg, self.publish, self.decisions)

    def rows(self) -> list[dict]:
        with open(self.decisions, encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]

    def policy(self) -> dict:
        with open(self.publish, encoding="utf-8") as f:
            return json.load(f)

    def drive(self, gov, path, strip_len=25, reports=None, busy=0.21, peak=PEAK_MB):
        """Feed a scripted U path; call end_strip at every boundary. Returns decisions."""
        out = []
        for i, u in enumerate(path):
            d = gov.observe(sample(u, peak=peak, busy=busy, strip=i // strip_len,
                                   ts=60.0 * (i + 1)))
            if d:
                out.append(d)
            if (i + 1) % strip_len == 0:
                sidx = (i + 1) // strip_len - 1
                rep = (reports or {}).get(
                    sidx, g.StripReport(strip=sidx, cells=62, peak_mb=peak))
                out.append(gov.end_strip(rep))
        return out

    @staticmethod
    def cells(decisions):
        return [d for d in decisions if d["kind"] == "cells"]

    @staticmethod
    def cpu(decisions):
        return [d for d in decisions if d["kind"] == "cpu"]


# ----------------------------------------------------------------------------------------
# 1. The index itself
# ----------------------------------------------------------------------------------------
class TestIndex(unittest.TestCase):
    def test_saturation_and_neutral(self):
        up = [0.10 * i for i in range(20)]
        down = [0.10 * (19 - i) for i in range(20)]
        flat = [0.5] * 20
        self.assertEqual(g.rsi(up), 100.0)      # every delta a gain -> saturates high
        self.assertEqual(g.rsi(down), 0.0)      # every delta a loss -> saturates low
        self.assertEqual(g.rsi(flat), 50.0)     # no pressure change -> neutral

    def test_needs_a_full_window(self):
        self.assertIsNone(g.rsi([0.1 * i for i in range(14)]))
        self.assertIsNotNone(g.rsi([0.1 * i for i in range(15)]))

    def test_scale_free(self):
        # Same shape at 10x the amplitude must give the identical index: units cancel.
        base = [0.50, 0.51, 0.505, 0.52, 0.53, 0.525, 0.54, 0.55, 0.545, 0.56, 0.57,
                0.565, 0.58, 0.59, 0.585]
        scaled = [1e-6 * v for v in base]
        self.assertAlmostEqual(g.rsi(base), g.rsi(scaled), places=9)

    def test_half_gain_half_loss_is_fifty(self):
        series = [0.0]
        for i in range(14):
            series.append(series[-1] + (1.0 if i % 2 == 0 else -1.0))
        self.assertAlmostEqual(g.rsi(series), 50.0, places=9)

    def test_utilization_definition(self):
        s = sample(0.5)
        self.assertAlmostEqual(g.utilization(s, g.Config()), 0.5, places=9)
        self.assertIsNone(g.utilization(sample(0.5, limit=0.0), g.Config()))


# ----------------------------------------------------------------------------------------
# 2. The scripted series: thin-data refusal, ramp-up, hold, spike back-off, recover
# ----------------------------------------------------------------------------------------
class TestScriptedLoop(Harness):
    def test_ramp_hold_backoff_recover(self):
        gov = self.governor()
        path = showcase_path()
        self.drive(gov, path)

        cells = self.cells(self.rows())
        rules = [d["rule"] for d in cells]
        ks = [(d["k_before"], d["k_after"]) for d in cells]

        # 3 warmup boundaries, then raise, hold, back off, hold at floor, raise, hold at cap.
        self.assertEqual(rules[:3], ["warmup-hold"] * 3)
        self.assertEqual(ks[:3], [(2, 2)] * 3)
        for d in cells[:3]:
            self.assertIn("lack of data, not for lack of room", d["note"])

        self.assertEqual(rules[3], "index-raise")
        self.assertEqual(ks[3], (2, 3))
        self.assertEqual(rules[4], "band-hold")         # plateau, RSI ~50
        self.assertEqual(rules[5], "index-drop")        # spike, RSI 100
        self.assertEqual(ks[5], (3, 2))
        self.assertEqual(rules[6], "band-hold")         # high plateau, RSI 50
        self.assertEqual(rules[7], "index-raise")       # recover, RSI 0
        self.assertEqual(ks[7], (2, 3))
        self.assertEqual(rules[8], "band-hold")         # at cap, RSI 50

        # One step per strip, never more.
        for d in cells:
            self.assertLessEqual(abs(d["k_after"] - d["k_before"]), 1)

        # Every line carries the numbers it was computed from.
        for d in cells:
            for key in ("u", "rsi", "samples", "headroom_mb", "gate_mb", "cell_cap",
                        "per_process_mb", "job_total_mb", "strip"):
                self.assertIn(key, d)

        # The published policy is parseable, atomic (no .tmp left), and reflects the state.
        pol = self.policy()
        self.assertEqual(pol["schema"], "farm-policy/2")
        self.assertEqual(pol["k"], 3)
        self.assertEqual(pol["cells"]["k"], 3)
        self.assertEqual(pol["cells"]["rule"], "band-hold")   # the last cell decision, not cold-start
        self.assertNotEqual(pol["cells"]["interval"], pol["cpu"]["interval"])
        self.assertIn("asymmetry", pol)
        leftovers = [n for n in os.listdir(os.path.dirname(self.publish))
                     if ".tmp." in n]
        self.assertEqual(leftovers, [])

    def test_trace_showcase(self):
        """Print the loop's decisions so the shape is visible, not only asserted."""
        gov = self.governor()
        self.drive(gov, showcase_path())
        cells = self.cells(self.rows())
        print("\n  strip   n      U    RSI     K     rule")
        for d in cells:
            print("  %5s %4d %6.3f %6.1f  %d->%d  %-22s %s"
                  % (d["strip"], d["samples"], d["u"] or 0.0, d["rsi"] or 0.0,
                     d["k_before"], d["k_after"], d["rule"], d["note"]))
        self.assertEqual(len(cells), 9)

    def test_long_strips_hold_even_when_samples_pass_96(self):
        """The second warmup clause: two complete strips, not only 96 samples."""
        gov = self.governor()
        path = lin(0.80, 0.65, 120) + lin(0.65, 0.50, 120)
        self.drive(gov, path, strip_len=120)
        cells = self.cells(self.rows())
        self.assertEqual(cells[0]["rule"], "warmup-hold")
        self.assertEqual(cells[0]["samples"], 120)
        self.assertEqual(cells[0]["strips_done"], 1)
        self.assertEqual(cells[0]["k_after"], 2)
        self.assertEqual(cells[1]["rule"], "index-raise")
        self.assertEqual(cells[1]["k_after"], 3)


# ----------------------------------------------------------------------------------------
# 3. Asymmetry: raise gates, emergency drop, rollback, retirement
# ----------------------------------------------------------------------------------------
class TestAsymmetry(Harness):
    def test_raise_blocked_by_dirty_strip(self):
        gov = self.governor()
        # strips 0-2 rising (warmup), strip 3 flat (band-hold, no raise), strip 4 falling
        # but dirty: the raise is refused on the strip's own numbers.
        path = (lin(0.55, 0.62, 25) + lin(0.62, 0.70, 25) + lin(0.70, 0.78, 25)
                + [0.78] * 25 + lin(0.78, 0.68, 25))
        reports = {4: g.StripReport(strip=4, holds=2, cells=62, peak_mb=PEAK_MB)}
        self.drive(gov, path, reports=reports)
        cells = self.cells(self.rows())
        self.assertEqual(cells[3]["rule"], "band-hold")
        self.assertEqual(cells[4]["rule"], "raise-blocked-hold")
        self.assertIn("strip not clean", cells[4]["note"])
        self.assertEqual(cells[4]["k_after"], 2)

    def test_raise_blocked_by_headroom(self):
        gov = self.governor()
        # Falling pressure (RSI 0) but headroom < gate + one cell's worth.  K is already at
        # the floor, so the emergency cannot drop and the boundary must refuse the raise.
        path = (lin(0.93, 0.92, 25) + lin(0.92, 0.91, 25) + lin(0.91, 0.90, 25)
                + lin(0.90, 0.89, 25) + lin(0.89, 0.88, 25))
        self.drive(gov, path)
        cells = self.cells(self.rows())
        holds = [d for d in cells if d["rule"] == "headroom-hold"]
        self.assertTrue(holds, "expected a headroom refusal")
        self.assertEqual(holds[0]["k_after"], 2)
        self.assertIn("not above gate", holds[0]["note"])

    def test_emergency_drop_mid_strip_and_one_step_hold(self):
        gov = self.governor()
        path = (lin(0.80, 0.70, 25) + lin(0.70, 0.60, 25) + lin(0.60, 0.55, 25)
                + lin(0.55, 0.50, 25)                     # warmup, strip 3 raises
                + [0.50] * 25                             # strip 4 clean: clears the raise
                + [0.50] * 15 + [0.96] * 10               # strip 5: gate collapses mid-strip
                + [0.96] * 25)
        self.drive(gov, path)
        cells = self.cells(self.rows())
        mid = [d for d in cells if d["rule"] == "gate-urgent-drop"]
        self.assertEqual(len(mid), 1, "one mid-strip safety drop")
        self.assertEqual((mid[0]["k_before"], mid[0]["k_after"]), (3, 2))
        self.assertIsNotNone(mid[0]["strip"])
        # At the boundary the index wants another drop; the strip already moved.
        one_step = [d for d in cells if d["rule"] == "one-step-hold"]
        self.assertTrue(one_step)
        self.assertEqual(one_step[0]["k_after"], 2)

    def test_rollback_then_retire(self):
        gov = self.governor()
        path = (lin(0.85, 0.80, 25) + lin(0.80, 0.75, 25) + lin(0.75, 0.70, 25)
                + lin(0.70, 0.66, 25) + lin(0.66, 0.64, 25) + lin(0.64, 0.62, 25)
                + lin(0.62, 0.60, 25) + lin(0.60, 0.58, 25) + lin(0.58, 0.56, 25)
                + lin(0.56, 0.55, 25))
        reports = {4: g.StripReport(strip=4, quota_1816=1, cells=62, peak_mb=PEAK_MB),
                   8: g.StripReport(strip=8, cells=62, peak_mb=8_750.0)}
        self.drive(gov, path, reports=reports)
        cells = self.cells(self.rows())
        rules = [d["rule"] for d in cells]
        self.assertEqual(rules[3], "index-raise")
        self.assertEqual(rules[4], "rollback")
        self.assertEqual((cells[4]["k_before"], cells[4]["k_after"]), (3, 2))
        self.assertEqual(cells[4]["failed_step"], {"from": 2, "to": 3})
        # cooldown, second attempt, then retired at the same target.
        self.assertIn("cooldown-hold", rules[5:7])
        self.assertEqual(rules[7], "index-raise")
        self.assertEqual(rules[8], "raise-retired")
        self.assertEqual(cells[8]["raise_attempts"], {"3": 2})
        self.assertEqual(cells[8]["retired_at"], [3])
        self.assertEqual(rules[9], "raise-retired-hold")
        self.assertEqual(cells[9]["k_after"], 2)


# ----------------------------------------------------------------------------------------
# 4. The engine ceiling: read fresh, absolute, and it wins over the floor
# ----------------------------------------------------------------------------------------
class TestEngineBudget(Harness):
    def test_read_from_source(self):
        b = g.read_delivery_budget(self.engine)
        self.assertEqual(b.per_process_mb, 12_288)
        self.assertEqual(b.job_total_mb, 36_864)
        self.assertEqual(b.max_processes, 9)
        self.assertEqual(b.cell_cap, 3)
        self.assertEqual(len(b.sha256), 64)

    def test_ceiling_is_absolute_and_beats_the_floor(self):
        write_engine(self.engine, total_expr="12288 * 1024 * 1024")
        gov = self.governor()
        self.drive(gov, lin(0.60, 0.55, 25))
        cells = self.cells(self.rows())
        self.assertEqual(cells[0]["rule"], "cap-lower")
        self.assertEqual(cells[0]["k_after"], 1)
        self.assertEqual(cells[0]["engine_cell_cap"], 1)
        self.assertLessEqual(cells[0]["k_after"] * cells[0]["per_process_mb"],
                             cells[0]["job_total_mb"])
        self.assertEqual(self.policy()["k"], 1)

    def test_constant_is_reread_not_cached(self):
        """A re-delivery changes the engine file; the running governor must follow it."""
        gov = self.governor()
        path = lin(0.85, 0.80, 25) + lin(0.80, 0.75, 25) + lin(0.75, 0.70, 25) \
            + lin(0.70, 0.66, 25) + lin(0.66, 0.64, 25) + lin(0.64, 0.62, 25)
        # First 4 strips: original engine (cap 3), so the raise stops at 3.
        out1 = self.drive(gov, path[:100])
        cells1 = self.cells(out1)
        self.assertEqual(cells1[3]["rule"], "index-raise")
        self.assertEqual(cells1[3]["engine_cell_cap"], 3)

        # Deliberate re-delivery: 48 GiB job, 12 slots -> cap 4.
        write_engine(self.engine, total_expr="49152 * 1024 * 1024", procs=12)
        out2 = self.drive(gov, path[100:], strip_len=25)
        cells2 = self.cells(out2)
        self.assertEqual(cells2[0]["rule"], "index-raise")
        self.assertEqual(cells2[0]["engine_cell_cap"], 4)
        self.assertEqual(cells2[0]["k_after"], 4)
        self.assertEqual(cells2[0]["k_after"] * cells2[0]["per_process_mb"], 49_152)

    def test_missing_source_holds(self):
        gov = self.governor()
        os.remove(self.engine)
        self.drive(gov, lin(0.60, 0.55, 25))
        cells = self.cells(self.rows())
        self.assertEqual(cells[0]["rule"], "budget-unreadable-hold")
        self.assertEqual(cells[0]["k_after"], 2)


# ----------------------------------------------------------------------------------------
# 5. The CPU axis: its own clock, cores only, no commit
# ----------------------------------------------------------------------------------------
class TestCpuAxis(Harness):
    def test_workers_from_idle_cores(self):
        cfg = g.Config(cores=24)
        self.assertEqual(g.cpu_workers(24, 0.21, cfg), 17)    # 24*0.79=18.96 -> 18-1
        self.assertEqual(g.cpu_workers(24, 0.00, cfg), 23)
        self.assertEqual(g.cpu_workers(24, 0.95, cfg), 0)
        self.assertIsNone(g.cpu_workers(None, 0.21, cfg))
        self.assertIsNone(g.cpu_workers(24, None, cfg))

    def test_decision_interval_is_not_the_strip_interval(self):
        gov = self.governor()
        for i in range(25):                       # one strip of samples, no boundary
            gov.observe(sample(0.50, busy=0.21, strip=0))
        cpu = self.cpu(self.rows())
        self.assertEqual(len(cpu), 5)              # samples 5, 10, 15, 20, 25
        for d in cpu:
            self.assertEqual(d["cpu_after"], 17)
        self.assertEqual(cpu[0]["samples"], 5)

    def test_no_reading_publishes_zero(self):
        gov = self.governor()
        for _ in range(10):
            gov.observe(sample(0.50, busy=None))
        cpu = self.cpu(self.rows())
        self.assertEqual(cpu[-1]["rule"], "cpu-hold-no-reading")
        self.assertEqual(cpu[-1]["cpu_after"], 0)

    def test_busy_machine_gets_no_cpu_work(self):
        gov = self.governor()
        for _ in range(10):
            gov.observe(sample(0.50, busy=0.99))
        cpu = self.cpu(self.rows())
        self.assertTrue(all(d["cpu_after"] == 0 for d in cpu))
        pol = self.policy()
        self.assertEqual(pol["cpu"]["workers"], 0)
        self.assertIn("commit is not consulted", pol["cpu"]["requires"])


# ----------------------------------------------------------------------------------------
# 6. Single writer, atomic policy, farm ledger watcher
# ----------------------------------------------------------------------------------------
class TestPlumbing(Harness):
    def test_one_writer(self):
        path = os.path.join(self.tmp, "policy.lock")
        a = g.WriterLock(path)
        a.acquire()
        b = g.WriterLock(path)
        with self.assertRaises(RuntimeError):
            b.acquire()
        a.release()
        b.acquire()                                # released: the next writer may start
        b.release()

    def test_atomic_publish_generation(self):
        gov = self.governor()
        self.drive(gov, lin(0.60, 0.55, 50), strip_len=25)
        pol = self.policy()
        self.assertGreaterEqual(pol["generation"], 2)
        self.assertEqual(pol["writer"], "lean-farm-governor")
        rows = self.rows()
        self.assertEqual(max(r["generation"] for r in rows), pol["generation"])
        self.assertFalse([n for n in os.listdir(os.path.dirname(self.publish))
                          if ".tmp." in n])

    def test_farm_ledger_reader(self):
        ledger = os.path.join(self.tmp, "lane")
        os.makedirs(ledger, exist_ok=True)
        farm = os.path.join(ledger, "farm.ndjson")
        cells = os.path.join(ledger, "cells.ndjson")
        with open(farm, "w", encoding="utf-8") as f:
            f.write(json.dumps({"strip": 10, "status": "done"}) + "\n")
        with open(cells, "w", encoding="utf-8") as f:
            f.write(json.dumps({"strip": 10, "peak_commit_mb": 8400, "hold_s": 0}) + "\n")
        w = g.FarmLedger(ledger, self.cfg)
        self.assertIsNone(w.poll())                       # baseline, no decision on history

        with open(farm, "a", encoding="utf-8") as f:
            f.write(json.dumps({"strip": 11, "status": "done"}) + "\n")
        with open(cells, "a", encoding="utf-8") as f:
            f.write(json.dumps({"strip": 11, "peak_commit_mb": 8700, "hold_s": 5}) + "\n")
            f.write(json.dumps({"strip": 11, "peak_commit_mb": 8500,
                                "error": "os error 1816"}) + "\n")
            f.write(json.dumps({"strip": 11, "peak_commit_mb": 8450}) + "\n")
        rep = w.poll()
        self.assertIsNotNone(rep)
        self.assertEqual(rep.strip, 11)
        self.assertEqual(rep.holds, 1)                    # hold_s >= 1.0 counts
        self.assertEqual(rep.quota_1816, 1)               # 1816 in the error text
        self.assertEqual(rep.peak_mb, 8700.0)
        self.assertEqual(rep.cells, 3)
        self.assertIsNone(w.poll())                       # one report per completed strip


if __name__ == "__main__":
    unittest.main(verbosity=2)
