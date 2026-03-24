from __future__ import annotations
import json
import requests

from settings import OPENAI_API_KEY, API_URL, MODEL, REASONING_EFFORT, REQUEST_TIMEOUT

def _extract_output_json(response_json: dict) -> dict:
    if isinstance(response_json.get("output_text"), str) and response_json["output_text"].strip():
        return json.loads(response_json["output_text"])

    for item in response_json.get("output", []):
        if item.get("type") == "message":
            for content in item.get("content", []):
                if content.get("type") in ("output_text", "text"):
                    text = content.get("text", "")
                    if text and text.strip():
                        return json.loads(text)

    raise ValueError("Could not extract structured JSON from OpenAI response.")

def call_structured_json(system_prompt: str, user_prompt: str, schema_name: str, schema: dict, model: str | None = None) -> dict:
    if not OPENAI_API_KEY:
        raise RuntimeError("OpenAI API key not found. Run: python save_api_key.py")

    payload = {
        "model": model or MODEL,
        "reasoning": {
            "effort": REASONING_EFFORT
        },
        "input": [
            {
                "role": "system",
                "content": [
                    {
                        "type": "input_text",
                        "text": system_prompt
                    }
                ]
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": user_prompt
                    }
                ]
            }
        ],
        "text": {
            "format": {
                "type": "json_schema",
                "name": schema_name,
                "schema": schema,
                "strict": True
            },
            "verbosity": "low"
        }
    }

    r = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json"
        },
        json=payload,
        timeout=REQUEST_TIMEOUT
    )

    if r.status_code >= 400:
        raise RuntimeError(f"OpenAI API error {r.status_code}: {r.text}")

    data = r.json()
    return _extract_output_json(data)
