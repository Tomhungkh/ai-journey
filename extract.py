import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from models import ActionItem, Note

load_dotenv()

client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL"),
)
MODEL = os.environ.get("LLM_MODEL", "deepseek-chat")

SYSTEM = """You extract structured data from meeting notes.

Return a single JSON object with exactly these keys:
{
  "title": "short title",
  "summary": "one or two sentences",
  "action_items": [
    {"owner": "person name", "task": "what they will do", "due": "when, or null"}
  ],
  "decisions": [
    "things the group agreed, with no single owner"
  ]
}

Rules:
- Use null when no due date is stated.
- A statement with no named owner is a decision, not an action item.
- Do not invent action items that are not in the text.
- Output JSON only. No markdown fences, no explanation."""

SAMPLE = """Standup 27 Nov. Tom will finish the eval script by Friday.
Priya is blocked on the vector DB choice; she'll pick one by Tuesday.
We agreed to skip the reranking work for now and revisit after the demo."""


def extract(text: str) -> Note:
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": text},
        ],
        response_format={"type": "json_object"},
        temperature=0,
        timeout=30,
    )

    choice = resp.choices[0]

    if choice.finish_reason == "length":
        raise RuntimeError("output truncated: JSON incomplete, raise max_tokens")

    data = json.loads(choice.message.content)

    return Note(
        title=data["title"],
        summary=data["summary"],
        action_items=[
            ActionItem(
                owner=item["owner"],
                task=item["task"],
                due=item.get("due"),
            )
            for item in data["action_items"]
        ],
        decisions=data.get("decisions", []),
    )


if __name__ == "__main__":
    note = extract(SAMPLE)

    print(f"# {note.title}")
    print(note.summary)
    print()
    for item in note.action_items:
        print(f"- {item.owner}: {item.task}  (due: {item.due})")

for d in note.decisions:
    print(f"- (decision) {d}")