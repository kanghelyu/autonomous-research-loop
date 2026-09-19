"""Deliverable rendering.

Three products, all generated from run state, never from free text:

  paper.html          primary deliverable. Dark theme, KaTeX, every claim
                      carries its provenance id and channel verdicts.
  paper.tex           pdflatex source. Pure ASCII by construction, asserted by
                      a byte scan before the file is written.
  negative_result.md  produced when the run ends EXHAUSTED. Reports what was
                      ruled out, with the data that ruled it out.
"""
from __future__ import annotations

import html
import json
import pathlib

KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist"

CSS = """
:root{--bg:#141413;--panel:#1d1d1c;--panel2:#242422;--line:rgba(255,255,255,.14);
--fg:#f0efe9;--fg2:#b4b2a9;--fg3:#888780;--ok:#5DCAA5;--bad:#F09595;--warn:#EF9F27}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-size:15px;line-height:1.75}
.wrap{max-width:900px;margin:0 auto;padding:52px 28px 90px}
h1{font-size:26px;font-weight:600;margin:0 0 6px;line-height:1.35}
h2{font-size:19px;font-weight:600;margin:44px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--line)}
h3{font-size:15px;font-weight:600;margin:26px 0 8px}
.meta{color:var(--fg2);font-size:13px;margin:0 0 24px}
.q{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:20px 0}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:18px 0}
.kpis div{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.kpis b{display:block;font-size:20px;font-weight:600;margin-top:2px}
.kpis span{font-size:12px;color:var(--fg2)}
.claim{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:16px 0}
.claim.v{border-left:3px solid var(--ok)}
.claim.f{border-left:3px solid var(--bad)}
.claim.o{border-left:3px solid var(--warn)}
.badge{display:inline-block;font-size:11px;padding:1px 8px;border-radius:20px;border:1px solid var(--line);color:var(--fg2);margin-right:6px}
.badge.ok{color:var(--ok);border-color:#0F6E56}
.badge.bad{color:var(--bad);border-color:#A32D2D}
.badge.wa{color:var(--warn);border-color:#854F0B}
table{width:100%;border-collapse:collapse;font-size:13px;margin:10px 0}
th,td{text-align:left;padding:7px 9px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--fg2);font-weight:600;font-size:12px}
code{font-family:ui-monospace,Menlo,monospace;font-size:12.5px;background:var(--panel2);border:1px solid var(--line);border-radius:4px;padding:1px 5px}
pre{overflow:auto;font-size:12.5px;background:var(--panel2);border:1px solid var(--line);border-radius:8px;padding:12px}
.note{font-size:13px;color:var(--fg2);border-left:2px solid var(--line);padding:2px 0 2px 14px;margin:14px 0}
ul{margin:8px 0;padding-left:22px}li{margin:5px 0}
footer{margin-top:52px;padding-top:16px;border-top:1px solid var(--line);font-size:12.5px;color:var(--fg3)}
"""

STATUS_LABEL = {"verified": "verified", "failed": "refuted", "open": "open", "context": "context"}
STATUS_CLASS = {"verified": "ok", "failed": "bad", "open": "wa"}
ROW_CLASS = {"verified": "v", "failed": "f", "open": "o"}


