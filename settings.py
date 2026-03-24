from pathlib import Path
import importlib.util

PROJECT_ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"

API_URL = "https://api.openai.com/v1/responses"

MODEL = "gpt-5.4-mini"
REASONING_EFFORT = "medium"

REQUEST_TIMEOUT = 180
MAX_INPUT_CHARS = 120000

HARD_WEIGHTS = {
    "concept_depth": 0.22,
    "mathematical_depth": 0.18,
    "critical_thinking": 0.20,
    "reasoning_complexity": 0.14,
    "abstraction_originality": 0.14,
    "solution_rigor": 0.12,
}

def _load_api_key() -> str:
    key_file = PROJECT_ROOT / "secrets" / "apikey.py"
    if not key_file.exists():
        return ""

    spec = importlib.util.spec_from_file_location("local_apikey", key_file)
    if spec is None or spec.loader is None:
        return ""

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return getattr(module, "OPENAI_API_KEY", "")

OPENAI_API_KEY = _load_api_key()
