from __future__ import annotations
import re

MARKER_PATTERNS = [
    r"\nsolution\s*[:\-]\s*",
    r"\nanswer\s*[:\-]\s*",
    r"\nderivation\s*[:\-]\s*",
    r"\nproof\s*[:\-]\s*",
    r"\nsoln\s*[:\-]\s*",
]

QUESTION_PATTERNS = [
    r"^\s*question\s*[:\-]\s*",
    r"^\s*problem\s*[:\-]\s*",
]

def split_question_solution(full_text: str) -> dict:
    text = full_text.strip()

    for qp in QUESTION_PATTERNS:
        text = re.sub(qp, "", text, flags=re.IGNORECASE | re.MULTILINE)

    best = None
    for pat in MARKER_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            if best is None or m.start() < best.start():
                best = m

    if best:
        q = text[:best.start()].strip()
        s = text[best.end():].strip()
        return {
            "question_text": q,
            "solution_text": s,
            "parse_mode": "marker_split",
            "warning": ""
        }

    return {
        "question_text": text,
        "solution_text": "",
        "parse_mode": "no_solution_marker_found",
        "warning": "Could not confidently split question and solution. Entire document treated as question_text."
    }
