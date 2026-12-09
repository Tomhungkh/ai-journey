import json

from models import Classification
from extract import _call

SYSTEM = """You label support messages. Choose exactly one label:

bug      - something is broken or behaves incorrectly
feature  - a request for new capability
question - asking how, where, or what
other    - none of the above

Return only JSON: {"label": "...", "confidence": 0.0-1.0}
Never invent a label outside this list."""

ALLOWED = {"bug", "feature", "question", "other"}


def _parse(reply: str) -> Classification:
    data = json.loads(reply)
    if not isinstance(data, dict) or not {"label", "confidence"} <= data.keys():
        raise ValueError(f"unexpected shape: {reply[:120]!r}")

    label = data["label"]
    if not isinstance(label, str):
        raise ValueError(f"label must be a string: {label!r}")
    if label not in ALLOWED:
        raise ValueError(f"label not allowed: {label!r}")

    conf = data["confidence"]
    if not isinstance(conf, (int, float)) or isinstance(conf, bool):
        raise ValueError(f"confidence must be a number: {conf!r}")
    if not 0.0 <= conf <= 1.0:
        raise ValueError(f"confidence out of range: {conf!r}")

    return Classification(label=label, confidence=float(conf))

def classify(text: str, attempts: int = 2) -> Classification:
    last_error = None
    for _ in range(attempts):
        try:
            return _parse(_call(text, system=SYSTEM))
        except (json.JSONDecodeError, ValueError) as e:
            last_error = e
            continue
    raise RuntimeError(f"classification failed after {attempts} attempts: {last_error}")