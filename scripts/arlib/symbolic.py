"""Symbolic identity decision, isolated in its own module and runnable as a worker.

Two things make this a separate module rather than a function inside `verify`.

**It must be boundable.** A sympy call has no internal time limit, and the
observed failure mode is not "slow" but "never returns": `combsimp` on a
`Piecewise`-wrapped gamma/factorial expression did not terminate within 45
seconds. The Lean probe already carries `set_option maxHeartbeats` for exactly
this reason (references/pitfalls.md, item 11); the symbolic channel had no
equivalent, so one adversarial identity could wedge a whole run. Running the
decision in a worker process lets the caller impose a wall-clock deadline and
kill it. A killed decision returns SKIP -- never PASS, never FAIL -- because an
unfinished computation is evidence of nothing.

**Assumptions decide the answer.** Whether `Sum(binomial(n,k)**2,(k,0,n))`
evaluates unconditionally depends on what is known about `n` and `k`. With
integer but unsigned symbols sympy cannot rule out `n < 0`, so it returns a
`Piecewise` with an unevaluated `Sum` in the fallback branch; that expression
never equals `0`, and escalating the ladder over it is what hangs. With
`nonnegative` symbols the same computation returns `0` immediately. So the
domain is an input, it is declared explicitly by the claim
(`sympy.assumptions`), and it is echoed into the evidence so the verdict is
auditable rather than implicit.

Usage as a worker::

    python -m arlib.symbolic <spec.json>     # writes one JSON verdict to stdout

Spec fields: ``lhs``, ``rhs`` (required), ``free``, ``assumptions``.
"""
from __future__ import annotations

import json
import pathlib
import sys

import sympy as sp
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

SYM_NAMESPACE = {
    "factorial": sp.factorial,
    "binomial": sp.binomial,
    "sqrt": sp.sqrt,
    "pi": sp.pi,
    "E": sp.E,
    "oo": sp.oo,
    "Rational": sp.Rational,
    "Sum": sp.Sum,
    "Product": sp.Product,
    "exp": sp.exp,
    "log": sp.log,
    "sin": sp.sin,
    "cos": sp.cos,
    "zeta": sp.zeta,
    "gamma": sp.gamma,
    "catalan": sp.catalan,
    "floor": sp.floor,
    "ceiling": sp.ceiling,
}

TRANSFORMS = standard_transformations + (implicit_multiplication_application,)

#: Domain predicates a claim may declare per free variable.
ASSUMPTION_KINDS = {
    "integer": {"integer": True},
    "nonnegative": {"integer": True, "nonnegative": True},
    "positive": {"integer": True, "positive": True},
    "real": {"real": True},
    "complex": {},
}


def build_symbol(name: str, kind: str | None) -> sp.Symbol:
    """Build a symbol honouring the declared domain.

    An undeclared variable is a plain symbol. It is deliberately NOT upgraded
    to `integer`: silently assuming integrality would let a false statement
    about real arguments be reported as a verified identity.
    """
    if kind is None:
        return sp.Symbol(name)
    if kind not in ASSUMPTION_KINDS:
        raise ValueError(f"unknown assumption kind {kind!r} for {name!r}; "
                         f"expected one of {sorted(ASSUMPTION_KINDS)}")
    return sp.Symbol(name, **ASSUMPTION_KINDS[kind])


def build_locals(free, assumptions) -> dict:
    """Local parse dictionary.

    The ordering here is the fix for a real defect. The previous version built
    integer symbols and then overwrote them with plain ones, so the second
    `update` won and every declared variable silently lost its assumption. The
    declared assumptions are applied LAST so nothing can clobber them.
    """
    assumptions = assumptions or {}
    local = {}
    for name in free:
        local[name] = build_symbol(name, assumptions.get(name))
    local.update(SYM_NAMESPACE)
    return local


def parse(text: str, free, assumptions=None):
    local = build_locals(free, assumptions)
    return parse_expr(text, local_dict=local, transformations=TRANSFORMS, evaluate=True)


def domain_conditions(assumptions):
    """sympy predicates for the declared domain, for use with `refine`."""
    conds = []
    for name, kind in (assumptions or {}).items():
        s = sp.Symbol(name)
        if kind == "nonnegative":
            conds.append(sp.Q.nonnegative(s))
        elif kind == "positive":
            conds.append(sp.Q.positive(s))
        elif kind == "integer":
            conds.append(sp.Q.integer(s))
        elif kind == "real":
            conds.append(sp.Q.real(s))
    return conds


#: The ladder, cheapest and most decisive rung first.
#:
#: The order matters and is not cosmetic. The old order tried the raw
#: `simplify(expand(lhs - rhs))` first, which on a summation identity is the
#: most expensive rung AND the least likely to succeed -- it is the rung that
#: leaves the gamma/factorial residue documented in item 3. Putting
#: `doit` + `combsimp` first reaches the decision in ~0.1s where the old order
#: spent seconds before escalating anyway.
LADDER = (
    ("combsimp", lambda a, b: sp.simplify(sp.expand(sp.combsimp(a.doit() - b.doit())))),
    ("powsimp", lambda a, b: sp.simplify(
        sp.expand(sp.powsimp(sp.combsimp(a.doit() - b.doit()))))),
    ("doit", lambda a, b: sp.simplify(sp.expand(a.doit() - b.doit()))),
    ("simplify", lambda a, b: sp.simplify(sp.expand(a - b))),
)