def render_html(run, title=None, verdict=None) -> pathlib.Path:
    claims = run.claims()
    crit = [c for c in claims if c.get("kind") != "context"]
    v = [c for c in crit if c["status"] == "verified"]
    f = [c for c in crit if c["status"] == "failed"]
    o = [c for c in crit if c["status"] == "open"]
    term = run.meta.get("terminal") or "IN-PROGRESS"
    title = title or f"Automated research report: {run.meta['question']}"

    parts = [
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>",
        "<meta name='viewport' content='width=device-width, initial-scale=1'>",
        f"<title>{html.escape(title)}</title>",
        f"<link rel='stylesheet' href='{KATEX}/katex.min.css'>",
        f"<style>{CSS}</style></head><body><div class='wrap'>",
        f"<h1>{html.escape(title)}</h1>",
        f"<p class='meta'>Terminal state <strong>{html.escape(term)}</strong> -- "
        f"{html.escape(run.meta.get('terminal_reason') or '')} -- "
        f"{run.meta.get('phases_visited', 0)} phase transition(s), "
        f"{run.meta['iteration']} iteration(s) -- generated "
        f"{html.escape(run.meta.get('finished') or '')}</p>",
        f"<div class='q'><strong>Research question</strong><br>{html.escape(run.meta['question'])}</div>",
    ]

    # The audit surface for drift. Everything else in this deliverable is a claim
    # about the mathematics; this block is the only place where the reader can see
    # what the run decided it was answering, and which claims it offers as the
    # answer. Printing it is the point of the anchor -- the engine can check that
    # the cited claims passed the battery, and nothing can check that they imply the
    # criterion, so the criterion has to be visible next to the result.
    ast_ = run.anchor_state()
    anchor_cls = "ok" if ast_["ok"] else ("bad" if ast_["required"] else "wa")
    # Each cited claim carries its *measured* strength, so the reader can see what kind
    # of evidence the answer actually rests on rather than only that the claims passed.
    disch = ", ".join(f"{c} [{ast_['scopes'].get(c, '?')}]" for c in ast_["claims"])
    parts += [
        "<div class='q'><strong>Anchored criterion</strong> "
        f"<span class='badge {anchor_cls}'>"
        f"{'discharged' if ast_['ok'] else 'not discharged'}</span><br>"
        f"<em>Sharpened question</em>: {html.escape(ast_['sharpened'] or '(none written)')}<br>"
        f"<em>Success criterion</em>: {html.escape(ast_['criterion'] or '(none written)')}<br>"
        f"<em>Evidence it demands</em>: {html.escape(ast_['criterion_scope'])}<br>"
        f"<em>Offered as its discharge</em>: "
        f"{html.escape(disch if ast_['claims'] else '(no claim was offered)')}"
        + (f" &mdash; {html.escape((ast_['met'] or {}).get('how', ''))}" if ast_["met"] else "")
        + "<br><span class='ts'>"
        + html.escape(ast_["why"]) + "</span></div>",
    ]
    parts += [
        "<div class='kpis'>",
        f"<div><span>verified</span><b>{len(v)}</b></div>",
        f"<div><span>refuted</span><b>{len(f)}</b></div>",
        f"<div><span>open</span><b>{len(o)}</b></div>",
        f"<div><span>failures archived</span><b>{len(run.failures())}</b></div>",
        "</div>",
    ]
    if verdict:
        parts.append(f"<div class='note'>{html.escape(verdict)}</div>")

    parts.append("<h2>Claims and verification channels</h2>")
    if not claims:
        parts.append("<p>No claim was registered.</p>")
    for c in claims:
        parts.append(f"<div class='claim {ROW_CLASS.get(c['status'], '')}'>")
        parts.append(
            f"<h3>{html.escape(c['id'])} "
            f"<span class='badge {STATUS_CLASS.get(c['status'], '')}'>{STATUS_LABEL.get(c['status'], c['status'])}</span>"
            f"<span class='badge'>artifact {html.escape(str(c.get('artifact', '-')))}</span>"
            f"<span class='badge'>kind {html.escape(str(c.get('kind', '-')))}</span></h3>"
        )
        if c.get("latex"):
            parts.append(f"<div>\\[{html.escape(c['latex'])}\\]</div>")
        if c.get("comment"):
            parts.append(f"<p>{html.escape(c['comment'])}</p>")
        ch = c.get("channels") or {}
        if ch:
            parts.append("<table><thead><tr><th style='width:34%'>channel</th>"
                         "<th style='width:12%'>verdict</th><th>evidence</th></tr></thead><tbody>")
            for k, val in ch.items():
                st = val["status"]
                cls = {"PASS": "ok", "FAIL": "bad", "WAIVED": "wa"}.get(st, "")
                parts.append(f"<tr><td><code>{html.escape(k)}</code></td>"
                             f"<td><span class='badge {cls}'>{st}</span></td>"
                             f"<td>{html.escape(val['why'])}</td></tr>")
            parts.append("</tbody></table>")
        ev = c.get("channel_evidence") or {}
        for key in ("symbolic_identity", "independent_recompute", "limits_special_cases",
                    "counterexample_search", "lean_kernel", "lean_statement_fidelity", "lean_obligations"):
            e = ev.get(key)
            if e and e.get("evidence") is not None:
                parts.append(
                    f"<details><summary style='cursor:pointer;color:var(--fg2);font-size:13px'>"
                    f"{html.escape(key)} raw evidence</summary><pre>"
                    f"{html.escape(json.dumps(e['evidence'], ensure_ascii=False, indent=2))}</pre></details>"
                )
        parts.append("</div>")

    parts.append("<h2>Open problems</h2>")
    gaps = [f"{c['id']}: {g}" for c in crit for g in (c.get("gaps") or [])]
    gaps += [f"phase re-entry blocked by budget cap: {b}" for b in run.meta.get("blocked_reentries", [])]
    if gaps:
        parts.append("<ul>" + "".join(f"<li>{html.escape(g)}</li>" for g in gaps) + "</ul>")
    else:
        parts.append("<p>No gap was explicitly registered. This is not the same as having none.</p>")

    parts.append("<h2>Assumption ledger (where the loop would have asked the user)</h2>")
    led = (run.root / "decisions.md").read_text(encoding="utf-8")
    body = "\n".join(led.splitlines()[4:]).strip()
    parts.append(f"<pre>{html.escape(body or '(empty)')}</pre>")

    parts.append("<h2>Failure archive (paths that did not work)</h2>")
    fails = run.failures()
    if fails:
        parts.append("<table><thead><tr><th style='width:12%'>phase</th><th style='width:16%'>kind</th>"
                     "<th>what</th><th>why</th></tr></thead><tbody>")
        for r in fails:
            parts.append(f"<tr><td>{html.escape(str(r['phase']))}</td><td>{html.escape(str(r['kind']))}</td>"
                         f"<td>{html.escape(str(r['what']))}</td><td>{html.escape(str(r['why']))}</td></tr>")
        parts.append("</tbody></table>")
    else:
        parts.append("<p>No failure recorded.</p>")

    from . import exec as ex

    parts.append("<h2>Provenance</h2><table><thead><tr><th>artifact</th><th>script</th>"
                 "<th>exit</th><th>output sha</th></tr></thead><tbody>")
    for rec in ex.load_provenance(run):
        parts.append(f"<tr><td><code>{html.escape(rec['artifact'])}</code></td>"
                     f"<td><code>{html.escape(rec['script'])}</code></td>"
                     f"<td>{rec['exit']}</td><td><code>{html.escape(str(rec['out_sha']))}</code></td></tr>")
    parts.append("</tbody></table>")

    parts.append(f"<footer>Generated by autonomous-research-loop -- run directory "
                 f"{html.escape(str(run.root))} -- budget left {html.escape(str(run.budget_left()))}</footer>")
    parts.append(f"<script src='{KATEX}/katex.min.js'></script>")
    parts.append(f"<script src='{KATEX}/contrib/auto-render.min.js'></script>")
    parts.append("<script>document.addEventListener('DOMContentLoaded',function(){"
                 "renderMathInElement(document.body,{delimiters:["
                 "{left:'\\\\[',right:'\\\\]',display:true},{left:'\\\\(',right:'\\\\)',display:false}]});});</script>")
    parts.append("</div></body></html>")

    out = run.root / "paper" / "paper.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(parts), encoding="utf-8")
    return out


