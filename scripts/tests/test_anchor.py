#!/usr/bin/env python3
"""Tests for the question anchor (`anchor.json`, gate G7, the discharge).

Runs the CLI as a subprocess against throwaway runs and asserts exit codes and
observable state. Run from anywhere: `python3 scripts/tests/test_anchor.py`.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys

SKILL = pathlib.Path(__file__).resolve().parent.parent.parent
AR = SKILL / "scripts" / "ar"
RUN = pathlib.Path("/tmp/ar_anchor_t")

fails = []


def sh(*args):
    p = subprocess.run(["sh", str(AR), *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  <- " + detail))
    if not cond:
        fails.append(name)


def fresh():
    if RUN.exists():
        shutil.rmtree(RUN)
    rc, out = sh("init", "--run", str(RUN),
                 "--question", "Is sum_k C(n,k)^2 = C(2n,n) for all n >= 0?")
    assert rc == 0, out


def claim(cid, status):
    """Append a claim with a given status directly to claims.jsonl."""
    rec = {"id": cid, "kind": "numeric", "statement": f"statement {cid}",
           "latex": f"L{cid}", "script": "artifacts/scripts/x.py", "artifact": "X",
           "columns": {"lhs": "a", "rhs": "b"}, "status": status, "channels": {},
           "gaps": [], "comment": ""}
    with (RUN / "claims.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec) + "\n")


fresh()

# 1. anchor seeded with the verbatim question, criterion empty
a = json.loads((RUN / "anchor.json").read_text())
check("anchor.json seeded at init", a["question"] == "Is sum_k C(n,k)^2 = C(2n,n) for all n >= 0?")
check("criterion empty at init", a["criterion"] == "")
check("seeded stamp non-empty", bool(a["sha16"]))

# 2. G0 refuses without a written criterion
rc, out = sh("gate", "--run", str(RUN), "--gate", "G0", "--ok", "true", "--evidence", "e1")
check("G0 refused with no criterion",
      rc == 2 and "none is written" in out and "--sharpened" in out, out.strip())

# 3. G7 cannot be set by hand
rc, out = sh("gate", "--run", str(RUN), "--gate", "G7", "--ok", "true", "--evidence", "e1")
check("G7 refused by hand", rc == 2 and "derived" in out, out.strip())

# 4. write the anchor
rc, out = sh("anchor", "--run", str(RUN), "--sharpened", "the identity holds for every n >= 0",
             "--criterion", "C1 verified on the numeric and symbolic channels")
check("anchor write accepted", rc == 0, out.strip())
a = json.loads((RUN / "anchor.json").read_text())
check("anchor records sharpened", "every n >= 0" in a["sharpened"])
stamp1 = a["sha16"]

# 5. empty criterion refused
rc, out = sh("anchor", "--run", str(RUN), "--sharpened", "x")
check("empty criterion refused", rc == 2, out.strip())

# 6. G0 now gets past the anchor and stops on the literature prerequisite
rc, out = sh("gate", "--run", str(RUN), "--gate", "G0", "--ok", "true", "--evidence", "e1")
check("G0 passes the anchor check", rc == 2 and "literature pass" in out, out.strip())

# 7. writing the anchor is refused once a claim exists
claim("C1", "verified")
rc, out = sh("anchor", "--run", str(RUN), "--sharpened", "rewritten",
             "--criterion", "weakened")
check("late anchor write refused", rc == 2 and "already registered" in out, out.strip())
a = json.loads((RUN / "anchor.json").read_text())
check("criterion unchanged by the refused write", a["sha16"] == stamp1)

# 8. freeze folds the anchor in
rc, out = sh("dispatch", "--run", str(RUN), "--freeze")
check("freeze records the anchor", rc == 0 and stamp1 in out, out.strip())

# 9. rewriting the criterion after the freeze is a tamper
pathlib.Path(RUN / "anchor.json").write_text(json.dumps(
    {**a, "criterion": "weakened after the freeze", "sha16": "deadbeef"}, indent=2))
rc, out = sh("dispatch", "--run", str(RUN), "--check")
check("anchor tamper detected", "anchored criterion was rewritten" in out, out.strip())

# restore, then confirm clean
pathlib.Path(RUN / "anchor.json").write_text(json.dumps(a, indent=2))
rc, out = sh("dispatch", "--run", str(RUN), "--check")
check("anchor tamper cleared", "criteria unchanged" in out, out.strip())

# 10. discharge with no claims, and with an unknown claim
rc, out = sh("anchor", "--run", str(RUN), "--met", "--how", "because")
check("discharge without claims refused", rc == 2, out.strip())
rc, out = sh("anchor", "--run", str(RUN), "--met", "--claims", "C9", "--how", "because")
check("discharge with unknown claim refused", rc == 2 and "unknown claim" in out, out.strip())
rc, out = sh("anchor", "--run", str(RUN), "--met", "--claims", "C1")
check("discharge without --how refused", rc == 2, out.strip())

# 11. discharge citing an unverified claim leaves G7 unmet
claim("C2", "open")
rc, out = sh("anchor", "--run", str(RUN), "--met", "--claims", "C1,C2", "--how", "both")
check("discharge recorded", rc == 0, out.strip())
check("unverified claim blocks G7", "did not pass the battery" in out, out.strip())
rc, out = sh("status", "--run", str(RUN))
check("G7 still unmet", "'G7'" in out or "G7" in out.split("gates unmet")[1][:40], out)

# 12. discharge citing only verified claims satisfies the anchor
rc, out = sh("anchor", "--run", str(RUN), "--met", "--claims", "C1", "--how",
             "C1 is the identity, checked on the numeric and symbolic channels")
check("verified-only discharge accepted", rc == 0, out.strip())
st = json.loads(subprocess.run(
    ["/Users/andylyu/.workbuddy/binaries/python/versions/3.13.12/bin/python3", "-c",
     "import sys,json;sys.path.insert(0,'%s/scripts');from arlib import state;"
     "print(json.dumps(state.Run('%s').anchor_state()))" % (SKILL, RUN)],
    capture_output=True, text=True).stdout)
check("anchor satisfied", st["ok"] is True, str(st))
check("frozen_ok true", st["frozen_ok"] is True, str(st))

# 13. moving run.json's question is visible
meta = json.loads((RUN / "run.json").read_text())
meta["question"] = "a different question entirely"
(RUN / "run.json").write_text(json.dumps(meta, indent=2))
rc, out = sh("anchor", "--run", str(RUN))
check("question_moved detected", "no longer matches run.json" in out, out.strip())
meta["question"] = "Is sum_k C(n,k)^2 = C(2n,n) for all n >= 0?"
(RUN / "run.json").write_text(json.dumps(meta, indent=2))

# 14. NEXT_STEP carries the anchor and the unmet gates
rc, out = sh("next", "--run", str(RUN))
step = (RUN / "NEXT_STEP.md").read_text()
check("NEXT_STEP has the criterion", "C1 verified on the numeric" in step)
check("NEXT_STEP has the discharge", "C1" in step.split("Discharge")[1][:80])
check("NEXT_STEP has the gates", "Gates unmet" in step)
check("NEXT_STEP restates the question verbatim",
      "Is sum_k C(n,k)^2 = C(2n,n) for all n >= 0?" in step)

# 15. terminal state: all gates except G7 closed, claim verified
# Drop the `open` C2 the previous test used -- an open claim returns None from
# decide_terminal before it ever looks at the gates, which would hide the anchor.
keep = [json.loads(l) for l in (RUN / "claims.jsonl").read_text().splitlines() if l.strip()]
keep = [c for c in keep if c["id"] == "C1"]
(RUN / "claims.jsonl").write_text("".join(json.dumps(c) + "\n" for c in keep))
for g in ("G0", "G1", "G2", "G3", "G4", "G5", "G6"):
    subprocess.run(["sh", str(AR), "gate", "--run", str(RUN), "--gate", g, "--ok", "true",
                    "--evidence", "test"], capture_output=True)
meta = json.loads((RUN / "run.json").read_text())
for g in ("G0", "G1", "G2", "G3", "G4", "G5", "G6"):
    meta["gates"][g] = True
(RUN / "run.json").write_text(json.dumps(meta, indent=2))
probe = subprocess.run(
    ["/Users/andylyu/.workbuddy/binaries/python/versions/3.13.12/bin/python3", "-c",
     "import sys,json;sys.path.insert(0,'%s/scripts');from arlib import state;"
     "r=state.Run('%s');print(json.dumps({'term':r.decide_terminal()}))" % (SKILL, RUN)],
    capture_output=True, text=True)
term = json.loads(probe.stdout)["term"]
check("SOLVED with the anchor discharged", term and term[0] == "SOLVED", str(term))

# 16. without the discharge, the same run is PARTIAL and says why
a2 = json.loads((RUN / "anchor.json").read_text())
a2["met"] = None
(RUN / "anchor.json").write_text(json.dumps(a2, indent=2))
probe = subprocess.run(
    ["/Users/andylyu/.workbuddy/binaries/python/versions/3.13.12/bin/python3", "-c",
     "import sys,json;sys.path.insert(0,'%s/scripts');from arlib import state;"
     "r=state.Run('%s');print(json.dumps({'term':r.decide_terminal()}))" % (SKILL, RUN)],
    capture_output=True, text=True)
term = json.loads(probe.stdout)["term"]
check("PARTIAL without the discharge", term and term[0] == "PARTIAL", str(term))
check("PARTIAL reason names the anchor",
      term and "anchored success criterion was not discharged" in term[1], str(term))

# 17. a legacy tree (no anchor_required) is unaffected
legacy = pathlib.Path("/tmp/ar_anchor_legacy")
if legacy.exists():
    shutil.rmtree(legacy)
sh("init", "--run", str(legacy), "--question", "legacy")
m = json.loads((legacy / "run.json").read_text())
del m["anchor_required"]
del m["gates"]["G7"]
(legacy / "run.json").write_text(json.dumps(m, indent=2))
(legacy / "anchor.json").unlink()
probe = subprocess.run(
    ["/Users/andylyu/.workbuddy/binaries/python/versions/3.13.12/bin/python3", "-c",
     "import sys,json;sys.path.insert(0,'%s/scripts');from arlib import state;"
     "r=state.Run('%s');print(json.dumps({'g':r.unmet_gates(),'a':r.anchor_state()}))"
     % (SKILL, legacy)], capture_output=True, text=True)
d = json.loads(probe.stdout)
check("legacy tree has no G7", "G7" not in d["g"], str(d))
check("legacy tree anchor state ok", d["a"]["ok"] is True, str(d))

# 18. statement and latex are now frozen
from importlib import util as _util
spec = _util.spec_from_file_location("dp", SKILL / "scripts" / "arlib" / "dispatch.py")
check("statement frozen", "statement" in open(SKILL / "scripts/arlib/dispatch.py").read()
      .split("CRITERIA_FIELDS = (")[1].split(")")[0])
check("latex frozen", "latex" in open(SKILL / "scripts/arlib/dispatch.py").read()
      .split("CRITERIA_FIELDS = (")[1].split(")")[0])

print()
print("all anchor tests passed" if not fails else f"{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
