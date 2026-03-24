from __future__ import annotations
import re
from sympy import sympify, N

ARITH_CHARS = set("0123456789+-*/().,^% eE")

def _clean_expr(expr: str) -> str:
    expr = expr.strip()
    expr = expr.replace("^", "**")
    expr = expr.replace("×", "*")
    expr = expr.replace("÷", "/")
    expr = expr.replace("–", "-")
    expr = expr.replace("−", "-")
    expr = expr.replace("{", "(").replace("}", ")")
    expr = expr.replace("[", "(").replace("]", ")")
    expr = re.sub(r"\\times", "*", expr)
    expr = re.sub(r"\\cdot", "*", expr)
    expr = re.sub(r"\\left|\right", "", expr)
    expr = re.sub(r"\\,", "", expr)
    expr = re.sub(r"\b(pi)\b", "pi", expr)
    expr = re.sub(r"(?<![A-Za-z])(\d+)\s*%", r"(\1/100)", expr)
    expr = re.sub(r"\s+", "", expr)
    return expr

def _simple_arith_only(expr: str) -> bool:
    if not expr:
        return False
    return all(ch in ARITH_CHARS or ch.isalpha() for ch in expr)

def _safe_eval(expr: str):
    expr = _clean_expr(expr)
    if not _simple_arith_only(expr):
        raise ValueError("Expression contains unsupported characters.")
    return float(N(sympify(expr)))

def _extract_candidate_equalities(text: str):
    lines = [x.strip() for x in text.splitlines() if "=" in x]
    pairs = []
    for line in lines:
        if len(line) > 180:
            continue
        if line.count("=") != 1:
            continue
        left, right = [x.strip() for x in line.split("=", 1)]
        if not left or not right:
            continue
        if re.search(r"[A-Za-z]{2,}", left) or re.search(r"[A-Za-z]{2,}", right):
            # allow short variable names but skip heavy symbolic lines
            if not re.fullmatch(r"[A-Za-z]?\s*[\d\.\+\-\*/\(\)\^\s,%eE]+", left) and not re.fullmatch(r"[\d\.\+\-\*/\(\)\^\s,%eE]+", left):
                continue
            if not re.fullmatch(r"[A-Za-z]?\s*[\d\.\+\-\*/\(\)\^\s,%eE]+", right) and not re.fullmatch(r"[\d\.\+\-\*/\(\)\^\s,%eE]+", right):
                continue
        pairs.append((line, left, right))
    return pairs[:20]

def run_math_check(solution_text: str) -> dict:
    if not solution_text.strip():
        return {
            "checked": 0,
            "passed": 0,
            "failed": 0,
            "skipped": 0,
            "examples": [],
            "summary": "No solution text available for local math checking."
        }

    pairs = _extract_candidate_equalities(solution_text)
    checked = 0
    passed = 0
    failed = 0
    skipped = 0
    examples = []

    for raw, left, right in pairs:
        try:
            lv = _safe_eval(re.sub(r"^[A-Za-z]\s*", "", left))
            rv = _safe_eval(re.sub(r"^[A-Za-z]\s*", "", right))
            checked += 1
            ok = abs(lv - rv) <= max(1e-6, 1e-4 * max(abs(lv), abs(rv), 1.0))
            if ok:
                passed += 1
            else:
                failed += 1
            if len(examples) < 8:
                examples.append({
                    "line": raw,
                    "left_value": lv,
                    "right_value": rv,
                    "match": ok
                })
        except Exception:
            skipped += 1

    summary = f"Local math check evaluated {checked} numeric equalities: {passed} passed, {failed} failed, {skipped} skipped."
    return {
        "checked": checked,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "examples": examples,
        "summary": summary
    }
