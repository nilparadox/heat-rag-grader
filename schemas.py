SOFT_RUBRIC_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "domain": {"type": "string"},
        "subdomain": {"type": "string"},
        "question_type": {"type": "string"},
        "difficulty_context": {"type": "string"},
        "expected_core_concepts": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 12
        },
        "expected_math_tools": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 12
        },
        "expected_hidden_assumptions": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 12
        },
        "expected_solution_style": {"type": "string"},
        "multiple_valid_paths": {"type": "boolean"},
        "research_like": {"type": "boolean"},
        "frontier_like": {"type": "boolean"},
        "template_similarity": {"type": "number", "minimum": 0, "maximum": 1},
        "soft_bonus_hint": {"type": "number", "minimum": -0.6, "maximum": 0.6},
        "notes": {"type": "string"}
    },
    "required": [
        "domain",
        "subdomain",
        "question_type",
        "difficulty_context",
        "expected_core_concepts",
        "expected_math_tools",
        "expected_hidden_assumptions",
        "expected_solution_style",
        "multiple_valid_paths",
        "research_like",
        "frontier_like",
        "template_similarity",
        "soft_bonus_hint",
        "notes"
    ]
}

GRADE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "concept_depth": {"type": "integer", "minimum": 0, "maximum": 10},
        "mathematical_depth": {"type": "integer", "minimum": 0, "maximum": 10},
        "critical_thinking": {"type": "integer", "minimum": 0, "maximum": 10},
        "reasoning_complexity": {"type": "integer", "minimum": 0, "maximum": 10},
        "abstraction_originality": {"type": "integer", "minimum": 0, "maximum": 10},
        "solution_rigor": {"type": "integer", "minimum": 0, "maximum": 10},
        "problem_difficulty_only": {"type": "number", "minimum": 0, "maximum": 10},
        "solution_quality_only": {"type": "number", "minimum": 0, "maximum": 10},
        "pre_cap_score": {"type": "number", "minimum": 0, "maximum": 10},
        "band": {"type": "string"},
        "short_justification": {"type": "string"},
        "major_strengths": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 8
        },
        "major_weaknesses": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 8
        },
        "issue_flags": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 12
        }
    },
    "required": [
        "concept_depth",
        "mathematical_depth",
        "critical_thinking",
        "reasoning_complexity",
        "abstraction_originality",
        "solution_rigor",
        "problem_difficulty_only",
        "solution_quality_only",
        "pre_cap_score",
        "band",
        "short_justification",
        "major_strengths",
        "major_weaknesses",
        "issue_flags"
    ]
}

FACTCHECK_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "overall_verdict": {"type": "string"},
        "major_issue_count": {"type": "integer", "minimum": 0, "maximum": 20},
        "minor_issue_count": {"type": "integer", "minimum": 0, "maximum": 30},
        "formula_misuse_count": {"type": "integer", "minimum": 0, "maximum": 20},
        "physics_or_math_claim_risk": {"type": "number", "minimum": 0, "maximum": 1},
        "major_issues": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 12
        },
        "minor_issues": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 12
        },
        "checked_formulae": {
            "type": "array",
            "items": {"type": "string"},
            "maxItems": 12
        },
        "summary": {"type": "string"}
    },
    "required": [
        "overall_verdict",
        "major_issue_count",
        "minor_issue_count",
        "formula_misuse_count",
        "physics_or_math_claim_risk",
        "major_issues",
        "minor_issues",
        "checked_formulae",
        "summary"
    ]
}
