from getpass import getpass
from pathlib import Path
import os

target_dir = Path("secrets")
target_dir.mkdir(parents=True, exist_ok=True)
target = target_dir / "apikey.py"

key = getpass("Paste your OpenAI API key: ").strip()
if not key:
    raise SystemExit("No API key entered.")

safe = key.replace("\\", "\\\\").replace('"', '\\"')
target.write_text(f'OPENAI_API_KEY = "{safe}"\n', encoding="utf-8")

try:
    os.chmod(target, 0o600)
except Exception:
    pass

print(f"Saved API key to: {target.resolve()}")
