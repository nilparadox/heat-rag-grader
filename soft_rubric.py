from __future__ import annotations
import json
from llm_client import call_structured_json
from schemas import SOFT_RUBRIC_SCHEMA

SYSTEM_PROMPT = """
You are building a question-specific soft rubric for grading a student-submitted problem and solution.

Important calibration:
- Audience is top IIT Bombay undergraduate scale.
- Score inflation is forbidden.
- Level 6-7 already means very hard advanced undergraduate.
- Level 8 is extremely hard and rare.
- Level 9 is PhD level.
- Level 10 is frontier/cutting-edge only.
- Long algebra or ugly notation alone does not increase true difficulty.

Return only the structured rubric information requested by schema.
"""

def build_soft_rubric(question_text: str, solution_text: str) -> dict:
    user_prompt = f"""
QUESTION:
{question_text}

SOLUTION:
{solution_text}

Build a question-specific soft rubric.
Focus on:
- likely domain and subdomain
- type of question
- expected core concepts
- expected math tools
- hidden assumptions
- expected solution style
- whether multiple valid paths exist
- whether it looks research-like or frontier-like
- how template-like it is compared to strong university coursework
- provide a small soft bonus hint between -0.6 and 0.6
"""
    return call_structured_json(
        SYSTEM_PROMPT,
        user_prompt,
        "soft_rubric",
        SOFT_RUBRIC_SCHEMA
    )
