import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from dataclasses import dataclass, asdict
import sys
from pathlib import Path

if len(sys.argv) < 2:
    print("usage: uv run extract_cli.py <file>")
    sys.exit(1)

path = sys.argv[1]
print(f"reading: {path}")

text = Path(path).read_text(encoding="utf-8")
print(len(text))

@dataclass
class Identity:
    topic: str
    answer: str

load_dotenv()
client = OpenAI(
    api_key= os.environ["LLM_API_KEY"],
    base_url= os.environ.get("LLM_BASE_URL")
)
messages = [{"role": "system", "content": 'be concise and precise. Reply on JSON: {"topic": "...", "answer": "..."}'},
            {"role": "user", "content": text}]

resp = client.chat.completions.create(
    model= os.environ.get("LLM_MODEL"),
    messages=messages
)

raw = resp.choices[0].message.content
data = json.loads(raw)
obj = Identity(topic= data["topic"], answer= data["answer"])
print(json.dumps(asdict(obj), indent=2))