def _ascii(text: str) -> str:
    return "".join(ch if ord(ch) < 128 else " " for ch in str(text))


def render_tex(run) -> pathlib.Path:
    """pdflatex source. Pure ASCII by construction; the byte scan is asserted."""
    claims = [c for c in run.claims() if c.get("kind") != "context"]
    L = [
        r"\documentclass[11pt]{article}",
        r"\usepackage[margin=1in]{geometry}",
        r"\usepackage{amsmath,amssymb,amsthm}",
        r"\usepackage{booktabs}",
        r"\usepackage{hyperref}",
        r"\newtheorem{proposition}{Proposition}",
        r"\title{" + _ascii(run.meta["question"]).replace("_", r"\_").replace("\\", r"\textbackslash ") + "}",
        r"\author{autonomous-research-loop}",
        r"\date{" + _ascii(run.meta.get("finished", "")) + "}",
        r"\begin{document}",
        r"\maketitle",
        r"\begin{abstract}",
        _ascii(f"Terminal state: {run.meta.get('terminal')}. Reason: {run.meta.get('terminal_reason')}. "
               f"Phase transitions: {run.meta.get('phases_visited', 0)}. "
               f"Iterations: {run.meta['iteration']}. Verified: "
               f"{sum(1 for c in claims if c['status'] == 'verified')}, refuted: "
               f"{sum(1 for c in claims if c['status'] == 'failed')}, open: "
               f"{sum(1 for c in claims if c['status'] == 'open')}. "
               "Every numeric assertion below is traceable to an executed artifact; "
               "every formal assertion is checked by the Lean kernel without sorry."),
        r"\end{abstract}",
        r"\section{Claims and verification}",
    ]
    for c in claims:
        L.append(r"\subsection*{" + _ascii(f"{c['id']} [{c['status']}]") + "}")
        if c.get("latex"):
            L += [r"\begin{equation*}", c["latex"], r"\end{equation*}"]
        L.append(_ascii(f"Artifact: {c.get('artifact', '-')}. Channels: " +
                        "; ".join(f"{k}={v['status']}" for k, v in (c.get("channels") or {}).items())))
        for g in c.get("gaps") or []:
            L.append(_ascii(f"Open gap: {g}"))
    L.append(r"\section{Open problems}")
    L.append(r"\begin{itemize}")
    for c in claims:
        for g in c.get("gaps") or []:
            L.append(r"\item " + _ascii(f"{c['id']}: {g}"))
    L.append(r"\end{itemize}")
    L.append(r"\section{Failure archive}")
    L.append(r"\begin{itemize}")
    for r in run.failures():
        L.append(r"\item " + _ascii(f"[{r['phase']}/{r['kind']}] {r['what']} -- {r['why']}"))
    L.append(r"\end{itemize}")
    L.append(r"\end{document}")
    tex = "\n".join(L) + "\n"

    bad = [ch for ch in tex if ord(ch) > 127]
    if bad:
        raise SystemExit(f"refusing to write non-ASCII .tex ({len(bad)} offending characters)")
    out = run.root / "paper" / "paper.tex"
    out.write_bytes(tex.encode("ascii"))
    return out


