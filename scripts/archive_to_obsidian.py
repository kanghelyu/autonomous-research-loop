#!/usr/bin/env python3
"""Archive ARL run records and lessons into the Obsidian vault."""
import json, os, glob, re, shutil

ARL = os.environ.get("ARL_WORKSPACE") or os.path.expanduser("~/ARL")
VAULT = os.environ.get("ARL_OBSIDIAN",
                       os.path.expanduser("~/Documents/Obsidian Vault/ARL-科研运行记录"))
RUNS = os.path.join(VAULT, "runs")
os.makedirs(RUNS, exist_ok=True)

reg = {}
for line in open(os.path.join(ARL, "runs", "registry.jsonl")):
    if line.strip():
        d = json.loads(line)
        reg[d.get("id", "")] = d

# ---------- index ----------
rows = []
for f in sorted(glob.glob(os.path.join(ARL, "runs", "*", "RECORD.md"))):
    rid = os.path.basename(os.path.dirname(f))
    d = reg.get(rid, {})
    term = d.get("terminal") or "?"
    if term == "?":
        mb = re.search(r"(SOLVED|PARTIAL|REFUTED|ABANDONED|DONE)", body if 'body' in dir() else open(os.path.join(ARL, "runs", rid, "RECORD.md")).read())
        if mb:
            term = mb.group(1)
    body = open(f).read() if False else open(os.path.join(ARL, "runs", rid, "RECORD.md")).read()
    m = re.search(r"(\d+) assertion", body)
    rows.append((rid, term, m.group(1) if m else "-"))

idx = ["---", "tags: [ARL, 科研, 索引]", "---", "",
       "# ARL 科研运行记录（索引）", "",
       "自动科研引擎（ARL / autonomous-research-loop）每次 run 的**记录与教训**归档。",
       "引擎本体在 `~/下载/ar-linux-bundle/ARL`；项目文档在 `masa-selection-2026-09-20`。", "",
       "## 运行总览", "",
       "| run | 终端状态 | verified | 记录 |", "|---|---|---|---|"]
for rid, term, n in rows:
    idx.append(f"| `{rid}` | {term} | {n} | [[runs/{rid}\\|记录]] |")
idx += ["", "## 相关笔记", "", "- [[教训与库事实]] — 跨 run 累积的教训与库事实（写 Lean 前先读）",
        "- [[引擎问题台账]] — 引擎/工作流层发现（交 weekly job）", ""]
open(os.path.join(VAULT, "ARL 科研运行记录.md"), "w").write("\n".join(idx))

# ---------- per-run notes ----------
for f in sorted(glob.glob(os.path.join(ARL, "runs", "*", "RECORD.md"))):
    rid = os.path.basename(os.path.dirname(f))
    d = reg.get(rid, {})
    retro_f = os.path.join(ARL, "retro", rid + ".md")
    retro = open(retro_f).read() if os.path.exists(retro_f) else "（无 retro）"
    head = ["---", "tags: [ARL, 科研, run]", f"run: {rid}", f"terminal: {d.get('terminal', '?')}",
            "---", "", f"# {rid}", "",
            f"- 终端状态：**{d.get('terminal', '?')}**",
            f"- 引擎记录：`{f}`",
            f"- 问题（截断）：{(d.get('question') or '')[:400]}", "",
            "## 回顾（教训）", ""]
    open(os.path.join(RUNS, rid + ".md"), "w").write("\n".join(head) + retro)

# ---------- lessons ----------
lessons_path = os.path.join(ARL, "workflow", "lessons.md")
if os.path.exists(lessons_path):
    body = open(lessons_path).read()
    src_note = "> single source: `$WS/workflow/lessons.md` (this note is generated from it)"
else:
    body = "(workflow/lessons.md not found in this workspace)"
    src_note = "> warning: workflow/lessons.md missing; nothing to render"
note = ("---\ntags: [ARL, 科研, 教训]\n---\n\n"
        "# 教训与库事实（跨 run）\n\n"
        "**写 Lean 之前先读这页。** 每条都至少让一个 run 多花一轮编译或产生一次假 FAIL。\n\n"
        + src_note + "\n\n" + body)
open(os.path.join(VAULT, "教训与库事实.md"), "w").write(note)

# ---------- issues ----------
iss = os.path.join(ARL, "ISSUES.md")
body = open(iss).read() if os.path.exists(iss) else "（无 ISSUES.md）"
open(os.path.join(VAULT, "引擎问题台账.md"), "w").write(
    "---\ntags: [ARL, 引擎, 问题]\n---\n\n# 引擎问题台账\n\n"
    f"来源：`{iss}`（由引擎 ledger 生成）。\n\n" + body)

print("archived:", len(rows), "runs ->", VAULT)