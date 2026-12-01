import os
import json
from openai import OpenAI
from dataclasses import dataclass, asdict
from dotenv import load_dotenv
import sys
from pathlib import Path

@dataclass
class what_to_do:
    topic: str
    answer: str

if len(sys.argv) < 2:
    print("usage: uv run practice2.py <file>")
    sys.exit(1)

path = sys.argv[1]
text = Path(path).read_text(encoding="utf-8")

load_dotenv()
client = OpenAI(api_key= os.environ["LLM_API_KEY"],
                base_url= os.environ.get("LLM_BASE_URL"))

messages = [{"role":"system", "content":'be terse. Reply only JSON: {"topic":"...", "answer":"..."}'},
            {"role":"user", "content":text}]

resp = client.chat.completions.create(
    model= os.environ.get("LLM_MODEL"),
    messages=messages
)

reply = resp.choices[0].message.content
data = json.loads(reply)
output = what_to_do(topic=data["topic"], answer=data["answer"])
print(json.dumps(asdict(output), indent=2))