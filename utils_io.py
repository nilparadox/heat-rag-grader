from __future__ import annotations
from pathlib import Path
import re
import fitz

def read_pdf(path: str) -> str:
    doc = fitz.open(path)
    parts = []
    for i, page in enumerate(doc):
        text = page.get_text("text")
        if text and text.strip():
            parts.append(f"\n[PAGE {i+1}]\n{text.strip()}")
    doc.close()
    return "\n\n".join(parts).strip()

def read_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8").strip()

def normalize_text(text: str) -> str:
    text = text.replace("\u00ad", "")
    text = text.replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def read_input_file(path: str) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Input file not found: {path}")
    if p.suffix.lower() == ".pdf":
        return normalize_text(read_pdf(path))
    return normalize_text(read_text(path))

def trim_for_model(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n\n[TRUNCATED]"
