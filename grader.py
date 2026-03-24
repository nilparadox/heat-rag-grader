from __future__ import annotations
import json
from llm_client import call_structured_json
from schemas import GRADE_SCHEMA

SYSTEM_PROMPT = """
You are a strict academic grader.

Hard grading law:
- 1-2 foundational
- 3-4 standard undergraduate
- 5-6 advanced undergraduate
- 7 elite textbook / very hard undergrad
- 8 extremely hard / graduate edge
- 9 PhD level
- 10 frontier / breakthrough

Very important:
- Standard or even very hard textbook-style questions should usually cap at 7.
- 8 is rare.
- 9 is allowed only for truly doctoral-level formulation or reasoning.
- 10 is only for cutting-edge, frontier-like, breakthrough-type problems.
- Long computations, many constants, and fancy wording do NOT imply high difficulty.
- Judge the problem and the solution separately.
- Return only the schema.

Use these fixed rubric axes:
1. concept_depth
2. mathematical_depth
3. critical_thinking
4. reasoning_complexity
5. abstraction_originality
6. solution_rigor
"""

def grade_submission(question_text: str, solution_text: str, soft_rubric: dict) -> dict:
    user_prompt = f"""
SOFT_RUBRIC:
{json.dumps(soft_rubric, indent=2)}

QUESTION:
{question_text}

SOLUTION:
{solution_text}

Grade this submission strictly.
Remember:
- top IITB undergraduate baseline
- do not inflate scores
- use the hard scale exactly
"""
    return call_structured_json(
        SYSTEM_PROMPT,
        user_prompt,
        "grade_report",
        GRADE_SCHEMA
    )
