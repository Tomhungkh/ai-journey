import json

from extract import _call

SYSTEM = """You review Python code. Report at most 3 issues.

Criteria:
a - unhandled failure path (an exception the code cannot survive)
b - ambiguous naming (a name that misleads)
c - duplicated logic (the same code twice)

Rules:
- One issue per entry. One sentence, max 25 words.
- Report only issues reachable with default arguments.
- `code` must be a verbatim copy of the source line.
- Do not report deliberate fail-fast checks or `_` loop variables.

Return exactly one JSON object of this form:
{"issues": [{"code": "...", "issue": "...", "criterion": "a", "trigger": "..."}]}

Example reply:
{"issues": [{"code": "    task=i[\\"task\\"],", "issue": "Uncaught KeyError when an item has no task key.", "criterion": "a", "trigger": "an item object without a task key"}]}"""

def _parse(reply: str) -> list[dict]:
    data = json.loads(reply)
    if not isinstance(data, dict) or not {"issues"} <= data.keys():
        raise ValueError(f"unexpected shape: {reply[:120]!r}")
    issues = data["issues"]
    if not isinstance(issues, list):
        raise ValueError(f"issues must be a list: {type(issues).__name__}")
    for it in issues:
        required = {"code", "issue", "criterion", "trigger"}
        if not isinstance(it, dict) or not required <= it.keys():
            raise ValueError(f"bad issue object: {it!r}")
        if it["criterion"] not in {"a", "b", "c"}:
            raise ValueError(f"unknown criterion: {it['criterion']!r}")
        if not isinstance(it["trigger"], str) or not it["trigger"].strip():
            raise ValueError(f"trigger must be a non-empty string: {it!r}")
    return issues

def critique(source: str, attempts: int = 2) -> list[dict]:
    last_error = None
    for _ in range(attempts):
        try:
            return _parse(_call(source, system=SYSTEM))
        except (json.JSONDecodeError, ValueError) as e:
            last_error = e
            continue
    raise RuntimeError(f"critique failed after {attempts} attempts: {last_error}")
