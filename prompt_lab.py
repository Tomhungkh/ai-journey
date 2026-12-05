import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL"),
)
MODEL = os.environ.get("LLM_MODEL", "deepseek-chat")

INPUT_A = """Tom will finish the eval script by Friday.
We agreed to skip reranking until after the demo."""

INPUT_B = """Priya is blocked on the vector DB. She'll pick one by Tuesday.
Ming offered to write the README, no date."""

V1 = "Summarise this."

V2 = "Extract action items. Return only JSON with keys owner, task, due."

V3 = """You are a precise note-taker. Extract every action item.

Example input:
<note>Ana will send the report by Monday.</note>
Example output:
{"action_items": [{"owner": "Ana", "task": "send the report", "due": "Monday"}]}

Example input:
<note>We agreed to postpone the launch.</note>
Example output:
{"action_items": [{"owner": null, "task": "postpone the launch", "due": null}]}"""

PROMPTS = {"V1 vague": V1, "V2 structured": V2, "V3 few-shot": V3}


def run(system, text):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": text},
        ],
        temperature=0, 
    )
    return resp.choices[0].message.content


for name, system in PROMPTS.items():
    for label, text in (("A", INPUT_A), ("B", INPUT_B)):
        print(f"\n=== {name} | input {label} ===")
        print(run(system, text))