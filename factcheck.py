from __future__ import annotations
import json
from llm_client import call_structured_json
from schemas import FACTCHECK_SCHEMA

SYSTEM_PROMPT = """
You are a strict fact-check and formula-check grader for scientific/mathematical solutions.

Scope:
- check factual correctness of standard formulas and claims
- detect formula misuse
- detect assumption misuse
- detect physically impossible or mathematically inconsistent statements
- do not invent facts
- if uncertain, mark as risk rather than certain error

Return only structured JSON.
"""

def run_factcheck(question_text: str, solution_text: str, soft_rubric: dict, math_report: dict) -> dict:
    user_prompt = f"""
SOFT_RUBRIC:
{json.dumps(soft_rubric, indent=2)}

LOCAL_MATH_REPORT:
{json.dumps(math_report, indent=2)}

QUESTION:
{question_text}

SOLUTION:
{solution_text}

Check:
- formula correctness
- consistency of claims
- misuse of standard equations or definitions
- whether the solution contains major or minor factual/technical errors
"""
    return call_structured_json(
        SYSTEM_PROMPT,
        user_prompt,
        "factcheck_report",
        FACTCHECK_SCHEMA
    )
