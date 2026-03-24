from __future__ import annotations
import argparse
import json
from datetime import datetime
from pathlib import Path

from settings import OUTPUT_DIR, MAX_INPUT_CHARS, MODEL
from utils_io import read_input_file, trim_for_model
from parser_submission import split_question_solution
from math_check import run_math_check
from soft_rubric import build_soft_rubric
from grader import grade_submission
from factcheck import run_factcheck
from calibration import finalize_grade

def main():
    parser = argparse.ArgumentParser(description="Grade question+solution PDF/text with hard+soft rubric, fact check, and local math check.")
    parser.add_argument("--input", required=True, help="Path to PDF or TXT file containing question and solution.")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    full_text = read_input_file(args.input)
    parsed = split_question_solution(full_text)

    question_text = trim_for_model(parsed["question_text"], MAX_INPUT_CHARS // 2)
    solution_text = trim_for_model(parsed["solution_text"], MAX_INPUT_CHARS // 2)

    print("[1/5] Running local math check...")
    math_report = run_math_check(solution_text)

    print("[2/5] Building soft rubric with GPT...")
    soft_rubric = build_soft_rubric(question_text, solution_text)

    print("[3/5] Running main grading pass with GPT...")
    grade_report = grade_submission(question_text, solution_text, soft_rubric)

    print("[4/5] Running fact/formula check with GPT...")
    fact_report = run_factcheck(question_text, solution_text, soft_rubric, math_report)

    print("[5/5] Applying hard caps and penalties...")
    final = finalize_grade(grade_report, soft_rubric, math_report, fact_report)

    report = {
        "meta": {
            "input_file": str(Path(args.input).resolve()),
            "model": MODEL,
            "timestamp": datetime.now().isoformat(timespec="seconds")
        },
        "parse_report": parsed,
        "math_report": math_report,
        "soft_rubric": soft_rubric,
        "grade_report": grade_report,
        "fact_report": fact_report,
        "final_report": final
    }

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = OUTPUT_DIR / f"grade_report_{stamp}.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\nDone.")
    print(f"Saved report: {out_path}")
    print(f"Final score: {final['final_score']} / 10")
    print(f"Band: {final['final_band']}")
    print(f"Cap reason: {final['cap_reason']}")

if __name__ == "__main__":
    main()
