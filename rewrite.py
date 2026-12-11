import json
from extract import _call

SYSTEM = """Rewrite the message the user sends.

Rules:
1. Keep the same meaning.
2. At most 40 words.
3. No jargon: avoid words like "leverage", "synergy", "utilize"

Return only JSON: {"rewritten": "..."}"""

def _parse(reply: str) -> str:
    data = json.loads(reply)
    if not isinstance(data, dict) or not {"rewritten"} <= data.keys():
        raise ValueError(f"unexpected shape: {reply[:120]!r}")
    text = data["rewritten"]
    if not isinstance(text, str):
        raise ValueError(f"rewritten must be a string: {text!r}")
    return text

def rewrite(text: str, attempts: int = 2) -> str:
    last_error = None
    for _ in range(attempts):
        try:
            return _parse(_call(text, system=SYSTEM))
        except (json.JSONDecodeError, ValueError) as e:
            last_error = e
            continue
    raise RuntimeError(f"rewrite failed after {attempts} attempts: {last_error}")