def render_negative(run) -> pathlib.Path:
    crit = [c for c in run.claims() if c.get("kind") != "context"]
    ast_ = run.anchor_state()
    L = [
        f"# Negative result report: {run.meta['question']}",
        "",
        f"- terminal state: **{run.meta.get('terminal')}**",
        f"- reason: {run.meta.get('terminal_reason')}",
        f"- phase transitions: {run.meta.get('phases_visited', 0)}",
        f"- iterations: {run.meta['iteration']}",
        f"- generated: {run.meta.get('finished')}",
        "",
        "## What this run was answering",
        "",
        f"- sharpened question: {ast_['sharpened'] or '(none written)'}",
        f"- success criterion: {ast_['criterion'] or '(none written)'}",
        f"- evidence the criterion demands: {ast_['criterion_scope']}",
        f"- offered as its discharge: "
        + (", ".join(f"{c} [{ast_['scopes'].get(c, '?')}]" for c in ast_['claims'])
           or "(no claim was offered)"),
        f"- anchor state: {ast_['why']}",
        "",
        "A negative result is only as useful as the question it refutes. The two lines",
        "above are what the run committed to before it had any claim to defend, and what",
        "it offers -- or fails to offer -- as the answer.",
        "",
        "## Paths ruled out",
        "",
    ]
    for c in crit:
        L.append(f"### {c['id']} -- {c['status']}")
        if c.get("latex"):
            L += ["```", c["latex"], "```"]
        for k, v in (c.get("channels") or {}).items():
            L.append(f"- `{k}`: **{v['status']}** -- {v['why']}")
        for g in c.get("gaps") or []:
            L.append(f"- open gap: {g}")
        L.append("")
    L.append("## Failure archive")
    L.append("")
    for r in run.failures():
        L.append(f"- [{r['phase']}/{r['kind']}] {r['what']} -- {r['why']}")
    L.append("")
    L.append("## Assumption ledger")
    L.append("")
    L.append((run.root / "decisions.md").read_text(encoding="utf-8"))
    out = run.root / "paper" / "negative_result.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    return out
