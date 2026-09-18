"""Local deterministic final-answer matcher; never eval model-produced text."""
import ast
import json
import re
import sympy as sp


def final_answer(text):
    markers = list(re.finditer(r"(?im)^\s*ANSWER\s*:\s*", text))
    if markers:
        return text[markers[-1].end():].strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[-1] if lines else ""


def number(value):
    if value is None or isinstance(value, bool):
        raise ValueError("invalid numeric member")
    text = str(value).strip().replace("^", "**")
    text = re.sub(r"(?i)^(?:the\s+)?answer\s+is\s+", "", text).rstrip(".")
    if not text or len(text) > 2000:
        raise ValueError("invalid expression size")
    tree = ast.parse(text, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > 100:
        raise ValueError("expression too complex")
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return sp.Rational(str(node.value))
        if isinstance(node, ast.Name) and not node.id.startswith("_"):
            return {"pi": sp.pi, "E": sp.E}.get(node.id, sp.Symbol(node.id))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            val = visit(node.operand)
            return val if isinstance(node.op, ast.UAdd) else -val
        if isinstance(node, ast.BinOp):
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Add): return left + right
            if isinstance(node.op, ast.Sub): return left - right
            if isinstance(node.op, ast.Mult): return left * right
            if isinstance(node.op, ast.Div): return left / right
            if isinstance(node.op, ast.Pow) and right.is_number and abs(right) <= 100:
                if any(isinstance(child, ast.Pow) for child in ast.walk(node.left)):
                    raise ValueError("nested power not permitted")
                if left.is_Rational and max(abs(int(left.p)).bit_length(), int(left.q).bit_length()) * max(1, abs(float(right))) > 4096:
                    raise ValueError("power result too large")
                return left ** right
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in ("sqrt", "log", "exp", "sin", "cos")
                and len(node.args) == 1 and not node.keywords):
            return getattr(sp, node.func.id)(visit(node.args[0]))
        raise ValueError("unsupported expression")
    result = visit(tree.body)
    if result.has(sp.nan, sp.zoo, sp.oo, -sp.oo):
        raise ValueError("nonfinite expression")
    return result


def equivalent(left, right):
    difference = sp.simplify(number(left) - number(right))
    return difference == 0 or (not difference.free_symbols and abs(float(difference)) <= 1e-6)


def strict_json(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=pairs)


def d1_match(text, gold):
    try:
        ans = final_answer(text)
        fmt, val = gold.get("answer_format", "exact"), gold.get("value")
        if fmt == "exact": return ans.lower() == str(val).strip().lower()
        if fmt == "numeric": return bool(equivalent(ans, val))
        if fmt == "expression": return sp.simplify(number(ans) - number(val)) == 0
        if fmt == "inequality":
            norm = lambda s: str(s).replace(" ", "").replace("≤", "<=").replace("≥", ">=").lower()
            return norm(ans) == norm(val)
        if fmt == "set" and ans.startswith("{"):
            # Numeric set notation, not a JSON object.
            end = ans.index("}")
            if ans[end+1:].strip(): raise ValueError("trailing set content")
            obj = [s.strip() for s in ans[1:end].split(",") if s.strip()]
        else:
            obj = strict_json(ans)
        if fmt == "matrix":
            return (type(obj) is list and len(obj) == len(val)
                    and all(type(a) is list and len(a) == len(b)
                            and all(equivalent(x, y) for x, y in zip(a, b)) for a, b in zip(obj, val)))
        if fmt == "json":
            return (type(obj) is dict and set(obj) == set(val)
                    and all((type(obj[k]) is bool and obj[k] == v) if type(v) is bool
                            else equivalent(obj[k], v) for k, v in val.items()))
        if fmt == "set":
            return type(obj) is list and {str(sp.simplify(number(x))) for x in obj} == {str(sp.simplify(number(x))) for x in val}
        if fmt == "triples":
            if type(obj) is not list or any(type(t) is not list for t in obj): return False
            normalize = lambda rows: {tuple(sorted(str(sp.simplify(number(x))) for x in row)) for row in rows}
            return normalize(obj) == normalize(val)
        return False
    except (ValueError, TypeError, SyntaxError, KeyError, OverflowError, ZeroDivisionError, RecursionError):
        return False


def public_judge_payload(task, answer):
    """Allowlisted projection; gold, arm and model never enter the payload."""
    return {"question": task["question"], "answer": answer["answer"]}
