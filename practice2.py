import os
import json
import sys
from openai import (
    APIConnectionError,
    AuthenticationError,
    BadRequestError,
    OpenAI,
    RateLimitError,
)
from dotenv import load_dotenv
from pathlib import Path
from dataclasses import dataclass, asdict

def fail(message: str, code: int = 1) -> None:
    print(f"error: {message}", file=sys.stderr)
    sys.exit(code)

@dataclass
class identity:
    topic: str
    answer: str

if len(sys.argv) < 2:
    fail("usage: uv run practice2.py <file>")

path = sys.argv[1]
target = Path(path)

if not target.exists():
    fail(f"no such file: {path}")
if target.is_dir():
    fail(f"{path} is a directory, not a file")
try:
    text = target.read_text(encoding="utf-8")
except PermissionError:
    fail(f"cannot read {path} (permission denied)")
except UnicodeDecodeError:
    fail(f"{path} is not valid UTF-8 text")

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"],
                base_url=os.environ.get("LLM_BASE_URL"))

messages= [{"role":"system", "content":'be terse. output only JSON: {"topic": "...", "answer": "..."}'},
           {"role":"user", "content":text}]

try:    
    resp = client.chat.completions.create(
        model= os.environ.get("LLM_MODEL"),
        messages=messages
    )
except AuthenticationError:
    fail("auth failed -- check LLM_API_KEY and your account balance")
except BadRequestError as e:
    fail(f"bad request -- check LLM_MODEL ({e})")
except RateLimitError:
    fail("rate limited or out of quota -- retry in a minute")
except APIConnectionError:
    fail("cannot reach the API -- check network and LLM_BASE_URL")

raw = resp.choices[0].message.content

if not raw:
    fail("model returned an empty response")

try:
    data = json.loads(raw)
except json.JSONDecodeError:
    fail(f"model did not return JSON -- got: {raw[:200]!r}")

result = identity(topic=data["topic"], answer=data["answer"])
output = json.dumps(asdict(result), indent=2)
print(output)