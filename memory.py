import json
from extract import _call

SUMMARY_SYSTEM = """You compress conversation history.
                    Return only JSON: {"summary": "..."}

Rules:
-At most 60 words. If the text would exceed it, compress more aggressively
-Keep names, numbers, dates, decisions, and unresolved questions.
-Drop greetings, filler, and repeated explanations.
-Write it as facts about the user and the task."""

def summarize(previous: str, new_messages) -> str:
    if not new_messages:
        return previous
    lines =  [f"{m['role']}: {m['content']}" for m in new_messages]
    text = ""
    if previous:
        text += f"Existing summary:\n{previous}\n\nNew messages:\n"
    text += "\n".join(lines)
    reply = _call(text, system=SUMMARY_SYSTEM)
    data=json.loads(reply)
    summary = data.get("summary", "").strip() or previous
    words = summary.split()
    if len(words) > 60:
        summary = " ".join(words[:60])
    return summary