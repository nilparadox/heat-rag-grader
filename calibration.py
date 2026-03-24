from __future__ import annotations
from settings import HARD_WEIGHTS

def weighted_raw_score(grade: dict) -> float:
    total = 0.0
    for k, w in HARD_WEIGHTS.items():
        total += float(grade[k]) * w
    return round(total, 4)

def band_from_score(score: float) -> str:
    if score < 2.5:
        return "Foundational"
    if score < 4.5:
        return "Standard Undergraduate"
    if score < 6.5:
        return "Advanced Undergraduate"
    if score < 7.5:
        return "Elite Textbook / Very Hard"
    if score < 8.5:
        return "Exceptional / Graduate Edge"
    if score < 9.5:
        return "PhD Level"
    return "Frontier Research"

def compute_cap(grade: dict, soft: dict) -> tuple[float, str]:
    template_similarity = float(soft.get("template_similarity", 0.5))
    research_like = bool(soft.get("research_like", False))
    frontier_like = bool(soft.get("frontier_like", False))

    c = grade["concept_depth"]
    m = grade["mathematical_depth"]
    t = grade["critical_thinking"]
    r = grade["reasoning_complexity"]
    a = grade["abstraction_originality"]
    g = grade["solution_rigor"]

    if frontier_like and c >= 9 and t >= 9 and a >= 9 and g >= 8 and m >= 8:
        return 10.0, "Frontier-like criteria satisfied."

    if research_like and c >= 8 and m >= 8 and t >= 8 and a >= 8 and g >= 8:
        return 9.0, "Research-like / PhD-level criteria satisfied."

    if template_similarity >= 0.75:
        return 7.0, "High textbook-template similarity; capped at 7."

    if template_similarity >= 0.55:
        return 8.0, "Recognizable advanced coursework/graduate-edge style; capped at 8."

    return 8.0, "No 9/10 criteria satisfied; default cap 8."

def compute_soft_bonus(soft: dict) -> float:
    bonus = float(soft.get("soft_bonus_hint", 0.0))
    bonus = max(-0.6, min(0.6, bonus))

    if soft.get("multiple_valid_paths", False):
        bonus += 0.15

    hidden_count = len(soft.get("expected_hidden_assumptions", []))
    if hidden_count >= 3:
        bonus += 0.15

    return round(max(-0.6, min(0.6, bonus)), 4)

def compute_penalties(math_report: dict, fact_report: dict) -> tuple[float, list]:
    penalty = 0.0
    reasons = []

    failed = int(math_report.get("failed", 0))
    if failed > 0:
        p = min(0.8, 0.2 * failed)
        penalty += p
        reasons.append(f"Local math check penalty: -{p:.2f}")

    major = int(fact_report.get("major_issue_count", 0))
    minor = int(fact_report.get("minor_issue_count", 0))
    formula = int(fact_report.get("formula_misuse_count", 0))

    if major > 0:
        p = min(1.2, 0.3 * major)
        penalty += p
        reasons.append(f"Major fact/formula issue penalty: -{p:.2f}")

    if minor > 0:
        p = min(0.5, 0.08 * minor)
        penalty += p
        reasons.append(f"Minor issue penalty: -{p:.2f}")

    if formula > 0:
        p = min(0.8, 0.15 * formula)
        penalty += p
        reasons.append(f"Formula misuse penalty: -{p:.2f}")

    return round(penalty, 4), reasons

def finalize_grade(grade: dict, soft: dict, math_report: dict, fact_report: dict) -> dict:
    raw = weighted_raw_score(grade)
    soft_bonus = compute_soft_bonus(soft)
    cap, cap_reason = compute_cap(grade, soft)
    penalty, penalty_reasons = compute_penalties(math_report, fact_report)

    pre_cap = raw + soft_bonus - penalty
    pre_cap = max(0.0, min(10.0, pre_cap))

    final_score = min(pre_cap, cap)
    final_score = round(final_score, 2)

    return {
        "raw_weighted_score": round(raw, 4),
        "soft_bonus": round(soft_bonus, 4),
        "penalty": round(penalty, 4),
        "cap": cap,
        "cap_reason": cap_reason,
        "penalty_reasons": penalty_reasons,
        "final_score": final_score,
        "final_band": band_from_score(final_score)
    }