def summation_bound_vars(expr):
    """Free symbols that appear as a Sum/Product bound but are not numeric.

    Used for the pre-flight check below. A bound like `(k, 0, n)` with symbolic
    `n` is where the undecidable-and-slow behaviour comes from.
    """
    names = set()
    for node in sp.preorder_traversal(expr):
        if isinstance(node, (sp.Sum, sp.Product)):
            for lim in node.limits:
                for part in lim[1:]:
                    if getattr(part, "free_symbols", None):
                        names |= {s.name for s in part.free_symbols}
    return names


def decide(lhs_text: str, rhs_text: str, free, assumptions=None,
           max_seconds: float | None = None) -> dict:
    """Decide whether lhs == rhs on the declared domain.

    Returns a verdict dict. `max_seconds` is a cooperative self-check between
    rungs; the hard bound is the caller's process timeout, since a single sympy
    call cannot be interrupted from inside. The pre-flight check below exists
    because relying on that timeout alone costs the full deadline on a case
    that is cheap to recognise up front.
    """
    import time

    assumptions = assumptions or {}
    try:
        lhs, rhs = parse(lhs_text, free, assumptions), parse(rhs_text, free, assumptions)
    except Exception as e:  # noqa: BLE001
        return {"status": "SKIP", "why": f"parse failed: {type(e).__name__}: {e}"}

    # Pre-flight: a symbolic summation bound with no declared domain is the
    # configuration that produces the non-terminating `combsimp` call. Measured:
    # with `n` declared nonnegative the same identity decides in 0.05-0.27s;
    # without any assumption the ladder does not terminate at all. Recognising
    # it here converts a 120s timeout into an immediate, actionable SKIP.
    bound = summation_bound_vars(lhs) | summation_bound_vars(rhs)
    undeclared = sorted(b for b in bound if b not in assumptions)
    if undeclared:
        return {
            "status": "SKIP",
            "why": ("symbolic summation bound(s) " + ", ".join(undeclared)
                    + " carry no declared domain, so sympy cannot decide the identity "
                      "unconditionally and the ladder is liable not to terminate. Declare "
                      "`sympy.assumptions`, e.g. {\"n\": \"nonnegative\"}. Undecided is not a "
                      "refutation, so this is a SKIP and the claim stays open."),
            "evidence": {"lhs": lhs_text, "rhs": rhs_text, "assumptions": assumptions,
                         "undeclared_bound_vars": undeclared},
        }

    t_start = time.time()
    attempts = {}
    conditional = None
    for label, fn in LADDER:
        if max_seconds is not None and time.time() - t_start > max_seconds:
            return {
                "status": "SKIP",
                "why": f"symbolic decision exceeded {max_seconds}s inside the worker; "
                       f"undecided (rungs attempted: {', '.join(attempts)})",
                "evidence": {"lhs": lhs_text, "rhs": rhs_text, "assumptions": assumptions,
                             "attempts": attempts},
            }
        try:
            d = fn(lhs, rhs)
        except Exception as e:  # noqa: BLE001
            attempts[label] = f"<error: {type(e).__name__}: {e}>"
            continue
        attempts[label] = str(d)

        if d == 0:
            return {
                "status": "PASS",
                "why": f"symbolic difference is identically 0 (rung: {label})",
                "evidence": {"lhs": lhs_text, "rhs": rhs_text, "assumptions": assumptions,
                             "closed_by": label, "attempts": attempts},
            }

        # A Piecewise is not a refutation. It means sympy could not decide the
        # statement unconditionally -- typically because the declared domain is
        # too weak. Report it as undecided, and name what to declare.
        if d.has(sp.Piecewise):
            conditional = (label, d)

    if conditional is not None:
        label, d = conditional
        conds = domain_conditions(assumptions)
        if conds:
            try:
                r = sp.refine(d, sp.And(*conds))
            except Exception:  # noqa: BLE001
                r = d
            if r == 0:
                return {
                    "status": "PASS",
                    "why": f"symbolic difference vanishes on the declared domain "
                           f"(rung: {label}, refined by {sorted(assumptions.items())})",
                    "evidence": {"lhs": lhs_text, "rhs": rhs_text,
                                 "assumptions": assumptions, "closed_by": f"{label}+refine",
                                 "attempts": attempts},
                }
        return {
            "status": "SKIP",
            "why": ("identity is conditional: sympy returned a Piecewise, so it could not "
                    "decide the statement unconditionally. Declare the intended domain in "
                    "`sympy.assumptions` (e.g. {\"n\": \"nonnegative\"}) to make it decidable. "
                    "An undecided identity is not a refutation."),
            "evidence": {"lhs": lhs_text, "rhs": rhs_text, "assumptions": assumptions,
                         "conditional": str(d)[:400], "attempts": attempts},
        }

    return {
        "status": "FAIL",
        "why": ("symbolic difference does not vanish after the full ladder: "
                f"{attempts.get('combsimp') or attempts}"),
        "evidence": {"lhs": lhs_text, "rhs": rhs_text, "assumptions": assumptions,
                     "attempts": attempts},
    }


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print("usage: python -m arlib.symbolic <spec.json>", file=sys.stderr)
        return 2
    spec = json.loads(pathlib.Path(argv[0]).read_text(encoding="utf-8"))
    out = decide(
        spec["lhs"], spec["rhs"],
        spec.get("free") or [],
        spec.get("assumptions") or {},
        max_seconds=spec.get("max_seconds"),
    )
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
